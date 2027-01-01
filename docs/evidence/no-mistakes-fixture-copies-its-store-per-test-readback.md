# Evidence - kunchenguid/no-mistakes #1954/#1951/#1986/#1872 readback (2026-12-31)

## Change

Read-only readback. **Files changed: none today** beyond this evidence file and this turn's note
and `notes/INDEX.md` (`kind: none`). No plan-loop script, fixture or store in the harness lab
was changed.

Gate at base: `python tools/gate-no-mistakes-fixture-copies-its-store-per-test-readback.py`
exited 1 (`docs/evidence/no-mistakes-fixture-copies-its-store-per-test-readback.md is missing`).
After this file: exit 0 (`gate: OK - no-mistakes window recorded with the per-test store
consequence`).

## Source finding - kunchenguid/no-mistakes, 4 commits in the 12-31 window

Read from `HARNESS-NEWS-2026-12-31.md` section 2.9 ("Also in the window (short)"), which lists
**kunchenguid/no-mistakes** with **4 commits**:

- **#1954** - copy a ready database and git repository into each test, instead of every test
  sharing one.
- **#1951** - give Unix the **60 s** run wait that Windows already had.
- **#1986** - combine repeated `--skip` flags into one.
- **#1872** - request required **Copilot** reviews from CI.

The scan records only that line per commit; the readback below rests on that scan entry, not on
a fresh upstream clone.

## Consequence for our instruments

`scripts/test-plan-rows.ps1` (in the harness lab per `docs/LOOP-MANAGEMENT.md`; the runnable
copy now lives at `plan-loop/scripts/test-plan-rows.ps1`) clones the **trunk** (tracked
content only), copies the live `plan-state.db` beside the clone, regenerates the view there and
compares its bytes with the working tree's. Measured 2026-12-01: **85 of 88** while a row file
existed only untracked in the working tree (position 140 present untracked and in the store),
**88 of 88** once the row file was committed (`docs/LOOP-MANAGEMENT.md`, "Two rules keep these
instruments honest").

Two consequences, both from the no-mistakes commits:

- **A fixture that mutates a shared store leaks state between tests.** #1954 solves this upstream
  by copying a ready database and git repository into each test rather than sharing one. Our
  `test-plan-rows.ps1` copies the *live* `plan-state.db` into its clone, so it is not yet a
  per-test fixture: a test that writes through the copied store and a parallel fixture reading
  the live store can contaminate each other, and the 2026-12-02 **86 of 88** dip while a landed
  worktree was removed is the same shape - an instrument reading a live repository. Each test
  should get its own copy, or the instrument keeps the one-writer discipline.
- **A wait measured on one platform must be measured on the other.** #1951 shows a timeout
  calibrated on Windows (60 s run wait) missing on Unix until it was given the same bound. Our
  suite timings (e.g. `test-plan-rows.ps1` 88/88, `test-plan-dispatch.ps1` 413 checks) are
  measured on this Windows machine only; a wait or budget inferred from a Windows run is not a
  measure on Unix/Linux until it is run there.

- **Files none today**: no fixture, script, store or config was edited by this row; this is the
  recorded consequence only.

## Verification

- `python tools/gate-no-mistakes-fixture-copies-its-store-per-test-readback.py` - exit 1
  before this file (missing evidence), exit 0 after (`gate: OK - no-mistakes window recorded
  with the per-test store consequence`), run 2026-12-31.
- Repository checks (2026-12-31): `python tools/check-docs.py --root .` and
  `python tools/check-claims.py --root .` exit 0 on this worktree after `tools/notes-index.ps1
  -Repo .` and the index commit.
