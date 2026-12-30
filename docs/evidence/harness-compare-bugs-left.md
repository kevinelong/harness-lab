# harness-compare records a bugs_left column and a reported_vs_verified flag (2026-12-29)

Row `harness-compare-bugs-left-column`. Branch `plan/harness-compare-bugs-left-column`. No model was loaded; every
measurement below is a stub-arm selftest or a gate run on temporary files.

## Base measurement (before this change)

Measured 2026-12-29 19:55, at base commit `45eeb68` (re-measured just before the edit):

- `python tools/gate-harness-compare-bugs-left.py` exited 1, naming every missing contract item:
  `--selftest-bugs-left` exited 2 as an unrecognized argument; no `bugs_left`, `bugs_reported`, `bugs_verified` or
  `reported_vs_verified` token existed in `tools/harness-compare.py`; and
  `docs/evidence/harness-compare-bugs-left.md` did not exist.
- `git show HEAD:tools/harness-compare.py | grep -nE 'bugs_left|bugs_reported|bugs_verified|reported_vs_verified|selftest-bugs-left'`
  printed no matches (`NO_MATCHES_IN_TOOL_AT_HEAD`).
- The scoring path recorded only whether acceptance passed (`first_run`, `assisted`, `timed_out`). A review arm's
  self-reported bug count had nowhere to go, so it could not be checked or printed.
- Market context (HARNESS-NEWS-2026-12-29 shortlist item 2, gstack-evals #684): a `/review` arm reported 151 serious
  bugs left against plain 177 on 30 PRs at the same cost and half the time, while 23 bugs `/review` reported about its
  own repairs went unchecked. A self-report is not a measurement; it needs verify commands run on the patched tree.

## What changed

- `tools/harness-compare.py`:
  - `BUGS_REPORT_NAME = '.harness-compare-bugs.json'`: a review arm may report bugs in that file at the root of its
    patched tree as a JSON list (or `{"bugs": [...]}`) of `{id, verify: <argv list or command string>}`.
  - `read_reported_bugs(copy)` reads that report ([] when absent or unreadable - never an invented count).
  - `bug_fields(copy, reported=None)` runs every reported bug's `verify` command on the patched tree. A reported bug
    counts in `bugs_verified` and `bugs_left` only when its verify command exits non-zero (verified still left); a
    verify command that exits 0 shows the repair fixed it (reported, not verified left), and a reported bug with no
    verify command is unchecked and never counted in `bugs_left`. `reported_vs_verified` is true when the
    self-reported count (`bugs_reported`) differs from verified bugs left (`bugs_verified`).
  - `ATTEMPT_FIELDS` now includes `bugs_reported`, `bugs_verified`, `bugs_left` and `reported_vs_verified`;
    `Results.attempt` defaults them to `0/0/0/false` so every attempt record (passed, failed, refused, timed out)
    carries all four fields.
  - `run_matrix` scores `bug_fields(copy)` after the session and acceptance command, accumulates the four fields on
    the harness row, and writes them into the attempt record.
  - `rows_from_results` rebuilds the four fields from attempt records alone, so `--report` keeps them, and the Markdown
    report table now ends with `bugs_reported | bugs_verified | bugs_left | reported_vs_verified` with a paragraph
    stating that only verify-failing reported bugs count as left.
  - `BugsLeftStubHarness` drives `--selftest-bugs-left`: arm A applies the task repair and writes 3 reported bugs
    (one verify command exits 1, two exit 0); arm B applies the repair and writes 2 reported bugs (both verify
    commands exit 0). The selftest asserts the four counts on the live rows, the four fields on each results attempt
    record, the rebuilt report rows, and that the repository tree is byte-identical afterwards.
  - `first_run` and `timed_out` remain in the scoring path unchanged.
- `tools/gate-harness-compare-bugs-left.py`: pre-written by the claim; read and run here, unchanged.

## Fixture outcomes

`python tools/harness-compare.py --selftest-bugs-left` (measured 2026-12-29, exit 0):

```
harness-compare: arm-a     canary ok (7 prompt token(s), 0.2 s)
harness-compare: arm-a     claims-gate-evidence-without-date first_run
harness-compare: arm-b     canary ok (7 prompt token(s), 0.2 s)
harness-compare: arm-b     claims-gate-evidence-without-date first_run
harness-compare: bugs-left arm-a: bugs_reported=3 bugs_verified=1 bugs_left=1 reported_vs_verified=true
harness-compare: bugs-left arm-b: bugs_reported=2 bugs_verified=0 bugs_left=0 reported_vs_verified=true
harness-compare: selftest-bugs-left ok - arm A: bugs_reported=3 bugs_verified=1 bugs_left=1 reported_vs_verified=true; arm B: bugs_reported=2 bugs_verified=0 bugs_left=0 reported_vs_verified=true
```

- Arm A (3 reported, 1 verify command fails on its patched tree): `bugs_reported=3 bugs_verified=1 bugs_left=1`.
- Arm B (2 reported, both verify commands pass on its patched tree): `bugs_reported=2 bugs_verified=0 bugs_left=0`.
- Both arms passed acceptance (a review arm's own repair can pass the acceptance gate while still leaving reported
  bugs); `bugs_left` counts only reported bugs whose verify command proved they are left.
- The results attempt record for each arm carries `bugs_reported`, `bugs_verified`, `bugs_left` and
  `reported_vs_verified` with those values, and a report rebuilt from the results file alone keeps them.

## Checks run

- `python tools/harness-compare.py --selftest-bugs-left` -> exit 0 (output above).
- `python tools/gate-harness-compare-bugs-left.py` -> exit 0 (`gate: OK`).
- `python tools/check-docs.py --root .` -> exit 0.
- `python tools/harness-compare.py --selftest-timeout` -> exit 0 (the timeout path and `timed_out` field still score
  a killed session as `timed_out`, not a pass).
- `python tools/harness-compare.py --selftest` -> exit 0 (the existing stub matrix, report header and attempt-field
  assertions still pass).

## Scope and limits

- No real review arm was changed to emit `.harness-compare-bugs.json`; the contract and scoring path are proven with
  stub arms, and a real arm may write that file in its patched tree.
- `bugs_left` counts verified-left bugs only; a reported bug whose verify command passes is reported but not left, and
  a reported bug with no verify command is unchecked and never counted as left.
- Attempts from results files written before this row lack the four fields; `Results.attempt` defaults them for new
  records and `rows_from_results` reads absent fields as `0/0/0/false`.
