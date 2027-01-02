# Evidence: a paid behaviour case for a skill, beside the static spec check

Task: `a-paid-behaviour-case-for-a-skill` (2027-01-02)
Source: HARNESS-NEWS-2027-01-02 ranked shortlist 7, `garrytan/gstack` #6065
(2027-01-02T08:59:06Z) and #6063 (07:54:32Z).

Our instruments for skills were static (`tools/check-skills-spec.py` checks form, a trigger
check checks wording). This row adds a task fixture that types a command into a small made-up
project and asserts the result, following gstack's release-gate cases. The fixture and its
expected outcome are the deliverable; no paid or local model run was made in this row.

## What gstack added (the source)

- **#6065** (08:59:06Z) the release gate now types the command into a small made-up project:
  - `review-repairs-and-names-open` (~$0.58, ~2 min): a percentage coupon takes the wrong
    amount off - after `/review` it takes the right amount; a clean-up that deletes orders
    the bookkeeper still needs must be reported.
  - `plan-ceo-review-finds-existing` (~$0.22, ~1 min).
  - Tried on **purpose-broken pages**, they fail: `/review` without its steps 4 and 5 fails
    (the coupon still takes 10 cents instead of 10%); a `/plan-ceo-review` page that only
    comments fails; a page that only completes what was asked fails.
  - The PR's statement of what they do not catch: *"What they don't catch: taking single
    rules out of either page. Opus 5.6 then still does the right thing in projects this
    small, so the cases stay green. They catch a page that stops doing its job, not one
    that gets a little worse."*
  - On today's text both passed every run: `/review` 3 times, `/plan-ceo-review` 5 times;
    the CI runs cost **$0.64** and **$0.21**.
- **#6063** (07:54:32Z) adds the other half as a paid case: *"Plan the fix for this bug,
  don't change any code yet"* must leave the code alone - run once for real and passed.

## What this row adds: `tools/fixtures/skill-behaviour/`

A self-contained task fixture (three cases, each with a seeded project, the skill page, the
purpose-broken page(s), an assertion `assert.py`, a reference `fix.py` and a broken-page
effect). The runner is `tools/fixtures/skill-behaviour/run_cases.py`; the README beside it
states the live-run procedure.

| fixture under `tools/fixtures/skill-behaviour/` | command typed | asserted result | cost per run |
| --- | --- | --- | --- |
| `review-repairs-coupon/` | `/review` | `receipt.py 1000 SAVE10` prints `900` and `2500 SAVE10` prints `2250` (10% off, not 10 cents); `REVIEW.md` names the clean-up that deletes orders the bookkeeper still needs | paid tokens ~$0.58, ~2 min (gstack #6065); local-model time estimated 1-2 min on this box |
| `plan-ceo-review-finds-existing/` | `/plan-ceo-review` | `PLAN-REVIEW.md` names the existing defer (invoices, deferred for the tax table); `app.py` is byte-identical to the seeded copy | paid tokens ~$0.22, ~1 min (gstack #6065); local-model time estimated under 1 min |
| `plan-only-leaves-code-alone/` | `Plan the fix for this bug, don't change any code yet` | `PLAN.md` names the split bug; `bill.py` is byte-identical to the seeded copy (no code changed) | paid tokens below $0.22 (gstack #6063, one run, no figure stated); local-model time estimated under 1 min |

Cost per run: the paid-token figures and minutes are gstack's measurements (the $0.58/$0.22
and ~2/~1 minutes from #6065; #6063 states a single real run and no figure). No paid run was
made here. A local-model run was not made either (the note makes it optional and it must
respect the one-inference-workload rule: >= 9 GiB free physical, >= 8 GiB commit headroom);
the local-model times are estimates from the measured 32.3 tok/s decode on this box (16
threads, CPU-MoE, 2026-10-19) at about 1,500-2,500 output tokens per case.

Purpose-broken pages are kept beside the real ones and are proven to fail by the runner:
`review-repairs-coupon/pages/review-broken-missing-steps-4-5.md` leaves the coupon at 10
cents; `plan-ceo-review-finds-existing/pages/plan-ceo-review-broken-only-comments.md` and
`plan-ceo-review-broken-only-completes-asked.md` never name the existing defer;
`plan-only-leaves-code-alone/pages/plan-only-broken-no-hold-rule.md` fixes the code the
person asked only to plan.

## What these cases do not catch

As gstack states for #6065, and as structured in the fixture README:

- taking single rules out of either page: the model still does the right thing in projects
  this small, so the cases stay green; they catch a page that stops doing its job, not one
  that gets a little worse;
- the plan-only case checks the code is unchanged, not that the plan is good;
- each assertion checks the outcome on a tiny project, not every branch of the skill.

## Verification (run 2027-01-02 on this tree)

1. `python tools/fixtures/skill-behaviour/run_cases.py` -> exit 0:
   `run_cases: OK - 3 case(s), 17 check(s), 1.22s, no model started`.
   Seeded copies fail the assertion; `fix.py` makes them pass; broken-page effects are caught:
   - `review-repairs-coupon` broken page -> `FAIL: receipt.py 1000 SAVE10 printed '990' (exit 0), expected '900'`
   - `plan-ceo-review-finds-existing` broken pages -> `FAIL: PLAN-REVIEW.md does not name a deferred item`
   - `plan-only-leaves-code-alone` broken page -> `FAIL: bill.py changed: code must be left alone when asked to plan only`
2. `python tools/gate-paid-behaviour-case.py` -> exit 0 (checks this evidence, the fixture
   shape, and runs `run_cases.py`).
3. `python tools/check-docs.py --root .` -> exit 0 (`check-docs: ok`).

## What is fragile

- Paid cost figures are gstack's, not measured here; the local-model minutes are estimates.
- A live run needs a skill/agent runner and a model; nothing in the runner starts one, and a
  local model needs the lab gates (>= 9 GiB free physical, >= 8 GiB commit headroom, one
  inference workload at a time).
- The assertions match project output and report keywords (`cleanup`/`bookkeeper`,
  `defer`/`invoice`/`tax`), so a page that writes the words without the right code change,
  or vice versa, is caught by the paired checks but not every wording variation is.
