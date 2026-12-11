"""Loopback integration checks for the portable Trello relay starter."""

import base64
import hashlib
import hmac
import importlib.util
import json
import os
import socket
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from http.client import HTTPConnection
from pathlib import Path
from urllib.parse import urlencode

import pytest

REFERENCES = Path(__file__).resolve().parents[1] / "blueprints/install-trello-relay/references"
BOARD = "a" * 24
CALLBACK = "https://relay.example.com/webhook"
SIGNING_SECRET = "synthetic-signing-secret"
BEARER = "test-feed-token-with-no-privileges"
AUTH = {"Authorization": f"Bearer {BEARER}"}


def load_starter(name):
    spec = importlib.util.spec_from_file_location(name, REFERENCES / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def starter(monkeypatch):
    # The build copies every companion file, so leave no bytecode beside the source.
    monkeypatch.setattr("sys.dont_write_bytecode", True)
    return load_starter("relay"), load_starter("client")


@contextmanager
def serve(database, retention=3):
    env = dict(
        os.environ, CALLBACK_URL=CALLBACK, TRELLO_BOARD_ID=BOARD, RELAY_DB=str(database),
        TRELLO_SIGNING_SECRET=SIGNING_SECRET, RELAY_READ_TOKEN=BEARER,
        RELAY_RETENTION=str(retention), PYTHONDONTWRITEBYTECODE="1", GUNICORN_CMD_ARGS="",
    )
    with socket.socket() as listener, (database.parent / "gunicorn.log").open("w+") as log:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        port = listener.getsockname()[1]
        server = subprocess.Popen(
            [sys.executable, "-m", "gunicorn", "--bind", f"fd://{listener.fileno()}",
             "--workers", "2", "relay:create_app()"],
            cwd=REFERENCES, env=env, pass_fds=(listener.fileno(),), stdout=log, stderr=log,
        )
        listener.close()
        try:
            deadline = time.monotonic() + 10
            while server.poll() is None and time.monotonic() < deadline:
                try:
                    if request(port, "HEAD", "/webhook", timeout=0.5)[0] == 200:
                        break
                except OSError:
                    time.sleep(0.05)
            else:
                log.seek(0)
                pytest.fail(f"Gunicorn did not start:\n{log.read()}")
            yield port
        finally:
            server.terminate()
            try:
                server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait(timeout=5)


def request(port, verb, path, body=None, headers=None, timeout=5):
    connection = HTTPConnection("127.0.0.1", port, timeout=timeout)
    try:
        connection.request(verb, path, body=body, headers=headers or {}, encode_chunked=True)
        response = connection.getresponse()
        assert response.getheader("Cache-Control") == "no-store"
        data = response.read()
        return response.status, json.loads(data) if data and response.status in {200, 409} else None
    finally:
        connection.close()


def delivery(port, number, board=BOARD, callback=CALLBACK, *, chunked=False):
    action_id = f"{number:024x}"
    body = json.dumps({
        "model": {"id": board, "name": "private board title"},
        "action": {"id": action_id, "data": {"text": "private card content"}},
    }, indent=2).encode()
    digest = hmac.new(SIGNING_SECRET.encode(), body + callback.encode(), hashlib.sha1).digest()
    signature = base64.b64encode(digest).decode()
    data = [body[:13], body[13:]] if chunked else body
    return request(port, "POST", "/webhook", data, {"X-Trello-Webhook": signature})


def poll(port, cursor=None):
    path = "/events" + ("?" + urlencode({"after": cursor}) if cursor else "")
    return request(port, "GET", path, headers=AUTH)


def test_authentication_board_boundary_and_deduplication(tmp_path, starter):
    relay, _ = starter
    database = tmp_path / "relay.sqlite3"
    with serve(database) as port:
        assert request(port, "HEAD", "/webhook") == (200, None)
        assert request(port, "HEAD", "/webhook/") == (404, None)
        assert request(port, "GET", "/events") == (401, None)
        assert request(port, "POST", "/webhook", b"{}") == (401, None)
        assert delivery(port, 1, callback=CALLBACK + "/") == (401, None)
        assert delivery(port, 1, board="b" * 24) == (403, None)
        _, start = poll(port)
        assert start["refresh"] and start["sequences"] == []
        with ThreadPoolExecutor(max_workers=4) as pool:
            assert list(pool.map(lambda _: delivery(port, 1), range(4))) == [(200, None)] * 4
        assert delivery(port, 2, chunked=True) == (200, None)
        assert delivery(port, 2) == (200, None)
        oversized = b"x" * (relay.BODY_LIMIT + 1)
        assert request(port, "POST", "/webhook", oversized)[0] == 413
        assert request(port, "POST", "/webhook", [oversized[:4096], oversized[4096:]])[0] == 413
        assert poll(port, start["cursor"])[1]["sequences"] == [1, 2]
        assert request(port, "GET", "/events?after=bad", headers=AUTH) == (400, None)
    stored = database.read_bytes()
    assert b"private board title" not in stored
    assert b"private card content" not in stored
    assert b"000000000000000000000001" not in stored
    with pytest.raises(ValueError, match="another board"):
        relay.Relay(database, "b" * 24, CALLBACK, SIGNING_SECRET, BEARER)


def test_restart_pruning_pagination_and_checkpoint(tmp_path, starter):
    _, client = starter
    database = tmp_path / "relay.sqlite3"
    checkpoint = tmp_path / "checkpoint.json"
    with serve(database, retention=101) as port:
        _, before = poll(port)
        client.save(checkpoint, CALLBACK.removesuffix("/webhook"), before["cursor"])
        for number in range(1, 103):
            assert delivery(port, number) == (200, None)

    saved = json.loads(checkpoint.read_text())["cursor"]
    with serve(database, retention=101) as port:
        status, reset = poll(port, saved)
        assert status == 409 and reset["refresh"] and reset["sequences"] == []
        generation, _ = reset["cursor"].split(":")
        assert poll(port, f"{generation}:103")[0] == 409
        _, first = poll(port, f"{generation}:1")
        assert first["sequences"] == list(range(2, 102))
        _, second = poll(port, first["cursor"])
        assert second["sequences"] == [102]
        _, empty = poll(port, second["cursor"])
        assert not empty["refresh"]
        assert client.poll(f"http://127.0.0.1:{port}", BEARER, saved) == (409, reset)

    with serve(tmp_path / "new.sqlite3") as port:
        assert poll(port, reset["cursor"])[0] == 409
