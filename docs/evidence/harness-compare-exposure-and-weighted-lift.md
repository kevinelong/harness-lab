# harness-compare reports equal-case weighted lift beside per-attempt lift and withholds a comparison whose skill never activated (2027-01-02)

Row `harness-compare-exposure-and-weighted-lift`. Branch `plan/harness-compare-exposure-and-weighted-lift`. No model
was loaded and no inference ran; every measurement below is a stub fixture, a gate run or check-docs.

## Market context

HARNESS-NEWS-2027-01-02 ranked shortlist 4 (NVIDIA/SkillEvaluator, measured in that scan 2027-01-02, 40 commits
in window):

- **#1325** (2027-01-01T21:08:02Z): a per-attempt delta of -0.30 where equal-case weighting gives +0.10, so the
  weighting of a lift changes its sign. A single `first_run` count difference cannot say which weighting it is.
- **#1326** (20:47:07Z): pass@k rescored after `--stop-on-pass` reported a shared delta of -1.00 at p=0.03125 when
  no second attempt ran - an attempt count with no attempts behind it.
- **#1329** (21:12:18Z): a version comparison reported +0.20 and exited 0 when the current run never activated the
  skill at all. A lift on a route that never loaded the skill is not a skill comparison.

At the branch base `tools/harness-compare.py` printed `first_run`/`assisted` with intervals and (since ledger
1ea71b45) paired disagreements, but had no exposure column and no per-attempt reading beside the equal-case lift;
`comparison_pair` returned none of `weighted_lift`, `per_attempt_lift`, `exposed` or `withheld`, and
`--selftest-exposure` was an unknown argument (argparse exit 2).

## What changed

- `tools/harness-compare.py`:
  - `_positive_sessions(row)`: the arm's `sessions` value when it is a positive number, else None.
  - `comparison_pair(plain, row, total_tasks)` gains, over the common scored tasks:
    - `weighted_lift = (first_run - plain_first_run) / common` (equal-case mean per-task delta; None when no task
      is common);
    - `per_attempt_lift = first_run / row['sessions'] - plain_first_run / plain['sessions']` (mean per-attempt
      delta; None when either arm has no positive sessions count);
    - `exposed = |set(row['exposed_tasks']) & set(common)|` when the row carries the `exposed_tasks` key, else
      None; 0 when the list is empty or disjoint from the common task ids;
    - `withheld = exposed == 0`, with `reason` naming `no activation` and `withheld`.
  - `exposure_cell(pair)` and `lift_cell(pair)` format the three readings beside `disagreement_cell(pair)`:
    `weighted lift +0.33 per case`, `per-attempt lift -0.13` or `per-attempt lift not captured`,
    `exposed E/C task(s)` or `exposure not captured` or
    `exposure: no activation recorded - comparison withheld`. Because every line that states the pair's lead
    (ranked header, refusal reason, per-pair bullets) goes through `disagreement_cell`, all of them carry the
    readings.
  - `ranking(rows, total_tasks)` adds a `withheld` bucket treated like `too_few`: a withheld pair is never
    eligible, never ranked, keeps its `comparison_pair` reason, is included in the refusal reason when nothing
    else is eligible, and is reported under `Not ranked:` by `ranking_lines`. A run with only withheld
    contenders refuses with `best = None` rather than crashing on an empty `dropped`.
- `selftest_exposure(root)` plus the `--selftest-exposure` flag: offline stub fixtures, no model, no server,
  snapshot before/after proving the tree is byte-identical. Prints one line per fixture and exits 0.
- `docs/evidence/harness-compare-exposure-and-weighted-lift.md`: this note.

## Measured (2027-01-02)

`python tools/harness-compare.py --selftest-exposure` (exit 0):

```
fixture equal-attempts: weighted_lift=+1.00 per_attempt_lift=+1.00 exposed=3 withheld=False
fixture unequal-attempts: weighted_lift=+0.33 per_attempt_lift=-0.13 exposed=3 withheld=False
fixture no-exposure: weighted_lift=+1.00 per_attempt_lift=+1.00 exposed=0 withheld=True
fixture no-record: weighted_lift=+1.00 per_attempt_lift=none exposed=None withheld=False
fixture ranked-with-withheld: weighted_lift=+1.00 per_attempt_lift=+1.00 exposed=0 withheld=True
harness-compare: selftest-exposure ok - weighted lift +0.33 per case sits beside a -0.13 per-attempt lift on unequal attempts, and no activation withholds the comparison from the ranking
```

The unequal-attempts fixture is the #1325 shape: plain 1/3 over 3 sessions against contender 2/3 over 10
sessions - one extra `first_run` over three common tasks reads `weighted lift +0.33 per case` and
`per-attempt lift -0.13` on the same line, opposite signs from the same lead. The no-exposure fixture (#1329)
records `exposed=0`, `withheld=True`, and `ranking_lines` prints
`exposure: no activation recorded - comparison withheld` inside a refusal (and under `Not ranked:` when a
separated arm is present, fixture `ranked-with-withheld`). The no-record fixture prints `per-attempt lift not
captured` and `exposure not captured`.

`python tools/harness-compare.py --selftest-disagreements` still exits 0 (fixture tie-5-5 reads 0
disagreements; fixture lead-5-5 reads 5 harness-only; the paired-disagreement clause is still a substring of
the extended `disagreement_cell`).

`python tools/gate-harness-compare-exposure-and-weighted-lift.py` exits 0:
all checks pass (`equal-attempts`, `unequal-attempts`, `no-exposure`, `no-record`, `--selftest-exposure`,
`--selftest-disagreements`, the evidence note, and `check-docs`), ending
`gate: OK - exposure, weighted and per-attempt lift gated`.

`python tools/harness-compare.py --selftest` still exits 0 (measured 2027-01-02, 580.65 s: the full
12-task x 5-stub-harness offline matrix, including the ranking and refusal scenarios that read
`comparison_pair` and `ranking_lines`).

`python tools/check-docs.py --root .` exits 0 (`check-docs: ok`).

## Note

The existing `--selftest` and `--report` paths read `exposed`/`per_attempt_lift` only through
`comparison_pair`; rows produced by the runners carry `sessions` (a real count of sessions run) and no
`exposed_tasks`, so production reports print `per-attempt lift ...` where sessions exist and
`exposure not captured` until a caller records `exposed_tasks`. Nothing here invents an exposure record.
