# A row the store holds but the view lacks is named before the fleet plans

Task: `the-fleet-sees-a-row-its-view-hides`
Date: 2026-12-14
Files: `tools/rounds.ps1`, `tools/test-rounds-views.ps1`, this evidence file.

## Why

Measured 2026-12-13, three times in one day, each hand-diagnosed:

- `model-pack-safety`'s view said 1 pending row its store had done, and `freecad-keeper`'s
  view said 3 pending its store had done - both made the fleet plan work that did not exist.
- `fc` kept six row specs its store had never imported, so `rounds.ps1` called it
  "no pending row" while six files sat in `docs/rows`.

`docs/PLAN.json` is generated from the rows and the store, and nothing regenerates it:
`plan-status.ps1 -Regenerate` fixes a stale view and `plan-state.ts sync` imports a missing
spec, but neither runs by itself. The failing direction that costs work is a view that lacks
a row the store holds: it is invisible to the planner, and the driver's own count (which reads
the store) disagrees with the fleet's count with nobody comparing them.

## What changed

`tools/rounds.ps1`, in the per-project pre-flight:

- Reads the view's task ids once (`docs/PLAN.json`), treating a missing or unparseable view
  as listing nothing.
- In the split shape (`docs/rows` present), the store dump now also accounts for row specs
  the store has never imported: each takes the view's status when the view names it, or
  `pending` otherwise - what a `sync` would enter. Without this the dump alone called `fc`
  "no pending row" while six specs sat in `docs/rows`.
- Compares the pending rows the store holds against the ids the view lists. When the view
  lacks any pending row, it prints before planning:

  ```
  view-lacks-row - <name> (<path>): docs/PLAN.json does not list pending row(s) the store holds: <ids>; the store is the record and the fleet plans from it
  ```

  The store still decides whether the project is planned (the row counts as pending and the
  round is planned); the line names the repository and every missing row, and a project whose
  view agrees with its store is unchanged.

`tools/test-rounds-views.ps1` (new) builds two throwaway split-ledger repositories in `%TEMP%`
and drives `tools/rounds.ps1` against each:

1. **View omits a pending store row** - one row spec committed, `plan-state.ts sync` seeds the
   store as pending, and `docs/PLAN.json` lists a different row. `rounds.ps1 -DryRun` must
   exit 0, print exactly one `view-lacks-row` line naming the repository and the missing row,
   plan the one pending row from the store (`would run`), and never report "no pending row".
   The view file is unchanged (the fix names it rather than rewriting it).
2. **View agrees with the store** - the view is regenerated from the rows and store. A round
   through a stub runner must exit 0, reach the runner, print no `view-lacks-row` line, report
   `round finished, exit 0`, and leave the view unchanged.

## Measured

`powershell -NoProfile -File tools/test-rounds-views.ps1` (3.13 s), exit 0:

```
fixture 1 (store holds a pending row the view does not list, -DryRun):
view-lacks-row - fixture-missing-view (C:\Users\kevin\AppData\Local\Temp\rounds-views-test-6aa91468\fixture-missing-view): docs/PLAN.json does not list pending row(s) the store holds: row-the-view-hides; the store is the record and the fleet plans from it
2026-12-14T07:30:18 fixture-missing-view: 1 pending row(s), trunk master, test 'cmd /c exit 0'

ran - fixture-missing-view: would run
rounds: 1 ran, 0 skipped, 0 failed, 1 min per round, 1 row(s) per project
fixture 2 (view agrees with the store, a round through a stub runner):
2026-12-14T07:30:20 fixture-agreeing-view: 1 pending row(s), trunk master, test 'cmd /c exit 0'

ran - fixture-agreeing-view: round finished, exit 0
rounds: 1 ran, 0 skipped, 0 failed, 1 min per round, 1 row(s) per project
views-test: PASS - a pending row the store holds but docs/PLAN.json lacks was named by repository and row without reporting 'no pending row'; a fixture whose view agrees with its store still ran unchanged
```

Existing self-tests after the change (both exit 0):

```
powershell -NoProfile -ExecutionPolicy Bypass -File tools/rounds.ps1 -SelfTest
selftest: PASS - the round reclaimed the empty plan worktree of a pending row and left the tree holding work alone
powershell -NoProfile -ExecutionPolicy Bypass -File tools/rounds.ps1 -StopSelfTest
selftest: PASS - a round that exited 1 while holding a claimed row printed one line naming exit 1, that row, 0 pending rows and the minutes spent; a round that exited 0 printed no stop line; the summary kept its shape
```

## Limitation

The view is named, not regenerated: `rounds.ps1` prints the repository and every pending row
the store holds that `docs/PLAN.json` lacks, and still plans from the store. Regenerating the
view in place is left to `plan-status.ps1 -Regenerate`, so a fleet pass never rewrites a file
a person may be reading.
