# Evidence - the-loop-reclaims-an-empty-plan-worktree

Row: a plan worktree with no diff is reclaimed, not treated as in-flight.
Measured and fixed 2026-12-04.

## The defect, as measured before this change

`docs/PLAN-WORKERS-2026-12-04.md` records the first round of the day doing 0 tasks and refusing every row with
`scripts\check-packs.ps1 is held by in-flight the-architecture-is-checked-against-this-engine`, while the state
database said `owner = NULL`, `status = pending`. The hold was an **empty `plan/*` worktree** left by an attempt
that exited without committing: the driver derives "in-flight" from the tree's existence, and nothing reaped a tree
that carries no work. Clearing it by hand (`git worktree remove --force`, `git branch -D plan/<row>`) let the next
round claim the row normally.

## The change

`tools/rounds.ps1` now runs a reclaim **pre-flight** for each project it is about to round, before the runner is
invoked (`Invoke-PlanWorktreeReclaim`):

- a `plan/<id>` worktree (or a bare `plan/<id>` branch) is removed only when **all** of these hold:
  - `<id>` is a row this project currently reports **pending** (from `docs/PLAN.json` or the state store);
  - the branch has **no commit the trunk lacks** (`git rev-list --count <trunk>..plan/<id>` is `0`, trunk taken from
    `origin/<trunk>` when that ref exists);
  - the tree has **no uncommitted path** (`git status --porcelain` is empty);
  - no claim record in `<git-common-dir>/plan-claims/<id>.json` names a **live pid** - the same reader rule the
    driver applies, so a running worker is never mistaken for a leftover.
- Anything with work in it, or with a live owner, is left alone. A removal that fails keeps the branch in place and
  says so; a success is announced on stdout and appended to the project's `logs/rounds.log`.
- `-DryRun` prints `would remove` and deletes nothing.

## The test the row asks for

A self-test switch in the same file (the row declares `tools/rounds.ps1` only, so the test lives in it rather than in
a new file):

```
powershell -NoProfile -File tools/rounds.ps1 -SelfTest
```

It builds a throwaway git repository in `%TEMP%` with two pending rows, creates an empty `plan/<row>` worktree for
each, leaves one of them holding an uncommitted file, and runs **one real round** of this same script against a stub
runner that records it was reached. It asserts:

- the round exits 0 and prints a `reclaim:` line;
- the empty worktree and its `plan/empty-tree-row` branch are gone;
- the stub runner was reached (the reclaim was a pre-flight of a real round, not a side path);
- the tree holding uncommitted work and its branch are **not** touched.

Measured output (2026-12-04 14:23):

```
reclaim: fixture: removed the empty worktree for pending row empty-tree-row and its branch C:/Users/kevin/AppData/Local/Temp/rounds-reclaim-selftest-d98d6d17/empty-tree - no commit outside the trunk and no uncommitted path, so it was not in-flight
2026-12-04T14:23:09 fixture: 2 pending row(s), trunk master, test 'echo ok'

ran - fixture: round finished, exit 0
rounds: 1 ran, 0 skipped, 0 failed, 1 min per round, 1 row(s) per project
selftest: PASS - the round reclaimed the empty plan worktree of a pending row and left the tree holding work alone
EXIT=0
```

Dry-run path, measured separately with the same fixture shape (empty tree present, `-DryRun`):

```
reclaim: fixture: would remove the empty worktree for pending row dry-row at C:/Users/kevin/AppData/Local/Temp/rounds-dryrun-check-e91406bc/tree and its branch plan/dry-row
tree-survived=True
branch-survived=True
```

## Acceptance commands

```
powershell -NoProfile -File tools/rounds.ps1 -DryRun
EXIT=0

python tools/check-docs.py --root .
check-docs: 99 markdown file(s) under C:\Users\kevin\harness-lab-work\the-loop-reclaims-an-empty-plan-worktree
check-docs: ok
EXIT=0
```

Neither real registry pass printed a `reclaim:` line: no project currently holds such a tree, so nothing was removed
from a project's disk by this run.

## Limitation

The live-owner guard is the driver's claim registry. A repository whose workers do not write `plan-claims/<id>.json`
would only be protected by the fleet's own one-round-at-a-time discipline; the reclaim is safe there because this
file starts every round itself and reads the tree before it does.

## Re-verified 2026-12-13, and the test widened to every claimed condition

The row came back as pending with its change already on the trunk (`9bc605b`, 2026-12-04). Re-checking before writing
anything found the reclaim and its `-SelfTest` present and passing, so the fix was re-proved rather than rebuilt. Two
behaviours the note above states were not yet under the test, and they are now:

- **`-DryRun` only prints.** The self-test runs one `-DryRun` pass first and asserts the empty tree and its branch
  still exist afterwards, and that a `would remove` line was printed.
- **Only pending rows are reclaimed.** A third row (`done-tree-row`, status `done`) gets an empty `plan/` worktree;
  the real round must leave both the tree and the branch alone, because a finished row's tree is the driver's to read.

Measured 2026-12-13 09:09:

```
powershell -NoProfile -File tools/rounds.ps1 -SelfTest
reclaim: fixture: removed the empty worktree for pending row empty-tree-row and its branch .../empty-tree - no commit outside the trunk and no uncommitted path, so it was not in-flight
2026-12-13T09:09:13 fixture: 2 pending row(s), trunk master, test 'echo ok'
ran - fixture: round finished, exit 0
rounds: 1 ran, 0 skipped, 0 failed, 1 min per round, 1 row(s) per project
selftest: PASS - the round reclaimed the empty plan worktree of a pending row and left the tree holding work alone
EXIT=0   (5.09 s)

powershell -NoProfile -File tools/rounds.ps1 -DryRun
EXIT=0

python tools/check-docs.py --root .
check-docs: 191 markdown file(s) under C:\Users\kevin\harness-lab-work\the-loop-reclaims-an-empty-plan-worktree
check-docs: ok
EXIT=0
```

The three fixture rows are `pending`, `pending`, `done`; the round still reports `2 pending row(s)` and its reclaim
line names only the pending row. No real project printed a `reclaim:` line, so this pass removed nothing from a
project's disk.
