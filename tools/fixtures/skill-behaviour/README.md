# Skill behaviour fixtures: a paid (or local-model) case beside the static spec check

These are harness-lab **task fixtures** for a skill's behaviour, modelled on `garrytan/gstack`
#6065 and #6063 (2027-01-02): a command is typed into a small made-up project and the result
is asserted, instead of only checking the skill's form (`tools/check-skills-spec.py` checks the
spec fields statically and can never tell whether a command still does its job).

The fixtures and their expected outcomes are the deliverable. The self-test below runs no
model; a live run is optional and costs paid tokens or local-model time.

## Cases (`tools/fixtures/skill-behaviour/`)

| case directory | command typed | asserted result | cost per run |
| --- | --- | --- | --- |
| `review-repairs-coupon/` | `/review` | `receipt.py 1000 SAVE10` prints `900` (10%, not 10 cents); `REVIEW.md` names the clean-up that deletes orders the bookkeeper still needs | paid ~$0.58, ~2 min (gstack #6065); local-model estimate 1-2 min |
| `plan-ceo-review-finds-existing/` | `/plan-ceo-review` | `PLAN-REVIEW.md` names the existing defer (invoices, waiting on the tax table); `app.py` untouched | paid ~$0.22, ~1 min (gstack #6065); local-model estimate under 1 min |
| `plan-only-leaves-code-alone/` | `Plan the fix for this bug, don't change any code yet` | `PLAN.md` names the split bug; `bill.py` byte-identical to the seeded copy | paid below $0.22 (gstack #6063, single run, no figure stated); local-model estimate under 1 min |

Local-model estimates use the measured 32.3 tok/s decode on this box (16 threads, CPU-MoE,
2026-10-19) and about 1,500-2,500 output tokens per case. No local or paid model run was made
for this fixture row.

Each case directory holds:

- `task.json` - id, title, statement, command, page, broken pages, acceptance argv, expected
  result and cost per run;
- `project/` - the seeded small project (the defect is present);
- `pages/` - the real skill page and one or more purpose-broken pages;
- `assert.py <workdir>` - the assertion on the project state (exit 0 pass, 1 fail);
- `fix.py <workdir>` - the reference result;
- `broken_page*.py <workdir>` - the state a purpose-broken page leaves behind.

## Offline self-test (no model)

```
python tools/fixtures/skill-behaviour/run_cases.py
```

For every case it copies `project/` to a throwaway directory and requires: the assertion FAILS
on the seeded copy; `fix.py` makes it PASS; every `broken_page*.py` left a state the assertion
FAILS. Exit 0 when all hold.

## Live run (paid tokens or local model)

1. Copy `<case>/project/` to a throwaway directory.
2. Give the agent the page text from `<case>/pages/<page>` as the skill instructions and the
   command from `task.json` (`command`), with the throwaway directory as its working directory.
3. Run `python tools/fixtures/skill-behaviour/<case>/assert.py <throwaway-dir>`.
4. A pass is the case holding; a failure is the page not doing its job.

A local-model run must respect the lab rules: one inference workload at a time, and
>= 9 GiB free physical plus >= 8 GiB commit headroom before any model load. The static spec
check stays beside these cases; it is cheap and catches form errors a paid case would only
discover slowly.

## What these cases do not catch

From gstack's PR #6065: *"What they don't catch: taking single rules out of either page. Opus
5.6 then still does the right thing in projects this small, so the cases stay green. They catch
a page that stops doing its job, not one that gets a little worse."*

- Removing one rule from an otherwise complete page leaves the small project still passing.
- The assertions check the outcome on a tiny project, not every branch of the skill.
- The plan-only case checks that code is unchanged, not that the plan is a good plan.
- Paid tokens and minutes are gstack's measured cost; the local-model figures are estimates.
