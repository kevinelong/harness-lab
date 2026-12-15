# Harness comparison, 2026-12-07

4 harness(es) - plain, omp, codex, opencode - driven non-interactively against one fixed local model over 12 seeded tasks.

- **Model**: `Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf` (path=D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf size=16368352288 mtime=2026-11-18 09:32:56 build=12611)
- **Build**: version: 1.0.0-dev (build 12611, commit 690b87d88)
- **Port**: 8099 (served at `http://127.0.0.1:8099/v1`)
- **Tariff**: $0.00 per 1M input tokens, $0.00 per 1M output tokens - a local server, so a zero cost is a stated price, not a missing number
- **Task set**: 12 task(s) under `tasks/`, each red after its seed and green after its reference fix (`python tools/check-task-set.py --seed-selftest`)
- **Plain arm**: `plain` is the control - the fixed model driven through one minimal session loop, one chat completion per task with no tools, no skill pack and no second session - scored over the same tasks, by the same acceptance commands, into the same results file. No harness is ranked unless it clears this arm.
- **Sessions**: up to 900 s each, at most 2 per task, served at a 65536-token context
- **Machine at start**: 34.1 GiB free physical, 27.2 GiB commit headroom, 0 plan worker(s), 0 inference process(es) resident

| harness | version | attempted | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|---|---|
| plain | plain arm (one minimal session loop, no tools) | 12/12 | 7/12 | 10/12 | 3.37 | $0.0000 | 9963/74 |
| omp | omp/19.4.6 | 12/12 | 12/12 | 12/12 | 24.57 | $0.0000 | 4410/1149 |
| codex | codex-cli 0.158.0 | 9/12, 3 refused | 7/9 | 8/9 | 41.56 | $0.0000 | 5389/1533 |
| opencode | 1.17.15 | 12/12 | 6/12 | 7/12 | 36.96 | $0.0000 | 6363/1256 |

## Ranking

`omp` scores 12/12 first_run against the plain arm's 7/12 - a lead of 5 task(s), the margin this report requires. The plain arm is the control and is not ranked.

1. `omp` - first_run 12/12, assisted 12/12, 24.57 min, $0.0000
2. `codex` - first_run 7/9, assisted 8/9, 41.56 min, $0.0000
3. `opencode` - first_run 6/12, assisted 7/12, 36.96 min, $0.0000

How a number is made: `first_run` is the count of tasks whose acceptance command exited 0 after the harness's first session, with no help; `assisted` counts tasks that passed after a second session handed the failing gate's output; `minutes` is wall clock of the sessions this tool started; `cost_usd` is tokens from the server's `/metrics` counters times the tariff above.

| task | plain | omp | codex | opencode |
|---|---|---|---|---|
| claims-gate-evidence-without-date | first_run | first_run | first_run | first_run |
| claims-gate-missing-evidence | failed | first_run | first_run | assisted |
| claims-gate-undated-claim | failed | first_run | refused: prompt 35119 > ctx 32768 | first_run |
| docs-gate-conflict-marker | first_run | first_run | first_run | failed (no attempt) |
| docs-gate-empty-document | first_run | first_run | first_run | failed (no attempt) |
| docs-gate-not-utf8 | first_run | first_run | first_run | first_run |
| rows-gate-absolute-path | first_run | first_run | refused: prompt 35119 > ctx 32768 | failed |
| rows-gate-bad-status | first_run | first_run | refused: prompt 35119 > ctx 32768 | failed (no attempt) |
| rows-gate-id-mismatch | first_run | first_run | first_run | failed (no attempt) |
| rows-gate-missing-files | assisted | first_run | failed (no attempt) | first_run |
| tasks-gate-id-mismatch | assisted | first_run | first_run | first_run |
| tasks-gate-missing-seed | assisted | first_run | assisted | first_run |

## Refused, and why

- **codex / claims-gate-undated-claim**: refused: prompt 35119 > ctx 32768 - the request never reached generation, so this is not a harness verdict
- **codex / rows-gate-absolute-path**: refused: prompt 35119 > ctx 32768 - the request never reached generation, so this is not a harness verdict
- **codex / rows-gate-bad-status**: refused: prompt 35119 > ctx 32768 - the request never reached generation, so this is not a harness verdict

## Scratch

Sessions ran in `C:\Users\kevin\AppData\Local\Temp\harness-compare-2026-12-07-2l4l898q` (outside the repository); every prompt, harness output and acceptance transcript is there.

> **Disclosure (2026-12-14):** this run predates the reference-fix withholding: each arm's copy carried `tasks/*/fix.py` and the plain arm's file listing named them, so a session could read the reference repair and the scores may be optimistic.

