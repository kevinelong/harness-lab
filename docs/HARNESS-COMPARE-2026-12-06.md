# Harness comparison, 2026-12-06

4 harness(es) - omp, opencode, codex, claude - driven non-interactively against one fixed local model over 12 seeded tasks.

- **Model**: `Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf` (path=D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf size=16368352288 mtime=2026-11-18 09:32:56 build=12611)
- **Build**: version: 1.0.0-dev (build 12611, commit 690b87d88)
- **Port**: 8099 (served at `http://127.0.0.1:8099/v1`)
- **Tariff**: $0.00 per 1M input tokens, $0.00 per 1M output tokens - a local server, so a zero cost is a stated price, not a missing number
- **Task set**: 12 task(s) under `tasks/`, each red after its seed and green after its reference fix (`python tools/check-task-set.py --seed-selftest`)
- **Sessions**: up to 600 s each, at most 2 per task, served at a 65536-token context
- **Machine at start**: 29.7 GiB free physical, 28.4 GiB commit headroom, 0 plan worker(s), 0 inference process(es) resident

| harness | version | attempted | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|---|---|
| omp | omp/19.4.5 | 12/12 | 11/12 | 11/12 | 38.93 | $0.0000 | 2600/1851 |
| opencode | 1.17.15 | 12/12 | 3/12 | 4/12 | 62.83 | $0.0000 | 6604/1951 |
| codex | codex-cli 0.158.0 | 12/12 | 9/12 | 9/12 | 34.54 | $0.0000 | 4154/1271 |
| claude | 2.1.266 (Claude Code) | 12/12 | 11/12 | 11/12 | 94.49 | $0.0000 | 6260/548 |

How a number is made: `first_run` is the count of tasks whose acceptance command exited 0 after the harness's first session, with no help; `assisted` counts tasks that passed after a second session handed the failing gate's output; `minutes` is wall clock of the sessions this tool started; `cost_usd` is tokens from the server's `/metrics` counters times the tariff above.

| task | omp | opencode | codex | claude |
|---|---|---|---|---|
| claims-gate-evidence-without-date | first_run | failed (no attempt) | failed (no attempt) | first_run |
| claims-gate-missing-evidence | first_run | first_run | first_run | first_run |
| claims-gate-undated-claim | first_run | first_run | first_run | first_run |
| docs-gate-conflict-marker | first_run | first_run | first_run | first_run |
| docs-gate-empty-document | first_run | failed (no attempt) | first_run | first_run |
| docs-gate-not-utf8 | first_run | failed (no attempt) | first_run | first_run |
| rows-gate-absolute-path | first_run | failed | first_run | first_run |
| rows-gate-bad-status | first_run | assisted | failed (no attempt) | first_run |
| rows-gate-id-mismatch | first_run | failed (no attempt) | first_run | first_run |
| rows-gate-missing-files | first_run | failed (no attempt) | failed (no attempt) | first_run |
| tasks-gate-id-mismatch | failed (no attempt) | failed | first_run | first_run |
| tasks-gate-missing-seed | first_run | failed (no attempt) | first_run | failed (no attempt) |

## Scratch

Sessions ran in `C:\Users\kevin\AppData\Local\Temp\harness-compare-2026-12-06-7872jquf` (outside the repository); every prompt, harness output and acceptance transcript is there.

> **Disclosure (2026-12-14):** this run predates the reference-fix withholding: each arm's copy carried `tasks/*/fix.py` and the plain arm's file listing named them, so a session could read the reference repair and the scores may be optimistic.

