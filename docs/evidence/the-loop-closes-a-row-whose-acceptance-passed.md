# Evidence - the-loop-closes-a-row-whose-acceptance-passed

Row: a completed row whose acceptance passes is closed by the driver, not blocked for a missing status write.
Measured and held in place 2026-12-04.

## The defect, as measured before this change

`docs/PLAN-WORKERS-2026-12-04.md` records the round that produced this row: a worker ran
`the-tensor-types-are-checked-against-this-engine` for **109 s** and did the row - GGUF fixture carrying tensor type
144, a refusal quoting the id and the name, case 5 of the selftest, `5/5 passed`, findings gate green, evidence
committed as `67dfb68` - and the driver then reported it **blocked**:

    the session finished without recording a result in the ledger

The brief is what made that happen: it tells a session to record its one-line result and **never** `done`, because the
store refuses `done` from anyone whose row names no commit the trunk holds. A session that follows the brief and
hands its claim back leaves the row `pending`, and the old driver read a pending row as "no result" even when the
branch held commits and the acceptance had already passed on the branch.

## Where the closing move lives, and what this repository adds

The decision is the runner's, not this file's: `C:\Users\kevin\iimage\scripts\run-plan.ps1`, commit `c3ef10f`
(2026-12-04 16:17), which holds the gate's verdict before the session exits. When the branch holds commits, that
verdict decides; only an empty branch is a failure for the missing status. A harness-lab edit could not be that fix -
the driver lives in another repository - so this row's part is the **test that holds it in place at the fleet level**,
runs through the fleet's own entry point, and fails without the fix.

Two changes in `tools/rounds.ps1`:

- **a registry entry may name its session executable** (`omp`), passed to the runner as `-Omp` and printed on the
  round's line (`session '<path>'`). Without it a fixture round would start the machine's real omp and spend a model
  call proving nothing.
- **`-CloseSelfTest`**, the test the row asks for. It builds a throwaway git repository in `%TEMP%` with a bare
  origin and two pending rows **in the split shape** (`docs/rows` specs, status in `logs/plan-state.db`) - the shape
  the measured row lived in, and the only one where the defect exists: a file ledger marks a claimed row `running`,
  which the old driver already treated as unrecorded, so a file-ledger fixture would pass without touching the
  closing move. The stand-in session commits a file and **hands its claim back without writing any status or result**,
  so the row is `pending` when the round reaches its verdict.

It runs one round through this file against the **real runner** `devloop.json` names, and asserts:

- round 1 (worker commits, no status): the round says `no result recorded in the ledger; the branch holds 1 commit(s),
  so its acceptance decides` - the closing move ran, not some other path - and reports `done:`;
- the store records the row `done` **with a `verified_commit`**, and the trunk carries the worker's
  `notes/silent-worker.txt`;
- `plan/<row>` is gone and its worktree is removed - the tree was merged, not kept;
- round 2 (worker commits nothing, no status): still `blocked`, the store records `blocked` with no commit, and the
  branch and tree are kept - so the closing move cannot be a blanket "no status means done".

## Measured

Green, against the fixed runner (`iimage` HEAD `0692140`, which contains `c3ef10f`), 2026-12-04 17:38:

```
powershell -NoProfile -ExecutionPolicy Bypass -File tools/rounds.ps1 -CloseSelfTest
EXIT=0

round 1 (worker commits, no status written):
no result recorded in the ledger; the branch holds 1 commit(s), so its acceptance decides
row: a-silent-worker-whose-work-passes is done at 9b90c9932, the commit master carries - the status and its evidence in one write
done: a-silent-worker-whose-work-passes (1 commit(s), merged and pushed, tree removed; ...)
round 2 (worker commits nothing, no status written):
blocked: a-silent-worker-with-nothing-to-land - the session finished without recording a result in the ledger
selftest: PASS - a round whose worker committed and wrote no status ended done with its tree merged, and a round whose worker committed nothing still blocked
```

Red, same fixture and same command, against the runner **before** the fix (`git show c3ef10f^:scripts/run-plan.ps1`
into a copy of `scripts/` and named by a temporary registry), 2026-12-04 17:39:

```
powershell -NoProfile -ExecutionPolicy Bypass -File tools/rounds.ps1 -Registry <prefix registry> -CloseSelfTest
EXIT=1

blocked: a-silent-worker-whose-work-passes - the session finished without recording a result in the ledger
selftest: FAIL the store records the silent row as 'blocked', not done
selftest: FAIL the worker's commit is not in the trunk, so the row was closed without its tree being merged
```

That is the measured defect reproduced end to end: correct committed work, blocked, tree kept. The test's whole point
is that this run cannot pass again while a driver regresses to it.

## The rest of the file still passes

```
powershell -NoProfile -ExecutionPolicy Bypass -File tools/rounds.ps1 -SelfTest
EXIT=0
selftest: PASS - the round reclaimed the empty plan worktree of a pending row and left the tree holding work alone

python tools/check-docs.py --root .
check-docs: 124 markdown file(s) under ...\the-loop-closes-a-row-whose-acceptance-passed
check-docs: ok
EXIT=0
```

A round against the real `devloop.json` registry is unchanged by the `omp` field: no entry declares one, so no project
passes `-Omp` and no line grows a `session` clause.

## Re-measured 2026-12-13: the work is already on the trunk, and the test still fails without the fix

The row was re-claimed today although its work had already landed: `22c94d8` (2026-12-04) added `-CloseSelfTest`, and
the merge `3b925ed` carried it to `master`. The store never recorded the row `done`, so the loop offered it again.
This round re-verified rather than re-added; nothing in `tools/rounds.ps1` needed changing.

Green against the runner the fleet runs today (`C:\Users\kevin\plan-loop\scripts\run-plan.ps1`, revision
`ac1f91ff79b4e4421619bca62d58270dfdae4b86`), 2026-12-13 09:44, 17.5 s:

```
powershell -NoProfile -ExecutionPolicy Bypass -File tools/rounds.ps1 -CloseSelfTest
EXIT=0

round 1 (worker commits, no status written):
no result recorded in the ledger; the branch holds 1 commit(s), so its acceptance decides
row: a-silent-worker-whose-work-passes is done at d72860447, the commit master carries - the status and its evidence in one write
done: a-silent-worker-whose-work-passes (1 commit(s), merged and pushed, tree removed; ...)
round 2 (worker commits nothing, no status written):
blocked: a-silent-worker-with-nothing-to-land - the session finished without recording a result in the ledger
selftest: PASS - a round whose worker committed and wrote no status ended done with its tree merged, and a round whose worker committed nothing still blocked
```

Red, the same fixture and the same command, with the runner's own pre-fix revision (`b19a7c1^`, the parent of
plan-loop's `b19a7c1`, "a missing status no longer blocks finished work", 2026-12-04 16:17) copied with its sibling
scripts into a temporary directory and named by a temporary registry, 2026-12-13 09:46, 16.4 s:

```
EXIT=1

blocked: a-silent-worker-whose-work-passes - the session finished without recording a result in the ledger
selftest: FAIL the store records the silent row as 'blocked', not done
selftest: FAIL the worker's commit is not in the trunk, so the row was closed without its tree being merged
selftest: FAIL the merged row's branch plan/a-silent-worker-whose-work-passes survived, so the round did not finish landing it
selftest: FAIL the merged row's worktree survived - a done row's tree is removed
```

(six FAIL lines in total; the four above include every one the 2026-12-04 red run produced.)

The acceptance gate, on this branch:

```
python tools/check-docs.py --root .
check-docs: 193 markdown file(s) under ...\the-loop-closes-a-row-whose-acceptance-passed
check-docs: ok
EXIT=0
```

This branch carries the test from `22c94d8` plus this record and writes no status, so the round reaches its verdict
with the row still `running` - the shape the closing move exists for.

## Limitation

The stand-in proves the fleet contract - one round, the real runner, done with the tree merged - and nothing about
whether a real omp session exits the same way; the runner's own `scripts/test-run-plan-worktree.ps1` and
`scripts/prove-omp-cwd.ps1` answer the launch half. The test needs roughly 21 s (two rounds with the real driver),
`bun` on PATH, and the runner `devloop.json` names; without any of those it fails by name instead of passing quietly.
