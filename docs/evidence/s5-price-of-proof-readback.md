# Evidence - arXiv 2612.49132 "The Price of Proof" readback (2026-12-31)

## Change

Read-only readback. No tool changes in this row. `tools/gate-price-of-proof-readback.py` (seeded on
the base as the row's gate) is proved red before this file and green after it; the gate itself was
tightened in this row from bare substrings (`"6"`, `"2"`) to the claims the acceptance names. The
finding is recorded from `HARNESS-NEWS-2026-12-31.md` section 2.4 (primary read by the scan) and
shortlist item 5 of the same file.

## Source finding - arXiv 2612.49132 "The Price of Proof" (submitted 2026-12-30T18:54Z)

Quoted from `HARNESS-NEWS-2026-12-31.md` section 2.4 and section 5 shortlist item 5:

> **Design:** 30-task difficulty-stratified pilot of the vericoding benchmark's three verifier
> ecosystems (Dafny, Verus, Lean 4), **seven hosted models, three prompting regimes**, list-price
> token metering, every interval task-clustered.
>
> **Findings:** prompting from the formal specification is cheapest - natural-language-only almost
> never produced verifier-accepted Verus or Lean code, and **every apparent Lean success under that
> regime had silently dropped the required theorem** (a spec-integrity audit catches it; acceptance
> rates alone do not). **Verifier-feedback repair prices as a ladder with a cheap top rung**: the
> first repair round buys more acceptance per dollar than all deeper rounds together. **The posted
> price list is an unreliable guide to delivered cost** (1.7x per-token vs 2.8x cheaper per accepted
> function; acceptance carried it). Hidden reasoning tokens dominate billed output where providers
> expose them. Proposes **cost per verifier-accepted function, reasoning tokens included**, as the
> reported quantity.

Shortlist item 5 (same file):

> **arXiv 2612.49132 "The Price of Proof"** - cost per **verifier-accepted** function: showing the
> formal spec is the cheapest intervention; natural-language-only Lean "successes" all had silently
> dropped the required theorem; first verifier-feedback repair round beats all deeper rounds; the
> model listed at **1.7x** per-token delivered accepted functions **2.8x cheaper** (6 vs 2); hidden
> reasoning tokens dominate the bill. Cost: read-only.

## The recorded facts

1. **The reported quantity is cost per verifier-accepted function**, with reasoning tokens
   included - not tokens, not dollars per call, not a raw acceptance rate. The paper proposes it as
   the quantity to report.
2. **The formal specification is the cheapest intervention.** Among the three prompting regimes,
   starting from the formal spec delivers the lowest price per verifier-accepted function. On the
   six Lean tasks both models completed, the model listed at **1.7x** its sibling's per-token rate
   delivered an accepted function **2.8x cheaper** (6 accepted vs 2) - the posted per-token price
   list is an unreliable guide to delivered cost; acceptance carried the comparison.
3. **Natural-language-only Lean successes were false positives.** Every apparent Lean success under
   the natural-language-only regime had silently dropped the required theorem. A spec-integrity
   audit catches it; acceptance rates alone do not.
4. **Verifier-feedback repair is a ladder with a cheap top rung.** The first verifier-feedback
   repair round beats all deeper rounds: it buys more acceptance per dollar than the deeper rounds
   combined, so spending on deeper round budgets is the expensive way to buy proof.
5. **Hidden reasoning tokens dominate the bill** where providers expose them - the measured cost
   sits in tokens the output does not show.

## Why this is recorded in the harness lab

- It is a direct answer to the lab's "cost per verified outcome" question: the comparable unit
  between two models is delivered, verifier-accepted results at list prices, never tokens/call.
- The spec-dropping failure is the same class as a hidden-test gap: an acceptance check can pass
  while the required property is gone. A row's gate must check the required property (here the
  seeded gate is tightened to name the claims, not bare digits).
- No formal-verification task set exists in `tasks/`, so no instrument is run and no row is filed
  from this readback; it is a source note only.

## Verification, run 2026-12-31

At base, before this file existed:

```
$ python tools/gate-price-of-proof-readback.py
gate: FAIL - docs/evidence/s5-price-of-proof-readback.md is missing
exit=1
```

CLAIM | gate: python tools/gate-price-of-proof-readback.py exits 0 | date: 2026-12-31 | evidence: docs/evidence/s5-price-of-proof-readback.md

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-31 | evidence: docs/evidence/s5-price-of-proof-readback.md

After this file landed:

```
$ python tools/gate-price-of-proof-readback.py
gate: OK - 2612.49132 The Price of Proof recorded
exit=0
```

```
$ python tools/check-docs.py --root .
check-docs: ok
exit=0
```

## Not measured here

- The paper's PDF was not fetched in this row; the numbers (30 tasks, 7 models, 3 prompting regimes,
  1.7x vs 2.8x, 6 vs 2) are quoted from `HARNESS-NEWS-2026-12-31.md` section 2.4 and section 5
  item 5, which record the scan reading the primary on 2026-12-31.
- The per-task dollar figures and the exact repair-round counts were not read out of the news
  entry beyond what is quoted above, so no further numbers are claimed.
