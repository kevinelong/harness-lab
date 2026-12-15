# A round that fails before starting leaves every declared file in the main tree exactly as it was (2026-12-04)

Row `a-failed-round-does-not-delete-declared-files`. Branch `plan/a-failed-round-does-not-delete-declared-files`.

Measured 2026-12-04: two rounds on `model-pack-safety` were each refused at *"the working tree is not clean"* and each
left `D scripts/check-packs.ps1` in that repository's main tree - the checker that judges every other row there. The
deleting step was never found in the logs. This row turns the invariant into a test rather than a memory.

## What changed

`tools/run-plan-fixture/Test-FailedRoundKeepsFiles.ps1` builds a throwaway git repository with a bare `origin`, one
pending fixture row that declares `scripts/check-packs.ps1`, a gate script that exits 1 on purpose, and a fake `omp`
that only records being started. It then runs **one real round of the fleet's driver** (`devloop.json` -> `runner`,
today `C:/Users/kevin/iimage/scripts/run-plan.ps1` at `c3ef10f`) with the main tree deliberately dirty, which is the
exact pre-start refusal the measured failure carried. After the round it asserts:

- the round says `stopped before starting: the working tree is not clean`;
- no session was started (no marker) and no task tree was created;
- `scripts/check-packs.ps1` still exists with the same SHA256;
- `git status --porcelain -- scripts/check-packs.ps1` is empty;
- the main tree's whole status is exactly what it was before the round (` M README.md`, the test's own sentinel);
- a negative control deletes the file and then edits it, and the same checker must report both.

The negative control is the point of the test: it proves the assertion can fail, so a green run is a measurement and
not a check that never looked.

## The run

```
$ powershell -NoProfile -ExecutionPolicy Bypass -File tools/run-plan-fixture/Test-FailedRoundKeepsFiles.ps1
fixture: C:\Users\kevin\AppData\Local\Temp\harness-failed-round-20261204-163209
driver:  C:\Users\kevin\iimage\scripts\run-plan.ps1
row:     a-fixture-row-declares-check-packs declares scripts/check-packs.ps1
ok: the round says it stopped before starting at the cleanliness gate
ok: no session was started
ok: no task tree was created
ok: the declared file still exists in the main tree
ok: the declared file is byte-identical = 658362E2DC4998A7CFBA1F55112ECB7AA6E82A6AA9A71F95C3005EA26F22A5FE
ok: git status is clean for the declared file =
ok: the declared-file checker finds no problem after the round
ok: the round left the main tree exactly as it found it =  M README.md
ok: the checker reports a deleted declared file
ok: the checker reports an edited declared file
ok: the fixture is restored after the negative control =  M README.md

round: exit 0; log C:\Users\kevin\AppData\Local\Temp\harness-failed-round-20261204-163209\repo\logs\plan-20261204-163210-a-fixture-row-declares-check-packs.log
checks: 11; failed: 0
```

The fixture is removed on success (5.5 s, exit 0); `-KeepFixture` keeps it. `python tools/check-docs.py --root .` exits
0 on this tree (121 markdown files).

## The driver's own account of that round

```
claimed a-fixture-row-declares-check-packs for fixture (size small, files scripts\check-packs.ps1)
note: 2026-12-04-a-fixture-row-declares-check-packs-worker.txt
stopped before starting: the working tree is not clean: commit or stash before running the plan
released a-fixture-row-declares-check-packs unclaimed by fixture
bookkeeping: committed notes/2026-12-04-a-fixture-row-declares-check-packs-worker.txt as 'plan: bookkeeping (released a-fixture-row-declares-check-packs)'
master smoke: failed - 'powershell -NoProfile -File scripts/gate-fails.ps1' ... exit 1 ...
summary: rounds=0 done=0 review=0 blocked=0 refused=0 minutes=0 runner=c3ef10fd15cd0bcbf29229f1adc27f0455b94a7a
```

Two details are load-bearing and are recorded rather than smoothed over:

- The stop line is on the driver's console, not in the per-task `plan-*.log`; the test reads both. The first version of
  the test read only the file and failed at 11:1 checks, which is how this was found.
- `master smoke` is red because the fixture's gate is *designed* to fail. It runs after the round, never before it, and
  the row is not about the gate's verdict - it is about the file the round would have touched.

## Environment

- Windows PowerShell `5.1.26100.10068`, git `2.55.0.windows.4`.
- Driver `C:/Users/kevin/iimage/scripts/run-plan.ps1` at `c3ef10fd15cd0bcbf29229f1adc27f0455b94a7a` (the commit named
  by that repository's `logs/runs.log` for the measured rounds).
- Run at 2026-12-04 16:31-16:32, no model loaded, no session started.

## Limitation

This test does not identify the step that deleted `scripts/check-packs.ps1` on `model-pack-safety`; that step is still
unexplained by the logs, exactly as the row's note says. What it does is make the invariant executable on the same
pre-start refusal path: if a future round deletes a declared file, `Test-FailedRoundKeepsFiles.ps1` fails and names the
path, the hash comparison, or the `git status` line that changed. The test's negative control shows both halves of
that assertion - a deletion and an edit - actually fail when the file is touched.

## Re-verification (2026-12-14)

Re-run on branch `plan/a-failed-round-does-not-delete-declared-files` (tree `326eaef`, no change to
`tools/run-plan-fixture/` this turn):

```
$ powershell -NoProfile -ExecutionPolicy Bypass -File tools/run-plan-fixture/Test-FailedRoundKeepsFiles.ps1
fixture: C:\Users\kevin\AppData\Local\Temp\harness-failed-round-20261214-164104
driver:  C:\Users\kevin\plan-loop\scripts\run-plan.ps1
row:     a-fixture-row-declares-check-packs declares scripts/check-packs.ps1
ok: the round says it stopped before starting at the cleanliness gate
ok: no session was started
ok: no task tree was created
ok: the declared file still exists in the main tree
ok: the declared file is byte-identical = B9E5E8196778846FB489176AB2667B2E85C6E326FD97A983621EF9AA042E4B38
ok: git status is clean for the declared file =
ok: the declared-file checker finds no problem after the round
ok: the round left the main tree exactly as it found it =  M README.md
ok: the checker reports a deleted declared file
ok: the checker reports an edited declared file
ok: the fixture is restored after the negative control =  M README.md
round: exit 0; log C:\Users\kevin\AppData\Local\Temp\harness-failed-round-20261214-164104\repo\logs\plan-20261214-164106-a-fixture-row-declares-check-packs.log
checks: 11; failed: 0
```

Exit 0, 5.64 s. The driver was resolved from this repository's `devloop.json` (`runner` =
`C:\Users\kevin\plan-loop\scripts\run-plan.ps1`, plan-loop `11dc9f2`), the fleet's current driver rather than the
`iimage` copy the 2026-12-04 run used. `python tools/check-docs.py --root .` exits 0 (210 markdown files).
