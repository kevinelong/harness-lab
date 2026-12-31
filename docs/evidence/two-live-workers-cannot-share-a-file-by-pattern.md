# Two live workers' declared path patterns are refused only when some file name can fit both (2026-12-31)

Row `two-live-workers-cannot-share-a-file-by-pattern`.
Branch `plan/two-live-workers-cannot-share-a-file-by-pattern`.
Source: HARNESS-NEWS-2026-12-30 section 1.2 / shortlist #4, gstack #6013
(merged 2026-12-30T07:49:42Z): two planned patterns with a `*` in the same folder
always counted as overlapping, so the second worker was refused until the first finished
(3 of 4 two-worker jobs); their fix made patterns overlap only when some file name fits
both, case-insensitive on every system, with `**`/`?`/`[...]`/braces understood, a plain
folder covering everything below it, and anything unreadable staying an overlap
(4,000 random pairs against ~6,000 made-up paths, never missed a shared file).

## Base state (measured 2026-12-31, before this change)

`python tools/gate-two-live-workers-cannot-share-a-file-by-pattern.py` exited 1:

```
gate: FAIL - tools/pattern-overlap.py is missing
gate: FAIL - --selftest output does not state 'add*.py | list*.py -> no overlap'
gate: FAIL - --selftest output does not state 'list*.py | add*.py -> no overlap'
gate: FAIL - --selftest output does not state 'a* | *b -> overlap'
gate: FAIL - --selftest output does not state '*b | a* -> overlap'
gate: FAIL - --selftest output does not state 'src/Foo*.rs | src/foo1.rs -> overlap'
gate: FAIL - --selftest output does not state 'src/foo1.rs | src/Foo*.rs -> overlap'
gate: FAIL - --selftest output does not state 'src/**/*.py | src/a/b/c.py -> overlap'
gate: FAIL - --selftest output does not state 'src/a/b/c.py | src/**/*.py -> overlap'
gate: FAIL - --selftest output does not state '{a,b}.txt | b.txt -> overlap'
gate: FAIL - --selftest output does not state 'b.txt | {a,b}.txt -> overlap'
gate: FAIL - --selftest output does not state 'docs/ | docs/plan.json -> overlap'
gate: FAIL - --selftest output does not state 'docs/plan.json | docs/ -> overlap'
gate: FAIL - --selftest output does not state 'src/[ | src/x.py -> overlap'
gate: FAIL - --selftest output does not state 'src/x.py | src/[ -> overlap'
gate: FAIL - docs/evidence/two-live-workers-cannot-share-a-file-by-pattern.md is missing
gate: FAIL - check-docs.py --root . exited 1: check-docs: 410 markdown file(s) ...
  FAIL notes/INDEX.md is stale (1 note file(s) missing:
  2026-12-31-two-live-workers-cannot-share-a-file-by-pattern-worker.txt) - run tools/notes-index.ps1
```

`python tools/pattern-overlap.py --selftest` exited 2 (file did not exist).
`rg over patterns in tools/*.py` found no path-pattern overlap check: the fleet claims rows,
`rounds.ps1` runs one row at a time, and the manager never compares two live workers'
declared path patterns. The stale `notes/INDEX.md` is the known claim-bookkeeping defect
(Q79): the driver's claim commit adds the worker note without regenerating the index;
`tools/notes-index.ps1` regenerates it (same as the controls turn's 52a0bda).

## What changed

`tools/pattern-overlap.py` (new, standalone; wiring into the dispatcher is a later row):

- `patterns_overlap(left, right)` compiles each pattern (brace expansion, `**`/`**/`/`*`/`?`/`[...]`/literal)
  to a Thompson NFA over symbolic character predicates, then runs the product automaton to accept
  states. Overlap holds only when a path fits both; the search also builds the witness path.
- Case-insensitive on every system: patterns and paths are lowercased (classes and ranges included).
- `**/` matches zero or more whole path segments (`src/**/*.py` fits `src/x.py` and `src/a/b/c.py`);
  `*` and `?` do not cross `/`.
- A trailing `/` is a folder covering everything below it (`docs/` == `docs/**`).
- Backslashes normalise to `/`; leading `./` is dropped; `{a,b}` expands with nested braces.
- Fail closed: an unclosed `[`, unmatched `{`, reversed range, empty pattern, braces past the
  256-alternative cap, or a pattern over 4096 characters returns `True` (overlap), refusing the
  second worker rather than pointing two workers at one file.
- `--selftest` prints every pair both ways round and exits 1 when any pair disagrees with the
  stated result; `--random-check N [--seed S] [--paths P]` samples pairs, checks each reported
  overlap has a witness matching both patterns, and checks no sampled path fits both patterns of
  a "no overlap" pair.

## Measurements after the last edit

### `python tools/pattern-overlap.py --selftest` (exit 0)

```
add*.py | list*.py -> no overlap
list*.py | add*.py -> no overlap
a* | *b -> overlap
*b | a* -> overlap
src/Foo*.rs | src/foo1.rs -> overlap
src/foo1.rs | src/Foo*.rs -> overlap
src/**/*.py | src/a/b/c.py -> overlap
src/a/b/c.py | src/**/*.py -> overlap
{a,b}.txt | b.txt -> overlap
b.txt | {a,b}.txt -> overlap
docs/ | docs/plan.json -> overlap
docs/plan.json | docs/ -> overlap
src/[ | src/x.py -> overlap
src/x.py | src/[ -> overlap
```

| pair | expected | result |
|---|---|---|
| `add*.py` / `list*.py` | no overlap | no overlap, both directions |
| `a*` / `*b` | overlap (`ab`) | overlap, both directions |
| `src/Foo*.rs` / `src/foo1.rs` | overlap (case-insensitive) | overlap, both directions |
| `src/**/*.py` / `src/a/b/c.py` | overlap | overlap, both directions |
| `{a,b}.txt` / `b.txt` | overlap | overlap, both directions |
| `docs/` / `docs/plan.json` | overlap | overlap, both directions |
| `src/[` / `src/x.py` | overlap (unreadable, fail closed) | overlap, both directions |

### Random check (witness soundness + sampled completeness)

```
python tools/pattern-overlap.py --random-check 4000 --seed 20261231 --paths 6000
random-check: 4000 pair(s), 1558 overlapping (witness matched both), 0 unreadable (failed
closed), 0 soundness failure(s), 0 missed shared path(s), 6000 path(s), 103 pattern(s)
EXIT=0   (4.5 s)
```

### Edge cases (throwaway probe, 40 checks, 0 failures)

`src/**/*.py` / `src/x.py` overlap; `src/*.py` / `src/a/b.py` no overlap; `docs/` /
`docs/a/b/c.md` overlap; empty pattern, `{a,b`, `[z-a]` all overlap (fail closed);
`src\Foo*.rs` / `src/foo1.rs` overlap; `./src/*.py` / `src/a.py` overlap; `src/?.py` /
`src/ab.py` no overlap; `docs/README.md` / `docs/PLAN.json` no overlap; `a*/b.py` /
`a1/x/b.py` no overlap.

### Gates

`python tools/gate-two-live-workers-cannot-share-a-file-by-pattern.py` exits 0:
`gate: OK - two declared path patterns are refused only when some file name can fit both`.
`python tools/check-docs.py --root .` exits 0 after `tools/notes-index.ps1` regenerated
`notes/INDEX.md` for this turn's claim note.
