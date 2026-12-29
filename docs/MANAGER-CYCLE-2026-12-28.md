# Manager cycle - 2026-12-28

## 08:30 (cycle 1 of 1, 20 min budget)

- **Measured at start.** Held PR: iimage **#38** `move-confirm-responsive-names-the-drawn-move-verb` (head `e1bc30ec`,
  needs-human) OPEN, **CONFLICTING / DIRTY** (base `76863bd`, updated 2026-12-20 11:40 UTC), body `Gate result: exit 0 -
  cargo test -- --test-threads=1` and `Acceptance result: exit 0 - powershell -NoProfile -File
  scripts/move-confirm-responsive.ps1`, version `0.241.1 -> 0.241.2` (fix), files Cargo.toml, Cargo.lock, README.md,
  docs/evidence/..., notes/..., scripts/move-confirm-responsive.ps1. Contract: a CONFLICTING PR is not merged and not
  closed - left; Q72 (rebase onto trunk) stands. Review PRs awaiting review (not held): none. Ledgers: iimage pending 0 |
  done 236 | blocked 1 of 237 (`move-confirm-responsive-names-the-drawn-move-verb` - review: PR #38 awaits a merge);
  harness-lab pending 4 | done 70 at start | blocked 0; local-llm-lab pending 3 | done 29 | blocked 0; zimage-native
  blocked 1 of 2 (`port-gaps` decide-fate, handed to iimage per docs/RESUME.md); diagram-bench pending 1 frozen under
  `noRounds` `C:\Users\kevin\ai_bench` (Q71); every other readable queue pending 0. Unreadable: quotes, tek-tube,
  goproverbs, ace-shot-diagrams (no ledger); micro (no repository at `C:/Users/kevin/micro`). Host 33.04 GiB free
  physical, 20.88 GiB commit free; WSL Ubuntu Stopped; `omp-fleet-round`/`omp-nightly-loop` Ready, `omp-manager-cycle`
  Running (this cycle).
- **A round was live in harness-lab when the cycle started; it finished during it.** Driver pid 116780,
  `ledger-records-max-concurrent-agents-supervised`, claimed by fleet-round at 08:24:52 (budget 20 m), worktree
  `plan/ledger-records-max-concurrent-agents-supervised`. The cycle did not touch the tree while it ran. Result:
  **landed 08:31** as merge `0ca6179` (row `done` at `0ca617992`, done 71 of 75); session `exit=1` but the driver's
  gate + check-docs were green and the tree decided `done`. Pending now 4, running 0, blocked 0.
- **Claimability checked (step 3).** `local-llm-lab` head rows, `run-plan.ps1 -Repo C:/Users/kevin/local-llm-lab -Main
  main -Preflight -DryRun` (the branch `rounds.ps1` passes from devloop.json; without `-Main` the driver defaults to
  master and reports all three unclassified "origin/master could not be read" - an invocation artifact, not a defect):
  - `qwen3-8-flash-next-quant-ladder-q2-q3-q4` **released** - gate: FAIL - `results/qwen3.8-quant-ladder-2026-12-28.json`
    is missing
  - `expert-cache-hit-and-ttft-readback` **released** - gate: FAIL - `docs/evidence/expert-cache-hit-and-ttft.md` is
    missing
  - `disk-streamed-moe-rss-and-recall-probe` **released** - gate: FAIL - `results/moe-rss-recall-2026-12-28.json` is
    missing
  All three are red at base with the command existing -> claimable. harness-lab head row
  `harness-settings-output-style-readback`: `tools/gate-harness-settings-readback.py` exists at base and prints
  `gate: FAIL - docs/evidence/harness-settings-output-style-readback.md is missing` -> claimable; remaining pending 4
  are `harness-settings-output-style-readback`, `fleet-control-shows-the-blocking-edge`,
  `harness-compare-reports-interruptions-and-review-time`, `model-state-tile-dashboard-candidates` (all queued
  2026-12-28 08:17 in `5364e2c` from photos-posts 043/051/052, gate scripts alongside). No head row needs a repair
  row.
- **Nightly 2026-12-28 read.** iimage sweep FAIL 2887 s: `gate-press-queue` 247 s exit 1 - `cargo test --
  --test-threads=1` exit 101, **1011 passed / 1 failed:
  `view::decode_thread_tests::a_wheel_storm_on_999_slots_keeps_the_loop_and_keeps_what_it_decoded`** - the same test as
  12-14 and 12-25, now **four consecutive nights** (12-25 267 s, 12-26 261 s, 12-27 244 s, 12-28 247 s) at the 02:30
  sweep when every project sweeps concurrently. app-driven `move-confirm-responsive` FAIL 37 s = PR #38's row at base
  (expected). fc: 12-27 `app-api-e2e` 1 of 48 failed, 12-28 sweep pass 212.8 s (transient, no row). Every other
  readable project passed 2026-12-28 (harness-lab 6 s, local-llm-lab 10.7 s, first-circle 55.4 s, lumen 73.4 s, sim
  156.1 s, strata 88.9 s, model-pack-safety 11.6 s, local-video-models 13.2 s, local-voice-models 11.6 s, tile-lab
  2.9 s, musictag-lab 0.1 s, stopmotion250 8.2 s, rust_lessons 14.7 s, harness-manager-android 22.8 s).
- **Decided: no merge, no checker fix, no repair row, no fresh row queued.** PR #38 stays held (conflicting); the two
  blocked rows are a merge wait and a decide-fate, neither a checker defect; no queue head is unclaimable; the two
  live queues were fed today already (harness-lab `5364e2c` 08:17, local-llm-lab `40d725c` 4 rows today), and the one
  unfiled record candidate - the wheel-storm flake, now 4 consecutive nights - still has no deterministic red-at-base
  acceptance measured (alone 2.04 s / 292 events on 12-25; 24 burner threads 294 events; the 12-14 run recorded 150
  events in 150 turns on the coarse 15.6 ms tick), so a row would bounce. Left as steering instead:
  `iimage/docs/reviews/fleet-ed81f15e.md` (commit `7c361a7`, worker `desk/kevin`, pushed true).
- **Left for Kevin:** Q72 rebase PR #38; Q71 diagram-bench frozen; zimage-native `port-gaps` decide-fate; Q73 android
  0.1.5 provenance; Q74 score routing; the wheel-storm test's wall-clock assertions (`events >= 200`,
  `longest < 100 ms`, `cached >= 40`, src/view.rs:67630) - row candidate with its acceptance gate undecided; the
  harness-lab session `exit=1` on a row the tree landed.
- **Checks after last edit:** `gh pr view 38 --json mergeable,mergeStateStatus` -> OPEN CONFLICTING/DIRTY head
  `e1bc30ec`; `plan-status.ps1` on iimage (pending 0 | done 236 | blocked 1), harness-lab (pending 4 | running 0 | done
  71), local-llm-lab (pending 3), aa/alien-alley (pending 0); `run-plan.ps1 -Main main -Preflight -DryRun` ->
  3 released with named missing files; `python tools/gate-harness-settings-readback.py` -> `gate: FAIL - ... is
  missing`; `python tools/manager.py --say iimage` -> committed `7c361a7`, pushed true.

## Manager cycle 09:00 (Q72 closed: iimage PR #38 merged by Kevin at 16:38Z; row finished)

- **Measured at start.** Held PRs: **none** (iimage `gh pr list --state open` -> `[]`; PR #39 MERGED 2026-12-24T07:15:35Z
  at `6b0e1ae`; PR #38 MERGED 2026-12-28T16:38:33Z at `210b77e4a` by `kevinelong`). Review PRs none. Ledgers:
  iimage pending 0 | done 236 -> **237** | blocked 1 -> **0** of 237 (after `-Finish` below); harness-lab pending 3 |
  running 1 | done 71 | blocked 0 of 75 (round `harness-settings-output-style-readback`, driver pid 115200, claimed
  08:59:20 by fleet-round, worktree `plan/harness-settings-output-style-readback`); local-llm-lab pending 1 | done 31 |
  blocked 0 of 32 (head `disk-streamed-moe-rss-and-recall-probe`); zimage-native blocked 1 of 2 (`port-gaps`
  decide-fate, unchanged); diagram-bench pending 1 frozen under `noRounds`; all other readable queues pending 0;
  unreadable unchanged (quotes, micro, tek-tube, goproverbs, ace-shot-diagrams). Host 31,445,416 KB (~30 GiB) free
  physical; WSL no running distributions; GPU 2,496 MiB used.
- **Recorded a person's merge (contract 5, the write half).** `git fetch origin` on iimage showed `origin/master` at
  `210b77e` (merge of #38). `plan-status.ps1 -Repo C:/Users/kevin/iimage -Main master -Finish
  move-confirm-responsive-names-the-drawn-move-verb` -> "recorded: ... is done at 8ee488f7b, the merge commit
  origin/master holds for pull/38". Ledger now pending 0 | done 237 | blocked 0 of 237; `awaiting review: none`.
  Local iimage master fast-forwarded `7c361a7 -> 210b77e`. Version surfaces on the merged trunk agree: `Cargo.toml`
  `0.241.2`, `Cargo.lock` `0.241.2`, README `Version 0.241.2` (the PR's declared `0.241.1 -> 0.241.2`, patch for a
  fix). **Q72 is answered by this merge** - Kevin rebased and merged PR #38; no open question there any more.
- **Claimability (step 3).** `run-plan.ps1 -Repo C:/Users/kevin/local-llm-lab -Main main -Preflight -DryRun`:
  `disk-streamed-moe-rss-and-recall-probe released - gate: FAIL - results/moe-rss-recall-2026-12-28.json is missing`
  -> claimable. harness-lab was not preflighted while its round was live; its claimed row was released at 08:30 and
  the next two (`model-state-tile-dashboard-candidates`, etc.) were queued 08:17 with their gate scripts. No head row
  is prose; no repair row needed.
- **Decided: no merge, no checker fix, no repair row, no fresh row queued.** The only blocked row left is zimage-native
  `port-gaps` (decide-fate, not a checker defect); both live queues were fed today (harness-lab `5364e2c` 08:17;
  local-llm-lab 4 rows 08:44-08:59, one landed `cd1345f97`, one blocked by D: space); the one unfiled record candidate
  (iimage wheel-storm flake, 4 nights) still has no deterministic red-at-base acceptance - steering already filed
  (`iimage/docs/reviews/fleet-ed81f15e.md`, `7c361a7`).
- **Left for Kevin:** Q71 diagram-bench frozen; zimage-native `port-gaps` decide-fate; Q73 android 0.1.5 provenance;
  Q74 score routing; wheel-storm test wall-clock assertions (row candidate, gate undecided). Q72 closed.
- **Checks after last edit:** `gh pr list --state all --limit 5` on iimage (38 and 39 MERGED); `plan-status.ps1 -Finish`
  output above; iimage `plan-status.ps1` -> pending 0 | done 237 | blocked 0 of 237, `awaiting review: none`;
  `run-plan.ps1 -Preflight -DryRun` on local-llm-lab -> released; harness-lab `plan-status.ps1` -> pending 3 |
  running 1 | done 71 | driver alive pid 115200 (untouched while live).

## Manager cycle 09:30 (local-llm-lab queue went dry: one fresh row queued)

- **Measured at start.** Held PRs: none. Review PRs: none. Ledgers (`plan-status.ps1`): harness-lab pending 1 |
  running 1 | done 73 | blocked 0 of 75 - `model-state-tile-dashboard-candidates` landed 09:22 (`e3f4d45`, done 72
  -> 73) and `fleet-control-shows-the-blocking-edge` was claimed 09:29:52 by fleet-round (driver pid 16172, worktree
  `plan/fleet-control-shows-the-blocking-edge`, budget 60 m; untouched while live); local-llm-lab pending 0 | done 32
  | blocked 0 of 32 at the start - the queue went dry at 09:14 when `disk-streamed-moe-rss-and-recall-probe` landed
  (`1d54629`); iimage pending 0 | done 237 | blocked 0 of 237; zimage-native blocked 1 of 2 (`port-gaps`
  decide-fate, unchanged); diagram-bench pending 1 frozen under `noRounds` `C:\Users\kevin\ai_bench` (Q71); every
  other readable queue pending 0; unreadable unchanged (quotes, micro, tek-tube, goproverbs, ace-shot-diagrams). Host
  34.28 GiB free physical (35,939,300 KB), C: 232.8 GiB, D: 30.6 GiB free; WSL no running distributions.
- **Nightly 2026-12-28** unchanged from the 08:30 read (iimage wheel-storm flake, fourth consecutive night;
  every other readable project pass). No new finding.
- **No merge, no checker fix, no repair row.** No held or review PR; the only blocked row is zimage-native
  `port-gaps` (decide-fate, not a checker defect). Claimability: `run-plan.ps1 -Repo C:/Users/kevin/harness-lab -Main
  master -Preflight -DryRun` -> `harness-compare-reports-interruptions-and-review-time released - gate: FAIL -
  tools/compare-attention-metrics.py is missing` (gate exists at base, red at base) -> claimable; no head row is
  prose.
- **Decided: queue ONE fresh row, in local-llm-lab, because its queue ran dry today.** From that repo's own record
  (`docs/evidence/expert-cache-hit-and-ttft.md`, 2026-12-28: our llama.cpp b13418/b13515 exposes means only, no
  TTFT and no latency percentile, so a p50 needs client-side SSE arrival timestamps; `PROCESS-AND-RECOMMENDATIONS-
  2026-12-28.md` item 8) queued `the-ttft-probe-measures-first-response-latency-and-inter-delta-p50` (origin
  manager, position 29, kind feature, size medium, budget 45) with gate `tools/gate-ttft-probe.py` in commit
  `88547c7`, pushed to `origin/main`. Gate fails at base (`tools/ttft-latency-probe.py is missing`); acceptance
  replays a synthetic JSONL SSE capture (request 0 ms, five deltas 120..160 ms, done 170) expecting `ttft_ms` 120,
  `itl_p50_ms` 10, `tokens` 5 within 1 ms, plus evidence naming the three fields (a live probe is optional, subject
  to the lab memory gates, record blocked if it does not fit; D: 30.6 GiB free). Row id deliberately avoids the
  substring `token`: local-llm-lab `.gitignore` line 5 `*token*` silently ignored the first filename (caught by
  check-docs' stale index).
- **Checks after last edit:** `python tools/gate-ttft-probe.py` at base -> `gate: FAIL - tools/ttft-latency-probe.py
  is missing`, exit 1; `python tools/check-docs.py --root .` -> 33 rows, PLAN.json agrees, ok; `plan-status.ps1
  -Regenerate` rewrote the git-ignored view; `git push` -> `1d54629..88547c7 main -> main`; preflight -> `released -
  gate: FAIL - tools/ttft-latency-probe.py is missing`.
- **Left for Kevin:** Q71 diagram-bench frozen; zimage-native `port-gaps` decide-fate; Q73 android 0.1.5
  provenance; Q74 score routing; iimage wheel-storm wall-clock assertions (`events >= 200`, `longest < 100 ms`,
  `cached >= 40`, src/view.rs:67630 - still no deterministic red-at-base acceptance).

## Manager cycle 10:00 (local-llm-lab dry again: one fresh row queued)

- **Measured at start.** Held PRs: none. Review PRs: none. Ledgers (`plan-status.ps1`): harness-lab pending 0 |
  running 1 | done 74 | blocked 0 of 75 - round `harness-compare-reports-interruptions-and-review-time` claimed by
  fleet-round (driver pid 75884, worktree `plan/harness-compare-reports-interruptions-and-review-time`, live; tree
  untouched while it ran) after `fleet-control-shows-the-blocking-edge` landed (`0379f0c`) and
  `model-state-tile-dashboard-candidates` landed (`e3f4d45`, done 73); local-llm-lab pending 0 | done 33 | blocked 0
  at the start - the queue went dry at ~10:06 when the-ttft-probe row landed (`891b20d`, merge
  `plan/the-ttft-probe-measures-first-response-latency-and-inter-delta-p50`); iimage pending 0 | done 237 | blocked 0
  of 237; zimage-native pending 0 | done 1 | blocked 1 of 2 (`port-gaps` decide-fate, unchanged, only
  `logs/nightly.log` uncommitted); diagram-bench pending 1 frozen under `noRounds` `C:\Users\kevin\ai_bench` (Q71,
  `recent-window-measurement`); all other readable queues pending 0; unreadable unchanged (quotes, micro, tek-tube,
  goproverbs, ace-shot-diagrams). Host 33.8 GiB free physical (35,465,088 KB), 49.6 GiB commit headroom, C: 231.3
  GiB, D: 30.6 GiB free; WSL Ubuntu Stopped; `omp-fleet-round` Running (the live round), `omp-manager-cycle` Running
  (this cycle).
- **Nightly 2026-12-28** unchanged from the 08:30/09:30 reads: iimage sweep FAIL 2887 s, `gate-press-queue` 247 s,
  1011 passed / 1 failed (`view::decode_thread_tests::a_wheel_storm_on_999_slots_keeps_the_loop_and_keeps_what_it_decoded`),
  fourth consecutive night at 02:30; app-driven `move-confirm-responsive` FAIL is the row PR #38 carried (landed);
  every other readable project passed. No new failure.
- **No merge, no checker fix, no repair row.** No held or review PR; the only blocked row is zimage-native
  `port-gaps` (decide-fate, work handed to iimage per docs/RESUME.md - not a checker defect). No pending head row
  in any readable queue needs a repair; harness-lab's live row was not touched.
- **Decided: queue ONE fresh row in local-llm-lab because its queue ran dry again.** From the same 12-28 record
  (`docs/evidence/expert-cache-hit-and-ttft.md`, `PROCESS-AND-RECOMMENDATIONS-2026-12-28.md` item 8): the ttft-probe
  row covered `ttft_ms` and `itl_p50_ms`; the third quantity, the expert-cache hit rate, is still unparsed - llama.cpp
  b13418/b13515 has no gauge in `--metrics` and prints `llama_moe_cache: ubatch <= 8: hits = 31053, misses = 10868
  (0 on the CPU), hit rate = 74.08%, uploaded = 18339.75 MiB` plus `large batches: 56277 experts copied from the
  cache, 31655.81 MiB` only at clean context free. Queued `the-moe-cache-hit-line-is-parsed-from-a-clean-exit`
  (origin manager, position 30, kind feature, size small, budget 30) with gate `tools/gate-moe-cache-hit.py` in
  commit `4975c76`, pushed to `origin/main`. Gate fails at base (`gate: FAIL - tools/moe-cache-hit.py is missing`,
  exit 1); acceptance parses a synthetic clean-exit log to hits 31053, misses 10868, hit_rate_pct 74.08, uploaded_mib
  18339.75, large_batch_experts 56277, large_batch_mib 31655.81, requires a named refusal when the line is absent,
  plus evidence naming the four fields and `python tools/check-docs.py --root .`. A live clean-exit llama-cli run is
  optional and subject to the memory gates; row id avoids `token` (local-llm-lab `.gitignore` `*token*`). Ledger now
  pending 1 | done 33 | blocked 0 of 34; preflight -> `released - gate: FAIL - tools/moe-cache-hit.py is missing`.
- **Left for Kevin:** Q71 diagram-bench frozen; zimage-native `port-gaps` decide-fate; Q73 android 0.1.5 provenance;
  Q74 score routing; iimage wheel-storm wall-clock assertions (row candidate, gate undecided); D: 30.6 GiB free
  blocks the quant ladder (eviction decision is Kevin's).
- **Checks after last edit:** `python tools/gate-moe-cache-hit.py` at base -> `gate: FAIL - tools/moe-cache-hit.py is
  missing`, exit 1; `python tools/check-docs.py --root .` -> 34 rows, PLAN.json agrees, ok; `plan-status.ps1
  -Regenerate` rewrote the git-ignored view; `git push` -> `891b20d..4975c76 main -> main`; `run-plan.ps1 -Main main
  -Preflight -DryRun` -> released with the named missing tool; `plan-status.ps1` on harness-lab, local-llm-lab,
  iimage, zimage-native, image-models-20261020; `gh pr list --state open` -> `[]` on iimage, harness-lab,
  local-llm-lab, zimage-native; driver pid 75884 alive (harness-lab round untouched).

## Manager cycle 10:30 (harness-lab went dry after its round landed: one fresh row queued)

- **Measured at start.** Held PRs: none (`gh pr list --state open` -> `[]` on iimage, harness-lab, local-llm-lab,
  zimage-native). Review PRs: none. Ledgers (`plan-status.ps1`): harness-lab pending 0 | running 0 | done 75 | blocked
  0 of 75 (`harness-compare-reports-interruptions-and-review-time` landed 10:14 at `c45c697f8`, measured 15.07 min);
  local-llm-lab pending 0 | running 1 | done 34 | blocked 0 of 35 - fleet-round (pid 65276) rotated to local-llm-lab
  at 10:29 and claimed `the-moe-cache-hit-line-is-parsed-from-a-clean-exit` (driver pid 53392, live; untouched);
  iimage pending 0 | done 237 | blocked 0 of 237; zimage-native blocked 1 of 2 (`port-gaps` decide-fate, not a
  checker defect); diagram-bench pending 1 frozen under `noRounds` (Q71); every other readable queue pending 0;
  unreadable unchanged (quotes, micro, tek-tube, goproverbs, ace-shot-diagrams). Host 34.3 GiB free physical
  (35,964,464 KB), 23.9 GiB commit headroom (limit 77.26 GB, committed 51.59 GB); C: 231.99 GiB, **D: 3.68 GiB free**;
  WSL Ubuntu Stopped; `omp-fleet-round` and `omp-manager-cycle` Running.
- **Nightly 2026-12-28** unchanged from the 08:30/09:30/10:00 reads: iimage wheel-storm flake, fourth consecutive
  night; every other readable project passed. No new failure.
- **No merge, no checker fix, no repair row.** No held or review PR; the only blocked row is zimage-native
  `port-gaps` (decide-fate).
- **Decided: queue ONE fresh row in harness-lab, whose queue went dry at 10:14.** From the landed row's own evidence
  (`docs/evidence/harness-compare-reports-interruptions-and-review-time.md`, "What this does not prove"): the report
  prints `not captured` for both attention columns because neither field is in the attempt schema. Queued
  `harness-compare-writes-attention-fields-into-attempts` (origin manager, position 82, kind feature, size medium,
  budget 45) with gate `tools/gate-attention-fields.py`, commit `c3ee7d0`, pushed to `origin/master`. Gate fails at
  base (`gate: FAIL - tools/attention-fields.py is missing`, exit 1). The row asks for `tools/attention-fields.py`
  (count approval/check-in prompt lines in an attempt transcript under a stated marker regex, 0 measured for an
  existing transcript, a missing transcript a named refusal; post-hoc review minutes from a hand-recorded sidecar
  keyed `harness/task/session`, an absent key returning JSON null naming the key), wiring both into
  `harness-compare.py`'s attempt records plus `--review-minutes <sidecar.json>`, and an evidence doc stating markers,
  sidecar schema and what stays `not captured`. Ledger now pending 1 | running 0 | done 75 | blocked 0 of 76, next =
  the new row; preflight -> `released - gate: FAIL - tools/attention-fields.py is missing`.
- **D: dropped ~27 GiB in 30 minutes.** 3.68 GiB free (30.6 GiB at 10:00); cause is
  `D:\models\nemochonk-uncensored-gguf\NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ2_XXS.gguf` (26.96 GiB, written
  10:10:08) - not this cycle, not the live round, not a scheduled task. Filed as Q75 in
  `docs/QUESTIONS-2026-12-28.md`; nothing deleted (`D:` eviction is Kevin's call). `D:\models` is now 454.45 GiB; the
  quant ladder stays blocked.
- **Left for Kevin:** Q71 diagram-bench frozen; Q73 android 0.1.5 provenance; Q74 score routing; Q75 D: space and
  the NemoChonk GGUF; zimage-native `port-gaps` decide-fate; iimage wheel-storm wall-clock assertions.
- **Checks after last edit:** `python tools/gate-attention-fields.py` at base -> `gate: FAIL - tools/attention-fields.py
  is missing`, exit 1; `python tools/check-docs.py --root .` -> 671 markdown files, ok, exit 0;
  `git push` -> `c45c697..c3ee7d0 master -> master`; `run-plan.ps1 -Main master -Preflight -DryRun` -> released;
  `plan-status.ps1` on harness-lab (pending 1 | done 75 of 76) and local-llm-lab (running 1); `gh pr list --state
  open` -> `[]`; D: measured with `Get-PSDrive` and the 26.96 GiB file named by mtime.

## Manager cycle 11:00 (both live queues dry after their 10:30/10:45 rows landed: one fresh row queued in each)

- **Measured at start.** Held PRs: none (`gh pr list --state open` -> `[]` on harness-lab, local-llm-lab, iimage,
  zimage-native). Review PRs: none. Ledgers (`plan-status.ps1`): harness-lab pending 0 | running 0 | done 76 | blocked 0
  of 76 (`harness-compare-writes-attention-fields-into-attempts` landed 3fa761d); local-llm-lab pending 0 | running 0 |
  done 35 | blocked 0 of 35 (`the-moe-cache-hit-line-is-parsed-from-a-clean-exit` landed 00566d3; NemoChonk uncensored
  test commit 65e84f2 also in the tree); iimage pending 0 | done 237 | blocked 0 of 237; zimage-native
  (`C:\Users\kevin\zimage\zimage-native`) pending 0 | done 1 | blocked 1 of 2 (`port-gaps` decide-fate, not a checker
  defect); diagram-bench (`C:\Users\kevin\ai_bench\image-models-20261020`) pending 1 frozen under `noRounds` (Q71);
  every other readable queue pending 0; unreadable unchanged. Host 33.99 GiB free physical, 47.51 GiB commit headroom;
  C: 231.8 GiB, D: 3.68 GiB; WSL not started; driver processes none for the two dry repos.
- **Nightly 2026-12-28** unchanged from the 08:30-10:30 reads: iimage wheel-storm flake, fourth consecutive night.
- **No merge, no checker fix, no repair row** (no held/review PR; the only blocked row is the decide-fate one).
- **Decided: queue ONE fresh row in each dry queue from its own landed record (2 of the 1-3 allowed).**
  - harness-lab: `the-model-state-tile-is-a-read-model-with-a-show-rule` (position 83, feature, medium, budget 45) +
    `tools/gate-model-state-tile.py`, commit `4533643` pushed. From
    `docs/evidence/model-state-tile-dashboard-candidates.md` (landed e3f4d45): build `tools/model_state.py` as the
    pure read model over llama-server `/health`, `/props`, `/slots`, `/metrics`, `nvidia-smi` CSV and the
    `llama_moe_cache` line, with the show rule (null + named reason, never 0; recent_requests keeps the last 8), and
    expose `/api/v1/model-state` in `tools/manager.py`. Gate fails at base (`tools/model_state.py is missing`).
  - local-llm-lab: `the-ttft-probe-aggregates-across-requests` (position 36, feature, small, budget 30) +
    `tools/gate-ttft-aggregate.py`, commit `46aa950` pushed. From the landed probe's own Limitations: add
    `--aggregate <file> ...` to `tools/ttft-latency-probe.py` (captures or result JSON -> run_count, runs,
    ttft_ms mean/p50/min/max, itl_p50_ms min/max/p50). Gate fails at base (no `--aggregate` option).
- **Ledgers now:** harness-lab pending 1 | done 76 | blocked 0 of 77; local-llm-lab pending 1 | done 35 | blocked 0 of
  36. Both preflights -> `released - gate: FAIL ...` (runnable, red at base).
- **Left for Kevin:** Q71 diagram-bench frozen; Q73 android 0.1.5 provenance; Q74 score routing; Q75 D: 3.68 GiB free
  and the 26.96 GiB NemoChonk pack; zimage-native `port-gaps` decide-fate; iimage wheel-storm wall-clock assertions;
  the 763B DeepSeek V4.1 Flash 1214 Uncensored (198.8 GiB, no destination) named by the NemoChonk row's leaderboard
  finding.
- **Checks after last edit:** `python tools/gate-model-state-tile.py` at base -> `gate: FAIL - tools/model_state.py is
  missing`, exit 1; `python tools/check-docs.py --root .` -> 675 md, ok; `plan-status.ps1 -Regenerate`; `git push` ->
  `3fa761d..4533643 master`; preflight -> released. local-llm-lab: `python tools/gate-ttft-aggregate.py` at base ->
  `gate: FAIL - tools/ttft-latency-probe.py has no --aggregate option`, exit 1; `check-docs --root .` -> 36 rows,
  PLAN.json agrees, ok; `git push` -> `00566d3..46aa950 main`; preflight -> released.

## Manager cycle 12:00 (local-llm-lab row live; harness-lab dry: one fresh row queued)

- **Measured at start.** Held PRs: none (`gh pr list --state open` -> `[]` on iimage, harness-lab, local-llm-lab,
  zimage-native). Review PRs: none. Ledgers (`plan-status.ps1`): harness-lab pending 0 | running 0 | done 77 | blocked 0
  of 77 (`the-model-state-tile-is-a-read-model-with-a-show-rule` landed 11:36 at `ee833a0`); local-llm-lab pending 0 |
  running 1 | done 36 | blocked 0 of 37 - a new row `deepseek-v4-1-flash-1214-uncensored-iq2-xxs-is-archived` (kind
  none, size long, budget 240; archive-only, 198.85 GiB) was queued by the Plan 1 disk-cleanup session at 11:50 (row +
  `tools/gate-deepseek-archive.py` + `docs/WATCH-LATER-TOPICS-2026-12-28.md` untracked at 12:00, committed `c33fe39`)
  and claimed 12:01:06 by fleet-round (`logs/run-plan.pid`, worker omp pid 10888 started 12:01:10 in
  `local-llm-lab-work\deepseek-v4-1-flash-1214-uncensored-iq2-xxs-is-archived`; live, untouched). Its 11:59:45 attempt
  bounced `rounds=0 ... nothing runnable (done=36, pending=1)` while the row sat uncommitted in a dirty tree - the known
  dirty-tree bounce, resolved when the writer committed, not a checker defect. iimage pending 0 | done 237 | blocked 0 of
  237; zimage-native (`C:\Users\kevin\zimage\zimage-native`) pending 0 | done 1 | blocked 1 of 2 (`port-gaps`
  decide-fate, not a checker defect); diagram-bench (`C:\Users\kevin\ai_bench\image-models-20261020`) pending 1 frozen
  under `noRounds` (Q71); every other readable queue pending 0; unreadable unchanged (quotes, micro, tek-tube,
  goproverbs, ace-shot-diagrams). Host 31.82 GiB free physical, 49.58 GiB commit headroom; C: 120.66 GiB, **D: 236.41
  GiB free**; WSL not running; `omp-fleet-round` Ready (the live round runs outside the tick), `omp-manager-cycle`
  Running (this cycle).
- **Nightly 2026-12-28** unchanged from 08:30-11:00: iimage wheel-storm flake, fourth consecutive night; every other
  readable project passed. No new failure.
- **Q75 answered (not by a cycle).** Plan 1 disk cleanup moved the archive to `C:/Users/kevin/models-archive` (116 GiB;
  local-llm-lab commit `3af0747`, "D: 237 GiB free"); `D:` 236.41 GiB free at 12:01, so the NemoChonk pack and the new
  198.85 GiB DeepSeek archive row fit. Recorded in `docs/QUESTIONS-2026-12-28.md` as Answered and closed here.
- **No merge, no checker fix, no repair row** (local-llm-lab's head row is claimable and running; the only blocked row
  is the decide-fate one).
- **Decided: queue ONE fresh row in harness-lab, which went dry at 11:36.** From the landed tile row's Limit ("the
  nvidia-smi parser already reads utilization/temperature/power but build_tile drops them, and the tile stops at the 7
  headline fields") and the candidates evidence fields 1, 6, 8, 10: queued
  `the-model-state-tile-reports-gpu-queue-and-kv-reuse` (position 84, feature, medium, budget 45) with gate
  `tools/gate-model-state-gpu-queue.py`, commit `03a4600`, pushed to `origin/master`. Gate fails at base (exit 1: 11
  new fields absent from `--from-fixture` and `--selftest`: gpu_name, gpu_utilization_pct, gpu_temperature_c,
  gpu_power_w, requests_processing, requests_deferred, n_busy_slots_per_decode, kv_cache_cached_tokens, model_path,
  build_info, n_ctx). Full fixture expects util 100.0, temp 86.0, power 169.0, requests_processing 1,
  requests_deferred 2, n_busy_slots_per_decode 1, kv_cache_cached_tokens 512, model_path
  `C:/models/qwen/qwen3-30b-a3b-q4_k_m.gguf`, build_info `b13385-451ada1`, n_ctx 8192, decode_tps 45.4 unchanged; bare
  fixture null + reasons naming nvidia-smi/metrics/props; a supplied `requests_processing 0` stays 0. Metric names
  verified in the local llama.cpp b13385 source (`server-task.cpp` `to_metrics`: prompt_tokens_cached_total,
  requests_processing, requests_deferred, n_busy_slots_per_decode; `server-context.cpp` `/props`: model_path,
  build_info). Ledger now pending 1 | running 0 | done 77 | blocked 0 of 78; preflight -> `released - gate: FAIL -
  selftest output does not print gpu_name`.
- **Left for Kevin:** Q71 diagram-bench frozen; Q73 android 0.1.5 provenance; Q74 score routing; zimage-native
  `port-gaps` decide-fate; iimage wheel-storm wall-clock assertions. Q75 closed.
- **Checks after last edit:** `python tools/gate-model-state-gpu-queue.py` at base -> `gate: FAIL` exit 1 with the named
  missing fields; `python tools/check-docs.py --root .` -> 678 md, ok, exit 0; `run-plan.ps1 -Main master -Preflight
  -DryRun` -> released; `plan-status.ps1` on harness-lab (pending 1 | done 77 of 78) and local-llm-lab (running 1,
  untouched); `gh pr list --state open` -> `[]` on four repos; disks via Win32_LogicalDisk (C: 120.66 GiB, D: 236.41
  GiB); `git push` -> `ee833a0..03a4600 master`.

## Manager cycle 12:30 (nothing to do: both fed queues have claimable pending rows; archive row live)

- **Measured at start.** Held PRs: none (`gh pr list` none per the launcher). Review PRs: none. Ledgers
  (`plan-status.ps1`): harness-lab pending 1 | running 0 | done 77 | blocked 0 of 78 - head
  `the-model-state-tile-reports-gpu-queue-and-kv-reuse`, preflight **released** (gate FAIL at base: selftest output
  does not print gpu_name; `tools/gate-model-state-gpu-queue.py` exists); local-llm-lab pending 3 | running 1 | done 36
  | blocked 0 of 40 - `deepseek-v4-1-flash-1214-uncensored-iq2-xxs-is-archived` live since 12:01:06 (driver pid
  24796, worker pid 10888, heartbeat 12:31, elapsed 1793 s of 240 m budget; untouched), and 3 pending rows queued
  12:25 in `8d9ba9a` by the news-scan session (b13759 stage pos 1; b13759 benchmark vs b13418, depends_on stage; b13759
  declaration gate) - all three gates exist and exit 1 at base (`gate-b13759-stage.py` missing
  `C:/Users/kevin/ai_bench/staged-llamacpp-b13759/STAGE.json`; `gate-b13759-results.py` no
  `results/b13759/repack-pair.json`; `gate-llamacpp-b13759.py` missing b13759 in DECLARATION-TEMPLATE) -> claimable,
  no repair row. iimage pending 0 | done 237 | blocked 0; zimage-native blocked 1 of 2 (`port-gaps` decide-fate, not a
  checker defect); diagram-bench pending 1 frozen under `noRounds` (Q71); every other readable queue pending 0. Host
  32.08 GiB free physical, 51.9 GiB commit headroom; C: 119.92 GiB, D: 88.01 GiB at 12:31 and 85.14 GiB at 12:35
  (236.41 GiB at 12:01; the live archive download has written ~148 GiB of 198.85 GiB; ends near 37 GiB free); WSL
  Ubuntu Stopped; `omp-manager-cycle` Running (this cycle), others Ready.
- **Nightly 2026-12-28** unchanged from 08:30-12:00: iimage wheel-storm flake, fourth consecutive night; every other
  readable project passed. No new failure.
- **Decided: no merge, no checker fix, no repair row, no fresh rows.** No held or review PR; no block proven false
  (the only blocked row is the decide-fate one); both live queues' head rows are claimable (runnable command exists
  and fails at base) and both queues were fed within the last half hour (harness-lab 12:00 `03a4600`; local-llm-lab
  12:25 `8d9ba9a`), so there is no dry queue to feed.
- **Observation:** `8d9ba9a` (news-scan session, not this cycle) also appended 20 lines to local-llm-lab `AGENTS.md`
  (b13759 tag, ladder dropped, breaking-news tier 0) and added tier 0 endpoints to `tools/scan-topics.md`; recorded as
  Kevin's queue-priority change, not touched.
- **Left for Kevin:** Q71 diagram-bench frozen; Q73 android 0.1.5 provenance; Q74 score routing; zimage-native
  `port-gaps` decide-fate; iimage wheel-storm wall-clock assertions; the b13759 queue re-prioritization.
- **Checks after last edit:** `python tools/check-docs.py --root .`; `git push` (harness-lab).

## Manager cycle 13:00 (harness-lab tile row live; one fresh row queued for its next slot)

- **Measured at start.** Held PRs: none (`gh pr list` none per the launcher). Review PRs: none. Ledgers
  (`plan-status.ps1`): harness-lab pending 0 | running 1 | done 77 | blocked 0 of 78 - `the-model-state-tile-reports-
  gpu-queue-and-kv-reuse` claimed 12:59:25 by fleet-round (driver pid 73116 published in `logs/run-plan.pid`, worker
  pid 83648, heartbeat 13:02, elapsed 197 s of 45 m budget; live, untouched); local-llm-lab pending 3 | running 0 | done
  37 | blocked 0 of 40 - `the-latest-llamacpp-tag-b13759-is-staged-with-checksum-verified-assets`, `the-b13759-build-
  is-benchmarked-on-the-qwen-pack` and `the-llamacpp-gate-names-b13759-and-its-readbacks` all preflight **released**
  (runnable command exists, gate exits 1 at base: missing STAGE.json, no results/b13759/repack-pair.json, missing
  b13759 in DECLARATION-TEMPLATE.md) -> claimable, no repair row; iimage pending 0 | done 237 | blocked 0; zimage-native
  (`C:\Users\kevin\zimage\zimage-native`) pending 0 | done 1 | blocked 1 of 2 (`port-gaps` decide-fate - work already
  handed to iimage, repo stops per docs/RESUME.md - not a checker defect); diagram-bench (`C:\Users\kevin\ai_bench\image-
  models-20261020`) pending 1 frozen under `noRounds` (Q71); every other readable queue pending 0; unreadable unchanged
  (quotes, micro, tek-tube, goproverbs, ace-shot-diagrams). Host 34.17 GiB free physical, 50.8 GiB commit headroom; C:
  119.8 GiB, D: 37.6 GiB free (the 198.85 GiB DeepSeek archive row landed 12:45 at `71dfdb5`); WSL not checked this
  cycle; `omp-manager-cycle` Running (this cycle).
- **Nightly 2026-12-28** unchanged from 08:30-12:30: iimage wheel-storm flake, fourth consecutive night; every other
  readable project passed.
- **No merge, no checker fix, no repair row** - no held or review PR; the only blocked row is the decide-fate one;
  local-llm-lab's head row is claimable.
- **Decided: queue ONE fresh row in harness-lab** (its tile row is live and it would go pending-0 when that lands) from
  `docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md` section 7 "Phase 3 - Mobile + PWA" (the plan says Phase 3 remains queued
  as rows; none existed for it; Phase 2 landed as `control-panel-phase-2-chat-and-questions`). Queued
  `control-panel-phase-3-mobile-pwa` (position 85, feature, medium, budget 45) with gate `tools/gate-control-phase3.py`
  and row spec `docs/rows/control-panel-phase-3-mobile-pwa.json`, commit `e92bbb9`, pushed to `origin/master`. Gate
  fails at base (exit 1, 11 named items): no `@media (max-width:480px)` block anchoring `#composerCard` position:fixed
  bottom:0 and `#compactSummary` sticky; no `id="switcher"` button or `id="switcherBadge"`; no
  `<link rel="manifest" href="/app/manifest.webmanifest">`; no `navigator.serviceWorker.register('/app/sw.js')`; no
  offline/online listeners; manager.py --selftest prints none of the two expected PASS lines ('the PWA manifest is
  served without a token and names standalone display'; 'the service worker is served without a token and caches the
  app shell'); no `docs/evidence/control-panel-phase-3-mobile-pwa.md`. Acceptance names the runnable command; preflight
  -> `released - gate: FAIL - control_ui.html has no @media (max-width:480px) phone layout`. Ledger after:
  pending 1 | running 1 | blocked 0 of 79.
- **Observation:** rounds.ps1 logged `view-lacks-row - harness-lab ... docs/PLAN.json does not list pending row(s) the
  store holds: the-model-state-tile-reports-gpu-queue-and-kv-reuse` at 12:59:17 - the gitignored generated
  `docs/PLAN.json` view predates the docs/rows split (ends at `the-watch-later-harvest-reports-a-stale-cookie-marker`);
  the store is the record and the fleet plans from it. Left alone.
- **Left for Kevin:** Q71 diagram-bench frozen; Q73 android 0.1.5 provenance; Q74 score routing; zimage-native
  `port-gaps` decide-fate; iimage wheel-storm wall-clock assertions.
- **Checks after last edit:** `python tools/gate-control-phase3.py` at base -> `gate: FAIL` exit 1 with 11 named
  missing items; `python tools/check-docs.py --root .` -> 681 md, ok, exit 0; `python tools/check-claims.py --root .`
  -> 27 claims, ok, exit 0; `run-plan.ps1 -Main master -Preflight -DryRun` -> released; `plan-status.ps1` harness-lab
  (pending 1 | running 1 | done 77 of 79) and local-llm-lab (pending 3 | done 37 of 40); `git push` -> `e92bbb9 master`.

## Manager cycle 14:15 (both live queues dry after the 13:21/14:09 rounds: one fresh row queued in each)

- **Measured at start.** Held PRs: none (`gh pr list --state open` returned `[]` on ten repositories). Review PRs: none.
  Ledgers (`plan-status.ps1`): harness-lab pending 0 | running 0 | done 79 | blocked 0 of 79 (Phase 3 row landed 13:21
  at `601f24448`, tile row landed 13:07 at `8386ba0`); local-llm-lab pending 0 | running 0 | done 40 | blocked 0 of 40
  (b13759 gate row landed 14:09 at `4320210e6`; the three b13759 rows all landed 13:21-14:09); iimage pending 0 |
  running 0 | done 237 | blocked 0; zimage-native pending 0 | done 1 | blocked 1 of 2 (`port-gaps` decide-fate, work
  handed to iimage - not a checker defect); diagram-bench pending 1 frozen under `noRounds` (Q71); every other readable
  queue pending 0; unreadable unchanged. Host 35.89 GiB free physical, 8.5 GiB commit alloc (pagefile in use, commit
  headroom fine); C: 115.06 GiB, D: 37.56 GiB; WSL no running distributions; `omp-manager-cycle` Running (this cycle);
  `omp-fleet-round` last ran the local-llm-lab row at 14:09.
- **Nightly 2026-12-28** unchanged: iimage wheel-storm flake, fourth night; harness-lab and local-llm-lab sweeps pass.
- **No merge, no checker fix, no repair row** - no held or review PR, no blocked row proven false, no dry queue with a
  prose head row.
- **Decided: queue ONE fresh row in each dry queue (2 rows), both from the repos' own record, both committed and
  pushed before this note:**
  - harness-lab `control-panel-phase-4-attention-and-hardening` (position 86, feature, medium, budget 45) + gate
    `tools/gate-control-phase4.py`, commit `1e6abfe` pushed to `origin/master`. From
    `docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md` section 7 Phase 4 (says Phase 4 hardening remains queued as rows;
    Phase 3 landed 13:21 as `601f24448`): deep links (location.hash / hashchange opens the linked room), token rotation
    (`id="rotateToken"` -> POST /api/v1/token/rotate, old token refused), audit view (GET /api/v1/audit, bearer
    required), per-token rate limit answering 429 + Retry-After, and `transition:none` in the prefers-reduced-motion
    block. Three expected `manager.py --selftest` PASS lines named in the row: 'the audit view lists the committed
    manager writes and refuses a bad token'; 'the token rotation endpoint issues a new token and refuses the old one';
    'an excessive request rate is answered 429 with Retry-After'. Gate fails at base (exit 1, 13 named items:
    no location.hash/hashchange, no id="rotateToken", no /api/v1/token/rotate, no /api/v1/audit references in the page
    or the manager, no Retry-After, prefers-reduced-motion block lacks transition:none, none of the three PASS lines,
    no evidence file). Ledger after: pending 1 | done 79 | blocked 0 of 80; preflight **released** - gate: FAIL -
    control_ui.html has no deep link (never reads location.hash or location.search).
  - local-llm-lab `the-latest-llamacpp-tag-b13762-is-staged-with-checksum-verified-assets` (position 36, kind none,
    small, budget 20) + gate `tools/gate-b13762-stage.py`, commit `b3b9fa0` pushed to `origin/main`. The record: live
    GitHub re-check at 22:20Z names release b13762 published 2026-12-28T21:49:10Z, commit
    `5b90097e94a23f164010a16d061eb2eb60646785`, 36 assets (#35686 MiniCPM-o 5.5) - newest tag, b13760 has 0 assets;
    b13759 was the staged tag. llama zip `llama-b13762-bin-win-cuda-13.5-x64.zip` 230,808,991 B sha256
    `bfe7038508203c453f15a1e7b6f75c8c05102462f057679a28d20818f948f406`; cudart zip 426,314,199 B sha256
    `c2bf4cc2...e9cba` (unchanged from b13759). Stage on C: (115 GiB free; D: 37.56 GiB). Gate fails at base (exit 1:
    missing `C:/Users/kevin/ai_bench/staged-llamacpp-b13762/STAGE.json`). `plan-status.ps1 -Regenerate` rewrote the
    gitignored `docs/PLAN.json` view (check-docs: 41 rows agree); ledger after: pending 1 | done 40 | blocked 0 of 41;
    preflight **released** - gate-b13762-stage: FAIL missing STAGE.json.
- **Observation:** local-llm-lab's `bun plan-state.ts sync` added the row to the store but wrote no view; only
  `plan-status.ps1 -Regenerate` refreshed docs/PLAN.json, without which check-docs failed on the stale index. Worth
  knowing for every hand-queued row in a repo whose check-docs validates the view.
- **Left for Kevin:** Q71 diagram-bench frozen; Q73 android 0.1.5 provenance; Q74 score routing; zimage-native
  `port-gaps` decide-fate; iimage wheel-storm wall-clock assertions.
- **Checks after last edit:** `python tools/gate-control-phase4.py` at base -> `gate: FAIL` exit 1 with 13 named
  items; `python tools/gate-b13762-stage.py` at base -> FAIL missing STAGE.json exit 1; `python tools/check-docs.py
  --root .` -> harness-lab 685 md ok exit 0, local-llm-lab 538 md / 41 rows ok exit 0; `run-plan.ps1 -Preflight
  -DryRun` -> **released** in both; `plan-status.ps1` -> harness-lab pending 1 | done 79 of 80, local-llm-lab pending 1
  | done 40 of 41; `git push` -> harness-lab `1e6abfe master`, local-llm-lab `b3b9fa0 main`.

## Manager cycle 14:45 (harness-lab dry after the 14:29 Phase 4 landing: one fresh row queued)

- **Measured at start.** Held PRs: none (`gh pr list --state open` -> `[]` on harness-lab, local-llm-lab, iimage).
  Review PRs: none. Ledgers (`plan-status.ps1`): harness-lab pending 0 | running 0 | done 80 | blocked 0 of 80
  (`control-panel-phase-4-attention-and-hardening` landed 14:29 at `a355e0dcf`); local-llm-lab pending 0 | running 1 |
  done 40 | blocked 0 of 41 (`the-latest-llamacpp-tag-b13762-is-staged-with-checksum-verified-assets` live, driver pid
  84928, untouched); iimage pending 0 | done 237 | blocked 0; zimage-native pending 0 | done 1 | blocked 1 of 2
  (`port-gaps` decide-fate, work handed to iimage - not a checker defect); diagram-bench pending 1 frozen under
  `noRounds` (Q71); every other readable queue pending 0. Host 34.52 GiB free physical, 22.83 GiB commit free;
  C: 113.39 GiB, D: 37.56 GiB; WSL no running distributions; `omp-manager-cycle` Running (this cycle).
- **Nightly 2026-12-28** unchanged: iimage wheel-storm flake, fourth night; harness-lab and local-llm-lab sweep pass.
- **No merge, no checker fix, no repair row** - no held or review PR, the only blocked row is the decide-fate one, and
  local-llm-lab's head row is running (nothing queued for this cycle).
- **Decided: queue ONE fresh row in the dry harness-lab queue** from its own record: the model-state read model
  (`tools/model_state.py`, `/api/v1/model-state`, landed 11:36 and 13:07) has no UI consumer (`tools/control_ui.html`
  names neither the endpoint nor any field; `docs/evidence/model-state-tile-dashboard-candidates.md` says a model tile
  is one more read-model endpoint, not a new page). Queued `control-panel-model-state-tile` (position 87, feature,
  medium, budget 45) + `tools/gate-model-state-tile-ui.py`, commit `1962cc5` pushed to `origin/master`. Gate fails at
  base (exit 1, 15 named items: no `/api/v1/model-state` fetch, no `id="modelTile"`, none of gpu_utilization_pct,
  gpu_temperature_c, gpu_power_w, requests_processing, requests_deferred, n_busy_slots_per_decode,
  kv_cache_cached_tokens, model_path, build_info, n_ctx, no `reasons` show-rule read, no 'not reported' placeholder,
  no evidence file); it also rejects a tile numeric field coerced to 0. After `plan-state.ts sync` and
  `plan-status.ps1 -Regenerate`: ledger pending 1 | done 80 | blocked 0 of 81; preflight **released** - gate: FAIL -
  control_ui.html never fetches /api/v1/model-state.
- **Left for Kevin:** Q71 diagram-bench frozen; Q73 android 0.1.5 provenance; Q74 score routing; zimage-native
  `port-gaps` decide-fate; iimage wheel-storm wall-clock assertions.
- **Checks after last edit:** `python tools/gate-model-state-tile-ui.py` at base -> gate: FAIL exit 1 (15 items);
  `python tools/check-docs.py --root .` -> 688 md ok exit 0; `run-plan.ps1 -Preflight -DryRun` -> released;
  `plan-status.ps1` -> harness-lab pending 1 | done 80 of 81; `git push` -> `1962cc5 master`.

## Manager cycle 15:15 (STOP CONDITION: commit headroom 1.07 GiB from a dead round's llama-server; reported, not proceeded)

- **Measured at start.** Held PRs: none (`gh pr list --state open` -> `[]` on harness-lab, local-llm-lab, iimage,
  zimage-native). Review PRs: none. Ledgers (`plan-status.ps1`): harness-lab pending 1 | running 0 | done 80 | blocked 0
  of 81 (head `control-panel-model-state-tile` preflight **released** at 14:45, claimable); local-llm-lab pending 1 |
  running 0 | done 41 | blocked 1 of 43 (head `qwen4-35b-a3b-iq2-xxs-quality-battery` preflight **released** 15:16 -
  `results/qwen4-35b-a3b-iq2-xxs-quality-2026-12-29.json` missing; blocked `nemochonk-nano-95b-a7b-uncensored-iq2-xxs-
  quality-battery` - "the session recorded a result but committed nothing"); iimage pending 0 | done 237 | blocked 0;
  zimage-native pending 0 | done 1 | blocked 1 of 2 (`port-gaps` decide-fate, unchanged); diagram-bench frozen (Q71);
  every other readable queue pending 0. Host: free physical 12.21 GiB; **commit headroom 1.07 GiB** (Get-Counter: limit
  79.16 GiB, committed 78.09 GiB); `nvidia-smi` answered twice 5 s apart (0 %, 6603 then 6591 of 12227 MiB - not
  wedged); WSL not checked; tasks `omp-fleet-round`/`omp-nightly-loop` Ready, `omp-manager-cycle` Running (this cycle).
- **Blocked row `nemochonk-nano-95b-a7b-uncensored-iq2-xxs-quality-battery` is NOT a checker defect.** Round ran
  14:56:54-15:12:04 (905.4 s of its 90 min budget); the driver ended the session after 5 quiet minutes ("the tree is
  clean and neither it nor the transcript (3 file(s)) has been written for 301 s"). The kept work tree is clean (32 MB,
  `git status --porcelain` empty). Its outputs are outside the tree at
  `C:/Users/kevin/ai_bench/nemochonk-quality-20261229/` (battery-base.log, quality-base.json 15:04, server-base2.log 0 B
  15:07). The acceptance names `python tools/gate-nemochonk-quality.py`, which exists and fails at base for the missing
  `results/` file. Left blocked.
- **STOP CONDITION - report, do not proceed.** Commit headroom 1.07 GiB is under the 4 GiB threshold. Cause: a
  `llama-server.exe` pid 118896 (started 15:07:00) answering 200 on `http://127.0.0.1:8080/health`, serving
  `D:/models/nemochonk-gguf/NemoChonk-Nano-95B-A7B-Preview-UD-IQ2_XXS.gguf` - the dead round's own restarted base
  server, running as omp service `llama-quality-base2` under `~/.omp/run/daemon/services/dda0f27e5aefe042/` behind the
  shell worker `omp.exe` pid 19824; its owning worker session ended 15:12. Working set 7.56 GB, private 27.34 GB.
  `fleet-round.log` 15:14:15 and 15:14:44 skipped: "commit headroom 2.01 GiB is under the 8 GiB gate; a model server is
  resident: llama-server(118896)". **Nothing killed** (not this cycle's process; `o2ctl services list` shows only this
  session's services). Every fleet round is refused while it lives, so the fleet is stalled until it is stopped. Filed
  **Q76**.
- No merge, no checker fix, no repair row, no fresh rows (stop condition; both live queues already have claimable head
  rows anyway). Nightly unchanged (iimage wheel-storm flake, 4th night).
- Left for Kevin: **Q76** (may the manager stop a model server whose owning session has exited?), Q71, Q73, Q74,
  zimage-native `port-gaps`, iimage wheel-storm wall-clock assertions.
- Field note: the 5-quiet-minute watchdog ended a session whose own llama-server service was still starting
  (server-base2.log 0 B after 5 min); a battery row that waits on a service readiness check crosses that rule.
- **Checks after last edit:** `python tools/check-docs.py --root .` -> 689 md ok exit 0; `git status --porcelain` clean
  before the notes; notes committed and pushed to `origin/master`.

## Manager cycle 23:00 (STOP CONDITION: commit headroom 0.94 GiB from the live round's own llama-server; reported, not proceeded)

- **Measured at start.** Held PRs: none (`gh pr list --state open` -> `[]` on harness-lab, local-llm-lab, iimage,
  zimage-native, plan-loop). Review PRs: none. Ledgers (`plan-status.ps1`): harness-lab pending 0 | running 0 | done 81
  | blocked 0 of 81 (dry; `control-panel-model-state-tile` landed at `fe98716`); local-llm-lab pending 1 | running 1 |
  done 41 | blocked 0 of 43 (`nemochonk-nano-95b-a7b-uncensored-iq2-xxs-quality-battery` re-claimed 22:48:50, driver pid
  19932, worker pid 42592, heartbeat alive, elapsed 708 s of 300 m budget - live, untouched; `qwen4-35b-a3b-iq2-xxs-
  quality-battery` pending behind it); iimage pending 0 | done 237; zimage-native blocked 1 of 2 (`port-gaps`
  decide-fate, not a checker defect); diagram-bench pending 1 frozen under `noRounds` (Q71); every other readable queue
  pending 0. Host: free physical 9.35 GiB; **commit headroom 0.94 GiB** (limit 80.98 GiB); C:/D: not re-measured this
  cycle; WSL no running distributions; `omp-manager-cycle` Running (this cycle), `omp-fleet-round` Ready
  (`fleet-round.log` 22:59:13 and 22:59:58 skipped: "a round already holds the driver pid local-llm-lab(19932)").
- **STOP CONDITION - report, do not proceed.** Commit headroom 0.94 GiB is under the 4 GiB threshold. Cause this time is
  the LIVE round's own model: `llama-server` pid 119900, started 22:58:25, 30.65 GB private / 24.53 GB working set,
  `staged-llamacpp-b13762\bin\llama-server.exe` serving `D:/models/nemochonk-uncensored-gguf/NemoChonk-Nano-95B-A7B-
  Preview-Uncensored-IQ2_XXS.gguf` port 8080. The dead round's 15:07 server (pid 118896, Q76) is gone. Nothing killed:
  this is the round's intended resident model while a row runs, and the fleet-round gate refuses all rounds regardless
  while a round is live. Addendum appended to Q76.
- No merge, no checker fix, no repair row, no fresh rows (stop condition; harness-lab is dry and local-llm-lab has a
  claimable pending row behind the live one). Nightly unchanged (iimage wheel-storm flake, 4th night).
- Left for Kevin: Q76 addendum (live round's model is the headroom holder), Q71, Q73, Q74, zimage-native `port-gaps`,
  iimage wheel-storm wall-clock assertions.
- **Checks after last edit:** `python tools/check-docs.py --root .` -> ok exit 0; notes committed and pushed to
  `origin/master`.

## Manager cycle 23:30 (no stop condition; both live queues dry; one fresh row queued in each)

- **Measured at start.** Stop conditions clear: `nvidia-smi` answered twice 5 s apart (0 %, 1897 MiB then 11 %, 1897 MiB
  of 12227 MiB - not wedged); free physical **34.68 GiB**; commit headroom **23.56 GiB** (limit 71.96 GiB); no
  `llama-server.exe` process (22:58 server gone); C: 114 GiB free, D: 38 GiB free; WSL: no running distributions;
  `omp-fleet-round` Ready, `omp-manager-cycle` Running (this cycle). Held PRs: none (`gh pr list --state open` -> `[]` on
  harness-lab, local-llm-lab, iimage, zimage-native, plan-loop). Review PRs: none. Ledgers (`plan-status.ps1`):
  harness-lab pending 0 | running 0 | done 81 | blocked 0 of 81 (dry since `fe98716`); local-llm-lab pending 0 | done 43
  | blocked 0 of 43 (`qwen4-35b-a3b-iq2-xxs-quality-battery` landed `6c0a2fb` at 27/30 thinking off, 30/30 effort low;
  `nemochonk-...-uncensored-iq2-xxs-quality-battery` landed `c51c488`, 15/30 uncensored vs 30/30 base with the gap in
  the uncensored pack's chat template, 27/30 with the base template); iimage pending 0 | done 237 | blocked 0;
  zimage-native pending 0 | done 1 | blocked 1 of 2 (`port-gaps` decide-fate, not a checker defect); diagram-bench
  pending 1 frozen under `noRounds` (Q71); every other readable queue pending 0.
- **Queued one fresh row in each dry queue (2 rows):**
  - harness-lab `the-selftest-survives-a-client-disconnect` (fix, small, 30) + `tools/gate-selftest-disconnect.py`,
    commit `f1ed656` pushed to `master`. From the landed tile row's own evidence
    (`docs/evidence/control-panel-model-state-tile.md`, `fe98716`): the first `python tools/manager.py --selftest` of
    that turn ended with `ConnectionAbortedError: [WinError 10053]` from the in-process HTTP server and the immediate
    re-run exited 0; `_send`, `_send_html` and `_send_raw` call `self.wfile.write(body)` with no catch. Gate fails at
    base: `gate: H._send raised ConnectionAbortedError([Errno 10053] ...) from a disconnecting client`; checks the
    three writers return quietly on a raising wfile, that manager.py names the three exception types, and the
    evidence note names 10053. `plan-state.ts sync` added 1; preflight -> **released** (gate red at base). Ledger
    now pending 1 | done 81 | blocked 0 of 82.
  - local-llm-lab `the-b13762-build-is-benchmarked-on-the-qwen-pack` (kind none, small, 25) +
    `tools/gate-b13762-results.py`, commit `d460b3f` pushed to `main`. Rule: test the latest build, not the backlog.
    b13762 (2026-12-28T21:49:10Z, `5b90097e`) is staged at `ai_bench/staged-llamacpp-b13762` and served both
    2026-12-29 quality batteries but has no repack pair against b13759 (`results/b13759/repack-pair.json`: default
    289.23 pp512 / 36.95 tg128; `--repack 0` 407.93 / 37.33). Gate fails at base (missing repack-pair.json), requires
    both builds, command, model + sha256, pp512/tg128 means and >= 3 repetitions; check-docs ok (44 rows);
    preflight `-Main main` -> **released**. Ledger pending 1 | done 43 | blocked 0 of 44.
- No merge, no checker fix, no repair row. Nightly unchanged (iimage wheel-storm flake, 4th night).
- Left for Kevin: **Q76** (question still open - may the manager stop a model server whose owning session exited? No
  such server is resident now), Q71 diagram-bench frozen, Q73 android 0.1.5 provenance, Q74 score routing,
  zimage-native `port-gaps` decide-fate, iimage wheel-storm wall-clock assertions.
- **Checks after last edit:** `python tools/gate-selftest-disconnect.py` at base -> exit 1 (H._send raised
  ConnectionAbortedError); `python tools/gate-b13762-results.py` at base -> exit 1 (missing repack-pair.json);
  `python tools/check-docs.py --root .` in local-llm-lab -> ok (44 rows); `run-plan.ps1 -Preflight -DryRun` both ->
  released; `plan-status.ps1` -> harness-lab pending 1 of 82, local-llm-lab pending 1 of 44; notes committed and
  pushed to `origin/master`.

## Manager cycle 23:59 (no stop condition; head rows claimable; one fresh row queued in harness-lab)

- **Measured.** `nvidia-smi` twice 5 s apart (0 %, 1923 MiB of 12227 MiB - not wedged); free physical 33.8 GiB; commit
  headroom 22.25 GiB; no `llama-server.exe`; WSL no running distributions. Held PRs: none (`gh pr list --state open`
  -> `[]` on harness-lab, local-llm-lab, iimage, plan-loop). Review PRs: none. Ledgers (`plan-status.ps1`): harness-lab
  pending 0 | running 1 | done 81 | blocked 0 of 82 - round `the-selftest-survives-a-client-disconnect` claimed
  23:59:20 (driver live, heartbeat alive; untouched); local-llm-lab pending 1 | done 43 | blocked 0 of 44 - head
  `the-b13762-build-is-benchmarked-on-the-qwen-pack` preflight **released** (gate FAIL at base: missing
  `results/b13762/repack-pair.json`), claimable; iimage pending 0 | done 237; zimage-native blocked 1 of 2
  (`port-gaps` decide-fate, not a checker defect); diagram-bench pending 1 frozen under `noRounds` (Q71).
- **No merge, no checker fix, no repair row** - no PRs, no false block, both live queues have claimable work.
- **Queued one fresh row in harness-lab** from the plan's own unbuilt list (`docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md`
  lines 344-358, Phase 4: "the tailnet serving instructions ... stay unbuilt"): `the-control-panel-documents-tailnet-serving`
  (kind none, small, 30) + `tools/gate-control-tailnet-doc.py`, commit `c5cc1cd` pushed to `master`. The gate fails at
  base (docs/CONTROL-PANEL-TAILNET.md and its evidence missing) and cross-checks that every mechanic the doc must name
  still exists in `tools/manager.py` (MANAGER_ALLOW_NONLOOPBACK, MANAGER_PUBLIC_BASE, fleetcontrol://pair, --serve/--issue/
  --pair-code/--list/--revoke, SAFE_VERBS, tailscale ip -4). `plan-state.ts sync` added 1; preflight **released**;
  ledger now pending 1 | running 1 | done 81 | blocked 0 of 83.
- **Left for Kevin:** Q76 (question open, no resident server now), Q71, Q73, Q74, zimage-native `port-gaps`, iimage
  wheel-storm wall-clock assertions. Nightly unchanged (iimage wheel-storm flake, 4th night).
- **Checks after last edit:** `python tools/gate-control-tailnet-doc.py` at base -> FAIL exit 1 (both docs missing);
  `python tools/check-docs.py --root .` -> 695 md ok exit 0; `run-plan.ps1 -Preflight -DryRun` -> released;
  `plan-status.ps1` -> pending 1 | running 1 of 83; notes committed and pushed to `origin/master`.
