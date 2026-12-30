# Manager cycle 2026-12-30

## 01:00 (cycle 1 of 1, 20 min budget)

- **No stop condition.** `nvidia-smi` answered twice 5 s apart (11 % / 2006 MiB, 0 % / 1980 MiB);
  free physical 33.15 GiB; commit headroom 51.43 GiB; no `llama-server`; WSL Ubuntu Stopped; lock
  `logs/manager.pid` 118944 (this cycle); harness-lab tree clean at start (`d79f901`).
- **Held / review PRs: none.** Brief reports zero held and zero awaiting review.
- **Ledgers (`plan-status.ps1`).** harness-lab pending 0 | running 0 | done 99 of 99 (dry;
  `harness-compare-records-the-served-model` landed `d79f901`); local-llm-lab pending 1 | running 1 |
  done 58 of 60 - round `the-llamacpp-gate-names-b13810-and-its-readbacks` claimed 00:58:29 (driver
  pid 91080 live, untouched), head `next: nothing claimable - every pending task shares a file with
  a running task` (transient, not a repair); iimage done 237 of 237 via the brief; zimage-native
  blocked 1 of 2 (`port-gaps`, decide-fate Q-documented 12-14, work handed to iimage - not a
  checker defect); diagram-bench pending 1 frozen (`noRounds` `C:\Users\kevin\ai_bench\image-models-20261020`,
  Q71). No repair row, no merge, no checker defect.
- **Trunk gates on harness-lab:** `python tools/check-docs.py --root .` ok (769 md) exit 0;
  `tools/protocol-check.ps1 -Repo . -Json` `{"ok":true,"checks":5,"failures":[]}` exit 0 (the 20:45
  INDEX regeneration held).
- **Queued 1 fresh row** (`c29ba6a` pushed; `git ls-remote origin master` == `c29ba6a`) from
  HARNESS-NEWS-2026-12-29 section 7's remaining unqueued item: `harness-compare-records-ties-and-wrong-approvals`
  + `tools/gate-harness-compare-ties-and-wrong-approvals.py`. Measured defect: `tools/harness-compare.py`
  has no `ties` or `judge_approved_wrong` column (only `first_run`/`assisted`/`passed`); the record
  behind it is BichengWang/multi-agents December rerun (HARNESS-NEWS-2026-12-26 item 2): a visible-test
  judge approved 18 wrong patches and tied 46 of 47 tasks; g-harness-evals #164 the same shape. Row
  adds `.harness-compare-judge.json` (`candidates: [{id, score, verify}]`, `approved`), `ties=1` when
  two or more candidates share the top score, `judge_approved_wrong=1` only when the approved
  candidate's verify command exits non-zero on the tree (no verify command -> `judge_approved_checked=false`,
  never counted wrong), fields on every attempt record and the report rebuilt from the file, and
  `--selftest-judge` over two stub arms (A tie + failing approved verify -> ties=1
  judge_approved_wrong=1; B unique top score + passing verify -> ties=0 judge_approved_wrong=0;
  tree byte-identical) plus `docs/evidence/harness-compare-ties-and-wrong-approvals.md`.
- Gate red at base: exit 1, 11 FAIL lines (`--selftest-judge` exits 2 unrecognized); `check-docs.py
  --root .` ok (769 md); `gate-row-id-path.py` 9/9; `plan-state.ts sync` added 1 -> pending 1 of 100;
  `plan-status.ps1 -Regenerate` rewrote the view (git-ignored, untracked); preflight
  `-Preflight -DryRun` -> **released**, next is the new row.
- Nightly not re-read this cycle (no change known since 20:45: harness-lab pass, local-llm-lab pass,
  iimage FAIL `gate-installed-binary` Q78).
- Left for Kevin: plan-loop claim-note index defect (20:45 note), Q78, Q76/Q77, Q71, Q73, Q74,
  zimage-native `port-gaps`, iimage wheel-storm assertions.
- **Checks after last edit:** `python tools/gate-harness-compare-ties-and-wrong-approvals.py` ->
  exit 1 (red at base, 11 FAIL lines); `python tools/check-docs.py --root .` -> ok (769 md) exit 0;
  `python tools/gate-row-id-path.py` -> 9/9 exit 0; `tools/protocol-check.ps1 -Repo . -Json` -> ok
  true, 0 failures; `bun plan-state.ts sync --repo C:/Users/kevin/harness-lab` -> added 1, pruned [];
  `plan-status.ps1 -Regenerate` -> view rewritten; `run-plan.ps1 -Preflight -DryRun` -> 1 released;
  `plan-status.ps1` -> pending 1 | running 0 | done 99 of 100; row + gate committed and pushed
  (`c29ba6a`); notes committed and pushed after this section.

## 01:30 (cycle 2 of the day, 20 min budget)

- **No stop condition.** nvidia-smi twice 5 s apart (12 % / 2002 MiB, 0 % / 2002 MiB); no llama-server
  (idle ollama pair only); WSL Ubuntu Stopped; manager lock `logs/manager.pid` 54784 (this cycle).
  No held PRs, no review PRs.
- **Ledgers.** harness-lab running 1 | done 99 of 100 at start: round
  `harness-compare-records-ties-and-wrong-approvals` claimed 01:29:21 by fleet-round tick 01:29:17
  (driver pid 62872, worktree untouched); local-llm-lab dry 60 of 60 (01:00-era rows
  `the-llamacpp-gate-names-b13810-and-its-readbacks` and
  `the-hf-1230-uncensored-qwen4-and-glimmer-packs-are-recorded` landed 01:22:30, round 471 s exit 0);
  iimage dry 237 of 237; zimage-native blocked 1 of 2 (`port-gaps` decide-fate, not a checker defect);
  diagram-bench pending 1 frozen (`noRounds` ai_bench prefix, Q71).
- **Fleet dry after the running row** (only frozen diagram-bench pending): no repair, no merge, no
  prose head row to preflight.
- **Trunk red seen and repaired:** `58de4cd plan: bookkeeping (claim and turn note)` committed the
  claim note `notes/2026-12-30-harness-compare-records-ties-and-wrong-approvals-worker.txt` without
  regenerating `notes/INDEX.md`, so check-docs (773 md) and protocol-check exited 1 on master at
  01:34. `tools/notes-index.ps1` wrote 128 notes; check-docs ok; protocol-check
  `{"ok":true,"checks":5,"failures":[]}`. Commit `2f77a60`, pushed. Same plan-loop bookkeeping defect
  as 2026-12-29 20:45; filed **Q79** (plan-loop has no rows store; engine not edited).
- **Queued 1 fresh row** (`a43fb07` pushed; `git ls-remote origin master` == `a43fb07`) from
  HARNESS-NEWS-2026-12-29 shortlist #4, the remaining unqueued item (#1 key-shape scan, #2 bugs-left
  column and the #5/#7 pieces already landed): `a-pushed-claim-is-checked-against-the-remote` +
  `tools/gate-pushed-claim-checker.py`. Measured defect: arXiv 2612.43023 - 8 of 50 sampled incidents
  had agent journals contradicted by system logs, including an "all code pushed" handoff with 2 of 3
  repos unpushed; no checker verifies a pushed claim against the remote. Row adds
  `tools/check-pushed-claims.py` (`--root`, `--selftest`): scans `*.md` under root for
  `PUSHED | branch: <name> | date: YYYY-MM-DD` (fenced blocks ignored), compares
  `git rev-parse refs/heads/<branch>` with `git ls-remote origin refs/heads/<branch>`, exit 1 naming
  the branch and both shas on mismatch or missing, exit 0 when all match or none; `--selftest` over
  five fixtures prints `selftest: 5/5`; evidence `docs/evidence/pushed-claim-checker.md`.
- Base gate red: 2 FAIL (`tools/check-pushed-claims.py` missing, `docs/evidence/pushed-claim-checker.md`
  missing); `check-docs.py --root .` ok (773 md); `gate-row-id-path.py` 9/9; `plan-state.ts sync`
  added 1 -> pending 1 | running 1 of 101; `plan-status.ps1 -Regenerate` rewrote the view;
  `run-plan.ps1 -Preflight -DryRun` -> **released** (gate FAIL `tools/check-pushed-claims.py is
  missing`), next is the new row once the live round ends.
- Nightly not re-read (no change known since 20:45: iimage FAIL `gate-installed-binary` Q78).
- Left for Kevin: Q79 (plan-loop claim-note index defect, recurred), Q78, Q76/Q77, Q71, Q73, Q74,
  zimage-native `port-gaps`, iimage wheel-storm assertions.
- **Checks after last edit:** `python tools/gate-pushed-claim-checker.py` -> exit 1 (2 FAIL at base);
  `python tools/gate-row-id-path.py` -> 9/9 exit 0; `python tools/check-docs.py --root .` -> ok
  (773 md) exit 0; `tools/protocol-check.ps1 -Repo . -Json` -> ok true, 0 failures;
  `bun plan-state.ts sync --repo C:/Users/kevin/harness-lab` -> added 1, pruned [];
  `plan-status.ps1 -Regenerate` -> view rewritten; `run-plan.ps1 -Preflight -DryRun` -> 1 released;
  `plan-status.ps1` -> pending 1 | running 1 | done 99 of 101; commits `2f77a60`, `a43fb07` pushed,
  `git ls-remote origin master` = `a43fb07`; notes committed and pushed after this section.

## 09:45 (cycle 3 of the day, 20 min budget)

- **No stop condition.** nvidia-smi answered twice 5 s apart (97 % / 7809 MiB both reads, at 09:46
  from the live swarm-lab round - `llama-server.exe` pid 120312 on 127.0.0.1:8080; by 09:48 no
  llama-server process remained); free physical 21.74 GiB; commit headroom 63.86 GiB; WSL Ubuntu
  Stopped; manager lock `logs/manager.pid` 86160 (this cycle); harness-lab tree clean at start
  (`3d45c78`).
- **Held / review PRs: none** (brief). No merge, no review.
- **Ledgers.** harness-lab pending 0 | done 101 of 101 at start (01:30 row
  `a-pushed-claim-is-checked-against-the-remote` landed `5dcdbf6`); local-llm-lab dry 60 of 60;
  swarm-lab **running 1 of 3** (`single-agent-vs-planner-reviewer-baseline`, medium, owner w1;
  registered 09:19 `3d45c78`, round untouched); iimage dry 237 of 237; zimage-native blocked 1
  of 2 (`port-gaps` decide-fate, not a checker defect); diagram-bench pending 1 frozen (Q71).
  No prose head row to preflight.
- **Trunk red found and repaired:** `python tools/check-docs.py --root .` exited 1 at 09:47 -
  `check-goals-doc: FAIL - active project swarm-lab (C:\Users\kevin\swarm-lab) is not named in
  docs/GOALS-AND-LOOP-STRATEGY-2026-12-17.md` (registration `3d45c78` at 09:19 added devloop.json
  without the goals-table row; `gate-row-id-path.py` read 8/9). Added the swarm-lab row to the
  table: commit `2301f24`, pushed. check-docs ok (791 md), check-claims ok (33 claims),
  gate-row-id-path 9/9, protocol-check `{"ok":true,"checks":5,"failures":[]}`.
- **Queued 1 fresh row** (`e5f7af8` pushed; `git ls-remote origin master` == `e5f7af8`) from
  HARNESS-NEWS-2026-12-30 shortlist #3 (arXiv 2612.45641, 28,500 graded conversations: one
  before/after run called 52-73 % of do-nothing changes a win or a loss; totals caught
  type-confined regressions ~5 % of the time; per-task-type cells 96-100 %):
  `harness-compare-controls-and-per-type-cells` +
  `tools/gate-harness-compare-controls-and-per-type-cells.py`. Row adds `--selftest-controls`
  (arm A noop noise=1 -> change=noise; arm B totals unchanged, airline loses one ->
  change=regressed_in_type regressed_types=airline), `task_type` on attempt records (default
  `all`), a per-type passed/total report table, existing tokens
  `first_run`/`timed_out`/`bugs_left`/`ties`/`judge_approved_wrong` preserved, and evidence
  `docs/evidence/harness-compare-controls-and-per-type-cells.md`.
  Gate red at base (13 FAIL, `--selftest-controls` exits 2); check-docs ok; gate-row-id-path 9/9;
  `plan-state.ts sync` added 1 -> pending 1 of 102; `plan-status.ps1 -Regenerate` rewrote the view;
  `run-plan.ps1 -Preflight -DryRun` -> **released** (gate FAIL --selftest-controls exited 2), next
  is the new row.
- Nightly not re-read (no change known since 20:45: iimage FAIL `gate-installed-binary` Q78).
- Left for Kevin: Q79, Q78, Q76/Q77, Q71, Q73, Q74, zimage-native `port-gaps`, iimage wheel-storm
  assertions. Note for future registrations: a devloop.json project also needs its row in
  `docs/GOALS-AND-LOOP-STRATEGY-2026-12-17.md` (check-docs enforces it, `3d45c78` missed it).
- **Checks after last edit:** `python tools/gate-harness-compare-controls-and-per-type-cells.py`
  -> exit 1 (13 FAIL at base); `python tools/check-docs.py --root .` -> ok (791 md) exit 0;
  `python tools/check-claims.py --root .` -> ok (33 claims) exit 0;
  `python tools/gate-row-id-path.py` -> 9/9 exit 0; `tools/protocol-check.ps1 -Repo . -Json` ->
  ok true, 0 failures; `bun plan-state.ts sync --repo C:/Users/kevin/harness-lab` -> added 1,
  pruned []; `plan-status.ps1 -Regenerate` -> view rewritten; `run-plan.ps1 -Preflight -DryRun`
  -> 1 released; `plan-status.ps1` -> pending 1 | running 0 | done 101 of 102; commits `2301f24`,
  `e5f7af8` pushed; notes committed and pushed after this section.
