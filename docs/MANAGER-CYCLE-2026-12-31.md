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
