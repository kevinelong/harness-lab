# The two published 06c/06d reports carry their correction inside the reports themselves

Task `the-06c-and-06d-reports-carry-their-correction`. Follow-up to
`a-published-comparison-carries-its-corrections`: the `kind: correction` mechanism existed in
`tools/harness-compare.py`, but `docs/HARNESS-COMPARE-2026-12-06c.md` and
`docs/HARNESS-COMPARE-2026-12-06d.md` still kept the prompt-order correction only in
`docs/STATE-2026-12-06.md`.

## What changed (2026-12-14)

- Appended one `kind: correction` record (dated `2026-12-06`) to each results file with the tool's own
  `--correction` command:
  - `docs/HARNESS-COMPARE-2026-12-06c.results.jsonl`: `wrong` names the plain arm's `0/12 first_run` as a
    prompt-order artifact (`run_matrix` built the prompt before `copy_tree`, fixed in `7ae4855`) and states the
    `claude` row is valid and unaffected (`10/12 first_run`, `10/12 assisted`, `121.98 min`); `numbers` moves the
    plain control from `0/12` to `7/12 first_run` (`2.23 min`, `8634/63` tokens) on the fixed-control proof
    (`docs/evidence/plain-arm-sees-the-copy.md`), so `claude`'s lead is 3 tasks (`10 vs 7`), not 10 (`10 vs 0`),
    and points at the authoritative `2026-12-06e` pair (`plain 6/12`, `claude 12/12`).
  - `docs/HARNESS-COMPARE-2026-12-06d.results.jsonl`: same `wrong` (with `0.27 min`, 3 output tokens total, and
    the `claude` row `12/12 first_run`, `12/12 assisted`, `109.51 min`, slowest 955 s at the 1200 s floor);
    `numbers` moves the plain control from `0/12` to `7/12 first_run`, making `claude`'s lead 5 tasks (`12 vs 7`),
    not 12 (`12 vs 0`), records the authoritative `2026-12-06e` pair (`plain 6/12`, `claude 12/12`, lead 6), and
    states `claude 12/12 first_run` is unchanged.
- Re-rendered both reports with `--report --out` from their results files alone.
- The regenerated reports also gain the table columns added after they were first written
  (`min/solved task`, `tokens/solved task`), so the Markdown diff is larger than the inserted section; no
  attempt, number-of-attempt or ranking text changed.

## Evidence

### Commands, 2026-12-14

```
$ python tools/harness-compare.py --correction '{"date":"2026-12-06",...}' --results docs/HARNESS-COMPARE-2026-12-06c.results.jsonl
harness-compare: recorded a correction dated 2026-12-06 in docs/HARNESS-COMPARE-2026-12-06c.results.jsonl
$ python tools/harness-compare.py --correction '{"date":"2026-12-06",...}' --results docs/HARNESS-COMPARE-2026-12-06d.results.jsonl
harness-compare: recorded a correction dated 2026-12-06 in docs/HARNESS-COMPARE-2026-12-06d.results.jsonl
$ python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06c.results.jsonl --out docs/HARNESS-COMPARE-2026-12-06c.md
harness-compare: wrote C:\Users\kevin\harness-lab-work\the-06c-and-06d-reports-carry-their-correction\docs\HARNESS-COMPARE-2026-12-06c.md
  corrections: 1 rendered in the report
06c rc=0
$ python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06d.results.jsonl --out docs/HARNESS-COMPARE-2026-12-06d.md
harness-compare: wrote C:\Users\kevin\harness-lab-work\the-06c-and-06d-reports-carry-their-correction\docs\HARNESS-COMPARE-2026-12-06d.md
  corrections: 1 rendered in the report
06d rc=0
```

Both `--report` commands exit 0 with `1 rendered in the report`.

### Rendered reports

```
$ grep -n '^## Corrections\|^- \*\*2026-12-06\*\*\|^| claude |' docs/HARNESS-COMPARE-2026-12-06c.md
17:| claude | 2.1.266 (Claude Code) | 12/12 | 10/12 | 10/12 | 121.98 | 12.20 | $0.0000 | 5649/1365 | 701 |
25:## Corrections
29:- **2026-12-06** - wrong: the plain arm 0/12 first_run is a prompt-order artifact, ... - numbers moved: ...
$ grep -n '^## Corrections\|^- \*\*2026-12-06\*\*\|^| claude |' docs/HARNESS-COMPARE-2026-12-06d.md
17:| claude | 2.1.266 (Claude Code) | 12/12 | 12/12 | 12/12 | 109.51 | 9.13 | $0.0000 | 6097/599 | 558 |
25:## Corrections
29:- **2026-12-06** - wrong: the plain arm 0/12 first_run (0.27 min, 3 output tokens total) is a prompt-order artifact, ... - numbers moved: ...
```

Each report's `## Corrections` section names the prompt-order artifact as what was wrong, the `plain` control
`0/12 -> 7/12` and the resulting lead change as the numbers that moved, and states the `claude` row is valid and
which of its numbers are unchanged (`10/12 first_run` in `06c`, `12/12 first_run` in `06d`). The reports' task
tables still show the `claude` rows as recorded.

### Results-file records

Last line of each results file is the appended correction, read back by `load_results()` during `--report`:

```
docs/HARNESS-COMPARE-2026-12-06c.results.jsonl correction   (date 2026-12-06)
docs/HARNESS-COMPARE-2026-12-06d.results.jsonl correction   (date 2026-12-06)
```

## Static check

```
$ python tools/check-docs.py --root .
check-docs: 198 markdown file(s) under C:\Users\kevin\harness-lab-work\the-06c-and-06d-reports-carry-their-correction
check-docs: ok
rc=0
```
