# A published comparison carries its corrections, with dates and reasons, in the report itself

Task `a-published-comparison-carries-its-corrections`. Market 2026-12-07: garrytan/g-harness-evals keeps its
corrections inside the rankings it publishes - `Corrected 2026-11-09: cost per solved task no longer counts
reservation charges ...`, and a 2026-11-10 entry for an egress cutoff that charged for calls it killed
(https://github.com/garrytan/g-harness-evals, read 2026-12-07) - because a number that changes after publication
must say so where the number is read.

Our case, 2026-12-06: `HARNESS-COMPARE-2026-12-06c` and `-06d` keep valid claude rows whose plain `0/12` was a
prompt-order artifact. The correction was written into `docs/STATE-2026-12-06.md` and row notes, not into the
reports a reader opens. Before this change there was no way to put one there: `--report` was a pure function of
attempt records, and `load_results()` refused any record kind other than run/meta/end/attempt/harness.

## What changed, in `tools/harness-compare.py`

1. **A `kind: correction` record** appended to a finished `results.jsonl`:

   ```json
   {"kind": "correction", "date": "2026-12-06",
    "wrong": "the plain arm 0/12 in this run was produced by prompt ordering, not by the control harness itself; the claude rows are valid",
    "numbers": "plain 0/12 is not a control score and must not be quoted as a lead; claude 10/12 unchanged"}
   ```

2. **`Results.correction(date, wrong, numbers)`** writes it, refusing a blank field. The file stays append-only,
   so the correction sits beside the attempts it corrects.

3. **`load_results()` accepts the new kind.** It is counted as neither an attempt nor an end record, so it cannot
   change `complete`, the rankings, or any number. `meta['corrections']` carries the list in file order. A
   correction missing `date`, `wrong` or `numbers` is refused by name, because a note without them cannot be read
   as a correction:

   ```
   harness-compare: <path> line N is a correction without numbers - a correction names the date it was made, what
   was wrong and which numbers moved
   ```

4. **`render_report()` prints `## Corrections`** after the ranking and before "How a number is made" - the section
   a reader of the table meets next - stating the date, what was wrong and which numbers moved, with no heading at
   all when the file holds no correction record.

5. **CLI:** `--correction '<json>' --results <file>` appends a correction to a finished run and refuses a file that
   is not a results file (`load_results()` is called first). `--report` announces
   `corrections: N rendered in the report`.

A correction recorded after the report was first written therefore needs no new report function and no edit to the
Markdown: the same `--report` call, over the same results file, renders the expanded report.

## Evidence

### The selftest proves it, 2026-12-07

```
$ python tools/harness-compare.py --selftest
... a correction appended after its report was first written rendered in it while an uncorrected file prints no
such heading and an incomplete one is refused, ...
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, ...)
```

Exit 0, 124.03 s. The block runs on a stub comparison that clears the plain arm and holds no correction record:

- before: `assert '## Corrections' not in text`;
- one `Results(path, append=True).correction(...)` with `date=2026-12-06`, a `wrong` naming the prompt-order
  artifact and `numbers` naming `plain 0/12` / `claude 10/12`;
- after, through `report_from_results()` on the same file: exactly one `## Corrections` heading, the date and both
  texts present, the report byte-different from the uncorrected one, and the report with the section removed equal
  to the uncorrected report - so the correction changed only its own section;
- the completeness verdict (`problems`) is identical before and after: a correction cannot make a run look
  complete or incomplete;
- `load_results()` reads the record back (`corrections[0]['date'] == '2026-12-06'`);
- a copy of the file with a correction missing `numbers` is refused, and the refusal names `numbers`.

### A correction added after publication, on real published data, 2026-12-07

The published results files are evidence and this row does not declare them, so the demonstration runs on a copy
of `docs/HARNESS-COMPARE-2026-12-06c.results.jsonl` in `%TEMP%`:

```
$ python tools/harness-compare.py --report "$T/06c.jsonl" --out "$T/before.md"
harness-compare: wrote ...\before.md
$ grep -c '^## Corrections' "$T/before.md"
0
$ python tools/harness-compare.py --correction '{"date":"2026-12-06","wrong":"the plain arm 0/12 in this run was
produced by prompt ordering, not by the control harness itself; the claude rows are valid","numbers":"plain 0/12 is
not a control score and must not be quoted as a lead; claude 10/12 unchanged"}' --results "$T/06c.jsonl"
harness-compare: recorded a correction dated 2026-12-06 in ...\06c.jsonl
$ python tools/harness-compare.py --report "$T/06c.jsonl" --out "$T/06c.md"
harness-compare: wrote ...\06c.md
  corrections: 1 rendered in the report
$ diff "$T/before.md" "$T/06c.md"
24a25,30
> ## Corrections
>
> A number in this report changed after it was first published. Each entry dates the correction, names what was wrong and states which numbers moved; the table above is the corrected version.
>
> - **2026-12-06** - wrong: the plain arm 0/12 in this run was produced by prompt ordering, not by the control harness itself; the claude rows are valid - numbers moved: plain 0/12 is not a control score and must not be quoted as a lead; claude 10/12 unchanged
>
```

The diff is the whole change: one insertion, no other byte moved, on a 12-task, two-arm published run.

### Refusals, 2026-12-07

| input | result |
|---|---|
| correction without `numbers` | exit 2, `--correction takes exactly {"date", "wrong", "numbers"}; missing: numbers` |
| correction with an extra key `note` | exit 2, `...; unknown key(s): note` |
| `--correction` with no `--results` | exit 2, `--correction needs --results <results.jsonl> to append to` |
| `--results` a file that is not a results file | exit 1, `... line 1 is not JSON (an interrupted write?)` |

## Limit and follow-up

The mechanism is in the tool; the two published reports that need it (`HARNESS-COMPARE-2026-12-06c.md` and
`-06d.md`) still carry the correction only in the state note, because this row's declaration names only
`tools/harness-compare.py` and this file. A pending worker row, `the-06c-and-06d-reports-carry-their-correction`,
was filed for that: append the `kind: correction` record to each results file and re-render the report with
`--report`.

## Re-verification on the current tree, 2026-12-14

The implementation from 2026-12-07 (`f3d2ad5`) is in this tree unchanged; the row was re-claimed against a plan
index that still listed it pending, so this turn re-ran the acceptance checks rather than re-implementing them.

- `python tools/harness-compare.py --selftest` -> exit 0, 181.4 s on this machine. The selftest prints the
  correction block's own claim: "a correction appended after its report was first written rendered in it while an
  uncorrected file prints no such heading and an incomplete one is refused".
- No-correction file: a `%TEMP%` copy of `docs/HARNESS-COMPARE-2026-12-06f.results.jsonl` (0 correction records)
  rendered by `--report`: `grep -c '^## Corrections'` = 0.
- Correction added after publication, same file, `--correction '{"date":"2026-12-14","wrong":"re-verification
  fixture","numbers":"none moved"}' --results ...`: `--report` announced `corrections: 1 rendered in the report`;
  `grep -c '^## Corrections'` = 1; `diff before.md after.md` was exactly `28a29,34`, the inserted section and
  nothing else.
- Refusal: the same `--correction` with `numbers` omitted exited 2 with
  `--correction takes exactly {"date", "wrong", "numbers"}; missing: numbers`.
- `docs/HARNESS-COMPARE-2026-12-06c.results.jsonl` and `-06d.results.jsonl` now each already hold one correction
  record (landed by the follow-up row); rendering 06c a second time with one more correction appended shows
  `corrections: 2 rendered in the report` and a one-line diff, so multiple dated corrections accumulate in file
  order.
