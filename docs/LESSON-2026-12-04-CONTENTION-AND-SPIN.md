# Two lessons from 2026-12-04, both measured

## 1. A worker's GPU row collided with a hand benchmark, and I blamed the runtime

While a loop worker was running `the-loop-transformer-costs-latency` (it loaded Inkling 2 Mini on the card and measured
**100.8 tok/s tg128**), I ran my own Bonsai measurement through `llama-server` and read **4.5 tok/s**. I wrote down
"the server silently fell back to CPU". That was wrong: the same pack through `llama-cli` a few minutes later gave
**62.3 tok/s** plain and **38.4 tok/s** with its MTP head. The 4.5 was **two inference workloads on one card** — the rule
this machine already carries ("nothing resident while inference runs"), broken by me because I had assumed the worker rows
were code-only.

**Rule, restated where it will be read:** a row that loads a model is not a code row. The nightly supervisor must not run
model-loading rows while a hand benchmark is live, and a hand benchmark must not start until the supervisors are stopped
**and their child processes are gone** - the residency guard in `nightly.ps1` catches the second case only for its own start.

## 2. A supervisor with no idle detection is a clock

Thirty-four rounds ran in each repository with `rounds=0 done=0` and no `blocked`/`refused` count: a kept plan worktree was
holding its own row, so the driver could not claim it, and the supervisor re-asked every 90 s. The fix is in
`worker-loop2.ps1`: **three consecutive rounds that do nothing stop the loop for that repo**, with the reason logged. The
underlying defect (a kept tree with no diff deadlocking its row) keeps its own row in `local-llm-lab`; this is the guard
that keeps it from costing a night in the meantime.

## 3. Both driver fixes are live, and a third defect surfaced while proving them

Applied to `iimage/scripts/run-plan.ps1` (committed `c3ef10f`) and each verified by a real round, not by reading:

- **A self-claim no longer deadlocks a row.** The log now says *"stale self-claim dropped: <task> held scripts\check-packs.ps1
  with pid (it is this task's own record)"* and the round proceeds. That is the 34-empty-rounds defect, gone.
- **A missing status no longer blocks finished work.** The log now says *"no result recorded in the ledger; the branch holds
  1 commit(s), so its acceptance decides"*, and the gate then ran on the branch - which is exactly the behaviour the rows
  asked for, and it immediately exposed a *row* defect: prose acceptances were being extracted as `check-packs.ps1 -Path ::`.
  The two rows now carry one command each.

**New, and worse than either:** a round that refuses at *"the working tree is not clean"* left `D scripts/check-packs.ps1` in
the main tree - twice. That file judges every other row in that repository, so a failed round was quietly disarming it.
Restored both times with `git checkout`; the deleting step is not in the logs yet, which is itself part of the bug. Filed as
row `a-failed-round-does-not-delete-declared-files` with a fixture-based acceptance.
