# An unblock is refused while its block holds (2026-12-14)

Row `an-unblock-is-refused-while-its-block-holds`. Branch `plan/an-unblock-is-refused-while-its-block-holds`.

Measured 2026-12-13: the manager's `unblock()` flipped any blocked row to pending with no test of whether the block
still held. A phone tap on iimage's `the-rename-undo-check-clicks-the-row-it-now-wears` (blocked because
`scripts/isolated.ps1 -SplitOnly` exits 101 at master) therefore spent a 30-45 minute round to reproduce the same red
base and block again. The verb now measures the row's acceptance at the clean trunk before it writes.

## What changed

`tools/manager.py`:

- `unblock()` refuses a row whose status is not `blocked` (pending, running and done are refused by name) and writes
  nothing.
- The block reason is read from `plan_rows.result_note`. A scope/declaration reason (`declaration` or `scope`) is
  refused untouched before any command runs, naming `scope/declaration` and the recorded reason. Any other recorded
  non-acceptance reason is refused by name with that reason. A row with no recorded reason or one naming a red
  acceptance is measured.
- The row's spec is read from `docs/rows/<id>.json` (else a `docs/PLAN.json` task entry), and the first runnable
  command is extracted with the same shapes plan-loop's `Get-AcceptanceCommand` accepts: `powershell`/`pwsh`
  `-NoProfile -File <script>.ps1 [flags]`, or a bare runner (`cargo`, `node`, `python`, `pytest`, ...) plus its flags
  and paths, stopping at the first prose word (`must`, `and`, `then`, ...). A prose-only acceptance is refused naming
  the acceptance.
- The command runs in a throwaway git worktree detached at trunk `HEAD` (`git worktree add --detach`, removed and
  pruned in `finally`), so the measurement is at the clean trunk and never in the dirty working tree.
- Exit non-zero: refused with the command and its first failing line (first line matching `FAIL`, `CHECK FAILED` or
  `gate:`, else the last non-empty line), the row stays `blocked`, and no audit row is written.
- Exit 0: the row is set to `pending` (owner, claimed and finished cleared), one audit row is written under the
  calling device with the measurement in its note, and the answer carries `measurement` and `trunk`.
- HTTP: refusal is 409, unknown row 404, success 200. `tools/manager-mcp.py` calls the same `unblock()` and keeps its
  dict answer.

## Measurements (2026-12-14)

### `python tools/manager.py --selftest`

Exits 0 with 45 PASS lines and no FAIL. The new or replaced unblock cases:

```
PASS unblock flips a blocked row to pending when its acceptance is green at the clean trunk code=200 {'ok': True, 'changed': True, 'status': 'pending', 'command': 'python tools/gate_green.py', 'measurement': 'acceptance exit 0 at clean trunk 3e0732a4c5bb: python tools/gate_green.py', 'trunk': '3e0732a4c5bb'}
PASS a repeated unblock writes nothing and is refused because the row is no longer blocked code=409 {'ok': False, 'refused': True, 'status': 'pending', 'error': 'refused: row a-blocked-row is pending, not blocked'}
PASS an unblock of a row that is not blocked is refused code=409 {'ok': False, 'refused': True, 'status': 'pending', 'error': 'refused: row a-pending-row is pending, not blocked'}
PASS an unblock is refused while the acceptance is still red at the clean trunk, answering the failing line and leaving the row blocked code=409 status=blocked {'ok': False, 'refused': True, 'status': 'blocked', 'command': 'python tools/gate_red.py', 'exit': 1, 'failing_line': 'FAIL: the red gate is still red', 'trunk': '3e0732a4c5bb', 'error': 'refused: the acceptance command is red at the clean trunk 3e0732a4c5bb: exit 1 - python tools/gate_red.py :: FAIL: the red gate is still red'}
PASS an unblock of a scope/declaration block is refused by name and leaves the row blocked code=409 status=blocked {'ok': False, 'refused': True, 'status': 'blocked', 'error': 'refused: row a-scope-row is blocked for scope/declaration, not a red acceptance: 2 file(s) outside the declaration: spec\\sdk\\export-test.mjs'}
PASS the write is audited once, under the device that made it who='manager/selftest-phone' rows=1
```

The fixture commits `tools/gate_green.py` (prints `PASS: the gate is green`, exits 0) and `tools/gate_red.py` (prints
`FAIL: the red gate is still red`, exits 1) with four row specs, so each measurement runs against a clean git trunk.

### Command extraction against real row specs

```
the-rename-undo-check-clicks-the-row-it-now-wears => 'powershell -NoProfile -File scripts/isolated.ps1 -SplitOnly'
c2-4-register-the-export-guard => 'node spec/sdk/export-test.mjs'
an-unblock-is-refused-while-its-block-holds => 'python tools/manager.py --selftest'
```

### `python tools/check-docs.py --root .`

```
check-docs: 184 markdown file(s) under C:\Users\kevin\harness-lab-work\an-unblock-is-refused-while-its-block-holds
check-docs: ok
```

Exit 0.

## Limits and edges

- Acceptance timeout is 300 s (`ACCEPTANCE_TIMEOUT`); a timeout is a refusal naming the timeout, and the row stays
  blocked.
- The clean-trunk worktree holds tracked files only. A gate that needs an untracked dependency store reports missing
  files there and is refused (not linked), because the manager has no dependency-store step.
- A row whose `result_note` is empty is measured against its acceptance; a recorded non-acceptance reason (scope,
  declaration, timeout, merge failure, ...) is refused before any command runs.
- A refusal writes nothing to `plan_rows` or `manager_audit`, so retrying it is safe.
