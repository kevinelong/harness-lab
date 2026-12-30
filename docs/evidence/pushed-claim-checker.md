# Pushed-claim checker (2026-12-30)

Row: `docs/rows/a-pushed-claim-is-checked-against-the-remote.json`
Gate: `python tools/gate-pushed-claim-checker.py` (exits 0 with this file, the tool's selftest and the gate fixture).

## Source

`HARNESS-NEWS-2026-12-29` shortlist #4 and section 7: arXiv **2612.43023**, "How Far Can
Agents' Journals and Retrospectives Be Trusted?", sampled 50 incidents where agent-written
journals/retrospectives were contradicted by system logs in 8 — including one handoff that
claimed all code was pushed when 2 of 3 repositories had unpushed commits. Our `notes/`,
`docs/STATE-*` and manager memos are agent-written records, so a pushed claim in a markdown
note is now checked against the remote branch tip instead of believed.

## What was built

`tools/check-pushed-claims.py [--root .] [--selftest]`:

- scans every `*.md` under `--root` (skipping `.git`, `node_modules`, `.venv`) for a claim
  line of the form `PUSHED | branch: <name> | date: YYYY-MM-DD`, with optional leading
  blockquote/list markers (`> `, `- `, `* `, `+ `) and pipe-separated `name: value` fields;
- ignores everything inside fenced code blocks (``` or ~~~), so a documented example is not
  a live claim;
- for each claim runs `git rev-parse --verify refs/heads/<branch>` and
  `git ls-remote origin refs/heads/<branch>` in `--root`, and passes only when both are the
  same sha; exits 1 naming the branch and both shas when local is ahead, when the branch is
  missing locally, or when the branch is absent on origin; exits 0 when all claims match or
  there are none;
- `--selftest` builds five throwaway fixture repositories (bare origin + clone each, no
  network) and prints `selftest: 5/5`.

`tools/gate-pushed-claim-checker.py` (seeded with the row in commit a43fb07) runs the
selftest, its own bare-origin/clone fixture (pushed clone exits 0; the same clone plus one
unpushed commit exits nonzero naming the branch), checks this file records `ls-remote`,
`selftest: 5/5` and `unpushed`, and runs `tools/check-docs.py --root <repo>`.

## Base measurement (at 2cab3c5, before the tool existed)

`git archive HEAD` into a temp dir and `python tools/gate-pushed-claim-checker.py` there,
2026-12-30 (exit 1):

```
gate: FAIL - tools/check-pushed-claims.py is missing
gate: FAIL - docs/evidence/pushed-claim-checker.md is missing
gate: FAIL - check-docs.py --root . exited 1: notes/INDEX.md is stale (1 note file(s) missing: 2026-12-30-a-pushed-claim-is-checked-against-the-remote-worker.txt)
base gate exit=1
```

- `tools/check-pushed-claims.py` and `docs/evidence/pushed-claim-checker.md` were absent;
  the seeded gate existed and was red.
- `grep -rn "PUSHED |" --include="*.md" .` found 2 textual hits and **0 claim lines**: 
  `docs/MANAGER-CYCLE-2026-12-30.md:76` describes the format in prose and
  `docs/evidence/claim-vs-git-checker.md:69` is a table row. The scan therefore reports
  `OK no PUSHED claims` on this tree.
- `harness-lab` branch heads at base: `git rev-parse refs/heads/master` =
  `2cab3c5595b7`, `git ls-remote origin refs/heads/master` = `d5e106cb1f95` — local ahead of
  origin, i.e. a handoff claiming `master` pushed at that moment would have been false. The
  worktree branch `plan/a-pushed-claim-is-checked-against-the-remote` is not on origin.
- `python tools/check-docs.py --root .` exited 1 at base, naming the turn note missing from
  `notes/INDEX.md`; the index is regenerated with `tools/notes-index.ps1` (never hand-edited)
  in this branch.

## Fixture outcomes

`python tools/check-pushed-claims.py --selftest` (run 2026-12-30, exit 0):

```
PASS  local==remote with a claim passes  (exit 0: OK branch main is on origin at 726223766465 (docs\note.md:1 date 2026-12-30))
PASS  local ahead of remote exits 1 naming the branch  (exit 1: FAIL branch main has unpushed commits: local 17a19df220dc, origin 726223766465 (docs\note.md:1 date 2026-12-30))
PASS  no claim exits 0  (exit 0: OK no PUSHED claims under <temp>\noclaim)
PASS  claim inside a fenced code block is ignored  (exit 0: OK no PUSHED claims under <temp>\nfenced)
PASS  claim for a branch absent on the remote exits 1  (exit 1: FAIL branch feature is not on origin (local d737c6e2b50c, origin has no refs/heads/feature) (docs\note.md:1 date 2026-12-30))
selftest: 5/5
```

The seeded gate's own fixture runs the checker on a clone pushed to a bare origin (exit 0)
and on the same clone with one unpushed commit (exit 1, output names `main`):

```
gate: OK - a pushed claim is checked against the remote branch tip
gate exit=0
```

`python tools/check-docs.py --root .` exits 0 (`check-docs: 393 markdown file(s) ... ok`)
and `python tools/check-pushed-claims.py --root .` exits 0 with no PUSHED claims on this
tree (the claim examples on this page are inside fenced code blocks).
