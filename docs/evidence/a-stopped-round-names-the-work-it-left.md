# A stopped round names the row it left open and the work it did not finish

Task: `a-stopped-round-names-the-work-it-left`
Date: 2026-12-06
Files: `tools/rounds.ps1`, this evidence file.

## Why

Market row, 2026-12-06: g-harness-evals `0.0.136` (#21,
https://github.com/garrytan/g-harness-evals/issues/21, 2026-12-04T09:13Z) stopped
always-on-engineer-2026-12 with 104 of its 150 week-runs cut before ticket 12 and
reported only that it had stopped. Its rule: a stop must say what it left unspent
and whether the work finished, or the stop is indistinguishable from exhaustion.

The same gap was here. `tools/rounds.ps1` read the runner's exit code and never
re-read the ledger after the round, and both outcomes printed
`round finished, exit N` - the header promised
`its ledger shows no pending row left behind by this run's claim`, but the loop
never read it.

## What changed

`tools/rounds.ps1`:

- `Get-PlanStateAfterRound` (line 433) re-reads the same two ledgers the
  pre-flight reads, after the round: the split store (`docs/rows` +
  `logs/plan-state.db`, via `bun plan-state.ts dump`) or the file view
  (`docs/PLAN.json`). It returns rows whose status is `running` (the store's word
  for a claim a round did not hand back; `active` is accepted too, so a synonym is
  not read as no row) and rows still `pending`.
- The run loop (line 727 on) records the round's wall clock, and on a non-zero
  exit prints and logs exactly one line:

  ```
  stopped - <project>: round exit <code>, active row <id|none>, <N> pending row(s) remaining, <spent> of <budget> min spent
  ```

  A state that cannot be read is printed as `unreadable (...)` or
  `unknown (no ledger)` - never silently as `none`. The success line stays
  `round finished, exit 0`; the failure line no longer says `finished`, because
  that was the ambiguity.
- `-StopSelfTest` (line 456) builds two throwaway repositories in `%TEMP%`, seeds
  one pending row in each through the same store tool the fleet's runner uses,
  and runs this file against each with `-Only fixture -Max 1 -Minutes 1`:
  1. a stand-in for the round process that claims the row (`plan-state.ts claim`,
     so the store records `running`) and exits 1 without releasing it - the shape
     a crashed round leaves;
  2. a stand-in that claims and releases its row and exits 0 - a clean round.
- The summary line keeps its shape, unchanged.

The stand-in stands where the round process stands, not where `omp` stands:
measured in the existing `-CloseSelfTest` run below, the real runner **blocks** a
row whose session exits 1 and still ends with **exit 0** (`blocked: ...` then
`round finished, exit 0`). A real session that exits 1 therefore cannot produce
the non-zero round this report is about, and a crashed round - claimed row, no
release - is exactly the state a report must name. The real runner's own
release-on-exit behaviour remains covered by `-CloseSelfTest`.

## Measured

`powershell -NoProfile -ExecutionPolicy Bypass -File tools/rounds.ps1 -StopSelfTest`
(3.24 s), exit 0:

```
fixture 1 (the round exits 1 while holding a claimed row):
2026-12-06T04:47:08 fixture: 1 pending row(s), trunk master, test 'cmd /c exit 0'
stopped - fixture: round exit 1, active row fixture-stopped-round-row, 0 pending row(s) remaining, 0 of 1 min spent

ran - fixture: round stopped, exit 1
rounds: 1 ran, 0 skipped, 1 failed, 1 min per round, 1 row(s) per project
fixture 2 (the round finishes cleanly):
2026-12-06T04:47:09 fixture: 1 pending row(s), trunk master, test 'cmd /c exit 0'

ran - fixture: round finished, exit 0
rounds: 1 ran, 0 skipped, 0 failed, 1 min per round, 1 row(s) per project
selftest: PASS - a round that exited 1 while holding a claimed row printed one line naming exit 1, that row, 0 pending rows and the minutes spent; a round that exited 0 printed no stop line; the summary kept its shape
```

The self-test also asserts, after fixture 1, that the store still records the
stopped row as `running` (so the line was re-read from a held claim, not guessed),
and after fixture 2 that its row is back to `pending`.

No regression in the two existing switches:

- `-SelfTest` (reclaim): PASS, exit 0 (1.77 s).
- `-CloseSelfTest` (real runner, silent worker): PASS, exit 0 (17.60 s); its
  output shows the runner blocking a failed session and still exiting 0, which is
  the reason given above.

## Re-verification, 2026-12-14

The implementation landed on master in `1fd30e8` (2026-12-06); the row was still
pending in the plan store, so this turn re-checked the acceptance and strengthened
the self-test's proof of the pending-row figure. `Invoke-StopSelfTest` now seeds a
second, unclaimed pending row in fixture 1 and asserts that the stopped line
reports `1 pending row(s) remaining` (previously the only fixture reported `0`, so
the count itself was proved only by the store not losing a row). The stopped-line
format and summary shape are unchanged.

`powershell -NoProfile -ExecutionPolicy Bypass -File tools/rounds.ps1 -StopSelfTest`
(3.48 s), exit 0:

```
fixture 1 (the round exits 1 while holding a claimed row):
view-lacks-row - fixture (...): docs/PLAN.json does not list pending row(s) the store holds: fixture-pending-row-left; the store is the record and the fleet plans from it
2026-12-14T11:30:37 fixture: 2 pending row(s), trunk master, test 'cmd /c exit 0'
stopped - fixture: round exit 1, active row fixture-stopped-round-row, 1 pending row(s) remaining, 0 of 1 min spent

ran - fixture: round stopped, exit 1
rounds: 1 ran, 0 skipped, 1 failed, 1 min per round, 1 row(s) per project
fixture 2 (the round finishes cleanly):
2026-12-14T11:30:38 fixture: 1 pending row(s), trunk master, test 'cmd /c exit 0'

ran - fixture: round finished, exit 0
rounds: 1 ran, 0 skipped, 0 failed, 1 min per round, 1 row(s) per project
selftest: PASS - a round that exited 1 while holding a claimed row printed one line naming exit 1, that row, 1 pending row remaining and the minutes spent; a round that exited 0 printed no stop line; the summary kept its shape
```

The self-test still asserts the store records the claimed row `running` and the
unreached row `pending` after fixture 1, and the clean fixture's row back to
`pending` after fixture 2.

## Limitations

- The pending figure is a count, not the ids; ids are in the store/ledger the
  line names, and a long id list would break the one-line shape the row asks for.
- The active row is named only for state left in the store or the file ledger.
  A claim record in `.git/plan-claims` with no `running` row is not reported; the
  pre-flight already owns reclaiming a stale record.
