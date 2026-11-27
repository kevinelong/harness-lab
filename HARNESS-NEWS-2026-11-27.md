# HARNESS-NEWS-2026-11-27 — the harness shootout shipped, and 14 of its 29 calls turn on how one class of trial is counted

**Scanned 2026-11-27**, window = `2026-11-26T16:15Z` -> `2026-11-27T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/g-harness-evals`, `garrytan/gstack-evals`,
`garrytan/gstack`, `UKGovernmentBEIS/inspect_ai`, `amd/gaia`, `EveryInc/compound-engineering-plugin`,
`kunchenguid/no-mistakes`, `cursor/plugins`, `anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`,
`vercel-labs/skills`, `mattpocock/skills`, `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`,
`asmartbear/asb-skills`, `ai-evals-course/evals-skills`, `prime-radiant-inc/*`; `curl` over eight feeds and two
Substack archives plus one transcript page; `omp --version`; `git -C` over `C:/Users/kevin/iimage` and the three
vendor packs; `find`/`grep`/`python` over `C:/Users/kevin/.omp/vendor`, `C:/Users/kevin/.omp/agent` and
`C:/Users/kevin/iimage` (read only); `powershell -File tools/protocol-check.ps1` twice, the second against a
throwaway empty directory in `%TEMP%` (created and removed). Nothing written outside this repository, and the
wrapper was **not** run: `SCAN-OK` reaches a real `omp` session, which this scan's own rules forbid.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images leaked the
answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two harnesses found the
gate defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point lost to prose), `17` (a
plain request beat the chain), `18` (the described route measured 0 of 60), `19` (the route is a line before the turn),
`20` (the route improved, the outcome did not), `21` (the front page lost the claim), `22` (an ordering description
over-fires), `23` (a helper's refusal scored as non-exposure), `24` (the repair ran in 104 of 104 and named fewer
flaws), `25` (every judged number rested on model-made labels), `26` (a skill was deleted on its own numbers).

Pages read first-hand, one per claim family below: https://github.com/garrytan/g-harness-evals/blob/main/docs/scoreboard.md ,
https://github.com/garrytan/g-harness-evals/commit/8fee269f , https://github.com/garrytan/g-harness-evals/commit/e0d707ee ,
https://github.com/garrytan/g-harness-evals/commit/e71ab0a4 , https://github.com/garrytan/g-harness-evals/commit/18d9ff9b ,
https://github.com/garrytan/g-harness-evals/commit/be5d2a4c , https://github.com/garrytan/g-harness-evals/commit/b77c1512 ,
https://github.com/garrytan/g-harness-evals/commit/559d24d0 ,
https://github.com/garrytan/gstack-evals/pull/464 , https://github.com/garrytan/gstack-evals/pull/465 ,
https://github.com/garrytan/gstack-evals/pull/466 ,
https://github.com/garrytan/gstack-evals/blob/main/wiki/research/2026-11-26-geva-597-subjective-skills-trace-audit.md ,
https://github.com/garrytan/gstack/pull/4857 , https://github.com/garrytan/gstack/pull/4853 ,
https://github.com/garrytan/gstack/pull/4858 , https://github.com/vercel-labs/skills/pull/2804 ,
https://github.com/vercel-labs/skills/pull/2779 , https://github.com/vercel-labs/skills/pull/2787 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2101 ,
https://github.com/kunchenguid/no-mistakes/pull/1823 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6785 ,
https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in .

**The day is one sentence: the ranking shipped, and the page itself says which rule the ranking leans on and what
happens without it.** `garrytan/g-harness-evals` published its November frontier shootout on 52 Terminal-Bench 2.1
tasks and 107 SWE-rebench issues (`#619`, merged `2026-11-26T19:32:41Z`), 20 commits in the window, and its
scoreboard states in the same table's caveats that **14 of the run's 29 preregistered calls change** if trials that
ended in a provider safety stop are left out of scoring instead of counted as failures — 7 from "within 10 points"
to "can't tell apart", 6 from "can't tell apart" to "behind", and one the other way.

- The rule is not exotic: those stops hit **6.4% to 16.7%** of trials "in every Claude Opus 5.5, Claude Fable 5.2,
  Gemini 4 Carbon and Gemini 4 Hydrogen cell" (`docs/scoreboard.md`, read today). The same page prints every call
  both ways. A lab that ships the sensitivity next to the call is doing what `26` §2 asked of our driver: read the
  result from the artefact, not the harness.
- The day's second number is a counter of a different kind. `gstack-evals` **#464** (merged `2026-11-26T20:43:21Z`)
  ran a keyless trace audit over sessions it already held and found that typing `/office-hours` opened and ran the
  skill on **GPT-6.1 Sol in 6 of 6** sessions and on **Opus 5.5 in 2 of 6** — while the **frozen exposure detector
  read 0 in all three arms**, because it expected capitalised markers and Sol answered in prose.
- The third: `gstack-evals` **#466** (opened `2026-11-27T05:39:46Z`, still open) stopped a review-models eval before
  any counted unit, because `/review`'s own procedure ran in **0, 0, 0 and 1 of 10** reviews per gstack arm against a
  plan that needed 9. No model is ranked.
- The fourth is noise: `gstack` **#4857** (merged `2026-11-27T15:57:12Z`) fixed two tests that "no longer fail at
  random" — one case was red **5 times in 48 hours** — and `gstack-evals` **#465** replaced a CI assertion that
  compared the fake docker's clock with the driver's clock after it stamped a launch **660 ms before** a synchronous
  build could have finished.

Our own gate is on its twelfth day: `tools/protocol-check.ps1 -Repo <empty dir>` prints three `ok` absence lines and
`protocol: all checks passed`, exit **0**, and its success line still names no arm (§10).

## 1. The shootout: what the harness-as-variable instrument now reports

`garrytan/g-harness-evals` moved **20 commits** between `2026-11-26T19:32:41Z` and `2026-11-27T11:15:26Z`; repo
`pushed_at` `2026-11-27T11:51:18Z`, 178 stars. `#619` published two tables, and the page's own rule is that numbers
are never compared across task sets.

**52 public Terminal-Bench 2.1 dev tasks** (`frontier-shootout-2026-11-tb`), pruned rows:

| Harness | Model | Pass rate [95% range] | Passes / scored | Cost per solved task | Median trial |
|---|---|---|---|---|---|
| Claude Code 2.1.312 | Opus 5.5 | 85.3% [76.3, 92.9] | 133 / 156 | $0.62 | 246 s |
| Hermes v0.23.1 | Opus 5.5 | 82.1% [72.4, 90.4] | 128 / 156 | $0.69 | 474 s |
| Pi 1.5.0 | Opus 5.5 | 80.1% [69.9, 89.1] | 125 / 156 | $0.55 | 198 s |
| OpenClaw 2026.10.6 | Opus 5.5 | 75.6% [64.7, 85.9] | 118 / 156 | $0.85 | 306 s |
| Pi 1.5.0 | GPT-6 Astra | 87.8% [79.5, 94.9] | 137 / 156 | $1.17 | 258 s |
| Pi 1.5.0 | GPT-6.1 Sol | 85.3% [76.9, 92.3] | 133 / 156 | $0.21 | 210 s |
| Pi 1.5.0 | DeepSeek V4.1 Flash 1017 | 76.3% [66.7, 84.6] | 119 / 156 | $0.07 | 384 s |
| Pi 1.5.0 | GLM 5.3 on Novita fp8 | 54.5% [44.2, 64.7] | 85 / 156 | $0.83 | 894 s |

One row per harness × model from that one run only: the page's rule is that numbers are never compared across task
sets, and the earlier `frontier-harness-2026-11` run carries a 88.5% Claude Code/Opus cell that belongs to it.

What the page prints about its own reliability, in its words:

- **Saturation.** "0 of 52 tasks scored the same in every cell" on the shootout table but "56 of 107" on the
  SWE-rebench table, and in both the run "had less than an 80% chance to detect a gap smaller than 6.7 to 19.9
  points" (8.4 to 9.8 on the saturated set).
- **The classification, and its size.** "A provider safety-filter stop counts as a fail. Stops hit more than 5% of
  trials in every Claude Opus 5.5, Claude Fable 5.2, Gemini 4 Carbon and Gemini 4 Hydrogen cell (6.4% to 16.7%)."
  Then: "With stopped trials left out, 14 of the 29 calls here change." The analysis carries both readings.
- **Own-harness rows are descriptive.** Claude Code, Codex, Gemini CLI, Grok Build and Muse Code each ran only their
  own lab's model, "so it is in no comparison" — which is why an 87.8% Pi/Astra sits above an 85.3% Claude Code/Opus
  without a call.
- **The cheapest solve is not the strongest model.** DeepSeek V4.1 Flash at $0.07 per solved task on Pi is 8.9×
  cheaper than Opus in Claude Code at $0.62, and no call separates it from Opus.
- **No claim check.** The shootout's receipts line reads "no claim check on record" on both tables; the older
  `frontier-harness-2026-11` line names a claim-check reader round 2.
- **An outage that touched one cell's comparison.** In the earlier run "353 of the 896 trials (kept sample included)
  hit a GitHub outage at grade time and 351 were rerun once; under amendment 4's classification alone three calls
  change (OpenClaw on Opus, OpenClaw on Sol, Pi on Sol)".
- **An answer key reached four trials.** "4 Hermes trials ... are scored as fails after a reader blind to the harness
  confirmed they received the answer key through Hermes's web tools (one through a `delegate_task` sub-agent)."

**A vendor's own loop joined the ranking, with the disclosure.** `#497` (`2026-11-27T05:34Z`) makes **QM** runnable
as a harness "on Claude Opus 5.5, GPT-6.1 Sol and Gemini 4 Carbon ... as Garry asked", `#633` (`10:05Z`) puts QM cells
on the counted Ubicloud path and fixes four QM harness bugs, and the page's disclosures end with "QM is a project of
Y Combinator, which Garry Tan runs". Read together with `#641` (`11:15Z`), which moved the Disclosures to the *end* of
the page, the ordering is worth recording as a fact and not a criticism: on the one table where QM appears
(`matrix-mu-2026-11`), its row is marked "interval only, not tested", ran "on the default Docker bridge, so the
network was not held fixed", and its four peers are all "can't tell apart".

**Does it apply here?** Yes, and not as a ranking to copy. Three things are liftable today: (a) a verdict row that
prints **both readings** of the classification it depends on; (b) the **"can't run"** row (`Claude Code with GPT-6.1
Sol`, `Codex with Opus 5.5`, each with the reason) so an empty cell is never a missing result; (c) **cost per solved
task** as the headline with the task-clustered interval, which is the metric none of our instruments computes.
**Files**: `SOURCES.md` (question 3's history), `HARNESS-NEWS-<date>.md` template.
**Instrument**: none; this is a reporting shape, and it costs minutes per report.

## 2. The instrument repairs that shipped before the numbers could be trusted

`g-harness-evals` merged six fixes in the same window, five of them to the machinery that produces the tables above.
They are the useful half of a published eval, because each one is a defect our own driver has in some form.

- **#624** (`2026-11-27T04:06:29Z`) — the budget ledger's fallback priced long prompts at short-context rates. A model
  "with no row of its own in the budget ledger falls back to the dated price table. The table carries the long-context
  tier as `long_prompt`, but the native routes read only `long`, so the fallback dropped the tier". Their rebuilt case
  is a GPT-6.2 Sol request of 272,001 input tokens metered below list. "No published number changes."
- **#626** (`06:41:44Z`) — a counted fan-out now refuses to launch a shard without a launch check that vouches for
  the manifest's commit and that shard, says `pass` or `overridden`, and is **under an hour old**, checked before any
  VM call and again right before each shard launches. And a shard stops itself "once a provider has refused 3 trials
  in a row for lack of credit", because **"about 100 trials"** became infrastructure failures "when xAI credit ran out
  mid-shard in November".
- **#634** (`09:28:20Z`) — the rules-at-scale scripts "stop on incomplete or out-of-plan data instead of quietly
  turning it into numbers"; the published analysis rebuilds unchanged.
- **#490** (`2026-11-26T23:14:25Z`) — a results copy "never follow[s] a symlink out of the results folder":
  *"results come from cloud machines that agents ran on, so a planted symlink could make the controller run git on,
  and copy, files outside the results folder"*; and a fan-out "gives back the budget of shards that never started",
  because "a relaunch could be refused as over budget with nothing spent".
- **#630** (`03:36:42Z`) — trial cleanup stays inside the trial home ("no longer packs or deletes anything through a
  symlink in its home, its packed database included") and the mid-run copy keeps its mark **only when tar could not
  read a file**.
- **#623** (`00:28:00Z`) — the gbrain first-run results: importing a new user's past sessions takes correct, cited
  first-session answers from **21% to 81%** in Claude Code and **78% to 100%** in Codex, and "the first-session
  suggestion adds nothing measurable" — a null published beside the win that decides the default.

**Does it apply here?** `#624` is our `run-plan.ps1` with a different name: a ledger that reserves and bills a run
should price the tier it actually used, and ours records no cost at all (`PLAN.json` has no cost, model or harness
field — §10). `#626`'s "under an hour old" receipt is the shape our `/tmp`-free, ownerless lock lacks (§9, `26` §10).
`#623`'s null-beside-the-win is the reporting habit `21`-`26` keep asking for.
**Files**: `HARNESS-NEWS-<date>.md` template (a null beside every win); `SOURCES.md` (question 3).
**Instrument**: `PLAN.json` field count for `cost`/`model`/`harness` — **0** today, one `jq`.
**Cost**: minutes to measure; the ledger fields are a change to another repo, not this one.

## 3. `gstack-evals` #464: the detector read 0 while the trace read 6 of 6

`#464` (merged `2026-11-26T20:43:21Z`) is a keyless trace audit: "no new session, model call, grader or machine beyond
the analysis host", counts over sessions `gstack-evals` already held. Same six invented founders, Claude Code in every
arm, the same closing template; `/office-hours` typed as the first line in the skill arm.

| | Opus 5.5 skill | Opus plain | Sol skill | Sol plain | particle-1 skill | particle-1 plain |
|---|---|---|---|---|---|---|
| Sessions | 6 | 18 | 6 | 12 | 6 | 12 |
| Opened an office-hours file | **2** | n/a | **6** | n/a | **6** | n/a |
| Procedure ran | 1 | n/a | 6 | n/a | 0 | n/a |
| **Frozen exposure detector** | **0** | n/a | **0** | n/a | **0** | n/a |
| At least one founder turn before advice | **2** | **0** | **6** | 5 | 4 | 0 |
| Demand facts disclosed (simulator log) | 0 of 5 | 0 of 18 | **5 of 5** | 0 of 12 | 1 of 3 | 0 of 12 |
| First move matches the key's customer/wedge | 1 of 5 | 0 of 18 | **5 of 5** | 6 of 12 | 1 of 3 | 0 of 12 |

Three findings, and the third is the one that outlives the skill:

1. **The same typed command runs a subjective skill on one frontier model and not another.** Sol opened it 6 of 6 and
   waited for 7-8 founder answers before advising in all five finished sessions; Opus opened it 2 of 6 and "gave its
   advice in the first reply, before any answer, in 4 of 6". The report's own instruction is the transferable line:
   *"read 'opened', 'ran the procedure' and 'waited for the user' per model before reading any outcome of an
   interactive skill"*.
2. **The skill changed a trace-visible behaviour on Sol and nothing on Opus.** The simulated founder disclosed hidden
   demand facts in 5 of 5 Sol sessions with the skill against 0 of 12 plain — and the same simulator **failed its
   audit**, volunteering unasked facts on 7 of 33 audited turns against a bar of 1. So the disclosure count is
   inflated wherever the founder spoke, and the post says so.
3. **The exposure detector was measuring a format, not a behaviour.** It "expected capitalised markers and missed
   Sol's prose-fallback format" — 0 of 6 in an arm whose transcript shows the skill opened and its procedure ran.
   That is `23`'s "a refusal scored as non-exposure" and `25`-`26`'s judge problems in a third surface: an instrument
   that parses, reports 0, and cannot distinguish "did not run" from "ran in a shape I did not expect". The post also
   records that one of its own repair sentences ("taking your recommended option at every decision") **stopped the
   skill giving the founder any turn at all** — "0 turns in 12 Opus and Sol sessions; that was our harness."

The exposure reconciliation is the other reusable artefact: three plan-ceo-review figures that looked contradictory
are **different protocols**, not different results — **0 of 16** typed (a forced line of the skill's own steps: 16 of
16), **0 of 18** told and gated, and **0.825 / 0.857** under a forced line on 84 real plans, where the outcome was no
gain (Opus **+0.0 points, 95% CI -6.0 to +6.0**). For plan-design-review there is no matched plain arm at all.

**Does it apply here?** It is the closest published instrument to a question we keep asking: does a skill we ship run?
Our own census counted **0 of 33** driver sessions touching a `SKILL.md` in 5,967 tool calls (`19` §10) — and #464 says
a 0 can be the detector. The cheap correction we can adopt without a model call: **count two ways** (a marker parse and
a trace read of file opens, tool calls and turn order) and print both, so a 0 that is a parser shows up as a 0 next to
a non-zero.
**Files**: `SOURCES.md` (question 1's history: exposure is an instrument, not an outcome).
**Instrument**: our census script, run with a second, marker-free reader; the two counts either agree or expose the
parser.
**Cost**: about an hour, no model spend.

## 4. `gstack-evals` #466: the procedure did not run, so nothing is ranked

`#466` (opened `2026-11-27T05:39:46Z`, **open**, `ship466` receipt: 3 review passes, 9 blocking findings, 3 fixed)
asked whether a gstack `/review` pass catches more real bugs per dollar than the alternative voices. It never got to a
counted unit:

- "`/review`'s own procedure ran in **0, 0, 0 and 1 of 10** bug-unit reviews per gstack arm (the plan needed 9), so the
  eval ranks no model, no voice and no default."
- "Only **1 of the 40** gstack bug-unit reviews failed on reader ambiguity alone; every other unexposed review had a
  real skip."
- "Opus 5.5 sent no Codex voice request in **22 of 22** /review sessions. Fable 5.2 sent them in 21 of 22, but a voice
  pass finished with a Codex rollout far less often."
- Cost: "A Fable session cost about **9x** an Opus session ($17.85 and $18.77 per attempted review against $1.96)
  and 5 of 22 Fable sessions ended without a review."
- "The judge never qualified: 9 labels, a provider-pin drift stop, and at most about 94 to 95 of the 100 labels R78
  needs on any path."

**Does it apply here?** Two ways. (a) It is the third consecutive day on which a stage stopped for **exposure**, and the
stop is reported as a supply fact with the number, not as a verdict — the reporting rule `15` §5 named. (b) The
"9 labels" judge stop is our `docs/EVAL-CELL.md` problem in someone else's lab: a decision that needs N labels cannot
be bought in ones. We still hold no eval cell and no label bookkeeping (`docs/EVAL-CELL.md` absent, §10).
**Files**: `docs/EVAL-CELL.md` (the cell this repo has never written, with a minimum-label rule).
**Instrument**: none yet; the cell is the artefact.
**Cost**: an afternoon to draft, no spend.

## 5. Red that was noise: two clocks, and a process that answered `kill(0)`

`gstack` **#4857** (merged `2026-11-27T15:57:12Z`) and `gstack-evals` **#465** (merged `2026-11-26T20:32:19Z`) are
the same defect in two repos: a check that reads a different witness than the event.

- **#4857**: `"cleanup refuses unconfirmed settlement: missing-terminal"` **failed 5 times in 48 hours** across
  branches. The cause is a process halfway out: the case deletes the agent's record, "the agent's 25 ms watchdog then
  exits it", and cleanup caught it mid-exit — *"A process that has exited but that its parent has not collected yet has
  an empty command line and no working directory, yet still answers `kill(0)`, so it is no longer counted as a running
  agent."* The fix re-reads the command line; the new test "fails on the old helper with the CI message and passes with
  the fix"; **10 of 10** repeat runs green. The second case was a network lookup inside a 5 s per-test limit — "20
  parallel runs of the file on main, 1 red ... with the fix, 60 of 60 green over three rounds of 20", and the case now
  takes **0.17 s** against **4.3 s**.
- **#465**: a CI test asserted that the fake docker's `date` stamp was earlier than the driver's `Date.parse` launch
  time; it "failed in both attempts of a CI run (45847563329, shard 9 of 22) with the launch stamped about **660 ms
  before** the build finished, which the synchronous build code cannot produce; the real gap is about 30 ms, so any
  offset between the two clocks turns it red". The fix counts launch lines in the driver's own `sessions.jsonl` when
  the build lands: "one build, one 'built' line with a launch count of 0, and one launch in total". One test file, **6
  lines added, 8 removed**.

Compare our own record: `inspect_ai` **#6785** below is the same shape one layer down (a resume that trusted the
snapshot's mode bits), and `run-plan.ps1` still decides lock staleness by wall-clock age alone (§10).

**Does it apply here?** Directly, and it prices the fix: both repairs are one file and under a dozen lines, and both
were found by a *repeat* count (5 reds in 48 h; a 660 ms offset that a 30 ms window cannot produce). Our own
instruments have no repeat count anywhere: the gate runs once per scan and passes, the driver's `TIMEOUT:` count is a
run count with no second reading.
**Files**: `tools/protocol-check.ps1` (a `--repeat N` that reports variance, or at least the gate's own run count).
**Instrument**: run the gate twice and diff its lines; today the second run prints the same five lines.
**Cost**: ~20 minutes.

## 6. The skills *distribution* layer repaired its own mutations

`vercel-labs/skills` shipped **v1.9.1** (`2026-11-27T05:06:21Z`) with **13 commits** in the window, ten of them the
installer writing something it should not have. The cluster is worth reading as a class, because we vendor by
`git checkout` and would notice none of it.

- **#2804** — `skills remove` deleted the **canonical** skill when an agent's global skills directory is a *symlink to*
  the canonical directory: the entry `~/.gemini/config/skills/<skill>` "is a real directory reached *through* the
  parent link, so `lstat` reports a directory (not a symlink) and the cleanup runs" — `rm -rf` on the source of truth,
  while another agent's copy survived. Reproduced with a fake `$HOME` and a second agent holding the skill "so the
  'no agent left → remove canonical' fallback cannot be blamed".
- **#2779** — a corrupt global lock was "quietly replaced ... with a lock holding only the new skill", because the
  `catch` in `readSkillLock` "returns `createEmptyLockFile()`, the same value it returns for a missing file"; two
  recorded skills (`alpha`, `beta`) vanished and `check`/`update -g` stopped knowing about them. Now only `ENOENT`
  means empty; a parse failure raises `SKILLS_INVALID_GLOBAL_LOCK` with the path.
- **#2792** — `update` "list[s] skipped global skills instead of reporting all up to date" (the silent-skip class
  `gaia` #9024 fixed on `26`).
- **#2801** — global removal "preserve[s] project skills"; **#2671** collapses symlinked skill paths to one location;
  **#2776** fetches remote skills "at their locked commit under `--frozen-lockfile`"; **#2822** times out skill file
  downloads "that never answer"; **#2821** shortens `HOME` only "on whole path segments" (the substring-vs-path rule
  `gaia` #8971 hit with `tasklist` on `25`); **#2768** preserves duplicate validation when renaming; **#2846**
  recognises "a versioned Claude Code `AI_AGENT`".
- **#2787** is the feature we do by hand: "`skills check -p` tells me a skill changed, but I still have to find the
  revisions to review it" — it now prints a GitHub **compare link** using the locked commit and the fetched commit.

**Does it apply here?** Two of these are ours in slow motion. (a) Our vendor packs are pinned by a sha written in
prose; the update *check* is manual, and a compare link is the one-line version of it (`26` §6, `06b`'s 210-commit
correction came from exactly that link). (b) `#2804`'s `lstat`-through-a-parent-link is the same trap as our
`plan-claims` registry, which resolves a task's files by path string (§10).
**Files**: `SOURCES.md` (the `vercel-labs/skills` row: a `check` that prints a compare link per pack).
**Instrument**: for each of the three pins, `gh api repos/<repo>/compare/<pin>...<head>` and print the count —
three calls, minutes.
**Cost**: minutes to run; ~30 minutes as a `tools/pin-check.ps1`.

## 7. Two writers, one repo: three harnesses closed the same hole the same day

- **`EveryInc/compound-engineering-plugin` #2101** (merged `2026-11-26T19:26:31Z`) — "commit from stdin so parallel
  sessions stop committing each other's messages". The message file was shared; now `git commit -F -` with a quoted
  heredoc in bash and a single-quoted here-string under PowerShell, in five skill files, pinned by a contract test
  that "in every skill's fenced code, each `git commit` must read its message from stdin through one of the two
  blocks". Cost measured: a one-file commit through a message file took "one more tool call, one or two more turns
  and about **7% more cost**" (Sonnet, medium, 3 runs against 9). The same PR admits the trade: the four reference
  files grow **1,267 bytes** together, about 300 tokens, each loaded only on its own path.
  This is `AGENTS.md`'s two-writers rule as a **code-level invariant with a test**, not as a paragraph.
- **#2102** (`19:53:37Z`) — a PR disclosure names "the tool and never a model": provenance in the artefact, which is
  `25`'s `Labels by:` problem applied to PR bodies.
- **`no-mistakes` #1823** (merged `2026-11-26T18:23:59Z`) — `--recover --keep-local` for a "verified terminal head
  still available in the gate without a recovery pin", guarded by "a clean recorded local head, compatible recovery
  refs, and no independent gate head", with inspection still read-only and the pipeline commits preserved. Eleven live
  scenarios driven against the product.

**Does it apply here?** #2101 is the cheapest transferable item of the day for us: our `AGENTS.md` states the
two-writers rule and nothing in the repo checks it, while a 20-line contract test can require that every `git commit`
in a skill's fenced code reads its message from stdin. Our own session just produced a near miss of the bug: the
driver's `wip:` commit uses `add -A`, which is the rule the file forbids by hand (`run-plan.ps1:1251`).
**Files**: `tools/check-skills-spec.py` or a new `tools/check-commit-route.py`; `SOURCES.md` (CE row).
**Instrument**: grep the vendored skills' fenced blocks for `git commit -m` — count today, fail on any.
**Cost**: ~40 minutes.

## 8. `inspect_ai` #6785: the resume trusted the snapshot's mode bits

`#6785` (merged `2026-11-27T12:21:43Z`, no release; latest is still 0.3.292 from 2026-11-23) is the only commit in the
window, and it is a trust-boundary fix in the resume path. `restore_repo()` "treats that repository as untrusted and
checks each listed node's type, path and size before restoring, but not its mode. `restic restore` then recreates every
file with the mode, group and extended attributes the snapshot recorded, including setuid, setgid and sticky bits".

The exposure, in their words: the repository "comes from the resume source, which someone other than the user running
the eval may be able to write, for example a shared log directory or a bucket. A snapshot can record a setuid
executable. Because the eval user's process performs the restore, the restored file is owned by the eval user, so
another local user who can reach it can run it with the eval user's identity."

The fix restores into a `0700` scratch directory with `--exclude-xattr '*'`, forces directories to `0700` and files to
`0600`, refuses any file that still carries a setuid/setgid/sticky bit, and refuses a listing that records a
non-permission mode bit or lists a path twice — all before the tree is moved up by rename. Validated against real
restic 0.18.1: a snapshot holding 4755/2755/sticky files is refused on main-with-the-fix and restored on main. The
limits are listed rather than implied: a second account that can write `context/` can still redirect the reset, SMB
shares with fixed modes, running as root, Windows security descriptors, and paths within 18 bytes of the limit. Suite:
**27,512 passed**.

**Does it apply here?** It is the fourth surface this week where a **mode or a classification** outranked the content
being judged — `26`'s five checks reading spelling, and today's safety-stop rule. For us the direct analogue is the
resume evidence: `no-mistakes` #1783 (read in `14` §7) re-reads the remote head at proof **and** at launch; our driver
still trusts the branch it left behind, and its own comment records five tasks that died at 15 minutes with the work
finished and no number recorded (§10).
**Files**: `SOURCES.md` (the `inspect_ai` row: resume is a trust boundary, not a convenience).
**Instrument**: none; the record is minutes.

## 9. People

Two rows read, one moved.

**Gergely Orosz**, "How Anthropic builds software in 2026 with Katelyn Lesse" (**published `2026-11-25T17:31:32Z**,
read late today; free page carries the 12 takeaways and the transcript pointer, transcript itself at the top of the
page). The row's question is what teams are actually paying for in harness terms, and this episode answers it with a
frontier lab's own arrangement, dated to the interview:

- **A review classifier runs on every PR** and decides three things: "Does it need a human review?", "How many human
  reviews does it need?" (risk-scored, plus additional rules), and "Which team needs to do a review?". For
  "mechanical and low risk changes like an SDK version bump or using a newer model, Claude can decide there's no human
  review needed. This is also the case for fixing flaky tests, in which case, another Claude does the review, then
  merges and deploys it." That is `19` §9's "review-exempt list with strikes" shipped as a classifier — and a direct
  answer to the question our `no-mistakes` row keeps asking, because the exemption class is named.
- **Verification is a differential harness, not reading.** The Rust rewrite was done "without Rust experts on the team
  or strict code reviews", using "the existing Python API being a perfect test harness": the new service shadowed the
  old and "iterated until all responses were identical". Katelyn's line for it: *"As long as you can really boil
  something down to make it verifiable in some way, then you don't have to look at every single line of Rust code
  that's getting written."* They estimate engineers "looked closely at only ~20% of the code generated".
- **An agent is paged before a human** for API oncall: months of shadowing, then "let this agent categorize an
  incoming alert first"; the goal is agent-handled incidents, "but they're not there yet".
- **The metrics that survived** are impact, not speed: promotions no longer use "time to complete a project" because
  "a year-long project can now be done in days or weeks", and they "fall back on evaluating the impact of projects; for
  example, how much CPU usage was saved, how much was latency reduced by, or how many incidents were avoided".
- And the counterweight: **planning did not shrink** — "planning time has not changed much from 'pre-AI'. The average
  engineer actually spends more time coordinating than on implementation".

Finding for us: the second and third items are instruments we lack (a differential harness; an alert-triage gate), and
the first is a **named exemption class** — the shape our gate needs if it is ever to skip an arm without silently
passing (§10, `15`'s twelfth day). **Files**: `SOURCES.md` (Orosz row), `HARNESS-NEWS-<date>.md` template (an exemption
names its class).

**Simon Willison**, checked, **no movement on the row's question**: newest entry is a quote post
(`2026-11-26T15:09:31Z`) which predates this window, and the last two tools in the feed are `sqlite3_rsync`
(`2026-11-26T06:08:25Z`) and a Photoshop/NYT link (`05:08:46Z`) — nothing that is a test or a trick to make a failure
visible. **Lenny Rachitsky** also checked, no movement: the archive's newest post is
`2026-11-17T18:02:02Z` (a tools promo), so `26` §7's Claire Vo bench remains the last readable item.

## 10. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | The gate must fail on absence and count its arms (`19` §5's twelfth day; `#623`/`#9024`'s silent-skip class) | `tools/protocol-check.ps1` | `-Repo <empty dir>` must exit non-zero; it exits **0** today | ~1 h |
| 2 | A verdict prints the alternative reading of the classification it leans on (`#619`: 14 of 29 calls) | `HARNESS-NEWS-<date>.md` template, `SOURCES.md` | every "behind / within N / cut" row carries the counted alternative | minutes |
| 3 | An exposure count is read two ways, so a parser's 0 is visible (`#464`: detector 0, trace 6 of 6) | the skill census script's reader, `SOURCES.md` | the marker count and the trace count printed side by side | ~1 h |
| 4 | The ledger records how a task ended and what it cost (`#624`, `#626`; `run-plan.ps1` `add -A` at `:1251`) | `C:/Users/kevin/iimage/scripts/run-plan.ps1`, `docs/PLAN.json` | rows with `cost`/`model`/`end class`: **0** of 110 today | ~1 h |
| 5 | A duplicate skill `name:` is reported, not silently shadowed (`26` §6, still absent) | `tools/check-skills-spec.py` | prints `names: 59 unique of 60`; prints nothing today | ~40 min |
| 6 | A commit route in a skill's fenced code is checked, not just stated (`#2101`) | `tools/check-skills-spec.py` or a new checker | `git commit -m` count in vendored skills, failing on any | ~40 min |
| 7 | The pin check prints a compare link per pack (`#2787`) | `tools/pin-check.ps1` (new), `SOURCES.md` | three `gh api .../compare/<pin>...<head>` lines with counts | ~30 min |

Items 5 and 6 are the same file and should land together. Item 4 is another repo and lands as a proposal, not an
edit. Nothing here needs a model call or a benchmark.

## 11. Checked and nothing moved

- `garrytan/gstack` — 9 commits from `16:00Z`, one of them (#4849, `16:01:53Z`) the last of `26`'s window;
  **v1.104.1.0** published `2026-11-27T07:07:14Z`. Besides §5: #4853 (diffs over the
  2,000,000-byte ceiling reviewed in up to 8 slices that share no file, coverage checked twice by sha256 and by
  re-running git at the reviewed commit, 19 tests; the ceiling had blocked review of the 2.27 MB results PR and of the
  two large deletion PRs) and #4858 (saved apt packages upgraded the runner's own libasound and left dpkg broken, exit
  100 in every later step — 7 Free Tests jobs red; `--auto-deconfigure` and a repair path).
- `amd/gaia` — **0 commits** in the window. Its newest release is rc11 (`2026-11-25T00:18:01Z`), read in `26` §5.
- `cursor/plugins` — **0 commits**: quiet for the first time since `25`.
- `EveryInc/compound-engineering-plugin` — 2 commits, both in §7; release still v3.38.3 (`2026-11-23T23:51:00Z`).
- `kunchenguid/no-mistakes` — 1 commit, in §7; release still v1.111.0 (`2026-11-05T14:34:33Z`), and `releases/latest`
  still answers v1.106.1 because v1.111.0 is marked pre-release (`25` §7).
- `addyosmani/agent-skills`, `anthropics/skills`, `obra/superpowers`, `mattpocock/skills`,
  `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
  `ai-evals-course/evals-skills`, `prime-radiant-inc/superpowers-evals`, `prime-radiant-inc/smevals` — **0 commits**
  each. `turn.finish.before` is still observation-only in the hooks protocol draft. `anthropics/skills` remains 6
  commits past our pin `683bc88e`.
- Feeds, no movement on their row's question: Fowler's newest is `2026-11-20` ("Fragments: November 20"); Ronacher's
  newest post is still "Abolish Lock Poisoning" (`2026-11-25`, read in `25`) although the feed's `updated` stamp moved
  to `2026-11-27T06:09:40Z`; Gilad's newest is `2026-11-17`; Cagan `2026-11-06`; Pragmatic Engineer's only in-window
  item is the `2026-11-25` episode read late in §9; Lenny's archive is unchanged (§9).
- `agentskills.io` + `skills-ref` — **not re-read today**: the page served no `dateModified` token and the
  `specification.md` fetch returned the documentation preamble only. Last read `2026-11-24`, unchanged (`description`
  max 1024, `compatibility` max 500, "under 500 lines", **0** `triggers`). Our three measured violations stand; two are
  accepted in the baseline. This row is "not checked", not "nothing moved".

## 12. Measured here this scan

- **Gate**: normal run unchanged — `ok` x4, `spec check: 61 checked, 2 error(s) all accepted, 3 warning(s)`, the
  known-bad fixture rejected, `protocol: all checks passed`, exit **0**. Against a throwaway empty directory in
  `%TEMP%` it printed `ok no notes/ directory in this repo`, `ok no spec checker in this repo`, `ok no dashboard in
  this repo` and `protocol: all checks passed`, exit **0** — `15`'s defect on its twelfth day. `Pass`-on-absence still
  at **`:27`, `:40`, `:96`** and the summary is a single `Write-Output` at **`:99`** with no arm count. There is no
  `--repeat` and no variance reading anywhere in the gate.
- **Wrapper** (`tools/daily-harness-scan.cmd`): the last two lines are still `endlocal & exit /b %RC%` then
  `rmdir /s /q "%LOCK%" 2>nul`, so the release **cannot execute**; the only release is the next run's one-day
  `forfiles` sweep (`26` §10). The log holds **596** lines and **0** occurrences of "another omp scan holds", i.e. the
  refusal path has still never fired on this machine.
- **Runtime**: `omp` **19.2.1**; no `~/.omp/agent/hooks`, no `~/.omp/agent/extensions` — the `session_stop` gate `20`
  §7 documented is available and unused, as is every entry route `19`-`22` measured.
- **Vendor tree**: **60** `SKILL.md`; descriptions **20,445** characters by PyYAML (max **1,068**,
  `anthropic-skills/skills/claude-api`), **8** over 500, **44 of 60** containing "use when", **0** `triggers:`, **0**
  `allowed-tools:`, one duplicate `name:` (`test-driven-development`, in two packs). Three pins still match their prose
  values (`agent-skills 1401c8b803`, `anthropic-skills 683bc88e56`, `superpowers 8ca22dba9a`); the vendor trees hold no
  `.git`, so "matching" is content identity, not `rev-parse` (`21`'s correction).
- **`AGENTS.md`** is **416 lines**, with **4** `skill://` occurrences naming **2** handles — the "described" entry
  route `#366` measured at 0 of 60 still describes our whole skill surface.
- **Driver moved twice since `26`**: `83bc7df` -> `f82aa37` ("the loop asks the claim guard and honours the
  declaration", 12/12 exit 0) -> **`9fcd795`** ("`-Test`: a repository that is not Rust can be driven"). What is there
  now: a **claim registry** at `<git-common-dir>/plan-claims/<task-id>.json` holding `{id, files, pid, started}`,
  with dropped claims announced by name, and a `plan-claim-fields.ps1` guard dot-sourced so the claim's guarantee can
  be tested without a model — the "two locks, not one" the repo's own playbook said was missing. What is still missing:
  the release lock is `New-Item -ItemType Directory` cleared by **age only** ("a lock older than two minutes is stale
  and is cleared", `:434`), with no owner, no boot id and no announcement — `gstack` #4712's fix (`23` §2) is still
  unbuilt here. The timeout path now records commits (`TIMEOUT: ... N commit(s) on the branch`, `:1258`), while the
  non-timeout failure path still returns `"session exited N"` (`:1264`) with no class and no commit count, and the
  `wip:` commit on the timeout path uses `git add -A` (`:1251`) — the rule `AGENTS.md` forbids by hand.
- **A driver bug measured in this repo today, in its own words** (`run-plan.ps1:120-123`): `powershell -File
  run-plan.ps1 -Test "python -m pytest -q"` handed the child three tokens and "`-Test 'python -c \"raise
  SystemExit(3)\"'` set `$Remote` to a piece of the command and the loop fetched from a remote that does not exist" —
  judged 2026-11-27. That is the same class as `gaia` #8554 (`20` §5) and of today's `#626` launch receipts: an
  argument that is a command *line* being parsed as a list.
- **Logs**: **114** `iimage/logs/plan-*.log`; **61** carry a `TIMEOUT:` line; **0** carry a `session exited` line, so
  every abnormal end in this store is still a timeout, and the commit count is present on the newer format only.
- **Ledger**: `docs/PLAN.json` **110** tasks, all `done`; **45** carry a `claimed` stamp and all 45 are done, so the
  stamp still cannot separate a live claim from a finished one (`25` §6, fourth day); **0** carry a cost, model, or
  harness field — the column `#619` ranks on.
- **Working tree**: one untracked `.empty-sGvS/`, left by an earlier scan's empty-repo test and not this scan's to
  commit or delete. This scan's own empty-repo test used `%TEMP%` and removed it, so the instrument no longer leaves
  evidence in the repo (§8 item 7 of `26`, now satisfied for new runs).
