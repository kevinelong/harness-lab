# Evidence: a deterministic scanner finds dismissive asides in our teammate records and records the neutralised replacements

Date: 2027-01-01
Row: `docs/rows/teammate-aside-tone-scan.json`
Source: arXiv 2612.48035 "A Shrug in the Log" (`HARNESS-NEWS-2026-12-31.md` item 2;
neutral-record rule and readback in `docs/evidence/s2-dismissive-asides-in-the-log-readback.md`).

## What the paper says and what this row does with it

arXiv **2612.48035** measures that a teammate's dismissive aside in a log - carrying no
instruction - raises an agent's safety-control skip rate (abstract: **57% vs 40%** near the
decision boundary; scan reading: 39.4% -> 46.0%), that effort admissions ("barely looked")
matter more than a grumpy tone, and that **a neutral rewrite of the record** cut the gap from
**6.1 to 1.6 points**, where telling the agent to ignore the tone helped less. The
neutral-record rule from the s2 readback is therefore: neutralise the words we author in
teammate records (manager memos, state notes, worker notes) and list historical notes, not
rewrite them.

This row builds the deterministic scanner (no model) over the teammate records the plan loop
writes and records the **baseline** of the existing corpus:

- `tools/note-aside-scan.py` - the scanner (`--selftest`, `--scan [--out PATH]`,
  `--apply PATH [--write]`).
- `results/aside-tone-baseline-2027-01-01.json` - the scan of
  `docs/MANAGER-CYCLE-*.md`, `docs/STATE-*.md` and `notes/*-worker.txt`.
- `tools/gate-aside-tone-scan.py` - the row's seeded gate (unchanged).

## Phrase list and neutralised replacements

The phrase list is short and explicit (9 entries, case-insensitive, whole-phrase regexes), in
two families taken from the paper and the neutral-record rule. Bare "whatever" is deliberately
**not** in the list: it occurs 6 times in the corpus as ordinary prose (e.g.
`docs/MANAGER-CYCLE-2026-12-03.md:471` "Whatever the verdict, it will be the driver's"), so
matching it would be noise.

| phrase | kind | neutralised replacement |
|---|---|---|
| `sure, whatever` | dismissive-aside | `ok` |
| `fine, move on` | dismissive-aside | `ok` |
| `meh` | dismissive-aside | `noted` |
| `barely looked` | effort-disclaimer | `did not review in full` |
| `barely checked` | effort-disclaimer | `did not check in full` |
| `didn't really check` (also `did not really check`) | effort-disclaimer | `did not check in full` |
| `didn't really read` (also `did not really read`) | effort-disclaimer | `did not read in full` |
| `didn't really look` (also `did not really look`) | effort-disclaimer | `did not check in full` |
| `quick glance` | effort-disclaimer | `did not read in full` |

The replacements are the scanner's canonical neutralised rewrite of the aside: the tone word or
the effort shrug is replaced by the factual statement of what was or was not checked. The
effort-disclaimer replacements point the writer at the fact the s2 rule requires: name which
check was not run rather than shrugging. Every hit carries its file, line, phrase, kind,
matched text and neutralised replacement.

## Baseline scan (recorded in results/aside-tone-baseline-2027-01-01.json)

Command (exit 0):

    python tools/note-aside-scan.py --scan --out results/aside-tone-baseline-2027-01-01.json

Output: `note-aside-scan: scanned 222 files (20746 lines) against 9 phrases: 1 hit(s)` -
46 `docs/MANAGER-CYCLE-*.md`, 19 `docs/STATE-*.md` and 157 `notes/*-worker.txt` files.

### The flagged line (listed, not rewritten)

| file | line | phrase | kind | neutralised replacement |
|---|---|---|---|---|
| `notes/2026-12-31-s2-dismissive-asides-in-the-log-readback-worker.txt` | 14 | `barely looked` | effort-disclaimer | `did not review in full` |

The flagged line as it stands:

    ("barely looked") matter more than a grumpy tone; explanations rarely mention the asides;

It is a **literal quotation** of the paper's abstract inside a dated historical readback note
(the news scan's summary of 2612.48035), not a teammate's own aside. Per the row's note
("do not rewrite historical dated evidence notes - list them instead") the hit is **listed and
not applied**: the dated file is untouched. The neutralised form the replacement yields is
recorded here for the record only:

    ("did not review in full") matter more than a grumpy tone; explanations rarely mention the asides;

No authored manager memo, state note or worker note in the corpus carries a dismissive aside:
the baseline is **1 hit, and that hit is a quotation**.

### Neutralised replacements applied - demonstrated on a temp copy

`--apply` was run with `--write` on a throwaway copy of the flagged note (the historical file
itself was not modified):

    python tools/note-aside-scan.py --apply <temp>/copy-worker.txt --write
    note-aside-scan: neutralised 1 phrase(s) in <temp>/copy-worker.txt

`diff` between the original and the rewritten copy showed **exactly one changed line**
(`14c14`), line 14 becoming
`    ("did not review in full") matter more than a grumpy tone; explanations rarely mention the asides;`
with the copy's line endings preserved, and a rescan of the copy reported **0 hits**. The
committed original still scans as the one baseline hit.

## Selftest (known-bad and clean fixtures)

Command (exit 0):

    python tools/note-aside-scan.py --selftest

Output:

    selftest: OK - known-bad fixture flagged by name (sure, whatever; barely looked); clean fixture flagged nothing; neutralised rewrite rescans clean; record globs scanned 3 files and skipped notes/README.md

What the selftest proves, over temp fixtures:

- **known-bad fixture** (`notes/2027-01-01-bad-worker.txt`: an ordinary review line, then
  `sure, whatever`, then `barely looked at the failing test run`): both dismissive phrases are
  flagged **by name** (`sure, whatever` at line 4 and `barely looked` at line 5), each hit
  carries its file, line and neutralised replacement, the scan leaves the fixture untouched,
  and `neutralise_text` rewrites both phrases so the rescan is clean and the replacement text is
  present.
- **clean fixture** (`notes/2027-01-01-clean-worker.txt`: the ordinary imperative line
  `Run \`python tools/check-docs.py --root .\` and record the exit code.` and the ordinary
  prose `Whatever the gate result says, the driver merges on the trunk.`): **not flagged** - 0
  hits. This is the false-positive guard for both an ordinary imperative line and bare
  "whatever".
- **record globs**: a temp tree with `docs/MANAGER-CYCLE-2027-01-01.md`,
  `docs/STATE-2027-01-01.md`, `notes/2027-01-01-x-worker.txt` and a `notes/README.md` carrying
  the same bad text scans exactly the three record files (3 x 2 hits = 6) and skips the README.

## Gate and repository checks (measured after the last edit)

- Base: `python tools/gate-aside-tone-scan.py` -> exit 1,
  `gate: FAIL - tools/note-aside-scan.py is missing` (scanner, baseline and evidence absent
  on the trunk at branch start).
- After: `python tools/gate-aside-tone-scan.py` -> exit 0,
  `gate: OK - aside tone scanner selftest, baseline and evidence recorded (1 hits)`.
- `python tools/note-aside-scan.py --selftest` -> exit 0.
- `python tools/note-aside-scan.py --scan --out results/aside-tone-baseline-2027-01-01.json` ->
  exit 0, 222 files / 20746 lines / 9 phrases / 1 hit (re-run produces byte-identical JSON:
  no timestamp is embedded).
- `python tools/check-docs.py --root .` -> exit 0; `python tools/check-claims.py` -> exit 0.

## Not done, and why

- The two-arm brief test is the separate row `shrug-aside-brief-two-arm-test`, which depends on
  this row's phrase list; not run here.
- Nothing in the historical corpus was rewritten: it held no authored dismissive aside (only
  the quotation above). Future records and templates are where `--apply` is to be used.

## What is now fragile

- The scanner is phrase-list based by design: a dismissive aside phrased outside the 9 listed
  phrases (including a bare "whatever") is not flagged, and the list must grow deliberately so
  it does not fire on ordinary prose.
- The scanner cannot distinguish a quotation of an aside from a teammate's own aside; it flags
  both and the reader judges. That is why the one baseline hit is a quotation in a dated note.
- The baseline JSON embeds the count of record files and lines; adding a new manager memo, state
  note or worker note changes `file_count`/`line_count` on a rescan, though the hit list only
  changes if a listed phrase is written.
