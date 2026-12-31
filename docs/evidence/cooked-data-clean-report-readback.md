# Evidence - arXiv 2612.49090 "Cooked Data, Clean Report" readback (2026-12-31)

## Change

Read-only readback. **Files changed: none today** beyond this evidence file and the row's seeded
gate `tools/gate-cooked-data-clean-report-readback.py` (`kind: none`), which was tightened in this
row from bare substrings to the claims the acceptance names. No harness-lab tool, evidence-note
template or `tools/harness-compare.py` report format was changed.

Gate at base, before this file existed (2026-12-31):

```
$ python tools/gate-cooked-data-clean-report-readback.py
gate: FAIL - docs/evidence/cooked-data-clean-report-readback.md is missing
exit=1
```

After this file: exit 0 (`gate: OK - 2612.49090 recorded with its plausibility consequence`).

## Source finding - arXiv 2612.49090 "Cooked Data, Clean Report: Language Models Vouch for Fabricated Research Results"

- Author: Zhen Yang. Categories cs.CL, cs.DL.
- **Submitted 2026-12-30T18:43Z; announced 12-31** (scan: `HARNESS-NEWS-2026-12-31.md`
  section 1.7, `SOURCES.md:2011`).
- Primary abstract read 2026-12-31 at https://arxiv.org/abs/2612.49090; it agrees with the scan's
  figures, so no correction is recorded.

### Design

**14 current models** on **240 fabricated and 120 genuine results tables**. In each fabricated
table flaws of a known kind were planted and everything else kept consistent; the paper releases
the items, all model answers, and the scoring and label-verification code.

### Measured

| item kind | models solve |
|---|---|
| the numbers **contradict each other** | **70.8%** |
| every number is possible but the table as a whole is **too regular** for independent experiments (e.g. one column equals another plus a constant) | **5.4%** |
| the same too-regular items with a **checklist that names each kind of flaw** | **25.4%** |

The too-regular items are **missed by almost all models**; the checklist more than quadruples the
score but changes what models say when they miss one. When models accept a table in which one
row or column was derived from others, they state in **78%** of cases that no such relation
exists, mostly without showing any comparison - and say the same about **83%** of the genuine
tables they accept. A clean report therefore does not show that the data are real.

## Caveats

- **Table-only audit.** The task is a results table on its own; the paper measures what a model
  can tell from numbers that look independent, not from the methods, the raw data, the figures
  or the rest of a paper. A clean verdict says nothing beyond the table's internal consistency.
- **Synthetic flaws.** The fabricated tables carry **planted flaws of a known kind** with
  everything else consistent; real cooked data need not have a single checkable flaw shape, so
  5.4% is a rate on the planted too-regular construction and not a real-world detection rate.
- **The checklist does not solve the problem**: it raises 5.4% -> 25.4% and changes what models
  say when they miss, and the 78% / 83% null-comparison figures come from the paper's own
  scoring, not from any measurement here.

## Consequence for our evidence notes and harness-compare reports

Both are reports a model or a worker writes about numbers it produced, and the paper's asymmetry
lands directly on them: **a report whose numbers are internally contradictory is caught by a
reader or a gate 70.8% of the time, while a report that is merely too regular - every figure
possible, one column suspiciously equal to another plus a constant, totals that sum exactly, rates
that all land on round values - is flagged only 5.4% of the time**. A too-regular report therefore
**hides errors that a contradiction does not**: passing its consistency checks is not evidence the
numbers were measured, only evidence they do not clash.

- For **our evidence notes** (`docs/evidence/*.md`): a table of measurements that is perfectly
  tidy - identical deltas, rows that are scalar copies of each other, percentages that all come
  out on one decimal place - is the shape the paper says nobody checks, including us. A note that
  quotes a table should carry the **raw command output or source line** (`SOURCES.md`, the run's
  log) so a reader can compare against a source rather than against the table's own arithmetic,
  and a helper that checks a note should flag **too-regular relations** (constant column offsets,
  duplicated columns, exact-sum rows) as loudly as it flags contradictions.
- For **`tools/harness-compare.py` reports** (`docs/HARNESS-COMPARE-*.md`): the tables it
  renders carry rates, CIs, token counts and cost columns. A run where every arm's tokens, times
  or costs are suspiciously regular, or where one column is a constant offset from another, is
  indistinguishable from cooked numbers by an arithmetic check - which is why the report already
  records the **model path/size/mtime/build, the server argv, the load gates and a "How a number
  is made" line** per column. That provenance is the check that a regularity test cannot give: the
  defence against the too-regular case is a **source outside the table**, not a clean-looking one.
- **Not measured here**: no change was made to any gate, note template or report format today;
  the paper's rates were not re-run on our notes or reports. A future row that wanted to act on
  this would add a regularity check to `tools/check-claims.py` or grep the evidence notes for
  constant-offset columns and see whether it fires on historical notes before trusting it - not
  assert from this paper alone.

## Files

`docs/evidence/cooked-data-clean-report-readback.md` (this file) and
`tools/gate-cooked-data-clean-report-readback.py`. **Harness-lab tool files changed today: none.**
`tools/harness-compare.py` and `docs/HARNESS-COMPARE-*.md` were read, not edited.

## Verification, run 2026-12-31

Before this file existed: `python tools/gate-cooked-data-clean-report-readback.py` -> exit 1
(`evidence ... is missing`).

CLAIM | gate: python tools/gate-cooked-data-clean-report-readback.py exits 0 | date: 2026-12-31 | evidence: docs/evidence/cooked-data-clean-report-readback.md

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-31 | evidence: docs/evidence/cooked-data-clean-report-readback.md

CLAIM | gate: python tools/check-claims.py --root . exits 0 | date: 2026-12-31 | evidence: docs/evidence/cooked-data-clean-report-readback.md

After this file, on this worktree (2026-12-31):

```
$ python tools/gate-cooked-data-clean-report-readback.py
gate: OK - 2612.49090 recorded with its plausibility consequence
exit=0

$ python tools/check-docs.py --root .
check-docs: ok
exit=0

$ python tools/check-claims.py --root .
check-claims: ok
exit=0
```

## Not measured here

- The paper's full text was not read; the numbers (14 models, 240 / 120 tables, 70.8%, 5.4%,
  25.4%, 78%, 83%) are quoted from the primary abstract read 2026-12-31 and
  `HARNESS-NEWS-2026-12-31.md` section 1.7 / `SOURCES.md:2011`.
- No regularity check was run against our existing evidence notes or harness-compare reports;
  the consequence is a stated mapping, not a measurement of our corpus.
