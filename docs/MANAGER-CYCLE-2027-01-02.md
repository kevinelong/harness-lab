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
