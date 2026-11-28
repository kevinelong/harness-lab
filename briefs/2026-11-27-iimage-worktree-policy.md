# Brief: `iimage` — let a worktree drive a task

**Target repo:** `C:/Users/kevin/iimage`
**Branch / worktree:** `agent/wt-policy` in `C:/Users/kevin/iimage-worktrees/wt-policy`, from `origin/master`
**Prepared:** 2026-11-27 by the manager, with its acceptance gate already committed

## Goal (one sentence)

`scripts/run-plan.ps1` drives a task from a linked worktree on any branch: it requires a clean tree, bases the task branch
on `origin`'s trunk, and lands the result by pushing it to that trunk instead of merging into a locally checked-out branch.

## Acceptance — one command, one exit code

```
powershell -NoProfile -File scripts/gate-worktree-driver.ps1
```

**Exit 0 is done.** It fails today with **3 of 5 checks**, all the same refusal:

```
FAIL  the branch is no longer a refusal   stopped before starting: expected the main tree to be on master, found 'side'
FAIL  the task completes from a worktree  stopped before starting: …
FAIL  its evidence reaches the trunk in origin
```

## Context — why this is not just deleting a line

`run-plan.ps1:1324` refuses a tree that is not on `$Main`, and it has to refuse something there: the merge step
(`git merge --no-ff`, then `git push origin $Main`) assumes the driver's own tree *is* the trunk, and git will not let a
worktree merge into a branch another worktree holds. Lifting the policy without moving the landing path would turn a clear
refusal into a merge failure halfway through a task.

## Change

1. **Keep what the policy protected:** the tree must be clean (the existing check, unchanged), and the task branch must be
   based on `origin/$Main` rather than on whatever the driver's tree happens to hold.
2. **Land by pushing**, when the driver's tree is not on `$Main`: after the branch passes the suite and the declared-scope
   check, `git push origin HEAD:$Main` (fast-forward only), with the existing retry-over-a-race behaviour and the same
   blocked-on-rejection shape. Never check out `$Main` — that is what a worktree cannot do.
3. **The post-merge smoke** cannot run in a tree that is not the trunk. Say so in one line and verify the pushed commit is
   what `origin/$Main` now points at; when the driver *is* on `$Main`, keep today's behaviour exactly.
4. **Do not change**: the claim guard, the declared-scope check, the evidence rule, the ledger lock, the per-task tree
   layout, the version bump, or the branch-deletion step.

## Non-goals

- Do not edit any gate, or the guard scripts in `agent-plan-loop`.
- Do not make worktree driving the default: a driver on `$Main` keeps behaving as it does now.
- Do not lift the clean-tree requirement, or the "the ledger must record a result" rule.

## Files you may touch

`scripts/run-plan.ps1`, and a note: `docs/WORKTREE-DRIVER-2026-11-27.md`.

## Rules

- Work only in this worktree on branch `agent/wt-policy`; commit locally and stop.
- Report: the gate before and after (5 checks), that `scripts/gates.ps1` stays green (the deterministic eight), and what
  happens to the post-merge smoke in a worktree-driven round.
