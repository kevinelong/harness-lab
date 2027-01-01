# Evidence - gstack v1.116.2.0 window: shadow test-record, selector exit 0, harm rule (2026-12-31)

Task: `gstack-shadow-test-record-and-selector-readback`.

## Change

Read-only readback: this file records gstack **v1.116.2.0** (**6 commits**, no new
release) in the scan window and states the consequence for our suite-gate experiments,
for selector-style checks, and for our plan pages. No tool change: every gate,
`tools/check-docs.py` and the driver are left as they are. The row's seeded gate
(`tools/gate-gstack-shadow-test-record-and-selector-readback.py`, on the base) is proved
red before this file exists and green after it.

Source: `HARNESS-NEWS-2026-12-31.md` section 2.2 (scan of `garrytan/gstack` in the
2026-12-30T16:15Z -> 2026-12-31T16:15Z window), which records the scan reading the
primary PRs on 2026-12-31. The PR diffs were not re-fetched in this row.

## The 6 commits (gstack v1.116.2.0, no new release)

| PR | merged (UTC) | change |
|---|---|---|
| **#6033** | `2026-12-31T09:19Z` | `/office-hours` and `/spec` rewritten around the decisive point |
| **#6030** | `2026-12-31T07:56Z` | separate `free-test-shadow` job records which tests a PR needed, changing nothing that runs |
| **#6028** | `2026-12-31T05:44Z` | four paid-check failures on `main` fixed |
| **#6023** | `2026-12-30T21:07Z` | `/plan-ceo-review` and `/autoplan` harm rule strengthened |
| **#6025** | `2026-12-30T16:43Z` | Minitest tests found for changed Ruby files |
| **#6024** | `2026-12-30T16:24Z` | `browse text <selector>` fails on a bad selector |

### #6033 (merged 2026-12-31T09:19Z)

- `/office-hours` **works out four things before judging** (would the same person want it
  again, does the sum work, who else has to go along, can it be built) and gives one
  answer; the **six fixed questions** and forced alternatives were removed, along with
  mode choice, premises list, the second model's opinion and browser actions.
- `/spec` **checks four things in code and live system** before writing the issue: does
  what they saw show what they conclude, is it on purpose, is it true where people use
  it, who loses something that works today.
- *"Paid cases for steps that no longer exist are removed. The **changed paid cases were
  not run**; they come up in the next paid run."*

### #6030 (merged 2026-12-31T07:56Z): shadow test-record

- After every Free Tests run, a **separate `free-test-shadow` job** picks the test files
  the change can reach, compares them with the failed files, and writes
  **`MISS: 1 of 3 failed file(s) not picked`** or **`NOT CHECKED`** when a shard left no
  result; a file that passed on retry counts as flaky.
- **Replay of 136 past runs (56 failed, 80 passed)** picked **every repository test that
  failed** and kept **79%** of the test time; the rules were **adjusted on those same
  136 runs**, so the replay is not held-out proof.
- The job has **no dependants**, so it cannot change a result; a **hung recorder ended
  `NOT RECORDED` and the run stayed green**.

### #6028 (merged 2026-12-31T05:44Z)

- Paid checks on changed pages found **four** failures on `main`:
  - **`auq-format-gate`** failed **6 of 6** (the first question's reason was empty) and
    **passes 5 of 5** with the new sentence;
  - `review-base-branch` and `planning-wave-tasks-rerun` quoted sections `/review` and
    `/plan-ceo-review` no longer have;
  - **`health-reporting`** rejected two correct reports because it knew `failed` but not
    **`fails`**.

### #6023 (merged 2026-12-30T21:07Z): harm rule

- When `/plan-ceo-review` or `/autoplan` finds a **harm** in a plan, the plan it
  recommends **has to stop doing it, or say who is hit and why that stays**; *"the safe
  version was only listed as 'the alternative'"*.
- A working risk section, **a warning, a later check or an off switch is not a step**;
  the older weaker rule is out; *"whether it does better isn't settled, and the README
  says so."*

### #6025 (merged 2026-12-30T16:43Z) and #6024 (merged 2026-12-30T16:24Z)

- **#6025**: **Minitest** tests are now found for changed Ruby files (was RSpec-only);
  Spotlight exclusion no longer offers all of `~/Library/Developer` (keeps Xcode
  Archives searchable).
- **#6024**: `browse text <selector>` returned the **whole page with exit 0** for a bad
  or missing selector; it now returns only that element or fails
  **`Selector not found: #nope`** at once.

## Consequence for this lab

1. **A shadow recorder fits our suite-gate experiments.** The job here is a *shadow
   recorder*: measure what a gate would have skipped, write a named record (`MISS`,
   `NOT CHECKED`, `NOT RECORDED`) and change nothing that runs. Our suite-gate is
   `devloop.json` -> `python tools/check-docs.py --root . && python tools/check-claims.py --root .`,
   run per task and again on the merged tree; a shadow pass beside it can record which
   check a change needed without touching the verdict, provided (a) it has no
   dependants and (b) a recorder that fails or hangs announces itself (`NOT RECORDED`),
   never silently turning into a pass. The replay's numbers (every failing test picked,
   79% of test time kept, rules tuned on the same 136 runs) are the experiment's shape
   to copy; the tuned-on-the-same-runs caveat is the reason a replay alone is not proof.
2. **#6024 is the gate-passed-over-a-violation class.** An ignored selector returned
   `exit 0` over the whole page; that is the same failure class as `08`'s "gate passed
   over a violation": a check that cannot match what it was asked for must fail by name
   (`Selector not found: #nope`), not succeed on a wider object. Our selector-style
   checks (`check-claims.py`, `check-row-id-path.py`, path globs in gates) should assert
   they matched the named object rather than succeeding on everything.
3. **#6023 is a rule for our plan pages.** A plan page that names a harm must either
   stop doing it or say who is hit and why that stays; a warning, a later check or an
   off switch is **not a step** and does not discharge the rule.

## What was measured

Base, before this file existed:

```
$ python tools/gate-gstack-shadow-test-record-and-selector-readback.py
gate: FAIL - docs/evidence/gstack-shadow-test-record-and-selector-readback.md is missing
exit=1
```

After this file landed (2026-12-31):

```
$ python tools/gate-gstack-shadow-test-record-and-selector-readback.py
gate: OK - gstack v1.116.2.0 window recorded with the suite-gate consequence
exit=0
```

```
$ python tools/check-docs.py --root .
check-docs: ok
exit=0
```

## Not done, and why

- No change to any gate, the suite-gate scripts, `tools/check-claims.py` or the driver
  (row note: read-only; files none today). A shadow-recorder experiment is named as a
  consequence, not implemented here.
- The six upstream PR diffs were not fetched; ids, merge times and figures are quoted
  from `HARNESS-NEWS-2026-12-31.md` section 2.2, which records the scan reading the
  primary sources on 2026-12-31.

## What is now fragile

- **#6033's changed paid cases were not run**, so the rewritten `/office-hours` and
  `/spec` pages are untested until the next paid run; #6028 shows four paid checks
  already broke when page text changed.
- **#6030's 79% and every-test-picked numbers come from rules adjusted on the same 136
  runs**; they are an in-sample replay, not a held-out measurement, and a hung recorder
  is invisible to the run's colour by design - the record (`NOT RECORDED`) is the only
  signal, so someone has to read it.
- **#6024's class is not eliminated here**: our gates still succeed on empty matches
  where only `check-docs`/`check-claims` name their targets; a selector that returns
  everything is still green until a gate says "matched 0" out loud.
