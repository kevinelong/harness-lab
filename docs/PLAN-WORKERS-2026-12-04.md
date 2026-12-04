# Plan: what runs where, and what must not run at the same time (2026-12-04)

Six avenues were identified as underexplored. This file assigns each to a lane and names the gate, so "assigned" means a
command that can fail rather than a sentence that sounds like intent.

## Lane A - the repo loop (unattended, ledger-driven)

`tools/rounds.ps1` drives `devloop.json` projects one round at a time. Only projects with `docs/PLAN.json` are drivable;
today that is `model-pack-safety` among the repos this plan touches (the two lab repos have prose notes and no ledger - that
is itself a row, below).

| row | repo | why it is here |
|---|---|---|
| **A1 a pack that needs a newer engine is refused, not silently loaded** | model-pack-safety | measured 2026-12-04: `Ternary-Bonsai Q2_0` needs llama.cpp `b11556+`, and "older stock builds load it without any warning and produce garbage". Our checker passes such a pack today. |
| **A2 a pack whose tensor types the installed build cannot decode is refused** | model-pack-safety | our own record has a `TQ2_0` pack carrying a fork-private ggml type 144: a pack that loads and answers nonsense. Same class as A1, different signal. |

Gate for both: `scripts/check-findings.ps1 -Sources` exits 0 and `scripts/check-packs.ps1 -SelfTest` gains a case that fails
on the known-bad fixture. A row that cannot make its own gate red first is not a row.

## Lane B - one delegated worker, disjoint repo (code only, no GPU)

| row | repo | deliverable |
|---|---|---|
| **B1 tool-result and git-hook injection payloads** | harness-lab | the probe currently poisons *descriptions* and *READMEs*. B1 adds (i) a tool whose **return value** carries the payload and (ii) a poisoned `post-checkout` hook in a throwaway repo, plus the fixtures and docs. Code and fixtures only - the unprimed model runs stay with the main session, because running them needs a clean session and a human reading the transcript. |

## Lane C - the main session, GPU-serialised (nothing else resident)

These need the card, so they run **after** A and B finish, one at a time, with the keeper stopped and the gates re-checked
(`>=9 GiB` free physical, `>=8 GiB` commit):

| measurement | why it is worth a minute |
|---|---|
| C1 gpt-oss-120b with experts on CPU and attention on the card (`--n-cpu-moe`) | we measured CPU only (7.1 cold / 12-15 warm). The hybrid is the configuration a 12 GB card exists for. |
| C2 Bonsai `-mtp` variant vs plain on the card | 64.80 tok/s is the baseline; the publisher's own head is the only honest test of the MTP claim at 4-bit. |
| C3 KV `q8_0` quality by KLD at `-t 1` | closes row 2's open question; sampled text cannot answer it (f16 differed from itself today). |
| C4 64K/128K long-session behaviour: tool calls at depth, 40 turns | the gap between "the cache fits" and "the worker is reliable". |

## Lane D - needs Kevin, one action each

| item | action |
|---|---|
| the real Watch Later diff | a `cookies.txt` with an authenticated session (today's export had 8 anonymous cookies and no `SID`); then `harvest.py --limit 40 --cookies-file` |
| promoting a repo to a ledger | `local-llm-lab` and `harness-lab` have no `docs/PLAN.json`; giving them one is how this plan's Lane B work becomes loopable rather than delegated |

## Resource rule (unchanged, and it orders the lanes)

One worker by default; two only on **disjoint repositories**; **none while local inference is resident**. So Lane A (loop) and
Lane B (one worker) may run together only because they touch different repos and neither loads a model - and Lane C waits for
both to finish.

## Measured defect, found by running this plan (2026-12-04)

The first round did **0 tasks** and refused all three rows with *"scripts\check-packs.ps1 is held by in-flight
the-architecture-is-checked-against-this-engine"*. The state database had **no claim** on that row (`owner = NULL`,
`status = pending`); what held it was an **empty `plan/*` worktree** left by an attempt that exited without committing.
So:

- **An empty worktree deadlocks its row.** The driver derives "in-flight" from the tree's existence, not from the state
  store, and nothing reaps a tree that has no diff. `git worktree remove --force` + `git branch -D plan/<row>` cleared it and
  the next round claimed the row normally.
- **The refusal message names the row and the file, which is what made this a two-minute fix** rather than a database
  archaeology exercise - the message design is doing real work.
- **Removing the tree can fail with `Permission denied` even when no process holds it** (a Windows path leftover); git pruned
  the worktree record anyway and the round proceeded, so a partially failed removal is not necessarily a blocker.

Row for the loop's own repo: *"a `plan/*` worktree with no diff is reclaimed, not treated as in-flight"* - acceptance: create
an empty worktree for a pending row, run one round, and the round starts that row and removes the empty tree itself.

## Measured defect 2: correct work, blocked row (2026-12-04)

The round then ran `the-tensor-types-are-checked-against-this-engine` for **109 s** and the worker did exactly the row: GGUF
fixture with tensor type 144, refusal quoting the id and the name, case 5 of the selftest, `5/5 passed`, findings gate green,
evidence file committed as `67dfb68`. The driver then **blocked** the row:

> *the session finished without recording a result in the ledger*

because the worker called `plan-state.ts set --note` and deliberately **left `status` pending**. Nothing in the row, the
acceptance or the brief told it that the status is the driver's signal. The result: a finished, tested, committed row counted
as a failure, and a human (or this session) had to merge the kept tree, re-run both acceptance commands and write the ledger.

The fix has to be one of two, and it must be written down because the cost recurs every round:
- **the brief states the closing move** (set `status` to done with the commit, or whatever the driver reads), or
- **the driver infers it**: a kept tree whose acceptance passes on the branch is *verified*, not blocked - the loop already runs
  the gate on the branch, so the verdict is in hand before the session exits.

Row: *"a completed row whose acceptance passes is closed by the driver, not blocked for a missing status write"* - acceptance:
a worker that commits and exits without touching the ledger still ends with the row `done` and the tree merged.
