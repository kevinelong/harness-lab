# Brief: `iimage` — port the claim guard and the declared-scope check into the project's own loop

**Target repo:** `C:/Users/kevin/iimage`
**Branch / worktree:** `agent/port-guard` in `C:/Users/kevin/iimage-worktrees/port-guard`, from `origin/master`
**Prepared:** 2026-11-27 by the manager, with its acceptance gate already committed

## Goal (one sentence)

`iimage/scripts/run-plan.ps1` asks the claim guard before it starts a task and refuses a branch that changed a file its
ledger entry never declared — the two rules `agent-plan-loop` learned, in the loop this repo actually ships.

## Acceptance — one command, one exit code

```
powershell -NoProfile -File scripts/gate-port-claims-scope.ps1
```

**Exit 0 is done.** It fails today with **6 of 12 checks**, all of them the missing rules:

```
FAIL  an out-of-scope branch is blocked
FAIL  the block calls it outside the declaration
FAIL  the stray edit never reached the trunk          src\stray.rs is on master
FAIL  a live claim refuses the task
FAIL  the refusal names the held file
FAIL  the refused task did not land                   src\three.rs is on master
```

The first six checks already pass and must keep passing: an ordinary task lands, its claim registry is emptied, its
evidence file lands, and **the driver bumps the manifest and writes the same number into the README**. Do not move that
bump back into the session.

## What to port, and the two details this repo adds

1. **Claims, in `<git-common-dir>/plan-claims/`.** Before a task starts, read every `*.json` there (`{ id, files, pid,
   started }`), drop any whose pid is gone, and refuse the task if a live one holds a file it needs — naming the blocker
   and the held path, and moving on to the next pending task rather than stopping the round (this loop already does that
   for a kept tree). Write the task's own record when it starts and remove it on every way out.
2. **Declared scope, judged on the session's commits, before the driver bumps.** Compare `git diff --name-only <base>..HEAD`
   with the task's `files`, normalising separators. `docs/PLAN.json` and `docs/evidence/<task-id>.md` are bookkeeping and
   are never strays. **The version files are not strays either — but only because the driver edits them itself, after this
   check; do not special-case `Cargo.toml`, `Cargo.lock` or `README.md` in the comparison.**
3. **The brief the loop hands a session must stop asking it to bump the version** ("following the version rule in
   AGENTS.md (bug -> patch, feature -> minor)") — that instruction is why real sessions edited `README.md` and
   `Cargo.toml` and turned two workers into a rebase conflict. It should say the driver bumps on merge, and where to write
   evidence: `docs/evidence/<task-id>.md`.

## Non-goals

- Do not edit `scripts/gate-port-claims-scope.ps1`, or any other gate, or the guard scripts in `agent-plan-loop`.
- Do not change the version rule itself, the ledger lock, the per-task worktree layout, or the merge/push sequence beyond
  what the scope check needs to sit before the bump.
- Do not port anything else from the other loop.

## Files you may touch

`scripts/run-plan.ps1`, and a note: `docs/PORT-GUARD-2026-11-27.md`.

## Rules

- Work only in this worktree on branch `agent/port-guard`; commit locally and stop.
- Report: the gate before and after (12 checks), plus `scripts/doc-counts.ps1`, `scripts/gate-mode-help.ps1` and
  `scripts/gate-usage-flags.ps1` — the repo's own gates must stay green — and where exactly the scope check sits relative
  to the driver's bump.
