# Harness comparison, 2026-12-06

2 harness(es) - plain, claude - driven non-interactively against one fixed local model over 12 seeded tasks.

- **Model**: `Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf` (path=D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf size=16368352288 mtime=2026-11-18 09:32:56 build=12611)
- **Build**: version: 1.0.0-dev (build 12611, commit 690b87d88)
- **Port**: 8099 (served at `http://127.0.0.1:8099/v1`)
- **Tariff**: $0.00 per 1M input tokens, $0.00 per 1M output tokens - a local server, so a zero cost is a stated price, not a missing number
- **Task set**: 12 task(s) under `tasks/`, each red after its seed and green after its reference fix (`python tools/check-task-set.py --seed-selftest`)
- **Plain arm**: `plain` is the control - the fixed model driven through one minimal session loop, one chat completion per task with no tools, no skill pack and no second session - scored over the same tasks, by the same acceptance commands, into the same results file. No harness is ranked unless it clears this arm.
- **Sessions**: up to 900 s each, at most 2 per task, served at a 65536-token context
- **Machine at start**: 37.8 GiB free physical, 29.3 GiB commit headroom, 0 plan worker(s), 0 inference process(es) resident

| harness | version | attempted | first_run | assisted | minutes | min/solved task | cost_usd | tokens in/out | tokens/solved task |
|---|---|---|---|---|---|---|---|---|---|
| plain | plain arm (one minimal session loop, no tools) | 12/12 | 0/12 | 0/12 | 0.27 | unavailable (0 solved) | $0.0000 | 3664/3 | unavailable (0 solved) |
| claude | 2.1.266 (Claude Code) | 12/12 | 12/12 | 12/12 | 109.51 | 9.13 | $0.0000 | 6097/599 | 558 |

## Ranking

`claude` scores 12/12 first_run against the plain arm's 0/12 - a lead of 12 task(s), the margin this report requires. The plain arm is the control and is not ranked.

1. `claude` - first_run 12/12, assisted 12/12, 109.51 min, $0.0000

## Corrections

A number in this report changed after it was first published. Each entry dates the correction, names what was wrong and states which numbers moved; the table above is the corrected version.

- **2026-12-06** - wrong: the plain arm 0/12 first_run (0.27 min, 3 output tokens total) is a prompt-order artifact, not a control score: run_matrix built the prompt before copy_tree, so the tool-less control was asked about a directory that did not exist and saw none of the seeded files (fixed in 7ae4855); the claude row is valid and unaffected (12/12 first_run, 12/12 assisted, 109.51 min, slowest 955 s at the 1200 s floor) - numbers moved: plain 0/12 -> 7/12 first_run (2.23 min, 8634/63 tokens) on the fixed control proof (docs/evidence/plain-arm-sees-the-copy.md), so the claude lead over plain is 5 tasks (12 vs 7), not 12 (12 vs 0); the authoritative rerun HARNESS-COMPARE-2026-12-06e scores plain 6/12 against claude 12/12 (lead 6); claude 12/12 first_run unchanged; the plain table row above remains the pre-fix artifact

How a number is made: `first_run` is the count of tasks whose acceptance command exited 0 after the harness's first session, with no help; `assisted` counts tasks that passed after a second session handed the failing gate's output; `minutes` is wall clock of the sessions this tool started; `cost_usd` is tokens from the server's `/metrics` counters times the tariff above; `min/solved task` and `tokens/solved task` divide those totals by the tasks the arm solved - acceptance passing on either session - and a failed attempt stays in the numerator, so the arm that needed a retry shows the retry.

| task | plain | claude |
|---|---|---|
| claims-gate-evidence-without-date | failed (no attempt) | first_run |
| claims-gate-missing-evidence | failed (no attempt) | first_run |
| claims-gate-undated-claim | failed (no attempt) | first_run |
| docs-gate-conflict-marker | failed (no attempt) | first_run |
| docs-gate-empty-document | failed (no attempt) | first_run |
| docs-gate-not-utf8 | failed (no attempt) | first_run |
| rows-gate-absolute-path | failed (no attempt) | first_run |
| rows-gate-bad-status | failed (no attempt) | first_run |
| rows-gate-id-mismatch | failed (no attempt) | first_run |
| rows-gate-missing-files | failed (no attempt) | first_run |
| tasks-gate-id-mismatch | failed (no attempt) | first_run |
| tasks-gate-missing-seed | failed (no attempt) | first_run |

## Scratch

Sessions ran in `C:\Users\kevin\AppData\Local\Temp\harness-compare-2026-12-06-i64lxm22` (outside the repository); every prompt, harness output and acceptance transcript is there.

> **Disclosure (2026-12-14):** this run predates the reference-fix withholding: each arm's copy carried `tasks/*/fix.py` and the plain arm's file listing named them, so a session could read the reference repair and the scores may be optimistic.

