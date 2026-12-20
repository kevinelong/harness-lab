# An overnight launch that lost the fleet-round lock is a gated skip, not a round (2026-12-20)

Row `the-overnight-keeper-treats-a-lock-collision-as-a-gated-skip`. Branch
`plan/the-overnight-keeper-treats-a-lock-collision-as-a-gated-skip`.

Measured 2026-12-20 10:14:45 (`logs/overnight-20261220.log`): the scheduled tick's fleet-round held
`logs/fleet-round.lock` (rotation `musictag-lab`, `logs/fleet-round.log` 10:14:13) when `tools/overnight.ps1`
launched `fleet-round.ps1` for `harness-manager-android`. `fleet-round.ps1` printed

```
fleet-round: another runner holds fleet-round.lock (pid ...) - this launch does nothing
```

and exited 0 in 2 s. `overnight.ps1` recognised a skip only by a `^skip: ` line, so it logged
`round: harness-manager-android exit 0 in 2 s, pending 1 -> 1` and
`short round: ... a refusal, not a stall` - a round that never ran, under a project that never ran, followed by
a 60 s sleep on a tick that skipped nothing of its own. Had the collision persisted, two 2 s launches would have
incremented `rounds`, still not hit the short-round guard, and the stall counter would have dropped the project.

## What changed

`tools/overnight.ps1`, in the per-pass launch block: a fleet-round line matching
`^fleet-round: .*this launch does nothing` (covers both `another runner holds` and `could not acquire`) is now
treated exactly like a `^skip: ` line:

- `$skipped` is true, so the pass goes to the gated branch: no `round:` line, no `short round:` line, no `done++`,
  no stall increment, no project removal, and the pin file is left in place;
- the `gated: <project> - <reason>` line quotes the launcher's own collision line when there is no `skip: ` line;
- `$skips++` and the loop sleeps `GateSkipSleepSec` (or breaks under `-Once`), and the end line counts the pass as a
  gated skip.

`tools/test-overnight-lock-collision.ps1` was already present in the row's declared files as the failing gate and is
unchanged by this fix.

## The runs

```
$ powershell -NoProfile -File tools/test-overnight-lock-collision.ps1
overnight-lock-test: ok lock collision -Once prints no round line
overnight-lock-test: ok lock collision -Once prints a gated line naming the collision
overnight-lock-test: ok lock collision -Once counts 0 rounds and 1 gated skip
overnight-lock-test: ok lock collision loop gates at least 3 passes and runs no round
overnight-lock-test: ok lock collision loop never stalls or drops the project and stops at the deadline
checks: 5; failed: 0
test-overnight-lock-collision: PASS - a fleet-round launch that loses the lock is a gated skip, not a round, a stall, or a dropped project
EXIT=0

$ powershell -NoProfile -File tools/test-overnight-stall.ps1
checks: 12; failed: 0
test-overnight-stall: PASS - a round whose driver summary reports done=1 or review=1 is not a stall; done=0 with an unchanged pending count stalls once on the second pass and drops the project
EXIT=0

$ powershell -NoProfile -File tools/test-overnight-task.ps1
overnight-task-test: all passed
EXIT=0
```

Baseline before the edit: 5 of 5 checks failed in `test-overnight-lock-collision.ps1` (as stated in the row).
