# One-time pairing code minted by the manager and exchanged for a device token (2026-12-20)

Row `manager-pairing-code-exchange`. Branch `plan/manager-pairing-code-exchange`.

## What changed

`tools/manager.py`:

- `--pair-code [--label L] [--days N] [--ttl S] [--base URL]` mints an 11-char URL-safe one-time code
  (`secrets.token_urlsafe(8)`, 64 bits), stores only its SHA-256 with expiry, label and token-days in
  `%LOCALAPPDATA%\omp\manager-pair-codes.json` (override `MANAGER_PAIR_CODES`), and prints JSON carrying
  `url` in the `fleetcontrol://pair?base=<percent-encoded>&code=<code>&exp=<unix seconds>` shape the Android
  `QrPairing` parser reads.
- Default base: `MANAGER_PUBLIC_BASE` when set, else `http://<tailscale ip -4>:8765`, else
  `http://127.0.0.1:8765`. Default code TTL 300 s; default issued-token life 365 days (`--days`).
- Unauthenticated `POST /pair` with `{"code":"..."}`: rate-limited per source address (10/min, keyed `pair:<ip>`
  in the same `Tokens.allow` limiter), exchanges a live unused code atomically under `_PAIR_LOCK` for a device
  token in the existing token registry (hash stored only; device id derived from the label or `paired-<n>`),
  marks the code used, and answers `200 {"token","device","expires"}`.
- Refusals: 400 missing code / non-object body, 403 unknown or wrong code, 409 already used, 410 expired,
  429 rate limit, 500 unreadable pairing registry; none carries a token.
- `Tokens._refresh` now keys on `(st_mtime_ns, st_size)` so a token registry rewrite inside the same coarse
  timestamp tick still reloads.

`tools/gate-pairing-code.py` was unchanged (it already gated this row). `docs/REMOTE-ACCESS.md` documents the
CLI, payload, `POST /pair` contract and failure table; `README.md` notes the pairing entry point.

## Measurements (2026-12-20)

- `python tools/gate-pairing-code.py` -> exit 0:
  `gate-pairing-code: PASS - pairing code exchange is one-time, expiring and hashed at rest`.
- `python tools/manager.py --selftest` -> exit 0, **108 PASS lines, no FAIL** (was 102 PASS before this row).
  Pairing lines:

```
PASS a pairing code exchange yields a working device token code=200 device='selftest-pair' token_len=43 use=200
PASS a pairing code is single use code=409 body={'error': 'pairing code already used'}
PASS an expired pairing code is refused code=410 body={'error': 'pairing code expired'}
PASS a wrong pairing code is refused code=403 body={'error': 'unknown or wrong pairing code'}
PASS the pairing code registry stores only a hash records=2
PASS the pairing endpoint is rate-limited per source address codes=[403, 403, 403, 403, 403, 403, 429, 429, 429, 429, 429, 429]
```

- CLI smoke with a temp `MANAGER_PAIR_CODES`:
  `python tools/manager.py --pair-code --label 'Phone S23' --ttl 120 --days 30 --base http://100.83.169.1:8765`
  printed `url: fleetcontrol://pair?base=http%3A%2F%2F100.83.169.1%3A8765&code=iJQkRbqMu1Y&exp=1797795179`;
  the registry held only `hash`, `label`, `expires`, `days`, `created`, `used` and grep confirmed the plaintext
  code was absent. Default base on this box resolved to `http://100.83.169.1:8765` via `tailscale ip -4`.
- `python tools/check-docs.py --root .` -> exit 0, `check-docs: ok` (285 markdown files).

## Limit

The running service on `100.83.169.1:8765` was not restarted; verification is through the selftest, the CLI and
the gate in this worktree.
