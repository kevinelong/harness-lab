# Brief: agent-plan-loop — the loop runs in a linked worktree, and claims live in the git common dir

**Target repo:** `C:/Users/kevin/agent-plan-loop` (private)
**Branch / worktree:** `agent/worktree-aware` in `C:/Users/kevin/agent-plan-loop-worktrees/worktree-aware`, cut from
`origin/master`
**Prepared:** 2026-11-26 by the manager, with its acceptance gate already committed

## Goal (one sentence)

A driver started in a linked worktree runs a task and lands it on the trunk in `origin`, without ever holding the trunk
checked out — and its claim record lives where a sibling worktree can see it.

## Acceptance — one command, one exit code

```
powershell -NoProfile -File scripts/gate-claims-shared.ps1
```

**Exit 0 is done.** It fails today with **8 of 15 checks**, and the first failure is the blocker:

```
FAIL  the loop is willing to run in a worktree
      it stopped at Assert-CleanMaster: a worktree is on its own branch, and $Main is master
```

Run it first and see the rest.

## Context — the two facts this has to reconcile

1. **`Assert-CleanMaster` requires the checkout to be on `$Main`** (`run-plan.ps1:359`, throwing at 289), and git will
   not let two worktrees hold one branch. So a worker in a worktree cannot start at all. The claim write is at 373,
   after that check, which is why the symptom looked like a claims bug.
2. **The claim registry is `logs/claims/` inside `$Repo`**, so sibling worktrees — which share `.git` but not `logs\` —
   cannot see each other's claims. Measured: worker 2 printed `claim ok` while worker 1 was mid-task.

## Change

1. **Replace the "must be on `$Main`" requirement with what it was protecting.** What it wanted was: a clean tree, and a
   known starting point. So assert the tree is clean (any branch), and derive the branches from `origin/$Trunk` rather
   than from a checked-out `$Main`.
2. **Land the result without holding the trunk.** Merge or fast-forward into the trunk *by pushing*
   (`git push origin HEAD:$Trunk` after the work is tested, with the existing retry-over-a-race behaviour), so the
   primary checkout can fast-forward whenever it next pulls. Do not `checkout $Trunk` anywhere.
3. **Move the registry** to `<git-common-dir>/plan-claims/<id>.json` — resolve it with
   `git rev-parse --git-common-dir` and make the path absolute (it comes back relative in some cases). Pass that
   directory to `scripts/claim-inflight.ps1`, which already takes `-ClaimsDir` and needs no change.
4. **Update `scripts/test-two-workers.ps1`** (a manager-authored test, not a gate) to drive two worktrees instead of two
   clones, since that is now the supported shape.

## Non-goals

- **Do not edit any gate** (`gate-claims-shared.ps1`, `gate-claim-inflight.ps1`, `gate-claim-wiring.ps1`,
  `gate-claim-guard.ps1`, `gate-version.ps1`), and **do not edit `claim-guard.ps1` or `claim-inflight.ps1`**.
- Do not weaken the clean-tree check, the ledger rules, the `PLAN.STOP` guard, the `MaxPending` cap, or the "silence is
  failure" evidence requirement. Those are the loop's safety, not its friction.
- Do not add a second lock, a daemon, or any state outside `<git-common-dir>` and `logs\`.
- Keep `VERSION` and the README Status line in step with whatever you commit — `scripts/gate-version.ps1` enforces it,
  and a feature earns a **minor** bump (0.3.2 -> 0.4.0).

## Files you may touch

`scripts/run-plan.ps1`, `scripts/test-two-workers.ps1`, `README.md` (Status + the run instructions), `VERSION`, and a
note: `docs/WORKTREE-AWARE-2026-11-26.md`.

## Rules

- Work only in this worktree on branch `agent/worktree-aware`; commit locally and stop. The manager merges.
- Report back: the gate before and after (15 checks), `scripts/gate-version.ps1`, the commit sha, exactly which command
  now lands the trunk (and what happens when the push is rejected), and anything in the old behaviour you had to give up.
