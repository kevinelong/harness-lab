# Remote access: what the phone is allowed to do

The question this answers: *"what is the safest way to operate this machine from an Android phone, off my own network?"*
The answer is a capability, not an app, and the capability is deliberately seven verbs and one static page wide.

## The surface

`tools/manager.py` (selftest: `python tools/manager.py --selftest`) exposes exactly:

| verb | method | effect |
|---|---|---|
`/` | GET | a static HTML page (no data, no token) that lets a browser paste a device token, read the queues and file work |
`/pair` | POST | **one-time pairing exchange** (the one unauthenticated POST): a live unused code from `--pair-code` is exchanged once for a device token; see "One-time pairing codes" below |
`/repos` | GET | per-repository row counts and the last round line |
`/rows/<repo>?status=` | GET | rows, optionally filtered |
`/last/<repo>` | GET | the last round's summary line |
`/report` | GET | the same, across repositories, for the 07:05 check |
`/repos/<repo>/unblock` | POST | one row's status back to `pending`, idempotent, audited |
`/repos/<repo>/add` | POST | **queue a new row spec** from typed JSON: validated, id checked against the ledger and docs/rows, written as `docs/rows/<id>.json`, committed to the trunk as that one path, audited, idempotent on the payload |
`/repos/<repo>/comment` | POST | **say one thing about a queue** (2026-12-13): row id checked against the ledger or docs/rows, written as `docs/reviews/<row|fleet>-<sha8>.md`, committed alone, idempotent on the text, audited; the desk `--say` calls the same function, so both doors land the same text at the same path |

Both writes are refused while a round is live in that repository (`<git-common-dir>/plan-claims/<row>.json` with a pid
that still exists), because the driver cuts its worktree from the trunk and commits its own bookkeeping there; the refusal
names the row. A claim whose process has exited does not refuse anything - measured 2026-12-13, iimage carried a 12-09
claim with a dead pid for four days.

There is no verb that runs a caller's command, reads a file by a caller's path, or touches a browser profile. Both
steering verbs take a JSON object only (a non-object body is refused) and name only a path under `docs/rows` or
`docs/reviews` in their answer: a `row` id on a comment must exist in the ledger or under `docs/rows`, and neither a
path-shaped id nor a `files` entry escaping the repository (`..`, absolute, drive letter) is accepted. `add` accepts
only the fields it understands, caps the title (1-160), note (at most 8000), acceptance (at most 4000) and `files`
list (at most 40), refuses a missing acceptance, an acceptance that names no runnable command (refused 400 naming
`runnable command`; measured 2026-12-23 when the web page filed "New apk publicly visible on github" and the fleet
tick claimed the row), or a bad `kind` by name, derives or checks the id (refusing one
already in the ledger), and cannot overwrite an existing row. `comment` caps its text at 4000 characters. Each write
commits exactly its one path with `git commit --only -- docs/rows/<id>.json` or `docs/reviews/<name>.md`, retrying an
index lock 40 x 250 ms and rolling the file back if the commit cannot be made - a row that is in the queue but absent
from the worktree (cut from the trunk) is the bug this prevents. The write is appended to
`%LOCALAPPDATA%\omp\manager-audit.log` with the device that made it, once; a repeat that lands on the same row or
review path returns `changed: false` and writes nothing (no second audit line).

The selftest asserts that `/exec` is a 404 **with** a valid token, because a boundary that only stops strangers is not a
boundary.

## Fleet Control (Phase 0/1, added 2026-12-19)

`GET /app` serves `tools/control_ui.html`: the read-only project grid and room from
`docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md`. It uses the same device-token Bearer auth as `/`, keeps the token in
`sessionStorage`, and reads:

| endpoint | effect |
|---|---|
`GET /api/v1/projects` | one deterministic snapshot per project: version, counts, current row, heartbeat age, attention state, open questions, three recent results |
`GET /api/v1/projects/<repo>` | full room: results and questions detail, last 50 messages/receipts |
`GET /api/v1/projects/<repo>/artifacts?path=` | read-only file bytes, only under `docs/rows`, `docs/reviews`, `docs/evidence`, `docs/questions`, `docs/STATE.md`, `README.md`; paths confined to the repo, 2 MB cap |
`GET /api/v1/stream` | authenticated SSE `event: projects` every 5 s (the grid reconnects by polling if the stream drops) |
`POST /api/v1/projects/<repo>/messages` | Phase 0 contract: idempotent `client_id`, stored as `queued` in `logs/manager-state.db`; manager-loop delivery lands in Phase 2 |
`POST /api/v1/projects/<repo>/questions/<id>/answer` | Phase 0 contract: idempotent answer stored in the state DB and audited; wiring into the loop lands in Phase 2 |

Attention states are derived in `attention_state()` from facts only: `urgent` (open urgent question or blocked row),
`error` (stale heartbeat on a running row), `steer` (open steer question), `active` (fresh running worker), `idle`.
The UI backs every state with colour + shape/glyph + words, shows the attention rail, and keeps grid order stable
(localStorage order, drag to reorder). No caller-path file read was added: artifacts are allowlisted and confined.

Blocked rows carry actionable detail (`blocked_detail` in the snapshot and room): `classify_blocker()` turns the
stored review reason into a kind/label/action/link — `Needs merge` (with the PR URL and `Merge PR #N` link),
`Needs answer`, `Gate failed`, `Scope blocked`, or `Needs review`. The tile line and room Now card show the blocked
row id and action instead of only a count. Queued room messages show an immediate acknowledgement (and the last
manager-loop cycle age from `logs/manager-loop.log` in the room's `manager` field) until the loop drains them.

Refusals built in: no `MANAGER_TOKEN` and no device registry means it will not start; a non-loopback host needs
`MANAGER_ALLOW_NONLOOPBACK=1` on purpose.

## One-time pairing codes (added 2026-12-20)

A phone pairs by scanning a QR payload instead of pasting a long-lived token. The desk mints a short, random,
URL-safe code (11 chars from 64 bits of `secrets.token_urlsafe(8)`) with a TTL and a label; only the code's
SHA-256, its expiry and its label are stored in `%LOCALAPPDATA%\omp\manager-pair-codes.json` (override:
`MANAGER_PAIR_CODES`). The plaintext code is printed once and never written to disk, so a copy of the registry
cannot be exchanged.

The desk command prints the payload as JSON:

```
python tools\manager.py --pair-code [--label L] [--days N] [--ttl S] [--base URL]
```

```json
{
 "code": "<urlsafe code>",
 "label": "phone",
 "ttl": 300,
 "days": 365,
 "exp": 1790000000,
 "base": "http://100.83.169.1:8765",
 "url": "fleetcontrol://pair?base=http%3A%2F%2F100.83.169.1%3A8765&code=<code>&exp=1790000000"
}
```

- `--ttl` is how long the code stays live in seconds (default `300`); `exp` is the unix expiry time carried in the
  QR URL.
- `--days` is the lifetime of the device token the exchange issues (default `365`; `0` means no expiry).
- `--label` names the pairing and seeds the device id.
- `--base` defaults to `MANAGER_PUBLIC_BASE` when set, else `http://<tailnet-ip>:8765` via `tailscale ip -4`,
  else `http://127.0.0.1:8765`. The base is percent-encoded in `url`, which has the
  `fleetcontrol://pair?base=...&code=...&exp=...` shape the Android `QrPairing` parser reads.

The exchange is the one unauthenticated POST:

```
POST /pair
Content-Type: application/json

{"code": "<scanned code>"}
```

On a live, unused code it issues a new device token in the existing token registry (the value is returned once;
only its hash is stored), consumes the code atomically under a lock, and answers:

```
200 {"token": "<token>", "device": "<id>", "expires": "<iso or null>"}
```

The device id is derived from the code's label (letters, digits, dot, dash, underscore after sanitising); if that
id already has a token, it falls back to the first free `paired-<n>`. Subsequent calls use that token with
`Authorization: Bearer <token>` exactly like any other device token.

Failure modes, all `{"error": "..."}` and none with a token:

| condition | status | error |
|---|---|---|
| missing or non-string `code`, or non-object body | 400 | `a pairing code is required` / `the body is a JSON object` |
| unknown or wrong code | 403 | `unknown or wrong pairing code` |
| code already exchanged | 409 | `pairing code already used` |
| code past its `exp` | 410 | `pairing code expired` |
| more than 10 attempts per minute from one source address | 429 | `too many pairing attempts from this address` |
| pairing registry unreadable | 500 | `the pairing code registry is unreadable` |

`/pair` is rate-limited per source address (10/min, separate from the per-device verb budget), and the code is
single use: the second exchange of the same code is refused. `manager.py --selftest` pins all five cases: token
yielded and working, single use, expired refused, wrong refused, and the pairing registry storing only a hash.


## The transport

**Tailscale on both ends** is the recommendation: zero inbound ports, device identity and ACLs, and a real HTTPS
certificate for `<host>.<tailnet>.ts.net`, so an APK needs no self-signed pinning.

| option | verdict |
|---|---|
Tailscale (+ the five verbs) | **safest**: a stolen phone can queue a row, not run a command |
Cloudflare Tunnel + Access | safe; traffic crosses a third party, and the APK must carry an Access token |
Telegram/Matrix bot adapter | safest *interface*: no APK, same seven verbs behind a chat - but it needs a bridge process holding a bot token **and** the manager token, so it is two secrets and code that does not exist yet, not a zero-secret first step |
RDP over the tailnet | for a rare eyeball at a GUI; no third-party screen agent, no forwarded 3389 |
RustDesk | last resort, self-hosted relay, 2FA + permanent password deliberate; it hands over the whole desktop |
port-forwarded SSH/RDP, ngrok without auth | never |

## Rules for a custom APK

1. **No long-lived secrets in the APK.** No DeepSeek key, no YouTube profile, no Google cookies - those stay on the box.
2. The APK holds a **per-device token** (submit/read), revocable, expiring, kept in Android Keystore.
3. Talk only to the manager over TLS; the tailnet supplies the certificate.
4. **Revocation is per device, and it takes effect on the next request** (measured 2026-12-06). Tokens live in a
   registry at `%LOCALAPPDATA%\omp\manager-tokens.json` - a hash per device, a created date, an optional expiry and a
   revocation stamp - and the service re-reads it when its mtime moves:

   ```
   python tools\manager.py --issue phone --label "S23" --days 365   # prints the value once, stores its SHA-256
   python tools\manager.py --list                                   # who exists, and whether each is live
   python tools\manager.py --revoke phone                           # that device's next request is a 401
   ```

   The registry holds no plaintext token, so a copy of it grants nothing. The verbs are unchanged; only the
   caller's identity is. Before this, `MANAGER_TOKEN` was read once at `--serve`, so revoking one phone meant
   restarting the service for every device - the reason this exists. The legacy single token is still honoured **only
   when no registry exists**, and `manager-start.ps1` stops minting it the moment one does.

## Why not just "expose the harness"

Because the whole week's evidence says a login screen is not a boundary. The manager's verbs are the boundary: the
worst a compromised phone reaches is a row a person would unblock at 3 am, or a row spec it files - and both writes are
recorded with the device and a timestamp. A filed row is text an agent worker will read, so treat a token as write
access to the queue rather than as a read-only key.

## Running it as a service (measured 2026-12-05)

```powershell
powershell -NoProfile -File tools/manager-start.ps1                       # 127.0.0.1:8765
powershell -NoProfile -File tools/manager-start.ps1 -Address 100.x.y.z    # the tailnet interface
powershell -NoProfile -File tools/manager-stop.ps1
```

The parameter is `-Address`. There is no `-TailnetAddress`; passing it is a binder error, so a note that says
`-TailnetAddress 100.x.y.z` is a note that has never been run. The script sets `MANAGER_ALLOW_NONLOOPBACK=1` itself for
any host other than loopback, which is the flag `manager.py` refuses to start without.

**Do not bind a logon task to `100.x` without a delay.** At logon the Tailscale interface may not be up yet, the bind
fails, and `manager-start.ps1` exits 1 - the surface is then down exactly when the phone expects it. A 30 s trigger
delay (or a retry loop) is the difference between a service and a race.

The token is created once in `%LOCALAPPDATA%\omp\manager-token`, ACL-restricted to the account (`icacls` shows the one
`kevin:(R)` entry), printed once on creation and never logged. Smoke against the live process:

| request | result |
|---|---|
`GET /repos` with no token | **401** |
`GET /repos` with the token | **200** |
`GET /exec` with the token | **404** |
`GET /report` | the per-repo last round, including a zero round's reason: `nothing runnable (blocked=1, done=10)` |

That last line is the point of the whole exercise: the phone sees the same sentence the log carries, and the sentence
says *why*, because a zero with no reason is how an hour of idling went unnoticed.

## The browser client (added 2026-12-07)

`GET /` serves a self-contained page. It holds no data and no token: the person pastes a device token into a password
field, the page keeps it in `sessionStorage`, and every API call then sets `Authorization: Bearer <token>` itself. The
page is one composer at the top - the repository picker, a full-width "what needs doing" textarea, and a "what proves
it is done" textarea - then the queue for the selected repository. The first line of the work text becomes the row's
title (so one input is enough), and the repository picker is the only context that decides which queue the row joins:
the loop has one worker per claimed row, not a worker per form, so there is nothing per-worker to choose. `+ New`
resets and focuses the composer. The target is chosen from context - `?repo=<name>` in the URL, else the last repository
used, else the first - and a repository named in the work text is offered as a `use <repo>` button. It is never selected
automatically: a wrong inference commits a row into the wrong queue, and undo is a git revert.

That closes the gap measured on 2026-12-05, when the surface had no person-facing client:

| client-shaped request | result |
|---|---|
`GET /repos?token=<token>` | **401** |
`GET /repos` with HTTP Basic `-u x:<token>` | **401** |
`GET /repos` with `Authorization: Bearer nope` | **401** |

Those refusals are unchanged, and they are why the page exists: a browser cannot attach a header by navigating, so the
token is pasted once and the page's own `fetch` calls carry it. No token in the URL, no cookie, no server-side session.
The page is plain HTML and JavaScript with no external resource, so it works over the tailnet's plain HTTP and does not
need a CDN or a build step.

## Who may reach the port (measured 2026-12-05)

Two different controls get conflated here; they are not interchangeable.

**Windows firewall scopes by address, never by user.** There is no such thing as "an ACL so only my user can reach
this host on port 8765". The strongest it can express is the tailnet's CGNAT range:

```powershell
New-NetFirewallRule -DisplayName "manager 8765 tailnet only" -Direction Inbound -Protocol TCP `
  -LocalPort 8765 -RemoteAddress 100.64.0.0/10 -Action Allow
```

**Identity is a tailnet grant, and the default policy is allow-all.** Until a grant narrows `dst` to that node and
`src` to that user, every device of every invited member reaches port 8765 and gets a 401 only because the token still
holds. Defence in depth, not authorisation:

```json
{"grants":[{"src":["autogroup:member"],"dst":["tag:kevin-pc:8765"],"ip":["tcp"]}]}
```

Tailscale also issues a real certificate for `<host>.<tailnet>.ts.net`, so TLS needs no self-signed pinning by the APK;
plain `http://100.x:8765` is inside WireGuard, which is the point of using the tailnet at all.

## State of the rollout (2026-12-05)

| step | state |
|---|---|
manager + token + seven verbs + browser page, loopback | done 2026-12-07, selftest 30/30 PASS; 2026-12-13 added `comment`; 2026-12-14 steering guardrails and 64-check selftest, pid alive |
Tailscale on the box | installed - the live manager is bound to `100.83.169.1` (2026-12-07) |
Tailscale on the phone, same tailnet | Kevin's step; it is the sign-in that decides disclosure |
Bind to the tailnet address | done - `manager.py --serve --host 100.83.169.1` (2026-12-07) |
Firewall rule scoped to `100.64.0.0/10` | needs the elevated shell |
Tailnet grant narrowed to one user | admin console, not a local step |
Logon task with a 30 s delay | not created |
First client | the browser page at `GET /` (2026-12-07); the APK is still not built |
