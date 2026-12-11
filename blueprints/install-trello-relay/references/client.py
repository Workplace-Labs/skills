"""Read one page of change cues and checkpoint after a confirmed refresh."""

import argparse
import getpass
import json
import os
import re
from http.client import HTTPException
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


CURSOR = re.compile(r"[a-f0-9]{32}:[0-9]{1,19}")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def poll(origin, token, cursor):
    query = "?" + urlencode({"after": cursor}) if cursor else ""
    request = Request(origin + "/events" + query, headers={"Authorization": "Bearer " + token})
    try:
        response = build_opener(NoRedirect()).open(request, timeout=15)
    except HTTPError as error:
        if error.code != 409:
            error.close()
            raise SystemExit(f"Feed returned HTTP {error.code}. Check settings and retry.")
        response = error
    except (URLError, TimeoutError):
        raise SystemExit("Feed unavailable. Keep the checkpoint and retry after a short wait.")
    try:
        with response:
            status = response.code
            raw = response.read(65537)
        if len(raw) > 65536:
            raise SystemExit("Unexpected feed response size.")
        value = json.loads(raw)
    except (OSError, HTTPException):
        raise SystemExit("Feed response interrupted. Keep the checkpoint and retry.")
    except (ValueError, RecursionError):
        raise SystemExit("Invalid feed response. Check the relay URL.")
    if (
        not isinstance(value, dict)
        or not isinstance(value.get("cursor"), str)
        or not CURSOR.fullmatch(value["cursor"])
        or type(value.get("refresh")) is not bool
        or not isinstance(value.get("sequences"), list)
        or (status == 409 and not value["refresh"])
    ):
        raise SystemExit("Unexpected feed response. Check the relay URL.")
    return status, value


def save(path, origin, cursor):
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as file:
        temporary = Path(file.name)
        try:
            json.dump({"origin": origin, "cursor": cursor}, file)
            file.flush()
            os.fsync(file.fileno())
            file.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("origin", help="HTTPS relay origin, with no path")
    parser.add_argument("--checkpoint", type=Path, default=Path("relay-checkpoint.json"))
    args = parser.parse_args()
    origin = args.origin.rstrip("/")
    parsed = urlsplit(origin)
    if (
        parsed.scheme != "https" or not parsed.hostname or parsed.netloc != parsed.hostname
        or origin != f"https://{parsed.hostname}"
    ):
        parser.error("Supply an HTTPS relay origin, with no path or port.")
    cursor = None
    if args.checkpoint.exists():
        try:
            checkpoint = json.loads(args.checkpoint.read_text(encoding="utf-8"))
            cursor = checkpoint["cursor"]
            saved_origin = checkpoint["origin"]
            if not isinstance(cursor, str) or not CURSOR.fullmatch(cursor):
                raise ValueError("invalid cursor")
        except (OSError, ValueError, KeyError, TypeError, RecursionError):
            parser.error("Cannot read a valid checkpoint. Choose a new path and refresh.")
        if saved_origin != origin:
            parser.error("Use a separate checkpoint for each relay origin.")
    token = os.environ.get("RELAY_READ_TOKEN") or getpass.getpass("Relay read token: ")
    if not re.fullmatch(r"[A-Za-z0-9_-]{32,}", token):
        parser.error("Enter a valid relay read token.")
    status, page = poll(origin, token, cursor)
    if not page["refresh"]:
        print("No newer cues. Read Trello directly for current state.")
        return
    print("Full refresh required." if status == 409 or cursor is None
          else f"{len(page['sequences'])} change cues. Refresh the board.")
    if input("After refreshing the authorized board, type refreshed to save progress: ") == "refreshed":
        try:
            save(args.checkpoint, origin, page["cursor"])
        except OSError:
            raise SystemExit("Could not save the checkpoint. Check the directory and retry.")


if __name__ == "__main__":
    main()
