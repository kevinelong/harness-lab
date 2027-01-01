# Evidence - github/gh-aw #94772/#94773/#94762 readback: price-step compaction now runs for Pi and Codex too (2026-12-31)

Task: `gh-aw-price-step-compaction-readback`.

## Change

Read-only readback: this file records the three commits and their rule, and states the
consequence for `tools/harness-compare.py` and for our local server. No tool change:
`tools/harness-compare.py` is left as it is. The row's gate
(`tools/gate-gh-aw-price-step-compaction-readback.py`, seeded on the base) is proved red
before this file exists and green after it.

Source: `HARNESS-NEWS-2026-12-31.md` section 2.8 (scan of `github/gh-aw` in the
2026-12-30T16:15Z -> 2026-12-31T16:15Z window), with the #94566 change it extends read in
`HARNESS-NEWS-2026-12-30.md` section 2.5 (recorded 2026-12-30).

## The 3 commits

github/gh-aw (**3 commits**): the price-step compaction from **#94566** (recorded 2026-12-30)
is extended to two more engines, so compaction starts before the long-context input price
rises:

| PR | merged (UTC) | engine | change |
|---|---|---|---|
| **#94772** | `2026-12-30T17:58Z` | Pi | compact before the long-context input price rises |
| **#94773** | `2026-12-30T17:56Z` | Codex | same |
| **#94762** | `2026-12-30T17:09Z` | Claude | same (the engine of the #94566 change) |

## The measured rule (#94566, still in force)

- **Some models cost 5x more above a token threshold.** `claude-haiku-5.5` costs **5x** more
  per token above **100,000 tokens**; before #94566 its sessions compacted at about
  **160,000**. In one measured run **83 calls were over the line, adding about 99 of the
  run's 218 AI credits**.
- **Compaction must start below the step.** #94566 moved the start to about **80,000
  tokens** - below the 100k line - so the session never pays the higher rate. A first prompt
  already over 100k still works and compacts right after the first reply: the price
  threshold is **not a hard limit**, because the CLI refuses requests above its prompt
  limit anyway.
- **Sub-agents use their own model's threshold.** A sub-agent is measured against the step
  of the model it runs, not its parent's; a model with no published step may compact earlier
  than usual.
- **The session file records `compaction_ceilings`.** The unified session file writes the
  thresholds it used under `compaction_ceilings:`, so the compaction decision is readable
  from the artifact rather than inferred from the model.

## Consequence for tools/harness-compare.py and our local server

- **Cost-threshold compaction is still the column `tools/harness-compare.py` cannot
  express.** Measured on 2026-12-31 against `tools/harness-compare.py` (6348 lines):
  - the report table header carries **25 columns** (`harness`, `version`, `attempted`,
    `first_run`, `assisted`, `minutes`, `min/solved task`, `cost_usd`, `tokens in/out`,
    `tokens/solved task`, `steps`, `interruptions_per_task`, `review_minutes`,
    `cost_per_gate`, `bugs_reported`, `bugs_verified`, `bugs_left`,
    `reported_vs_verified`, `requested_model`, `served_model`, `model_fallback`,
    `cached_input_tokens`, `ties`, `judge_approved_wrong`, `judge_approved_checked`) -
    **none of them is a context/price threshold, and there is no compaction field**;
  - `rg -c compaction tools/harness-compare.py` is **0**, `rg -c 'price.step'` is **0**;
    the one `ceiling` hit is a gstack-evals budget sentence (`:3068`), the one `threshold`
    hit is the 2-point noise band of arXiv 2612.45641 (`:2230`);
  - `cost_usd` is **linear**: `(tokens_in / 1e6) * price_in + (tokens_out / 1e6) *
    price_out` (`:2587`, `:2922`) with one stated tariff per run (`:2478-2479`), so a
    model that doubles its rate past a token threshold cannot be priced here, and the
    per-session `compaction_ceilings` a harness writes into its session file has no column
    to land in.
- **Our local server has a context wall, not a price step.** A local `llama-server` has a
  **zero tariff** (`:21-24`: "A local llama-server has a zero tariff, so a zero here is a
  price, not a missing number"; the report says so at `:3191-3192`), so crossing a token
  line costs nothing and buys nothing - the only step is the served context itself. Past it
  the server **refuses** the prompt (`request (N tokens) exceeds the available context size
  (C tokens)`, parsed at `:842-848`; measured 2026-12-05: 54 requests refused `35119 > 32768`
  recorded as a named refusal, not a harness failure, `:1400-1417`), and an arm configured
  below the served context is flagged `ctx_mismatch` (`:76-79`, 36 occurrences of the term
  in the tool). The portable lesson from #94566 for us is therefore the **artifact shape**:
  record the ceiling a run was held to (as #94566 writes `compaction_ceilings:`), not a
  price column - and the local lab's comparable currency stays `minutes` and `tokens` under
  a zero tariff (`:2589`).
- The local server's concrete context limits quoted in `HARNESS-NEWS-2026-12-30.md`
  (`-c 2048` on the phone, a 4k default) are from the news entry, not measured in this row.

## What was measured

Base, before this file existed:

```
$ python tools/gate-gh-aw-price-step-compaction-readback.py
gate: FAIL - docs/evidence/gh-aw-price-step-compaction-readback.md is missing
exit=1
```

Measured on 2026-12-31 against `tools/harness-compare.py`:

```
$ rg -c 'compaction' tools/harness-compare.py        -> 0
$ rg -c 'price.step' tools/harness-compare.py        -> 0
$ rg -c 'ceiling' tools/harness-compare.py           -> 1 (:3068, budget sentence)
$ rg -c 'threshold' tools/harness-compare.py         -> 1 (:2230, noise band)
$ rg -c 'ctx_mismatch' tools/harness-compare.py      -> 36
report table header: 25 columns, no threshold or compaction column
cost_usd formula: linear in tokens x stated tariff (:2587, :2922)
```

After this file landed:

```
$ python tools/gate-gh-aw-price-step-compaction-readback.py
gate: OK - gh-aw price-step compaction recorded with the harness-compare consequence
exit=0
```

```
$ python tools/check-docs.py --root .
check-docs: ok
exit=0
```

## Not done, and why

- No change to `tools/harness-compare.py` (row note: read-only). A cost-threshold /
  compaction column is not added by this row.
- The upstream PR diffs were not fetched here; the three PR ids, merge times and engines
  are quoted from `HARNESS-NEWS-2026-12-31.md` section 2.8, and the 5x/100k/160k->80k
  numbers and `compaction_ceilings:` from `HARNESS-NEWS-2026-12-30.md` section 2.5, which
  record the scan reading the primary sources on 2026-12-30/31.

## What is now fragile

- The cost rule lives on the provider side: a model's threshold and multiplier are
  published per model and can change, so a harness that hardcodes 100k goes stale silently.
  #94566's sub-agent rule (each sub-agent uses its own model's threshold) is what keeps a
  multi-model run honest.
- `tools/harness-compare.py` has no place to record a harness's compaction ceiling or a
  model price step; a session file's `compaction_ceilings:` is invisible to our comparison
  today, and its `cost_usd` stays flat under any step price.
