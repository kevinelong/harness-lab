# Evidence - Vals Harness Benchmark readback: 155 tasks, three models x three harnesses, accuracy within 6 points, cost up to 2.4x per test, native harness never cheapest (2026-12-31)

Task: `s3-vals-harness-benchmark-is-a-source-row`.

## Change

- `SOURCES.md`: added the **Vals Harness Benchmark** to the "Added by the scan" table
  (`www.vals.ai/benchmarks/harness-benchmark`, updated 2026-12-09) and **closed standing question 3** with the
  measured numbers and its convergence with Agent Arena (12-16).
- `docs/evidence/s3-vals-harness-benchmark-is-a-source-row.md`: this readback (primary page read 2026-12-31).
- `tools/gate-vals-harness-benchmark.py` (the row's seeded gate): extended from a name-and-numbers presence check
  to the acceptance's facts checked in **both** `SOURCES.md` and this evidence file, plus a structural check that
  the standing-question 3 block itself (between `3. Are there` and `4. Anything`) names the benchmark with a
  2026-12-31 date. Base-failing before this turn; exit 0 after it.

No tool changes; the benchmark needs paid hosted models and is not runnable here (read-only, cost 0).

## Source

- URL read 2026-12-31: `https://www.vals.ai/benchmarks/harness-benchmark` (HTTP 200, text/html).
- The earlier probed path `vals.ai/benchmarks/harness` returns 404; the live path is
  `/benchmarks/harness-benchmark`. Location recorded in `HARNESS-NEWS-2026-12-31.md` section 2.9 and shortlist
  item 3, and in the 2026-12-31 scan log of `SOURCES.md`.
- Dates on the page: header **"Updated 12/9/2026"** (title and description too); results charts dated
  **Dec 09, 2026** and **Dec 10, 2026**; the sidebar lists "Harness Benchmark Dec 10, 26". The changelog at the
  bottom reads: *"This benchmark was updated on 12/17/26 to grade every Vibe Code Bench application with the
  Vibe Code Bench v1.1.1 grader, which uses a stricter bar for passing. We regraded the applications from the
  original runs, so the change comes from grading alone. Vibe Code Bench scores are lower for every model and
  harness, and overall scores dropped by 1 to 3 percentage points."* So the page's own header date is 2026-12-09
  and a 12-17 regrade (same runs, stricter grader) sits under it; the 6-point accuracy takeaway is unchanged
  by that note.

## Design (as the page states)

- **155 tasks** from five coding benchmarks: Code Migration **25**, ProgramBench **30**, SWE-bench Multimodal
  **40**, Terminal-Bench 4 **35**, Vibe Code Bench **25**. Subset chosen as unsaturated from regular runs
  (easiest and hardest tasks filtered out), run with the same sandboxes, time limits and graders as the main
  benchmarks, at **medium reasoning effort**.
- **Three models x three harnesses**: each model runs in its lab's own harness plus two third-party harnesses
  (**Pi 1.5.0** and **OpenCode 1.18.29**) at one pinned version, **stock, without extensions**:

| Harness | Version | Models |
|---|---|---|
| Claude Code | 2.1.332 | Claude Opus 5.5 |
| Codex | 0.163.0 | GPT-6.2 Sol |
| Antigravity | 1.4.2 | Gemini 4 Neon |
| Pi | 1.5.0 | Claude Opus 5.5, GPT-6.2 Sol, Gemini 4 Neon |
| OpenCode | 1.18.29 | Claude Opus 5.5, GPT-6.2 Sol, Gemini 4 Neon |

- Scoring: each task by its source benchmark's grader; ProgramBench uses the alternate **"Almost Resolved"**
  score (share of tasks with at least 95% of hidden tests passing); overall score is the equal-weight mean of
  the five benchmark scores.

## Leaderboards as read (2026-12-31)

| Model (Medium) | Harness | Score | Cost / Test | Duration / Test |
|---|---|---|---|---|
| Gemini 4 Neon | Antigravity (native) | 54.87% | $7.12 | 42m57s |
| Gemini 4 Neon | OpenCode | 53.64% | $4.73 | 22m06s |
| Gemini 4 Neon | Pi | 53.01% | $5.08 | 37m03s |
| Claude Opus 5.5 | Pi | 63.60% | $19.95 | 1h03m |
| Claude Opus 5.5 | OpenCode | 60.75% | $24.48 | 56m27s |
| Claude Opus 5.5 | Claude Code (native) | 58.63% | $26.29 | 50m34s |
| GPT-6.2 Sol | OpenCode | 60.62% | $3.18 | 25m49s |
| GPT-6.2 Sol | Codex (native) | 59.28% | $1.61 | 17m51s |
| GPT-6.2 Sol | Pi | 58.29% | $1.33 | 17m37s |

## Every acceptance figure checked against the primary page

- **155 tasks**: page states "The benchmark includes a total of 155 tasks"; breakdown 25+30+40+35+25 = 155.
- **Three models x three harnesses**: three models (Claude Opus 5.5, GPT-6.2 Sol, Gemini 4 Neon), each on three
  harnesses (native + Pi + OpenCode), leaderboards of three rows each.
- **Accuracy within 6 points, about error bars**: page's key takeaway verbatim: *"For each model, the overall
  scores in its three harnesses fall within 6 percentage points of each other, around the size of the error
  bars."* Computed spreads: Gemini 4 Neon 54.87 - 53.01 = **1.86 pp**; Claude Opus 5.5 63.60 - 58.63 = **4.97 pp**;
  GPT-6.2 Sol 60.62 - 58.29 = **2.33 pp**. Maximum **4.97 pp <= 6 pp**.
- **Cost up to 2.4x per test, ranges $1.33-$3.18; $4.73-$7.12; $19.95-$26.29**: page states *"The same model can
  cost up to 2.4 times as much per test depending on the harness: $1.33 to $3.18 for GPT-6.2 Sol, $4.73 to $7.12
  for Gemini 4 Neon and $19.95 to $26.29 for Claude Opus 5.5."* Computed ratios: Sol 3.18 / 1.33 = **2.39x**
  (the "up to 2.4 times"); Gemini 7.12 / 4.73 = **1.51x**; Opus 26.29 / 19.95 = **1.32x**. All three ranges
  match the leaderboards above.
- **Native harness never cheapest**: page states *"The native harness was not the lowest-cost option for any
  model."* Checked row by row: **Claude Opus 5.5** - native Claude Code $26.29 against Pi $19.95 cheapest (native
  is the **most** expensive); **Gemini 4 Neon** - native Antigravity $7.12 against OpenCode $4.73 cheapest
  (native again **most** expensive); **GPT-6.2 Sol** - native Codex $1.61 against Pi $1.33 cheapest (native
  **middle**, OpenCode $3.18 most expensive). No model has its native harness at the lowest cost.
- **Steps up to 2.6x**: page states *"Claude Opus 5.5 takes about 2.6 times as many steps in Claude Code as in
  OpenCode"* and *"GPT-6.2 Sol takes a median of about 1.6 times as many steps per task in Codex as in
  OpenCode"*. Summed model responses over all 155 tasks: Claude Opus 5.5 **46,166** (Claude Code) / 26,557 (Pi)
  / **17,498** (OpenCode) = **2.64x**; GPT-6.2 Sol **11,005** / 8,264 / **5,793** = **1.90x** (the 1.6x is a
  per-task median, the sums are a different aggregation); Gemini 4 Neon 14,404 / 10,967 / 7,715 = 1.87x.
- **Other findings on the page** (recorded, not in the acceptance): stock Pi has **no subagent tool** and so
  launched none; Claude Opus 5.5 launched 539 subagents in Claude Code and 286 in OpenCode (mostly Code
  Migration, and in Claude Code the spawns filled the sandbox disk on long tasks); GPT-6.2 Sol launched 450 in
  OpenCode and **0** in Codex; Gemini 4 Neon launched 18 (OpenCode) and 4 (Antigravity). Timeouts: Gemini
  4 Neon Antigravity 4 tasks, Pi 3, OpenCode 0. Tool-use mix is mostly harness-agnostic (Opus ~90% shell calls
  in all three harnesses).

## Closes standing question 3

Standing question 3 asked whether there are evaluation harnesses for agent behaviour we could lift instead of
growing ours. This benchmark answers the *question behind* it from a second lab: which harness to use, holding
the model and tasks fixed, ranked by accuracy and **cost per test**. Its verdict matches Agent Arena
(arXiv 2612.27331, 12-16: four harnesses x ten models, harness effects small and mostly overlapping, only
Codex significantly below, 20-30% cheaper per task): on strong models accuracy is about the same across
harnesses within error bars, while cost moves up to 2.4x and steps up to 2.6x, and the vendor's own native
harness is never the cheapest. So the axis worth building an eval around is **cost per solved test**, which no
other instrument in the queue has printed alongside accuracy. Our own `tools/harness-compare.py` carries
`cost_usd`, but it is estimated from token counters times a stated tariff (a local zero tariff is a price, not
a measured bill), not a hosted harness's billed API spend; Vals reports the billed per-test cost. Not runnable
here: three hosted models across five benchmarks, paid.

## Proof (run after the last edit)

- `python tools/check-docs.py --root .` - exit 0: `check-docs: 421 markdown file(s) ...` then
  `check-docs: ok` (`notes/INDEX.md` regenerated with `tools/notes-index.ps1 -Repo <this worktree>`, 134 notes:
  the script's default `-Repo` is the main tree `C:\Users\kevin\harness-lab`, so in a worktree the path must be
  passed).
- `python tools/gate-vals-harness-benchmark.py` - exit 0, prints `gate: OK - Vals Harness Benchmark recorded
  in SOURCES.md and docs/evidence/s3-vals-harness-benchmark-is-a-source-row.md`.
- Before the edits (base): the same gate printed `gate: FAIL - docs/evidence/s3-vals-harness-benchmark-is-a-source-row.md
  is missing` and exited 1; `check-docs` exited 1 on the stale notes/INDEX.md.
