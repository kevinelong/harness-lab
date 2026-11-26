# Brief: agent-plan-loop — a claim needs declared files (the second-worker guard)

**Target repo:** `C:/Users/kevin/agent-plan-loop` (private)
**Branch / worktree:** `agent/claim-guard` in `C:/Users/kevin/agent-plan-loop-worktrees/claim-guard`, cut from
`origin/master`
**Prepared:** 2026-11-26 by the manager, with its acceptance gate already committed (`4cb9239`)

## Goal (one sentence)

Write `scripts/claim-guard.ps1`: a script that answers, for one task and a set of in-flight claims, whether that task may
be claimed — and refuses outright when the ledger does not say which files the task touches.

## Acceptance — one command, one exit code

```
powershell -NoProfile -File scripts/gate-claim-guard.ps1
```

**Exit 0 is done.** It fails today with **7 of 7 checks**, because the script it gates is absent:

```
FAIL  guard exists  C:\Users\kevin\agent-plan-loop\scripts\claim-guard.ps1
gate: 7 checks failed - scripts/claim-guard.ps1 does not exist
```

Run it first, then until it passes.

## Context — why this exists

`harness-lab/docs/PARALLEL-WORKERS.md`, "Open items": *"A second worker claims nothing until the ledger says which files
a task touches. `plan-dispatch.ps1` treats an entry with no `files` as holding `src\view.rs`, so ten undeclared pending
tasks are ten tasks that cannot run beside each other. Measured 2026-11-08: `w2` started, printed nine `shares
src\view.rs with a running task` lines, did 0 …"*

The old dispatcher is gone; the failure it produced is not. An undeclared task did not look like a missing declaration,
it looked like **contention** — nine "shares" lines — and that is the expensive kind of wrong, because the obvious
response is to wait rather than to fix the ledger.

## Change — the contract the gate enforces

```
scripts/claim-guard.ps1 -Plan <plan.json> -Task <id> [-InFlight <inflight.json>]
```

`-Plan` is a ledger of the shape `docs/PLAN.json` already uses (`tasks[]`, each with `id`, `status`, and usually
`files`). `-InFlight` is a JSON array of `{ id, files }` for claims currently running; it is optional.

| exit | meaning | stdout |
|---|---|---|
| **0** | allowed | one line: `claim ok <id> files=<n>` |
| **2** | the task id is not in the ledger | one line naming it |
| **3** | **refused: the task declares no files** — key absent, `null`, or `[]` | one line naming the task and saying no files are declared |
| **4** | refused: its files overlap an in-flight claim | one line naming the task, the shared path, and the blocking task id |

Two details the gate asserts and the ledger demands:

- **Never assume a default file.** A refusal must not mention `src\view.rs`; that assumption is the bug.
- **Normalise separators** before comparing. The real ledgers record `"src\\view.rs"`; a task written with
  `src/view.rs` is the same file and must overlap.

Keep it boring: no side effects, no writes to the ledger, no lock files, no git. It answers and exits.

## Non-goals

- **Do not edit `scripts/gate-claim-guard.ps1`.** It is the acceptance criterion. If a check is wrong, stop and say which
  and why.
- **Do not wire it into `run-plan.ps1`.** A standalone guard with a gate is what unblocks the wiring, and the wiring
  changes how the loop behaves — it gets its own brief and its own gate once this exists.
- Do not touch `projects.json`, `plan-status.ps1`, `run-projects.ps1`, or any project's `docs/PLAN.json`.
- No version change: `VERSION` says 0.1.1 while the last commits are 0.3.1, and reconciling that is a separate decision,
  not something to guess at inside a feature commit.

## Files you may touch

`scripts/claim-guard.ps1` (new) and a note: `docs/CLAIM-GUARD-2026-11-26.md`.

## Rules

- Work only in this worktree on branch `agent/claim-guard`; commit locally and stop. The manager merges.
- Report back: the gate's output before and after (all 14 executed checks - 13 assertion sites, one of which runs for
  two tasks, corrected 2026-11-26), the commit sha, and one sentence on how you
  normalise separators.
