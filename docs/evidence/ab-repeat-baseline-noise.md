# Evidence - ab-repeat-baseline-noise-floor (2026-12-29)

Task: `ab-repeat-baseline-noise-floor`
Source: `HARNESS-NEWS-2026-12-29.md` section 5 item 6; `SOURCES.md` row for arXiv `2612.42874`
"Is It the Edit or the Rerun?" (2026-12-26): >=45% of a reflective edit's recorded gain on shown
failures was reproduced by a rerun, and an unchanged parent beat its recorded score in 52% of
IFBench reruns. A one-run A/B has a noise floor of that size; the fix is a repeated baseline arm.

## Task used and run count

One existing cheap task set, the 12 seeded repair tasks under `tasks/`, driven by the repository's
own deterministic check:

    python tools/check-task-set.py --seed-selftest

Each run copies the tree, requires the acceptance command to PASS on the clean arm, runs the seed
and requires it to FAIL, then runs the reference fix and requires it to PASS again. Five repeats of
the unchanged baseline were run on 2026-12-29 (2026-12-29, between 10:50 and 10:53 local), with the
identical command and no edits between repeats. Each repeat covered both arms (clean baseline and
seeded defect) over all 12 tasks.

## Measured spread

| run | wall seconds | baseline arm score (clean PASS) | seeded arm score (seeded FAIL) | exit code |
|---|---|---|---|---|
| 1 | 25.065 | 12/12 = 1.0 | 0/12 = 0.0 | 0 |
| 2 | 25.459 | 12/12 = 1.0 | 0/12 = 0.0 | 0 |
| 3 | 26.138 | 12/12 = 1.0 | 0/12 = 0.0 | 0 |
| 4 | 24.891 | 12/12 = 1.0 | 0/12 = 0.0 | 0 |
| 5 | 25.045 | 12/12 = 1.0 | 0/12 = 0.0 | 0 |

- Baseline arm: mean **1.0**, sd **0.0**, spread **0.0** (5 runs, 12 tasks each).
- Seeded arm: mean **0.0**, sd **0.0**, spread **0.0** (5 runs, 12 tasks each).
- Wall clock (not the score): mean 25.32 s, sd 0.50 s, range 24.891-26.138 s.

All raw values live in `results/ab-repeat-noise.json`, checked by `python tools/gate-ab-repeat-noise.py`.

## Noise floor and verdict

**Noise floor of the cheap deterministic task set: 0.0 on the score axis** (1.0 vs 0.0 every
repeat; no task flipped state in 5 repeats). The tasks are seeded Python fixtures scored by exit
codes, so a rerun of the unchanged baseline reproduces the same score exactly.

Verdict against the effect sizes our rows claim:

- **Gate-based claims clear the floor.** Our deterministic-check rows claim effects of 1 task
  (8.3 percentage points) or a binary gate flip (fail at base, pass fixed). The floor is 0, so
  those claims are above it: every task's clean/seeded/fixed state was identical across all 5
  repeats, and arXiv 2612.42874's rerun noise does not apply to an exit-code-scored check.
- **The one model-driven A/B claim is not covered by this floor.** `docs/HARNESS-COMPARE-2026-12-06f.md`
  reports `omp` at 12/12 first_run against the plain arm's 7/12 over 12 tasks - a lead of 5 tasks
  (41.7 pp, 1 task = 8.3 pp), from a single run per arm with the local `Qwen3-Coder-30B` model.
  That arm is stochastic (model sampling plus a harness session) and has not been repeated, so
  its spread is unmeasured here. Cited against arXiv 2612.42874, a single-run lead of this size
  (5 of 12 tasks) cannot be assumed to survive a rerun where the unchanged parent reproduced
  >=45% of a recorded gain and beat its recorded score in 52% of reruns. Repeating that
  model-driven comparison arm is a separate, paid run, not part of this row's zero-inference
  minutes budget.
- **Consequence for our rows**: any A/B the repository scores through `tasks/` acceptance gates
  and a deterministic check has a zero rerun noise floor and needs no repeat; any claim whose
  score comes from a model session (harness-compare) needs a repeated baseline arm before it is
  treated as a lead, per the paper's 45%/52% numbers.

## Acceptance, run 2026-12-29

- `python tools/gate-ab-repeat-noise.py` -> exit 0,
  `gate: OK - repeat-baseline noise floor measured and recorded (2 arm(s), 10 runs)`.
- `python tools/check-docs.py --root .` -> `check-docs: ok`, exit 0.
