# Brief: agent-plan-loop — run-plan asks the claim guard before it starts a task

**Target repo:** `C:/Users/kevin/agent-plan-loop` (private)
**Branch / worktree:** `agent/claim-wiring` in `C:/Users/kevin/agent-plan-loop-worktrees/claim-wiring`, cut from
`origin/master`
**Prepared:** 2026-11-26 by the manager, with its acceptance gate already committed (`08d6e4b`)

## Goal (one sentence)

`scripts/run-plan.ps1` asks `scripts/claim-guard.ps1` about the task it is about to start, and refuses — before the
branch, the session or the log — when the answer is not "allowed".

## Acceptance — one command, one exit code

```
powershell -NoProfile -File scripts/gate-claim-wiring.ps1
```

**Exit 0 is done.** It fails today with **7 of 15 checks**, all of them the defect:

```
FAIL  undeclared task is refused          exit 0: task needs-declaration: a task with no declaration at all
FAIL  refusal is the guard wording        …
FAIL  refusal says the declaration is missing  …
FAIL  no branch was started               …
FAIL  missing guard is refused             exit 0: task says-which-files: declared, but the guard is missing
FAIL  missing guard is named               …
FAIL  missing guard does not fall back to starting  …
```

Run it first, and again until it exits 0.

## Context

The guard exists (`b07ea35`, gated by `scripts/gate-claim-guard.ps1`, 14 checks) and nothing calls it. Until
`run-plan.ps1` asks it, a second worker can still start on a task whose `files` were never declared — the failure
recorded in `harness-lab/docs/PARALLEL-WORKERS.md` on 2026-11-08, where an undeclared queue read as nine "shares
src\view.rs" lines and looked like contention.

The loop's own shape makes the wiring cheap: it already computes `$task` from the ledger and already has a `-DryRun`
that stops before any git or session work.

## Change

1. After the task is chosen and **before** anything is started (branch, omp, log, brief), call the guard with the
   ledger, the task id, and the in-flight set the loop knows about.
2. If the guard refuses, print its message as-is and stop the loop, **leaving the ledger untouched** — the same
   contract as every other environment problem in this script: stopped, not blocked.
3. Propagate the guard's exit code (3 undeclared, 4 overlap, 2 unknown). If the guard itself is missing, that is a
   broken environment: say so by name (`claim-guard`) and exit non-zero, do not fall back to starting the task.
4. Make `-DryRun` report the same decision — the gate drives it that way, and a dry run that says "would start" for a
   task the real run would refuse is a lie of exactly the sort this repo collects.

## Non-goals

- **Do not edit either gate** (`gate-claim-guard.ps1`, `gate-claim-wiring.ps1`). They are the acceptance criteria. If a
  check is wrong, stop and say which and why.
- **Do not edit `claim-guard.ps1`.** Its contract is fixed and gated; if the wiring needs something it does not
  expose, say so instead of changing it.
- Do not change how in-flight claims are known if that means new state on disk this round — pass what the loop already
  has (an empty set is honest when nothing is running), and write down what a real second-worker run would need.
- No version change, no changes to `run-projects.ps1`, `plan-status.ps1`, `projects.json`.

## Files you may touch

`scripts/run-plan.ps1` and a note: `docs/CLAIM-WIRING-2026-11-26.md`.

## Rules

- Work only in this worktree on branch `agent/claim-wiring`; commit locally and stop. The manager merges.
- Report back: the gate's output before and after (15 checks), the commit sha, where in the loop you call the guard and
  why there, and what a genuinely multi-worker run would still need for in-flight awareness.
