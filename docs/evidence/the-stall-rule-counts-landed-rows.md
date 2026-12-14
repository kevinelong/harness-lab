# Evidence - the-stall-rule-counts-landed-rows

Date: 2026-12-14

## Change

`tools/overnight.ps1` now reads the driver's own summary line (`summary: ... done=N review=M ...`) from the
fleet-round output (and the lines appended to `logs/fleet-round.log` during the round, because `fleet-round.ps1`
streams the runner's output there rather than to stdout). A round whose summary reports `done>=1` (a merged row)
or `review>=1` (a row landed as a pull request) resets the project's stall count instead of counting toward the
two-strike stall rule, even when the pending count is unchanged.

The stall rule still fires for `done=0 review=0` with an unchanged pending count: the second pass prints
`stalled: <project> twice with no row closed or claimed away - out of scope until a person looks` once and drops
the project from scope.

## Test

`tools/test-overnight-stall.ps1` drives `tools/overnight.ps1` in-process against a stand-in fleet-round and
stand-in plan-status, with Get-Date advanced 70 s per call (so a round is past the 60 s short-round guard) and
Start-Sleep stubbed. It covers:

1. `done=1 review=0`, pending 34 -> 34, `-Once`: round ran, no `stalled:` line.
2. `done=1 review=0`, pending 34 -> 34, multiple passes: >= 3 rounds, no `stalled:` line, project stays in scope
   until the deadline.
3. `done=0 review=0`, pending 34 -> 34: second pass prints the `stalled:` line exactly once, 2 rounds ran, and the
   project is dropped (`stop: no project in scope has a pending row`).
4. `done=0 review=1`, pending 34 -> 34: >= 3 rounds, no `stalled:` line, project not dropped.

### Before the fix (red first)

`powershell -NoProfile -ExecutionPolicy Bypass -File tools/test-overnight-stall.ps1` at base (test present,
`overnight.ps1` unchanged): exit 1, 12 checks, 6 failed - the done=1 loop and review=1 cases printed the
`stalled:` line after two unchanged-pending rounds and dropped the project.

### After the fix

`powershell -NoProfile -ExecutionPolicy Bypass -File tools/test-overnight-stall.ps1`:

```
overnight-stall-test: ok done=1 -Once runs the round
overnight-stall-test: ok done=1 -Once prints no stalled line
overnight-stall-test: ok done=1 -Once keeps the project in scope
overnight-stall-test: ok done=1 loop runs at least 3 rounds
overnight-stall-test: ok done=1 loop prints no stalled line
overnight-stall-test: ok done=1 loop keeps the project in scope (deadline, not empty scope)
overnight-stall-test: ok done=0 prints the stalled line exactly once
overnight-stall-test: ok done=0 stops after two rounds
overnight-stall-test: ok done=0 drops the project from scope
overnight-stall-test: ok review=1 loop runs at least 3 rounds
overnight-stall-test: ok review=1 prints no stalled line
overnight-stall-test: ok review=1 keeps the project in scope
checks: 12; failed: 0
EXIT=0
```

`powershell -NoProfile -ExecutionPolicy Bypass -File tools/test-fleet-round.ps1`: 16 checks, 0 failed, exit 0
(one earlier run run concurrently with the stall test reported `fleet-round -Minutes 45 launches rounds` failed;
the isolated rerun after the last edit was green).
