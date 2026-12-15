# Every score in the comparison carries a 95% interval, and an overlapping lead is `not separated`

Task `every-score-in-the-comparison-carries-an-interval`. Market 2026-12-07: `garrytan/g-harness-evals`
reports 95% intervals and sample sizes beside every headline comparison and guards rank 1 on a difference
interval that includes zero (https://github.com/garrytan/g-harness-evals, read 2026-12-07). Our comparison
report printed bare `first_run` and `assisted` counts with no uncertainty, and called a lead on any count gap.

## What changed, in `tools/harness-compare.py`

- `proportion_interval()` is the exact Clopper-Pearson 95% interval for a proportion (bisection on the binomial
  tail, no third-party dependency). `rate_cell()` prints every `first_run` and `assisted` cell as
  `count/total (95% CI low-high, n=total)`.
- `difference_interval()` is the conservative 95% interval for `p_a - p_b` from the two arm intervals,
  `[L_a - U_b, U_a - L_b]`. `comparison_pair()` records `lead_low`, `lead_high` and `separated` (`lead_low > 0`).
- `ranking()` refuses a ranking when no pair's difference interval excludes zero, and says `not separated` when
  the interval includes zero. Pairs whose interval includes zero are listed under `Not ranked`, not in the
  ranked list. `ranking_lines()` prints the interval beside the lead and the ranked rates.

## Stub counts in `--selftest`, 2026-12-14

```
$ python tools/harness-compare.py --selftest
...
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, ..., a tie and overlapping intervals ranking
nothing, a separated interval ranked, a correction appended ...)
```

Exit 0, 174.42 s. The selftest builds two stub results files over the 12-task set:

- **12/12 against 6/12 of 12** (`ranking-unseparated.jsonl`): `ranking()` returns `refused` with `not separated`
  in the reason; the difference interval is `-0.0537 to 0.7891`, which includes zero; the rendered report has
  `## Ranking refused`, no `## Ranking`, `not separated` in the text, and both `12/12 (95% CI 0.735-1.000, n=12)`
  and `6/12 (95% CI 0.211-0.789, n=12)` in the table.
- **12/12 against 0/12 of 12** (`ranking-separated.jsonl`): `ranking()` returns `ranked`; the difference
  interval is `0.4707 to 1.0000`, which excludes zero; the report presents `## Ranking` with
  `95% CI for the difference` and no `not separated`.

The selftest also checks the 12-task tie fixture (`not separated`), the separated two-arm ordering
(`stub-best` 12/12 above `stub-second` 8/12 against plain 0/12), and the common-task fixture (9/9 against 0/9
on 9 common tasks ranked; the 5-common-task arm dropped as `too few common tasks`).

## Real published results, 2026-12-14

```
$ python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06e.results.jsonl --out "$T/r.md"
harness-compare: wrote ...\r.md
  incomplete ranking refused: The best harness, `claude`, scored 12/12 first_run against the plain arm's 6/12
  over 12 common task(s) - a lead of 6 task(s): 95% CI for the difference -0.054 to 0.789; the interval
  includes zero, so they are not separated and these results do not rank the harnesses
```

The report table carries:

| arm | first_run | assisted |
|---|---|---|
| plain | `6/12 (95% CI 0.211-0.789, n=12)` | `6/12 (95% CI 0.211-0.789, n=12)` |
| claude | `12/12 (95% CI 0.735-1.000, n=12)` | `12/12 (95% CI 0.735-1.000, n=12)` |

The ranking section is `## Ranking refused`, and its reason and pair bullet both say `not separated`. Exit code
is 1 because a refused ranking is an incomplete comparison, unchanged from the existing refusal contract. This
is the case the task note called a 6-task lead: over 12 seeded tasks the exact difference interval includes
zero, so the report no longer calls it a lead.
