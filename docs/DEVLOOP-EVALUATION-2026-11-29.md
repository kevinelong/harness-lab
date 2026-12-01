# The dev loop across projects, and GitHub: evaluation and decisions (2026-11-29)

Written after a night of building the loop's own machinery in `iimage` (0.186.0 - 0.190.1) and before pointing it at more
than one project. Two questions were asked: **one worker per project with the main loop kept free for the person**, and
**whether GitHub Issues/Projects/PRs should carry the coordination instead of bespoke bookkeeping**. This records what is
measured, what is decided, and what is still a guess.

## What exists, measured

| | |
|---|---|
| the runner | `iimage/scripts/run-plan.ps1` — claim, worktree, brief, session, tests, version by kind, merge/push, evidence |
| gates | **21** in `iimage/scripts/gate-*.ps1`, 20 green at `0.190.1`; the red one is the installed binary, held by a running app |
| added tonight | preflight (released/deferred/unclassified/refused), run summary (`rounds/done/blocked/refused/minutes`), ledger union fix, quiet-session exit, `verified_commit`, `scripts/delegate.ps1` |
| the fleet | `harness-lab/devloop.json` + `harness-lab/tools/devloop.ps1`: **4 projects found, 3 drivable, 1 not** |
| why the one is not | `iimage-master-0950` holds **14 pending rows** and is **not a git work tree** — no round there could claim, test, push or land |

```
project            drivable pending version    origin gates budget note
iimage             yes            1 cargo      yes       27 40     ok
zimage-scenes      yes            0 version.py yes        0 240    no gates: only the test command guards its invariants
rust_lessons       yes            0 cargo      yes        0 40     no gates: only the test command guards its invariants
iimage-master-0950 NO            14 cargo      -          0 40     not a git work tree
```

## Decision 1 - one worker per project, and the main loop stays free

**Adopted, with one distinction and one constraint.**

- A project **has** an assigned worker; a running slot is only **occupied** while it has an eligible row. A project keeps its
  queue, worktree and history while idle or blocked, and releases the slot.
- **No project gets a second worker before every ready project has one.** The cap is **1 by default** and raised
  deliberately, and since 2026-12-01 it is a rule about **resource shape, not agent count**: local inference, renders and
  benchmarks stay strictly exclusive (one model resident at a time, the runner's >=9 GiB free physical and >=8 GiB commit
  headroom gates unchanged); at most **two** unattended workers, only on **disjoint repositories**, and none while local
  inference is resident; a test suite may run alongside a worker unless it starts the app or needs a private desktop.
  `zimage-scenes` and `iimage` still must not round simultaneously in the sense that matters - two heavy GPU/engine
  workloads - but two CPU-only repositories may.

  **Measured 2026-12-01, n = 2** (iimage's matrix-claims row + tile-lab's provenance-fixture row, both CPU-only, disjoint):

  | sample | workers live | free physical GiB | commit headroom GiB | omp working set MB |
  |---|---|---|---|---|
  | 00:02:22 | 1 | 29.54 | 12.37 | 899.9 |
  | 00:05:14 | 2 | 26.61 | 8.74 | 928.5 |
  | 00:06:42 | 2 | 27.16 | 9.23 | 1196.9 |

  The two **agents** cost about 0.3 GB of working set between them; the 2.4-3.6 GiB of movement in physical and commit
  headroom is the work itself - `cargo test` (825 tests) plus a release rebuild in iimage. So the thing to measure before
  raising the cap is the **row's workload**, not the number of sessions. No VRAM was touched: cloud sessions cost memory
  and file locks, not GPU. What this machine's earlier cap protected was never agents competing for VRAM.

  Two things this measurement does **not** license: a second worker on the *same* repository (two writers to one ledger -
  measured twice on rust_lessons at 2026-11-30, both merges conflicting on `docs/PLAN.json`; that needs
  `docs/PLAN-QUEUE-STORAGE-2026-12-01.md`'s shape first), and any row whose test starts the app.
- The main loop (the conversation) **takes direction, sets priorities, dispatches, and reports** - what shipped, what is
  running, what needs a decision - and reads state from the ledger rather than asking a worker.

**The implementation detail that makes it real, and is missing today:** `run-plan.ps1` runs a round synchronously, so
launching it blocks the interface. It needs a **detach** mode that prints a run id and returns; the round then owns its
claim, its budget and its ledger writes, and "where are we?" is answered from `docs/PLAN.json` plus the run summary. Until
that exists, one loop at a time is the honest ceiling.

## Decision 2 - GitHub carries identity and discussion; the runner carries execution

**Adopted as a pilot on the next new `iimage` row, not as a migration.** The 123 completed rows stay history; rewriting them
into issues would buy nothing.

| layer | owner | reason (measured or documented) |
|---|---|---|
| what was asked, why, dependencies | **GitHub Issue** | one identity for a piece of work; discussion has somewhere to live |
| the fields a round needs - `files`, `budget`, `kind`, acceptance gate | **runner data keyed to `owner/repo#N`** | one field, one place to edit; the ledger keeps the execution state |
| cross-project "what needs me" | **one GitHub Project**, views *by repository* and *Needs Kevin* | a saved view a person opens; the coordinator summarises the same records |
| claim, worktree, budget, process supervision, final verification | **local runner** | moving a card does not atomically claim a worktree; an assignee cannot say whether an `omp` process died |
| verified change | **PR with `Closes #N`** carrying the gate result and the tested SHA | merging closes the issue; `--match-head-commit` guards the head after verification |
| transitions | **`gh`, by the coordinator only** | the 2026-11-07 decision: workers read with `gh`, writes are the coordinator's |

**What is not true, and must not be assumed:** GitHub's hosted merge queue is **unavailable for private, personally owned
repositories**, so the local fetch-rebase-retest cycle stays. The **Projects API could not be reached from this session**, so
"one board with two views" is a decision, not a verified state. And the repositories checked carry **no standalone issues and
two closed PRs (both Copilot experiments)** - today the ledger is doing nearly all the teamwork bookkeeping.

**The success test for the pilot:** open one issue and answer *what was requested, what is blocking it, what changed, what
passed, and where it landed* - without asking the conversation to reconstruct the story.

## Order of work, and what is a prerequisite of what

1. **Registry + project preflight** - **done** (`devloop.json`, `tools/devloop.ps1`). It refuses a repository that is not a
   git work tree, has no remote, no ledger or a tracked dependency store - three of which were found on the first run.
2. **Detached dispatch** - **done, iimage 0.191.0** (`-Detach`: `run: <id> pid <n> log <path>` in seconds; the round lands its
   row and records `verified_commit`). `runner=<sha>` now rides on every summary line and on the verified bookkeeping commit,
   because the driver loads its helpers afresh per row. gate-detach 5 of 5.
3. **Pause after this row** - **done, iimage 0.192.0**. `logs/pause` stops new claims; the row in flight finishes and is
   recorded exactly once. gate-pause 3 of 3, rehearsed with the pause dropped from inside the row.
4. **GitHub bridge, piloted on one row** - **not started.** It needs a `land: pr` path in the driver, which does not exist:
   today every landing is a direct push. One issue alone would prove nothing.
5. **Per-project slots with a global cap and a stop file** - medium; (2) and (3) are its prerequisites, and both exist.
6. **A refill policy per project** - a rule for where the next row comes from, because a worker with an empty queue is an idle
   bill. This is a policy, not code, and it is the one thing no amount of machinery can supply.

## Open, and honestly unverified

- The **bump-subject** fix is queued and its gate is red for two measured reasons that each need their own gate first: a
  commit message containing an apostrophe was rejected (`kind: feature' did not match any file(s)`), and a fixture round
  wrote `Cargo.toml`/`Cargo.lock`/`README.md` without committing them, so the merge refused a dirty tree.
- `rust_lessons` is called drivable but its test command was **not run** in this pass (`-RunTests` is off by design).
- `zimage-scenes` and `rust_lessons` have **no gates**; only their test commands guard them. Drivable, unguarded.
- The `iimage` binary is one version behind (`0.190.0` installed, `0.190.1` in the tree) because the app is running.

## Addendum, 2026-11-29 (late)

What the pilot and the follow-on work actually landed, each with the gate that holds it:

| landed | gate |
|---|---|
| `-Land pr`: push the branch, open the PR with the row, the bump, the **acceptance result** and the log, record the URL, **never merge** | `gate-land-pr` **13 checks** (branch on origin, gh asked, trunk unmoved, the body carries `Acceptance result: exit 0`, the round counts as `review`, the worktree is removed, the row names the URL, a non-github origin is refused without merging, the bump rides the branch) |
| `-Detach`: a round starts in the background and returns `run: <id> pid <n> log <path>` | `gate-detach` 5 |
| `logs/pause`: drain the row in flight, stop claiming | `gate-pause` 3 |
| `verified_commit` on a done row, spliced not re-serialised | `gate-verified-commit` 3 |
| preflight: released / deferred / unclassified / refused, one scan | `gate-preflight` 7 |
| `delegate.ps1`: refuses a ledger row, reports a dead worker as `failed` | `gate-delegate` 3 |
| the lifecycle suite green (291 checks), and the driver's log staging by kind | `gate-dispatch-suite` |
| three trash rows: count, two-verb menu, per-item purge | `gate-trash-{count,menu,purge}` |
| nightly: deterministic sweeps then the app-driven four, `devloop-nightly` at 02:30 | `tools/nightly.ps1`; first full run passed in 11 min (iimage 597 s + app-driven 41 s) |

The pilot's own lesson, kept: a pull request that **could not be opened** used to fall through into the ordinary trunk
merge, so a refused request merged anyway. Found by the worker documenting the path, not by me — and the same class as
every other defect that week: a branch of code that reports and then keeps going.

Retired: `kevinelong/agent-plan-loop` (archived, README points at `iimage`). Two homes for one engine is how two queues start.
