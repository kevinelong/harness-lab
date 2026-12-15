# A cycle can unblock a row from the desk CLI (2026-12-14)

Row `the-unblock-is-reachable-from-the-desk-cli`. Branch
`plan/the-unblock-is-reachable-from-the-desk-cli`.

Measured 2026-12-13 15:46 by the manager cycle: it unblocked iimage's
`the-rename-undo-check-clicks-the-row-it-now-wears` with
`python -c 'import manager; manager.unblock(...)'` because `tools/manager.py` exposed `--say` and `--status`
while `unblock` existed only as a Python function and an HTTP verb.

## What changed

`tools/manager.py`:

- `--unblock <repo>` is a desk CLI verb beside `--say`: it resolves the repository from `ROOTS` or a directory path,
  takes `--row` and `--text` (stdin when `--text` is absent and stdin is not a tty), calls `unblock(root, row, note,
  'desk/<user>')` and prints one JSON object. Exit code is 0 when `ok` is true, 1 otherwise.
- A repeat call on a row that is already `pending` answers `{"ok": true, "changed": false, "status": "pending", ...}`
  and writes nothing, so a retrying script is safe; the HTTP `POST /repos/<repo>/unblock` refusal (`409`, `ok: false`,
  `refused: ... not blocked`) is unchanged.
- An unknown row's error now names the id (`no such row: <id>`); the HTTP handler matches the `no such row` prefix
  for its 404.
- Selftest gains a fifth fixture row (`a-cli-row`, blocked with a green acceptance) and three subprocess cases:
  CLI unblock flips it to pending; a repeated CLI unblock prints `changed: false` and leaves it pending; an unknown
  row prints `ok: false` with the row id in `error` and exits nonzero.

## Measurements

`python tools/manager.py --selftest` after the last edit: exit **0**, all PASS. The new cases:

```
PASS the CLI unblock flips a blocked row whose acceptance is green at the clean trunk code=0 out='{"ok": true, "changed": true, "status": "pending", "command": "python tools/gate_green.py", "measurement": "acceptance exit 0 at clean trunk 923250f16f05: python tools/gate_green.py", "trunk": "923250f16f05"}\n' err=''
PASS a repeated CLI unblock prints changed false and leaves the row pending code=0 out='{"ok": true, "changed": false, "status": "pending", "note": "row a-cli-row is already pending; nothing written"}\n'
PASS an unknown row names itself and exits nonzero from the CLI code=1 out='{"ok": false, "error": "no such row: no-such-cli-row"}\n' err=''
```

The HTTP unblock cases still pass unchanged (`409` on repeat/not-blocked/red/scope, one audited write).
