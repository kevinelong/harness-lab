# Brief: agent-plan-loop — in-flight claims, so a second worker knows what the first holds

**Target repo:** `C:/Users/kevin/agent-plan-loop` (private)
**Branch / worktree:** `agent/inflight` in `C:/Users/kevin/agent-plan-loop-worktrees/inflight`, cut from `origin/master`
**Prepared:** 2026-11-26 by the manager, with its acceptance gate already committed (`451f1ba`)

## Goal (one sentence)

The loop records the claim it takes, reads the claims other workers hold, ignores the leftovers of killed runs, and
passes the live set to `scripts/claim-guard.ps1` — so a second worker refuses a collision instead of discovering it later.

## Acceptance — one command, one exit code

```
powershell -NoProfile -File scripts/gate-claim-inflight.ps1
```

**Exit 0 is done.** It fails today before it can even test anything, because the helper it gates is absent:

```
FAIL  helper exists  C:\Users\kevin\agent-plan-loop\scripts\claim-inflight.ps1
gate: 1 of 2 checks failed - a precondition is missing
```

Eighteen checks run once the helper exists. Run the gate first, then until it is green.

## Context — why the heartbeat cannot do this

`logs/plan-heartbeat.json` describes **one** run: the loop writes it while a session works (`run-plan.ps1` ~line 198)
and it carries the pid and an `alive` flag. That is right for detecting a hung single driver and useless for two workers,
which is the whole point of the claim guard. Two loops must therefore each be able to say "I hold these files" without
reading or writing the other's heartbeat.

## Change — the contract the gate enforces

### 1. `scripts/claim-inflight.ps1` (new)

```
scripts/claim-inflight.ps1 -ClaimsDir <dir>
```

Reads every `*.json` in `<dir>` of the shape `{ id, files: [..], pid, started }` and writes a JSON **array** of
`{ id, files }` for the claims that are still live. Exit 0 always.

| record | outcome |
|---|---|
| `pid` is a live process | reported |
| `pid` is not alive | **ignored** — a killed run must not wedge the queue for ever |
| `files` missing or empty | ignored — it cannot collide with anything |
| unparseable JSON | ignored, not fatal |
| directory absent | `[]`, exit 0 |

### 2. `scripts/run-plan.ps1`

1. **Take the claim before starting:** write `logs/claims/<task-id>.json` (`id`, `files`, `pid`, `started`) once the
   guard allows the task and before the branch is created, and remove it when the task finishes — success, failure,
   timeout or a stopped driver. A leftover record is only tolerable because the reader drops dead pids; do not rely on it.
2. **Read the others before asking:** pass the live claims to the guard as `-InFlight <temp file>`. Its refusal (exit 4)
   already names the shared file and the blocking task, so the loop should print it and stop as it does now.
3. Keep `-DryRun` honest: it must refuse a live collision too (the gate drives that path), and it must **not** write a
   claim file, because a dry run holds nothing.

## Amendment, 2026-11-26: the typo at line 387 is in scope

`scripts/run-plan.ps1:387` calls `Invoke-Invoke-GitQuiet`, which is not defined - the function two lines above the others
is `Invoke-GitQuiet` - and it has been there since `50f0062` (0.3.0). Under `$ErrorActionPreference = 'Stop'` that throws
at the end of **every successful task**, before the branch is deleted and before the loop reports. Fix that one call in
this branch and say so in your note; it is a one-word correction in a file you already own, and a claim record that is
removed in a `finally` would otherwise be the only thing still working at that point.

Leave `VERSION` alone. It says 0.1.1 while the last commits are 0.3.1, and which number a patch fix should carry is the
manager's decision to make once, not a guess to take inside this branch.

## Non-goals

- **Do not edit any gate** (`gate-claim-guard.ps1`, `gate-claim-wiring.ps1`, `gate-claim-inflight.ps1`), and **do not edit
  `claim-guard.ps1`**. They are the contract. If a check is wrong, stop and say which and why.
- Do not change the heartbeat file; it answers a different question (is the driver alive) and tests may rely on it.
- Do not delete a claim record whose pid is dead — removing another worker's leftovers is a separate decision, and the
  reader already ignores them.
- Do not change `plan-status.ps1`, `projects.json`, `run-projects.ps1`, or how the ledger is written.
- No version change.

## Files you may touch

`scripts/claim-inflight.ps1` (new), `scripts/run-plan.ps1`, and a note: `docs/INFLIGHT-2026-11-26.md`.

## Rules

- Work only in this worktree on branch `agent/inflight`; commit locally and stop. The manager merges.
- Report back: the gate before and after (all 18 checks), the commit sha, exactly where the claim file is written and
  removed, and what happens to a claim record when the driver is killed mid-task.
