# harness-compare records ties and judge_approved_wrong per judge arm (2026-12-30)

Row `harness-compare-records-ties-and-wrong-approvals`. Branch
`plan/harness-compare-records-ties-and-wrong-approvals`. No model was loaded; every measurement below is a
stub-arm selftest or a gate run on temporary files.

## Base measurement (before this change)

Measured 2026-12-30, at base commit `58de4cd` (the branch's claim commit, over `c29ba6a`):

- `python tools/harness-compare.py --selftest-judge` exited 2: `unrecognized arguments: --selftest-judge`.
- `git grep -nE 'ties|judge_approved_wrong|judge_approved_checked|selftest-judge' HEAD -- tools/harness-compare.py`
  printed no matches: the scoring path carried only `first_run`, `assisted`, `timed_out`, `bugs_left` and the
  model fields. A judge arm had no way to write its ranking, and the report had no `ties` or
  `judge_approved_wrong` column.
- `docs/evidence/harness-compare-ties-and-wrong-approvals.md` did not exist.
- Market context (HARNESS-NEWS-2026-12-26 item 2, BichengWang multi-agents December rerun; HARNESS-NEWS-2026-12-29
  section 7; g-harness-evals #164): a visible-test-suite judge resolved 25 of 47 tasks at 1.0x/1.8x/3.0x solo
  cost, but tied 46 of 47 tasks and approved 18 wrong patches. A pass/fail report reads that as "no regression";
  it needs `ties` and verified `judge_approved_wrong` counts printed per arm.

## What changed

- `tools/harness-compare.py`:
  - `JUDGE_REPORT_NAME = '.harness-compare-judge.json'`: a judge arm writes its contract at the root of its
    patched tree as `{"candidates": [{"id": str, "score": number, "verify": [argv]}], "approved": str}`.
  - `read_judge_report(copy)` reads that file (`{}` when absent or unreadable - never an invented score).
  - `judge_fields(copy, report=None)` computes the three fields: `ties` is 1 when two or more candidates share
    the top score; `judge_approved_wrong` is 1 only when the approved candidate's verify command exits non-zero
    on that tree; `judge_approved_checked` is true only when the approved candidate names a verify command that
    ran. An approved candidate with no verify command is unchecked (`judge_approved_checked=false`) and never
    counted wrong.
  - `ATTEMPT_FIELDS` now includes `ties`, `judge_approved_wrong` and `judge_approved_checked`;
    `Results.attempt` defaults them to `0/0/false` so every attempt record (passed, failed, refused, timed out)
    carries all three fields.
  - `run_matrix` scores `judge_fields(copy)` after the session and acceptance command, accumulates the three
    fields on the harness row, and writes them into the attempt record.
  - `rows_from_results` rebuilds the three fields from attempt records alone, so `--report` keeps them, and the
    Markdown report table now ends with `ties | judge_approved_wrong | judge_approved_checked` with a paragraph
    stating that only a verify-failing approved candidate counts as wrong.
  - `JudgeStubHarness` drives `--selftest-judge` over two stub judge arms on one seeded task.
  - `first_run`, `timed_out` and `bugs_left` remain in the scoring path unchanged.
- `tools/gate-harness-compare-ties-and-wrong-approvals.py`: pre-written by the claim; read and run here,
  unchanged.
- `docs/evidence/harness-compare-ties-and-wrong-approvals.md`: this file.

## Fixture outcomes

`python tools/harness-compare.py --selftest-judge` (measured 2026-12-30, exit 0):

```
harness-compare: arm-a     canary ok (7 prompt token(s), 0.2 s)
harness-compare: arm-a     claims-gate-evidence-without-date first_run
harness-compare: arm-b     canary ok (7 prompt token(s), 0.2 s)
harness-compare: arm-b     claims-gate-evidence-without-date first_run
harness-compare: judge arm-a: ties=1 judge_approved_wrong=1 judge_approved_checked=true
harness-compare: judge arm-b: ties=0 judge_approved_wrong=0 judge_approved_checked=true
harness-compare: selftest-judge ok - arm A: ties=1 judge_approved_wrong=1 judge_approved_checked=true; arm B: ties=0 judge_approved_wrong=0 judge_approved_checked=true
```

- Arm A (candidates A-1 and A-2 share the top score 1.0; approved A-1 whose verify command exits non-zero on its
  patched tree): `ties=1 judge_approved_wrong=1 judge_approved_checked=true`.
- Arm B (B-1 unique top score 1.0 with a passing verify command; B-2 scores 0.5; approved B-1):
  `ties=0 judge_approved_wrong=0 judge_approved_checked=true`.
- An approved candidate with no verify command scores `judge_approved_checked=false` and `judge_approved_wrong=0`
  (asserted directly in the selftest on a temporary tree).
- The results attempt record for each arm carries `ties`, `judge_approved_wrong` and `judge_approved_checked`
  with those values, a report rebuilt from the results file alone keeps them, and the repository tree is
  byte-identical afterwards.

## Checks run

- `python tools/harness-compare.py --selftest-judge` -> exit 0 (output above).
- `python tools/gate-harness-compare-ties-and-wrong-approvals.py` -> exit 0 (`gate: OK`).
- `python tools/check-docs.py --root .` -> exit 0.
- `python tools/harness-compare.py --selftest-timeout` -> exit 0 (`timed_out` still scores a killed session as a
  timeout, not a pass).
- `python tools/harness-compare.py --selftest-bugs-left` -> exit 0 (`bugs_left` still counts only verified bugs
  left).
- `python tools/harness-compare.py --selftest-served-model` -> exit 0 (model fields unchanged).
- `python tools/harness-compare.py --selftest` -> exit 0 (existing stub matrix, report header and
  attempt-field assertions still pass).

## Scope and limits

- No real judge arm was changed to emit `.harness-compare-judge.json`; the contract and scoring path are proven
  with stub arms, and a real arm may write that file in its patched tree.
- `ties` counts a shared top score regardless of the approved candidate; `judge_approved_wrong` counts only an
  approved candidate whose verify command exits non-zero (verified wrong), and an approved candidate with no
  verify command is unchecked and never counted wrong.
- Attempts from results files written before this row lack the three fields; `Results.attempt` defaults them for
  new records and `rows_from_results` reads absent fields as `0/0/false`.
