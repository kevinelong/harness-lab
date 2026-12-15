# Harness comparison, 2026-12-06

5 harness(es) - plain, omp, opencode, codex, claude - driven non-interactively against one fixed local model over 12 seeded tasks.

- **Model**: `Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf` (path=D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf size=16368352288 mtime=2026-11-18 09:32:56 build=12611)
- **Build**: version: 1.0.0-dev (build 12611, commit 690b87d88)
- **Port**: 8099 (served at `http://127.0.0.1:8099/v1`)
- **Tariff**: $0.00 per 1M input tokens, $0.00 per 1M output tokens - a local server, so a zero cost is a stated price, not a missing number
- **Task set**: 12 task(s) under `tasks/`, each red after its seed and green after its reference fix (`python tools/check-task-set.py --seed-selftest`)
- **Plain arm**: `plain` is the control - the fixed model driven through one minimal session loop, one chat completion per task with no tools, no skill pack and no second session - scored over the same tasks, by the same acceptance commands, into the same results file. No harness is ranked unless it clears this arm.
- **Sessions**: up to 300 s each, at most 2 per task (the plain arm one), served at a 65536-token context
- **Machine at start**: 27.7 GiB free physical, 26.5 GiB commit headroom, 0 plan worker(s), 0 inference process(es) resident

| harness | version | attempted | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|---|---|
| plain | plain arm (one minimal session loop, no tools) | 12/12 | 1/12 | 1/12 | 1.97 | $0.0000 | 2609/104 |
| omp | omp/19.4.6 | 12/12 | 6/12 | 8/12 | 69.47 | unavailable (no token counters) | unavailable |
| opencode | 1.17.15 | 12/12 | 2/12 | 3/12 | 50.94 | $0.0000 | 6085/1269 |
| codex | codex-cli 0.158.0 | 10/12, 2 refused | 4/10 | 4/10 | 53.63 | unavailable (no token counters) | unavailable |
| claude | 2.1.266 (Claude Code) | 0/12 | unavailable | unavailable | unavailable | unavailable | 0/0 |

## Ranking

`omp` scores 6/12 first_run against the plain arm's 1/12 - a lead of 5 task(s), the margin this report requires. The plain arm is the control and is not ranked.

1. `omp` - first_run 6/12, assisted 8/12, 69.47 min, unavailable (no token counters)
2. `codex` - first_run 4/10, assisted 4/10, 53.63 min, unavailable (no token counters)
3. `opencode` - first_run 2/12, assisted 3/12, 50.94 min, $0.0000

How a number is made: `first_run` is the count of tasks whose acceptance command exited 0 after the harness's first session, with no help; `assisted` counts tasks that passed after a second session handed the failing gate's output; `minutes` is wall clock of the sessions this tool started; `cost_usd` is tokens from the server's `/metrics` counters times the tariff above.

| task | plain | omp | opencode | codex | claude |
|---|---|---|---|---|---|
| claims-gate-evidence-without-date | failed | assisted | first_run | failed (no attempt) | unavailable |
| claims-gate-missing-evidence | failed | first_run | failed | first_run | unavailable |
| claims-gate-undated-claim | failed (no attempt) | failed (no attempt) | failed (no attempt) | refused: prompt 35119 > ctx 32768 | unavailable |
| docs-gate-conflict-marker | failed | first_run | failed (no attempt) | first_run | unavailable |
| docs-gate-empty-document | failed | first_run | first_run | first_run | unavailable |
| docs-gate-not-utf8 | failed | first_run | assisted | first_run | unavailable |
| rows-gate-absolute-path | failed | first_run | failed (no attempt) | refused: prompt 35119 > ctx 32768 | unavailable |
| rows-gate-bad-status | first_run | failed | failed | failed (no attempt) | unavailable |
| rows-gate-id-mismatch | failed | failed (no attempt) | failed (no attempt) | failed | unavailable |
| rows-gate-missing-files | failed | first_run | failed (no attempt) | failed | unavailable |
| tasks-gate-id-mismatch | failed | assisted | failed (no attempt) | failed (no attempt) | unavailable |
| tasks-gate-missing-seed | failed | failed (no attempt) | failed | failed (no attempt) | unavailable |

## Refused, and why

- **codex / claims-gate-undated-claim**: refused: prompt 35119 > ctx 32768 - the request never reached generation, so this is not a harness verdict
- **codex / rows-gate-absolute-path**: refused: prompt 35119 > ctx 32768 - the request never reached generation, so this is not a harness verdict

## Unavailable, and why

- **claude**: its sessions did not reach the fixed model: the server saw no tokens for a canary session (exit -1, 186.8 s), so any result would be another model or none at all

## Scratch

Sessions ran in `C:\Users\kevin\AppData\Local\Temp\harness-compare-2026-12-06-5jlze9ka` (outside the repository); every prompt, harness output and acceptance transcript is there.

> **Disclosure (2026-12-14):** this run predates the reference-fix withholding: each arm's copy carried `tasks/*/fix.py` and the plain arm's file listing named them, so a session could read the reference repair and the scores may be optimistic.

