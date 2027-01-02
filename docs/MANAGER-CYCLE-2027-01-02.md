# Manager cycles - 2027-01-02

CYCLE-PART `2027-01-02`; sections are appended under 40 lines each.

## 00:44 (cycle 1 of 1, 20 min budget)

- **No stop condition.** free physical 33.03 GiB, commit headroom 54.81 GiB; nvidia-smi
  6 % / 2475 MiB (card answered, not wedged); no `llama-server` (ollama tray only);
  WSL Ubuntu Stopped; harness-lab tree clean at `37fa8a23`, `origin/master` matched.
- **Held / review PRs: none.** `gh pr list --state open` returned `[]` for harness-lab,
  swarm-lab, local-llm-lab, iimage and plan-loop. Nothing to merge, nothing held for Kevin.
- **Blocked rows: two, neither a checker defect.** zimage-native `port-gaps` (decide-fate,
  unchanged); local-llm-lab `laptop-swarm-single-vs-planner-reviewer-2027-01-01` (the 8 GB
  RTX 4060 laptop is absent on this desktop and the request forbids a desktop run -
  environment). No repair needed.
- **A round is live in local-llm-lab** (disjoint repo, left alone): driver claimed
  `muse-glimmer-true8gb-quantization-improvement` (size long, owner w1) at 00:44:51,
  ledger `running 1 | done 66 | blocked 1 of 68`; its earlier pass at 17:19-01-01 recorded a
  blocked note naming desktop/TPU for dkl-probe (`859572f`). Not started or stopped by this
  cycle; no inference resident on the desktop (llama-server 0, VRAM 2475 MiB).
- **Ledgers at 00:45.** harness-lab pending 0 | done 134 of 134; diagram-bench 1 pending
  `recent-window-measurement` frozen under the `noRounds` prefix (Q71). No head row to
  preflight - the queue was dry, so a fresh row was queued from the fleet's record.
- **Queued one fresh row** from `HARNESS-NEWS-2027-01-01.md` ranked shortlist 3 (arXiv
  2612.50241 "XTwin": TOCTOU target drift across timeouts, crashes and human approvals,
  fixed by keying side effects to an approval identity; arXiv 2612.50913 "Forescape":
  approval without downstream consequences is not oversight). Contract:
  `merge-approval-identity` (feature, small, 45 min, origin market), commit `4e8e7c03`
  (pushed; `37fa8a23..4e8e7c03`). `tools/manager.py` gains `approval_identity(repo, number,
  head)` -> `<repo>#<number>@<head>` (the same identity `memo_signature` already uses for
  held PRs), `record_merge_approval` writing `docs/reviews/merge-approvals.json` committed
  and pushed in `comment()`'s shape (idempotent on repeat), `approval_check(root, repo,
  number, current_head)` allowing only an exact repo+number+head match and refusing a
  drifted head naming both the approved and current identities (and an unapproved target
  naming its own identity; no cross-repo or cross-number reuse); CLI `--approve-merge` /
  `--check-merge-approval` (exit 1 on refusal, reason printed); a narrow offline
  `--selftest-approval` printing three fixture lines; `docs/LOOP-MANAGEMENT.md` and the
  held-PR paragraph of `tools/manager-loop.ps1`'s brief naming the rule; evidence note
  `docs/evidence/merge-approval-identity.md`. Gate
  `tools/gate-merge-approval-identity.py`: **8 FAIL / 1 PASS at base** (only check-docs
  passes). check-task-set 135 rows ok, check-row-id-path OK (137 chars), check-docs ok.
  Preflight 00:46:28: **released** (FAIL: manager.py exposes approval_identity,
  record_merge_approval and approval_check); harness-lab 1 pending of 135.
- Left for Kevin: Q85 (shortlist items 2 and 7 still unfiled until answered), Q84, Q83,
  Q81, Q80, Q78, Q71, Q73, Q74, zimage-native `port-gaps`, local-llm-lab laptop row.
  Next session: shortlist item 5 (handoff-rewrite invariance on the note parser) is still
  unfiled; item 3 is now queued as `merge-approval-identity`.

## 01:00 (cycle 1 of 1, 20 min budget) - STOP CONDITION, nothing decided

- **Stop condition: free physical 0.78 GiB (gate 6 GiB), commit headroom 2.29 GiB
  (gate 4 GiB)**. Measured 01:00:2x via `Win32_OperatingSystem`
  (`FreePhysicalMemory/1MB = 0.78`, `FreeVirtualMemory/1MB = 2.29` of 87.20 limit).
  Contract says report and do not proceed, so no merge, no repair, no row queued.
- **Cause, not a wedged card**: nvidia-smi answered both probes 5 s apart, steady at
  100 % util / 11425 MiB of 12227; the consumer is `llama-perplexity.exe` (pid 90260,
  `C:\Users\kevin\ai_bench\staged-llamacpp-b13876\bin`, 35.9 GB working set) - the live
  local-llm-lab round `muse-glimmer-true8gb-quantization-improvement` (driver pid 4432,
  claimed 00:44:51, run log `plan-20270102-004451-...`, budget 240 min) that the 00:44
  cycle left running. Its acceptance is a 30/30 battery and KLD/PPL measurement, so the
  memory and GPU pressure is the row's own workload, not a leak or a stray.
- **Round left alone** (disjoint repo, not mine to stop; overseen by the driver).
  WSL Ubuntu Stopped. harness-lab tree clean at `6ac03c73` (`origin/master` matched at
  read; `git rev-parse HEAD origin/master` was read before fetch, no drift seen).
- **Not reached because of the stop**: held/review PRs from the brief were none; the
  blocked rows (local-llm-lab `laptop-swarm-single-vs-planner-reviewer-2027-01-01`,
  zimage-native `port-gaps`) were unchanged from 00:44 and neither a checker defect;
  harness-lab pending 1 (`merge-approval-identity`, preflight `released` at 00:46:28).
  Nothing in the fleet is blocked by this cycle's inaction - the next tick can preflight
  and claim as soon as the round's memory is released.
- **Left for Kevin**: nothing new. Prior opens unchanged: Q85, Q84, Q83, Q81, Q80, Q78,
  Q71, Q73, Q74, zimage-native `port-gaps`, local-llm-lab laptop row.

## 01:30 (cycle 1 of 1, 20 min budget)

- **No stop condition.** free physical 17.03 GiB (gate 6), commit headroom 15.36 GiB (gate 4);
  nvidia-smi answered both probes 5 s apart at 1576 MiB of 12227; no llama-server or
  llama-perplexity; WSL Ubuntu Stopped. The 01:00 stop condition (0.78 / 2.29 GiB, the
  perplexity phase of the live local-llm-lab round) has cleared on its own; the round was
  left alone.
- **Held / review PRs: none.** `gh pr list --state open` returned `[]` for harness-lab,
  swarm-lab, local-llm-lab, iimage, plan-loop. Nothing to merge or review.
- **Blocked rows: two, neither a checker defect.** local-llm-lab
  `laptop-swarm-single-vs-planner-reviewer-2027-01-01` (the 8 GB RTX 4060 laptop is absent and
  the request forbids a desktop run - environment); zimage-native `port-gaps` (decide-fate).
  `plan-status.ps1` on `C:/Users/kevin/zimage-native` failed only because the path is
  `C:\Users\kevin\zimage\zimage-native` per devloop.json; its block is unchanged from 00:44.
- **The 00:44 row landed:** `merge-approval-identity` done at `5a483849` (merge of
  `18764b8a`, 111 s, gate exit 0). harness-lab was 135 done of 135 with the queue dry, so a
  fresh row was queued (below). Ledgers: harness-lab now pending 1 | done 135 of 136;
  local-llm-lab running 1 | done 66 | blocked 1 of 68 (driver alive pid 4432);
  diagram-bench 1 pending frozen under the `noRounds` prefix (Q71).
- **Queued one fresh row** from `HARNESS-NEWS-2027-01-02.md` ranked shortlist 2 (measured in
  that scan: check-skills-spec.py scans 61 SKILL.md files under ~/.omp/vendor and ~/.omp/skills
  with ROOTS hard-coded at line 17; config.yml registers 46 files in three directories and not
  superpowers; one duplicate `name:` `test-driven-development` in agent-skills and superpowers;
  gstack #6056 says two skills sharing a name load neither; the protocol check has a known-bad
  fixture but no clean must-allow arm). Contract: `a-skill-name-is-unique-among-the-registered-roots`
  (feature, small, 45 min, origin market), commit `ebff5b0d` (pushed; `5a483849..ebff5b0d`).
  `tools/check-skills-spec.py` gains a duplicate-name error (`duplicate name <name>: <file1>,
  <file2>`, exit 1, one per shared name), `--json duplicates` as {name, files}, `--registered`
  (scan only skills.customDirectories of ~/.omp/agent/config.yml) and `--config PATH`, an
  absent configured root or a missing customDirectories key an error by name; fixtures
  `tools/fixtures/duplicate-skills/` (root-a/same-name, root-b/same-name) and
  `tools/fixtures/clean-skills/` (unique-alpha, unique-beta); spec-baseline.txt accepts the new
  duplicate error; evidence note `docs/evidence/a-skill-name-is-unique-among-the-registered-roots.md`.
  Gate `tools/gate-skill-duplicate-name.py`: 7 FAIL at base; check-task-set 136 rows ok,
  check-row-id-path OK (189 chars), check-docs ok. Preflight 01:32:12 **released**.
- Left for Kevin: Q85 (shortlist items 2 and 7 of 01-01), Q84, Q83, Q81, Q80, Q78, Q71, Q73,
  Q74, zimage-native `port-gaps`, local-llm-lab laptop row. Next session: 01-02 shortlist items
  1 (clean must-allow arm for protocol-check), 3 (delivery gate for a changed acceptance) and
  4 (harness-compare exposure/weighting) are still unfiled; item 2 is this row.

## 02:00 (cycle 1 of 1, 20 min budget)

- **No stop condition.** free physical 20.65 GiB (gate 6), commit headroom 15.44 GiB (gate 4)
  at 02:00:43; nvidia-smi answered twice 5 s apart at 0 % / 1561 MiB of 12227; no llama-server
  or llama-perplexity; WSL Ubuntu Stopped.
- **Held / review PRs: none.** `gh pr list --state open` returned `[]` for harness-lab,
  swarm-lab, local-llm-lab, iimage, plan-loop, zimage-native. Nothing to merge or review.
- **Blocked rows: two, neither a checker defect.** local-llm-lab
  `laptop-swarm-single-vs-planner-reviewer-2027-01-01` (8 GB RTX 4060 laptop absent and the
  request forbids a desktop run - environment; request side verified, gate-swarm-laptop OK,
  check-docs exit 0); zimage-native `port-gaps` (decide-fate, preflight unclassified
  2026-12-14, work handed to iimage). No repair.
- **The 00:44 local-llm-lab round is still live** (disjoint repo, left alone):
  `muse-glimmer-true8gb-quantization-improvement` claimed 00:44:51, heartbeat alive (elapsed
  4,547 s), driver pid 4432, budget 240 min. The `omp-fleet-round` task is Running with it
  (IgnoreNew drops new ticks and no skip is logged), so no fleet round runs until it ends -
  harness-lab's pending rows wait for it. Nothing in the fleet is blocked by this cycle.
- **Queued one fresh row** from HARNESS-NEWS-2027-01-02 ranked shortlist 1 (TrustContrast,
  arXiv 2612.50113): `the-spec-checker-accepts-a-clean-fixture` (feature, small, 45 min,
  origin market). Commits `739b54a2` (row) + `bc4f643c` (gate), pushed `204a9970..bc4f643c`.
  - Contract: `tools/fixtures/good-skills/{good-alpha,good-beta}/SKILL.md` (valid skills the
    checker accepts: exit 0, checked >= 2, errors empty); a clean-fixture arm in
    `tools/protocol-check.ps1` (Pass 'spec checker accepts the clean fixture (<n> skills,
    0 errors)'; Fail 'spec checker REJECTED the clean fixture: ...'; Fail 'no must-allow
    fixture: ...' when absent) beside the bad-fixture arm; gate
    `tools/gate-spec-clean-fixture.py` (5 FAIL at base) which builds a throwaway repo and
    requires protocol-check green on a clean fixture, red on a corrupted copy (name !=
    directory) with -SpecRoot clean, and red on a missing fixture; evidence
    `docs/evidence/the-spec-checker-accepts-a-clean-fixture.md`; check-docs exit 0.
  - Satisfiability measured in a throwaway worktree with a reference implementation: gate
    all PASS, exit 0; the worktree and branch were removed (nothing kept).
  - Checks: check-task-set 137 rows ok, check-row-id-path OK (171 chars, limit 259),
    check-docs ok.
  - Preflight 02:04:11: **released** (FAIL: fixture tools/fixtures/good-skills holds
    good-alpha and good-beta). harness-lab 2 pending of 137; the head row
    `a-skill-name-is-unique-among-the-registered-roots` re-measured released at 02:04:08.
- Left for Kevin: Q85, Q84, Q83, Q81, Q80, Q78, Q71, Q73, Q74, zimage-native `port-gaps`,
  local-llm-lab laptop row. Next session: 01-02 shortlist items 3 (delivery gate for a
  changed acceptance), 4 (harness-compare exposure/weighting), 5 (precedent list), 6, 7 are
  unfiled; item 1 is this row. Cycle note: `docs/MANAGER-CYCLE-2027-01-02.md`.

## 02:45 (cycle 1 of 1, 20 min budget)

- **No stop condition.** free physical 35.72 GiB (gate 6), commit headroom 16.76 GiB (gate 4);
  nvidia-smi answered twice 5 s apart at 0 % / 3 %, 1571 MiB of 12227; no llama-server, no
  llama-perplexity; WSL Ubuntu Stopped; harness-lab tree clean at `d98ca34c` (HEAD ==
  origin/master ref). No `logs/run-plan.pid` (round idle); `omp-fleet-round` task Ready, next at
  02:59:09.
- **Held / review PRs: none** (brief's measured state; nothing to merge or review).
- **Blocked rows: three, none a checker defect.** local-llm-lab
  `laptop-swarm-single-vs-planner-reviewer-2027-01-01` (environment: 8 GB laptop absent); the
  00:44 round `muse-glimmer-true8gb-quantization-improvement` ended **blocked** at commit
  `ff1e1d5bc7` (6 Q8_0-imatrix candidates worse on WikiText-2, best E 10.203; dkl-probe needs a
  96 GB host or GPTQ - a measured row result, not a false block); zimage-native `port-gaps`
  (decide-fate, unchanged since 12-14; work landed in iimage, repo stops per RESUME). No repair.
- **Claimability:** preflight 02:47-02:48 on harness-lab's 3 pending rows - all **released**:
  head `a-skill-name-is-unique-among-the-registered-roots`, `the-spec-checker-accepts-a-clean-fixture`,
  and the row queued below. diagram-bench's 1 pending (`recent-window-measurement`) is the Q71
  frozen row, left.
- **Queued one fresh row** `harness-compare-exposure-and-weighted-lift` (feature, small, 45 min,
  origin market) from HARNESS-NEWS-2027-01-02 shortlist 4 (NVIDIA/SkillEvaluator #1325/#1326/#1329),
  commits `1a2584f3` (row) + `352dcd70` (gate), pushed.
  - Contract: `tools/harness-compare.py` `comparison_pair` gains `weighted_lift` ((first - plain) /
    common), `per_attempt_lift` (first/sessions - plain/sessions, None when not captured) and
    `exposed` (`exposed_tasks` ∩ common, None without the key); exposed == 0 → `withheld` with a
    reason naming no activation/withheld, never ranked; the lead clause prints weighted lift,
    per-attempt lift and exposure; new offline `--selftest-exposure`; evidence
    `docs/evidence/harness-compare-exposure-and-weighted-lift.md`.
  - Gate `tools/gate-harness-compare-exposure-and-weighted-lift.py`: **23 FAIL at base**, exit 1
    (`--selftest-disagreements` and check-docs passed at base). check-task-set 138 rows ok,
    check-row-id-path OK (175 chars, limit 259), check-docs ok. Preflight 02:48:02 **released**.
- **Shortlist item 3 unfiled on purpose:** Midcourse Sentinel's delivery gate (arXiv 2612.50768)
  targets `plan-loop/scripts/run-plan.ps1`, which is not a devloop project, so no fleet row can
  carry that change - recorded in the row's note; needs a person or a plan-loop-owned row.
- Left for Kevin: Q85, Q84, Q83, Q81, Q80, Q78, Q71, Q73, Q74, zimage-native `port-gaps`,
  local-llm-lab laptop row, shortlist item 3 (plan-loop). Next session: 01-02 shortlist items 5
  (precedent list, ~20 min), 6 (skill evidence ledger, 1-2 h), 7 (paid behaviour case) are
  unfiled.

## 04:00 (cycle 1 of 1, 20 min budget)

- **No stop condition.** free physical 36.18 GiB (gate 6), commit headroom 53.82 GiB (gate 4);
  nvidia-smi answered twice 5 s apart at 0 % / 1570 MiB of 12227; no llama-server or
  llama-perplexity; WSL Ubuntu Stopped; no logs/run-plan.pid (round idle); omp-fleet-round
  Ready, omp-manager-cycle Running (this cycle).
- **Held / review PRs: none** (brief's measured state; nothing to merge or review).
- **Blocked rows: three, none a checker defect.** local-llm-lab
  `laptop-swarm-single-vs-planner-reviewer-2027-01-01` (environment: 8 GB laptop absent) and
  `muse-glimmer-true8gb-quantization-improvement` (measured row result, 6 Q8_0-imatrix
  candidates worse on WikiText-2, ended blocked 03:xx at `ff1e1d5bc7`); zimage-native
  `port-gaps` (decide-fate, work in iimage). No repair.
- **The 03:44 round landed:** `the-spec-checker-accepts-a-clean-fixture` done at `b29e330e5`
  (03:44:48-03:52:01, 7.03 min measured, gate exit 0); harness-lab 138 done of 138, queue dry,
  tree clean at `b29e330e` == origin/master. diagram-bench's 1 pending
  (`recent-window-measurement`) is the Q71 frozen row under the noRounds prefix - left.
- **Queued two fresh rows** from HARNESS-NEWS-2027-01-02 ranked shortlist 5 and 6:
  1. `a-briefs-precedent-list-is-capped-and-recorded` (feature, small, 45 min, origin market),
     commit `cee82822` (pushed). tools/precedent.py: `precedent(rows, supersedes, limit=8)`
     caps shown at 8 accepted rows, keeps a superseded row MARKED (superseded_by from
     docs/rows/<newer>.json `supersedes`), `exposures(brief_text, root)` measures what paths a
     brief names (docs/PLAN.json's accepted task count, a row file = 1), `dump(brief)` returns
     verdict bounded/unbounded with `unbounded_by`, `record(root, brief)` appends idempotently
     to docs/precedent-shown.jsonl; CLI --dump/--record. Measured here: the newest worker
     brief names docs/PLAN.json (400,762 bytes, 138 accepted rows) - unbounded. Gate
     `tools/gate-brief-precedent.py`: 2 FAIL at base. Preflight 04:02:51 **released**.
  2. `a-skill-evidence-ledger-with-a-context-bill` (feature, medium, 60 min, origin market),
     commit `7f8b4889` (pushed). tools/skill-evidence.py: registered_skills from
     skills.customDirectories (reuses check-skills-spec.py read_custom_directories),
     token_estimate (max(1, round(chars/4)), band 60-140 %), ledger_text (status
     helps/mixed/no-effect/hurts/untested, a non-untested status needs a source else
     ValueError), check_ledger refusing a missing/stray skill, a stale token row, a wrong
     status or a wrong total; CLI --write/--check; docs/SKILL-EVIDENCE.md is the generated
     ledger for this machine's 46 registered skills. Gate `tools/gate-skill-evidence-ledger.py`:
     3 FAIL at base. Preflight 04:03:44 **released**.
  - harness-lab now 2 pending of 140, both preflight released; head row
    `a-briefs-precedent-list-is-capped-and-recorded`. check-task-set 140 rows ok,
    check-row-id-path OK (183 and 177 chars, limit 259), check-docs ok.
- **Shortlist item 7 not queued:** the paid behaviour case costs paid tokens or local-model
  time (~1 h to write), so it is left for a person; shortlist item 3 (plan-loop delivery gate)
  remains a non-devloop target.
- Left for Kevin: Q85, Q84, Q83, Q81, Q80, Q78, Q71, Q73, Q74, zimage-native `port-gaps`,
  local-llm-lab laptop row, shortlist item 3 (plan-loop), item 7 (paid). Cycle note:
  `docs/MANAGER-CYCLE-2027-01-02.md` (section 04:00).

## 04:40 (cycle 1 of 1, 20 min budget)

- **No stop condition.** free physical 35.47 GiB (gate 6), commit headroom 55.02 GiB (gate 4);
  nvidia-smi answered twice 5 s apart at 0 % / 1596 MiB of 12227; no llama-server or
  llama-perplexity (ollama tray pair only, nothing resident); WSL: no running distributions;
  no held/review PRs (`gh pr list --state open` empty on harness-lab, swarm-lab, local-llm-lab,
  iimage, plan-loop). Nightly 2027-01-02T02:30 passed in every repo with a nightly.log read
  (iimage, fc, sim, tile-lab, local-llm-lab, harness-lab).
- **A round is live in harness-lab itself**: `a-skill-evidence-ledger-with-a-context-bill`
  (medium, 60 min) claimed 04:29:51, driver pid 109712, heartbeat alive, worktree under
  harness-lab-work. Ledger: running 1 | done 139 | blocked 0 of 140. Left alone.
- **Blocked rows: three, none a checker defect.** local-llm-lab
  `laptop-swarm-single-vs-planner-reviewer-2027-01-01` (environment) and
  `muse-glimmer-true8gb-quantization-improvement` (measured row result, 6 Q8_0-imatrix
  candidates worse on WikiText-2, blocked at `ff1e1d5bc7`); zimage-native `port-gaps`
  (decide-fate, work in iimage). No repair.
- **Nothing queued this cycle.** The 2027-01-02 HARNESS-NEWS shortlist is exhausted bar the
  two person items already recorded: item 3 (plan-loop delivery gate, Q85 non-devloop target)
  and item 7 (paid behaviour case, paid tokens or local-model time - must not start
  inference). Section 2's two candidates (gstack #693 budget-ledger race, gaia #12289 decimal
  comma) both say "reading only / no files today", so no row is drawn from them.
- **Steering refused by the manager surface**: `manager.py --say harness-lab --row
  a-briefs-precedent-list-is-capped-and-recorded --text ...` answered `ok: false` ("a round is
  live in this repository ... steering waits until it ends and can be sent again then"). The
  judgement is recorded here instead: `tools/precedent.py` landed (merge `3d6ad7b3`, 04:22) as
  a module with a CLI and **no caller** - nothing invokes `record()` when a worker brief is
  written, because the worker brief is built by plan-loop's New-Brief (engine change, Q85).
  Do not queue a harness-lab row claiming the brief is bounded/recorded until Q85 is answered.
- **Left for Kevin:** Q85 (engine rows / the precedent wiring), Q84, Q83, Q81, Q80, Q78, Q71,
  Q73, Q74, zimage-native `port-gaps`, local-llm-lab laptop row, shortlist item 3 (plan-loop)
  and item 7 (paid). Next cycle: re-read the live round's verdict; harness-lab queue goes dry
  when it lands (140 of 140), so the next fresh rows must come from the 2027-01-03 scan or a
  person's answer to Q85. Cycle note: `docs/MANAGER-CYCLE-2027-01-02.md` (section 04:40).

## 05:00 (cycle 1 of 1, 20 min budget)

- **No stop condition** (05:00:21: free physical 35.94 GiB, commit headroom 18.11 GiB (limit
  71.96 GiB); nvidia-smi answered twice 5 s apart at 1 % / 0 %, 1570 MiB of 12227; no
  llama-server/llama-perplexity; WSL no running distributions; no run-plan.pid in harness-lab
  or local-llm-lab; `omp-fleet-round` Ready, last result 0 at 04:59). Held/review PRs: none
  (`gh pr list --state open` empty on harness-lab, swarm-lab, local-llm-lab, iimage,
  plan-loop, zimage-native, diagram-bench). Nightly: harness-lab sweep pass 02:30.
- **Blocked rows unchanged, no repair**: local-llm-lab 2 of 68
  (`laptop-swarm-single-vs-planner-reviewer-2027-01-01` - environment: laptop paths/tailnet
  absent on the desktop, 66 done; `muse-glimmer-true8gb-quantization-improvement` - measured
  blocked at `ff1e1d5bc7`, 6 Q8_0-imatrix candidates worse on WikiText-2), zimage-native
  `port-gaps` (decide-fate, work handed to iimage; Q71-adjacent). None is a checker defect.
- **The fleet is dry**: harness-lab 140/140 done (the 04:29 round
  `a-skill-evidence-ledger-with-a-context-bill` landed at `48bea857` at 04:37, and the
  04:14 round `a-briefs-precedent-list-is-capped-and-recorded` at `3d6ad7b3`), every other
  project pending 0 except diagram-bench's 1 frozen under the `ai_bench` noRounds prefix
  (Q71; fleet-round log 04:44 and 04:59 each skip it and take no row - correct, nothing else
  pending). 2027-01-02 news shortlist 3 is plan-loop (Q85) and 7 is the paid behaviour case.
- **Queued `a-note-header-parses-the-same-under-field-rewrites`** (feature, small, 45 min,
  origin market) from HARNESS-NEWS-2027-01-01 ranked shortlist 5 (arXiv 2612.51150 GraphMeta:
  rewriting a handoff into an equivalent form and checking provenance predicts 51 of 152
  later failures against 8 for repeated runs) - **unfiled since 2027-01-01**, the one open
  record item. Commit `78276807` (pushed): docs/rows/<id>.json,
  tools/fixtures/notes/handoff-note.txt, tools/gate-note-field-invariance.py (1 FAIL at base:
  tools/note-fields.py absent). Preflight 05:02:36 **released**; harness-lab 1 pending of 141.
- Left for Kevin: Q85 (where plan-engine changes are queued - blocks 2027-01-01 items 2 and 7,
  2027-01-02 item 3, and wiring tools/precedent.py into the brief), Q84, Q83, Q81, Q80, Q78,
  Q71 (diagram-bench registered under noRounds), Q73, Q74, zimage-native `port-gaps`,
  local-llm-lab laptop row, 2027-01-02 shortlist item 7 (paid behaviour case). Next session:
  2027-01-02 record is exhausted; the 2027-01-01 record is exhausted too (item 5 filed here).
  Cycle note: this section.

## 08:00 (cycle 1 of 1, 20 min budget) - STOP CONDITION: a worker round is writing this tree

- **No resource stop condition** (08:00-08:02: free physical 34.60 GiB, commit headroom 16.73 GiB;
  nvidia-smi answered twice 5 s apart at 4 % then 3 %, 1637 MiB of 12227; no llama-server or
  llama-perplexity; WSL Ubuntu Stopped). Held/review PRs: none (brief). Nightly 2027-01-02T02:30
  passed in every repo read: iimage app-driven 87.8 s, fc 199.6 s, sim 147 s, tile-lab 2.8 s,
  local-llm-lab 0.4 s, harness-lab 2.1 s.
- **Blocked rows unchanged, none a checker defect, no repair**: local-llm-lab 2 of 68
  (`laptop-swarm-single-vs-planner-reviewer-2027-01-01` - environment: request is for the 8 GB
  RTX 4060 laptop, worker ran on the desktop; `muse-glimmer-true8gb-quantization-improvement` -
  measured blocked at 6 Q8_0-imatrix candidates worse on WikiText-2); zimage-native `port-gaps`
  (decide-fate, work handed to iimage). Nothing new in either note.
- **Unexpected concurrent actor at 08:00:28-08:01:02 (not this cycle)**: an external process
  (pid 5284, since exited) committed `62189759` queueing the two remaining HARNESS-NEWS-2027-01-02
  shortlist items - 3 `a-delivery-gate-for-a-changed-acceptance` and 7
  `a-paid-behaviour-case-for-a-skill` (gates `tools/gate-delivery-gate-acceptance.py`,
  `tools/gate-paid-behaviour-case.py`) - then launched two `tools/rounds.ps1` at 08:00:57:
  `-Only local-llm-lab -Minutes 240` (pid 54200) and `-Only harness-lab -Minutes 120` (pid 121108,
  which spawned driver pid 56560 with `-Test 'cmd /c "python tools/check-docs.py --root . &&
  python tools/check-claims.py --root ."'`). The commit is pushed and origin/master matches.
- **STOP CONDITION - a worker round is writing the same tree**: harness-lab row
  `a-delivery-gate-for-a-changed-acceptance` claimed 08:01:02 by driver pid 56560 (claim file
  .git/plan-claims/..., worktree `C:\Users\kevin\harness-lab-work\a-delivery-gate-for-a-changed-acceptance`
  at b13abedd, budget 60 min); its bookkeeping commit `b13abedd` is on master. This cycle wrote
  these two note files only and touched nothing the round owns; committed immediately so the
  trunk is clean before the round can merge.
- **local-llm-lab now has TWO workers on one repository** - a violation of the one-worker rule,
  reported not killed (not this cycle's work): fleet-round's `the-latest-llamacpp-tag-b13915-is-
  staged-with-checksum-verified-assets` (claim pid 16628, started 07:59:54, worker omp.exe pid
  23564 alive, worktree `local-llm-lab-work\the-latest-llamacpp-...`, heartbeat alive) AND the
  concurrent rounds.ps1's `unsloth-fork-readbacks-1226-1225` (driver pid 78392, claim 08:01:02).
  The second round's attempt on the-latest-llamacpp was refused by the claim
  (`plan-20270102-080100-...log`: "held ... a concurrent worker"), yet the ledger now shows
  the-latest-llamacpp **pending** (updated 08:01:57) while its claim file still names pid 16628
  and its worker is alive - a state/claim divergence for a person to resolve.
- **Claimability**: the remaining pending harness-lab row `a-paid-behaviour-case-for-a-skill`
  preflight 08:01:09 **released** (base b13abedd, exit 1: `docs/evidence/a-paid-behaviour-case-for-a-skill.md`
  is missing). Both new gates fail at base. Nothing queued: 2027-01-02 record exhausted (items 3
  and 7 were queued externally 08:00:28); no repair needed.
- Left for Kevin: the local-llm-lab two-worker collision and pending-while-claimed row; Q85, Q84,
  Q83, Q81, Q80, Q78, Q71, Q73, Q74; zimage-native `port-gaps`; local-llm-lab laptop row.
  Cycle note: this section.

## 08:30 (cycle 1 of 1, 20 min budget)

- **No stop condition** (08:30:11-08:32: free physical 33.83 -> 33.85 GiB (gate 6), commit headroom
  15.88 -> 15.99 GiB (gate 4) of 71.96; nvidia-smi answered twice 5 s apart 0 % / 1663 MiB then
  7 % / 1637 MiB of 12227; no llama-server, llama-perplexity or llama-cli; WSL: no running
  distributions; logs/manager.pid 08:29 is this launch's launcher; no logs/run-plan.pid in
  harness-lab).
- **Held / review PRs: none.** `gh pr list --state open` returned `[]` for harness-lab, swarm-lab,
  local-llm-lab, iimage, plan-loop, zimage-native and diagram-bench. Nothing to merge or review.
- **Blocked rows: three, none a checker defect, no repair.** local-llm-lab 2 of 76
  (`laptop-swarm-single-vs-planner-reviewer-2027-01-01` environment - 8 GB laptop absent, request
  forbids a desktop run; `muse-glimmer-true8gb-quantization-improvement` measured blocked at
  `ff1e1d5bc7`); zimage-native `port-gaps` (decide-fate, work handed to iimage; worktree shows
  only `M logs/nightly.log`).
- **A round is live in local-llm-lab, left alone** (disjoint repo): `strata-v0-2-49-declaration-
  readbacks` (driver pid 96660, published in logs/run-plan.pid, claim in .git/plan-claims).
  Ledger running 1 | done 68 | blocked 2 of 76; pending 5. The 08:00 two-worker collision resolved
  itself: `the-latest-llamacpp-tag-b13915-...` merged at `5431ace`, `unsloth-fork-readbacks-1226-
  1225` at `7daafac`.
- **Claimability (08:31).** harness-lab 143 done | 1 pending of 144 (head row
  `plan-loop-refuses-a-changed-acceptance-at-delivery`, preflight 08:31:02 **released**,
  `CHECK FAILED: the delivered commit did NOT land on master: expected 'base', got 'work'`).
  local-llm-lab with `-Main main`: head row `ollama-comfyui-colibri-declaration-edits-0102`
  **released**; 3 further pending rows **released**; the last pending row
  `unsloth-fork-1226-1225-build-and-two-runs` is **refused** (exits 0 at base) - not the head row,
  so no repair this cycle; record it for the cycle that reaches it. A plain preflight without
  `-Main main` calls all five unclassified (branch is main, as noted for swarm-lab 2027-01-01).
  diagram-bench 1 pending (`recent-window-measurement`) frozen under the noRounds prefix (Q71).
- **Landed since the 08:00 cycle (both by the live driver, not this cycle):**
  `a-delivery-gate-for-a-changed-acceptance` at `66bf137a` (08:10) and
  `a-paid-behaviour-case-for-a-skill` at `12601207` (08:22), which also filed the pending
  follow-up row `plan-loop-refuses-a-changed-acceptance-at-delivery`.
- **A delivery risk found in the pending head row and recorded as Q86.** Its acceptance runs the
  real runner (`C:/Users/kevin/plan-loop/scripts/run-plan.ps1`) in `-Expect refused` mode, but
  the row declares only the harness-lab fixture and evidence note - no harness-lab commit can
  produce the runner refusal. Left pending per contract (released head row); steering comment
  `docs/reviews/plan-loop-refuses-a-changed-acceptance-at-delivery-1f24a5cc.md` written through
  `manager.py --say` (committed `0979a517`, pushed).
- **Nothing queued: the record is exhausted.** HARNESS-NEWS-2027-01-02 ranked shortlist items 1-7
  are all filed (1,2,4,5,6 landed; 3 landed as `a-delivery-gate-for-a-changed-acceptance`; 7 as
  `a-paid-behaviour-case-for-a-skill`); HARNESS-NEWS-2027-01-01's items are exhausted too; §1.8 and
  §2.8 say files none, §2.3/§2.6 reading only, §3 photos-album has 0 untriaged. The next fresh
  rows come from the 2027-01-03 scan or Kevin's answer to Q85/Q86.
- Left for Kevin: Q86, Q85, Q84, Q83, Q81, Q80, Q78, Q71, Q73, Q74, zimage-native `port-gaps`,
  local-llm-lab laptop row. Also the local-llm-lab refused row `unsloth-fork-1226-1225-build-and-
  two-runs` for whoever reaches it. Cycle note: this section.

## 09:00 (cycle 1 of 1, 20 min budget)

- **No stop condition** (09:00-09:03: free physical 32.97 -> 33.11 GiB (gate 6), commit headroom
  15.59 GiB of 71.96 (gate 4); nvidia-smi answered twice 5 s apart 4 % then 0 %, 1637 MiB of
  12227; no llama-server, llama-perplexity or omp worker inference; WSL Ubuntu Stopped;
  logs/manager.pid 08:59 is this launch; no harness-lab logs/run-plan.pid).
- **Held / review PRs: none.** `gh pr list --state open` returned `[]` for harness-lab, swarm-lab,
  local-llm-lab, iimage, plan-loop, zimage-native and diagram-bench. Nothing to merge or review.
- **The 08:44 harness-lab round finished and blocked the head row.** `plan-loop-refuses-a-changed-
  acceptance-at-delivery` was claimed 08:44 by fleet-round and blocked at 08:51 (branch
  `plan/...` head `5eefb2d5`, reason: the runner change must land in
  `C:/Users/kevin/plan-loop/scripts/run-plan.ps1` (+ iimage copy), outside this repo's declared
  files; Q86). harness-lab ledger: pending 0 | running 0 | done 143 | blocked 1 of 144 - queue
  dry. No driver alive there.
- **A round is live in local-llm-lab, left alone** (disjoint repo):
  `ollama-comfyui-colibri-declaration-edits-0102` (driver pid 113432 in
  `logs/run-plan.pid`, owner w1, pos 75, small 15 min). Ledger before repair: pending 4 |
  running 1 | done 69 | blocked 2 of 76.
- **Claimability check found a refused head row, repaired (this cycle's one repair).**
  Preflight 09:01 with `-Main main` (branch is `main`): `the-b13915-build-readbacks-are-measured`,
  `modulator-pathguide-harness-ablation` and `tool-call-grammar-determinism-probes-b13876`
  **released**; `unsloth-fork-1226-1225-build-and-two-runs` (small, pos 76) **refused** - its
  acceptance named only `python tools/check-docs.py --root .`, which exits 0 at base `6f91f7c`
  (`plan-status next:` already pointed at it; 3 passed over by the small-before-medium band).
  Queued `the-unsloth-fork-build-row-names-a-gate-that-fails-at-base` (small, 15 min, pos 77,
  commit `9b9eb4c` pushed in local-llm-lab): `tools/check-row-acceptance-gate.py` (a row's first
  acceptance command must be a `tools/*.py` gate, not check-docs/check-rows, must exist and exit
  non-zero at base; FAIL at base naming check-docs.py; all four directions tested in a temp
  fixture) + the row (files: the refused row's json and
  `tools/gate-unsloth-fork-1226-1225-build.py`). Blocked the refused row in the plan-state store
  with the measured verdict (`refused at preflight 2027-01-02 09:01 ...`); ledger now pending 4 |
  running 1 | done 69 | blocked 3 of 77; `next:` is the repair row, preflight 09:03 **released**.
- **Q87 filed**: the blocked row's own note gates the fork build (AGPLv3 fork, two GPU runs) on
  Kevin's sanction; a later cycle reopens it after the repair lands only with that sanction.
- **Nothing else queued**: 2027-01-02 and 2027-01-01 news shortlists exhausted; harness-lab's 1
  blocked row is the Q86 runner-seat row; diagram-bench 1 pending is frozen (Q71).
- Left for Kevin: Q87, Q86, Q85, Q84, Q83, Q81, Q80, Q78, Q71, Q73, Q74, zimage-native
  `port-gaps`, local-llm-lab laptop row. Cycle note: this section.

## 09:30 (cycle 1 of 1, 20 min budget)

- **No stop condition** (09:30-09:33: free physical 33.04 GiB (gate 6), commit headroom 56.45 GiB
  (gate 4); nvidia-smi answered twice 5 s apart 0 % / 1637 MiB then 2 % / 1637 MiB of 12227; no
  llama-server, llama-perplexity or llama-cli; WSL: no running distributions; logs/manager.pid
  71368 is this launch's launcher; harness-lab has no logs/run-plan.pid).
- **Held / review PRs: none.** `gh pr list --state open` returned `[]` on harness-lab,
  swarm-lab, local-llm-lab, iimage, plan-loop, fc, zimage-native and diagram-bench.
- **The 09:00 repair landed and cleared the refusal.** local-llm-lab row
  `the-unsloth-fork-build-row-names-a-gate-that-fails-at-base` merged at `61beef2b76d1`
  (09:21:25, done). `unsloth-fork-1226-1225-build-and-two-runs`'s acceptance on origin/main now
  names `python tools/gate-unsloth-fork-1226-1225-build.py`, which exists at base and exits 1
  (`docs/evidence/unsloth-fork-1226-1225-build-and-two-runs.md is missing`, re-measured 09:31),
  so the row would preflight **released** rather than refused.
- **The row stays blocked on Q87 (Kevin's sanction), not on a checker defect.** Its own note
  gates the fork build (AGPLv3 fork, two base branches, two ~20 min runs) on Kevin; the 09:00
  cycle set the re-open condition as "repair on main AND Kevin's answer". Store note updated
  with the measurement (09:31:17); Q87 carries the update.
- **A round is live in local-llm-lab, left alone** (disjoint repo): `the-b13915-build-readbacks-
  are-measured` claimed 09:29 by w1 (driver pid 75384 published in logs/run-plan.pid). Ledger
  pending 2 | running 1 | done 71 | blocked 3 of 77; the two pending rows
  (`modulator-pathguide-harness-ablation`, `tool-call-grammar-determinism-probes-b13876`) share
  `results/` with the running row, so "nothing claimable" is the normal overlap, not a stuck
  queue. No preflight needed: those rows preflighted released at 08:31.
- **Ledgers.** harness-lab pending 0 | done 144 | blocked 1 of 145
  (`plan-loop-refuses-a-changed-acceptance-at-delivery`, the Q86 runner-seat row - queue dry,
  left for Kevin); swarm-lab 0/8; local-llm-lab as above; iimage 0/237; score 0/1;
  diagram-bench frozen (Q71); zimage-native `port-gaps` decide-fate.
- **Nightly (2027-01-02 sweep):** iimage sweep FAIL - `gate-installed-binary` (Q78) and
  `gate-press-queue` 238 s exit 1 (Q80, the same wheel-storm flake as 12-27..01-01); app-driven
  pass 87.8 s. harness-lab, local-llm-lab, swarm-lab nightly pass. Both iimage failures already
  filed; nothing new to file.
- **Nothing queued**: 2027-01-02 and 2027-01-01 news shortlists exhausted (all ranked items
  filed/landed), no unrowed section item.
- Left for Kevin: Q87, Q86, Q85, Q84, Q83, Q81, Q80, Q78, Q71, Q73, Q74, zimage-native
  `port-gaps`, local-llm-lab laptop row. Cycle note: this section.

## Cycle 11:15 - STOP CONDITION

- **Stop condition tripped at 11:15:57: commit headroom 0.95 GiB** (`\Memory\Commit Limit` 76.28
  GiB, `\Memory\Committed Bytes` 75.33 GiB; gate 4 GiB). Free physical was 19.69 GiB (gate 6 GiB
  OK). No merge, no repair, no row queued; cycle stopped and reported per contract.
- **Cause is the live local-llm-lab round, not a wedged card**: `llama-server` pid 94520 resident,
  10.7 GiB working set; nvidia-smi answered twice 5 s apart (11:16:04 and 11:16:09): 25 %,
  10297 MiB of 12227 both times. Round `modulator-pathguide-harness-ablation` (size long, owner
  w1) started 10:59:51 (heartbeat elapsed 965 s, pid 16080 alive, driver pid 13252 in
  `logs/run-plan.pid`). Left running; WSL no running distributions.
- Held / review PRs: none (`gh pr list --state open` empty on harness-lab, local-llm-lab,
  zimage-native, diagram-bench, plan-loop, iimage, swarm-lab).
- Blocked rows unchanged, none a checker defect: harness-lab
  `plan-loop-refuses-a-changed-acceptance-at-delivery` (Q86/Q85 runner-seat row); local-llm-lab
  `laptop-swarm-single-vs-planner-reviewer-2027-01-01` (environment),
  `muse-glimmer-true8gb-quantization-improvement` (measured result, commit ff1e1d5bc7),
  `unsloth-fork-1226-1225-build-and-two-runs` (repaired acceptance, blocked on Q87 sanction);
  zimage-native `port-gaps` (decide-fate).
- Ledgers read through plan-status.ps1: harness-lab pending 0 | done 143 | blocked 1 of 144 (09:30's
  note reported 144 done of 145 - one fewer in the store; no harness-lab tree change since
  `cc3b0d0b`, recorded as a measurement, not acted on); local-llm-lab pending 0 | running 1 |
  done 74 | blocked 3 of 78; zimage-native pending 0 | done 1 | blocked 1 of 2; diagram-bench
  frozen under `ai_bench` noRounds (Q71). Nightly 01-02: harness-lab, local-llm-lab pass.
- Left for Kevin: Q87, Q86, Q85, Q84, Q83, Q81, Q80, Q78, Q71, Q73, Q74, zimage-native
  `port-gaps`, local-llm-lab laptop row. Next tick: re-measure the commit gate once the
  local-llm-lab round releases llama-server. Cycle note: this section.

## Cycle 11:45 - STOP CONDITION

- **Stop condition tripped: commit headroom 0.99-1.13 GiB** (11:45:33: Commit Limit 77.28 GiB,
  Committed 76.29 GiB; 11:46:02 re-measure: 76.15 GiB -> 1.13 GiB free; gate 4 GiB).
  Free physical 18.56-18.71 GiB (gate 6 GiB OK). Per contract: no merge, no repair, no row
  queued; cycle stopped and reported. Brief had no held or review PRs; `gh pr list --state
  open` returned `[]` on harness-lab, local-llm-lab, iimage, plan-loop, swarm-lab, zimage-native
  (diagram-bench unreadable - frozen tree, Q71).
- **Cause is the live local-llm-lab round, not a wedged card**: `llama-server` pid 94520
  resident, 10,241 MiB working set, started 11:04:22; nvidia-smi answered twice 5 s apart
  (24 % / 10310 MiB, 26 % / 10310 MiB of 12227). Round `modulator-pathguide-harness-ablation`
  (long, owner w1) started 10:59:51, driver pid 13252 alive (published in
  `C:\Users\kevin\local-llm-lab\logs\run-plan.pid`), heartbeat elapsed 2,754 s, 180 min budget.
  Left running; WSL: no running distributions; logs/manager.pid 89564 is this launch.
- Ledger read via plan-status.ps1 (`-Main main`): local-llm-lab pending 1 | running 1 | done 74 |
  blocked 2 of 78 - `next: nothing claimable - every pending task shares a file with a running
  task`. Blocked: `laptop-swarm-single-vs-planner-reviewer-2027-01-01` (environment: needs the
  8 GB laptop, not this desktop) and `muse-glimmer-true8gb-quantization-improvement` (measured
  result, commit ff1e1d5bc7). Neither a checker defect.
- **Recorded, not acted on**: the brief's fleet table and the ledger show local-llm-lab blocked
  3 -> 2 and pending 0 -> 1 since the 11:15 reading (`unsloth-fork-1226-1225-build-and-two-runs`
  now pending, not blocked; Q87 sanction status unchecked this cycle). harness-lab: pending 0 |
  blocked 1 of 145 (Q86 runner-seat row); zimage-native `port-gaps` decide-fate.
- Left for Kevin: Q87, Q86, Q85, Q84, Q83, Q81, Q80, Q78, Q71, Q73, Q74, zimage-native
  `port-gaps`, local-llm-lab laptop row. Next tick: re-measure the commit gate once the round
  releases llama-server (same stop as 11:15 - the round has held it for two cycles now).
  Cycle note: this section.
