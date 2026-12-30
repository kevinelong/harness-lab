# Manager cycle - 2026-12-29

## 01:00 (cycle 1 of 1, 20 min budget)

- **Measured at start.** No stop condition: `nvidia-smi` answered twice 5 s apart (3 % then 4 %, 1923 MiB of 12227);
  free physical 33.79 GiB; commit headroom 22.29 GiB (limit 71.96); no `llama-server` process; WSL Ubuntu Stopped;
  C: 114 GiB, D: 38 GiB free; `omp-fleet-round` Running (the live harness-lab round), `omp-manager-cycle` Running
  (this cycle), others Ready. Held PRs: none (`gh pr list --state open` -> `[]` on harness-lab, local-llm-lab, iimage,
  plan-loop, zimage-native, diagram-bench). Review PRs: none.
- **Ledgers (`plan-status.ps1`):** harness-lab pending 0 | running 1 | done 82 | blocked 0 of 83 - round
  `the-control-panel-documents-tailnet-serving` claimed 00:44:19 by fleet-round (driver pid 104384 live, heartbeat
  alive, untouched); local-llm-lab pending 1 | running 0 | done 43 | blocked 1 of 45; iimage pending 0 | done 237;
  zimage-native pending 0 | done 1 | blocked 1 of 2 (`port-gaps`, decide-fate, work handed to iimage per
  docs/RESUME.md - not a checker defect); diagram-bench pending 1 frozen under `noRounds` (Q71).
- **Blocked row `the-b13762-build-is-benchmarked-on-the-qwen-pack` is NOT a checker defect.** Round ran
  00:14:43-00:39:54 (1507.5 s, 25 min budget) and was blocked by TIMEOUT with 1 commit `7a7cfbe`; the driver never
  ran the gate. Its kept tree `local-llm-lab-work/the-b13762-build-is-benchmarked-on-the-qwen-pack` measures green
  by hand: `python tools/gate-b13762-results.py` -> exit 0 ("b13762 repack pair recorded against b13759"),
  `check-docs.py --root .` ok. Numbers: b13762 default 436.96 pp512 / 47.09 tg128, `--repack 0` 440.45 / 46.58;
  b13759 default 431.45 / 47.13, `--repack 0` 437.30 / 46.33 (equal within noise; b13793 newer but not staged).
  Left blocked for Kevin to re-land or re-queue. Steering written:
  `docs/reviews/the-b13762-build-is-benchmarked-on-the-qwen-pack-86f562e9.md` (`40feb53`, pushed).
- **Repair: the local-llm-lab head row was unclassified.** `the-qwen4-iq2-xxs-knowledge-score-is-remeasured-on-b13762`
  (pending, position 39, gate `tools/gate-qwen4-knowledge-b13762.py`) was in the ledger but its row file and gate
  had been written into the working tree at 00:48:05 and left uncommitted, so `run-plan.ps1 -Preflight -DryRun`
  answered **unclassified - the command could not be found: tools/gate-qwen4-knowledge-b13762.py is not at
  9e596cb**, and `check-docs.py` failed on a stale `docs/PLAN.json` view. No worker was live in local-llm-lab
  (driver absent, no session); committed the two files and regenerated the gitignored view, pushed to main as
  `6e9c157` (with the one ahead bookkeeping commit `9e596cb`). Gate fails at base ("results/
  qwen4-iq2-xxs-knowledge-b13762-2026-12-29.json is missing", exit 1); check-docs -> 45 rows, PLAN.json agrees, ok;
  re-run preflight -> **released**. Ledger now pending 1 | blocked 1 of 45, head row claimable.
- No merge, no fresh rows (repair done; local-llm-lab head claimable, harness-lab round live). Nightly unchanged
  (iimage wheel-storm flake).
- Left for Kevin: the blocked `the-b13762-...` row (kept tree green, timed out), Q71, Q73, Q74, Q76, zimage-native
  `port-gaps`, iimage wheel-storm wall-clock assertions.
- **Checks after last edit:** `python tools/gate-qwen4-knowledge-b13762.py` (local-llm-lab base) -> exit 1, JSON
  missing; `python tools/check-docs.py --root .` -> ok (45 rows); `run-plan.ps1 -Repo local-llm-lab -Main main
  -Preflight -DryRun` -> released; `plan-status.ps1` -> pending 1 of 45; `manager.py --say` -> committed `40feb53`,
  pushed; local-llm-lab `git status -sb` clean, `main == origin/main`; harness-lab notes committed and pushed.

## 01:30 (cycle 1 of 1, 20 min budget)

- **Measured at start.** No stop condition: `nvidia-smi` answered twice 5 s apart (2 % then 0 %, 9,790 of 12,227
  MiB); free physical 34.11 GiB; commit headroom **14.24 GiB** (limit 71.96, committed 57.71); lock `logs/manager.pid`
  ours (25704); `omp-fleet-round` Ready, `omp-manager-cycle` Running (this cycle). Held PRs: none (`gh pr list
  --state open` -> `[]` on harness-lab, local-llm-lab, iimage, plan-loop, zimage-native, diagram-bench). Review PRs:
  none. Ledgers (`plan-status.ps1`): harness-lab pending 0 | done 83 of 83 (tailnet row landed `7e6daa6`);
  local-llm-lab pending 0 | done 43 | blocked 2 of 45; zimage-native blocked 1 of 2 (`port-gaps` decide-fate, not a
  checker defect); diagram-bench pending 1 frozen under `noRounds` (Q71); every other readable queue pending 0.
- **Blocked row `the-qwen4-iq2-xxs-knowledge-score-is-remeasured-on-b13762` is NOT a checker defect.** Round ran
  01:14:45-01:23:19 PST (512.6 s = 8.54 min of its 30 min budget), ended by the 5-quiet-minute watchdog. Transcript
  `.git/plan-sessions/<id>/*.jsonl` has 69 records, last at 09:17:57Z (01:17:57 PST) on a completed tool result; the
  next model turn never arrived (provider stall), tree 0 paths, `exit=1`, "the session recorded a result but committed
  nothing". The gate `tools/gate-qwen4-knowledge-b13762.py` exists at base and fails only for the missing
  `results/qwen4-iq2-xxs-knowledge-b13762-2026-12-29.json`. `manager.py --unblock` refuses (block reason is not a red
  acceptance). Left blocked for Kevin; steering written `docs/reviews/the-qwen4-...-e8f50dfc.md` (`daadc2d`, pushed).
- **STOP-LIKE STALL (reported, not a contract stop): a dead round's llama-server blocks every fleet round.** The same
  worker started `llama-server.exe` pid 8780 at 01:16:54 (staged b13762, Qwen4-35B-A3B UD-IQ2_XXS, port 8080, 9,790
  MiB VRAM; parent 82568 gone; scratch `ai_bench/qwen4-knowledge-b13762-20261229/`). The driver's orphan check names
  only cargo/rustc, so it outlived the session; `fleet-round.log` 01:29:13 skipped: "models=[llama-server(8780)] - a
  model server is resident". **Nothing killed** - Q76 is still open (may the manager stop a dead round's server?) and
  the conservative choice stands. Filed **Q77** (`docs/QUESTIONS-2026-12-29.md`) with the measurement and the
  driver-side question (should plan-loop treat a resident server as an orphan like cargo/rustc).
- **Fresh row queued (1) in harness-lab:** `the-control-panel-opt-in-haptics-and-sound` (kind none, small, 30) +
  `tools/gate-control-haptics-sound.py`, commit `efe2098` pushed to `master`. From
  `docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md` Phase 4: "the tailnet serving instructions and opt-in haptics/sound
  stay unbuilt" - tailnet landed today, this is the other half. Gate fails at base: evidence note missing and
  `tools/control_ui.html` has no `soundToggle`/`hapticsToggle`/`fleetcontrol.sound`/`fleetcontrol.haptics`/
  `navigator.vibrate(`/`AudioContext` (all 7 checks red, exit 1). `plan-state.ts sync` added 1; check-docs ok (704 md);
  preflight -> **released**; ledger now pending 1 | done 83 of 84.
- No merge, no checker fix, no repair row (no pending head row anywhere claimable; diagram-bench's pending row is
  frozen by policy).
- Left for Kevin: **Q76/Q77** (orphan llama-server blocks the fleet; kills or driver-side fix), Q71, Q73, Q74,
  zimage-native `port-gaps`, iimage wheel-storm wall-clock assertions, the two blocked local-llm-lab rows.
- **Checks after last edit:** `python tools/gate-control-haptics-sound.py` at base -> exit 1 (7 problems);
  `python tools/check-docs.py --root .` -> ok (704 md); `plan-state.ts sync` -> added 1; `run-plan.ps1 -Preflight
  -DryRun` -> released; `plan-status.ps1` -> pending 1 of 84; `manager.py --say` -> committed `daadc2d`, pushed;
  harness-lab notes committed and pushed to `origin/master`.

## 02:00 (cycle 1 of 1, 20 min budget)

- **Measured at start.** No stop condition: `nvidia-smi` answered twice 5 s apart (0 %, 1,897 of 12,227 MiB);
  free physical 34.20 GiB; commit headroom 23.32 GiB (limit 71.96); no `llama-server` process (pid 8780 gone);
  lock `logs/manager.pid` ours (71440). Held PRs: none (`gh pr list --state open` -> `[]` on harness-lab,
  local-llm-lab, iimage, plan-loop, zimage-native, diagram-bench). Review PRs: none. Ledgers
  (`plan-status.ps1`): harness-lab pending 0 | done 84 of 84 (the 01:30 haptics/sound row landed `19b2d20`);
  local-llm-lab pending 0 | done 45 of 45 (both blocked rows from 01:00/01:30 are done - queue dry);
  iimage pending 0 | done 237; zimage-native blocked 1 of 2 (`port-gaps` decide-fate, not a checker defect);
  diagram-bench pending 1 frozen under `noRounds` (Q71); every other readable queue pending 0.
- **Fleet dry; two fresh rows queued in local-llm-lab.** `fleet-round.log` 01:44:14 and 01:59:12 took no row
  (only diagram-bench has a pending row and it is frozen). Record `docs/evidence/b13762-results.md` (landed
  2026-12-29) names **b13793** (2026-12-29T07:26:41Z, 36 assets) as the follow-up staging/benchmark row:
  - `the-latest-llamacpp-tag-b13793-is-staged-with-checksum-verified-assets` + `tools/gate-b13793-stage.py`
    (small, 20): gate requires STAGE.json tag b13793 and 40-hex commit, llama + cudart zips with matching
    sha256, `llama-cli --version` build 13793. Red at base (missing STAGE.json).
  - `the-b13793-build-is-benchmarked-on-the-qwen-pack` + `tools/gate-b13793-results.py` (small, 30,
    `depends_on` the staging row): same repack pair/flags/pack as the b13762 row, runs for b13793 and b13762.
    Red at base (missing results/b13793/repack-pair.json).
  - Commit `0ee7b29` pushed to `main`. `plan-state.ts sync` added 2; `plan-status.ps1 -Regenerate` rebuilt the
    gitignored PLAN.json; check-docs ok (47 rows); preflight `-Main main` -> both **released**; next =
    the staging row. Disk before queueing: C: 113.49 GiB, D: 37.56 GiB free (the row records the check).
- No merge, no checker fix, no repair row (no held PR; the one blocked row is decide-fate). Nightly unchanged:
  iimage wheel-storm flake and `move-confirm-responsive` (PR #38's fix landed 2026-12-28 08:38, so the next
  app-driven sweep reads the fixed script); local-llm-lab and harness-lab nightly pass.
- Left for Kevin: Q76/Q77 (orphan llama-server - nothing resident now), Q71, Q73, Q74, zimage-native
  `port-gaps`, iimage wheel-storm wall-clock assertions.
- **Checks after last edit:** `python tools/gate-b13793-stage.py` -> exit 1 (missing STAGE.json);
  `python tools/gate-b13793-results.py` -> exit 1 (missing repack-pair.json); `python tools/check-docs.py
  --root .` -> ok (47 rows, PLAN.json agrees); `run-plan.ps1 -Preflight -DryRun` -> both released;
  `plan-status.ps1` -> pending 2 of 47; harness-lab notes committed and pushed to `origin/master`.

## 02:30 (cycle 1 of 1, 20 min budget)

- **Measured at start.** No stop condition: `nvidia-smi` answered twice 5 s apart (0 %, 1,948 of 12,227 MiB then
  1 %, 1,948 MiB); free physical 32.49 GiB; commit headroom 50.90 GiB (limit 71.96); no `llama-server` process;
  lock `logs/manager.pid` 76408 (the launcher holding this cycle's lock). Held PRs: none (`gh pr list --state open`
  -> `[]` on harness-lab, local-llm-lab, iimage, plan-loop, zimage-native, diagram-bench). Review PRs: none.
  Ledgers (`plan-status.ps1`): local-llm-lab pending 0 | running 1 | done 46 of 47 -
  `the-b13793-build-is-benchmarked-on-the-qwen-pack` claimed 02:29:48 by fleet-round (driver pid 107906/107908 live;
  the b13793 staging row landed `1e7ee4f`); harness-lab pending 0 | done 84 of 84; zimage-native blocked 1 of 2
  (`port-gaps`, decide-fate, documented in its RESUME - not a checker defect); diagram-bench pending 1 frozen under
  `noRounds` (Q71); every other readable queue pending 0.
- **No merge, no checker fix, no repair row.** No held PR to review; the one blocked row is decide-fate; no pending
  head row is prose (harness-lab had none, local-llm-lab's only pending row was claimed by the live round).
- **Fleet dry once the live round ends; one fresh row queued in harness-lab from the record.** `docs/PROJECT-CONTROL-
  UX-PLAN-2026-12-19.md` Phase 4 still says "The tailnet serving instructions and opt-in haptics/sound stay unbuilt",
  though both landed 2026-12-29 (`7e6daa6` tailnet guide, `19b2d20` haptics/sound). Row
  `the-control-ux-plan-records-phase-4-as-built` + `tools/gate-control-phase4-plan-doc.py` (kind none, small, 20),
  commit `9bc5534` pushed to `master`. Gate red at base: 5 problems, exit 1; the two landed gates
  (`gate-control-tailnet-doc.py`, `gate-control-haptics-sound.py`) still exit 0 and check-docs ok (709 md).
  `plan-state.ts sync` added 1; PLAN.json regenerated; preflight -> **released** (the first preflight before the
  commit said unclassified - the gate was not at base until pushed). Ledger now pending 1 | done 84 of 85.
- Nightly unchanged: iimage wheel-storm assertion has no deterministic red-at-base gate (measured 12-28), and
  `move-confirm-responsive` was fixed by PR #38 (12-28). No nightly line for 2026-12-29 yet (sweep at 02:30 runs long).
- Left for Kevin: Q76/Q77 (dead round's llama-server), Q71, Q73, Q74, zimage-native `port-gaps`, iimage wheel-storm
  wall-clock assertions.
- **Checks after last edit:** `python tools/gate-control-phase4-plan-doc.py` at base -> exit 1 (5 problems);
  `python tools/check-docs.py --root .` -> ok (709 md); `plan-state.ts sync` -> added 1; `run-plan.ps1 -Preflight
  -DryRun` -> released; `plan-status.ps1` -> pending 1 of 85; harness-lab notes committed and pushed.

## 03:00 (cycle 1 of 1, 20 min budget)

- **Measured at start.** No stop condition: `nvidia-smi` answered twice 5 s apart (3 %, 1889 of 12227 MiB then
  0 %, 1889 MiB); free physical 32.33 GiB; commit headroom 21.02 GiB (limit 71.96); no `llama-server` process;
  lock `logs/manager.pid` 92020 (this cycle); WSL no running distributions. Held PRs: none (`gh pr list --state open`
  -> `[]` on harness-lab, local-llm-lab, iimage, plan-loop). Review PRs: none.
- **Ledgers (`plan-status.ps1`).** harness-lab pending 0 | done 85 of 85
  (`the-control-ux-plan-records-phase-4-as-built` landed `4dc483b`, 391.7 s); local-llm-lab pending 0 | done 47 of 47
  (`the-b13793-build-is-benchmarked-on-the-qwen-pack` landed `8ffdac2`, 814.5 s, b13793 equal within noise against
  b13762: +0.1 % / -2.0 % over 5 warm invocations, -0.7 % / +0.7 % excluding each first warm run); iimage pending 0 |
  done 237; zimage-native pending 0 | blocked 1 of 2 (`port-gaps` decide-fate, documented); diagram-bench pending 1
  frozen under `noRounds` (Q71); every other readable queue pending 0. `fleet-round.log` 02:59:45: no row taken
  (only the frozen diagram-bench pending row).
- **Fleet dry again; one fresh row queued in local-llm-lab** from the landed b13793 evidence, which names the repack
  arm as unresolved (one invocation per arm, pp512 sd +-50-82 ~12-19 %):
  `the-repack-arm-is-measured-with-repeats` + `tools/gate-repack-arm-repeats.py` (kind none, small, 30), commit
  `f2f980a` pushed to `main`. Gate red at base (`no results/b13793/repack-repeats.json`); `bun
  plan-state.ts sync --repo .` added 1; PLAN.json regenerated; check-docs ok (48 rows); preflight -> **released**.
  Ledger now pending 1 | done 47 of 48.
- **Nightly: a NEW iimage failure, gate-installed-binary.** `iimage/logs/nightly.log` 2026-12-29T02:30:02: sweep
  FAIL in 1521.9 s, `FAIL gate-installed-binary`, gates 1 of 41 failed - `target/release/iimage.exe` is missing
  (only `target\debug\iimage.exe`, dated 02:31) and the Start Menu `iimage.lnk` points at the debug binary. Not a
  checker defect: the gate skips in a linked worktree, so it can only judge the primary checkout; a worker row
  cannot fix the primary checkout's `target\` or the shortcut. Nothing rebuilt or re-pointed. Filed **Q78**. The
  app-driven sweep passed (57.6 s exit 0). harness-lab and local-llm-lab nightly pass; no 2026-12-29 line yet.
- No merge, no checker fix, no repair row (no held PR, one blocked row decide-fate, no prose head row).
- Left for Kevin: **Q78** (iimage release binary + Start Menu shortcut), Q76/Q77 (orphan llama-server - nothing
  resident now), Q71, Q73, Q74, zimage-native `port-gaps`, iimage wheel-storm wall-clock assertions.
- **Checks after last edit:** `python tools/gate-repack-arm-repeats.py` at base -> exit 1 (missing file);
  `bun plan-state.ts sync` -> added 1; `check-docs.py --root .` in local-llm-lab -> ok (48 rows);
  `run-plan.ps1 -Main main -Preflight -DryRun` -> released; `plan-status.ps1` -> pending 1 of 48; `check-docs.py`
  in harness-lab after the note edits -> ok; notes committed and pushed to `origin/master`.

## 10:45 (cycle 1 of 1, 20 min budget)

- **Measured at start.** No stop condition: `nvidia-smi` answered twice 5 s apart (1 %, 1921 of 12227 MiB then
  6 %, 1921 MiB); free physical 31.85 GiB; committed 50.97 of 71.96 GiB -> commit headroom 20.99 GiB; no
  `llama-server` process; lock `logs/manager.pid` 30016 (this cycle); `omp-manager-cycle` Running, all other
  `omp-*` tasks Ready. Held PRs: none (`gh pr list --state open` -> `[]` on harness-lab, local-llm-lab, iimage,
  plan-loop). Review PRs: none.
- **Ledgers (`plan-status.ps1`).** harness-lab pending 1 | running 1 | done 87 of 89 - round
  `ab-repeat-baseline-noise-floor` claimed 10:44:53 by fleet round at 35 (driver pid 50680 live); local-llm-lab
  pending 5 | running 1 | done 49 of 55 - round `strata-v0-2-45-declaration` claimed 10:44:06 (driver pid 34848
  live); iimage pending 0 | done 237; zimage-native pending 0 | blocked 1 of 2 (`port-gaps` decide-fate, documented
  in its RESUME - not a checker defect); diagram-bench pending 1 frozen under `noRounds` (Q71); every other
  readable queue pending 0. Two live rounds, disjoint repos (harness-lab, local-llm-lab) - within the two-worker
  rule; `fleet-round.log` 10:44:12 and 10:44:43 skipped because local-llm-lab(34848) held the driver pid.
- **Both pending head rows are claimable, no repair needed.** Preflight `-DryRun` on local-llm-lab -> all 5 pending
  rows **released** (gate red at base for a named missing file); its head row `arxiv-and-gp-crosschecks-for-1229`
  shows "2 passed over" because the two `DECLARATION-TEMPLATE.md` rows ahead of it share that file with the running
  `strata-v0-2-45-declaration` (dispatch scoping, not a bounce). Preflight on harness-lab ->
  `code-enforcement-readback-1229` **released** (missing evidence note).
- **No merge, no checker defect, no repair row, no fresh row queued** (queues not empty and two rounds live).
- **Nightly:** harness-lab and local-llm-lab pass 2026-12-29; iimage sweep FAIL 1521.9 s on `gate-installed-binary`
  (Q78, filed 03:00), app-driven pass 57.6 s. No new nightly failure.
- Left for Kevin: Q78 (iimage release binary + Start Menu shortcut), Q76/Q77 (dead round's llama-server - nothing
  resident now), Q71, Q73, Q74, zimage-native `port-gaps`, iimage wheel-storm assertions.
- **Checks after last edit:** `run-plan.ps1 -Preflight -DryRun` local-llm-lab -> 5 released; harness-lab -> 1
  released; `plan-status.ps1` both ledgers read; `check-docs.py --root .` in harness-lab -> ok; notes committed
  and pushed to `origin/master`.

## 11:15 (cycle 1 of 1, 20 min budget)

- **Measured at start.** No stop condition: `nvidia-smi` answered twice 5 s apart (1 %, 1884 of 12227 MiB then
  0 %, 1884 MiB); free physical 32.09 GiB; commit limit 71.96 GiB, free 21.28 GiB -> headroom 21.28 GiB; no
  `llama-server` process; lock `logs/manager.pid` 90496 (this cycle); WSL no running distributions; tree clean.
  Held PRs: none; review PRs: none. Ledgers (`plan-status.ps1`): harness-lab pending 0 | done 89 of 89 (dry);
  local-llm-lab pending 4 | running 1 | done 50 of 55 - round `ollama-v0-40-26-declaration-and-tool-call-block`
  claimed 11:14:40 by fleet-round (driver pid 93948 live, one worker); zimage-native blocked 1 of 2 (`port-gaps`
  decide-fate, documented - not a checker defect); diagrams frozen (Q71); every other readable queue pending 0.
- **All 4 pending local-llm-lab rows claimable.** Preflight `-DryRun` -> all four **released** (each gate red at
  base for a named missing evidence/results file). No repair needed, no merge, no checker defect.
- **One fresh row queued in harness-lab** (its queue was dry) from the record: `HARNESS-NEWS-2026-12-29.md`
  section 5 shortlist item 5, arXiv 2612.44815 (263 vs 261 patches under a direct success signal; claim precision
  43.5% -> 54.3% under an independent behavioural check). Row `arxiv-2612-44815-second-check-readback` +
  `tools/gate-2612-44815-readback.py` (kind none, small, 20): readback against PLAN.json `verified_commit` and
  the suite gate, naming one independent behavioural check. Gate red at base (missing evidence file, exit 1);
  check-docs ok (737 md); preflight -> **released**; ledger pending 1 | done 89 of 90.
- **Measured defect while queueing: row ids over ~70 chars break preflight on Windows.** The first id (86 chars)
  made `git worktree add` fail with `Filename too long` on `docs/rows/<id>.json` under
  `C:\Users\kevin\AppData\Local\plan-loop\preflight\plan-preflight-<id>-<32hex>` (99 + len(id) + 89-char note path
  > 260), so preflight answered **unclassified**. Fix: renamed the row to 38 chars (`cfb2166` then the rename
  commit) and re-ran; nothing else changed. Follow-up worth a row: `manager.py add_row` / `plan-state.ts sync`
  refuse an id whose preflight worktree path exceeds 260 chars.
- Nightly: harness-lab and local-llm-lab pass 2026-12-29; iimage sweep FAIL on `gate-installed-binary` (Q78),
  app-driven pass 57.6 s.
- Left for Kevin: Q78, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`, iimage wheel-storm assertions.
- **Checks after last edit:** `python tools/gate-2612-44815-readback.py` at base -> exit 1;
  `bun plan-state.ts sync --prune` -> added 1, pruned the long-id row; `check-docs.py` -> ok (737 md);
  `run-plan.ps1 -Preflight -DryRun` -> released; `plan-status.ps1` -> pending 1 of 90; notes committed and
  pushed to `origin/master`.

## 12:30 (cycle 1 of 1, 20 min budget)

- **Measured at start.** No stop condition: `nvidia-smi` answered twice 5 s apart (0 %, 1924 MiB then
  14 %, 6804 MiB - a round was loading a model); free physical 21.69 GiB; commit limit 71.96 GiB, free
  14.92 GiB -> headroom 14.92 GiB; WSL Stopped; lock `logs/manager.pid` 89184 (this cycle);
  `omp-manager-cycle` Running. Held PRs: none; review PRs: none (`gh pr list --state open` -> `[]` on
  harness-lab, local-llm-lab, iimage, plan-loop).
- **Ledgers (`plan-status.ps1`).** harness-lab pending 0 | done 90 of 90 (dry); local-llm-lab pending 0 |
  running 1 | done 54 of 55 (`the-latest-llamacpp-tag-b13801-is-benchmarked-with-moe-cache-host-mib`
  claimed 12:23:21, driver pid 118048 live; `colibri-v2-5-0-probe` landed 12:22 as `c65b757`);
  zimage-native pending 0 | blocked 1 of 2 (`port-gaps` decide-fate, documented in its RESUME - not a
  checker defect); diagram-bench pending 1 frozen under `noRounds` (Q71). `fleet-round` 12:29 skipped
  while local-llm-lab held the driver pid.
- **No merge, no checker defect, no repair row.** harness-lab's queue was dry -> one fresh row queued.
- **Queued `row-id-path-length-guard`** (`deab4ed`) in harness-lab from the 11:16-11:31 measurement: the
  first arXiv 2612.44815 row id was 92 chars -> preflight worktree path for `docs/rows/<id>.json` was
  273 chars > 260 -> `git worktree add` failed Filename too long -> unclassified; renamed to 38 chars
  (path 165) -> released. Gate `tools/gate-row-id-path.py` drives the checker with both ids; red at base
  (exit 1, tool missing); sync +1; check-docs ok (741 md); preflight -> **released**.
- **Correction in the same cycle (`fc19b14`).** I also queued a key-shape scan row and overwrote
  `tools/gate-key-shape-scan.py`; that subject was already queued 10:40 (`c295b1e`) and landed (evidence
  `docs/evidence/key-shape-scan-2026-12-29.md`, 10:42). Restored the gate to `c295b1e` (exit 0), removed
  the duplicate row, `sync --prune` dropped it from the store. Lesson: check `docs/rows/` and the ledger
  for subject matches before queueing - a row landed between cycles leaves the queue dry while the
  subject is still in the tree; `git status` showing ` M` on a "new" gate means it already exists.
- **Nightly unchanged:** harness-lab pass 3 s, local-llm-lab pass 0.6 s; iimage FAIL
  `gate-installed-binary` (Q78; sweep 1521.9 s), app-driven pass 57.6 s.
- Left for Kevin: Q78, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`, iimage wheel-storm assertions.
- **Checks after last edit:** `python tools/gate-row-id-path.py` -> exit 1 (red at base); restored
  `tools/gate-key-shape-scan.py` -> exit 0; `check-docs.py --root .` -> ok (741 md);
  `plan-state.ts sync --prune` -> added 1, pruned the duplicate; `run-plan.ps1 -Preflight -DryRun` ->
  released; `plan-status.ps1` -> pending 1 | done 90 of 91; notes committed and pushed to
  `origin/master`.

## 18:00 (cycle 1 of 1, 20 min budget)

- **Measured at start.** No stop condition: `nvidia-smi` answered twice 5 s apart (1846 MiB both);
  free physical 30.98 GiB (32,486,712 KB); total virtual 71.95 GiB, free virtual 20.74 GiB -> commit
  headroom 20.74 GiB; no `llama-server` process; WSL Stopped; lock `logs/manager.pid` 20960 (this
  cycle, powershell). Held PRs: none; review PRs: none (`gh pr list --state open` -> `[]` on
  harness-lab, local-llm-lab, iimage, plan-loop, zimage-native, diagram-bench).
- **Ledgers (`plan-status.ps1`).** harness-lab pending 0 | done 91 of 91 (dry; the 12:30
  `row-id-path-length-guard` landed `4720f82`); local-llm-lab pending 1 | running 1 | done 56 of 58
  (`the-laptop-8gb-result-is-folded-into-the-8gb-recommendation` claimed 17:59:51, driver pid 65948
  live since 17:59:59); zimage-native blocked 1 of 2 (`port-gaps` decide-fate, documented - not a
  checker defect); diagram-bench (image-models-20261020) pending 1 frozen (Q71); every other readable
  queue pending 0.
- **Claimability.** `run-plan.ps1 -Preflight -DryRun -Main main` on local-llm-lab ->
  `the-latest-llamacpp-tag-b13810-is-benchmarked-on-the-qwen-pack` **released** (gate FAIL:
  `results/b13810/results.json` missing). Without `-Main main` preflight answers unclassified
  (origin/master absent - local-llm-lab is on main); devloop.json carries `"branch": "main"`.
  No repair row, no merge, no checker defect.
- **Queued two fresh harness-lab rows** from `tools/protocol-check.ps1`'s measured red (exit 1,
  `protocol: 3 failure(s)`, unchanged since 12-17; HARNESS-NEWS-2026-12-29 §7):
  1. `the-protocol-note-gate-passes` + `tools/gate-protocol-notes.py`: `FAIL note without a heading:
     2026-11-30-omp-prompt-loop-and-fleet.txt` (line 2 is `=` x 73, a setext heading the `^#` test
     rejects) and `FAIL notes/INDEX.md is missing - run tools/notes-index.ps1` (the tool has never
     existed: `git log --all -- tools/notes-index.ps1` empty; 119 files in notes/). Row writes the
     tool, generates INDEX.md, accepts setext without accepting a no-heading note.
  2. `the-spec-baseline-accounts-for-its-findings` + `tools/gate-spec-baseline.py`: `FAIL spec check:
     18 error(s) not in spec-baseline.txt (61 checked)` plus 2 stale entries. All 18 are in vendored
     pinned packs (16 anthropic-skills 683bc88e, 1 agent-skills 1401c8b8, 1 superpowers); row adds a
     dated reason per line and deletes the 2 stale ones.
  Both gates measured red at base (exit 1: 3 of 4 checks; 3 of 10 checks); commit `8fe0d07` pushed;
  sync added 2 (pending 2 of 93); check-docs ok (745 md); preflight after commit -> both **released**.
  Verified `git ls-remote origin master` == `8fe0d07`.
- Nightly: harness-lab pass 3 s, local-llm-lab pass 0.6 s; iimage FAIL `gate-installed-binary`
  (Q78), app-driven pass 57.6 s. No fresh PR, nothing left uncommitted.
- Left for Kevin: Q78, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`, iimage wheel-storm
  assertions.

## 18:30 (cycle 1 of 1, 20 min budget)

- **No stop condition.** `nvidia-smi` answered twice 5 s apart (0 % / 1980 MiB, 2 % / 1980 MiB); free
  physical 30.89 GiB; total virtual 71.95 GiB, free virtual 20.43 GiB -> commit headroom above 4 GiB;
  no `llama-server` process; WSL Stopped; lock `logs/manager.pid` 93784 (this cycle). Held PRs: none;
  review PRs: none.
- **Ledgers (`plan-status.ps1`).** harness-lab pending 1 | done 92 of 93 at start (`the-protocol-note-gate-passes`
  landed `1a893e7` at 18:21; head `the-spec-baseline-accounts-for-its-findings`); local-llm-lab
  pending 0 | running 1 | done 57 of 58 (`the-latest-llamacpp-tag-b13810-is-benchmarked-on-the-qwen-pack`
  claimed 17:59:51, driver 65948, left alone - rounds.ps1 owns it); zimage-native blocked 1 of 2
  (`port-gaps` decide-fate, documented - not a checker defect); iimage pending 0 | done 237 of 237;
  diagram-bench frozen (Q71). Every other readable queue pending 0.
- **Claimability.** `run-plan.ps1 -Repo harness-lab -Preflight -DryRun` ->
  `the-spec-baseline-accounts-for-its-findings` **released** (gate FAIL: 18 new spec errors not in
  baseline). No repair row needed, no merge, no checker defect.
- **Queued 1 fresh harness-lab row** from HARNESS-NEWS-2026-12-29 §7's measured line "the arms that
  Pass on absence remain at lines 30, 57, 115", reproduced 18:34: `tools/protocol-check.ps1 -Repo
  <temp dir with an empty tools\ folder> -Json` printed `{"ok":true,"checks":3,"failures":[]}` exit 0
  - `no notes/ directory in this repo`, `no spec checker in this repo`, `no dashboard in this repo`
  all Pass when absent, so a wrong -Repo path reads as a clean repo (README rule 7 shape).
  Row `protocol-check-refuses-an-absent-arm` + `tools/gate-protocol-absent-arms.py`: the arms Fail
  naming the missing path, and a minimal complete fixture (headed note + INDEX.md, a stub spec
  checker that parses JSON and refuses its known-bad fixture silently - stderr under
  `ErrorActionPreference Stop` crashed the script mid-probe, measured) must still exit 0. Gate red
  at base: 4 of 9 failed; complete fixture and check-docs green. Commit `d03678a` pushed
  (`git ls-remote origin master` == `d03678a`); `plan-state.ts sync` added 1 -> pending 2 of 94;
  PLAN.json regenerated; preflight after commit -> both pending rows **released**, next is the new row.
- Nightly: harness-lab pass 3 s, local-llm-lab pass 0.6 s; iimage FAIL `gate-installed-binary`
  (Q78) + app-driven pass 57.6 s.
- Left for Kevin: Q78, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`, iimage wheel-storm
  assertions. Nothing merged, nothing blocked changed.

## 19:00 (cycle 1 of 1, 20 min budget)

- **No stop condition.** `nvidia-smi` answered twice 5 s apart (0 % / 1841 MiB, 12 % / 1841 MiB of 12227);
  free physical 33.63 GiB; total virtual 71.96 GiB, free virtual 20.17 GiB -> commit headroom 20.17 GiB;
  no `llama-server` process; WSL no running distributions; lock `logs/manager.pid` 11892 (this cycle);
  tree clean. Held PRs: none; review PRs: none (`gh pr list --state open` -> `[]` on harness-lab,
  local-llm-lab, iimage, plan-loop).
- **Ledgers (`plan-status.ps1`).** harness-lab pending 1 | running 1 | done 93 of 95 at start - round
  `the-protocol-gates-use-a-complete-fixture` claimed 18:59:45 by fleet-round (driver pid 42848 live,
  untouched); head pending `the-spec-baseline-accounts-for-its-findings`. local-llm-lab pending 0 |
  done 58 of 58 (dry). iimage pending 0 | done 237 of 237 (dry). zimage-native (C:\Users\kevin\zimage\
  zimage-native) blocked 1 of 2 (`port-gaps` decide-fate, documented - not a checker defect).
  diagram-bench pending 1 frozen (Q71).
- **Claimability.** `run-plan.ps1 -Repo harness-lab -Preflight -DryRun` -> both pending rows **released**:
  `the-spec-baseline-accounts-for-its-findings` (gate FAIL: 18 new spec errors not in baseline) and the
  new row below (gate exit 1). No repair row, no merge, no checker defect.
- **Queued 1 fresh row** in harness-lab from HARNESS-NEWS-2026-12-29 section 7 ("`passed = acc_rc == 0`
  :2148 still ignores a timeout"): `harness-compare-records-a-timed-out-session-as-a-timeout` + gate
  `tools/gate-harness-compare-timeout.py`, commit `7809291` pushed (`git ls-remote origin master` ==
  `7809291`). Measured at base 19:10: `run_argv` sets `timed_out` and rc=-1 and appends
  `[harness-compare] timed out after N s` (:371-372), but `run_matrix` writes `harness_rc` only into the
  transcript (:2113) and scores `passed = acc_rc == 0` (:2150), recording `first_run`/`assisted` and a
  sidecar attempt outcome `passed` - a session killed at its budget whose partial edits pass acceptance
  is indistinguishable from one that finished in time (record: 12-22 'a timeout-scoring bug rewrote five
  harness rankings'; 12-23 'a timeout-counted-as-pass bug recurred in a second scoring path'). Row
  acceptance names `harness-compare.py --selftest-timeout` (two arms: apply-then-hang -> recorded as
  timeout, 0 to first_run/assisted, sidecar `timed_out` true, outcome not passed; within-budget ->
  first_run/passed with `timed_out` false; prints `timed_out` and `within-budget`). Gate red at base:
  exit 1, 4 failures (`--selftest-timeout` exits 2 unrecognized, 2 tokens absent, evidence missing);
  `check-docs.py --root .` ok (753 md); `plan-state.ts sync` added 1 -> pending 2 of 96; PLAN.json
  regenerated (`plan-status.ps1 -Regenerate`); preflight after commit -> both pending rows **released**.
- Nightly: harness-lab pass 3 s, local-llm-lab pass 0.6 s; iimage FAIL `gate-installed-binary` (Q78),
  app-driven pass 57.6 s. No new nightly failure.
- Left for Kevin: Q78, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`, iimage wheel-storm assertions.
- **Checks after last edit:** `python tools/gate-harness-compare-timeout.py` -> exit 1 (red at base);
  `python tools/check-docs.py --root .` -> ok (753 md); `bun plan-state.ts sync` -> added 1 | pruned [];
  `plan-status.ps1 -Regenerate` -> view rewritten; `run-plan.ps1 -Preflight -DryRun` -> 2 released;
  `plan-status.ps1` -> pending 2 | running 1 | done 93 of 96; notes committed and pushed.

## 19:45 (cycle 1 of 1, 20 min budget)

- **No stop condition.** `nvidia-smi` answered twice 5 s apart (0 % / 1853 MiB both); free physical
  34.03 GiB (35,678,356 KB); total virtual 71.95 GiB (75,451,132 KB), free virtual 21.19 GiB
  (22,220,068 KB) -> commit headroom 21.19 GiB; no `llama-server` process; WSL no running
  distributions; lock `logs/manager.pid` 81960 (this cycle); tree clean. Held PRs: none; review
  PRs: none (`gh pr list --state open` -> `[]` on harness-lab, local-llm-lab, iimage, plan-loop).
- **Ledgers (`plan-status.ps1`).** harness-lab pending 0 | running 0 | done 96 of 96 (dry;
  `the-spec-baseline-accounts-for-its-findings` landed `997c173`); local-llm-lab pending 0 |
  done 58 of 58 (dry); iimage pending 0 | done 237 of 237 (dry); zimage-native blocked 1 of 2
  (`port-gaps` decide-fate, documented - not a checker defect); diagram-bench pending 1 frozen
  (`noRounds` `C:\Users\kevin\ai_bench`, Q71). Fleet dry, nothing claimable, no repair row,
  no merge, no checker defect.
- **Fresh row 1** `the-notes-index-stays-fresh-when-a-note-lands` + `tools/gate-notes-index-fresh.py`:
  notes/INDEX.md lists 120 of 124 notes; the four landed worker notes from today are missing and
  `tools/protocol-check.ps1 -Repo .` exits 1 `FAIL notes/INDEX.md is stale (4 missing)`;
  `tools/check-docs.py` has no index arm, so a row adding a note lands green with the protocol
  gate red. Row regenerates the index and makes check-docs fail a stale index (naming b.txt),
  passing a fresh fixture.
- **Fresh row 2** `harness-compare-bugs-left-column` + `tools/gate-harness-compare-bugs-left.py`:
  `tools/harness-compare.py` has no `bugs_left`/`reported_vs_verified` column (HARNESS-NEWS-2026-12-29
  section 7; shortlist item 2 gstack-evals #684: 23 self-reported bugs unchecked). Row adds
  `--selftest-bugs-left` over two stub arms (3 reported/1 verified -> bugs_left=1; 2 reported/0
  verified -> bugs_left=0) plus an evidence file.
- Both gates measured red at base (exit 1; 3 and 16 FAIL lines); `check-docs.py --root .` ok
  (760 md); commit `4b12985` pushed (`git ls-remote origin master` == `4b12985`); `plan-state.ts
  sync` added 2 -> pending 2 of 98; PLAN.json regenerated; preflight -> both **released**, next
  is `harness-compare-bugs-left-column`.
- Nightly: harness-lab pass 3 s, local-llm-lab pass 0.6 s; iimage FAIL `gate-installed-binary`
  (Q78), app-driven pass 57.6 s. No new nightly failure.
- Left for Kevin: Q78, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`, iimage wheel-storm
  assertions.

## 20:15 (cycle 1 of 1, 20 min budget)

- **No stop condition.** `nvidia-smi` answered twice 5 s apart (0 % / 1896 MiB, 3 % / 1896 MiB of 12227);
  free physical 34,942,688 KB -> 33.32 GiB; total virtual 75,451,132 KB, free virtual 20,799,220 KB
  -> commit headroom 19.84 GiB; no `llama-server` process; WSL no running distributions; lock
  `logs/manager.pid` 89004 (this cycle's manager-loop); tree clean. Held PRs: none; review PRs: none
  (`gh pr list --state open` -> `[]` on harness-lab, local-llm-lab, iimage, plan-loop).
- **Ledgers (`plan-status.ps1`).** harness-lab pending 0 | running 1 | done 97 of 98 at start - round
  `the-notes-index-stays-fresh-when-a-note-lands` claimed 20:14:54 by fleet-round (driver pid 77652 live,
  untouched); local-llm-lab pending 0 | done 58 of 58 (dry); iimage pending 0 | done 237 of 237 (dry);
  zimage-native blocked 1 of 2 (`port-gaps`, decide-fate documented 12-14, work handed to iimage - not a
  checker defect); diagram-bench pending 1 frozen (noRounds, Q71).
- **Claimability.** Nothing pending outside the live round and the frozen diagram-bench row; no repair
  row, no merge, no checker defect.
- **Queued 1 fresh row** in harness-lab from HARNESS-NEWS-2026-12-29 section 7
  ("`tools/harness-compare.py`: no `cached_input_tokens`, `served_model` column"):
  `harness-compare-records-the-served-model` + `tools/gate-harness-compare-served-model.py`, commit
  `62f6ce7` pushed (`git ls-remote origin master` == `62f6ce7`). At base `harness-compare.py
  --selftest-served-model` exits 2 (unrecognized argument), no `served_model`/`requested_model`/
  `model_fallback`/`cached_input_tokens` in the source, evidence file missing; config
  `retry.fallbackChains` degrades slow/default/vision-exp to deepseek-flash, so a recorded arm can have
  been served by a different model than it names (also inspect_ai #7582 cached prompt tokens). Row adds
  `--selftest-served-model` over two stub arms (A: requested stub-requested served stub-requested
  `model_fallback=false`; B: transcript names stub-fallback `model_fallback=true`; both print
  `cached_input_tokens`). Gate red at base: exit 1, 13 FAIL lines; `check-docs.py --root .` ok (764 md);
  `gate-row-id-path.py` ok (9/9); `plan-state.ts sync` added 1 -> pending 1 of 99; PLAN.json regenerated;
  preflight -> **released** (next is the new row).
- Nightly: not re-read this cycle (no new failure change known from 19:45; iimage `gate-installed-binary`
  remains Q78).
- Left for Kevin: Q78, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`, iimage wheel-storm assertions.
- **Checks after last edit:** `python tools/gate-harness-compare-served-model.py` -> exit 1 (red at base);
  `python tools/check-docs.py --root .` -> ok (764 md); `python tools/gate-row-id-path.py` -> 9/9;
  `plan-state.ts sync` -> added 1; `plan-status.ps1 -Regenerate` -> view rewritten;
  `run-plan.ps1 -Preflight -DryRun` -> 1 released; `plan-status.ps1` -> pending 1 | running 1 | done 97
  of 99; notes committed and pushed.

## 20:45 (cycle 1 of 1, 20 min budget)

- **No stop condition.** `nvidia-smi` answered twice 5 s apart (8 % / 1897 MiB, 0 % / 1897 MiB of 12227);
  free physical 34,810,696 KB -> 33.20 GiB; total virtual 75,451,132 KB, free virtual 20,684,880 KB
  -> commit headroom 19.73 GiB; no `llama-server` process (only the two idle `ollama` tray processes);
  WSL no running distributions; lock `logs/manager.pid` 21440 (this cycle); held PRs none; review PRs
  none (`gh pr list --state open` -> `[]` on harness-lab, local-llm-lab, iimage, plan-loop).
- **Ledgers (`plan-status.ps1`).** harness-lab running 1 | done 98 of 99 at start -
  `harness-compare-records-the-served-model` claimed 20:29:45 by fleet-round (driver pid 82700 live,
  worktree `harness-compare-records-the-served-model`, untouched); local-llm-lab done 58 of 58;
  iimage done 237 of 237; zimage-native blocked 1 of 2 (`port-gaps` decide-fate, documented - not a
  checker defect); diagram-bench pending 1 frozen (`noRounds`, Q71). No repair row, no merge, no
  checker defect, no fresh row (a round is live and the queues are otherwise dry).
- **Found: the claim bookkeeping turns the trunk red.** The driver's `plan: bookkeeping (claim and turn
  note)` commit (`3a52f54`, 20:29:45) adds `notes/2026-12-29-harness-compare-records-the-served-model-worker.txt`
  without regenerating `notes/INDEX.md`, so on the trunk `python tools/check-docs.py --root .` exits 1
  (`FAIL notes/INDEX.md is stale (1 note file(s) missing: ...-worker.txt)`) and
  `tools/protocol-check.ps1 -Repo . -Json` exits 1 with the same failure. This started with the
  notes-index arm that landed at 20:2x (`6d81b32`); the running worktree is green because its worker
  regenerated the index there (`c85b500`), so the round's gate is not affected - the defect is that
  between a claim and the round's landing, every harness-lab round leaves the trunk red to two gates.
  **Not a checker defect I may fix here:** the fix is in plan-loop's bookkeeping (`run-plan.ps1` ~:2389
  should run the repo's own `tools/notes-index.ps1` when present before committing the note), and
  plan-loop has no rows store (`plan-loop/docs/rows` absent), so no row can carry it; run-plan.ps1 is
  also the live driver's own script. **Action taken:** regenerated `notes/INDEX.md` on the trunk with
  `tools/notes-index.ps1 -Repo .` (127 notes) and committed it - check-docs exit 0, protocol-check
  `{"ok":true,"checks":5,"failures":[]}` exit 0 again; left steering via `tools/manager.py --say`
  naming the defect for the next cycle/Kevin.
- **Notible/record:** HARNESS-NEWS-2026-12-29 section 7's remaining unqueued item (harness-compare has no
  `judge_approved_wrong`/`regressions_introduced`/`held_out` columns) left unqueued - the row slot is
  better spent after the live round lands; nothing else in the fleet's record was claimable.
- Nightly: harness-lab pass 3 s, local-llm-lab pass 0.6 s; iimage FAIL `gate-installed-binary` (Q78),
  app-driven pass 57.6 s. No new nightly failure.
- Left for Kevin: the plan-loop bookkeeping note-index defect (above), Q78, Q76/Q77, Q71, Q73, Q74,
  zimage-native `port-gaps`, iimage wheel-storm assertions.
- **Checks after last edit:** `powershell -NoProfile -File tools/notes-index.ps1 -Repo .` -> wrote 127
  notes; `python tools/check-docs.py --root .` -> ok (767 md) exit 0;
  `tools/protocol-check.ps1 -Repo . -Json` -> ok true, 0 failures, exit 0; notes committed and pushed.
