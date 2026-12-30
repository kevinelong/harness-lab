# Harness comparison, 2026-12-29

3 harness(es) - plain, omp, opencode - driven non-interactively against one fixed local model over 9 seeded tasks.

- **Model**: `Qwen4-35B-A3B-UD-IQ2_XXS-00001-of-00002.gguf` (path=C:/Users/kevin/models/qwen4-35b-a3b-ud-iq2-xxs/UD-IQ2_XXS/Qwen4-35B-A3B-UD-IQ2_XXS-00001-of-00002.gguf size=12396617824 mtime=2026-12-28 22:40:22 build=13762)
- **Build**: version: 1.2.0-dev (build 13762, commit 5b90097e9)
- **Server**: `C:/Users/kevin/tools/llama-b13762/bin/llama-server.exe` extra args `-ngl 99 -ncmoe 28 -fa on -ctk q8_0 -ctv q8_0 -b 2048 -ub 512`
- **Port**: 8099 (served at `http://127.0.0.1:8099/v1`)
- **Tariff**: $0.00 per 1M input tokens, $0.00 per 1M output tokens - a local server, so a zero cost is a stated price, not a missing number
- **Task set**: 9 task(s) under `tasks/`, each red after its seed and green after its reference fix (`python tools/check-task-set.py --seed-selftest`) - a named subset, so this is not the whole set
- **Plain arm**: `plain` is the control - the fixed model driven through one minimal session loop, chat completions returning whole-file blocks with no tools and no skill pack; when the first response changed files and the gate still failed, a second session is handed the gate's own output, as every other arm's second session is - scored over the same tasks, by the same acceptance commands, into the same results file. No harness is ranked unless it clears this arm.
- **Sessions**: up to 900 s each, at most 2 per task, served at a 32768-token context
- **Machine at start**: 9.6 GiB free physical, 13.1 GiB commit headroom, 0 plan worker(s), 0 inference process(es) resident
- **Load gates for this host**: 8.0 GiB free physical, 8.0 GiB commit headroom (`--min-free-gib`/`--min-commit-gib`; the desktop defaults are 9 / 8)

| harness | version | attempted | first_run | assisted | minutes | min/solved task | cost_usd | tokens in/out | tokens/solved task | interruptions_per_task | review_minutes | cost_per_gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | plain arm (one minimal session loop, no tools) | 9/9 | 4/9 (95% CI 0.137-0.788, n=9) | 4/9 (95% CI 0.137-0.788, n=9) | 10.03 | 2.51 | $0.0000 | 4559/393 | 1238 | 0.00 | not captured | 1238 |
| omp | omp/19.8.16 | 9/9 | 8/9 (95% CI 0.518-0.997, n=9) | 8/9 (95% CI 0.518-0.997, n=9) | 48.53 | 6.07 | $0.0000 | 3608/2485 | 762 | 0.00 | not captured | 762 |
| opencode | 1.15.4 | 8/9, 1 refused | 8/8 (95% CI 0.631-1.000, n=8) | 8/8 (95% CI 0.631-1.000, n=8) | 41.36 | 5.17 | $0.0000 | 4869/1624 | 812 | 0.00 | not captured | 706 |

## Ranking refused

**No ranking is presented.** The best harness, `opencode`, scored 8/8 first_run against the plain arm's 4/8 over 8 common task(s) - a lead of 4 task(s): 95% CI for the difference -0.212 to 0.843; the interval includes zero, so they are not separated and these results do not rank the harnesses.

- `omp` - `omp`, scored 8/9 first_run against the plain arm's 4/9 over 9 common task(s) - 95% CI for the difference -0.270 to 0.860 includes zero: not separated

- `opencode` - `opencode`, scored 8/8 first_run against the plain arm's 4/8 over 8 common task(s) - 95% CI for the difference -0.212 to 0.843 includes zero: not separated

How a number is made: `first_run` is the count of tasks whose acceptance command exited 0 after the harness's first session, with no help; `assisted` counts tasks that passed after a second session handed the failing gate's output; `minutes` is wall clock of the sessions this tool started; `cost_usd` is tokens from the server's `/metrics` counters times the tariff above; `min/solved task` and `tokens/solved task` divide those totals by the tasks the arm solved - acceptance passing on either session - and a failed attempt stays in the numerator, so the arm that needed a retry shows the retry.

`interruptions_per_task` divides the sum of each attempt's `interruptions` (approval prompts or check-ins) by the tasks that ran; `review_minutes` sums each attempt's post-hoc `review_minutes` (a person reading its diff); `cost_per_gate` divides tokens by acceptance gates passed. `interruptions` is counted from each session transcript (lines matching the approval-prompt markers in `tools/attention-fields.py`), so an arm configured to bypass approvals records a measured 0; `review_minutes` comes from the hand-recorded `--review-minutes` sidecar and those cells read `not captured` when no sidecar or key was given - a missing field is never shown as zero.

| task | plain | omp | opencode |
|---|---|---|---|
| claims-gate-evidence-without-date | first_run | first_run | first_run |
| claims-gate-missing-evidence | failed (no attempt) | first_run | first_run |
| claims-gate-undated-claim | failed (no attempt) | first_run | first_run |
| rows-gate-absolute-path | first_run | first_run | first_run |
| rows-gate-bad-status | failed (no attempt) | first_run | first_run |
| rows-gate-id-mismatch | first_run | first_run | first_run |
| rows-gate-missing-files | failed (no attempt) | first_run | first_run |
| tasks-gate-id-mismatch | first_run | first_run | first_run |
| tasks-gate-missing-seed | failed (no attempt) | failed (no attempt) | not scored |

## Refused, and why

- **opencode / tasks-gate-missing-seed**: refused: prompt 40104 > ctx 32768 - the request never reached generation, so this is not a harness verdict

## Scratch

Sessions ran in `C:\Users\kevin\AppData\Local\Temp\harness-compare-2026-12-29-6jwajsxg` (outside the repository); every prompt, harness output and acceptance transcript is there.

