# Brief: agent-plan-loop — a task branch may not leave its declared files

**Target repo:** `C:/Users/kevin/agent-plan-loop` (private)
**Branch / worktree:** `agent/declared-scope` in `C:/Users/kevin/agent-plan-loop-worktrees/declared-scope`, cut from `origin/master`
**Prepared:** 2026-11-26 by the manager, with its acceptance gate already committed

## Goal (one sentence)

After a task's session commits, the loop refuses to merge a branch whose changed files are not a subset of the task's
declared `files` (plus `docs/PLAN.json`), blocking it and naming the offending paths.

## Acceptance — one command, one exit code

```
powershell -NoProfile -File scripts/gate-declared-scope.ps1
```

**Exit 0 is done.** It fails today with **4 of 9 checks**, all the same gap:

```
FAIL  an out-of-scope task is blocked, not merged
FAIL  the block names the undeclared file
FAIL  the block says it was outside the declaration
FAIL  the blocked branch is kept for inspection
```

## Context

Found by the first real two-worker run: a task declared `src\cli.rs` and `scripts\isolated.ps1`, its session also edited
`README.md` for the version line, and two workers that were disjoint on paper collided on a rebase. The claim guard
protects declared files; nothing checked that a branch stayed inside them.

## Change

1. Before the merge step, compute the files the branch changed against its base
   (`git diff --name-only <base>..HEAD`) and compare them with the task's `files`, normalising separators the way
   `claim-guard.ps1` does.
2. `docs/PLAN.json` is always allowed — every session records its result there.
3. When something is outside the declaration: block the task (do not merge, do not push), keep the branch, and print one
   line that names the stray paths and says they were outside the declaration. The ledger's `note` should carry the same.
4. Do not weaken anything: cargo test still gates the branch, the claim guard still runs first, and a blocked task still
   stops the loop.

## Non-goals

- Do not edit any gate (`gate-declared-scope.ps1`, `gate-claims-shared.ps1`, `gate-claim-*`, `gate-version.ps1`), and do
  not edit `claim-guard.ps1` or `claim-inflight.ps1`.
- Do not try to *prevent* the edit — the check is after the fact, and the branch is evidence. No hooks, no sandboxing.
- No version change beyond what `gate-version.ps1` demands; a check is not a feature.

## Files you may touch

`scripts/run-plan.ps1` and a note: `docs/DECLARED-SCOPE-2026-11-26.md`.

## Rules

- Work only in this worktree on branch `agent/declared-scope`; commit locally and stop.
- Report: the gate before and after (9 checks), the commit sha, where the check sits relative to the merge, and what a
  session that legitimately needs to edit a file outside its declaration should do instead.
