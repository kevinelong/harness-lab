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
