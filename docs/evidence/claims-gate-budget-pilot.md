# Harness comparison, 2026-12-06

1 harness(es) - claude - driven non-interactively against one fixed local model over 2 seeded tasks.

- **Model**: `Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf` (path=D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf size=16368352288 mtime=2026-11-18 09:32:56 build=12611)
- **Build**: version: 1.0.0-dev (build 12611, commit 690b87d88)
- **Port**: 8099 (served at `http://127.0.0.1:8099/v1`)
- **Tariff**: $0.00 per 1M input tokens, $0.00 per 1M output tokens - a local server, so a zero cost is a stated price, not a missing number
- **Task set**: 2 task(s) under `tasks/`, each red after its seed and green after its reference fix (`python tools/check-task-set.py --seed-selftest`) - a named subset, so this is not the whole set
- **Sessions**: up to 1800 s each, at most 2 per task (the plain arm one), served at a 65536-token context
- **Machine at start**: 36.4 GiB free physical, 27.9 GiB commit headroom, 0 plan worker(s), 0 inference process(es) resident

| harness | version | attempted | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|---|---|
| claude | 2.1.266 (Claude Code) | 2/2 | 2/2 | 2/2 | 20.84 | $0.0000 | 1033/105 |

## Ranking refused

**No ranking is presented.** This run has no `plain` arm, so there is no control number to clear; add `plain` to --harnesses and score it first.

How a number is made: `first_run` is the count of tasks whose acceptance command exited 0 after the harness's first session, with no help; `assisted` counts tasks that passed after a second session handed the failing gate's output; `minutes` is wall clock of the sessions this tool started; `cost_usd` is tokens from the server's `/metrics` counters times the tariff above.

| task | claude |
|---|---|
| claims-gate-evidence-without-date | first_run |
| claims-gate-missing-evidence | first_run |

## Scratch

Sessions ran in `C:\Users\kevin\AppData\Local\Temp\harness-compare-2026-12-06-zdulx3fm` (outside the repository); every prompt, harness output and acceptance transcript is there.

