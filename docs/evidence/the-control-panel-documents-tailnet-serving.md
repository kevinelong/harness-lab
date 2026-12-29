# Evidence: Fleet Control tailnet serving docs (2026-12-29)

Row: `the-control-panel-documents-tailnet-serving`

Task: write `docs/CONTROL-PANEL-TAILNET.md` describing the mechanics that
already exist in `tools/manager.py` - loopback default, non-loopback bind
guard, per-device token and pairing flow, `SAFE_VERBS`, and who provides TLS -
with commands measured on this box.

## What changed

- Added `docs/CONTROL-PANEL-TAILNET.md`: loopback default `127.0.0.1:8765`,
  the `MANAGER_ALLOW_NONLOOPBACK=1` guard and its refusal message,
  `tailscale ip -4`, `--issue` / `--list` / `--revoke` / `--rotate`,
  `--pair-code` and the `fleetcontrol://pair` payload, `MANAGER_PUBLIC_BASE`,
  `MANAGER_TOKEN` as the legacy shared secret, `Authorization: Bearer`,
  `tailscale serve` as the TLS front (manager.py serves plain HTTP), and the
  `SAFE_VERBS` boundary (`repos, rows, last, report, unblock, add, comment` -
  no shell verb).
- Added this evidence file.
- `tools/gate-control-tailnet-doc.py` unchanged (already committed on trunk);
  it passes against the new docs and still finds the mechanics in
  `tools/manager.py`.

No change was made to `tools/manager.py`; the doc records what is implemented.

## Measurements (all on this worktree, 2026-12-29)

A temporary `MANAGER_TOKENS` and `MANAGER_PAIR_CODES` directory was used for
every probe below so the real `%LOCALAPPDATA%\omp` registries were untouched.

### Tailnet address

```
$ tailscale ip -4
100.83.169.1
exit=0
```

### Guarded non-loopback bind (no MANAGER_ALLOW_NONLOOPBACK)

```
$ python tools/manager.py --serve --host 100.83.169.1 --port 8765
refusing to bind 100.83.169.1 without MANAGER_ALLOW_NONLOOPBACK=1 (tailnet address recommended)
exit=1
```

### Non-loopback bind with MANAGER_ALLOW_NONLOOPBACK=1

```
$ MANAGER_ALLOW_NONLOOPBACK=1 python tools/manager.py --serve --host 100.83.169.1 --port 18766
manager on http://100.83.169.1:18766 verbs=repos,rows,last,report,unblock,add,comment
auth: 1 device token(s): phone-probe
$ curl -H "Authorization: Bearer $TOKEN" http://100.83.169.1:18766/repos
http=200
# process was still alive after the probe (bind succeeded), then stopped; probe exit 0
```

The bind and request completed with exit 0; the service was then stopped.

### Loopback default serve and auth/verb boundary

```
$ python tools/manager.py --serve --port 18765      # default host 127.0.0.1
manager on http://127.0.0.1:18765 verbs=repos,rows,last,report,unblock,add,comment
$ curl -H "Authorization: Bearer $TOKEN" http://127.0.0.1:18765/repos
http=200
$ curl http://127.0.0.1:18765/repos                # no token
{"error": "unauthorised"} http=401
$ curl -H "Authorization: Bearer $TOKEN" http://127.0.0.1:18765/shell
{"error": "not a verb this surface has", "verbs": ["repos", "rows", "last", "report", "unblock", "add", "comment"]} http=404
```

### Token issue, list, revoke, rotate

```
$ python tools/manager.py --issue phone-test --days 7
device phone-test issued - shown once, stored as a hash:
<token omitted>
registry: .../tokens.json
exit=0
$ python tools/manager.py --list
phone-test           phone-test               created 2026-12-29T08:44:53  expires 2027-01-05T08:44:53  live
exit=0
$ python tools/manager.py --revoke phone-test
revoked phone-test
exit=0
$ python tools/manager.py --issue phone-test
phone-test already has a token; --rotate replaces it and revokes the old value
exit=1
```

Measured live against the running service:

```
old token after rotate: 401
new token after rotate: 200
```

### Pairing (`--pair-code` / `fleetcontrol://pair` / POST /pair)

```
$ python tools/manager.py --pair-code --label phone-probe --base http://100.83.169.1:8765
{
 "code": "...",
 "label": "phone-probe",
 "ttl": 300,
 "days": 365,
 "exp": ...,
 "base": "http://100.83.169.1:8765",
 "url": "fleetcontrol://pair?base=http%3A%2F%2F100.83.169.1%3A8765&code=...&exp=..."
}
exit=0
```

Live exchange at `POST /pair` on the loopback test server:

```
pair payload: fleetcontrol://pair?base=http%3A%2F%2F127.0.0.1%3A18767&code=...&exp=...
exchange 1: http=200 device=phone-pair token_len=43
exchange 2 same code: http=409 body={"error": "pairing code already used"}
```

### Who provides TLS

`tools/manager.py` contains no TLS listener or certificate code; the serve log
prints `manager on http://...` and the client probes above are plain HTTP.
`tailscale serve --help` on this box documents exposing a local HTTP server on
the tailnet:

```
USAGE
  tailscale serve <target>
...
EXAMPLES
  - Expose an HTTP server running at 127.0.0.1:3000 in the background:
    $ tailscale serve --bg 3000
```

So TLS is provided by `tailscale serve` (Tailscale-issued HTTPS for the
`*.ts.net` name proxying to loopback) or another TLS-terminating proxy; the
doc names this boundary.

## Checks run after the last edit

```
$ python tools/gate-control-tailnet-doc.py
gate: OK - Fleet Control tailnet serving instructions name the real bind guard, token flow and TLS boundary
(gate exit=0)

$ python tools/check-docs.py --root .
check-docs: ... markdown file(s) under .
check-docs: ok
(exit=0)
```
