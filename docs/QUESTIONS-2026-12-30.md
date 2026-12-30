# Questions - 2026-12-30

## Q79 - the plan-loop claim bookkeeping writes a worker note without regenerating the repo's notes index, turning the trunk red (recurred 2026-12-30 01:29)

`58de4cd plan: bookkeeping (claim and turn note)` committed
`notes/2026-12-30-harness-compare-records-ties-and-wrong-approvals-worker.txt` on harness-lab master
without running the repository's `tools/notes-index.ps1`, so from 01:29:21 the trunk was red:
`python tools/check-docs.py --root .` exit 1 (`FAIL notes/INDEX.md is stale (1 note file(s) missing:
2026-12-30-harness-compare-records-ties-and-wrong-approvals-worker.txt)`) and
`tools/protocol-check.ps1 -Repo . -Json` `{"ok":false,"checks":5,"failures":["notes/INDEX.md is stale
- run tools/notes-index.ps1 (1 missing)"]}`. The manager regenerated `notes/INDEX.md` (128 notes) and
committed `2f77a60` (check-docs ok, 773 md; protocol-check ok true). This is the second occurrence in
two days: the 2026-12-29 20:45 cycle measured the same defect after `3a52f54` and left it as steering.
The 19:45 row `the-notes-index-stays-fresh-when-a-note-lands` added the check-docs arm that now
catches it; the writer is plan-loop's bookkeeping, which has no rows store, so the manager did not
edit the engine.

Question for Kevin: should plan-loop's bookkeeping run the repository's `tools/notes-index.ps1`
before committing a note (when that script exists), or should the manager keep repairing the trunk
on each claim or turn note? Until then the manager repairs it.
