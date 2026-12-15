# Harness comparison, 2026-12-06

1 harness(es) - claude - driven non-interactively against one fixed local model over 12 seeded tasks.

- **Model**: `Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf` (path=D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf size=16368352288 mtime=2026-11-18 09:32:56 build=12611)
- **Build**: version: 1.0.0-dev (build 12611, commit 690b87d88)
- **Port**: 8099 (served at `http://127.0.0.1:8099/v1`)
- **Tariff**: $0.00 per 1M input tokens, $0.00 per 1M output tokens - a local server, so a zero cost is a stated price, not a missing number
- **Task set**: 12 task(s) under `tasks/`, each red after its seed and green after its reference fix (`python tools/check-task-set.py --seed-selftest`)
- **Sessions**: up to 900 s each, at most 2 per task (the plain arm one), served at a 65536-token context
- **Machine at start**: 28.8 GiB free physical, 27.5 GiB commit headroom, 0 plan worker(s), 0 inference process(es) resident - PREFLIGHT WAS OVERRIDDEN, so contention is part of this measurement

| harness | version | attempted | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|---|---|
| claude | 2.1.266 (Claude Code) | 0/12 | unavailable | unavailable | unavailable | unavailable | 0/0 |

## Ranking refused

**No ranking is presented.** This run has no `plain` arm, so there is no control number to clear; add `plain` to --harnesses and score it first.

How a number is made: `first_run` is the count of tasks whose acceptance command exited 0 after the harness's first session, with no help; `assisted` counts tasks that passed after a second session handed the failing gate's output; `minutes` is wall clock of the sessions this tool started; `cost_usd` is tokens from the server's `/metrics` counters times the tariff above.

| task | claude |
|---|---|
| claims-gate-evidence-without-date | unavailable |
| claims-gate-missing-evidence | unavailable |
| claims-gate-undated-claim | unavailable |
| docs-gate-conflict-marker | unavailable |
| docs-gate-empty-document | unavailable |
| docs-gate-not-utf8 | unavailable |
| rows-gate-absolute-path | unavailable |
| rows-gate-bad-status | unavailable |
| rows-gate-id-mismatch | unavailable |
| rows-gate-missing-files | unavailable |
| tasks-gate-id-mismatch | unavailable |
| tasks-gate-missing-seed | unavailable |

## Unavailable, and why

- **claude**: its sessions did not reach the fixed model: the server saw no tokens for a canary session (exit -1, 180.5 s), so any result would be another model or none at all

## Scratch

Sessions ran in `C:\Users\kevin\AppData\Local\Temp\harness-compare-2026-12-06-0_dk03um` (outside the repository); every prompt, harness output and acceptance transcript is there.

> **Disclosure (2026-12-14):** this run predates the reference-fix withholding: each arm's copy carried `tasks/*/fix.py` and the plain arm's file listing named them, so a session could read the reference repair and the scores may be optimistic.

