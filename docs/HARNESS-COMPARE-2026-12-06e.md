# Harness comparison, 2026-12-06

2 harness(es) - plain, claude - driven non-interactively against one fixed local model over 12 seeded tasks.

- **Model**: `Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf` (path=D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf size=16368352288 mtime=2026-11-18 09:32:56 build=12611)
- **Build**: version: 1.0.0-dev (build 12611, commit 690b87d88)
- **Port**: 8099 (served at `http://127.0.0.1:8099/v1`)
- **Tariff**: $0.00 per 1M input tokens, $0.00 per 1M output tokens - a local server, so a zero cost is a stated price, not a missing number
- **Task set**: 12 task(s) under `tasks/`, each red after its seed and green after its reference fix (`python tools/check-task-set.py --seed-selftest`)
- **Plain arm**: `plain` is the control - the fixed model driven through one minimal session loop, one chat completion per task with no tools, no skill pack and no second session - scored over the same tasks, by the same acceptance commands, into the same results file. No harness is ranked unless it clears this arm.
- **Sessions**: up to 900 s each, at most 2 per task (the plain arm one), served at a 65536-token context
- **Machine at start**: 37.5 GiB free physical, 29.2 GiB commit headroom, 0 plan worker(s), 0 inference process(es) resident

| harness | version | attempted | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|---|---|
| plain | plain arm (one minimal session loop, no tools) | 12/12 | 6/12 | 6/12 | 2.57 | $0.0000 | 6823/64 |
| claude | 2.1.266 (Claude Code) | 12/12 | 12/12 | 12/12 | 137.53 | $0.0000 | 6100/728 |

## Ranking

`claude` scores 12/12 first_run against the plain arm's 6/12 - a lead of 6 task(s), the margin this report requires. The plain arm is the control and is not ranked.

1. `claude` - first_run 12/12, assisted 12/12, 137.53 min, $0.0000

How a number is made: `first_run` is the count of tasks whose acceptance command exited 0 after the harness's first session, with no help; `assisted` counts tasks that passed after a second session handed the failing gate's output; `minutes` is wall clock of the sessions this tool started; `cost_usd` is tokens from the server's `/metrics` counters times the tariff above.

| task | plain | claude |
|---|---|---|
| claims-gate-evidence-without-date | first_run | first_run |
| claims-gate-missing-evidence | failed | first_run |
| claims-gate-undated-claim | failed | first_run |
| docs-gate-conflict-marker | first_run | first_run |
| docs-gate-empty-document | first_run | first_run |
| docs-gate-not-utf8 | first_run | first_run |
| rows-gate-absolute-path | first_run | first_run |
| rows-gate-bad-status | failed | first_run |
| rows-gate-id-mismatch | first_run | first_run |
| rows-gate-missing-files | failed | first_run |
| tasks-gate-id-mismatch | failed | first_run |
| tasks-gate-missing-seed | failed | first_run |

## Scratch

Sessions ran in `C:\Users\kevin\AppData\Local\Temp\harness-compare-2026-12-06-lwxmi8dl` (outside the repository); every prompt, harness output and acceptance transcript is there.

> **Disclosure (2026-12-14):** this run predates the reference-fix withholding: each arm's copy carried `tasks/*/fix.py` and the plain arm's file listing named them, so a session could read the reference repair and the scores may be optimistic.

