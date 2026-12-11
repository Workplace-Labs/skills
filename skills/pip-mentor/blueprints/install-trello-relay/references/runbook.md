# Trello relay starter

The VPS runs Caddy and a Python relay. Trello posts to `https://YOUR_HOST/webhook`. The relay checks the signature and configured board, commits a change cue to SQLite, then acknowledges delivery. The laptop polls `/events` and refreshes through its existing Trello connector or user session. Gunicorn serves the Flask application on the private Compose network. Keep that port private.

## 1. Prepare one sandbox board

Use a separate deployment and reader group for each board. Anyone with the feed bearer can infer change timing, and the relay does not check the holder's current Trello membership. Give the bearer only to people who may see that board's activity. Rotate it when readership changes. Use a Trello account and app with access limited to the sandbox where feasible.

| Credential | Where it belongs | What it does |
|---|---|---|
| Trello application signing secret | VPS relay only | Verifies delivery using base64 HMAC-SHA1 over the raw POST bytes followed by the exact public callback URL |
| Trello API key and its Trello Auth token | Operator's machine | Registers, lists, inspects, and deletes the webhook. Grant only the scope needed and use the same app as the signing secret |
| Independent random relay read token | VPS and approved laptops | Authorizes GET requests to this board's feed only |

The laptop uses its own board access to refresh. The relay holds no Trello API token and makes no Trello API calls. Raw payloads are processed in memory for verification. SQLite stores sequence numbers and action-ID digests only, plus the configured board and feed generation in metadata. Responses contain cue sequence numbers, a cursor, and a refresh flag. They contain no Trello content.

## 2. Start the VPS service

Point a public DNS name at the VPS and check that all published addresses reach it. Open TCP 80 and 443 and keep administrative access restricted. Copy [compose.yaml](compose.yaml), [Caddyfile](Caddyfile), [Dockerfile](Dockerfile), [relay.py](relay.py), [requirements.txt](requirements.txt), and [.dockerignore](.dockerignore) into one private deployment directory on the VPS. Copy [client.py](client.py) to a private laptop directory. Use a separate private directory for any local rehearsal. Keep credentials, checkpoints, and databases out of the repository and installed skill folders. Use the repository's blueprint reference folder as the source if your assistant cannot export companion files. Install the Compose plugin using Docker's Linux instructions if needed. [Docker Compose installation](https://docs.docker.com/compose/install/linux/)

On the VPS, create a mode-0600 `relay.env` in that private directory using a trusted editor. Keep it out of version control. Set the following values, replacing all placeholders. Use lowercase hostname only and the board's full 24-character ID. Use the app signing secret and a separate random bearer of at least 32 URL-safe characters, for example generated locally with `python3 -c 'import secrets; print(secrets.token_urlsafe(32))'`. Save any generated secret privately.

```text
RELAY_HOST=relay.example.com
TRELLO_BOARD_ID=replace_with_full_board_id
TRELLO_SIGNING_SECRET='replace_with_trello_app_secret'
RELAY_READ_TOKEN='replace_with_random_relay_read_token'
```

```sh
docker compose --env-file relay.env config --quiet
docker compose --env-file relay.env up -d --build
docker compose --env-file relay.env ps
curl --head https://relay.example.com/webhook
curl --include https://relay.example.com/events
```

Expect HTTP 200 on HEAD and HTTP 401 for the unauthenticated feed. HEAD confirms public reachability only. It cannot confirm signing, board selection, storage, or delivery. Use the exact HTTPS hostname and path with no trailing slash, alternate port, redirect, or query. Caddy obtains and renews certificates when DNS and the network allow it. [Caddy Automatic HTTPS](https://caddyserver.com/docs/automatic-https)

## 3. Register the webhook deliberately

Use a Trello developer app and authorize a classic Trello Auth token for that app using the authorization guide. Confirm the token can read the sandbox board. Run this from a private Bash session on the operator's machine. Substitute the board ID and the exact callback. The key and token are read without echo and passed to curl over standard input. Keep shell tracing and curl verbose logging off. Reuse an active webhook only after verifying its exact board and callback. Keep the returned webhook ID private for inspection and teardown. [Trello authorization](https://developer.atlassian.com/cloud/trello/guides/rest-api/authorization/) · [Trello token-scoped webhooks](https://developer.atlassian.com/cloud/trello/rest/api-group-tokens/)

```bash
set +x
board='replace_with_full_board_id'
callback='https://relay.example.com/webhook'
read -rs -p 'Trello API key: ' key; printf '\n'
read -rs -p 'Trello Auth token: ' token; printf '\n'
trello_hook() {
  local method="$1" suffix="$2"
  shift 2
  printf 'url = "https://api.trello.com/1/tokens/%s/webhooks%s"\nheader = "Authorization: OAuth oauth_consumer_key=\\"%s\\", oauth_token=\\"%s\\""\n' "$token" "$suffix" "$key" "$token" |
    curl -q --config - --fail --silent --show-error --max-time 30 --request "$method" "$@"
}
trello_hook GET ''
```

Inspect the list locally for the callback and board. Only when there is no matching webhook and the user has authorized registration, run:

```bash
trello_hook POST '' --get \
  --data-urlencode "callbackURL=$callback" \
  --data-urlencode "idModel=$board"
```

Check `id`, `idModel`, `callbackURL`, and `active` in the response. If POST times out, list again before acting. Stop if you cannot establish whether it took effect. Avoid a second create request while the result is uncertain. [Token webhook listing](https://developer.atlassian.com/cloud/trello/guides/rest-api/api-introduction/)

## 4. Consume and verify

On macOS or Linux run `python3 client.py https://relay.example.com`. On Windows run `py -3 client.py https://relay.example.com`. Enter the feed bearer at the hidden prompt. Use `--checkpoint PATH` for any additional deployment and run one client at a time per file. Keep the checkpoint in a private writable directory.

1. On the first poll, capture the current cursor, read the full scoped board through your own authorized Trello access, and type `refreshed` only when that read succeeds.
2. Manually change one fictional sandbox card. Rerun the client and verify it reports at least one cue. Refresh the board, verify the edit, and confirm the checkpoint. Run again and check there are no new cues if nobody changed the board.
3. Restart the relay with `docker compose --env-file relay.env restart relay`, reuse the same checkpoint, and verify it resumes. A relay cue is an invitation to read. Start Trello Triage on demand with the refreshed scope.

The feed returns up to 100 ascending sequence numbers after an opaque cursor. Repeat polling with the last **saved** cursor after an interruption. After a failed refresh, retain the old cursor. For a custom polling client, wait between empty polls and back off on timeouts, HTTP 429, and 5xx responses. Stop on authentication errors until access is corrected. A missing cursor snapshots the current high-water mark. HTTP 409 hands back the current mark after a retention gap, a replaced store, or a cursor ahead of the feed. In both cases, snapshot the mark first, perform a full board refresh, then save that mark. Changes arriving during refresh remain eligible for the next poll.

The named volume keeps the latest 1,000 cues by default. SQLite reuses pruned pages. Duplicates within the retained window are acknowledged without adding a cue, and old duplicates can cause a harmless extra refresh. This feed is a hint, so refresh before acting even if recent polling shows no changes. Use a fresh checkpoint after restoring any older database snapshot. An older copy retains the generation and can reuse sequence numbers, so automatic gap detection can miss the rollback. Stop clients during restore and have every reader choose a new checkpoint file and refresh before resuming.

If you adapt the feed to SSE, keep bearer authorization, replay and gap detection. Use event IDs and `Last-Event-ID`, disable proxy buffering for the stream, and arrange keepalives and suitable timeouts. Confirm the refresh before updating the client's durable checkpoint. Native browser `EventSource` does not let you set an arbitrary Authorization header, so use a client that can send it. [HTML SSE standard](https://html.spec.whatwg.org/multipage/server-sent-events.html)

## Troubleshooting

| Symptom | Check |
|---|---|
| HEAD fails or Caddy fails to get a certificate | Check DNS, both published IP families if used, firewall ports, public TLS trust, and port conflicts. Avoid following redirects for the callback test. |
| Registration returns 400 or 403 | Confirm the board's full ID, the token's board access, and the public callback response. |
| Delivery returns 401 | Verify the app that owns the webhook and its signing secret. Use the identical callback string and preserve the original body and signing header through any proxy. |
| Delivery returns 403 | Check that the webhook targets the configured board model. |
| Delivery returns 413 | Caddy and the relay limit signed deliveries to 1 MiB. Check the delivery size without logging the body. |
| Feed returns 401 | Use the relay read token. Recreate the relay service after rotating it and distribute the replacement privately. |
| Delivery returns 502 or 503 | Check whether the relay is running and can write its SQLite volume, and check disk space and request volume. Check status and logs locally without printing configuration or payloads. |
| HEAD works but no cue arrives | Check the webhook is active and the edit is on the sandbox board. Review delivery status where available. Verify a real signed sandbox delivery through Caddy before calling setup complete. |

## Teardown

In the operator Bash session, confirm the exact stored ID and inspect it before deleting. If needed, recreate the helper and enter the credentials again using step 3.

```bash
webhook_id='replace_with_confirmed_webhook_id'
trello_hook GET "/$webhook_id"
# After the user authorizes removal:
trello_hook DELETE "/$webhook_id"
trello_hook GET ''
unset key token
unset -f trello_hook
```

Verify the webhook is absent. If delete times out, inspect the listing before attempting another change. Stop the relay with `docker compose --env-file relay.env down`. That preserves the volumes. Only if intentionally discarding the relay database and Caddy certificate state, use `docker compose --env-file relay.env down --volumes` for this dedicated project. Remove the dedicated DNS record and firewall rules if they are no longer needed, remove the credential file and laptop checkpoint, and revoke the dedicated registration token if it has no other use.
