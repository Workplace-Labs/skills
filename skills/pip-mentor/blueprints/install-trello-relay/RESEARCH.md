---
research_informed: false
practitioner_informed: false
evaluated: none
---

# Where the Trello Change Relay comes from

The starter follows the public Trello delivery and authorization contracts. It uses change cues so the laptop can read current card state through its own Trello access.

## Sources

- Atlassian's [Trello webhook guide](https://developer.atlassian.com/cloud/trello/guides/rest-api/webhooks/) describes callback validation, signing, and delivery behavior.
- Atlassian's [authorization guide](https://developer.atlassian.com/cloud/trello/guides/rest-api/authorization/), [token API reference](https://developer.atlassian.com/cloud/trello/rest/api-group-tokens/) cover header authentication and token-scoped webhook management.
- Docker's [Compose installation guide](https://docs.docker.com/compose/install/) and Caddy's [Automatic HTTPS](https://caddyserver.com/docs/automatic-https) and [reverse proxy](https://caddyserver.com/docs/caddyfile/directives/reverse_proxy) documentation cover the container and TLS setup.
- Flask's [configuration reference](https://flask.palletsprojects.com/en/stable/config/#MAX_CONTENT_LENGTH) and [Gunicorn deployment guide](https://flask.palletsprojects.com/en/stable/deploying/gunicorn/) cover request limits and serving the application behind a proxy.
- The WHATWG [HTML standard](https://html.spec.whatwg.org/multipage/server-sent-events.html) describes the optional SSE transport and reconnection model.

## Design rationale

| Choice | Why | Basis |
|---|---|---|
| Public callback with exact URL and raw-body signature verification | Trello checks reachability before registration and signs each delivery against that URL | Trello webhook guide |
| One database and feed bearer per board | The relay can enforce a narrow boundary with no Trello API credentials | Starter design |
| Bounded SQLite cue log with a refresh path | Clients can re-read the board after a gap or outage, with no need to retain card content | Starter design |
| Cursor polling | The laptop can use short authenticated requests and resume after a disconnect | Starter design. The HTML standard informs the optional SSE alternative |

## Validation

Local tests started Gunicorn and used synthetic signed requests over loopback HTTP. They exercised both fixed-length and chunked bodies, the size limit, signature and board checks, bearer access, duplicate delivery, replay, pruning, and checkpoint reset. A separate Compose rehearsal ran the Linux containers with Caddy's local TLS certificate. Both request formats reached the relay and the cues survived a relay restart. Packaging tests verified that only declared companions appeared in both Pip release layouts. Public certificate issuance, VPS operation, and live Trello registration and delivery were outside this validation.

## Independence

The organizations named here published the documentation. They have not reviewed or endorsed this starter.
