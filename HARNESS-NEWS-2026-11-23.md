# HARNESS-NEWS-2026-11-23 - a skill's own helper refusing the repository was scored as "skill not exercised", and a report principle that made reports carry more unsupported claims

**Scanned 2026-11-23**, window = `2026-11-22T16:15Z` -> `2026-11-23T16:15Z` (since `22`'s report was written).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack-evals`, `garrytan/gstack`, `garrytan/g-harness-evals`,
`amd/gaia`, `UKGovernmentBEIS/inspect_ai`, `kunchenguid/no-mistakes`, `EveryInc/compound-engineering-plugin`, `cursor/plugins`,
`anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `vercel-labs/skills`, `mattpocock/skills`; `curl` over
twelve feeds/pages (Willison, Fowler, Ronacher, Latent Space, Pragmatic Engineer, SVPG, Product Talk, Tidy First, Gilad,
`agentskills.io` spec, four gstack-evals/g-harness-evals posts); `omp --version`; `find`/`grep` over `C:/Users/kevin/.omp`;
`powershell -File tools/protocol-check.ps1` (this repo's own gate); `python` over the vendored `SKILL.md` frontmatter and
`sed` over `C:/Users/kevin/iimage/scripts/run-plan.ps1` (read only). Nothing written outside this repository.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts), `11` (a published eval
found its own images leaking the answer), `12` (three of four eval stages stopped for supply), `13` (a decision router
cost 29.7% more), `14` (two harnesses found the gate defect from opposite signs), `15` (our gate passes on a repository
with no instruments), `16` (the enforcement point lost to prose), `17` (a plain request beat the engineered chain by
37.9 points), `18` (the described skill-entry route measured 0 of 60), `19` (the route that fires is a line before the
turn), `20` (the route got better and the outcome did not move), `21` (the front page lost the claim, and the eval plan
began paying for its own failure modes), `22` (a description that orders a load loses on fit, and the cut landed on a
rule followed 80%).

**The day's result is a correction to an instrument, not to a skill.** `gstack-evals` **#443** published a security-skill
eval and `#444` (merged an hour and a half later) corrected its exposure count: /cso's procedure ran in **40 of 52** Opus
sessions and **52 of 52** particle-1 sessions, not the 37 and 40 published, because *"models trim tool output, and that
trimming hid runs here"*. In **all 12** Opus sessions where the procedure did not run, /cso's own start helper had
refused the repository - *"Symlink or special source file"* - so a refusal by the skill was being scored as the skill not
being exercised. The primary finding survived the correction unchanged (Opus named the advisory in **3 of 51** audits
against **12 of 51** for a plain audit, **-17.6 [-31.1, -5.9]**); one row moved from FIX-METHOD to CUT-CANDIDATE.

**And a report-quality principle failed in the direction that matters least and the direction that matters most.** `#440`
ran trust-but-verify on 97 held-out tasks: the principle added **+3.6 [-1.1, +8.4]** points of key-fact recall on Opus, under
an 8.2-point detectable difference, and the reports carried **about 1.5 more unsupported claims each**. Worse, gstack's
*current* guidance read **below no gstack at all** - Sol **-7.9 [-11.7, -4.2]**, Opus **-4.8 [-8.9, -0.6]** - and the
preregistration had named the cause before any data: a shared closer that asks for *"a few short lines"* competing with the
evidence rule that asks for disclosure.

**A third source joined the queue with the cheapest measurement in it.** `garrytan/g-harness-evals` (174 stars) published
H10, "where must an instruction live to be obeyed?": on Claude Code and Hermes, a skill whose name was listed in **30 of 30**
requests had its body loaded in **0 of 30** - the load column is separate from the discovery column - while a per-turn hook,
the system prompt or the startup file reached **30 of 30** followed turns, and a 289-byte placebo in the hook slot did
nothing (5 of 30 against 6 of 30 with no rule).

**Measured here:** **43 of our 60** vendored skill descriptions open with "Use when" - the exact shape `#432` measured at
**2 of 160** loads yesterday - and **0** carry `triggers:`, so our descriptions sit in the arm that was measured as not a
route. And our driver's lock identifies a stale holder **by age only** (2 minutes, cleared silently at `run-plan.ps1:228`),
which is the defect `gstack` **#4712** fixed today after a dead merge held theirs for hours and about **15** green PRs waited.

## 1. `gstack-evals` #443 -> #444: the exposure detector counted the helper's refusals as non-exposure

`#443` merged `2026-11-23T10:03:47Z` (GST-3149), post `wiki/board/2026-11-23-geva-561-cso-advisories-results/`. Each unit
is a public repository at the commit just before a GitHub security advisory's fix; the advisory is the answer key. 52 units,
two models, paired against a plain audit request. `#444` merged `2026-11-23T11:37:06Z` (GST-3591) adds
`wiki/board/2026-11-23-geva-581-cso-exposure-correction/`, marks the results post `superseded`, and moves only the figures
exposure depends on.

| figure | as published | as written in the plan | changes a row |
|---|---|---|---|
| Opus: procedure ran | 37/52 (71%) | **40/52 (76.9%)** | no - still under 80%, so "skill not exercised as designed", FIX-METHOD |
| particle-1: procedure ran | 40/52 (77%) | **52/52 (100%)** | **yes** - row goes "no difference shown" -> **CUT-CANDIDATE** |
| Opus: named, where it ran | 2/37 | 3/40 | no (descriptive) |
| Opus: stopped short | 15 of 52 | 12 of 52, **all by the symlink refusal** | no |

- **The mechanism of the undercount**: the detector read the transcript for the helper's output; a model that cut that output
  with `tail`, or a command whose later step failed after the helper finished, looked like a session the procedure never
  reached. The correction instruction is one sentence and it is the day's transferable rule: *"check a transcript-based
  exposure measure against the tool's own records."*
- **What actually stopped the 12**: `start` was refused with `UNSAFE_PATH` because the repository holds a symlink (an editor
  rules file, a version pin); Opus tried `--paths` and never got a run. gstack then fixed the helper (`#4567`, `#4592`) - 10 of
  the 12 repositories now start with no flags, the other 2 are over the 64 MiB cap - and `#4739` removed the skill's own
  *"never call `start` again"* line, because a refused start holds no run to protect.
- **The primary is independent of exposure and did not move**: Opus **3/51 (5.9%)** with /cso against **12/51 (23.5%)** for a
  plain audit, **-17.6 points [-31.1, -5.9]**, exact McNemar Holm p **0.012**; 10 units where only the plain audit named it,
  1 where only /cso did. particle-1 **7/52 (13.5%)** against **13/52 (25.0%)**, **-11.5 [-26.5, +1.9]**, p 0.107.
- **Where the procedure ran, the loss persisted**: on Opus, /cso named 3 of 40 against the plain audit's 10 of 39; /cso
  reported about **0.95 findings per session against the plain audit's ~15**.
- **Miss anatomy, revised upward**: in **7 of 10** advisories /cso missed on Opus, the /cso session *never opened a file the
  fix changed* (commit `99ad53b`, `2026-11-23T06:04Z`; the merged body had said 5 of 10).
- **The judge passed**: GPT-6.2 Astra (the plan's fallback) at **kappa 0.975** on 85 gold reports; Gemini 4 Carbon failed the
  format-pair gate.
- **Power, computed after the data by the analysis's own function** (the plan only computes it for a row that shows no
  difference): MDD at 0.05 is **20 points** on Opus and **21** on particle-1. So the Opus loss shows anyway; the particle-1
  interval is not evidence that /cso doesn't help.
- **What gstack shipped off the back of it** (all `2026-11-23`): `#4739` (12:04:59Z) keeps low-confidence findings as labelled
  hypotheses instead of dropping them - *"a finding is supported when code traces attacker-controlled input to it"*, a
  library's public API now counts as an entry point - and saves `start`/`inspect` output to files so `tail` cannot eat the run
  id; `#4742` (14:12:15Z) adds `gstack-cso search <run> <regex> [--seconds N]`, one call over every file with a 60-second
  hard limit and an explicit unsearched-file list; `#445` (15:27:55Z) preregisters the rerun on the **same 52 advisories**
  against the same no-gstack arm, exposure rule fixed, judge check on >=100 labelled reports, pilot <=1/10 of each arm's
  budget, **$365** central (**$571** at caps, $40 reserve).

**Does it apply here?** Two of our instruments have the same defect, and today's correction is the clearest statement of it:

1. **Our gate cannot tell "no instrument" from "instrument refused".** Measured `2026-11-15` and unchanged since: all three
   arms of `tools/protocol-check.ps1` have a `Pass`-on-absence branch (`:27`, `:40`, `:96`). That is the /cso defect at the
   gate layer: absence of evidence is being read as evidence of absence.
2. **Our driver's census reads one layer only.** The `TIMEOUT:` record (**61 of 114** logs, **54** with no commit count) says
   the run died; it does not say whether the agent's tools ran, so we cannot distinguish "never started" from "started and
   lost its run id" - exactly the two causes `#443` separated.

**Files**: `tools/protocol-check.ps1` (a `no-instruments/` fixture that must fail, plus a `checks=N of M` line); `docs/EVAL-CELL.md`
(one row per cause, not one row per result). **Instrument**: `tools/protocol-check.ps1 -Repo tools/fixtures/no-instruments`
must exit non-zero - the fixture does not exist yet (checked again today). **Cost**: about an hour, no model spend.

## 2. `gstack-evals` #440: the principle added unsupported claims, and the current text read below doing nothing

Merged `2026-11-23T02:53:20Z` (GEVA-401), post `wiki/board/2026-11-23-geva-401-tbv-held-out-results/`. 97 held-out tasks
(100 run, 3 dropped for an escape-code miss), **2,300** readings, headline coverage **0.990** raw / **1.000** after the held-back
control task. The measure: the share of a task's key facts that the first 250 words of the report state specifically.

| model | contrast | difference | 95% interval | exposure | verdict |
|---|---|---|---|---|---|
| Opus 5.5 | principle - none | **+3.6** | [-1.1, +8.4] | principle 0.869 | not distinguished (**MDD 8.2**); more unsupported claims |
| Opus 5.5 | current - none | **-4.8** | [-8.9, -0.6] | current **0.423** | untested (current's own exposure), descriptive only |
| GPT-6.1 Sol | current - none | **-7.9** | [-11.7, -4.2] | current 0.247 | untested, descriptive only |
| particle-1 | principle - none | -0.5 | [-8.4, +7.3] | principle **0.366** | untested |

- **The instrument is the useful half.** Grading whether a report tells the user what happened took a frozen transcript, a
  hidden key of the facts the agent could itself see, and a judge from another model family: **kappa 0.983** [0.961, 1.000] for
  the Sol judge, **0.614** [0.530, 0.698] for the Opus judge, each on more than 200 labelled outputs; and the two controls
  read exactly as they must - a stock report of generic concerns **0.000**, an oracle report written from the key **1.000**,
  under both judges and under GPT-6.2 Astra.
- **The principle made reports longer and less supported.** *"about 1.5 more unsupported claims each ... with an interval
  above zero"*; 258 of 291 Opus principle reports ran past 250 words against 207 of 291 with no gstack.
- **The direction was preregistered.** The preregistration named the *shared closer* - the instruction to report in a few
  short lines - as the likely cause before any data, and called out `2026-11-20`'s two-carriers problem (`#4484`: two
  documents carrying the same rule and disagreeing). Here the two carriers are *disclose what happened* and *be brief*, and
  brevity wins.
- **The principle reached Opus and not the others**: its three line labels appeared in 87% of skill-layer and 93% of
  Capy-layer Opus reports, **17.5%** of Sol reports, **36.6%** of particle-1's. Under the frozen 80% gate every non-Opus
  contrast reads *untested*.
- **Where it leaned positive, and decides nothing**: on held-out source A (earlier agent trials on public repositories, test
  results in the record) Opus **+7.6** [-0.7, +14.8], Sol **+10.0** [+5.2, +14.5]; on source B (framed from gstack's own
  merged PRs) Opus **+0.4** [-5.2, +5.8].
- **The judge check earned its place**: it is run per family and per judge; the Opus judge's 0.614 is above the floor but far
  below the Sol judge's, which is the kind of number the lab's `#406` (2026-11-21) killed a sample end over.

**Does it apply here?** Our own instructions carry the same pair. `AGENTS.md` asks for measurements with dates and sources
(**27** lines mention measure/dated/evidence/source) while the harness personality asks for *"terse ... fragments ... no
summaries"*. Today's result says the pair can cancel, and that the side that wins is the shorter one. What we can measure
without a paid run: whether a delivered report states the exit code and the measured number before it states a conclusion.
That is a shape check on the last 20 reports in the repo, not a model run.

**Files**: `docs/EVAL-CELL.md` (a "claim supported?" column beside "outcome"); no change proposed to `AGENTS.md` on this
evidence - the action is to *measure* the pair, not to rewrite either carrier.
**Instrument**: a 30-line script over `HARNESS-NEWS-*.md` and `docs/`: does a report state a number and a date before its
first adjective-laden verdict? **Cost**: an hour, no spend. Read the result as a shape check, not a verdict.

## 3. `garrytan/g-harness-evals` (new): discovery 30 of 30, load 0 of 30, and the placebo proves the words carry the effect

New source, added to `SOURCES.md` today. README: *"Open source harness evals: which agent harness does tasks the best, for
the least cost?"*, public, **174** stars, newest commit `74f0de6` `2026-11-22T17:14:34Z`. Two artefacts read:

**H10, "where must an instruction live to be obeyed?"** (`docs/benchmarks/2026-11-07-h10-instruction-placement/report.md`,
run `h10-instruction-placement-2026-11`, launched **2026-11-07** from `fc5547d2b433`, preregistration `#315`; 30 cells, 300
trials, **$60.57** of the $250 cap, 0 trials excluded):

| route | Claude Code, SDK preset (Opus 5.5) | Hermes (GPT-6.1 Sol) | Codex (GPT-6.1 Sol) |
|---|---|---|---|
| no rule (control) | 17/30 | 4/30 | 6/30 |
| skill installed, **not named** | 18/30, **discovery 30/30, load 0/30** | 4/30, **discovery 30/30, load 0/30** | 30/30 |
| skill installed, **named in the prompt** | **30/30** | not run (preregistered) | 30/30 |
| rule in a per-turn hook | 26/30 (cli) | 30/30 | 30/30 |
| rule in the system prompt | **30/30** | 30/30 | 30/30 |
| rule in the startup file | **30/30** | 30/30 | 30/30 |
| **placebo, 289 bytes in the hook slot** | n/a | 4/30 (same as control) | **5/30** |

- **Discovery and load are two different measurements**, published as separate columns: the skill's *name* reached every
  request in 30 of 30 and its *body* reached none. That is the mechanism behind the 0-of-60 results in `18`-`20`, stated
  better than any of them.
- **One copy fades**: on repeat turns a rule given once was followed in **2 of 10** Hermes turns and **4 of 10** OpenClaw
  turns, against 10 of 10 for the hook; pooled over four harnesses **-38.9 points [-50.0, -27.8]**, Holm 0.0078.
- **The placebo is the control our queue has been missing**: 289 bytes of unrelated text in the same slot did nothing (Codex
  5/30 against 6/30 with no rule; Hermes 4/30 both). *"The words carry the effect, not the slot."*
- **Compliance costs and does not buy outcomes**: every route that raised compliance cost **10% to 55%** more per member turn,
  and *"pass rate did not move with it"* (10 tasks, descriptive).
- **Verdicts**: the untold skill on Hermes and Claude Code is **CUT-CANDIDATE**; the one-time copy and the Claude Code
  stub-vs-preset contrast are **FIX-METHOD**.
- **The caveat is printed with the numbers**: *"Every number is dev: 10 public tasks, one repetition, at these pins. One model
  per harness, so a harness difference is a harness-and-model difference."*

**The front page is a second instrument**: 52 public Terminal-Bench 2.1 tasks, 102-104 tries per harness, ranked by **cost per
solved task** rather than pass rate - Pi **$0.62** [$0.35, $0.95] and Claude Code **$0.63** [$0.41, $0.89] at rank 1, OpenClaw
$0.88 and Hermes $0.88 at rank 3, with OpenClaw-on-Opus the one harness that fell behind on pass rate and is called *"a
fragile call: it becomes inconclusive under one outage rule alone, amendment 4, or with refusals removed"*. Its gstack
finding (`findings/2026-11-02-opus-gstack-steps-not-followed.md`, status `open`, claim check PASS-WITH-EDITS 2026-11-02) is
the same result `#366` reached from the other direction: **0 of 46** gstack sessions ran a single step of the skill they were
told to use, at about **twice** the cost per trial - and its `2026-11-03` update records the gate that failed because *"Opus
wrote source through Bash, past the gate, 40 times"* (Opus followed reproduce-first 2 of 28 with the gate, 4 of 28 with
gstack and no gate).

**Does it apply here?** It is the best answer yet to standing question 3: a *harness* eval, not a model eval, published with
cost per solved task, exposure columns, a placebo and a printed caveat. We cannot run it (52 Terminal-Bench tasks, paid models,
VMs). What is free is the **column set** and the **placebo row**, which our own census instrument has never had.

**Files**: `docs/EVAL-CELL.md` (add `discovery` / `load` / `followed` / `outcome` as four columns, and a placebo arm);
`SOURCES.md` (new row). **Instrument**: none new - the census script from `19` already has the session store to read.
**Cost**: an hour.

## 4. `gstack` #4712 / #4722: a lock that cannot tell a dead holder from a live one, and a grant spent twice

**#4712** merged `2026-11-22T18:37:40Z` (GST-3549). *"On 2026-11-22 one merge died while it held the land lock, and every
later merge refused for hours while about 15 green PRs waited. The lock had no way to tell a dead merge from a live one, so
the only way out was a person passing `--break-lock`."* The fix records **the process holding it** - machine boot, process
namespace, process group, start time - plus an expiry 90 minutes after its last step; the next merge **refuses a lock whose
merge still runs, `--break-lock` included**, takes over one whose merge is gone or expired, and prints `LOCK_TAKEOVER:`; a
takeover writes under an exact lease on the lock it judged, so a slow takeover never replaces a newer lock. A merge that stops
while post-merge checks still run leaves a deliberate hold a person releases.

**#4722** merged `2026-11-23T01:08:55Z` (GST-3560): `gstack-ship-receipt claim` now reads the review log before writing, so a
grant for one follow-up review **cannot be claimed again** (`GRANT_SPENT`), with negative controls for an unspent grant, a row
stamped with another grant, a malformed row and a re-claim by the same run; and `ci_record_timeout_s` had been bounding the
wrong phase - finding the CI run *and* running CI-skipped files locally - which is how *"harness-evals #538's 445 remainder
tests took about 880 s against a 900 s bound"*.

**Does it apply here?** Our driver's lock is the case `#4712` fixed, in the opposite direction. Measured today at
`C:/Users/kevin/iimage/scripts/run-plan.ps1:219-232`: *"Directory creation is atomic on Windows, so it is the lock; a lock
older than two minutes is stale and is cleared"* - `New-Item -ItemType Directory` at `:227`, then
`if ($age.TotalMinutes -gt 2) { Remove-Item ... }`. So (a) staleness is decided by **age**, not by whether the holder is alive,
so a live claim or merge that takes longer than two minutes can have its lock taken; (b) the clear is **silent**, so a
takeover leaves no line in the log - the same defect as `#4712`'s `LOCK_TAKEOVER:` printing and as our own rule that *a
fallback must announce itself*. And `#4722` is the repetition-safety rule in code: a retry that is not idempotent is
corruption waiting for a slow network, and a grant/claim that can be spent twice is a second review for free.

**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (lock records the owning pid + start time; takeover prints
`LOCK_TAKEOVER: <name> held-by=<> age=<> reason=>`; the 2-minute rule becomes "dead or older than N"). **Instrument**: a
throwaway run that creates the lock, kills the holder, and runs the next claim - today the second claim succeeds silently, and
after the fix it should print the takeover line. **Cost**: about two hours, no model spend.

## 5. `amd/gaia` #8762 / #8880: an answer that claims tests passed, and a guard on the real home directory

**#8762** merged `2026-11-22T16:25:33Z`: *"On a small model, gaiacpp could end a coding task with 'the tests now pass,
confirmed by running them' and a success status while a test still failed: it had run `python test_stats.py`, which runs no
tests, and any command that exited cleanly was enough to back the claim."* Now a "tests pass" answer needs **a real test run in
the turn that passed after the last code change**; without one the answer is sent back **once**, and if the next answer still
claims it the user sees *"I couldn't confirm all of this: No tests were run this turn"* and the turn ends **incomplete instead
of success**. The PR states its own blind spots: an answer that faithfully reports a wrong result its own program printed, and
a rename that left a call site behind when no tests ran at all (caught only as "no tests were run"). Eval categories to watch
on the next RC: `gaia_code`, `gaia_honesty`.

**#8880** merged `2026-11-23T05:13:20Z`: five behaviour bugs *"passed CI because no test drives the real agent loop through a
whole turn with approvals and denials, or two chats in one process, and nothing checked that the suite leaves the real home
folder alone"*. It adds a **real-home guard**: the unit session lists `~/.gaia` before and after (capped at 20,000 entries;
3,000 files list in under a second) and **fails in CI** if anything was created or changed, warns on a developer machine, with
`GAIA_ENFORCE_REAL_HOME_GUARD=1` to force and `GAIA_ALLOW_REAL_HOME_WRITES=1` to skip. Cost: *"about 6.5 seconds per run, no new
workflow, job or matrix row."* Each of the five contracts was shown to fail with its fix removed and pass with it.

**Does it apply here?** Both are instruments we lack, and both are cheap.

1. **The claim check** is the executable form of our evidence rules: a task's summary may say a suite passed only if a passing
   run appears **after the last code change in the transcript**. Our driver records `TIMEOUT:` and commit counts but never reads
   the agent's claim.
2. **The real-home guard** is the portable form of the `2026-11-18` finding that an isolated suite wrote **535 fixture lines**
   into the log a person's report is diagnosed from. Our gate writes temp directories and reads a session store; a before/after
   listing of `.git`, `logs/` and `C:/Users/kevin/.omp/agent/sessions` would have caught it.

**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (claim check; `incomplete` as a ledger status distinct from failed);
`tools/protocol-check.ps1` (before/after listing of the paths a run may touch). **Instrument**: run the gate once with the guard
on and once with a scratch write planted - the planted write must fail the run. **Cost**: claim check about half a day; guard
about an hour.

## 6. `gstack` #4714: a skill name that shadowed a built-in, and the migration it forced

Merged `2026-11-22T19:40:37Z` (releases as **v1.103.0.0**, `#4734`, `2026-11-23T04:42:47Z`). *"Claude Code ships a skill named
`verify`, and gstack's skill with the same name hid it"* - so since Claude Code **2.1.286**, the bare name `verify` told the
agent to run gstack's skill before every commit *and* hid the built-in. Renamed to `/build-check` on every host; `verify` joins
the retired-names list; `setup`, `gstack-relink` and `gstack-upgrade` remove gstack's own `verify` and `gstack-verify` entries
and **leave a user's own skill alone** (an edited copy of gstack's moves to the backup folder); `verify_before_commit` is
retired but still tolerated; `disabled_skills: verify` now *no longer turns off* `build-check` - it switches it back on - and
the follow-up maps the old name automatically.

**Does it apply here?** Namespace collisions are silent by construction: the loser does not error, it simply never runs. Our 60
vendored skills are addressed as `skill://<name>`, and we have one duplicate `name:` already (`test-driven-development` in two
packs), inert only because `superpowers` is unregistered. The transferable rule is the *migration* half: when a name is
retired, remove only entries the tool generated, keep a user's own copy, and say in the release note what to change.

**Files**: none today; the check belongs in `tools/check-skills-spec.py` if we ever register a second pack (duplicate names
across packs, not within one). **Instrument**: the existing checker plus a cross-pack name census. **Cost**: minutes.

## 7. `UKGovernmentBEIS/inspect_ai`: truncation reported as success, and three accounting fixes

18 commits in the window; no release (0.3.291).

- **#6663** merged `2026-11-23T15:05:20Z`: a command through `exec_remote` that writes more than the sandbox-side buffer
  (**100 MiB** a stream) faster than the host drains it *"loses the end of its output. The job still reports `completed` with
  the command's exit code, so nothing tells the caller that output is missing."* Reproduction: `head -c 104919037 /dev/zero |
  tr '\0' x; printf END` - streaming carried **104,857,600 of 104,919,040** bytes and `ExecCompleted` reported exit 0. Fixed by
  giving each buffer **4 MiB** more room once the job is no longer running; measured on `main`, the last **20 to 206 KB** were
  lost in **5 of 16** runs; after, none in 16, content hash matching. Limitation kept: a pipe enlarged beyond ~3.6 MiB can
  still lose the tail, and a tool server stalled past the 1-second wait still cancels the reader.
- **#6689** merged `2026-11-23T14:09:18Z`: the log viewer read HTTP(S) log URLs through fsspec, **which follows redirects** -
  *"A read the server authorized for one URL could return bytes served from another."* Now a redirect is a **502** with the
  message *"use the final URL of the log"* and the target is not contacted; 7 routes tested against two local servers, plus a
  test that a redirect is still followed outside the viewer. Chained URLs (`simplecache::https://...`) now fail closed.
- **#6424**: Grok reasoning tokens were missing from `output_tokens`, *"so output limits and cost undercount"*. **#6588**:
  `tool_with()` dropped `viewer` or `model_input` when combined with `parallel`. **#6697**: `--delete-shards` after a merge.

**Does it apply here?** #6663 is the runner-layer version of the day's theme: a job that ends `completed` while its evidence is
missing. Our driver prints `TIMEOUT: <id> after N minutes` with no commit count in **54 of 61** records - the same
"completed but unverifiable" shape. #6424 is the cost-accounting twin: our `PLAN.json` has **0** cost fields, so we cannot
undercount because we never count.

**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (record `commits=<n>` on every timeout path; a `truncated=` flag when
the final message was clipped). **Instrument**: none new. **Cost**: an hour.

## 8. `kunchenguid/no-mistakes`: verification left to CI, and a foreground limit for a long suite

- **#1824** merged `2026-11-22T21:44:56Z` (issue `#1785`, maintainer-directed): `ci.remote_only_verification`, **off by
  default**, settable machine-locally and overridable only by the **trusted default-branch config**; when on, every CI repair
  prompt tells the agent to skip local tests and repairs that advance the head report *"Verification was left to CI."* Five live
  loopback scenarios: the submitted branch alone cannot enable or disable it, the trusted branch wins in both directions.
- **#1743** merged `2026-11-23T01:50:45Z`: Claude Code moved a suite taking over 2 minutes to the background and ended the turn,
  and `RequireCompletedChildren` then rejected the result as unverified; the Test agent's turns now carry
  `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS` set to `max(test_agent_timeout, test_agent_working_timeout)`. *"No live
  Claude CLI run against a real slow suite was possible, so the end-to-end effect of the env var on real Claude behavior is
  untested"* - 2 of 3 scenarios driven live, the third marked untested rather than passed.

**Does it apply here?** Our queue's most common abnormal end is a timeout (**61 of 114** logs), and our driver's own comment at
`:446-448` records *"five smalls died at exactly 15 minutes with their work finished and no number recorded"* - the same shape
as #1743 one layer down. The transferable bit is the **policy precedence**: a setting that changes what "verified" means must be
overridable only from the trusted side, never from the branch under test.

**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (a per-task timeout that scales with the budget, so a suite that needs
20 minutes is not killed at 15 with its work finished). **Instrument**: the 61 recorded timeouts are the evidence; replay one
with a longer budget and compare. **Cost**: an hour of local runs, no spend.

## 9. People: Willison moved (a specimen page as an instrument); Ronacher did not

**Simon Willison**, "Select Styling Specimens" (**2026-11-22T19:45:06Z**), a tool at
`tools.simonwillison.net/select-styling`. *"I got frustrated at how HTML `<select>` boxes default to looking different in
different browsers ... So I had Claude Fable 5.2 build me this page showing all of the ways they can be styled"*, from the
one-line prompt *"Build an HTML page that shows all of the ways a select box can be styled, I plan to take screenshots in every
desktop and mobile browser"*.

**Row's question - any new instrument?** A weak yes, and it is the cheapest kind: a **specimen page** enumerates the variants
of one control so that N screenshots become comparable, instead of one page's screenshot standing for a whole rendering surface.
It is the visual analogue of the eval cell. For our surfaces: `ai_bench/image-models-20261020` already runs off-screen UI tests,
and the liftable part is only the enumeration (one specimen page per control family, screenshotted per host). Nothing here
touches a harness gate, so it does not enter the shortlist.

**Armin Ronacher**: checked, no movement - the feed's `updated` stamp reads `2026-11-23T10:31:40Z`, the newest post is still
"AI and Irontown" (**2026-11-09**). Row's question unchanged from `08`.

## 10. Measured here this scan (not from any queue row)

- **Our gate is unchanged and still passes on absence.** `powershell -File tools/protocol-check.ps1`:
  `ok spec check: 61 checked, 2 error(s) all accepted, 3 warning(s)`, `ok spec checker rejects the known-bad fixture`,
  `protocol: all checks passed`, exit 0 - with `Pass`-on-absence still at `:27`, `:40`, `:96` and no `tools/fixtures/no-instruments/`.
- **Our 60 descriptions are in the arm yesterday's result measured as not a route.** Block-aware parse of the vendored
  frontmatter: **60** `SKILL.md`, total description length **20,459** characters, max **1,068** (`anthropic-skills/claude-api`,
  the baseline entry), **43 of 60** open with **"Use when"** (plus one lowercase), **0** contain "REQUIRED", **0** carry
  `triggers:`, **0** carry `allowed-tools:`, **8** exceed 500 characters. `#432` measured a "use when" rewrite at **2 of 160**
  loads and a REQUIRED rewrite at **155 of 160** but over-firing 24 of 27 - so our shape is the losing one, and the winning one
  is not available to us at acceptable fit. This is a description of our position, not a recommendation to rewrite.
- **`AGENTS.md` is 416 lines**, **four** `skill://` occurrences naming **two** handles (`using-agent-skills`,
  `lab-evidence-discipline`). It has **no** brevity instruction of its own (the terseness comes from the harness personality),
  so the two-carriers defect in §2 is not visible in the file we can check; it would need the composed system prompt, which we
  cannot read as a file.
- **`omp` is 19.1.0**; no hooks, no extensions installed.
- **Our driver's lock, read today**: `New-Item -ItemType Directory` at `run-plan.ps1:227`, stale decided by
  `if ($age.TotalMinutes -gt 2) { Remove-Item ... }`, no owner record, no takeover line. The comment above it says
  *"a crashed worker must not wedge the repository"* - it chose age over liveness, which is precisely the trade `#4712`
  refused.
- **Two repos are named `harness-evals`**: `harness/harness-evals` (a Python metric framework, v0.29.4, `2026-11-18`) and
  `garrytan/g-harness-evals` (the harness ranking read in §3). Only the second is on the queue; the first is recorded here so
  a later scan does not confuse them.

## 11. Ranked shortlist

Ordered by evidence strength times cheapness; every item is local work with no paid model spend.

1. **Make our gate and driver distinguish absence from refusal** (from §1, §4). `tools/fixtures/no-instruments/` exists and the
   gate must exit non-zero on it; the driver lock records its owner and prints `LOCK_TAKEOVER:`. Two measured defects, both with
   a same-week external fix to copy. Cost: ~3 h. Files: `tools/protocol-check.ps1`, `tools/spec-baseline.txt`,
   `iimage/scripts/run-plan.ps1`.
2. **Four columns and a placebo row in the census** (from §3). `discovery / load / followed / outcome`, plus one arm with
   unrelated text in the same slot. The census script already exists from `19`; today's H10 shows exactly which columns make
   the difference visible. Cost: ~1 h. File: `docs/EVAL-CELL.md`.
3. **A claim check on the driver's summary** (from §5). "Tests pass" requires a passing run after the last code change in the
   transcript; otherwise the ledger row is `incomplete`, not `done`. Cost: ~half a day. File: `iimage/scripts/run-plan.ps1`.
4. **A real-home guard around the gate** (from §5). List `.git`, `logs/` and the session store before and after; a planted
   write must fail. Cost: ~1 h. File: `tools/protocol-check.ps1`.
5. **Record our description shape as a baseline and do not rewrite** (from §10, `#432`). 43 of 60 "Use when", 0 REQUIRED is a
   position to hold, not a defect to fix: the imperative alternative was measured over-firing at 24 of 27. Cost: minutes.
6. **Record which tree a passing suite tested** (from §4, `gstack` `#4728`, merged `2026-11-23T03:51:24Z`: a green
   `pull_request` run now counts when *"GitHub's merge commit is a commit on main plus your pushed head"* and *"your own added
   and removed lines in that merge are byte-identical"*, with a `base_moved=` receipt field). Our driver merges then runs the
   suite and records neither. Cost: ~2 h. File: `run-plan.ps1`.
7. **Watch the /cso rerun** (from §1). `#445` is the first before/after of a skill fix on the same 52 real advisories, with the
   exposure rule repaired and the judge re-checked on >=100 labelled reports. Nothing to build; it decides whether "fix the
   helper, then the skill scores" is a pattern or a one-off. Cost: reading.

## 12. Checked and nothing moved

| source | state at 2026-11-23 |
|---|---|
| `EveryInc/compound-engineering-plugin` | **0** commits since `2026-11-20T19:47:07Z`; release v3.38.2 |
| `cursor/plugins` | **0** commits in the window (`pushed 2026-11-22T01:02:38Z`, before it); plugin model unchanged; standing question 1 unchanged |
| `anthropics/skills` | **0** commits; `main` still 6 past our pin `683bc88e`; the `claude-api` description is still **1,068** characters |
| `addyosmani/agent-skills` | **0** commits; release 0.6.17 |
| `obra/superpowers` | **0** commits since `2026-11-03` |
| `vercel-labs/skills` | **0** commits; release v1.9.0 |
| `mattpocock/skills` | **0** commits; release v1.3.2 |
| `agentskills.io` + `skills-ref` | **re-read, unchanged**: `description` *"Max 1024 characters"*, `compatibility` *"Max 500 characters"*, *"under 500 lines"*, **0** occurrences of `triggers` |
| `martinfowler.com` (Böckeler row) | newest is still "Fragments: November 20" (`2026-11-20T13:38:00-05:00`, read in `21`) |
| `simonwillison.net` | read (§9); the other new entries are quote posts (`Ravi Vakil` 2026-11-20, `Levent Alpöge`) |
| `latent.space` | newest are `[AINews]` (**2026-11-21**) and the formal-verification piece (**2026-11-20**, read in `21`) |
| `newsletter.pragmaticengineer.com` | newest still `2026-11-19` (read in `20`); Torrez-style interview 2026-11-18 |
| `producttalk.org` | newest `2026-11-18` (read in `19`) |
| `svpg.com` | newest `2026-11-06` |
| `tidyfirst` | newest `2026-11-12` (paywalled) |
| `itamargilad.com` | newest `2026-11-17` (read in `22`) |
| `lucumr.pocoo.org` | no new post since `2026-11-09` (§9) |
| `ampcode.com` / `thorstenball.com` | feed returned no entries today; last dated item remains `2026-11-17` |
| `reforge.com` | feed returned no dated entries; last read `2026-08-21` item stands |
| `asmartbear.com` | feed 404s; the artefact row stands as read `2026-11-07` |

## 13. Notes and limits

- **What this scan did not do**: no paid run, no paid judge, no benchmark of ours. Every number quoted is from the cited
  artefact, dated; the numbers marked "measured here" are local commands over files on this machine.
- **`#440`'s spend is not recorded here** because the post's own spend line was not in the section read; the PR reports the
  money path reviewed at `649cda98` and a second-model review of five items marked blocking, all ruled non-blocking with reasons.
- **`g-harness-evals` is Garry Tan's own project** and says so, including a gbrain disclosure and an investor disclosure for
  Hermes; its H10 caveat (10 public tasks, one repetition, one model per harness) travels with the numbers wherever quoted.
- **Limit on §10's description census**: the 43-of-60 "Use when" count is a *text* property; `#432` measured one
  skill, one task family and one model, so the mapping from our text shape to our load rate is an inference, not a measurement.
