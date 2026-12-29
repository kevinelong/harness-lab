# Serving Fleet Control on the tailnet (2026-12-29)

Fleet Control is the HTTP surface in `tools/manager.py` (`--serve`). It is a
narrow, bearer-authenticated API plus the static `/app` grid/room page. This
page is the operator guide for binding it, issuing or pairing a device token,
and deciding who terminates TLS.

## 1. The loopback default

`tools/manager.py --serve` binds **127.0.0.1:8765** by default (`--host`
defaults to `127.0.0.1`, `--port` to `8765`). Nothing is exposed beyond the
local machine unless you pass `--host` explicitly.

```
python tools/manager.py --serve
# equivalent explicit form:
python tools/manager.py --serve --host 127.0.0.1 --port 8765
```

The process refuses to start with no credentials:

```
no device token and no MANAGER_TOKEN: issue one with --issue <device>, then --serve
```

Every data or write call requires an `Authorization: Bearer <token>` header;
an anonymous or bad request is answered `401 {"error": "unauthorised"}`. Only
the two static shells (`GET /`, `GET /app*`) and `POST /pair` are reachable
without a token, and `POST /pair` itself requires a one-time pairing code.

## 2. The non-loopback bind guard

Any `--host` other than `127.0.0.1` or `::1` is refused unless
`MANAGER_ALLOW_NONLOOPBACK=1` is set:

```
$ python tools/manager.py --serve --host 100.83.169.1 --port 8765
refusing to bind 100.83.169.1 without MANAGER_ALLOW_NONLOOPBACK=1 (tailnet address recommended)
$ echo $?
1
```

The guard exists so a wide bind is a deliberate act, not an accident. To find
this machine's tailnet IPv4:

```
tailscale ip -4
# 100.83.169.1 (measured on this box, 2026-12-29)
```

Then either bind that address directly:

```
MANAGER_ALLOW_NONLOOPBACK=1 python tools/manager.py --serve --host 100.83.169.1 --port 8765
```

or, preferably, keep the loopback bind and front it with `tailscale serve`
(section 6). Binding the tailnet address directly serves plain HTTP on the
interface and relies on tailnet ACLs to limit who can reach it; there is no TLS
on that path.

## 3. Device tokens (`--issue`, `--list`, `--revoke`, `--rotate`)

Each device gets its own named token. Only its SHA-256 is stored, in
`MANAGER_TOKENS` or `%LOCALAPPDATA%\omp\manager-tokens.json` (written with
restricted permissions); the token value is printed once.

```
python tools/manager.py --issue phone --days 30    # mint; copy the value now
python tools/manager.py --list                     # ids, labels, expiry, live/revoked/expired
python tools/manager.py --list --fingerprints      # add the first 8 hex of each stored hash
python tools/manager.py --issue phone --rotate     # replace the live value; old one refused next request
python tools/manager.py --revoke phone             # stop accepting this device on its next request
```

- `--issue DEVICE` refuses to overwrite an existing device unless `--rotate` is
  given: `phone already has a token; --rotate replaces it and revokes the old value`.
- `--rotate` is the CLI form; the caller can also rotate its own token over
  HTTP with `POST /api/v1/token/rotate` (bearer-gated). The legacy shared
  `MANAGER_TOKEN` has no device record and is refused there with `409`.
- Revocation and rotation take effect on the next request because the registry
  is re-read when its file changes; no restart is needed.

## 4. One-time pairing (`--pair-code` and `fleetcontrol://pair`)

To pair a phone without pasting a long-lived token:

```
python tools/manager.py --pair-code --label phone --base https://this-box.tail1234.ts.net
```

`--pair-code` mints a short random code (default TTL 300 s, `--ttl`), stores
only its SHA-256, and prints JSON containing the code, expiry, base URL and the
QR payload:

```
fleetcontrol://pair?base=http%3A%2F%2F100.83.169.1%3A8765&code=<code>&exp=<unix-time>
```

The QR screen scans that `fleetcontrol://pair` payload; the phone then
exchanges the code once with `POST /pair` (unauthenticated, body
`{"code": "<code>"}`, rate-limited to 10 attempts per minute per source IP).
A successful exchange returns a normal device token (default 365 days,
`--days`) and consumes the code: a second exchange is answered
`409 {"error": "pairing code already used"}`, an expired code `410`, an
unknown code `403`.

The `base` in the payload comes from:

1. `--base URL`, if passed;
2. else `MANAGER_PUBLIC_BASE`, if set in the environment;
3. else `http://<tailscale ip -4>:8765`;
4. else `http://127.0.0.1:8765`.

Set `MANAGER_PUBLIC_BASE` to the URL the phone actually reaches (for example
`https://this-box.tail1234.ts.net` when fronted by `tailscale serve`) so a
scanned payload carries the right scheme and host.

## 5. Credentials and the legacy `MANAGER_TOKEN`

- Preferred: per-device tokens from `--issue` or `--pair-code`, sent as
  `Authorization: Bearer <token>`.
- Legacy fallback: `MANAGER_TOKEN=...` in the environment is still accepted as
  one shared secret (for `curl` probes or a single client). It cannot be
  revoked per device or rotated through the API; migrate to device tokens for
  anything you carry around.

## 6. Who provides TLS: `tailscale serve` (or your reverse proxy)

`tools/manager.py` serves **plain HTTP** on the bind address it is given. It
has no TLS listener, certificate options or TLS terminator of its own. TLS and
the public tailnet hostname are supplied by a fronting layer:

- **`tailscale serve`** is the intended front for the tailnet. Keep the manager
  on loopback and expose it with:

  ```
  tailscale serve --bg 8765          # HTTPS on the tailnet -> http://127.0.0.1:8765
  tailscale serve status             # show what is being served
  tailscale serve reset              # remove the serve mapping
  ```

  `tailscale serve` serves HTTPS with a Tailscale-issued certificate for the
  machine's `*.ts.net` name and proxies to the loopback HTTP target. With this
  path you never set `MANAGER_ALLOW_NONLOOPBACK` and never bind a wide
  interface. Point `MANAGER_PUBLIC_BASE` at the `https://<machine>.<tailnet>.ts.net`
  URL when minting pairing codes.
- **Another reverse proxy / tunnel** (Caddy, nginx, etc.) works the same way:
  terminate HTTPS there and proxy to `http://127.0.0.1:8765`, keeping the
  manager on loopback.
- `tailscale serve` is tailnet-only. Do not add `tailscale funnel` unless you
  deliberately want this surface reachable from the public internet; the
  token and verb checks still apply, but the design assumes tailnet ACLs are
  the outer boundary.

Never put plain HTTP directly on an untrusted network expecting TLS: if you
bind the tailnet IPv4 with `MANAGER_ALLOW_NONLOOPBACK=1` and no fronting proxy,
the bearer token crosses the tailnet in clear.

## 7. The SAFE_VERBS boundary (no shell verb)

The surface exposes exactly seven verbs, defined as `SAFE_VERBS` in
`tools/manager.py`:

```
repos, rows, last, report, unblock, add, comment
```

Anything else (for example `/shell`) is answered `404 {"error": "not a verb
this surface has", "verbs": ["repos", "rows", "last", "report", "unblock",
"add", "comment"]}`. There is **no shell** verb, no endpoint that runs a
caller's command, reads a file by a caller's path, or touches a browser
profile:

- `repos`, `rows`, `last`, `report` are read-only views of the fleet ledgers.
- `unblock` re-queues a blocked row whose acceptance is green at the clean
  trunk (POST `/repos/<repo>/unblock`).
- `add` validates every field, writes one row spec under `docs/rows`, and
  commits that one path.
- `comment` writes one markdown file under `docs/reviews` and commits it.
- `add` and `comment` are refused while a round is live in that repository.

The `/api/v1` endpoints (projects, room, artifacts, model-state, audit,
token/rotate, stream) are bearer-gated as well; the verb allow-list and the
absence of a shell path are unchanged when the surface is fronted by
`tailscale serve`.

## 8. Quick recipe

```
# 1. On the box: mint a device token (or a pairing code)
python tools/manager.py --issue phone

# 2. Serve loopback and front with Tailscale HTTPS
python tools/manager.py --serve --host 127.0.0.1 --port 8765
tailscale serve --bg 8765

# 3. On the phone, open https://<machine>.<tailnet>.ts.net/app and paste the token
#    (or scan the fleetcontrol://pair payload from --pair-code with MANAGER_PUBLIC_BASE set)

# 4. Verify from a tailnet peer
curl -H "Authorization: Bearer $TOKEN" https://<machine>.<tailnet>.ts.net/repos
```

## Related

- `tools/manager.py` - the surface, bind guard, token registry, pairing and
  `SAFE_VERBS`.
- `docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md` - the Fleet Control plan this
  guide completes.
- `docs/evidence/the-control-panel-documents-tailnet-serving.md` - measured
  commands from this box.
