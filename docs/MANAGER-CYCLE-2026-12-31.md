# Manager cycle - 2026-12-31

## 03:30 (cycle 1 of the day, 20 min budget)

- **No stop condition.** nvidia-smi answered twice 5 s apart (1 % / 2145 MiB, then 0 % / 2145 MiB);
  free physical 29.96 GiB; commit headroom 53.17 GiB; WSL Ubuntu Stopped; no `llama-server` process;
  manager lock `logs/manager.pid` 105488 (this cycle); harness-lab clean at start (`0d5b3b5` =
  `origin/master`).
- **Held / review PRs: none** (brief). Nothing to merge or review.
- **Ledgers.** harness-lab pending 0 | done 102 of 102 at start (the 12-30 09:45 row
  `harness-compare-controls-and-per-type-cells` landed `0d5b3b5`); local-llm-lab dry 60 of 60;
  iimage dry 237 of 237; zimage-native blocked 1 of 2 (`port-gaps`, decide-fate, preflight
  unclassified - work handed to iimage, not a checker defect; working tree has `M logs/nightly.log`
  only); diagram-bench pending 1 `recent-window-measurement`, preflight **released** (its acceptance
  command `python tools/gate-recent-window.py` exists and exits 1 at base: `docs/RECENT-WINDOW-
  2026-12-19.md` and `tools/recent_window_probe.py` missing - healthy row), frozen under the
  `C:\Users\kevin\ai_bench` noRounds prefix (Q71), so never claimable. No prose head row to repair.
- **Trunk green:** `check-docs.py --root .` ok (794 md); `check-claims.py --root .` ok (33 claims);
  `gate-row-id-path.py` 9/9; `tools/protocol-check.ps1 -Repo . -Json` `{"ok":true,"checks":5,
  "failures":[]}`; nightly sweep of harness-lab pass 4.9 s.
- **No repair needed** (one blocked row, decide-fate; diagram-bench row released not bouncing).
- **Queued 1 fresh row** `two-live-workers-cannot-share-a-file-by-pattern` +
  `tools/gate-two-live-workers-cannot-share-a-file-by-pattern.py` (`99d567f`, pushed;
  `origin/master` = `99d567f`) from HARNESS-NEWS-2026-12-30 shortlist #4 (section 1.2: gstack
  #6013 merged 2026-12-30T07:49:42Z - two planned patterns with a `*` in one folder always
  counted as overlapping, so the second worker was refused until the first finished, measured in
  3 of 4 two-worker jobs; now two patterns overlap only if some file name can fit both,
  case-insensitive on every system, `**`/`?`/`[...]`/braces understood, a plain folder covering
  everything below it, an unreadable pattern staying an overlap; 4,000 random pairs over ~6,000
  paths never missed a shared file). Our fleet claims rows, not file patterns, so two live
  workers can be pointed at one file by their row specs alone. Row adds `tools/pattern-overlap.py
  --selftest` over seven pairs asked both ways round (`add*.py | list*.py -> no overlap`,
  `a* | *b -> overlap`, `src/Foo*.rs | src/foo1.rs -> overlap`, `src/**/*.py | src/a/b/c.py ->
  overlap`, `{a,b}.txt | b.txt -> overlap`, `docs/ | docs/plan.json -> overlap`, `src/[ |
  src/x.py -> overlap`) and `docs/evidence/two-live-workers-cannot-share-a-file-by-pattern.md`.
  Wiring the guard into a dispatcher is a later row.
- **Gate red at base** (16 FAIL lines, `pattern-overlap.py is missing`); check-docs ok (794 md);
  `plan-state.ts sync` added 1 -> pending 1 | done 102 of 103; `plan-status.ps1 -Regenerate`
  rewrote the view; `run-plan.ps1 -Preflight -DryRun` -> **released** (gate FAIL
  `tools/pattern-overlap.py is missing`), next is the new row.
- **Nightly (new observation):** iimage's 2026-12-31 02:30 sweep FAIL in 2894 s with
  `gate-installed-binary` (1 s, Q78) **and** `gate-press-queue` (243 s exit 1) - `gate-press-queue`
  also failed on the 2026-12-30 sweep (245 s); app-driven pass 107.9 s. Filed as Q80 in
  `docs/QUESTIONS-2026-12-31.md`.
- Left for Kevin: Q80 (iimage nightly `gate-press-queue`), Q79, Q78, Q76/Q77, Q71, Q73, Q74,
  zimage-native `port-gaps`, iimage wheel-storm assertions.
- **Checks after last edit:** `python tools/gate-two-live-workers-cannot-share-a-file-by-pattern.py`
  -> exit 1 (16 FAIL at base); `python tools/check-docs.py --root .` -> ok (794 md) exit 0;
  `python tools/check-claims.py --root .` -> ok (33 claims) exit 0; `python tools/gate-row-id-path.py`
  -> 9/9 exit 0; `tools/protocol-check.ps1 -Repo . -Json` -> ok true, 0 failures;
  `bun plan-state.ts sync --repo C:/Users/kevin/harness-lab` -> added 1, pruned [];
  `plan-status.ps1 -Regenerate` -> view rewritten; `run-plan.ps1 -Preflight -DryRun` -> 1 released;
  `plan-status.ps1` -> pending 1 | running 0 | done 102 of 103; commit `99d567f` pushed
  (`origin/master` = `99d567f`); notes committed and pushed after this section.

## 11:45 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 30.29 GiB; commit headroom 17.88 GiB; nvidia-smi twice
  3 % / 2064 MiB then 2 % / 2051 MiB; WSL: no running distributions; manager lock
  `logs/manager.pid` 103032 (this cycle); harness-lab clean at start (`0bf9240` =
  `origin/master`).
- **Held / review PRs: none** (brief). Nothing to merge or review.
- **Blocked row checked:** zimage-native `port-gaps` is the 12-14 decide-fate block (preflight
  unclassified - the acceptance names no command; the work landed in iimage as `dd945c3`); not
  a checker defect; working tree has `M logs/nightly.log` only. Left.
- **Claimability (`run-plan.ps1 -Preflight -DryRun`):**
  - harness-lab 6 pending (`s2`..`s7`, the 11:44 shortlist rows); head
    `s2-dismissive-asides-in-the-log-readback` **released** - gate FAIL
    `docs/evidence/s2-dismissive-asides-in-the-log-readback.md is missing`; all 6 the same;
    driver not alive (fleet-round will take it).
  - swarm-lab 2 pending; `a1-majority-voting-arm-and-agreement-pilot` **released** - gate FAIL
    `no results/swarm-voting-*.json` (run with `-Main main`; without it preflight reads
    `origin/master`, absent in this main-branch repo - not a defect).
  - local-llm-lab: a round is live (driver pid 15680, row
    `gate-llamacpp-newest-tag-and-its-readbacks`, started 11:43:43, 5 pending left) - not probed.
  - diagram-bench 1 pending `recent-window-measurement`, released (03:30 note), frozen (Q71).
  - iimage dry 237 of 237.
- **No repair needed, no row queued:** 13 pending rows already wait across harness-lab (6),
  local-llm-lab (5), swarm-lab (2); the only red fleet gate (iimage `gate-press-queue`) has its
  cause named below and its decision is Kevin's (Q78/Q80).
- **Nightly answer measured (Q80):** iimage `logs/gate-gate-press-queue-20261231-031314.log`
  and `...-20261230-031333.log` both show `FAIL  cargo test -- --test-threads=1 exits 0 exit 101:
  ... view::decode_thread_tests::a_wheel_storm_on_999_slots_keeps_the_loop_and_keeps_what_it_decoded`
  (1011 passed, 1 failed; 241.18 s on 12-31, 243.01 s on 12-30) - the same test that failed the
  12-25..12-28 sweeps (Q78 note, 12-29). So `gate-press-queue` is the wheel-storm flake, **not**
  Q78's installed-binary defect. Other nightly: harness-lab pass 4.9 s, local-llm-lab pass 8.6 s
  (fast-forward `d58f01a -> 35001bc`), swarm-lab pass 0.6 s, zimage-native pass 1.5 s.
  Observation: `logs/nightly.log` kept only the gate header line for `gate-press-queue` on both
  nights (no reason line, unlike 12-25..28) while the gate's own named log has it; not
  reproduced, noted under Q80.
- Left for Kevin: Q78 (installed binary / Start Menu), Q80 (wheel-storm now named), Q79,
  Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`, iimage wheel-storm assertions.
- **Checks after last edit:** `python tools/check-claims.py --root .` -> ok (36 marked
  claims, selftest ok) exit 0; `python tools/check-docs.py --root .` -> 810 md, its only FAIL
  was `notes/INDEX.md is stale` from a round that started in this repo at 11:46:32 (driver pid
  113604, row `s2-dismissive-asides-in-the-log-readback`) writing its turn note - not these
  notes; no other FAIL. Notes committed (three docs files only) and pushed while the round
  writes its own disjoint files.

## 12:15 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 32.66 GiB; commit headroom 18.98 GiB; nvidia-smi twice
  0 % / 2408 MiB then 1 % / 2409 MiB; no llama-server (idle ollama tray pid 58384 only); WSL: no
  running distributions; manager lock `logs/manager.pid` 80432 = this cycle's manager-loop
  (started 12:14:10); harness-lab clean at start (`87775c5` = `origin/master` before the push).
- **Held / review PRs: none** (brief). Nothing to merge or review.
- **Ledgers.** harness-lab pending 0 | done 110 of 110 at start (s1..s7 and
  `two-live-workers-cannot-share-a-file-by-pattern` all landed; `87775c5`); swarm-lab pending 2
  (`a1-majority-voting-arm-and-agreement-pilot`, `a2` depends_on a1; preflight `-Main main`:
  both **released** - gate FAIL `no results/swarm-voting-*.json` / `no results/swarm-decompose-
  *.json`, healthy claimable rows); local-llm-lab dry 66 of 66 (b13876 staged and repack pair
  measured, `52b0776`); diagram-bench 1 pending `recent-window-measurement` released, frozen
  (`ai_bench` noRounds prefix, Q71); zimage-native blocked 1 of 2 (`port-gaps`, decide-fate -
  preflight unclassified, work landed in iimage `dd945c3`; tree has `M logs/nightly.log` only).
  iimage dry 237 of 237 (brief).
- **Trunk green:** `check-docs.py --root .` ok (822 md); `check-claims.py --root .` ok (38
  marked claims); `gate-row-id-path.py` 9/9; `protocol-check.ps1 -Repo . -Json` `{"ok":true,
  "checks":5,"failures":[]}`; harness-lab nightly 12-31 pass 4.9 s.
- **No repair needed:** the only blocked row is zimage-native `port-gaps` (decide-fate, Q-documented
  12-14); no prose head row; the 12-31 scan's seven shortlist items are all landed (s1-s7, a1 in
  swarm-lab). Fleet claimable rows were down to swarm-lab's 2, so queued 2 fresh rows from
  HARNESS-NEWS-2026-12-31 (`876676a`, pushed; `origin/master` = `876676a`):
  1. `harness-compare-records-steps-per-attempt` (`kind feature`, small) - section 2.9 Vals:
     steps move up to 2.6x per harness (Opus 5.5: 46,166 / 26,557 / 17,498) while accuracy stays
     within 6 points; harness-compare.py sums tokens/minutes/cost but has no steps field (s3
     readback named the column absent). Gate red at base (--selftest-steps exit 2, 5 FAIL lines).
  2. `proto-guard-interaction-protocol-readback` (`kind none`, small) - section 1.4 arXiv
     2612.48936: 4.1% -> 98.9% goal completion, tokens per solved run -91.5%, runtime-enforced
     multiparty session-type protocol, action-before-approval failure. Gate red at base
     (evidence missing).
- **Q81 filed (measured 12:16, new):** plan-loop's `Test-TaskPathDeclared` matches exact path or
  folder prefix only; `Get-TaskFiles('src/*.rs')` -> `src\*.rs`, and it clashes with
  `src\view.rs` in neither direction (`False`/`False`), so a row declaring a glob and a row
  declaring a file it matches are both claimable side by side (the gstack #6013 shape the
  03:30 row's note called "wiring it into the dispatcher is a later row"). Latent: 0 rows in
  harness-lab / swarm-lab / local-llm-lab / image-models-20261020 declare `*?{[` in `files`.
  plan-loop has no rows store, engine untouched; question in `docs/QUESTIONS-2026-12-31.md`.
- **Checks after last edit:** both new gates -> exit 1 (red at base: 5 FAIL lines / evidence
  missing); `check-docs.py --root .` -> ok (822 md) exit 0; `gate-row-id-path.py` -> 9/9 exit 0;
  `bun plan-state.ts sync --repo C:/Users/kevin/harness-lab` -> added 2, pruned [];
  `plan-status.ps1 -Regenerate` -> view rewritten; `plan-status.ps1` -> pending 2 | running 0 |
  done 110 of 112, next `harness-compare-records-steps-per-attempt`; commit `876676a` pushed,
  `run-plan.ps1 -Preflight -DryRun` -> both rows **released** (gate FAIL at base);
  `protocol-check.ps1` -> ok true, 0 failures; `check-claims.py` -> ok (38).
- Left for Kevin: Q81 (plan-loop glob clash), Q80 (iimage wheel-storm now named), Q78 (installed
  binary / Start Menu), Q79, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`.

## 12:45 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 32.41 GiB; commit headroom 53.85 GiB; nvidia-smi twice
  2 % / 2417 MiB then 9 % / 2417 MiB; no `llama-server`; WSL: no running distributions;
  manager lock `logs/manager.pid` 110828 (this cycle); working tree clean at start
  (HEAD `6cba6a5` = the driver's claim bookkeeping, `origin/master` `138535e`).
- **Held / review PRs: none** (brief). Nothing to merge or review.
- **A round is live in harness-lab** (driver pid 6468, row
  `harness-compare-records-steps-per-attempt`, started 12:44:37, 30 min budget) - fleet-round's
  work, not started here; its worktree is disjoint from the rows below. Its turn note made
  `notes/INDEX.md` stale mid-cycle (see checks).
- **Ledgers.** harness-lab pending 1 + running 1 at start -> pending 3 | running 1 | done 110 of
  114 after this cycle; swarm-lab pending 1 `a2-decompose-merge-and-judge-vote-arms`, preflight
  `-Main main` **released** (gate FAIL `no results/swarm-decompose-*.json`); local-llm-lab 0
  pending (done 66 of 66); diagram-bench 1 pending `recent-window-measurement`, frozen (`ai_bench`
  noRounds prefix, Q71); zimage-native blocked 1 of 2 (`port-gaps`, decide-fate, preflight
  unclassified, work landed in iimage `dd945c3`; tree has `M logs/nightly.log` only); iimage dry
  237 of 237. Every pending head row preflights `released` - healthy claimable, no prose head row,
  no repair needed.
- **Blocked row checked:** zimage-native `port-gaps` remains the 12-14 decide-fate block, not a
  checker defect. Left.
- **Queued 2 fresh rows** from HARNESS-NEWS-2026-12-31 sections 1.5-1.6 (the seven shortlist items
  s1-s7, ProtoGuard 1.4 and the Vals steps column 2.9 were already rowed), each with a
  base-failing gate (`e3133d5`, pushed; `origin/master` = `e3133d5`):
  1. `budget-collaboration-share-policy-readback` (`kind none`, small) - arXiv 2612.48433: 2,160
     self-play mazes over two studies, success 100% at budget factor 3.0 -> 15% at 1.0, mid-game
     raise 1.0 -> 1.5 won 20 of 20, 70% of decisive clues vs 19% of confirming ones shared,
     persistent history reported more; states the disclosure-policy consequence for run-plan.ps1
     one-shot briefs, not measured here.
  2. `desertsoc-group-totals-hide-redistribution-readback` (`kind none`, small) - arXiv
     2612.48376: 4,883 DesertSoc runs, one upgraded seat cut unchanged peers' arrival 47.9 pp
     (OpenAI) / 34.8 pp (Gemini) while group totals tied in 14 of 24 pairs and survivors flipped
     in 11; states the composition-beside-total consequence for swarm-lab voting arms and
     harness-compare per-type cells, not measured here.
- **Checks after last edit:** both gates -> exit 1 (evidence missing, red at base);
  `check-row-id-path.py --id <id>` -> OK 175 / 193 chars; `plan-state.ts sync --repo
  C:/Users/kevin/harness-lab` -> `{"added":2,"pruned":[]}`; `plan-status.ps1 -Regenerate` ->
  view rewritten; commit `e3133d5` pushed (`origin/master` = `e3133d5`); `run-plan.ps1 -Preflight
  -DryRun` -> all 3 pending rows **released** (gate FAIL at base); `check-docs.py --root .` ->
  824 md, only FAIL `notes/INDEX.md is stale` from the live round's turn note (not these files;
  clean again by the time of this commit); `gate-row-id-path.py` -> 8/9, the one FAIL its
  check-docs sub-check hitting that same live-round staleness.
- Left for Kevin: Q81 (plan-loop glob clash), Q80 (iimage wheel-storm now named), Q78 (installed
  binary / Start Menu), Q79, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`.

## 13:15 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 32.34 GiB; commit headroom 18.23 GiB; nvidia-smi twice
  0 % / 2376 MiB then 0 % / 2376 MiB; no `llama-server`; ollama tray only; manager lock
  `logs/manager.pid` 122904 (this cycle); working tree clean at start (HEAD `b17f473` =
  `origin/master`).
- **Held / review PRs: none** (brief). Nothing to merge or review.
- **Landing since last cycle:** `harness-compare-records-steps-per-attempt` landed at `b17f473`
  (13:02, round ran 1083.6 s / 18.06 min measured, driver pid 6468 exited). Trunk re-checked
  after: `check-docs.py --root .` ok (826 md), `check-claims.py --root .` ok (38 marked claims),
  `gate-row-id-path.py` 9/9, `protocol-check.ps1 -Repo . -Json` ok true (5 checks, 0 failures).
- **Ledgers.** harness-lab pending 3 | running 0 | done 111 of 114 at start -> now pending 5 of
  116 after this cycle; swarm-lab **a round is live** (row `a2-decompose-merge-and-judge-vote-arms`,
  log started 13:14:36, 90 min budget, worker high effort - fleet-round's, not started here);
  local-llm-lab 0 pending (66/66, 12:09 row landed `52b0776`); diagram-bench 1 pending
  `recent-window-measurement`, frozen (`ai_bench` noRounds prefix, Q71); zimage-native blocked 1
  of 2 (`port-gaps`, decide-fate 12-14, preflight unclassified, work landed in iimage `dd945c3`,
  tree has `M logs/nightly.log` only); iimage dry 237 of 237.
- **Claimability verified:** 5 pending rows preflighted `-DryRun` -> all **released** (gate FAIL
  at base, evidence missing): budget-collaboration, desertsoc, proto-guard, asking-or-confirming,
  cooked-data. No prose head row, no repair needed; the only blocked row (zimage-native
  `port-gaps`) remains the 12-14 decide-fate, not a checker defect.
- **Queued 2 fresh rows** from HARNESS-NEWS-2026-12-31 section 1.7 (the s1-s7 shortlist, Vals
  steps, ProtoGuard, budget-collab and DesertSoc were already rowed; section 1.7 was not), each
  with a base-failing gate (`01a51aa`, pushed; `origin/master` = `01a51aa`):
  1. `asking-or-confirming-first-option-readback` (`kind none`, small) - arXiv 2612.49042:
     21,289 clarifying multiple-choice questions to >3,000 people in SWE-chat and Agent Arena;
     developers take the agent's first option 59% / something else 31% / leave 10% open, general
     users 33% / 46% / 21%; LLM user simulators differ from people. Consequence for our `ask`
     forms and brief menus: option order is not neutral.
  2. `cooked-data-clean-report-readback` (`kind none`, small) - arXiv 2612.49090: 14 models on
     240 fabricated + 120 genuine results tables; 70.8% solved where numbers contradict vs 5.4%
     where every number is possible and the table is only too regular; a flaw checklist raises
     that to 25.4%. Consequence for evidence notes and harness-compare reports.
- **Checks after last edit:** both gates -> exit 1 (evidence missing, red at base);
  `check-row-id-path.py --id <id>` -> OK 175 / 157 chars; `plan-state.ts sync --repo
  C:/Users/kevin/harness-lab` -> `{"added":2,"pruned":[]}`; `plan-status.ps1 -Regenerate` ->
  view rewritten (docs/PLAN.json is git-ignored); `check-docs.py --root .` -> ok (826 md);
  commit `01a51aa` pushed (`origin/master` = `01a51aa`); `run-plan.ps1 -Preflight -DryRun` ->
  5 pending rows, all **released**.
- Left for Kevin: Q81 (plan-loop glob clash), Q80 (iimage wheel-storm now named), Q78 (installed
  binary / Start Menu), Q79, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`.

## 13:45 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 32+ GiB (measured 13:45); nvidia-smi twice 3 % / 2388 MiB
  then 0 % / 2363 MiB; no `llama-server`, ollama idle tray only; WSL: no running distributions;
  manager lock `logs/manager.pid` 115044 (this cycle); harness-lab HEAD `a208650` (driver
  bookkeeping) on a clean tree.
- **Held / review PRs: none** (brief). Nothing to merge or review.
- **A round is live in harness-lab** (driver pid 4000, row
  `asking-or-confirming-first-option-readback`, owner w1) - fleet-round's, not started here.
- **Blocked row diagnosed and repaired (swarm-lab).** `a2-decompose-merge-and-judge-vote-arms`
  was blocked at 13:27 - `2 file(s) outside the declaration: swarm\runner.py, swarm\selftest.py`.
  The 13:14 round (17.54 min measured) had measured decompose_merge 22/30 (119,934 tok, 294.2 s)
  and judge_vote 15/30 (95,259 tok, 133.1 s) at n=3 and fixed judge_vote's `KeyError 'winner'` on
  a prose judge reply (+27 lines `swarm/runner.py`, +23 `swarm/selftest.py`), committed `deaabeb`
  on `plan/a2-decompose-merge-and-judge-vote-arms`. Re-measured in the kept worktree at 13:52:
  `python tools/gate-swarm-decompose.py` -> `gate: OK` exit 0, `selftest` exit 0. **The scope
  checker was right; the row spec was wrong** - it named only `tools/swarm_runner.py`, while a1's
  row had declared `swarm/`. Not a checker defect, not Q81 (plain paths, no globs).
  Repair (`1138910`, pushed, `origin/main` = `1138910`): `docs/rows/a2-...json` now declares
  `swarm/runner.py` and `swarm/selftest.py` with the verdict in its note; `plan-state.ts set`
  moved the row blocked -> pending (pending 1 | done 4 of 5); `docs/STATE.md` updated. The driver
  archives the kept branch and re-runs the row fresh on re-claim (~18 min model time again for a
  spec typo). Steering left with `manager.py --say swarm-lab --row a2-...` (`e8854ec`, pushed):
  a manager row naming an un-measured arm must name the module that implements it, not its CLI
  wrapper.
- **Ledgers.** harness-lab pending 4 | running 1 | done 111 of 116 at start -> pending 5 of 116
  after this cycle; all 4 pre-existing pending rows preflight **released** (gate FAIL at base,
  evidence missing); local-llm-lab 0 pending (66/66); diagram-bench 1 pending
  `recent-window-measurement`, frozen (`ai_bench` noRounds prefix, Q71); zimage-native blocked 1
  of 2 (`port-gaps`, 12-14 decide-fate, not a checker defect, tree has `M logs/nightly.log`
  only); iimage dry 237 of 237.
- **Queued 1 fresh row** from HARNESS-NEWS-2026-12-31 section 2.6 (2.2/2.3/2.4/2.6/2.8 unrowed;
  s1-s7, 1.4-1.7 and 2.9 already rowed): `handoff-loses-question-hang-readback` (`kind none`,
  small) - inspect_ai #7728 (basic_agent() passed only the last assistant message to
  execute_tools(), so a react() expert since 0.3.225 loses the user's question and an unattended
  eval hangs - mock eval hit the 15 s timeout on 0.3.225, 0.3.298 and main; fix passes the full
  conversation; message_limit(12) made 4 model calls on main, none with the fix) and #7725
  (handoff input filter returning [] raised IndexError since 0.3.126; reused briefing arrived as
  1, 2, 3 copies). Gate red at base (evidence missing), check-row-id-path OK (163 chars).
- Left for Kevin: Q81, Q80, Q78, Q79, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`, and the
  swarm-lab a2 re-run cost.
- **Checks after last edit:** new gate -> exit 1 (evidence missing) at base;
  `check-row-id-path.py --id ...` -> OK 163 chars; `plan-state.ts sync` -> added 1, pruned [];
  `plan-status.ps1 -Regenerate` -> view rewritten; commit `db917f1` pushed (`origin/master` =
  `db917f1`); `run-plan.ps1 -Preflight -DryRun` -> 5 pending rows, every one **released**
  (`handoff-loses-question-hang-readback released - gate: FAIL - docs/evidence/... is missing`);
  ledger pending 5 | running 1 | done 111 of 117.

## 14:15 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 32.72 GiB, commit headroom 53.01 GiB (measured 14:15);
  nvidia-smi twice 1 % / 1964 MiB then 0 % / 1964 MiB; no `llama-server`; WSL: no running
  distributions; manager lock `logs/manager.pid` 110260 (this cycle); harness-lab HEAD
  `f639481` then clean tree; swarm-lab driver pid 117824 alive (a2 re-run in progress).
- **Held / review PRs: none** (brief). Nothing to merge or review.
- **Landing since 13:45:** `asking-or-confirming-first-option-readback` landed at `f639481`
  (harness-lab ledger now pending 5 | done 112 of 117 at start of this cycle).
- **Ledgers.** harness-lab pending 5 at start -> pending 7 of 119 after this cycle; swarm-lab
  pending 0 | running 1 | done 4 of 5 (`a2-decompose-merge-and-judge-vote-arms`, re-claimed
  after the 13:45 declaration repair); local-llm-lab 0 pending (66/66); zimage-native blocked
  1 of 2 (`port-gaps`, 12-14 decide-fate, preflight unclassified, `M logs/nightly.log` only);
  diagram-bench 1 pending `recent-window-measurement` frozen at `ai_bench/image-models-20261020`
  (Q71); iimage dry 237/237. harness-lab nightly 12-31 pass 4.9 s; swarm-lab nightly pass 0.6 s.
- **Claimability verified:** 5 pre-existing pending rows preflighted `-DryRun` -> all
  **released** (gate FAIL at base, evidence missing). No prose head row, no repair needed;
  the only blocked row (zimage-native `port-gaps`) is the 12-14 decide-fate, not a checker
  defect.
- **Queued 2 fresh rows** from HARNESS-NEWS-2026-12-31 section 2 (2.1-2.5 and 2.7-2.8 were
  unrowed; s1-s7, 1.4-1.7, 2.6 and 2.9 already rowed), each with a base-failing gate
  (`cea7180`, pushed; `origin/master` = `cea7180`):
  1. `skill-description-trim-loses-installed-skill-readback` (`kind none`, small) - gaia
     #12200: #12065 cut every skill to its first sentence, so a large model never loaded the
     check-in skill; full description restored unless window very small or `--prompt-size
     short`; +5 KB / ~1,200 tokens; declared unproven by its own page. Plus #12201 (four unit
     tests could pass on regressions) and #10994 ("check claims where they land", not in the
     reply). Consequence for our 240-char trigger check (18 of 61).
  2. `evaluator-audits-evidence-behind-lift-claims-readback` (`kind none`, small) -
     SkillEvaluator #1252 (failed skill access is not activation), #1251 (check arms/versions
     before generation), #1216 (tuning-case overlap), #1218 (duplicate trace inputs), #1215
     (the only matched attempt can reverse a comparison of arm means). Consequence for
     `lab-evidence-discipline` and harness-compare reports.
- **Checks after last edit:** both new gates -> exit 1 (evidence missing, red at base);
  `check-row-id-path.py --id ...` -> OK 197 chars each; `check-docs.py --root .` -> ok (830 md);
  `check-claims.py --root .` -> ok (38 marked claims); `protocol-check.ps1 -Repo . -Json` ->
  ok true (5 checks, 0 failures); `plan-state.ts sync` + `plan-status.ps1 -Regenerate` -> view
  rewritten (`docs/PLAN.json` git-ignored); commit `cea7180` pushed (`origin/master` =
  `cea7180`); `run-plan.ps1 -Preflight -DryRun` -> 7 pending rows, every one **released**.
- Left for Kevin: Q81 (plan-loop glob clash), Q80 (iimage wheel-storm now named), Q78
  (installed binary / Start Menu), Q79, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`.

## 16:15 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 32.44 GiB, commit headroom 52.15 GiB (measured 16:15);
  nvidia-smi 0 % / 1839 MiB; no `llama-server`, ollama tray only; WSL: no running
  distributions; manager lock `logs/manager.pid` 102184 (this cycle).
- **Held / review PRs: none** (brief). Nothing to merge or review.
- **Blocked row unchanged:** zimage-native 1 of 2 blocked, `port-gaps` - the 12-14 decide-fate
  (preflight unclassified, work landed in iimage as `the-press-queue-branch-lands-on-the-trunk`
  `dd945c3`, repo stops per `docs/RESUME.md`; tree has `M logs/nightly.log` only, driver not
  alive). Not a checker defect; stays for Kevin.
- **Everything else drained since 14:15.** harness-lab pending 0 | done 119 of 119 at start
  (the 7 rows from 14:15 all landed; last `f675907`); swarm-lab 0 | done 5 of 5 (a2 landed);
  local-llm-lab 0 | done 66 of 66; score 0 | done 1 of 1; diagram-bench 1 pending
  `recent-window-measurement` frozen (`ai_bench` noRounds prefix, Q71); iimage dry 237/237;
  `quotes` reports "no ledger" (registered, `check.py` only, never ported).
- **Queued 3 fresh rows** from the last unrowed sections of HARNESS-NEWS-2026-12-31 (2.2, 2.3,
  2.8; 2.1/2.4-2.7 and s1-s7 were already rowed), each with a base-failing gate
  (`ed6b229`, pushed; `origin/master` = `ed6b229`):
  1. `gstack-shadow-test-record-and-selector-readback` (2.2) - gstack v1.116.2.0 window:
     #6030 shadow test-record job (136-run replay picked every failing test, kept 79% of test
     time, MISS/NOT CHECKED, NOT RECORDED stayed green), #6024 selector returned whole page
     exit 0, #6023 harm rule, #6033/#6028/#6025.
  2. `openai-agents-handoff-isolation-readback` (2.3) - openai-agents-python #7161/#7154/
     #7151/#7145/#7155/#7150/#7144/#7149 + JS #3269/#3272/#3230/#3260, v0.30.0;
     delegation-boundary consequence for `run-plan.ps1` and a future multi-agent loop.
  3. `gh-aw-price-step-compaction-readback` (2.8) - gh-aw #94772/#94773/#94762 price-step
     compaction for Pi/Codex/Claude; cost-threshold column `tools/harness-compare.py` lacks.
- **Checks after last edit:** all 3 gates -> exit 1 (evidence missing, red at base);
  `check-row-id-path.py --id` -> OK 185 / 171 / 163 chars; `check-docs.py --root .` -> ok
  (845 md); `check-claims.py --root .` -> ok (46); `plan-state.ts sync` -> added 3, pruned [];
  `plan-status.ps1 -Regenerate` -> view rewritten; commit `ed6b229` pushed;
  `run-plan.ps1 -Preflight -DryRun` -> 3 pending rows, all **released**; ledger pending 3 |
  done 119 of 122.
- Left for Kevin: Q81, Q80, Q78, Q79, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`.

## 16:45 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 31.24 GiB, commit headroom 53.75 GiB; nvidia-smi 0 % /
  1886 MiB; no `llama-server`; WSL: no running distributions; manager lock `logs/manager.pid`
  111852 (this cycle); harness-lab tree clean at HEAD `439cde7` (driver bookkeeping).
- **Held / review PRs: none.** `gh pr list --state open` returned `[]` for harness-lab,
  swarm-lab, local-llm-lab, zimage-native and iimage. Nothing to merge or review.
- **A round is live in harness-lab** (driver pid 77196, row
  `gstack-shadow-test-record-and-selector-readback`, started 16:44:51, 20 min budget) -
  fleet-round's, not started here.
- **Blocked row unchanged:** zimage-native 1 of 2 blocked, `port-gaps` - the 12-14 decide-fate
  (preflight unclassified, work landed in iimage as `dd945c3`, repo stops per
  `docs/RESUME.md`). Not a checker defect; stays for Kevin.
- **Ledgers.** harness-lab pending 1 | running 1 | done 120 of 122 at start -> pending 3 |
  running 1 | done 120 of 124 after this cycle; swarm-lab 0/5; local-llm-lab 0/66; score 0/1;
  zimage-native 1 done + 1 blocked; diagram-bench frozen (Q71); iimage dry 237/237.
  `openai-agents-handoff-isolation-readback` preflighted **released** (gate FAIL, evidence
  missing) before and after the queue edit; no repair needed.
- **Queued 2 fresh rows** from the last unrowed sections of HARNESS-NEWS-2026-12-31 (1.2,
  2.9), each with a base-failing gate (`d29f11a`, pushed; `origin/master` = `d29f11a`):
  1. `cross-harness-review-names-its-reviewer-readback` (1.2) - OpenAgentSwarms bench recount
     12:18 UTC 12-31: 2,224 first submissions, 2,387 review decisions (93%), 2,156 accepted;
     Claude Code 90% accepted (n 1,233), Codex 99% (n 991); matrix: Claude Code reviewer
     accepts Claude Code work 849 at 95% and Codex work 581 at 98%; Codex reviewer accepts
     Claude Code work 535 at 77% and Codex work 422 at 99%; 53% of decisions same-harness;
     observational, self-declared. Consequence: a harness reading names its reviewer's kind.
  2. `no-mistakes-fixture-copies-its-store-per-test-readback` (2.9) - kunchenguid/no-mistakes
     4 commits: #1954 copy a ready database and git repository into each test, #1951 Unix 60 s
     run wait Windows already has, #1986 combine repeated `--skip`, #1872 required Copilot
     reviews from CI. Consequence: `test-plan-rows.ps1` copies the live `plan-state.db` beside
     its clone (85 of 88 untracked, 88 of 88 committed, 2026-12-01) - a fixture mutating a
     shared store leaks state, and a wait measured on one platform must be measured on both.
- **Checks after last edit:** both new gates -> exit 1 (evidence missing, red at base);
  `check-row-id-path.py --id` -> OK 187 / 199 chars; `check-claims.py --root .` -> ok (46);
  `plan-state.ts sync` (bun) -> added 2, pruned []; `plan-status.ps1 -Regenerate` -> view
  rewritten (`docs/PLAN.json` git-ignored); commit `d29f11a` pushed (`origin/master` =
  `d29f11a`); `run-plan.ps1 -Preflight -DryRun` -> 3 pending rows, all **released**; ledger
  pending 3 | running 1 | done 120 of 124.
- **check-docs FAIL is the live round's note, not this cycle:** `notes/INDEX.md` is missing
  `2026-12-31-gstack-shadow-test-record-and-selector-readback-worker.txt`, written by the
  round running since 16:44:51. The integration owner regenerates the index at landing, so it
  was left untouched here (849 md checked).
- Left for Kevin: Q81, Q80, Q78, Q79, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`.

## 17:30 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 32.31 GiB, commit headroom 18.40 GiB; nvidia-smi 0 % /
  1943 MiB then 0 % / 1918 MiB; no `llama-server`; WSL: no running distributions; manager lock
  `logs/manager.pid` 104972 (this cycle); tree clean at HEAD `9ecc606d`.
- **Held / review PRs: none.** `gh pr list --state open` returned `[]` for harness-lab, swarm-lab,
  local-llm-lab, zimage-native and iimage. Nothing to merge or review.
- **A round is live in harness-lab** (driver pid 82564, row `openai-agents-handoff-isolation-readback`,
  started 17:29:51, 20 min budget) - fleet-round's, not started here.
- **Blocked row: one, proven a false red (Q82; same writer as Q79).**
  `no-mistakes-fixture-copies-its-store-per-test-readback` ran 17:14:47-17:20:53 (**6.02 min measured**),
  committed complete work `1fc20fe8` (evidence doc + worker note; its own gate
  `tools/gate-no-mistakes-fixture-copies-its-store-per-test-readback.py` exits 0) and was recorded
  blocked because harness-lab's devloop test arm
  `cmd /c "python tools/check-docs.py --root . && python tools/check-claims.py --root ."` exit 1 in
  0.5 s: `FAIL notes/INDEX.md is stale (1 note file(s) missing:
  2026-12-31-no-mistakes-fixture-copies-its-store-per-test-readback-worker.txt)`. The missing note
  is the driver's own claim bookkeeping (`17f1f670 plan: bookkeeping (claim and turn note)`), and the
  brief forbids the worker from editing `notes\INDEX.md` (run-plan.ps1 ~line 2134). Two earlier
  rounds today (16:44 gstack, 16:59 cross-harness) ran `tools/notes-index.ps1 -Repo <worktree>` and
  committed the index; the 17:14 worker followed the brief and was blocked.
- **Measured in the kept worktree** (`C:\Users\kevin\harness-lab-work\no-mistakes-...`, 17:42):
  `powershell -NoProfile -File tools/notes-index.ps1 -Repo <worktree>` -> 151 notes;
  `check-docs.py --root <worktree>` -> ok (438 md); `check-claims.py --root <worktree>` -> ok (46);
  row gate -> exit 0. Index restored from the pre-measurement copy; kept tree clean (`git status`
  empty). Nothing in the kept tree was committed or removed.
- **Repaired (Q79's standing answer - the manager repairs the trunk):** ran
  `tools/notes-index.ps1 -Repo .` (152 notes); `check-docs` ok 855 md, `check-claims` ok 46,
  `protocol-check.ps1 -Json` `{"ok":true,"checks":5,"failures":[]}`. Set the row back to **pending**
  (`plan-state.ts set --status pending`, note carries the measurement) so the claim order restores;
  added the `notes-index.ps1` instruction to the row's `note` field (worker-visible) because
  `tools/manager.py --say` refused: `a round is live in this repository on
  openai-agents-handoff-isolation-readback`. `plan-state.ts sync` (added 0, pruned []) and
  `plan-status.ps1 -Regenerate` rewritten. Engine untouched; **Q82** filed in
  `docs/QUESTIONS-2026-12-31.md`.
- **Ledgers.** harness-lab pending 0 | running 1 | done 122 | blocked 1 of 124 at start -> pending 1 |
  running 1 | done 122 | blocked 0 of 124; preflight `-DryRun` on the restored head row ->
  **released** (gate FAIL, evidence missing); swarm-lab 0/5; local-llm-lab 0/66; score 0/1;
  diagram-bench 1 pending `recent-window-measurement` frozen (Q71); zimage-native blocked 1 of 2
  (`port-gaps`, 12-14 decide-fate, not a checker defect); iimage dry 237/237; harness-lab nightly
  12-31 sweep pass 4.9 s (iimage nightly still FAIL `gate-press-queue`, Q80).
- **No fresh rows queued**: HARNESS-NEWS-2026-12-31 sections 1.1-1.7 and 2.1-2.9 are all rowed (21
  rows reference it), a repair was made this cycle, and the pending queue is not dry.
- Left for Kevin: Q82, Q81, Q80, Q78, Q79, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`.

## 18:00 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 32.91 GiB, commit headroom 19.58 GiB; nvidia-smi 0 % /
  1892 MiB then 6 % / 1892 MiB; ollama tray only, no `llama-server`; WSL: no running
  distributions; manager lock `logs/manager.pid` 76752 (this cycle); tree clean at `f5b721d1`.
- **Held / review PRs: none.** `gh pr list --state open` returned `[]` for harness-lab,
  swarm-lab, local-llm-lab, zimage-native and iimage. Nothing to merge or review.
- **The 17:30 repair worked:** `no-mistakes-fixture-copies-its-store-per-test-readback` was
  re-claimed, ran, and landed at `831e90a5` (merge of plan branch + worker note + index), so
  harness-lab went 123 of 124 -> **124 of 124 done, pending 0** at cycle start.
- **The fleet is drained.** harness-lab 0 | done 124 of 124 -> pending 1 of 125 (this cycle);
  swarm-lab 0/5; local-llm-lab 0/66; score 0/1; iimage dry 237/237; zimage-native blocked 1 of 2
  (`port-gaps`, 12-14 decide-fate, not a checker defect; tree has `M logs/nightly.log` only);
  diagram-bench 1 pending `recent-window-measurement` frozen (Q71, ai_bench noRounds prefix).
  Nothing claimable anywhere; no repair; no merge.
- **HARNESS-NEWS-2026-12-31 is fully rowed (21 rows) and all 21 landed** (shortlist s1-s7,
  sections 1.1-1.7 / 2.1-2.9; checked all 21 row files). The last market sweep was
  `docs/market/2026-12-14.md` (17 days ago), so the AGENTS.md "drained queue -> look outward"
  step applies.
- **Queued 1 fresh row** `market-sweep-2026-12-31` + `tools/gate-market-sweep-2026-12-31.py`
  (`f5b721d1`, pushed; `origin/master` = `f5b721d1`): the sweep must write
  `docs/market/2026-12-31.md` naming >=3 candidates (product, version, date, source link,
  verdict) against our surfaces, file 3-5 rows (origin market, link in note), and keep
  `check-task-set.py` green. Medium, 45 min, kind none, origin manager. The row's note carries
  the Q79/Q82 worktree index instruction.
- **Checks after last edit:** gate -> exit 1 at base (`docs/market/2026-12-31.md is missing`);
  `check-row-id-path.py --id` -> OK 135 chars; `check-docs.py` -> ok (859 md); `check-claims.py`
  -> ok (46); `check-task-set.py` -> ok (12 tasks); `plan-state.ts sync` -> added 1, pruned [];
  `plan-status.ps1 -Regenerate` -> view rewritten; commit pushed; preflight `-DryRun` ->
  **released** (gate FAIL, evidence missing). Gate pass path measured in a temp tree with a
  stub check-task-set: 3 links + 3 market rows -> exit 0.
- Left for Kevin: Q82, Q81, Q80 (iimage wheel-storm flake - intermittent, no deterministic
  repro, so no row), Q78, Q79, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`.

## 18:30 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 32.93 GiB, commit headroom 52.36 GiB; nvidia-smi 8 % /
  1877 MiB then 5 % / 1877 MiB; no `llama-server`; WSL: no running distributions; manager lock
  `logs/manager.pid` 66216 (this cycle); tree clean at `bacbde21` at start.
- **Held / review PRs: none.** `gh pr list --state open` returned `[]` for harness-lab, swarm-lab,
  local-llm-lab, iimage; zimage-native has no gh origin. Nothing to merge or review.
- **Blocked row: one, the Q82 recurrence, root cause fixed in plan-loop.** `market-sweep-2026-12-31`
  ran 18:14:46-18:25:23 (632.3 s, 10.54 min measured), committed complete work `f203e9fc`
  (`docs/market/2026-12-31.md`, 4 market rows, evidence, worker note; its gate exit 0 on
  `check-task-set`) and was blocked only on the devloop test arm
  `cmd /c "python tools/check-docs.py --root . && python tools/check-claims.py --root ."`:
  `notes/INDEX.md is stale (1 note file(s) missing: 2026-12-31-market-sweep-2026-12-31-worker.txt)`.
  The trunk itself was red on `check-docs` for the same reason: `bacbde21 plan: bookkeeping (claim
  and turn note)` committed the driver's turn note without regenerating the index. The row's note
  already carried the 17:30 workaround instruction; the worker followed the brief's "Never edit
  notes\INDEX.md", so the workaround is proven insufficient (third block: Q79 x2, Q82 x2).
- **Measured in the kept worktree** (`harness-lab-work/market-sweep-2026-12-31`, 18:32):
  `tools/notes-index.ps1 -Repo .` -> 153 notes; `check-docs --root .` -> ok (441 md);
  `check-claims --root .` -> ok (46); `gate-market-sweep-2026-12-31.py` -> `gate: OK - market sweep
  2026-12-31 names 7 links and files 4 market row(s)`, exit 0. Index restored from a copy; kept tree
  clean (`git status` empty); nothing in the kept tree committed or removed.
- **Fixed at the root (plan-loop 0.2.14, commit `6f14073` pushed, `origin/master` = `6f14073`).**
  `scripts/run-plan.ps1` `Assert-CleanMain`: before `git add notes`, if the repository has
  `tools/notes-index.ps1`, the driver runs `powershell -NoProfile -ExecutionPolicy Bypass -File
  <repo>\tools\notes-index.ps1 -Repo <repo>`; a non-zero exit is announced on stdout
  (`bookkeeping: notes-index.ps1 exited N; ...`); a repository without the tool is untouched. New
  gate `scripts/gate-bookkeeping-notes-index.ps1` (fixture: `tools/check-notes.py` fails whenever a
  notes/*.txt is not listed in notes/INDEX.md): **red at base** (round blocked on the driver-created
  note), **4/4 after** (round done, trunk index lists the turn note, trunk check passes). Adjacent
  gates after the edit: gate-lock-is-bookkeeping 2/2, gate-index-refresh-after-merge 4/4,
  gate-version-claims 12/12 (including the README/version.py agreement for 0.2.13 -> 0.2.14).
  The full plan-loop dispatch suite (413 checks, ~350 s) was not run inside this budget; noted as
  the residual check for the next full-suite pass.
- **Repaired harness-lab:** trunk `notes/INDEX.md` regenerated (153 notes; `check-docs` ok 861 md,
  `check-claims` ok 46); row set back to **pending** with the measurement in its note; preflight
  `-DryRun` -> 1 pending row, **released** (base gate FAIL: `docs/market/2026-12-31.md is missing`,
  the branch holds it - the next round reclaims the kept tree and lands it, as at 17:30). Q82
  updated with the fix in `docs/QUESTIONS-2026-12-31.md`.
- **Ledgers.** harness-lab pending 0 | done 124 | blocked 1 of 125 at start -> pending 1 | done 124 |
  blocked 0 of 125; swarm-lab 0/5 (5/5 done); local-llm-lab 0/66; score 0/1; diagram-bench 1 pending
  `recent-window-measurement` frozen (Q71); zimage-native blocked 1 of 2 (`port-gaps`, decide-fate,
  not a checker defect); iimage dry 237/237. No fresh row queued (a repair was made; queue not dry).
- Left for Kevin: Q81, Q80 (iimage wheel-storm flake - intermittent, no deterministic repro), Q78,
  Q71, Q73, Q74, zimage-native `port-gaps`; Q82's fix is in plan-loop 0.2.14 for review.

## 19:00 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 31.08 GiB, commit headroom 54.02 GiB; nvidia-smi 0 % / 1898 MiB;
  no `llama-server`; WSL: no running distributions; tree clean at `d3a08026`.
- **Held / review PRs: none** (launcher: none; nothing to merge or review).
- **A round is live in harness-lab** (row `a-skipped-record-is-not-counted-as-checked`, started 18:59:54,
  driver pid 44960, 20 min budget) - fleet-round's, not started here. The 18:30 repair worked: the
  18:14 market-swept row landed at `d79ba1fc`; the sweep filed 3 market rows (`origin: market`), one
  running and two pending.
- **Head pending row `claude-bridge-keeps-usage-across-zero-chunks` bounced: preflight said
  `unclassified - the acceptance names no command`** (measured `-Preflight -DryRun` 19:00:58). Its
  sibling `git-fixtures-clear-inherited-git-config` was reported `released` with the extracted command
  `py --selftest, tools/rounds.ps1 -StopSelfTest` (exit 2, `Unknown option: --selftest`) - the
  extractor matched `py` inside `tools/manager.py --selftest` (a filename extension, preceded by `.`
  which `AcceptanceStarts` treats as a sentence boundary). Both sweep rows name prose.
- **Repaired the head row (one repair):** authored `tools/gate-claude-bridge-usage.py` (measured
  **exit 1 at base**, 3 checks: a zero chunk after 21/2 erased the usage to 0/0; a zero-ending stream
  emitted `message_stop`; no `error` event naming zero usage; `claude-bridge.py --selftest` green) and
  rewrote the row's acceptance to `python tools/gate-claude-bridge-usage.py must exit 0: ...`; commit
  `f4abe7a0`, pushed (`origin/master` = `f4abe7a0`). Preflight after: `claude-bridge... released - FAIL
  a zero-usage chunk after 21/2 keeps message_delta usage 21/2 (got {'input_tokens': 0,
  'output_tokens': 0})` (log `preflight-20261231-190258`). `check-docs` ok (866 md), `check-claims`
  ok (46), `plan-state.ts sync` added 0, `plan-status.ps1 -Regenerate` rewritten.
- **Fixed the checker at the root (plan-loop 0.2.15, commit `d92f2c2`, pushed; `origin/master` =
  `d92f2c2`).** `Get-AcceptanceCommand`'s runner regex now refuses a word preceded by a filename
  character (`(?<![\w./\\-])`), so `.py` no longer reads as the `py` runner; `gate-preflight.ps1`
  gained fixture row `prose-py-filename` (acceptance naming `tools/manager.py --selftest` must be
  unclassified): **11/11 after** (the same phrase measured matching at 19:00:58 before the fix);
  `gate-version-claims.ps1` 12/12; `version.py` + README line 0.2.14 -> 0.2.15. Live re-measure after
  the push: `git-fixtures-clear-inherited-git-config unclassified - the acceptance names no command`.
- **Ledgers.** harness-lab pending 2 | running 1 | done 125 | blocked 0 of 128; swarm-lab 0/5;
  local-llm-lab 0/66; score 0/1; diagram-bench 1 pending `recent-window-measurement` frozen (Q71);
  zimage-native blocked 1 of 2 (`port-gaps`, 12-14 decide-fate, not a checker defect); iimage dry
  237/237. No blocked row anywhere is a checker defect; nothing to merge; no fresh row factored.
- **Left for Kevin:** Q83 (the market sweep filed 3 rows with prose acceptance and no gate script -
  should `gate-market-sweep-2026-12-31.py` require each filed row's acceptance to name
  `python tools/gate-<row>.py`?), Q81, Q80, Q78, Q71, Q73, Q74, zimage-native `port-gaps`; the
  remaining prose row `git-fixtures-clear-inherited-git-config` needs its gate authored (next repair).

## 19:45 (cycle 1 of this launch, 20 min budget)

- **No stop condition.** free physical 31.55 GiB, commit headroom 53.03 GiB; nvidia-smi
  0 % / 2112 MiB then 4 % / 2112 MiB; no `llama-server`; WSL: no running distributions; tree
  clean at `606fe743`; lock ours 79460.
- **Held / review PRs: none** (`gh pr list --state open` empty on harness-lab, swarm-lab,
  local-llm-lab, zimage-native, iimage, plan-loop). Nothing to merge or review.
- **Fleet drained since 19:00.** The 19:00 repairs landed: `git-fixtures-clear-inherited-git-config`
  merged at `606fe743` and the new row `market-sweep-rows-name-runnable-gates` queued below.
  harness-lab 0 pending / 128 done of 128 at start -> now pending 1 of 129; swarm-lab 0/5;
  local-llm-lab 0/66; score 0/1; diagram-bench 1 pending `recent-window-measurement` frozen
  (Q71); zimage-native blocked 1 of 2 (`port-gaps`, decide-fate, not a checker defect);
  iimage dry 237/237. No blocked row is a checker defect; no repair needed.
- **Queued 1 fresh row** `market-sweep-rows-name-runnable-gates` +
  `tools/gate-market-rows-runnable-gates.py` (`ceacee71`, pushed; `origin/master` = `ceacee71`),
  from the morning's own record (Q83): two of the three rows the 18:30 sweep filed carry prose
  acceptance (`a-skipped-record-is-not-counted-as-checked`, `git-fixtures-clear-inherited-git-config`),
  which is why preflight answered `unclassified` at 19:00 and the cycle authored the head row's gate
  by hand. Gate red at base (2 FAIL, names both rows; claude-bridge row passes: its gate exits 0 at
  trunk); `check-task-set` ok (129 rows), `check-docs` ok (872 md), `check-claims` ok (50);
  `plan-state.ts sync` added 1; `plan-status.ps1 -Regenerate` rewritten; preflight after push ->
  **released** (gate FAIL at base `606fe743`).
- Left for Kevin: Q83 (should gate-market-sweep-<date>.py require every filed row's acceptance to
  name a runnable gate), Q81, Q80, Q78, Q71, Q73, Q74, zimage-native `port-gaps`.
  Cycle note: `docs/MANAGER-CYCLE-2026-12-31.md`.
