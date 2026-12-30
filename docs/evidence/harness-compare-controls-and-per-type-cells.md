# A no-op control noise band and per-task-type cells in harness-compare

Task `harness-compare-controls-and-per-type-cells`. Measured 2026-12-30. The failure this fixes: `tools/harness-compare.py` scored 12 tasks into one total per arm and one run, with no no-op control band and no `task_type`, so a change whose effect was noise read as a win or a loss and a regression confined to one task type could cancel out in the total. Source: HARNESS-NEWS-2026-12-30 section 1.6 / shortlist #3, arXiv 2612.45641 ("Did My Change Break the Agent?"), 28,500 graded conversations on tau-bench 2.0 retail, 13 realistic changes x 10 runs on two models: with a 2-point threshold a single before/after comparison called **52-73%** of do-nothing changes a gain or a loss; totals alone missed regressions confined to one task type (~5% detection, its false-alarm rate), while per-task-type sequential cells caught large planted regressions **96-100%** of the time.

## Base measurement (before the change, 2026-12-30 09:50)

- `python tools/harness-compare.py --selftest-controls` exited 2: `error: unrecognized arguments: --selftest-controls`.
- `tools/harness-compare.py` held no `task_type`, `noop_control` or `regressed_in_type` token, and `ATTEMPT_FIELDS` had no `task_type`; the report had a per-task table and one total per harness, no per-type cells.
- `docs/evidence/harness-compare-controls-and-per-type-cells.md` did not exist.
- Gate `python tools/gate-harness-compare-controls-and-per-type-cells.py` was red on all three.

## What changed, in `tools/harness-compare.py`

1. **`task_type` on every attempt record.** `task_type(task)` reads the task manifest's `task_type` (default `all`); `ATTEMPT_FIELDS` carries `task_type`, `Results.attempt()` defaults it to `all`, and `run_matrix()` writes it on every attempt path, refusals included.
2. **No-op control band.** `run_score()` reads one run's passed total and per-type cells from its attempt records; `noop_control_noise()` is the max absolute total delta between repeated identical baseline runs; `classify_change()` returns `change=noise` when `|changed total - baseline total| <= noop_control_noise`, and `change=regressed_in_type` naming `regressed_types` when a task type loses more passes than the band - checked before the total band, because a per-type regression can leave the total unchanged.
3. **Per-type table in the report.** `per_type_cells()` builds passed/total per task type for each row (`run_matrix` and `rows_from_results`), and `render_report()` writes a `Per task type` table of `harness | task_type | passed | total` for every harness and type.
4. **Existing scoring preserved.** `first_run`, `timed_out`, `bugs_left`, `ties` and `judge_approved_wrong` remain in the scoring path unchanged.

## Fixture outcomes (`python tools/harness-compare.py --selftest-controls`, 2026-12-30)

No model was loaded; both arms are stub experiments over attempt records written through `Results.attempt` and read back with `load_results`/`run_score`:

| arm | baseline runs | changed run | output |
|---|---|---|---|
| A - no-op change | retail 2/3 then 3/3 (one pass apart) | retail 3/3, matches baseline | `change=noise noop_control_noise=1 regressed_types=none per_type=retail:3/3` |
| B - planted regression in one type | retail 1/2, airline 2/2 (identical) | retail 2/2, airline 1/2, total 3 unchanged | `change=regressed_in_type noop_control_noise=0 regressed_types=airline per_type=airline:1/2,retail:2/2` |

Printed lines, exit 0:

```
harness-compare: controls arm-a: change=noise noop_control_noise=1 regressed_types=none per_type=retail:3/3
harness-compare: controls arm-b: change=regressed_in_type noop_control_noise=0 regressed_types=airline per_type=airline:1/2,retail:2/2
```

The selftest also asserts the attempt records carry `task_type` (and an attempt written without it defaults to `all`), the report rebuilt from the results file carries the same `per_type` cells and writes the per-type table header and both arm B type rows, and the repository tree is byte-identical afterwards.

## Gate

`python tools/gate-harness-compare-controls-and-per-type-cells.py` exits 0; `python tools/check-docs.py --root .` exits 0.
