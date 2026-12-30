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
