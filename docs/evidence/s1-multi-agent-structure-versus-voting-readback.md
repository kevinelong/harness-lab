# Evidence - arXiv 2612.47592 readback: multi-agent structure adds little over majority voting, and the consequence for swarm-lab's voting arm (2026-12-31)

Task: `s1-multi-agent-structure-versus-voting-readback`.

## Change

Read-only readback. No tool changes in this row; `tools/gate-multi-agent-voting-readback.py`
(the row's seeded gate) is proved red before this file and green after it. The finding is read
back against the primary abstract (fetched 2026-12-31 from `export.arxiv.org/api/query?id_list=2612.47592`
and `arxiv.org/abs/2612.47592`) and against the measured swarm-lab baseline
(`C:/Users/kevin/swarm-lab/docs/evidence/single-agent-vs-planner-reviewer-baseline.md`,
2026-12-30). One consequence is stated for swarm-lab's voting arm.

## Source finding - arXiv 2612.47592 "Once the Model Reasons, Multi-Agent Structure Adds Little over Majority Voting"

Authors: Shi Wang, Chuyue Wang. Category cs.MA. Submitted **2026-12-30T02:14:42Z**;
announced in the arXiv listing of **2026-12-31**. `SOURCES.md` row and
`HARNESS-NEWS-2026-12-31.md` section 1.1 and shortlist item 1.

### What the abstract itself states (read 2026-12-31)

> We vary the reasoning effort of gpt-5-nano from minimal to high and compare aggregation, role
> prompts and graph selection with voting at the same number of calls. ... On multi-hop question
> answering, calls already agree on correctness at minimal effort. There, homogeneous solvers and
> an aggregator beat voting by **9.2 percentage points at 2.5 times the cost**, and changing the
> prompt alone also helps a single call. From medium effort on, no tested structure reliably beats
> voting on mathematics or question answering. On code at high effort, the best role set leads by
> **4.5 points (95% interval -0.1 to 9.1)** and homogeneous solvers by 4.1. We find **no reliable
> advantage from role specialization when pooling chains and stars**. We use single-agent
> agreement to allocate a pilot targeting **32 pairs of questions and graph sizes**. Across **90
> settings** the pilot agrees with the full experiment in **90% of trials** and detects **72% of
> gains of at least 3 points**, with **8% false alarms**. These results concern agents that share
> a model, question and objective.

### What is secondhand (Agents Watch 12-31 reading, recorded in the scan, NOT printed in the abstract)

- At medium effort the default role set **trails majority voting by 1.2 points on mathematics
  and 1.3 points on code**; one-sided 95% bounds -0.2 and +0.2; the +3-point gain is ruled out
  (Holm p = 0.003).
- At matched cost, structure trails on mathematics **68.4% vs 71.3%** at **$0.0033 per question**.
- Design detail (42 groups, 670 distinct questions; MATH level 5 / Omni-MATH, Codeforces,
  HotpotQA / MuSiQue; three other models on a reduced design).

Provenance note: the 1.2 / 1.3 figures are load-bearing for the screening decision and are
recorded here because the row's acceptance names them, but they come from Agents Watch's reading
of the paper, not from the abstract fetched today. The abstract-verified facts are the 9.2-point
and 2.5x cost, the 4.5-point (interval -0.1 to 9.1) / 4.1 code lead at high effort, the
no-pooled-role-specialization advantage, and the agreement pilot's 90% of 90 settings, 72%
detection of >=3-point gains and 8% false alarms.

### Agreement with the scan (no contradiction found)

The scan's claims match the abstract on every number it attributes to the paper: 9.2 pp at
minimal effort on multi-hop QA for 2.5x cost; no tested structure reliably beating voting from
medium effort on (mathematics or question answering); the 4.5-point code lead with its 95%
interval crossing zero; no reliable pooled role-specialization advantage; the agreement-based
pilot reproducing the full verdict in 90% of 90 settings (72% of >=3-point gains detected, 8%
false alarms). The scan's word "only" for the 9.2-point gain is supported: the code lead's
interval includes zero and the medium-effort results favour voting. The scan's "the only clear
gain" and heading phrasing are therefore consistent with the abstract.

## Consequence for swarm-lab's voting arm

Measured baseline in `C:/Users/kevin/swarm-lab/docs/evidence/single-agent-vs-planner-reviewer-baseline.md`
(2026-12-30; MiMo-V2.6-Distill-Qwen-9B Q4_K_M, llama.cpp b13810, temperature 0, n = 3 repeats,
10 frozen tasks):

| arm | calls per run | runs passed | pass rate | tokens per passing run |
|---|---|---|---|---|
| `single` | 1 | **15/30** | 50.0% | 506.4 |
| `planner_reviewer` | 3 (plan -> implement -> review) | **21/30** | 70.0% | 1,621.4 (3.20x) |

The baseline compares one call per run against three calls per run. The paper's comparison holds
the number of calls equal (aggregation, role prompts and graph selection against voting at the
same number of calls) and finds that once the worker reasons at medium effort, structure does not
reliably beat majority voting. So the swarm-lab figures **single 15/30 vs planner_reviewer 21/30
must be compared against a majority-voting arm at the same number of calls**; until that arm is
run, the 20-point gap measures extra calls (and review turns), not topology. At the same call
count, majority voting over independent single calls is the baseline `planner_reviewer` has to
beat. The row `a1-majority-voting-arm-and-agreement-pilot` in swarm-lab
(`docs/rows/a1-majority-voting-arm-and-agreement-pilot.json`) already files exactly this arm and
the agreement-based pilot; this readback records that the paper is the reason it is the next
comparison, not a nice-to-have.

Practical consequences for the swarm-lab rows:

1. Any new topology arm (`planner_reviewer`, `decompose_merge`, `judge_vote`) is read against
   **two** baselines on the frozen set: `single` (1 call) and `majority_voting` at the same total
   call count (e.g. 3 calls for `planner_reviewer`), with the same per-call token cap and the
   same model load.
2. The **agreement-based pilot** (single-agent agreement allocating a pilot; 90% agreement with
   the full experiment across 90 settings, 72% of >=3-point gains detected, 8% false alarms) is
   the cheap screen before paying for a full n >= 3 series: run single-call repeats, keep the
   settings where agreement predicts a >=3-point difference, and only run the expensive
   multi-agent arms there.
3. Note the swarm-lab baseline's temperature 0: all three repeats gave the same outcome vector,
   so the pilot's agreement statistic (within-question variance across independent samples)
   cannot be computed from that series; the pilot needs sampling repetitions, not greedy
   repeats.

For the harness lab itself: `tools/harness-compare.py` has one agent and no topology arm; no
change is made today. If a topology axis is ever added, the call count (and reasoning effort)
has to be held fixed and a majority-voting arm included, per the finding above.

## Verification, run 2026-12-31

At base, before this file existed:

```
$ python tools/gate-multi-agent-voting-readback.py
gate: FAIL - docs/evidence/s1-multi-agent-structure-versus-voting-readback.md is missing
exit=1
```

```
$ python tools/check-docs.py --root .
check-docs: 418 markdown file(s) under C:\Users\kevin\harness-lab-work\s1-multi-agent-structure-versus-voting-readback
  FAIL notes/INDEX.md is stale (1 note file(s) missing: 2026-12-31-s1-multi-agent-structure-versus-voting-readback-worker.txt) - run tools/notes-index.ps1
exit=1
```

`powershell -NoProfile -File tools/notes-index.ps1 -Repo .` then regenerated `notes/INDEX.md`
(the driver-created note landed at `f046cad` without being indexed; the script added the one
entry, 131 -> 132 notes).

CLAIM | gate: python tools/gate-multi-agent-voting-readback.py exits 0 | date: 2026-12-31 | evidence: docs/evidence/s1-multi-agent-structure-versus-voting-readback.md

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-31 | evidence: docs/evidence/s1-multi-agent-structure-versus-voting-readback.md

CLAIM | gate: python tools/check-claims.py --root . exits 0 | date: 2026-12-31 | evidence: docs/evidence/s1-multi-agent-structure-versus-voting-readback.md

After this file was written:

```
$ python tools/gate-multi-agent-voting-readback.py
gate: OK - 2612.47592 recorded with its swarm-lab consequence
exit=0
```

```
$ powershell -NoProfile -File tools/notes-index.ps1 -Repo .
wrote .\notes\INDEX.md (132 note(s))
exit=0
```

```
$ python tools/check-docs.py --root .
check-docs: 419 markdown file(s) under C:\Users\kevin\harness-lab-work\s1-multi-agent-structure-versus-voting-readback
check-docs: ok
exit=0
```

```
$ python tools/check-claims.py --root .
check-claims: ok
exit=0
```

## Not measured here

- The paper itself (PDF) was not downloaded; only the abstract on arXiv (title, authors, date,
  abstract text) and the scan's Agents Watch-derived figures were read. The 1.2 / 1.3 medium-effort
  figures, the Holm p-value and the per-question cost are therefore secondhand.
- No swarm-lab inference was run in this row; the baseline figures are quoted from the 2026-12-30
  record and no majority-voting arm exists yet (`a1-majority-voting-arm-and-agreement-pilot` is
  the pending row that adds it).
- Whether the 9.2-point minimal-effort effect or the 90% pilot agreement transfers to a 9B local
  model at temperature 0 was not tested.
