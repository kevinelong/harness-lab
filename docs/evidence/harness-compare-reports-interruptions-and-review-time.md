# harness-compare reports interruptions per task and post-hoc review minutes as first-class columns (2026-12-28)

Row `harness-compare-reports-interruptions-and-review-time`. Branch
`plan/harness-compare-reports-interruptions-and-review-time`. Source: `photos-posts/051.md` - the reply that
proactive output styles trade fewer check-ins for more diff review, so both halves of attention cost belong next
to wall minutes and tokens. No model was run for this row; every measurement below is the stub selftest or a
results file already in the repository.

## What changed

- **`tools/compare-attention-metrics.py`** (new): pure parse plus `--selftest` over a synthetic attempt record.
  `harness_attention(records)` / `summarize(records)` read two fields from each `kind: attempt` record:
  - `interruptions` - int, approval prompts / check-ins during that attempt. `interruptions_per_task` divides the
    summed count by the tasks that ran (a `refused: ...` attempt is not a task).
  - `review_minutes` - float, minutes a person spent reviewing that attempt's diff afterwards. `review_minutes`
    is the summed post-hoc review time.
  - `cost_per_gate` is derived from existing fields: tokens (`in` + `out`) divided by acceptance gates passed
    (`gates_passed` when recorded, else 1 for `outcome == 'passed'`, 0 otherwise).
  A field absent from any counted attempt yields `None` (`not captured`), never zero. Retried cells keep only
  their latest generation (from the last `session == 1` record on), the same rule `harness-compare --report` uses.
- **`tools/harness-compare.py`**: loads `compare-attention-metrics.py` via `importlib` and adds
  `interruptions_per_task`, `review_minutes` and `cost_per_gate` to every row in `rows_from_results`, to the
  summary table header and row rendering in `render_report`, and to `cell()` (a missing value prints
  `not captured`). The selftest asserts the header carries both key names and that the stub run - whose attempt
  records carry neither attention field - shows `not captured`.

## Where each key is captured, and where it is not

| column | attempt record field read | captured today? |
|---|---|---|
| `interruptions_per_task` | `interruptions` (int) | **Not captured by the attempt schema.** `harness-compare.py`'s `run_matrix` never writes `interruptions` (nor `review_minutes`) into a `kind: attempt` record. Every comparison arm is driven non-interactively with approvals bypassed (omp `tools.approvalMode: yolo`, opencode `permission` allow + `--auto`, codex `--dangerously-bypass-approvals-and-sandbox`, Claude `--permission-mode bypassPermissions`), so approval prompts are zero by configuration rather than counted per attempt. Today's reports print `not captured` for every arm; the column fills as soon as a results file carries `interruptions` on its attempt records. |
| `review_minutes` | `review_minutes` (float, minutes) | **Not captured by the attempt schema.** Post-hoc diff review is a human measurement that no run can produce, and `run_matrix` writes no `review_minutes` field. Today's reports print `not captured`; a results file (or future instrumentation) that writes `review_minutes` per attempt is summed by `compare-attention-metrics.py` without a code change. |
| `cost_per_gate` | `tokens`, `outcome`, optional `gates_passed` | **Captured** from existing attempt fields; computed from attempts already on disk. |

Both named keys are referenced in `tools/harness-compare.py` (docstring, row fields, table header, `cell()` and
selftest) and in `tools/compare-attention-metrics.py`.

## Evidence

### The tool's own selftest

```
$ python tools/compare-attention-metrics.py --selftest
compare-attention-metrics: selftest ok
synthetic: interruptions_per_task=2.00 review_minutes=19.00 cost_per_gate=1800.00
EXIT:0
```

Synthetic record used: two attempts, `interruptions` 3 + 1, `review_minutes` 12.5 + 6.5, tokens 1500 + 300,
one `passed` outcome -> 2.00 per task, 19.00 minutes, 1800 tokens per gate. The selftest also asserts that an
attempt lacking both fields yields `None` (not 0), that a `refused: ...` record is not counted as a task, and
that a refused generation followed by a fresh session-1 pass counts the later generation only.

### `--report` on the real 2026-12-06f results file

```
$ python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06f.results.jsonl --out C:/tmp/attention-report-06f.md
harness-compare: wrote C:\tmp\attention-report-06f.md
  incomplete ranking refused: ... 95% CI for the difference -0.113 to 0.723; the interval includes zero ...
EXIT:1
```

The table gained the three columns; because that file's attempts carry neither attention field, both print
`not captured`, while `cost_per_gate` is derived:

```
| harness | version | attempted | first_run | assisted | minutes | min/solved task | cost_usd | tokens in/out | tokens/solved task | interruptions_per_task | review_minutes | cost_per_gate |
| plain | ... | 12/12 | 7/12 ... | 10/12 ... | 3.37 | 0.34 | $0.0000 | 9963/74 | 1004 | not captured | not captured | 1004 |
| omp | ... | 12/12 | 12/12 ... | 12/12 ... | 24.57 | 2.05 | $0.0000 | 4410/1149 | 463 | not captured | not captured | 463 |
| codex | ... | 9/12, 3 refused | 7/9 ... | 8/9 ... | 41.56 | 5.19 | $0.0000 | 5389/1533 | 865 | not captured | not captured | 672 |
| opencode | ... | 12/12 | 6/12 ... | 7/12 ... | 36.96 | 5.28 | $0.0000 | 6363/1256 | 1088 | not captured | not captured | 1088 |
```

### Gates and harness-compare's own selftest (2026-12-28)

```
$ python tools/harness-compare.py --selftest
harness-compare: selftest ok (...)
EXIT:0

$ python tools/gate-compare-interruptions.py
gate: OK - harness-compare reports interruptions_per_task and review_minutes
EXIT:0

$ python tools/check-docs.py --root .
check-docs: ok
EXIT:0
```

## What this does not prove

- No real arm was run and no attention numbers are published as measured for any harness: neither field is in the
  attempt schema yet, so the report says `not captured` rather than 0. The synthetic record is the only source of
  non-null `interruptions_per_task` and `review_minutes` in this row.
- Historical reports under `docs/HARNESS-COMPARE-*.md` are frozen artifacts and were not rewritten; only newly
  generated reports (`--run` / `--report`) carry the columns.
- The 2026-12-06f report regeneration exits 1 because of the existing unseparated-ranking rule on that historical
  file, not because of the attention columns.
