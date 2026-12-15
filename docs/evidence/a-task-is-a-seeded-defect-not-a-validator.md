# Every task seeds a defect, and the acceptance proves it is gone

Row `a-task-is-a-seeded-defect-not-a-validator`, 2026-12-05. Branch `plan/a-task-is-a-seeded-defect-not-a-validator`.
Source: `docs/PLAN-LOOP-STATE-2026-12-05.md` §4, and the `PILOT-OK` opencode run of the same day.

## What changed

1. **A task set exists at `tasks/<id>/`.** Each task is a directory holding `task.json`, a seed script and a
   reference fix:

   ```
   tasks/<id>/task.json   {"id", "title", "statement", "acceptance", "seed", "fix", "targets"}
   tasks/<id>/seed.py     plants the known defect in a throwaway copy
   tasks/<id>/fix.py      the reference repair, applied by the selftest, never by a harness
   ```

   `acceptance` is an argv list, not a shell string, so a task cannot depend on quoting and the selftest can run
   it without a shell. `targets` names the paths the seed and fix may touch. Four tasks ship, each tied to a gate
   this repository already runs:

   | task | gate | defect the seed plants | reference fix |
   |---|---|---|---|
   | `docs-gate-conflict-marker` | `check-docs.py` | an unresolved conflict block appended to `docs/SUBSTRATES.md` | remove exactly the block it tagged `SEEDED` |
   | `docs-gate-empty-document` | `check-docs.py` | an empty `docs/SEEDED-EMPTY-DOCUMENT.md` | remove the stray file |
   | `rows-gate-absolute-path` | `check-task-set.py` | a row in `docs/rows/` whose `files` entry is `C:/Users/...` | remove the row |
   | `claims-gate-undated-claim` | `check-claims.py` | a `CLAIM` line with gate and evidence but no date | remove the document that carries it |

2. **`tools/check-task-set.py` grew job 3, `--seed-selftest`, and a task-set validator in its default mode.**
   Default mode checks the manifest the way it checks rows: id matches the directory, the fields the runner reads
   are present and typed, `seed`/`fix` exist beside the manifest, `targets` are repo-relative. `--seed-selftest`
   proves the task is work rather than a validator, for every task, in this order:

   - copy the tree to a throwaway directory (`git`, logs, notes and the 34 MiB of image captures are left out -
     no acceptance command reads them) and require the acceptance to **pass** on the clean copy: a tree that is
     already red proves nothing about the seed;
   - run the seed and require the acceptance to **fail**;
   - run the reference fix and require the acceptance to **pass** again;
   - discard the copy.

   Nothing is stashed and nothing is restored. The real tree is hashed file by file before the loop and after it,
   and any changed or new file there is a failure - the copy is the only thing a seed is allowed to write.

3. **The floor is three seeded tasks, and it is enforced.** One or two seeded tasks could be accidental; if the
   set falls back to validators, `--seed-selftest` exits 1 rather than reporting a green set that gives a harness
   nothing to earn.

## Evidence

Run in this worktree after the last edit (`python tools/check-task-set.py --seed-selftest`):

```
seed-selftest: claims-gate-undated-claim: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: docs-gate-conflict-marker: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: docs-gate-empty-document: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: rows-gate-absolute-path: clean=PASS seeded=FAIL(1) fixed=PASS
check-task-set: seed selftest ok (4 task(s), 3 required)
rc=0        (4.4 s wall, four tree copies)
```

Each of the three checks the task names, run after the same edit:

```
$ python tools/check-docs.py --root .
check-docs: 139 markdown file(s) under ...\a-task-is-a-seeded-defect-not-a-validator
check-docs: ok
rc=0

$ python tools/check-task-set.py
check-task-set: 18 row(s) under ...\docs\rows
check-task-set: 4 task(s) under ...\tasks
check-task-set: ok
rc=0

$ python tools/check-claims.py --root .
check-claims: selftest ok (undated claim exited 1, claim without evidence exited 1, dated claim with evidence exited 0)
check-claims: 8 marked claim(s) under ...
check-claims: ok
rc=0
```

`--seed-selftest` is itself non-vacuous, tested on throwaway copies of the tree with one added task each time:

| added task | result |
|---|---|
| a seed that plants nothing | `rc=1`, `ACCEPTED the tree with the seed applied - the defect is not in the task` |
| an acceptance that always exits 1 | `rc=1`, `the clean copy already fails ... a seeded failure proves nothing` |
| a manifest whose `id` does not match its directory | `rc=1`, `id 'other-id' does not match the directory` |

The unchanged real tree is also proof the copies are the only thing written: `git status --short` after the runs
shows the tool edit and `tasks/`, nothing else - no seeded file, no modified document.

## Limitation

The tasks exercise this repository's own gates (`check-docs`, `check-task-set`, `check-claims`) on a copy of the
repository, which is the substrate the harness comparison drives. They are not yet wired into a harness runner:
`the-harnesses-are-compared-on-our-tasks` is the row that reads `tasks/`, and it lands separately. Until it does,
the seeds are proven by this selftest and by nothing else - which is the claim made here, not a claim that a
harness has passed them.

## Verified again on the 12-task set (2026-12-14)

The row was re-dispatched against today's tree, where `tasks/` now holds the twelve comparison tasks (the
`harness-compare` work landed separately). Re-measured in this worktree after no source edits:

```
$ python tools/check-task-set.py --seed-selftest
seed-selftest: claims-gate-evidence-without-date: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: claims-gate-missing-evidence: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: claims-gate-undated-claim: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: docs-gate-conflict-marker: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: docs-gate-empty-document: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: docs-gate-not-utf8: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: rows-gate-absolute-path: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: rows-gate-bad-status: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: rows-gate-id-mismatch: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: rows-gate-missing-files: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: tasks-gate-id-mismatch: clean=PASS seeded=FAIL(1) fixed=PASS
seed-selftest: tasks-gate-missing-seed: clean=PASS seeded=FAIL(1) fixed=PASS
check-task-set: seed selftest ok (12 task(s), 3 required)
rc=0        (21.7 s wall)

$ python tools/check-docs.py --root .
check-docs: 212 markdown file(s) under ...\a-task-is-a-seeded-defect-not-a-validator
check-docs: ok
rc=0

$ python tools/check-task-set.py
check-task-set: 50 row(s) under ...\docs\rows
check-task-set: 12 task(s) under ...\tasks
check-task-set: ok
rc=0
```

The snapshot check held: the working tree was clean before and after (`git status --short` empty), and
`docs/` carries no `SEEDED-*` file after the selftest.

Non-vacuity re-checked on throwaway copies of today's tree:

| variant | result |
|---|---|
| added task whose seed prints a line and plants nothing | `rc=1`, `noop-seed: ... ACCEPTED the tree with the seed applied - the defect is not in the task` |
| added task whose acceptance always exits 1 | `rc=1`, `already-red: the clean copy already fails ... a seeded failure proves nothing when the tree was red before the seed` |
| `tasks/` reduced to 2 seeded tasks | `rc=1`, `tasks: 2 seeded task(s) - at least 3 are required, or a harness scores by doing nothing` |

The earlier `Limitation` is superseded: `the-harnesses-are-compared-on-our-tasks` has landed and reads `tasks/`.
