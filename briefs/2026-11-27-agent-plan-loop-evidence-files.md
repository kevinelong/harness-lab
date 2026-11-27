# Brief: agent-plan-loop — per-task evidence files, because the brief and the scope check disagreed

**Target repo:** `C:/Users/kevin/agent-plan-loop` (private)
**Branch / worktree:** `agent/evidence-files` in `C:/Users/kevin/agent-plan-loop-worktrees/evidence-files`, from `origin/master`
**Prepared:** 2026-11-27 by the manager, with its acceptance gate already committed

## Goal (one sentence)

A task may write its own `docs/evidence/<task-id>.md` without declaring it, and the loop's brief tells sessions to write
there instead of `docs/RESUME.md` — so two concurrent tasks never share an evidence file.

## Acceptance — one command, one exit code

```
powershell -NoProfile -File scripts/gate-declared-scope.ps1
```

**Exit 0 is done.** It fails today with **4 of 13 checks**, and they say why:

```
FAIL  it reached the trunk
FAIL  a task may write its own evidence file     docs/evidence/in-scope.md did not reach the trunk
FAIL  the ledger on the trunk records it done
FAIL  the block does not blame the evidence file blocked: out-of-scope - 2 file(s) outside the declaration:
                                                       docs/evidence/out-of-scope.md, src/stray.rs
```

## Context — the contradiction this resolves

`run-plan.ps1:334` tells every session: *"Prove it: a test, a check, or a measurement written into `docs/RESUME.md`."*
The scope check added yesterday then blocks any branch that edits `docs/RESUME.md` without declaring it — measured on the
second two-worker run, where worker 2 was blocked with `1 file(s) outside the declaration: docs/RESUME.md` for doing
exactly what its own brief demanded. And if every task declares `docs/RESUME.md`, every pair of concurrent tasks overlaps
on it, which is the collision the guard exists to prevent.

## Change

1. **Allow `docs/evidence/<task-id>.md` for that task only.** Like `docs/PLAN.json`, it is bookkeeping the loop itself
   requires; unlike it, the path carries the task's id, so two tasks cannot collide there. Another task's evidence file is
   still a stray.
2. **Point the brief at it.** Line 334 becomes instruction to write the proof into `docs/evidence/<task-id>.md`; keep the
   rest of the evidence rule (a test, a check, or a recorded measurement — claims without evidence are failures).
3. **Keep `docs/RESUME.md` outside the declaration.** It is a document tasks may own and merge deliberately, not a file
   every session appends to.

## Non-goals

- Do not edit any gate, `claim-guard.ps1` or `claim-inflight.ps1`.
- Do not make `docs/RESUME.md` bookkeeping — the gate asserts it stays a stray.
- Do not change how the ledger is written, the claim flow, or the merge step.
- No version change.

## Files you may touch

`scripts/run-plan.ps1` and a note: `docs/EVIDENCE-FILES-2026-11-27.md`.

## Rules

- Work only in this worktree on branch `agent/evidence-files`; commit locally and stop.
- Report: the gate before and after (13 checks), the commit sha, and what a task that genuinely must edit a shared
  document — RESUME, README — is supposed to do instead.
