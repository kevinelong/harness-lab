# HARNESS-NEWS-2026-11-06c — the product-management lens names an eval we do not have

**Read 2026-11-06.** Teresa Torres, "AI Evals: A Hands-On Guide for Product Teams", Product Talk, published **2026-09-02**,
modified **2026-09-29** — https://www.producttalk.org/ai-evals/

Chosen because it is the PM-side counterpart of the thing we spend our days building: our gates *are* evals, described in
engineering language. Reading it in product language exposes which of the four types we actually have.

## The claim worth keeping

Torres splits evals into four types, and gives a rule for choosing between them:

1. **Golden dataset** — known inputs, ideal outputs; good when input and output are small and there is one right answer.
2. **Code assertion** — deterministic check, "virtually free", no judgment; *"I try to use code assertions whenever I can."*
3. **LLM-as-a-Judge** — needed only when identifying the error requires judgment; must be a *simpler* task than the original,
   with binary criteria, aligned to your own judgement, and its own error rate reported.
4. **Customer feedback** — the ultimate judge; explicit ratings, or **implicit** behaviour used as a proxy (regenerate, edit the
   prompt, follow up).

Her process is error analysis first: **annotate → categorize → prioritize**, and she describes reviewing one case in depth
("one in-depth review yields 17 good outputs") to discover which errors deserve an eval at all.

## Mapped onto our surfaces, honestly

| her type | what we have | verdict |
|---|---|---|
| Code assertion | the whole gate inventory: `test_gallery_ui` (97 tests), the first-screen-after-launch assertion, the merge-equivalence gate, `ux_timing` budgets, off-screen mapping | **strong** — we are already on her preferred branch |
| Golden dataset | the synthetic galleries in the tests (two promptless PNGs, a seeded merge, the seven-row merge case) | adequate, small |
| LLM-as-a-Judge | `vlm_score.py`, the judge smoke test in the image work | used sparingly, criteria binary; no reported judge error rate — **a gap she would name** |
| **Customer feedback** | `usage.py` writes a source-tagged click log and `tools/usage_report.py` summarises it | **the substrate exists and no metric is defined on it** |

That last row is the finding. We built the sensor — every click, tagged `user`/`test`, with a report that can count events — and
never said which *error* it counts. Torres would ask: what is the failure this log detects, and how often does it happen? Right now
the answer is "we would notice if a button were never used", which is not an eval.

## What it would change here

Two metrics, from data already on disk, no new instrumentation:

1. **Selection rate in the third screen** — clicks on `c` (choose) divided by tiles viewed. A number that can fall when a layout
   change makes the pictures harder to judge; today we would only notice as "feels worse".
2. **Undo/backtrack rate** — `Ctrl+Z`, `← More folders`, and re-opening the same folder within a minute, per session. This is the
   implicit-feedback signal Torres describes; a rising rate is the machine telling us the grid guessed wrong, which is exactly
   what the grouping-quality work needs as a target that is not our own opinion.

Cost: one afternoon of reading the existing log format, no model calls. It is a `tools/usage_report.py` addition, not a feature.

## Checked and did not apply

- Her customer-facing examples (Interview Coach, Vistaly) are products with paying users; our equivalent user is one person, so
  "look at hundreds of cases" does not apply. The *shape* of the advice does.
- Golden datasets for large inputs: not our problem — our inputs are folders, not transcripts.

## Queue note

Adding these two metrics as a `PLAN.json` task is **deferred**: the plan loop is mid-run and two writers on one ledger is how the
last collision happened. It goes in after the round closes, with this file as its brief.
