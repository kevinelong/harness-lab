# Manager cycle - 2026-12-18

## Manager cycle 00:14

- **Measured at start (brief).** Held PRs none; plan PRs awaiting review none; fleet: fc pending 1,
  harness-lab pending 1 blocked 1, zimage-native blocked 1, all other readable queues pending 0
  (quotes/micro/tek-tube/goproverbs/ace-shot-diagrams unreadable - no ledger or no docs/).
- **A blocked/stuck row proven a CHECKER defect: harness-lab `the-goals-doc-row-check-fails-at-base`.**
  The 23:59 round merged `tools/check-goals-doc.py` onto master at `4287947`, pushed it, and `gate-goals-doc-row.py`
  exits 0 on trunk - but the driver's `plan-state set --status done` was refused: `4287947 is not an ancestor of
  origin/main`, leaving the row unrecorded (exit 1). Cause measured: harness-lab's origin carries a stale
  `refs/heads/main` at `1605f18` (pushed 2026-12-17 11:14, 28 commits behind) while `origin/HEAD` -> `origin/master`;
  `resolveTrunk` in plan-loop `scripts/plan-state.ts` returned the first existing ref in `origin/main, origin/master,
  ...` order, so the stale branch shadowed the trunk.
- **Fix (plan-loop 0.2.9 -> 0.2.10, commit `541e75b`, pushed to plan-loop master).** `resolveTrunk` now prefers the ref
  `refs/remotes/origin/HEAD` names and falls back to `origin/master, origin/main, master, main, HEAD` (matching
  `plan-status.ps1`); `--trunk` is unchanged. Added regression test CASE 4b to `scripts/test-plan-dispatch.ps1`
  (fixture with `origin/HEAD -> origin/master` and `origin/main` pinned at the root commit; asserts set-done at the
  master tip is accepted). Checks after edit: CASE 4b 4/4 PASS inside the full dispatch suite (591 checks, 0 failures;
  the job's 600 s deadline cut the suite before its summary against the 683 s recorded duration of 687 checks);
  `gate-version-claims.ps1` 12/12 PASS; throwaway fixture variants only-`origin/main` and
  `origin/master`+stale `origin/main`-without-`origin/HEAD` both exit 0; version/README/STATE.md updated in the commit.
- **harness-lab rows repaired with the fixed store.** Recorded `the-goals-doc-row-check-fails-at-base` done at
  `4287947`; set the head row `the-goals-doc-names-every-active-project` pending; preflight `-Main master -Preflight
  -DryRun` **released** (`check-goals-doc: FAIL - active project rust_lessons ... is not named`). harness-lab
  `pending 1 | running 0 | done 61 | blocked 0 of 62`.
- **Blocked rows not checker defects.** zimage-native `port-gaps` (no ledger; decide-fate per docs/RESUME.md,
  already landed in iimage). No other blocked rows.
- **Fleet.** fc round `c4-8-sprite-class-inheritance` live since 00:14:33 (fleet-round pid 57064 -> rounds pid 97792
  -> omp worker pid 19392, heartbeat alive); not touched. No round started or restarted; no fresh row queued (the
  cycle's work was the checker fix).
- **Left for Kevin.** Q69 (`docs/QUESTIONS-2026-12-18.md`): whether to delete the stale remote `main` branch on
  harness-lab; zimage-native port-gaps fate; zimage-scenes timed-out row; lumen/fc design calls; harness-lab
  Q59/Q64/Q65/Q68.
- **Host.** free physical 32.59 GiB, commit headroom 53.71 GiB; WSL Stopped; nvidia-smi answers (RTX 5070, 2634 MiB).
  Nothing published, released or deleted.
- **Checks after last edit.** `python tools/gate-goals-doc-row.py` exit 0 (trunk); `python tools/check-docs.py --root
  .` exit 0; `python tools/check-claims.py --root .` exit 0; `plan-status.ps1` on harness-lab/fc;
  `run-plan.ps1 -Main master -Preflight -DryRun` released; harness-lab note commit + push.

## Manager cycle 00:45

- **Measured.** Held PRs none; plan PRs awaiting review none; `gh pr list --state open` across all devloop repos
  returned no PR. Brief: only blocked rows fc 1 and zimage-native 1; all other readable queues pending 0
  (quotes/micro/tek-tube/goproverbs/ace-shot-diagrams unreadable). harness-lab's `the-goals-doc-names-every-active-project`
  landed at 00:29 (`55fea08`, master smoke exit 0), harness-lab `pending 0 | running 0 | done 62 | blocked 0 of 62`.
- **fc `c4-8-sprite-class-inheritance` blocked on a row-spec defect, not a checker defect and not failed work.** The
  00:14 round committed the feature on `plan/c4-8-sprite-class-inheritance` (`451bb3c`), and
  `node tools/row-sprite-class-check.mjs` exits 0 in the kept tree `C:/Users/kevin/fc-work/c4-8-sprite-class-inheritance`.
  The driver blocked it for `3 file(s) outside the declaration: spec\port\spike\fc-core-record.mjs,
  spec\port\spike\shape-golden.json, spec\port\spike\transpile.mjs`. Those are the byte-identical core copy, transpile
  mirror and shape golden that fc's own `tools/checks.mjs --strict` gate requires; the main row json named only
  `index.html`, `spec/lang/fc-core.mjs`, `tools/row-sprite-class-check.mjs`, `tools/checks.mjs`, `language.md`,
  `readme.md`. (The worker widened `files` on its own branch; the driver judges against the base declaration, by design.)
- **Fix (Q48 precedent).** Added all three mirror files to `docs/rows/c4-8-sprite-class-inheritance.json` on fc main,
  `plan-state.ts sync --repo fc` returned `{"added":0,"pruned":[]}`, reset the row to pending with the measured reason
  via `plan-status.ps1 -Repo fc -Set ... -Status pending -Note ...`; commit `eef66b4` pushed to fc main
  (`c8949b6..eef66b4`); branch `plan/c4-8-sprite-class-inheritance` at `451bb3c` kept. Preflight after the fix:
  `c4-8-sprite-class-inheritance released` (`row-sprite-class-check: FAIL - rt.vars.e is not an object` at base).
  fc now `pending 1 | running 0 | done 39 | blocked 0 of 40`.
- **zimage-native `port-gaps`**: still blocked, decide-fate per `docs/RESUME.md`, no ledger - not a checker defect.
  No other blocked rows.
- **Fleet / rounds.** All other readable queues pending 0, so no preflight repair or fresh row was queued.
  `fleet-round.log` 00:44:33: `skip: none of the 20 project(s) in the rotation has a pending row` (before the fc fix);
  no round live; nothing started or restarted, nothing published, released or deleted.
- **Host.** free physical 33.13 GiB, commit headroom 19.77 GiB; WSL Stopped; `nvidia-smi` answers (RTX 5070,
  2606 MiB); `omp-manager-cycle` task Running (this cycle), `omp-fleet-round` Ready.
- **Checks after last edit.** `node tools/row-sprite-class-check.mjs` exit 0 (kept tree); `plan-state.ts sync`
  `{"added":0,"pruned":[]}`; `plan-status.ps1 -Repo fc` pending 1 blocked 0; `run-plan.ps1 -Main main -Preflight
  -DryRun` released; fc push verified; harness-lab `check-docs.py --root . && check-claims.py --root .` exit 0 on
  the note commit.

## Manager cycle 06:20

- **Measured at start (brief + driver logs).** Held PRs none; plan PRs awaiting review none; fleet:
  fc pending 0 blocked 1, zimage-native pending 0 blocked 1, all other readable queues pending 0 (quotes/micro/
  tek-tube/goproverbs/ace-shot-diagrams unreadable). `fleet-round.log` 03:59-06:14 every tick:
  `skip: none of the 20 project(s) in the rotation has a pending row`. No `logs/run-plan.pid`.
- **fc `c4-8-sprite-class-inheritance` blocked on a row-spec defect, not a checker defect and not a transient.**
  The 00:59 round committed the feature on `plan/c4-8-sprite-class-inheritance` (`8d6841e`), and
  `node tools/row-sprite-class-check.mjs` exits 0 in the kept tree, but the driver's gate
  `node tools/checks.mjs --strict` failed in the task tree at 01:07: `sdk-export exit 1` -
  `pin/both pinned examples still export to their pinned bytes: examples/pong.fc: the transpiler moved`
  (`export: 25/26 checks pass`, 47 passed / 1 failed of 48). Reproduced in the kept tree:
  `node spec/sdk/export-test.mjs` fails the same pin check. Cause: `spec/port/spike/transpile.mjs` is embedded in
  exported HTML and its sha256 is pinned in `spec/sdk/export-goldens.json`; `export-test.mjs` header documents
  `node spec/sdk/export-test.mjs --update` to re-pin after a deliberate exporter change. The row's `files` list
  omitted `spec/sdk/export-goldens.json`, so the worker could not re-pin within its declaration. Master gate
  `gate-master-20261218-010940-256.txt`: 47 passed, 0 failed of 47.
- **Fix (Q48 precedent, row-spec).** Added `spec/sdk/export-goldens.json` to
  `docs/rows/c4-8-sprite-class-inheritance.json` on fc main, commit `62894d2` pushed to fc main
  (`eef66b4..62894d2`); `plan-state.ts sync --repo fc` returned `{"added":0,"pruned":[]}`; reset the row to pending
  via `plan-status.ps1 -Repo fc -Set ... -Status pending -Note ...` with the measured reason; branch kept.
  Preflight `run-plan.ps1 -Repo fc -Main main -Preflight -DryRun` -> **released**
  (`row-sprite-class-check: FAIL - rt.vars.e is not an object (got undefined)`). fc now
  `pending 1 | running 0 | done 39 | blocked 0 of 40`.
- **Steering.** `manager.py --say fc --row c4-8-sprite-class-inheritance` wrote and pushed
  `docs/reviews/c4-8-sprite-class-inheritance-6c3e7400.md` (commit `c7094bc`, pushed): tells the next worker to run
  `node spec/sdk/export-test.mjs --update` after editing `transpile.mjs`, then the full gate.
- **zimage-native `port-gaps`** still blocked, decide-fate per `docs/RESUME.md`, no ledger - not a checker defect.
- **Fleet / rounds.** No round live; nothing started or restarted; one repair done this cycle so no fresh rows
  queued. `omp-manager-cycle` Ready, `omp-fleet-round` Ready after this cycle.
- **Left for Kevin.** Q69 (delete stale remote `main` on harness-lab); zimage-native port-gaps decide-fate;
  zimage-scenes timed-out row; lumen/fc design calls; harness-lab Q59/Q64/Q65/Q68.
- **Host.** free physical 34.56 GiB, commit headroom 41.64 GiB; WSL no running distributions; `nvidia-smi`
  answers (RTX 5070, 2410 MiB). Nothing published, released or deleted.
- **Checks after last edit.** `node spec/sdk/export-test.mjs` in kept tree reproduced sdk-export pin failure;
  `node tools/row-sprite-class-check.mjs` exit 0 in kept tree; `plan-state.ts sync` `{"added":0,"pruned":[]}`;
  `plan-status.ps1 -Repo fc` pending 1 blocked 0; `run-plan.ps1 -Repo fc -Main main -Preflight -DryRun` released;
  fc push `eef66b4..62894d2`; steering comment `c7094bc` pushed; harness-lab `check-docs.py --root .` and
  `check-claims.py --root .` exit 0 on the note content before commit (both ok).
