# Evidence - arXiv 2612.48376 "Survival of the Strongest? Power, Institutions, and Communication in Societies of LLM Agents" (DesertSoc) readback (2026-12-31)

Task: `desertsoc-group-totals-hide-redistribution-readback`.

## Change

Read-only readback. **Files changed: none today** beyond this evidence file and the row's seeded
gate `tools/gate-desertsoc-redistribution-readback.py` (`kind: none`), which was tightened in this
row from bare substrings to the claims the acceptance names. No harness-lab tool, evidence-note
template, `tools/harness-compare.py` report format or swarm-lab arm was changed.

Gate at base, before this file existed (2026-12-31):

```
$ python tools/gate-desertsoc-redistribution-readback.py
gate: FAIL - docs/evidence/desertsoc-group-totals-hide-redistribution-readback.md is missing
exit=1
```

After this file: exit 0 (`gate: OK - 2612.48376 recorded with its team-metric consequence`).

## Source finding - arXiv 2612.48376 "Survival of the Strongest? Power, Institutions, and Communication in Societies of LLM Agents"

Authors: Baizhi Wang, Kun Zhang, Rui Yan. Category cs.MA. Submitted **2026-12-30T12:43Z**;
announced in the arXiv listing of **2026-12-31**. Scan: `HARNESS-NEWS-2026-12-31.md` section 1.5
(outside the seven-item shortlist), `SOURCES.md` row lists the primary read plus Agents Watch
12-31 as secondary.

Primary abstract fetched 2026-12-31 from https://arxiv.org/abs/2612.48376. It agrees with the
scan on the testbed, the 4,883 runs and the 47.9 / 34.8 pp figures; the pair-tie and flip counts
are attributed below where the abstract does not print them.

### Design

**DesertSoc**, a deterministic testbed across three core scenarios (**routing, lotteries and
trade**) plus **seven extended maps**, with **exact optima** under fatal scarcity and
speech-to-settlement auditing. **4,883 runs** on **solo-calibrated OpenAI and Gemini pairings**.
The motivating gap: existing benchmarks rarely combine exact optima under fatal scarcity with
speech-to-settlement auditing, so they hide who pays when rules or agents change.

### Measured

From the abstract (read 2026-12-31):

- **Upgrading the strongest voter collapses consent and cuts unchanged peers' arrival rates by
  47.9 percentage points in OpenAI games and 34.8 percentage points in Gemini games** - the peers
  were not changed; the one replaced seat was.
- An upgraded weak merchant in OpenAI survives while pitching unpaid ($0) private
  divide-and-conquer offers; blocking outgoing private messages shifts offers public, shrinks
  incoming and third-party private talk and coincides with a 9x jump in public raid coordination,
  with no survival gain in Gemini.
- Cash seizure lifts wealth while shifting survival from merchants to traders; several findings
  are verified by counterfactual replays and blind coding.

From the scan's Agents Watch 12-31 reading (**secondary**, not printed in the fetched abstract):

- Group arrival totals **tied in 14 of 24 pairs under both rules** while **who survived flipped
  in 11** of them: the team-level number can be unchanged while the composition of survivors
  changes.
- In trade games, replacing both traders against a strong merchant changed outcomes.
- The **speech-to-vote links are blind-coded on 384 day-two merchant-to-trader units and are
  correlational**: the coding is blind, the link is observational, not a manipulation.

## Caveats

- **Two model families only** (OpenAI and Gemini), in **solo-calibrated pairings**. The rates
  belong to those pairings, not to model strength in general.
- **Single-seat replacements are not a general claim about stronger models**: swapping one seat
  in a small game is a composition intervention, not evidence that any stronger model harms any
  team.
- **The 14 of 24 pair ties and the 11 flips** are recorded from the Agents Watch secondary
  reading of the paper, not from the abstract fetched today; the submission timestamp
  (2026-12-30T12:43Z) and the 384-unit coding count are likewise from the scan. The primary
  abstract states the 47.9 / 34.8 pp cuts, the 4,883 runs, the seven extended maps and blind
  coding generally.
- **The speech-to-vote link is correlational**: 384 blind-coded day-two merchant-to-trader units
  do not identify a causal effect of speech on votes.

## Consequence for our coordination benchmarks

The paper's load-bearing metric point is that **a group total hides redistribution**: upgrading
one seat tied the group arrival total in 14 of 24 pairs under both rules while who survived
flipped in 11, and unchanged peers' arrival rates moved by 47.9 and 34.8 pp. A coordination
benchmark that scores only the team can therefore report a **tie while composition changed**.

- **swarm-lab's voting arms** (majority_voting in `a1-majority-voting-arm-and-agreement-pilot`,
  the `judge_vote` / `decompose_merge` arms in `a2-decompose-merge-and-judge-vote-arms`) should
  report **which member or role produced the surviving answer beside the group pass total**, not
  only whether the team passed. A team-score tie between arms can conceal that the composition of
  contributors changed.
- **harness-compare's per-type cells** (`tools/harness-compare.py`, the per-type table of
  passed/total per harness and type) are the existing place a tie is disambiguated by task type;
  the same logic says a cell or total should carry **composition beside the group total** - which
  attempts/tasks were solved by which kind of session (first_run vs assisted, or member role) -
  because a total tied across arms can hide a redistribution of who did the work or who survived
  a run.
- **Not measured here, no change made today**: the paper's rates were not re-run on our arms or
  reports, and no arm, cell or report format was edited. A future row that wanted to act on this
  would add a composition column or breakdown to the swarm-lab results record and the
  harness-compare per-type table, and check it on existing results before treating the paper's
  numbers as a prediction for our benchmarks.

## Files

`docs/evidence/desertsoc-group-totals-hide-redistribution-readback.md` (this file) and
`tools/gate-desertsoc-redistribution-readback.py`. **Harness-lab tool files changed today: none.**
`tools/harness-compare.py`, `docs/HARNESS-COMPARE-2026-12-29-laptop.md` and the swarm-lab rows
were read, not edited.

## Verification, run 2026-12-31

Before this file existed: `python tools/gate-desertsoc-redistribution-readback.py` -> exit 1
(`evidence ... is missing`).

CLAIM | gate: python tools/gate-desertsoc-redistribution-readback.py exits 0 | date: 2026-12-31 | evidence: docs/evidence/desertsoc-group-totals-hide-redistribution-readback.md

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-31 | evidence: docs/evidence/desertsoc-group-totals-hide-redistribution-readback.md

After this file, on this worktree (2026-12-31):

```
$ python tools/gate-desertsoc-redistribution-readback.py
gate: OK - 2612.48376 recorded with its team-metric consequence
exit=0

$ python tools/check-docs.py --root .
check-docs: ok
exit=0
```
