# Evidence: notes/INDEX.md stays fresh and check-docs fails a stale index

Row: the-notes-index-stays-fresh-when-a-note-lands
Measured 2026-12-29 on branch plan/the-notes-index-stays-fresh-when-a-note-lands.

## Base (before this branch's change, c6fb37e)

- `notes/` held 126 note files (README.md and INDEX.md excepted); `notes/INDEX.md` named 120,
  omitting 6: the four notes named in the row plus
  `2026-12-29-harness-compare-bugs-left-column-worker.txt` and this row's own
  `2026-12-29-the-notes-index-stays-fresh-when-a-note-lands-worker.txt`.
- `tools/check-docs.py` had no notes-index arm: a temp fixture with `b.txt` missing from
  `notes/INDEX.md` exited 0.

## Change

- `notes/INDEX.md`: regenerated with `powershell -NoProfile -File tools/notes-index.ps1 -Repo .`
  (wrote 126 note(s)).
- `tools/check-docs.py`: added arm 5 - when `notes/` holds note files (README.md and INDEX.md
  excepted), `notes/INDEX.md` must exist and name every one of them; otherwise it fails naming the
  stale files and `INDEX`, and says to run `tools/notes-index.ps1`.

## Measured after the change

- `python tools/gate-notes-index-fresh.py` -> exit 0:
  `gate: OK - notes/INDEX.md lists every note, protocol-check passes, and check-docs fails a stale index`
  (run in the worktree after generating the git-ignored `dashboard.html` there with
  `tools/worker-dashboard.ps1 -Out <worktree>/dashboard.html`, which protocol-check requires and the
  worktree does not carry).
- `powershell -NoProfile -File tools/protocol-check.ps1 -Repo .` -> exit 0, printing
  `ok    126 notes all start with a heading`,
  `ok    notes/INDEX.md lists every note`, `protocol: all checks passed`.
- `python tools/check-docs.py --root .` -> exit 0, `check-docs: ok`.
- Temp fixture (`notes/{README.md,a.txt,b.txt,INDEX.md}`):
  - `INDEX.md` lists only `a.txt`: exit 1,
    `FAIL notes/INDEX.md is stale (1 note file(s) missing: b.txt) - run tools/notes-index.ps1` (names
    b.txt and INDEX).
  - `INDEX.md` lists `a.txt` and `b.txt`: exit 0, `check-docs: ok`.
