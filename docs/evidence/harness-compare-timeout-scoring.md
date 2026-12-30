# harness-compare records a timed-out session as a timeout (2026-12-29)

Row `harness-compare-records-a-timed-out-session-as-a-timeout`. Branch
`plan/harness-compare-records-a-timed-out-session-as-a-timeout`. No model was loaded; every measurement below is a
stub-harness selftest or a gate run on temporary files.

## Base measurement (before this change)

Measured 2026-12-29 19:10-19:15, at base commit b5e74af on this branch:

- `python tools/gate-harness-compare-timeout.py` exited 1: `--selftest-timeout` was an unrecognized argument
  (argparse exited 2), the evidence file did not exist, and the scorer had no `timed_out` concept.
- `run_argv` already detected the kill and appended the marker
  `[harness-compare] timed out after N s; the session and its children were killed` to the output
  (`tools/harness-compare.py` base :370-372), but `run_matrix` ignored it:
  - base :2105 `harness_rc, harness_out, elapsed = run_argv(argv, copy, timeout=budget, env=env)`
  - base :2113 `harness_rc` was written only into the transcript (`fh.write('exit=%d ...' % harness_rc, ...)`)
  - base :2143-2148 ran the acceptance command on the leftover tree and decided `passed = acc_rc == 0`
  - base :2150 wrote the sidecar attempt outcome `'passed' if passed else 'failed'` and then scored
    `first_run` / `assisted`.
  So a session that applied the repair and was killed at its budget scored first_run/assisted with a sidecar
  outcome `passed`, indistinguishable from a session that finished inside budget.

## What changed

- `tools/harness-compare.py`:
  - `TIMEOUT_MARKER` is the one literal `run_argv` appends on timeout; `output_timed_out(out)` reads that marker
    back instead of assuming `acc_rc` is meaningful after the kill.
  - `run_matrix` checks `output_timed_out(harness_out)` before refusal detection and before the acceptance
    command. A timed-out session sets the per-task outcome to `timed_out`, writes a results attempt with
    `timed_out: true`, `outcome: 'timed_out'` and `acceptance_rc: null`, and breaks out of the session loop -
    no acceptance pass, no first_run/assisted count, and no second (assisted) session for that task.
  - `ATTEMPT_FIELDS` now includes `timed_out`; `Results.attempt` defaults it to `false` so every attempt record
    (passed, failed, refused, timed out) carries the flag explicitly.
  - `task_outcome` returns `timed_out` for any attempt record with `timed_out: true` or `outcome: 'timed_out'`,
    so a report rebuilt from the results file alone keeps the timeout verdict instead of falling through to
    `failed`.
  - `--selftest-timeout` runs two stub harnesses on one seeded task against the stub model:
    `stub-timeout` (`TimeoutStubHarness`, mode `slowfix`) applies the reference `fix.py` and then sleeps 120 s
    against an 8 s session budget; `stub-within-budget` (`StubHarness`, mode `fix`) applies the repair and exits
    inside the same budget.
- `tools/gate-harness-compare-timeout.py` (pre-written by the claim; read and run here, unchanged).

## Fixture outcomes

`python tools/harness-compare.py --selftest-timeout` (measured 2026-12-29, 16.0 s wall, exit 0):

```
harness-compare: stub-timeout canary ok (7 prompt token(s), 0.1 s)
harness-compare: stub-timeout claims-gate-evidence-without-date timed_out
harness-compare: stub-within-budget canary ok (7 prompt token(s), 0.2 s)
harness-compare: stub-within-budget claims-gate-evidence-without-date first_run
harness-compare: selftest-timeout ok - timed_out: first_run=0 assisted=0 outcome=timed_out (attempt timed_out=true, outcome=timed_out, leftover acceptance rc=0); within-budget: first_run=1 assisted=1 outcome=first_run attempt(timed_out=false, outcome=passed)
```

The selftest asserts, against the results file and a report rebuilt from it alone:

- (a) the timed-out session's per-task outcome is `timed_out`, its row adds 0 to `first_run` and 0 to `assisted`,
  the one results attempt carries `timed_out: true` and `outcome: 'timed_out'` (not `passed`), and the leftover
  tree still passes the task's acceptance command (`acc_rc == 0`) - the exact shape that used to be scored
  first_run.
- (b) the within-budget session is still `first_run` / `passed` with `timed_out: false`, `first_run` 1 and
  `assisted` 1 in both the live row and the row rebuilt from the file.

## Checks run

- `python tools/harness-compare.py --selftest-timeout` -> exit 0 (output above).
- `python tools/harness-compare.py --selftest` -> exit 0, no regression in the existing stub matrix.
- `python tools/gate-harness-compare-timeout.py` -> exit 0.
- `python tools/check-docs.py --root .` -> exit 0.

## Scope and limits

- The fixtures use the stub model server and stub harnesses, not a real harness CLI; the timeout path itself
  (`run_argv` kill + marker) is unchanged and was already covered by the existing timeout probe in `--selftest`.
- Old results files written before this row have no `timed_out` field; they are read as `timed_out` false and
  keep their existing verdicts.
