# Evidence - market-sweep-rows-name-runnable-gates (2026-12-31)

Row: `docs/rows/market-sweep-rows-name-runnable-gates.json`

## Why

Measured 2026-12-31 (Q83 in `docs/QUESTIONS-2026-12-31.md`): the 18:30 market-sweep round filed
three rows in `docs/market/2026-12-31.md` with prose acceptance and no gate script, so
`run-plan.ps1 -Preflight -DryRun` answered
`claude-bridge-keeps-usage-across-zero-chunks unclassified - the acceptance names no command`.
The 19:00 cycle authored `tools/gate-claude-bridge-usage.py` and rewrote that row by hand; the
other two rows (`a-skipped-record-is-not-counted-as-checked`, `git-fixtures-clear-inherited-git-config`)
landed with prose acceptance and no gate of their own.

## What changed

- `docs/rows/a-skipped-record-is-not-counted-as-checked.json`: acceptance now opens with
  `python tools/gate-skipped-record-counts.py must exit 0: ...` and names what the gate drives.
- `docs/rows/git-fixtures-clear-inherited-git-config.json`: acceptance now opens with
  `python tools/gate-git-fixtures-identity.py must exit 0: ...` and states the env the gate runs.
- `tools/gate-skipped-record-counts.py` (new): imports `tools/check-comments.py` to check
  `MIN_ROWS = 3` and that `judge_record` returns `judged=False` below `MIN_ROWS` and `judged=True`
  at or above it, then drives the real CLI on a two-row record (`0 record(s) checked, 1 skipped`,
  `nothing judged`, no `check-comments: ok`, exit 0), a mixed healthy+two-row directory
  (`1 record(s) checked, 1 skipped`, `ok`, exit 0), a top-only three-row record (exit 1), and
  `--selftest` (exit 0).
- `tools/gate-git-fixtures-identity.py` (new): runs the eight fixture selftests named by the row
  with `GIT_AUTHOR_NAME=foreign-actor`, `GIT_AUTHOR_EMAIL=foreign@example.com`,
  `GIT_COMMITTER_NAME=foreign-committer`, `GIT_COMMITTER_EMAIL=foreign-committer@example.com`,
  `GIT_CONFIG_PARAMETERS="'commit.gpgsign=true'"`; a control `git var GIT_AUTHOR_IDENT` proves
  the foreign identity reaches git before the selftests run.
- `tools/gate-market-rows-runnable-gates.py`: parses the numbered ids in the 'Rows filed' section
  of `docs/market/2026-12-31.md`, requires each row spec's acceptance to open with
  `python tools/gate-<name>.py must exit 0`, requires the named gate to exist under `tools/`,
  requires the two rewritten rows (and the claude-bridge row) to name their expected gates, and
  runs each unique gate once requiring exit 0.

## Measured after the last edit (2026-12-31)

```
$ python tools/gate-skipped-record-counts.py
PASS  MIN_ROWS is 3 (got 3)
PASS  judge_record marks a two-row record as skipped, not judged (got ok=True judged=False)
PASS  judge_record marks a three-row low-tail record as judged (got ok=True judged=True)
PASS  two-row record exits 0 (exit 0)
PASS  two-row record prints checked 0 and skipped 1 (...)
PASS  a skip-only run prints nothing judged and not ok (...)
PASS  a skipped record is not counted as checked
PASS  mixed healthy+two-row directory prints checked 1, skipped 1 and ok with exit 0 (...)
PASS  a top-only record still fails exit 1 (...)
PASS  check-comments.py --selftest exits 0 (exit 0: check-comments: selftest ok (14 cases))
gate: OK - a record skipped for too few rows is named skipped, not counted in the checked total
rc=0 (1.4 s)
```

```
$ python tools/gate-git-fixtures-identity.py
PASS  control: GIT_AUTHOR_NAME=foreign-actor reaches git (got 'foreign-actor <foreign@example.com> ...')
PASS  claim-vs-git.py --selftest exits 0 under the hostile git environment (exit 0, 1.1s)
PASS  check-pushed-claims.py --selftest exits 0 under the hostile git environment (exit 0, 3.2s: selftest: 5/5)
PASS  gate-nightly-stale-trunk.py exits 0 under the hostile git environment (exit 0, 3.3s: 5/5 checks passed)
PASS  gate-pushed-claim-checker.py exits 0 under the hostile git environment (exit 0, 4.5s: gate: OK ...)
PASS  gate-row-acceptance.py exits 0 under the hostile git environment (exit 0, 8.7s: gate: 5 check(s), 0 failed)
PASS  manager.py --selftest exits 0 under the hostile git environment (exit 0, 7.8s)
PASS  rounds.ps1 -StopSelfTest exits 0 under the hostile git environment (exit 0, 3.0s: selftest: PASS ...)
PASS  test-rounds-views.ps1 exits 0 under the hostile git environment (exit 0, 2.8s: views-test: PASS ...)
gate: OK - all eight fixture selftests exit 0 under a foreign identity and commit.gpgsign=true
rc=0 (34.8 s)
```

```
$ python tools/gate-market-rows-runnable-gates.py
PASS  the 'Rows filed' section names at least three rows (got ['a-skipped-record-is-not-counted-as-checked', 'claude-bridge-keeps-usage-across-zero-chunks', 'git-fixtures-clear-inherited-git-config'])
PASS  row a-skipped-record-is-not-counted-as-checked acceptance opens with 'python tools/gate-<name>.py must exit 0' (...)
PASS  row a-skipped-record-is-not-counted-as-checked names its gate gate-skipped-record-counts.py (...)
PASS  gate tools/gate-skipped-record-counts.py exists for row a-skipped-record-is-not-counted-as-checked
PASS  gate tools/gate-skipped-record-counts.py exits 0 on this tree (exit 0: gate: OK ...)
PASS  row claude-bridge-keeps-usage-across-zero-chunks acceptance opens with 'python tools/gate-<name>.py must exit 0' (...)
PASS  row claude-bridge-keeps-usage-across-zero-chunks names its gate gate-claude-bridge-usage.py (...)
PASS  gate tools/gate-claude-bridge-usage.py exists for row claude-bridge-keeps-usage-across-zero-chunks
PASS  gate tools/gate-claude-bridge-usage.py exits 0 on this tree (exit 0: gate: OK ...)
PASS  row git-fixtures-clear-inherited-git-config acceptance opens with 'python tools/gate-<name>.py must exit 0' (...)
PASS  row git-fixtures-clear-inherited-git-config names its gate gate-git-fixtures-identity.py (...)
PASS  gate tools/gate-git-fixtures-identity.py exists for row git-fixtures-clear-inherited-git-config
PASS  gate tools/gate-git-fixtures-identity.py exits 0 on this tree (exit 0: gate: OK ...)
PASS  this gate does not call itself through the rows it checks
gate: OK - every row the 2026-12-31 market sweep filed names a gate that exists and exits 0
rc=0 (41.2 s)
```

Both rewritten row specs parse and `manager._acceptance_command(acceptance)` extracts:
`a-skipped-record-is-not-counted-as-checked -> python tools/gate-skipped-record-counts.py`,
`git-fixtures-clear-inherited-git-config -> python tools/gate-git-fixtures-identity.py`,
`claude-bridge-keeps-usage-across-zero-chunks -> python tools/gate-claude-bridge-usage.py`.

## Not done / limits

- The 2026-12-31 gate seeded by the claim commit was replaced by the fuller version above (per-row
  PASS lines, expected-gate mapping, self-recursion guard); the row's acceptance command is unchanged.
- No version bump: this repository states no version.
