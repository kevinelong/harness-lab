# Harness comparison, 2026-12-06: recomputed from the record

`docs/HARNESS-COMPARE-2026-12-06.md`, generated from `docs/HARNESS-COMPARE-2026-12-06.results.jsonl`
(57 records = 51 attempts + 4 harness headers + run header + end marker). One model
(`qwen3-coder-30b IQ4_XS`, build 12611), 12 seeded tasks, 65,536-token context, 600 s per session, ≤2 sessions per task.

| harness | first-session passes (mine) | minutes | sessions at the 600 s cap | refusals |
|---|---|---|---|---|
omp 19.4.5 | **11/12** | 38.9 | 0 | 0 |
claude 2.1.266 | **11/12** | 94.5 | **5** (4 of them still passed at exactly 600 s) | 0 |
codex-cli 0.158.0 | **9/12** | 34.5 | 1 (failed) | 0 |
opencode 1.17.15 | **3/12** (4 assisted) | 62.8 | 3 (all failed; one task twice) | 0 |

My recomputation agrees with the generated table on every first-session count and on the token totals
(2.6k/1.9k, 6.6k/2.0k, 4.2k/1.3k, 6.3k/0.5k). Zero refusals: at 65,536 context the eight cells that 05b had to label
*unmeasured* became real attempts.

## What the numbers mean, and what they do not

- **Context was the earlier defect, not harness capability.** 05b lost 8 attempts to `prompt N > ctx 32768`; this run lost
  none. Comparing harnesses at a context shorter than the prompts measures the context.
- **The 600 s cap is now the confounder, and it cuts one way.** Four of `claude`'s eleven passes finished at exactly 600 s,
  i.e. the session was killed at the budget while the acceptance was already green. Its score is therefore *cap-dependent*:
  a shorter budget would reduce it, and a longer one might raise it to 12/12. `opencode`'s three cap hits all failed, so the
  cap is not rescuing it.
- **Ties split on time.** `omp` and `claude` both pass 11/12; `omp` does it in 38.9 min against 94.5. For a loop that pays
  wall clock, that is the whole difference.
- **`opencode`'s 3/12 is not "bad at these tasks"**: 3 sessions hit the cap and the report's cells read `failed (no attempt)`
  for nine of twelve tasks, which is an integration/interaction failure, not a wrong answer.
- **Nothing here ranks models.** All four drove one fixed model; the spread is harness machinery.

## The next experiment this justifies

Keep `omp` as the loop's harness. Run `claude` once more with a 900 s cap to test whether its 11 is a ceiling or a budget
artefact, and treat `opencode` as needing a different invocation (its sessions never converge on this endpoint) before it
gets another column.
