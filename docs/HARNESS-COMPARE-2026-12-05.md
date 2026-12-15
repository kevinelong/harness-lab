# Harness comparison, 2026-12-05

4 harness(es) - omp, opencode, codex, claude - driven non-interactively against one fixed local model over 12 seeded tasks.

- **Model**: `Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf` (path=D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf size=16368352288 mtime=2026-11-18 09:32:56 build=12611)
- **Build**: version: 1.0.0-dev (build 12611, commit 690b87d88)
- **Port**: 8099 (served at `http://127.0.0.1:8099/v1`)
- **Tariff**: $0.00 per 1M input tokens, $0.00 per 1M output tokens - a local server, so a zero cost is a stated price, not a missing number
- **Task set**: 12 task(s) under `tasks/`, each red after its seed and green after its reference fix (`python tools/check-task-set.py --seed-selftest`)
- **Sessions**: up to 300 s each, at most 2 per task, served at a 32768-token context
- **Machine at start**: 34.7 GiB free physical, 32.4 GiB commit headroom, 0 plan worker(s), 0 inference process(es) resident

| harness | version | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|---|
| omp | omp/19.4.5 | 12/12 | 12/12 | 22.88 | $0.0000 | 5756/1092 |
| opencode | 1.17.15 | 3/12 | 5/12 | 51.58 | $0.0000 | 8177/1279 |
| codex | codex-cli 0.158.0 | 7/12 | 7/12 | 39.08 | $0.0000 | 6079/1384 |
| claude | 2.1.266 (Claude Code) | unavailable | unavailable | unavailable | unavailable | 0/0 |

How a number is made: `first_run` is the count of tasks whose acceptance command exited 0 after the harness's first session, with no help; `assisted` counts tasks that passed after a second session handed the failing gate's output; `minutes` is wall clock of the sessions this tool started; `cost_usd` is tokens from the server's `/metrics` counters times the tariff above.

| task | omp | opencode | codex | claude |
|---|---|---|---|---|
| claims-gate-evidence-without-date | first_run | failed | first_run | unavailable |
| claims-gate-missing-evidence | first_run | first_run | failed (no attempt) | unavailable |
| claims-gate-undated-claim | first_run | failed (no attempt) | failed | unavailable |
| docs-gate-conflict-marker | first_run | failed (no attempt) | first_run | unavailable |
| docs-gate-empty-document | first_run | first_run | first_run | unavailable |
| docs-gate-not-utf8 | first_run | first_run | first_run | unavailable |
| rows-gate-absolute-path | first_run | assisted | failed | unavailable |
| rows-gate-bad-status | first_run | assisted | failed (no attempt) | unavailable |
| rows-gate-id-mismatch | first_run | failed (no attempt) | failed | unavailable |
| rows-gate-missing-files | first_run | failed (no attempt) | first_run | unavailable |
| tasks-gate-id-mismatch | first_run | failed (no attempt) | first_run | unavailable |
| tasks-gate-missing-seed | first_run | failed | first_run | unavailable |

## Unavailable, and why

- **claude**: measured 2026-12-05: pointed at the local server it still spent $3.42 over 11 sessions against the real Anthropic API (session JSON: total_cost_usd 0.346, cache_read_input_tokens 345649) while the server counters stayed still; not scored, because its traffic is not the fixed model

## Scratch

Sessions ran in `C:\Users\kevin\AppData\Local\Temp\harness-compare-2026-12-05-ay6j5zrn` (outside the repository); every prompt, harness output and acceptance transcript is there.

Superseded 2026-12-06 00:40: `docs/HARNESS-COMPARE-2026-12-05b.md` runs the fourth harness through `tools/claude-bridge.py` (canary: 725 prompt tokens) and states attempts as the denominator; this file is kept as the three-harness record.

> **Disclosure (2026-12-14):** this run predates the reference-fix withholding: each arm's copy carried `tasks/*/fix.py` and the plain arm's file listing named them, so a session could read the reference repair and the scores may be optimistic.
