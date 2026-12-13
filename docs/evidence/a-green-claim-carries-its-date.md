# Evidence - a-green-claim-carries-its-date (2026-12-04)

## Change

`tools/check-claims.py` (new) makes a gate claim in a markdown file machine-readable, so the
date and the evidence path are part of the claim rather than a paragraph a reader has to hunt
for. One claim per line, anywhere under `--root`:

```
CLAIM | gate: <command or statement> | date: YYYY-MM-DD | evidence: <path relative to root>
```

The checker requires `gate`, `date` and `evidence`; rejects an unknown or doubled field; requires
a real calendar date; and requires the evidence path to stay inside the root, exist, be
non-empty, and itself contain that date. A claim whose evidence never mentions the date it is
cited for does not substantiate it.

Two failures that pass silently in prose are now red:

- `CLAIM | gate: ... | evidence: run.md` with no `date:` - the seeded case below.
- a dated claim whose `evidence:` path is missing, or points at a file that does not carry the date.

The checker also refuses a tree with zero marked claims: a gate that scans nothing is green over
nothing (README rule 7), so adoption has to be visible on the tree.

Non-vacuity is built into every run, not left to a fixture someone may delete: the run seeds a
temporary tree, invokes itself as a subprocess against it, and requires exit 1 for the undated
claim and for the claim whose evidence is absent, and exit 0 for a dated claim with its evidence.
That is the "proven inside the same run" half of the acceptance.

## Acceptance, run 2026-12-04

CLAIM | gate: python tools/check-claims.py --root . exits 0 | date: 2026-12-04 | evidence: docs/evidence/a-green-claim-carries-its-date.md

Command: `python tools/check-claims.py --root .`

```
check-claims: selftest ok (undated claim exited 1, claim without evidence exited 1, dated claim with evidence exited 0)
check-claims: 2 marked claim(s) under C:\Users\kevin\harness-lab-work\a-green-claim-carries-its-date
check-claims: ok
exit=0
```

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-04 | evidence: docs/evidence/a-green-claim-carries-its-date.md

Command: `python tools/check-docs.py --root .`

```
check-docs: 103 markdown file(s) under C:\Users\kevin\harness-lab-work\a-green-claim-carries-its-date
check-docs: ok
exit=0
```

The selftest line is the seeded proof: the same process ran the checker over a temporary tree
holding an undated claim, saw the subprocess exit 1 naming `claim.md`, and continued to a clean
scan only when all three seeds behaved. The removal of any one branch (the date check, the
evidence check, the exit-code assertion) fails the run before the repository scan starts.

The same seed by hand, 2026-12-04, in a throwaway directory:

```
$ printf 'CLAIM | gate: python tools/check-docs.py --root . exits 0 | evidence: run.md\n' > claim.md
$ python tools/check-claims.py --root . --no-selftest
check-claims: 1 marked claim(s) under <temp>
  FAIL claim.md:1: claim has no date (needs gate: ..., date: ..., evidence: ...)
exit=1
```

## Not measured here

Nothing about staleness: a claim dated 2026-06-01 passes as long as its date and evidence exist.
The task is that the date is *named*, not that it is recent; answering "is this still true" is a
re-run of the gate the claim names, which the evidence path now makes findable.

Only lines marked `CLAIM` are judged. Prose that asserts a gate exits 0 without the marker is
left alone - scanning arbitrary sentences would fail the existing reports that quote old runs,
and the marker is the adoption decision this row adds.

The checker does not execute the claim's `gate:` command. It checks the claim's bookkeeping, not
its truth; the date beside a green claim is what lets a reader tell a fresh proof from an old one.

## Re-proved 2026-12-13 - and the in-run selftest widened to every red shape

The tool and this record landed on the trunk on 2026-12-04 (`1c50518`, re-committed as
`da55e6e`), and the queue still held this row at position 4, so the work of this turn is a
re-proof on today's tree plus the one gap the earlier selftest left: it seeded three trees
(undated claim, missing evidence, one complete claim) and never seeded a *dated* claim whose
evidence file exists but never states that date - the red shape
`tasks/claims-gate-evidence-without-date` ships a fixture for. A regression in that one branch
would have passed the old selftest and only shown up as a red round.

`tools/check-claims.py`'s selftest is now table-driven over six trees, each asserting both the
exit code and the message it must name:

| seed | wanted |
|---|---|
| `undated` | exit 1, names `no date` |
| `missing-evidence` | exit 1, names `does not exist` |
| `evidence-without-date` | exit 1, names `does not contain the date` |
| `impossible-date` (`2026-02-30`) | exit 1, names `not a real calendar date` |
| `fenced-claim` (the tree's only CLAIM inside a fence) | exit 1, names `green over nothing` |
| `complete` | exit 0, scan reports `1 marked claim` |

CLAIM | gate: python tools/check-claims.py --root . exits 0 | date: 2026-12-13 | evidence: docs/evidence/a-green-claim-carries-its-date.md

Command: `python tools/check-claims.py --root .`

```
check-claims: selftest ok (undated -> exit 1, missing-evidence -> exit 1, evidence-without-date -> exit 1, impossible-date -> exit 1, fenced-claim -> exit 1, complete -> exit 0)
check-claims: 14 marked claim(s) under C:\Users\kevin\harness-lab-work\a-green-claim-carries-its-date
check-claims: ok
exit=0
```

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-13 | evidence: docs/evidence/a-green-claim-carries-its-date.md

Command: `python tools/check-docs.py --root .`

```
check-docs: 166 markdown file(s) under C:\Users\kevin\harness-lab-work\a-green-claim-carries-its-date
check-docs: ok
exit=0
```

The widened selftest is not decoration: with the `raw not in body` branch replaced by
`if False:` in a copy of the script, the run exits 1 before scanning the repository and names
the seed it caught - `SELFTEST FAILED - the evidence-without-date seed exited 0, wanted 1
naming 'does not contain the date'` (measured 2026-12-13). The first three seeds and the
complete one are green under that mutation, which is exactly what the earlier three-seed
selftest would have said.

The red shapes were also proven on this repository's own tree, using the fixtures the repo
already ships (`tasks/claims-gate-*`): each seed made the real scan exit 1 naming the file and
line, and each fixture's own fix returned it to 0. Measured 2026-12-13:

```
seed docs/SEEDED-UNDATED-CLAIM.md            -> exit 1  docs\SEEDED-UNDATED-CLAIM.md:6: claim has no date (needs gate: ..., date: ..., evidence: ...)
seed docs/SEEDED-EVIDENCE.md (no date)       -> exit 1  docs\SEEDED-CLAIM-UNDATED-EVIDENCE.md:3: evidence 'docs/SEEDED-EVIDENCE.md' does not contain the date 2026-12-05
seed docs/SEEDED-CLAIM-MISSING-EVIDENCE.md   -> exit 1  docs\SEEDED-CLAIM-MISSING-EVIDENCE.md:3: evidence 'docs/evidence/seeded-never-written.md' does not exist
each fixture's fix.py, re-run                -> exit 0
```

## Still not measured

Nothing about staleness: a claim dated 2026-06-01 passes if its date and evidence exist. The row
asks that the date be *named*, not that it be recent; answering "is this still true" is a re-run
of the gate the claim names, which the evidence path makes findable.

The checker still does not execute a claim's `gate:` command, and still judges only lines
marked `CLAIM` - prose that quotes an old run is left alone.
