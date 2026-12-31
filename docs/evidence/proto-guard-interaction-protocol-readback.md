# Evidence - arXiv 2612.48936 "ProtoGuard": formal interaction protocols lift agent-team completion 4.1% -> 98.9% and cut token cost 91.5% (2026-12-31)

Task: `proto-guard-interaction-protocol-readback`.

## Change

Read-only readback plus the consequence this lab records; no tool change outside this
row's gate (`tools/gate-proto-guard-interaction-protocol-readback.py`, seeded red at base
and green with this file). The row is `kind: none`, read-only: it does not change
`run-plan.ps1`, `tools/rounds.ps1`, or any loop code.

Source: `HARNESS-NEWS-2026-12-31.md` section 1.4 (outside the seven-item shortlist) and
the row `docs/rows/proto-guard-interaction-protocol-readback.json`. The arXiv abstract
page was re-read on **2026-12-31** at `https://arxiv.org/abs/2612.48936`.

Note: `docs/RESUME.md`, `docs/LINEAGE-PLAN.md` and `docs/PLAN.json` are not present in
this worktree (the generated index lives on the trunk); the row, the scan section and the
abstract were read instead.

## Source finding - arXiv 2612.48936 "ProtoGuard: Safe and Token-Efficient LLM Agent Interaction Through Formal Protocols"

Authors: Tzu-Chun Chen, Sibtain Hamayun, Ping Hou, Yang Li, Trang Thi Nguyen, Nobuko
Yoshida. Submitted **2026-12-30** (17:33Z per the scan), announced **2026-12-31**.
Categories: cs.AI, cs.MA.

- **Design (abstract, re-read 2026-12-31):** multi-agent interactions are specified as
  **multiparty session types** (MPST), which give guarantees of communication safety and
  progress. An **LLM drafts** a global protocol; a **checker validates and refines** it for
  formal validity and derives **role-specific contracts**. Those contracts govern
  execution through agent prompts, **deterministic monitoring**, **pre-delivery gating**,
  and **protocol-aware scheduling**. Runtime enforcement preserves the validated
  protocol's guarantees by construction without constraining task-specific decisions.
- **Measured (abstract):** across multi-agent benchmarks and LLMs, macro-averaged goal
  completion rate (GCR) rises from **4.1%** under the **skills-only baseline**
  (role-specific instructions without protocol support) to **98.9%** under the full
  configuration; **runtime enforcement eliminates delivered protocol violations** (no
  protocol violations); **mean execution time falls from 249.6 s to 47.6 s**; **runtime
  token cost per trial run falls by 91.5%**; three external workflow baselines achieve at
  most **22.6%** GCR.
- **Failures named:** workflow graphs and structural I/O type checks do not ensure
  interaction safety - agents may **deadlock**, **fail to propagate decisions**, or
  **act prematurely**. The scan phrases the last as **an action taken before approval**.
- **Caveats:** the skills-only baseline gives role instructions without protocol support
  and is a **low bar** for a 4.1% start; results are **macro-averaged** across
  benchmark-model settings; the protocol is **LLM-drafted** and depends on the checker
  and the session-type encoding.

### Correction to the scan - token cost is per trial run, not per successful run

The scan headline and section 1.4 say "mean token cost **per successful run** fell
91.5%". The arXiv abstract (re-read 2026-12-31) says **"runtime token cost per trial run
falls by 91.5%"**. The abstract is the primary source, so the lab records the figure as
**token cost per trial run**, not per successful run; the scan's `per successful run`
wording is the discrepancy. (The scan's "4.1% -> 98.9%", "no protocol violations" and
"mean execution time 249.6 s -> 47.6 s" direction matches the abstract; the abstract says
"act prematurely" where the scan says "action taken before approval" - the acceptance's
phrase comes from the scan and the paper body, not the abstract's wording.)

## Consequence for this lab and `run-plan.ps1`

- **The principle is already enforced at the ledger level.** `C:/Users/kevin/iimage/scripts/run-plan.ps1`
  enforces workflow rules deterministically at the ledger and filesystem level: the
  claim registry (`<git-common-dir>/plan-claims/<task-id>.json`), the merge lock, the
  declared-files check, the "branch must contain a commit" and "ledger must record a
  result" gates, and it refuses a task whose files collide with another live claim or
  whose changes fall outside the row's declared files. Those are the same shape as
  ProtoGuard's runtime monitoring and pre-delivery gating, applied to *plan rows* rather
  than to agent messages.
- **Not measured here.** Our surfaces have **no multi-agent message protocol to encode**:
  a worker is one session working a row's declared files, and the only cross-agent
  channels are the ledger, git branches and note files - there is no session-type
  protocol, role-specific contract, or multiparty conversation whose deadlock or
  decision-propagation could be checked. The finding is therefore recorded as a
  read-only consequence, **not measured** in this repository; ProtoGuard's 4.1% -> 98.9%
  and 91.5% numbers are the paper's, not ours, and none of them was reproduced locally.
- **What would change this:** if the lab ever adds a structured multi-worker protocol
  (typed handoff messages, per-role contracts, approval gates between agents), the
  MPST + deterministic monitor shape is the design to copy, and the three failures named
  (deadlock, non-propagating decisions, action before approval) are checkable properties
  to state before building it.

## What was measured

- Base, before this evidence file existed:
  `python tools/gate-proto-guard-interaction-protocol-readback.py` exit **1**
  (`gate: FAIL - docs/evidence/proto-guard-interaction-protocol-readback.md is missing`).
- Primary source re-read 2026-12-31: `https://arxiv.org/abs/2612.48936` returned the
  abstract with the figures quoted above and "token cost per trial run" (correction
  recorded).
- After writing this file: `python tools/gate-proto-guard-interaction-protocol-readback.py`
  exit **0**; `python tools/check-docs.py --root .` exit **0** (after regenerating
  `notes/INDEX.md` with `tools/notes-index.ps1`, as required for any new turn note).
- No benchmark was run; no code outside the gate was touched.

## Not done, and why

- No change to `run-plan.ps1` or any loop code: read-only `kind: none` row, and there is
  no multi-agent message protocol here to attach the enforcement to.
- No local reproduction of the paper's benchmarks (four multi-agent benchmarks, several
  models): out of scope for a read-only readback row and not declared in its files.
- No new plan row filed: with no message protocol to encode, the finding is a design
  reference, not a measured defect in our loop.

## What is now fragile

- The paper's protocol is LLM-drafted and checked by the authors' checker; a different
  LLM or checker could yield different protocols. Re-read the paper before citing the
  exact figures again.
- The scan's "per successful run" vs the abstract's "per trial run" is a wording drift
  that may repeat in later scans; prefer the abstract or the paper.
- The external-baseline ceiling (**22.6% GCR**) and the execution-time figures
  (**249.6 s -> 47.6 s**) are quoted from the abstract only, not from the paper body.
