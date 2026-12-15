# The row gate accepts split-format rows without in-file status, position or budget (2026-12-14)

Row `check-task-set-reads-rows-without-status`. Branch `plan/check-task-set-reads-rows-without-status`.

Measured 2026-12-14 on the parent commit: `python tools/check-task-set.py --root .` exited 1 over `docs/rows` with
29 FAIL lines across 15 rows: 15 rows lacked `"status"`, and 13 had `"budget": null` (one also `"position": null`).
Those rows were queued in the split format where status, position and budget live in `logs/plan-state.db`
(git-ignored) rather than in the row file. Six of the 12 seeded tasks use `check-task-set --root .` as acceptance,
so `--seed-selftest` reported their clean copies already red.

## What changed

`tools/check-task-set.py`:

- `REQUIRED` is now `('id', 'title', 'acceptance', 'files')`; `status` is validated only when a row carries it, and
  must still be one of `pending/active/done/blocked`.
- `position` and `budget` are validated only when present and non-null: a non-int value (string, float, bool) is
  refused. Null is accepted because existing split-format rows carry `"budget": null` / `"position": null`.
- Row `files` entries go through `path_problem`, shared with task `targets`; the climb check now treats `\` as a
  separator too, so `..\x` is refused as escaping the tree.
- Module docstring records the split-format rule.

## Measurements after the last edit

### `python tools/check-task-set.py`

```
check-task-set: 50 row(s) under C:\Users\kevin\harness-lab-work\check-task-set-reads-rows-without-status\docs\rows
check-task-set: 12 task(s) under C:\Users\kevin\harness-lab-work\check-task-set-reads-rows-without-status\tasks
check-task-set: ok
EXIT=0
```

### `python tools/check-task-set.py --seed-selftest`

All 12 seeded tasks: `clean=PASS seeded=FAIL(1) fixed=PASS`, ending
`check-task-set: seed selftest ok (12 task(s), 3 required)`, exit 0 (20.13 s).

### Refusal/acceptance matrix (throwaway roots, CLI subprocess)

| case | exit | expected |
|---|---|---|
| split row, no status/position/budget | 0 | pass |
| row with `position: null`, `budget: null` | 0 | pass |
| `status` outside pending/active/done/blocked | 1 | fail |
| `budget` string / bool, `position` float | 1 | fail |
| id does not match filename | 1 | fail |
| absolute path (`C:/x/y`, `/x/y`) | 1 | fail |
| escaping path (`../x`, `..\x`) | 1 | fail |
| empty title / acceptance / files | 1 | fail |
| missing id / title / acceptance / files | 1 | fail |

All 19 cases matched expectation (`ALL_OK`, 1.84 s).

`python tools/check-docs.py --root .` exits 0, 211 markdown files.
