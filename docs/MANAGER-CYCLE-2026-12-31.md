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
