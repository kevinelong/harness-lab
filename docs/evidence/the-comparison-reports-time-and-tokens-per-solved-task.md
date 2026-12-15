# The comparison reports time and tokens per solved task, not just per run

Task `the-comparison-reports-time-and-tokens-per-solved-task`. Market 2026-12-07: garrytan/g-harness-evals ranks
harnesses by cost per solved task and FrontierHarness quotes $/task per model; our local tariff is zero, so the
comparable currencies are wall-clock minutes and tokens.

The old table gave `minutes` and `tokens in/out` over the whole run, which cannot compare arms that solved different
numbers of tasks. `HARNESS-COMPARE-2026-12-06e` is the case: claude spent 137.53 min and plain 2.57 min, but nothing
on the page divided either by what the arm solved.

## What changed, in `tools/harness-compare.py`

1. **`solved_tasks(row)`** names the denominator: a task is solved when its acceptance passed on either session.
   `assisted` already counts a first-session pass as well as a second-session one, so it is that count.
2. **`per_solved(row, col)`** divides the row's own totals - `minutes`, or `tokens_in + tokens_out` - by that count.
   The totals cover every attempt on disk, failed ones included, so a retry or a task that never passed stays in
   the numerator and an arm that needed one pays for it. No new measurement: the ratios are a function of the
   attempt records the results file already holds.
3. **`rows_from_results()` records `solved`, `minutes_per_solved` and `tokens_per_solved`** on every row, so
   `--report` and a finished `--run` print the same numbers from the same file.
4. **The main table gains two columns**, `min/solved task` and `tokens/solved task`, right after the totals they
   divide. The unit is in the header, and the "How a number is made" paragraph states the denominator and that
   failed spend is kept. An arm with zero solves prints `unavailable (0 solved)` rather than dividing by zero;
   missing token counters print `unavailable (no token counters)`.
5. **`--selftest` writes a stub results file** with two arms - one solved at its first session, one only at its
   second - and asserts the arithmetic by hand, then through the rendered table and through `--report` itself.

## Evidence

### The selftest proves the arithmetic (2026-12-07)

```
$ python tools/harness-compare.py --selftest
...
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, ..., time and tokens per solved task on a stub file
with a first-session and a second-session solve, ...)
```
Exit 0, 115.67 s.

The stub file (`per-solved.jsonl` inside the selftest's temp dir) holds two tasks reached by each arm:

| arm | attempts on disk | solved | minutes | tokens in+out | expected min/solved | expected tokens/solved |
|---|---|---|---|---|---|---|
| `stub-atonce` | pass at session 1 (120 s, 1000/500); failed `never-solved` (30 s, 300/100) | 1 | 150 s = 2.5 | 1900 | 2.50 | 1900 |
| `stub-onsecond` | failed at session 1 (60 s, 400/100); pass at session 2 (180 s, 600/300) | 1 | 240 s = 4.0 | 1400 | 4.00 | 1400 |

Asserted in the selftest, not derived from the code's own output:

- `stub-atonce`: `solved == 1`, `minutes == 2.5`, `minutes_per_solved == 2.5`, `tokens_per_solved == 1900`;
  the failed `never-solved` task's 30 s and 400 tokens are inside those totals.
- `stub-onsecond`: `solved == 1`, `minutes == 4.0`, `minutes_per_solved == 4.0`, `tokens_per_solved == 1400`;
  dropping the 60 s failed first session would have printed 3.0 and 900, so its presence proves the retry is
  visible.
- `cell()` prints `2.50` / `1900`; the rendered table's row for each arm carries those values; the header carries
  both `min/solved task` and `tokens/solved task`.
- An arm with `assisted == 0` prints `unavailable (0 solved)`.
- `--report` on the stub file exits 0 and its report carries both arms' ratios and both unit names.
- `report_complete()` is unchanged and returns no problem for the stub file: a per-solved ratio is not a required
  column, so an arm that solved nothing does not make the comparison incomplete.

### The real 06e file, through `--report` (2026-12-07)

```
$ python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06e.results.jsonl --out <temp>/06e.md
harness-compare: wrote <temp>/06e.md
$ echo $?
0

| harness | version | attempted | first_run | assisted | minutes | min/solved task | cost_usd | tokens in/out | tokens/solved task |
|---|---|---|---|---|---|---|---|---|---|
| plain | plain arm (one minimal session loop, no tools) | 12/12 | 6/12 | 6/12 | 2.57 | 0.43 | $0.0000 | 6823/64 | 1148 |
| claude | 2.1.266 (Claude Code) | 12/12 | 12/12 | 12/12 | 137.53 | 11.46 | $0.0000 | 6100/728 | 569 |
```

Arithmetic check against the same file: 137.53 / 12 = 11.46 and (6100+728) / 12 = 569 for claude; 2.57 / 6 = 0.43
and (6823+64) / 6 = 1148 for plain. The 24 attempt records are read from disk, and the report is regenerated from
the file alone, as `--report` is specified to do.

`cost_usd` per solved task is deliberately not added: the local tariff is $0.00 per 1M tokens, so it would be a
column of zeros - the market row's note says time and tokens are the local currency.

### Re-verification at 2026-12-14

The row was reset pending by the manager after the 15:26 round's gate failed to start (Q52, a quoting bug in
`tools/rounds.ps1`, fixed in `9e7df28`). The feature itself landed 2026-12-07 in `b1ebf40`, merged in `2088f03`,
and is an ancestor of this branch's HEAD.

- `python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06e.results.jsonl --out <temp>/06e.md`:
  exit 0. Header `| harness | version | attempted | first_run | assisted | minutes | min/solved task | cost_usd |
  tokens in/out | tokens/solved task |`; plain `0.43` min/solved and `1148` tokens/solved; claude `11.46`
  min/solved and `569` tokens/solved.
- `python tools/harness-compare.py --selftest`: ran 149.06 s, exit 1. The only FAIL lines are `stub-first:
  first_run/assisted 6/6, expected 12/12`, `stub-late: 0/6, expected 0/12` and `stub-timed: 6/6, expected 12/12`.
  Six of the twelve tasks (`rows-gate-*` x4, `tasks-gate-*` x2) use `python tools/check-task-set.py --root .` as
  acceptance, and that command is currently red in this tree on pre-existing malformed `docs/rows` specs
  (`budget` null, missing `status`/`position`), independent of this row. None of the per-solved assertions failed.
- An independent two-arm stub file driven through `load_results`, `rows_from_results` and `render_report`:
  `arm-once` solved 1, 2.0 min, 2.0 min/solved, 1500 tokens/solved; `arm-second` solved 1, 4.0 min, 4.0
  min/solved, 1400 tokens/solved (failed first session and second-session pass both counted); the header names
  both units.
- Project gate `python tools/check-docs.py --root . && python tools/check-claims.py --root .`: exit 0.

## Limitations

- The ratio is time over the sessions this tool started, not the arm's process time outside them; it inherits the
  definition of `minutes` already in the table.
- A refused prompt contributes its recorded seconds to `minutes` (it is an attempt on disk) but cannot solve a
  task, so an arm whose prompts were refused shows a high ratio; the refusal itself is already named in the report.
- The unit is minutes and tokens, not dollars; converting needs a tariff, which a local run does not have.
