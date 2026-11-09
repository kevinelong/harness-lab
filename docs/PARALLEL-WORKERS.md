# Parallel workers, gh, and UI-test isolation — decisions, pitfalls, ready fixes

**Written 2026-11-07**, after a day of running a single supervisor and then preparing for more. Every entry below was *paid for* on this
machine; the "ready fix" column is what to do when it recurs, so it does not have to be re-derived.

## Decisions

| # | decision | why |
|---|---|---|
| D1 | Each task runs in **its own git worktree** (`C:\...-work\<task-id>`), and the main tree stays on `master` | measured: worktree add + cold `cargo test` = **22 s**, `target/` = **423 MB**. Cheaper than one stale-worktree failure |
| D2 | A task is **claimed**, not just read: `status: running` + `owner` written under a directory lock | two workers reading `pending` pick the same task. Directory creation is atomic on Windows, so it is the lock |
| D3 | **Merges are serialised** by a lock | two merges racing on `master` is a silently lost commit |
| D4 | One **note file per turn** (`notes/<date>-<task>-worker.txt`), README reserved for durable product info | every turn editing README makes every pair of rounds conflict on prose; a file per turn cannot collide |
| D5 | The note **index is generated** (`tools/notes-index.ps1`), single writer | "premade section per worker" in a shared file still means many hands on one file |
| D6 | Workers are **read-only with `gh`**; the driver owns any board mirror | an issue/release created by a worker is a side effect the queue cannot see or undo |
| D7 | **No VMs** for UI tests | isolation is per process: private desktop + fixture gallery per PID (below) |

## Pitfalls, with the fix that worked

| symptom | cause | ready fix |
|---|---|---|
| round does **0 tasks**, exit 0 | `git worktree add` refuses a path that exists, and a kept tree from a previous failure still sits there | remove that task's tree (or let the `worktree-reuse` guard decide: discard a clean tree holding only a ledger note, refuse a tree with real work) |
| exit 1 with `Cannot find path ...\docs\PLAN.json` | the ledger was read from the **task tree** after the tree was removed | ledger read/write falls back to the repository ledger and says so (`Get-LedgerPath`) |
| Start Menu shortcut pointed at a **debug build in a deleted worktree** | `build.rs` asked "does release exist" **relative to the worktree's** `target/`, where it never does | only the canonical checkout installs the shortcut (`worktree-shortcut-guard`) |
| merged work never appeared on master | branch had commits but the task blocked/timed out before the merge | check `git log master..plan/<id>`; test on the branch; merge by hand |
| **conflict markers committed into `docs/PLAN.json`** | both the branch and master edited the ledger; the merge conflicted and the commit went through anyway | never commit a conflicted ledger: take the resolved copy (`git checkout <good-commit> -- docs/PLAN.json`), validate JSON, then commit |
| version went **backwards** | a stale branch's `Cargo.toml` was copied over master's | after any code-take, re-bump forward and sync the README line (a test asserts they agree) |
| the wrong picture in a folder tile's preview | a **positional index** into `lib.images` used as identity; a regroup replaces that list | resolve by picture id; re-derive positions at paint time; paint nothing when an id is gone |
| `--version` in a window title | `settings.json` had `dir: "--version"`, persisted by an older build that treated a flag as a path | never persist a path that starts with `-` or is not a directory; drop such entries on load |
| splits pooling into one folder; merges vanishing | labels used as keys, and label reuse across split records | decisions keyed by id; names are display only |
| a merge "split back apart" | applied only when two members still matched by label | match by label, then by **anchor file** (`merge-matched-by-anchor`) |
| orphan test `iimage.exe` locking a tree | UI test instances outlive a killed run | kill processes whose path is under the work root, then remove the directory |
| `gh project` fails | token lacks the `project` scope | `gh auth refresh -s project` (account-level; a human decision) |

## Two rules that covered most of the above

1. **Ids for entities, names for display, indexes only within a frame.** Every "stale" bug of the day was one of those three used for the
   wrong job — a label as a key, a hash as an identity, an index as a reference.
2. **A fallback must announce itself.** Silent fallbacks convert a lifecycle bug into a mystery; an announced one survives it.

## UI-test isolation, concretely

```
desktop : "iimage-cli-$PID"              private, per process
gallery : %TEMP%\iimage-fixture-<PID>    built from seeds, never writes to the real gallery
binary  : the task worktree's own target
```

So N workers can test concurrently **without a VM**. A VM becomes justified only when a test needs the real GPU (ComfyUI renders), a real
user profile, or a visible desktop — none of which the current harness does. What still needs a lock is git, not the UI.

## Open items (not decided yet)

- ~~merge lock not yet implemented in `run-plan.ps1`~~ - **implemented since 2026-11-08** (`Enter-PlanLock 'merge'`,
  `scripts/run-plan.ps1` line ~702: atomic directory lock under `.git\plan-merge.lock`, a lock older than two minutes
  treated as stale). So the "single highest-risk gap before more than one worker runs" is closed; what still gates a
  second worker is the **claim policy**, below.
- **A second worker needs its own launch recipe.** `run-plan-bg.ps1` enforces *one* driver through a single pid file, so
  it can start `w1` and no more; a second worker is the same `Start-Process -WindowStyle Hidden` call with its own log,
  and then `-Action Stop` stops only the wrapped one. Measured 2026-11-08: `w1` pid 13784 via the wrapper, `w2` pid
  41016 direct.
- **A second worker claims nothing until the ledger says which files a task touches.** `plan-dispatch.ps1` treats an
  entry with no `files` as holding `src\view.rs`, so ten undeclared pending tasks are ten tasks that cannot run beside
  each other. Measured 2026-11-08: `w2` started, printed nine `shares src\view.rs with a running task` lines, did 0
  tasks and exited 0. Declaring `files` (and `size`) is a merge-conflict judgement, not a mechanical edit, so it stays
  with the owner.
- whether to mirror `PLAN.json` to a GitHub Project board, and therefore whether to grant the `project` scope at all.

## local-llm-lab: a calendar task, not a queue drain (decision 2026-11-07)

Kevin asked whether the daily research scan should move under the lab's own loop. **No, and the reason is in what the two mechanisms are for.**

| mechanism | what it is good at | what the lab needs |
|---|---|---|
| **scheduled task** (`omp daily lab news scan`, 07:30 + verifier) | something that must happen *at a time*, whether or not there is queued work | exactly this: a reading-only scan that writes one dated file and commits it |
| **plan loop** (`run-plan.ps1`) | draining a **queue** of tasks as fast as they can be proven | only for work that can be claimed, tested and merged unattended |

The scan has no queue to drain: it fires on a calendar, produces one report, and a verifier proves the report exists. Putting it inside a loop
would mean the loop has to be alive at 07:30 anyway — a scheduler behind a scheduler — while adding the one thing the lab must not have:
a worker that decides on its own to keep going.

### What the lab *does* need from the harness

1. **Registered in the dashboard** (done): version, last commit, heartbeat age, notes count, links. Read-only.
2. **A refusal guard for measurements**, the lab's equivalent of the video-batch guard: a loop there must refuse to start while a run is in
   progress (`logs/*.running`), because the lab's rule is one inference workload at a time and that is not negotiable by a queue.
3. **No loop until a task exists that is both provable and inference-free.** Most lab work — gates, engine runs, benchmarks — needs a person
   to free RAM and start an engine; a worker that cannot do that would block on every task. The honest shape is: a ledger may exist, but the
   driver stays off until a task appears whose acceptance is a `cargo test` or a pure computation.

### Options considered and not taken

- *Move the scan into the ledger and let the driver run it* — rejected: it is calendar-driven, and a queue would make it run at the wrong
  time or twice.
- *Give the lab a loop now, for consistency with the other projects* — rejected: consistency is not a reason to hand a measurement machine to
  a worker that cannot observe the memory gates.
- *Two schedulers (scan task + loop) both at 07:30* — rejected: the harness scan already sits at 08:15 behind a shared lock for exactly this
  reason; adding a third would need the lock to cover the lab too.
