# Where the plan loop's queue should live (2026-12-01)

Asked after the 2026-11-30 fleet: *"have we also considered using SQLite for the queues to discourage
conflicts and support multiple writers?"* This records what the loop does today, what broke, and the
shape that removes the failure class — with the cheaper option named beside it.

## What exists today

| piece | where | how it is guarded |
|---|---|---|
| row specs **and** row status | one file, `<repo>/docs/PLAN.json` | cross-process file lock, `.git/plan-<name>.lock` (`run-plan.ps1:590`) |
| claim | `Select-TaskToClaim` + `Claim-Task` write `status: claimed` into that file | the lock above; the claim keeps acceptance/title/note byte-identical |
| bookkeeping | the driver commits the ledger to the trunk after claim, after the round, after release | git, on the trunk |
| repair | `scripts/gate-ledger-union.ps1` re-applies a row's entry from one copy of the ledger to another | a gate |
| status view | `scripts/plan-status.ps1` reads the ledger | none needed (read-only) |

There is no SQLite anywhere in the queue path. `scripts/check-standalone.ps1` mentions `sqlite3` only as
a DLL its import table must not name.

## What actually broke, measured

- **2026-11-30, rust_lessons, round 1:** `git merge plan/a-stranger-can-record-section-01` → `CONFLICT
  (content): Merge conflict in docs/PLAN.json`. The worker's branch carried the row set to `done`; the
  driver's bookkeeping commits on the trunk carried the same row's claim and release.
- **Same repo, round 2:** identical conflict, same file, same cause.
- Both merges were resolved by taking the branch's entry and re-applying the trunk's fields by hand. On
  iimage the same shape has a gate for it (`gate-ledger-union.ps1`), which exists **because** the file
  has more than one writer.
- The lock did its job throughout: no double claim, no lost row. The conflicts are not a claim problem.

So the disease is narrower than "the ledger is a file": **row specs (content, reviewable, rarely
changed) and row status (runtime state, written several times per round) live in the same file, and
status writes reach the trunk through merges.** A file lock cannot help that, because the collision
happens at merge time, not at read time.

## Three shapes, in order of cost

**1. Cheap, no database — specs stay per-file, statuses leave the merge path.**
`docs/rows/<id>.json`, one file per row, so two writers adding rows add different files; status and
timings go to `logs/plan-status.jsonl` (append-only, git-ignored) or to `<id>.status.json` under the
existing lock. The ledger becomes a directory plus a generated index (`plan-status.ps1` renders it).
Merges then carry specs only. This removes the conflict class without touching the claim path, and
retires `gate-ledger-union.ps1`. Cost: a migration of 129 iimage rows, the readers, and the gates that
parse the single file.

**2. SQLite for state only — `state/queue.db`, git-ignored.**
Atomic claim becomes one transaction — `UPDATE tasks SET status='claimed', owner=? WHERE id=(SELECT id
FROM tasks WHERE status='pending' AND <eligibility> ORDER BY band, position LIMIT 1) RETURNING *` —
with WAL so `plan-status.ps1` reads while the driver writes. Specs stay in git (shape 1's files), the DB
is a **derived index**: delete it and it rebuilds from the specs plus the status journal. This is the
shape to take **when the cap actually rises above one worker on one repository**, or when a second agent
edits a repo's queue.

**3. SQLite as the queue itself, committed to git.**
Rejected. A committed `.db` is an unreviewable binary in the diff, and two branches that both wrote it
cannot be merged at all — the union trick that repairs a text ledger does not exist for a page-level
binary. It trades a fixable conflict for an unfixable one.

## What this changes about tonight's plan

Nothing yet, and deliberately: the 2026-11-30 fleet and the n=2 measurement run **disjoint
repositories**, so no two writers touch one ledger. The side note of 2026-12-01 says the same — the
atomic-claim work is not part of the concurrency-rule change, it becomes necessary when the cap rises.
Shape 1 is the smallest change that would make cap > 1 on *one* repository safe, and it is the one to
queue first; shape 2 follows only if a single repo ever needs two live claims at once.

## Numbers to judge it by, when it is done

- merges that touch a queue file: today 2 of 2 rounds on a ledger written by hand during the round;
- claim latency (the lock's hold time) and rows claimed per second — unmeasured today, so it is the
  first thing a shape-1 change should measure rather than assert;
- `gate-ledger-union.ps1` invocations per night: a gate that never fires after the change is the
  evidence the conflict class is gone.
