"""Single-board Trello change cues. Run behind the supplied Caddy proxy."""

import base64
import hashlib
import hmac
import json
import os
import re
import sqlite3
import uuid
from contextlib import closing
from urllib.parse import urlsplit

from flask import Flask, request

ID = re.compile(r"[a-f0-9]{24}")
CURSOR = re.compile(r"([a-f0-9]{32}):([0-9]{1,19})")
CALLBACK_PATH = "/webhook"
BODY_LIMIT = 1024 * 1024
PAGE_SIZE = 100


class Relay:
    def __init__(self, database, board, callback, signing_secret, bearer, retention=1000):
        self.database = database
        self.board = board
        self.callback = callback
        self.signing_secret = signing_secret.encode()
        self.bearer = ("Bearer " + bearer).encode()
        self.retention = retention
        with closing(self.connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            db.execute(
                "CREATE TABLE IF NOT EXISTS feed (slot INTEGER PRIMARY KEY, "
                "board TEXT NOT NULL, generation TEXT NOT NULL)"
            )
            db.execute(
                "INSERT OR IGNORE INTO feed VALUES (1, ?, ?)", (board, uuid.uuid4().hex)
            )
            stored_board, self.generation = db.execute(
                "SELECT board, generation FROM feed WHERE slot = 1"
            ).fetchone()
            if stored_board != board:
                raise ValueError("Database belongs to another board. Use a separate volume.")
            db.execute(
                "CREATE TABLE IF NOT EXISTS cues (seq INTEGER PRIMARY KEY AUTOINCREMENT, "
                "fingerprint BLOB NOT NULL UNIQUE)"
            )

    def connect(self):
        return sqlite3.connect(self.database, timeout=3)

    def record(self, action_id):
        fingerprint = hashlib.sha256(action_id.encode()).digest()
        with closing(self.connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            if db.execute(
                "SELECT 1 FROM cues WHERE fingerprint = ?", (fingerprint,)
            ).fetchone():
                return
            sequence = db.execute(
                "INSERT INTO cues (fingerprint) VALUES (?)", (fingerprint,)
            ).lastrowid
            db.execute("DELETE FROM cues WHERE seq <= ?", (sequence - self.retention,))

    def read(self, cursor):
        with closing(self.connect()) as db, db:
            db.execute("BEGIN")
            oldest, latest = db.execute(
                "SELECT COALESCE(MIN(seq), 1), COALESCE(MAX(seq), 0) FROM cues"
            ).fetchone()
            current = f"{self.generation}:{latest}"
            if cursor is None:
                return 200, {"sequences": [], "cursor": current, "refresh": True}
            generation, sequence = cursor.groups()
            after = int(sequence)
            if generation != self.generation or not oldest - 1 <= after <= latest:
                return 409, {"sequences": [], "cursor": current, "refresh": True}
            sequences = [
                row[0] for row in db.execute(
                    "SELECT seq FROM cues WHERE seq > ? ORDER BY seq LIMIT ?", (after, PAGE_SIZE)
                )
            ]
        next_sequence = sequences[-1] if sequences else after
        return 200, {
            "sequences": sequences,
            "cursor": f"{self.generation}:{next_sequence}",
            "refresh": bool(sequences),
        }


def create_app():
    callback = os.environ["CALLBACK_URL"]
    parsed = urlsplit(callback)
    board = os.environ["TRELLO_BOARD_ID"]
    bearer = os.environ["RELAY_READ_TOKEN"]
    secret = os.environ["TRELLO_SIGNING_SECRET"]
    retention = int(os.environ.get("RELAY_RETENTION", "1000"))
    if (
        parsed.scheme != "https" or not parsed.hostname or parsed.netloc != parsed.hostname
        or callback != f"https://{parsed.hostname}{CALLBACK_PATH}"
        or not ID.fullmatch(board) or not re.fullmatch(r"[A-Za-z0-9_-]{32,}", bearer)
        or not secret or secret == bearer or not 1 <= retention <= 10000
    ):
        raise SystemExit("Check callback, board, independent secrets, and retention settings.")
    relay = Relay(
        os.environ.get("RELAY_DB", "/data/relay.sqlite3"),
        board, callback, secret, bearer, retention,
    )
    app = Flask(__name__)
    # Allow a sentinel byte so an over-limit stream cannot look like a complete body.
    app.config["MAX_CONTENT_LENGTH"] = BODY_LIMIT + 1

    @app.after_request
    def prevent_caching(response):
        response.headers["Cache-Control"] = "no-store"
        return response

    @app.route(CALLBACK_PATH, methods=["HEAD", "POST"])
    def webhook():
        if request.query_string:
            return "", 404
        if request.method == "HEAD":
            return "", 200
        body = request.get_data(cache=False)
        if len(body) > BODY_LIMIT:
            return "", 413
        digest = hmac.digest(relay.signing_secret, body + relay.callback.encode(), "sha1")
        supplied = request.headers.get("X-Trello-Webhook", "").encode()
        if not hmac.compare_digest(base64.b64encode(digest), supplied):
            return "", 401
        try:
            payload = json.loads(body)
            board = payload["model"]["id"]
            action_id = payload["action"]["id"]
        except (ValueError, KeyError, TypeError, RecursionError):
            return "", 400
        if board != relay.board:
            return "", 403
        if not isinstance(action_id, str) or not ID.fullmatch(action_id):
            return "", 400
        try:
            relay.record(action_id)
        except sqlite3.Error:
            return "", 503
        return "", 200

    @app.get("/events")
    def events():
        auth = request.headers.get("Authorization", "").encode()
        if not hmac.compare_digest(auth, relay.bearer):
            return "", 401
        cursor = None
        if request.query_string:
            args = list(request.args.items(multi=True))
            if len(args) != 1 or args[0][0] != "after":
                return "", 400
            cursor = CURSOR.fullmatch(args[0][1])
            if cursor is None:
                return "", 400
        try:
            status, result = relay.read(cursor)
        except sqlite3.Error:
            return "", 503
        return result, status

    return app
