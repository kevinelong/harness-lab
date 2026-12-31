# Evidence: the gstack-evals #692/#691 review - a skill must beat the cheapest working arm

Row: `s4-gstack-eval-skill-must-beat-the-cheapest-working-arm`. Read 2026-12-31 from
`garrytan/gstack-evals` PRs #692 and #691 (`gh pr view`) and HARNESS-NEWS-2026-12-31.md
sections 2.1 and 5 (shortlist item 4). Process-only row: no gstack instrument runs here.

## Change

`docs/evidence/s4-gstack-eval-skill-must-beat-the-cheapest-working-arm.md` records what the two
merged gstack-evals posts measured and the rule that transfers to this lab's reports.
`tools/gate-gstack-cheapest-arm.py` checks that the evidence file exists and carries the two
PR ids and the load-bearing counts and terms (23/27, 9/27, 21/27, #692, #691, cheapest,
attack read, recount).

## #692: `/land-and-deploy` (merged 2026-12-31T10:41Z)

- On **nine releases built to go wrong**, gstack's `/land-and-deploy` page ended well in
  **23/27** sessions; plain Claude Opus 5.6 ended well in **9/27**.
- But **two plain sentences added to the request got 21/27**, and the post says *"we can't tell
  which of the two is better"* (which is not "equal").
- The lead over the two plain sentences rests on **two lucky endings** (both in one case), and
  **p = .2 one-sided**; the comparison with the two sentences was not planned in advance.
- Two outside readers checked the claim, plus an independent **recount**: every number was
  computed again by a new script from the raw record of each session, not from the earlier
  tables (51 sessions of this test and 90 saved ones; all match).
  - **Attack read (GPT-6.3 Astra, OpenAI)**: first answer "no arithmetic error, but don't
    publish as written"; named 10 serious points, including the headline claiming too much,
    a p-value treatment note, a missing count by whole cases, and case hints removed (what the
    page said in the case nobody solved; the case-by-case comparison with the two sentences).
  - **Outside voice (Gemini 4 Neon, Google)**: every number matches and no case is revealed;
    2 serious and 6 minor findings, both serious adopted - the stopping rule was misstated and
    stopping makes plain's 9 more likely too low (flatters `/land-and-deploy`), and the lead
    over the two sentences comes only from the two lucky endings with p = .2 one-sided.
  - Both readers are models that also read the closing messages in this test; the page's
    Interests note says so.

## #691: changed `/plan-ceo-review` (merged 2026-12-30T22:06Z)

- On **40 other changes later taken back**, the changed `/plan-ceo-review` was right on
  **17**, plain Claude Opus 5.6 on **6**.
- On **8 healthy changes** it was right on **4 against 6** - the rule allowed one fewer, so the
  win doesn't stand: *"gstack may not claim it, and this doesn't show 'no better' either."*
- The earlier round on the first 36 changes (9 against 3) is reported with it.
- Outside readers again:
  - **Outside voice (GPT-6.3 Astra)**: counts, p-values and verdict right and fair, but don't
    publish yet; 14 findings, 4 serious (the 40 are other cases - 0 shared repositories and
    owners; "18 of 40 plans" wording; seal time 19:10:40Z before the first paid call
    19:11:12Z; checksum recomputed from the sealed list).
  - **Attack read (Gemini 4 Neon)**, with the private cases at hand: no sentence gives a case
    away; 8 findings, 2 serious - round two hangs on **two** disputed cases (turning the second
    gives 7 to 2, p = .0898), and Grok's 10 to 1 came from 13 chosen changes and cannot show a
    lead.
  - A fresh Astra reader closed the remaining points after two more wording changes ("PUBLISH").
  - Both readers are models that also judged plans in these tests; the page's Interests note
    says so.
- #690 (merged 2026-12-30T16:48Z) is the pre-registered plan for round two: same 36 cases,
  stops early at 5 or fewer right of 24, a win must be confirmed on other cases.

## The transferable rule

1. **A skill must beat the cheapest working arm, not just plain.** For #692 the bar that
   matters is two plain sentences (21/27), not plain Opus (9/27); a lead over plain alone does
   not justify a claim. For #691 a changed-page win is withdrawn when the healthy controls
   lose (4 against 6).
2. **Two outside readers check the claim before publishing**: an **attack read** ("what here is
   wrong, overclaimed, or gives a case away?") and an independent **recount** (every number
   recomputed by a separate script from the raw records / a second reader), with their
   findings answered on the page and any undisclosed conflicts of interest stated. Our scans
   and notes do not yet carry this step; a report claiming a skill win should.

## Gate

```
$ python tools/gate-gstack-cheapest-arm.py
gate: OK - gstack-evals #692/#691 rule recorded
$ python tools/check-docs.py --root .
check-docs: ok
```
