# GitHub Projects for task management — what helps, what would hurt

**Question (Kevin, 2026-11-07):** does task management in GitHub Projects, and branching from the task, help — and is there more to research and codify?

## The one rule that decides it

**The ledger is the source of truth; a board is a view.** `docs/PLAN.json` is committed, offline-readable, atomically claimed under a lock,
and already what the driver proves a task by. Anything that makes the board authoritative re-introduces every problem the ledger was built to
solve: a second place to be wrong, a network in the critical path, and a race between a worker and an API.

So: **one-way mirror, ledger → board, run by the driver.** Never board → ledger.

## What Projects genuinely buys

| benefit | worth it? |
|---|---|
| a human view outside the repo (phone, browser, a second person) | **yes** — this is the real win; the dashboard is local only |
| per-project cross-repo views ("what is running across all projects") | **yes**, and harder to build ourselves than to mirror |
| fields for owner, state, started, blocked reason | yes, but they are already in the ledger — the board must not become the place they are edited |
| automation triggers (Actions on item changes) | **no for now**: it would mean a second control plane competing with the driver |
| notifications | mild; the notes and the dashboard already carry them |

## What branching from a task buys

The valuable half is **the backlink**, not the branch:

- we already create `plan/<task-id>` deterministically, from `main`/`master`, in a worktree the driver owns;
- creating a branch from the GitHub UI would produce a *second* branch for the same task, which the driver does not know about — the exact
  class of drift that has cost us rounds;
- what is missing is traceability: a human reviewing a merged change cannot jump from "task X" to "the issue/PR that discusses it". That is
  worth adding as a field in the ledger (`issue: 123`) and a link in the commit trailer, not as a second branching mechanism.

## Research still to do (before writing any code)

1. **Projects v2 API shapes**: `project`, `item`, `field` ids; `gh project item-add` and `item-edit`; whether one call can set several fields.
2. **Rate limits and failure modes** for GraphQL mutations: what happens to a mirror when the API is throttled — it must degrade to "stale
   board", never to "blocked worker".
3. **Scope economics**: `gh auth refresh -s project` adds a lasting permission to the account; decide once, deliberately.
4. **Idempotency**: the mirror must map `task.id` → item id in a local file, so a re-run updates rather than duplicates (the same reason
   `notes/INDEX.md` is generated from filenames).
5. **What a second person sees**: whether statuses need a mapping table (`running` → "In progress", `blocked` → "Needs a person") and who
   owns that vocabulary.

## Decision for now

- **Do**
  - keep the ledger authoritative and mirror it one-way, driver-owned, if the `project` scope is granted;
  - add an optional `issue` field per task for backlinks, and put the task id in commit trailers.
- **Do not**
  - let a board item be the thing that starts a worker;
  - create branches from the GitHub UI;
  - put Actions between the ledger and the driver.
