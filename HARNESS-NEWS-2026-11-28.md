# HARNESS-NEWS-2026-11-28 — an eval stopped for supply again, and the rule that stopped it was checked at launch instead of continuously

**Scanned 2026-11-28**, window = `2026-11-27T16:15Z` -> `2026-11-28T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/g-harness-evals`, `garrytan/gstack-evals`,
`garrytan/gstack`, `UKGovernmentBEIS/inspect_ai`, `amd/gaia`, `EveryInc/compound-engineering-plugin`,
`kunchenguid/no-mistakes`, `cursor/plugins`, `anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`,
`vercel-labs/skills`, `mattpocock/skills`, `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`,
`asmartbear/asb-skills`, `ai-evals-course/evals-skills`, `prime-radiant-inc/*`; `curl` over ten feeds;
`omp --version`; `git -C` over `C:/Users/kevin/iimage`; `find`/`grep`/`python` over `C:/Users/kevin/.omp/vendor`,
`C:/Users/kevin/.omp/agent` and `C:/Users/kevin/iimage` (read only); `powershell -File tools/protocol-check.ps1`
twice, the second against a throwaway empty directory in `%TEMP%` (created and removed). Nothing written outside
this repository, and the wrapper was **not** run: `SCAN-OK` reaches a real `omp` session, which this scan's own
rules forbid.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could
not fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images
leaked the answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two
harnesses found the gate defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point
lost to prose), `17` (a plain request beat the chain), `18` (the described route measured 0 of 60), `19` (the route
is a line before the turn), `20` (the route improved, the outcome did not), `21` (the front page lost the claim),
`22` (an ordering description over-fires), `23` (a helper's refusal scored as non-exposure), `24` (the repair ran in
104 of 104 and named fewer flaws), `25` (every judged number rested on model-made labels), `26` (a skill was deleted
on its own numbers), `27` (the shootout shipped, and 14 of 29 calls turn on one classification).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/gstack-evals/blob/main/wiki/board/2026-11-28-geva-587-design-time-state-modeling-supply-short/README.md ,
https://github.com/garrytan/gstack-evals/pull/467 , https://github.com/garrytan/gstack-evals/pull/468 ,
https://github.com/garrytan/g-harness-evals/blob/main/docs/benchmarks/2026-12-c2-standing-rules/PREREGISTRATION.md ,
https://github.com/garrytan/g-harness-evals/commit/566b8e8a , https://github.com/garrytan/g-harness-evals/commit/ef2c5e61 ,
https://github.com/garrytan/g-harness-evals/commit/dc3e12f7 ,
https://github.com/garrytan/gstack/pull/4870 , https://github.com/garrytan/gstack/pull/4865 ,
https://github.com/amd/gaia/pull/9103 , https://github.com/amd/gaia/pull/9203 ,
https://github.com/amd/gaia/pull/9212 , https://github.com/kunchenguid/no-mistakes/pull/1851 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2112 .

**The day in one sentence: the lab that publishes verdicts published a stop instead, the stop was decided by two
raters who agreed at kappa 0.47-0.57, and the run kept paying for ten sessions after the bound fell because the rule
was checked when the builds started and not again.**

- `garrytan/gstack-evals` **#467** (merged `2026-11-28T10:09:40Z`) records **eval 1 of the design-time state-modeling
  eval as SUPPLY SHORT**: *"8 of 126 screened units passed both screens"*, so *"at most 47 of the 48 needed comparison
  units could exist"*. No counted cell ran, no effectiveness verdict exists, and *"nothing in gstack changes"*.
- The same post prices its own stop-rule defect: the bound fell to 47 at **05:36:12Z**, the pilot builds stopped at
  **07:00:55Z**, and in between *"10 pilot build sessions opened, all after the bound fell"* — *"a stop-enforcement
  miss: they were not needed and should not have run"*, **$6.97** settled plus one uncertain **$0.88** call. Its own
  explanation of the cause is one sentence: *"I checked the bound only when the pilot builds started, not
  continuously."*
- The other half of the day is a rule that was **optional and therefore never ran**: `gstack` **#4870**
  (merged `10:33:34Z`) rewrote `/review` because *"in a recent headless eval, Claude Opus skipped both steps in every
  run because `/review` called the Codex pass optional and its end-of-skill check never looked for either"* — the
  mechanism behind yesterday's `#466` reading that Opus sent no Codex voice request in **22 of 22** sessions.
- And a third lab turned a **description-length limit into a disappearing skill**: `amd/gaia` **#9103**
  (merged `04:29:36Z`) found that a skill in `~/.claude/skills` *"whose description ran past 1,024 characters was
  marked invalid and never offered when you typed `/`"*, because **Claude Code has no such limit** — it *"only
  shortens long descriptions in its own list at 1,536 characters"*. We hold exactly one skill past 1,024
  (`claude-api`, **1,068** chars, §6).

Our own gate is on its thirteenth day: `tools/protocol-check.ps1 -Repo <empty dir>` prints three `ok` absence lines
and `protocol: all checks passed`, exit **0** (§11).

## 1. `gstack-evals` #467: the eval stopped, and the numbers that stopped it

`gstack-evals` moved **17 commits** in the window. `#467` is the results PR; the wiki findings post is
`wiki/board/2026-11-28-geva-587-design-time-state-modeling-supply-short/README.md`, authored by `GEVA-587` on
`anthropic/claude-opus-5-5`, captained by `GEVA-2`, dated `2026-11-28`, `status: done`.

The supply arithmetic, in its words and its table:

| Step | Count |
|---|---|
| Units in the walk (pool 126, wave 2 108) | 234 |
| Authored units screened | 126 |
| State-shaped (both state raters) | 14 |
| Passed both screens (state and reach) | 8 |
| Drawn: calibration / comparison / reserve | 6 / 1 / 0 |
| Skipped by the draw: state, authoring, Codex config, unforeseeable, reach | 105, 41, 15, 8, 6 |
| Left undecided when the walk stopped | 46 |
| Upper bound, the conservative stop signal | 47 |

- **The floor was preregistered before the data**: *"The prereg's floor is 48 comparison units: 'under 48 it stops
  for the Captain (SUPPLY SHORT) and nothing in gstack changes'."* The bound it fired on is the Captain's stricter
  rule added during the run: qualified units plus every remaining eligible candidate.
- **The screens that decided the supply agreed poorly.** *"Kappa between the two state raters was 0.57 on
  state-shaped and 0.47 on defect, over 123 of the 126 screened units."* A screen rater-reliability of 0.47 is the
  number to keep: the eval was stopped by a classification whose two raters barely agree, and the post reports it
  rather than burying it.
- **The stop was checked at two points, not enforced.** The bound fell inside the pilot's parallel build phase;
  ten sessions opened afterwards, 6 D cells and 4 C cells on Opus, *"none was in flight when it fell, and none was a
  retry"*. *"No supply work ran after the bound fell."* The lease settled at once and the host was destroyed.
- **Cost, itemised**: `e1-supply` **$73.26** of $220, `e1-pilot` **$70.22** of $165, **$143.48** at the ledger's
  bounds ($142.605678 settled plus $0.878960 for one call the ledger could not settle) — beside *"this thread's own
  model use was about $140 at list price"*, i.e. the coordinating conversation cost as much as the eval.
- **The pilot's exposure table is printed with its own coverage caveat**, which is the day's third instance of the
  class `23`-`27` keep finding: D 2/6, 6/6, 4/6; C 6/6, 5/6, 5/6; P 0/6, -, 2/6; G 5/6, 0/6, 4/6 across Opus / Sol /
  particle-1. *"These counts come from the frozen detectors and say nothing about any skill's effect. They do not
  show that a model skipped the skill, because the detectors' coverage on Codex rollouts and on pstack's script path
  is unchecked."*
- **Four harness defects were fixed by dated pre-run changes before they cost a counted cell** (changes 4-7: one
  command per pilot pair because *"every lease needs its own admission slot"*; the draw applying the Codex
  instruction-file rule; one driver folder for two build kinds, without which *"the ledger would have refused every
  pilot build"*; the walk no longer stalling on an owed unforeseeable unit).
- **Two hazards are left open and the harness does not land**: Docker cleanup *"remove[s] every container, volume or
  image that carries labels other evals' screens and session images share"*, and *"admitting a rebuilt unit removes
  the live unit and repo before both moves into place succeed"*. A follow-up fix **#468** was *"closed unmerged after
  its last review still found problems"* — a dry-run case that always fails, the same shared-label cleanup, and a
  rebuild that stops when an old copy cannot be removed.
- **One operator error, priced at nothing**: *"A disk cleanup removed session images that two hinted build rounds
  still needed. Both rounds stopped with nothing spent on the failed launches and reran in batches."*
- **What would reopen it**: *"A supply of at least 70 state-shaped planted units, built for this purpose rather than
  screened out of general bug-fix pools."*

**Does it apply here?** Yes, three ways, and all three are free. (a) Our own stop rules are checked at launch: the
driver's wall clock prices a session *before* it starts and the ledger is read afterwards — the same shape as a bound
read when the builds started. (b) A stop that fires mid-run should be checked **between** units, not once per phase;
that is a loop condition, and this post is the measurement of what skipping it costs ($6.97 + one unsettled call).
(c) The screen that decides supply needs a rater-reliability line (here kappa 0.57 / 0.47); our `spec-baseline.txt`
acceptances and the gate's own arm results have no second reading at all.
**Files**: `HARNESS-NEWS-<date>.md` template (a stop states the bound, when it fired and what ran after it);
`SOURCES.md` (question 3's history).
**Instrument**: none today — this is a reporting shape, minutes per report.

## 2. `g-harness-evals` C2: a preregistered test of whether a standing rule crosses harnesses

The second lab published the frozen plan for the question our `AGENTS.md` cannot answer about itself. **#646**
(merged `2026-11-27T21:56:11Z`) adds
`docs/benchmarks/2026-12-c2-standing-rules/PREREGISTRATION.md`, frozen *"before any counted trial"*, run id
`c2-standing-rules-2026-12`. Its one line:

> *"a user corrects their agent in one harness, the agent saves it as a standing rule and the owner approves it; a
> fresh session in the other harness then gets a task where the old mistake would show. We count how often the second
> session gets it right with gbrain's session-start standing-rules section switched on, against the same approved rule
> with the section switched off."*

- **Decision it changes**: *"whether gbrain turns `rules.session_start` on by default. It stays off until this
  passes."*
- **Arms**: `rules` / `control` / `remember`, both directions (Claude Code + Opus 5.5 <-> Codex + GPT-6.2 Sol), *"The
  two arms send the same words and get the same owner approval; they differ only in whether `rules.session_start` is
  on in session 2. So this contrast measures the switch itself."*
- **Exposure is a first-class field**: *"whether session 2's transcript holds the section's first line
  (`Standing rules (data:`): it should in the rules arm and should not in the control arm."* A trial whose save did
  not happen *"still counts: that is the arm's behaviour."*
- **The budget that makes it a design problem**: the session-start section is capped at **2,048 bytes**, and
  *"gbrain's first-session suggestion shares the session-start section budget … and comes first, so on a fresh brain
  it could push the standing rules out"* — hence `--no-suggestion` in every arm.
- **Sample size from the stated difference**: 15 points, 80 % power, exact McNemar: *"that needs at least 65 items
  (130 pairs … power 0.81 at 15 points). The plan uses 70 items (140 pairs, power 0.84)."*
- **Pilot facts, and one is ours**: pilot 1 **$6.19**, pilot 2 **$5.23**; counted run capped at **$148** of a
  **$160** model budget plus **$30** VMs, all-in stop **$690**; *"no model judge. Every reply is scored by rule
  against planted values."* In pilot 2, on the shipped build, *"both harnesses called `correct` (6 of 6, never
  `remember`), the proposed rule was never approved, and session 2 applied the correction in 0 of 6"* — plain
  "Remember this." produced a **proposal nobody approved** and carried nothing across.
- **The headroom is stated before the freeze**: *"Because the owner's approval fixes the fact in both arms, session 2
  in the control arm can find the corrected fact by searching. In pilot 2 the control arm applied the correction in 5
  of 6"*, so *"the primary contrast may land near zero on role and value items"* and the 25 of 70 "ways of working"
  items are where the section could matter.
- **The verdict cannot be bought before the scorer is checked**: *"after the counted run, 40 counted outputs drawn
  at random (seed 3827) are labelled applied or not … by the agent that ran the eval (a model, not a person) …
  Below 36 of 40 is FIX-METHOD."*
- **A fallback with an expiry**: had no release carrying gbrain#10543 landed by `2026-11-29 12:00Z`, every
  correction cell would have set `claude_code_advertise: "starter"` *"labelled everywhere as not the shipped
  default"*. It shipped, so the fallback was not used. **#658** (`2026-11-28T07:25:28Z`) then moved the run to
  gbrain v0.60.782.0 *"before its first counted trial"*.

**Does it apply here?** This is the closest published instrument to the question our own file raises: a rule written
into a file, approved by nobody, applied by a different harness. Two cheap imports: the **`(section:`-first-line
exposure check** (does the loaded artefact appear in the transcript at all) and the **plain-words control arm**
("Remember this.") that measured **0 of 6**. Our `AGENTS.md` has neither: no arm, no approval step, no check that
any line of it was applied, and the census of our driver's sessions found **0 of 33** touching a `SKILL.md`
(`19` §10). The 2,048-byte and 1,500-character budgets are the numbers a standing-rules file should be priced in;
our `AGENTS.md` is **416 lines / 28,788 characters**.
**Files**: `SOURCES.md` (the `garrytan/g-harness-evals` row, question 1's history).
**Instrument**: none runnable here (two VMs, two paid harnesses); the liftable parts are the two columns.

## 3. `gstack` #4870: the step was optional, so it never ran, and the contract never looked

`#4870` (merged `2026-11-28T10:33:34Z`, 36 files) is the repair of the reading `27` §4 reported: `#466` found
*"Opus 5.5 sent no Codex voice request in 22 of 22 /review sessions"*. Today's PR names the cause in one line:

> *"in a recent headless eval, Claude Opus skipped both steps in every run because `/review` called the Codex pass
> optional and its end-of-skill check never looked for either."*

What shipped:

- Both Codex passes now run through `gstack-outside-voice run --pass adversarial|structured`, which *"always ends
  with its own `OUTSIDE_STATUS:` line (also on refusal, timeout, an unavailable CLI or a crash)"*, printed first when
  `--show` is on *"so a host that keeps only the head of a long result still sees it"*.
- `/review`'s contract gains an `outside-voice` item *"met only by that command's own status line for the adversarial
  pass, or by the latest preflight printing a non-ready `CODEX_MODE:`"* — and *"Assistant prose, a hand-written
  `codex exec`, an echoed status line or another pass's line does not count."*
- Red Team is required on large diffs: *"When Bash prints `DIFF_LINES:` over 200, the specialist item also requires a
  `red-team` dispatch."*
- Headless sessions now wait: *"the Stop hook blocks every stop while Agent dispatches the run started are still
  running (until they report or stall for 10 minutes), and that hold no longer uses up the one contract block. It
  reads the completion record Claude Code itself writes."*

**Does it apply here?** Three times. (a) The defect is a **rule that was written as a preference** — "optional" — and
a gate that *"never looked for"* it; that is `18`-`22`'s described route and `15`'s Pass-on-absence in the same
sentence. (b) The fix is a **status line printed by the thing that ran**, which no prose can imitate; our gate prints
that kind of line only for the spec checker, not for the two arms that can silently pass. (c) *"a hold that does not
use up the one contract block"* is the accounting our gate lacks: an accepted error and a checked arm currently read
the same.
**Files**: `tools/protocol-check.ps1` (each arm prints its own `STATUS:` line, and the summary counts them).
**Instrument**: the gate's existing output, diffs over two runs.
**Cost**: ~45 minutes.

## 4. `gstack` #4865: the exemption class is named and the list is tested

`#4865` (merged `2026-11-28T08:09:26Z`) is the answer to the question `27` §9 left open — *"an exemption names its
class"* — shipped as code:

- *"Today's daily stable cut skipped 778934c0, which had passed the release gate and every required check, because
  the weekly mutation report failed on that commit in 0.3 seconds."*
- The cut now sets aside *"the mutation report, the Trunk flaky-test upload, the marathon evals and the eval sweep,
  each of whose own header says it never blocks. They are matched by job id, so a red free-tests or main-backstop
  check still keeps a commit out."*
- The exemption list is itself checked: one of the new passing tests is *"every never-gating workflow exists, has no
  `pull_request` or `push` trigger, and its header says it never blocks"* — the list cannot name a workflow that does
  gate, or a workflow whose own header disagrees.
- The false red had a cause worth recording: the mutation report *"refused its own fresh checkout as dirty"* because
  the free-suite setup rebuilds a committed bundle *"whose bytes differ by machine even on the pinned Bun"*. The
  workflow now restores tracked files after setup and *"names the edited files"* when it does refuse.

**Does it apply here?** Directly. Our `tools/spec-baseline.txt` holds **2** accepted errors as
`<exact error> | <date and reason>`, and the gate prints *"all accepted"* without naming a class; nothing in the repo
checks that an accepted error still reproduces (the README says a stale entry is announced as a `note`, which the
gate does — but no test asserts that the announcement path runs when an entry stops reproducing). #4865's shape is
two assertions we can copy: every exemption exists, and every exemption still fails.
**Files**: `tools/spec-baseline.txt`, `tools/protocol-check.ps1`; `README.md`'s rule 7.
**Instrument**: add a third accepted entry pointing at a fixture that no longer reproduces, and require the gate to
announce it.
**Cost**: ~40 minutes.

## 5. `g-harness-evals`: the secret scan that skipped values containing "dead" or "yaml"

Two commits, 90 minutes apart, are one story about a gate that fails open.

- **#644** (`2026-11-27T18:18:55Z`) — *"Keep compressed spend files, lease logs, VM records, fan-out manifests and
  spend tallies out of the public copy"*: the repo mirrors privately and publishes a public copy, so every internal
  artefact is a leak candidate.
- **#656** (`2026-11-28T06:40:20Z`) — *"The public-safety check now refuses the tokens this repository's own tools
  create, and newer provider API key formats, even when a value contains one of gitleaks' stopwords. Until now
  gitleaks' generic rule skipped any value that contained a word such as 'dead' or 'yaml', so a real token with one of
  those inside could reach the public copy."*
- **#655** (`04:19:03Z`) — the gate is versioned with the export: *"The private pre-merge safety check now uses an
  admission pack rebuilt for #644's change … until this pin lands the merge checks and the pre-push hook refuse the
  old pack and no public export can run."*
- **#647** (`2026-11-27T17:16:09Z`) — *"Memory snapshots walk the tree by file descriptor, so a swapped directory
  can't redirect a copy"*: the read-your-own-tree rule, as code.
- **#652** (`20:46:02Z`) — *"Fail one QM trial instead of the whole collection on an unreadable instructions file"*:
  one bad input no longer voids a paid collection.

**Does it apply here?** The stopword skip is the general form of every "exception list inside a scanner" bug: a
scanner that exempts on a substring will exempt the real thing. Our equivalents are the gate's three absence
branches and the baseline's *"all accepted"* line — both are scanners with an exemption path and no positive control.
`#647` is the same class as `vercel-labs/skills` #2804 (`27` §6): *a link is not the thing it points at*. Our driver's
claim registry resolves a task's files by path string.
**Files**: `SOURCES.md` (the `garrytan/g-harness-evals` row).
**Instrument**: none; the record is minutes.

## 6. `amd/gaia` #9103: a description limit made an imported skill disappear

**#9103** (merged `2026-11-28T04:29:36Z`, `Closes #9104`) is the first published account of what our own accepted
spec violation costs at the consumer end:

> *"A skill in `~/.claude/skills` whose description ran past 1,024 characters was marked invalid and never offered
> when you typed `/`, even though Claude Code runs it fine. Claude Code has no such limit (it only shortens long
> descriptions in its own list at 1,536 characters), so GAIA now reads these imported skills the way Claude Code does,
> as it already did for a project's `.claude/skills`. Skills GAIA authors and installs keep the 1,024-character
> limit."*

The mechanism and what it keeps: `SkillManager` parsed imports with GAIA's authoring schema (`validate_skill`,
`MAX_DESCRIPTION_LENGTH` 1,024); imports now go through the lenient parser, with *"the description cap waived, the
name lowercased and hyphenated, a missing description is the body's first paragraph, and a bad `version` or
`metadata.gaia` is dropped, with one warning naming why"*. Trust is unchanged: *"these stay read-only, unlisted in
the model's catalog, and a skill shipping `tools.py` is still refused on load."* Evidence: a browser preview on a
made-up home with a **1,098**-character description — *"missing under `/re` before, listed after"*; the test that
pinned the old behaviour (`test_lenient_parsing_is_only_for_the_project_root`) was **replaced**, not extended.

**Does it apply here?** It is our baseline entry with a measured consequence. Measured today: **1 of 60** vendored
`SKILL.md` descriptions exceeds 1,024 — `anthropic-skills/skills/claude-api` at **1,068** characters — and it is
accepted in `tools/spec-baseline.txt` as *"theirs"*. #9103 says the failure mode of that violation is not a warning
in a log: it is a skill that **is not offered**. Whether omp's loader applies the same cap is unmeasured here (this
scan may not run it); the cheap resolution is to stop shipping a 1,068-character description, which means an upstream
fix or a local override, not a pin move — `anthropics/skills` at `main` still parses to 1,068 (`22` §10).
**Files**: `tools/spec-baseline.txt` (the entry gains the consequence and the count), `SOURCES.md` (the
`anthropics/skills` row).
**Instrument**: the checker already prints the max; add the count over 1,024 and the phrase "importers may drop it".
**Cost**: ~20 minutes.

## 7. `amd/gaia` #9203 + #9212: the same claim detector, wrong in both directions within 90 minutes

Two PRs merged the same morning are the cleanest published pair on detector precision:

- **#9203** (`08:05:55Z`) — false **negatives**. *"On coding tasks gaiacpp could end a turn as a success while saying
  it had created a source file that does not exist, or that tests passed when none ran. On local Gemma 4 E4B a rename
  that left the code broken was reported as 'The tests were then run and passed successfully'."* Fixes: source-file
  claims checked against disk (`"I created primes.c"`), two more wordings of "the tests passed" taken *"from real
  Gemma output"*, `node --test` counts as a test run, and text tool calls with arguments *"run with those arguments
  instead of running empty"*.
- **#9212** (`09:35:22Z`) — false **positives**, with the cost measured. *"Ordinary prose containing phrases like
  'everything is green', 'all green', or 'I ran' triggered Fast and light's test and command-run review checks.
  Asking for a sentence about spring parks appended 'No tests were run this turn.' to the chat reply and exited
  `gaiacpp -p` with code 1, while first-person stories starting with 'I ran' forced a redundant retry that stretched
  local Gemma replies from 3 seconds to over 30 seconds."* After: *"1 step, 0 tools, status `success`, exit code 0
  (~0.9-1.1s cloud, ~3.0-3.1s local Gemma)."* The split is explicit: *"`passingTestClaim` now splits explicit
  test/suite claims from context-dependent shorthand … and enables shorthand matching only when the request, answer,
  or turn tool calls carry code or test context."*
- The negative fixture is named per behaviour: `OrdinaryProseGreenIsNotATestClaim` and
  `OrdinaryProseIRanIsNotACommandClaim`, *"failed before the fix and pass after"*, and 108/108 pass on the suite.

**Does it apply here?** It is the rule our own gate has never had: **every detector gets one positive and one negative
fixture**. We have a single fixture directory (`tools/fixtures/bad-skills/`) and no known-good tree; `#9212` shows
the second half is not optional — the false positive did not merely print a warning, it **changed the exit code and
tripled the latency**. Read with `#9103` above, the same lab shipped three detector repairs in one day, each with a
fixture that fails on the old code.
**Files**: `tools/fixtures/` (a `good-skills/` tree beside `bad-skills/`), `tools/protocol-check.ps1`.
**Instrument**: the gate runs the checker against both trees; today it has one.
**Cost**: ~1 hour.

## 8. People

Two rows read, neither moved.

**Simon Willison** (instrument question). The feed's newest entry inside the window is `datasette-charts 0.4a0`
(`2026-11-27T23:57:17Z`), preceded by `datasette-mcp 0.4` (`2026-11-27T00:26Z`) and a quote post
(`2026-11-26T15:09Z`); his last tool-shaped entry is `sqlite3_rsync` (`2026-11-26T06:08:25Z`). **No new instrument**:
a release and a quote are not a test or a trick to make a failure visible. The row's answer this scan is **no**.

**Birgitta Böckeler** (which practices are holding). `martinfowler.com`'s feed `updated` stamp is still
**`2026-11-20T13:38:00-05:00`** (*"Fragments: November 20"*), with Data Contracts (11-18) and Deterministic
Simulation Testing (11-17) below it — both read in `18` and `17`. **No movement**; the row's standing answer is
unchanged (guides/sensors with computational-versus-inferential split). Two further outlets were swept and are not
counted as reads: Kent Beck's new domain `newsletter.kentbeck.com` still tops at `2026-11-25` (read in `26`), and
Pragmatic Engineer's newest is `2026-11-25` (read in `27`).

## 9. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | The gate fails on absence and counts its arms (`15`'s thirteenth day; `#4870`'s "the check never looked for either") | `tools/protocol-check.ps1` | `-Repo <empty dir>` must exit non-zero; it exits **0** today | ~1 h |
| 2 | Every accepted error names its class, and the class list is tested (`#4865`: "every never-gating workflow exists … and its header says it never blocks") | `tools/spec-baseline.txt`, `tools/protocol-check.ps1` | an accepted entry that stops reproducing is announced, and a test asserts the announcement | ~40 min |
| 3 | A detector has one positive and one negative fixture (`#9203`/`#9212`; the false positive changed the exit code) | `tools/fixtures/good-skills/` (new), gate | the checker runs against both trees; today one exists | ~1 h |
| 4 | A description over 1,024 is counted and its consequence named (`#9103`: "never offered when you typed `/`") | `tools/check-skills-spec.py`, `tools/spec-baseline.txt` | prints `1 of 60 over 1024 (max 1068)`; today only the max | ~20 min |
| 5 | An exposure count is read two ways (`#464` three days running; `#467`: "detectors' coverage … is unchecked") | the skill census reader, `SOURCES.md` | marker count and trace count printed side by side | ~1 h |
| 6 | A defect class fixed once gets a static test over the tree (`no-mistakes` #1851: "Nothing stopped a third site") | new `tools/check-*.py` | the checker walks its own inputs, not a list of sites | ~1 h |
| 7 | The ledger records how a task ended and what it cost (`#467`'s cost table; `#624`/`#626`) | `C:/Users/kevin/iimage/docs/PLAN.json` (proposal only, other repo) | rows with `cost`/`end class`: **0** of 118 today | ~1 h |

Items 1-4 are one file's worth of work and should land together; item 4 is a 20-line change that closes a
six-week-old accepted violation. Item 7 is another repo and lands as a proposal. Nothing here needs a model call or
a benchmark. Item 5 is the third consecutive day it appears, which is itself the finding: the reader has not been
written.

## 10. Checked and nothing moved

- `garrytan/gstack` — **17 commits**, `v1.104.2.0` published `2026-11-27T23:15:34Z`. Besides §3-§4: #4871/#4869
  (secrets check learns Google keys in encoded text, *"reads later declarators"*, reports a provider key once),
  #4872 (*"Stop mistaking ordinary text for Capy ids"*), #4878 (`cat -A`-printed caller files counted by the shared-code
  review test), #4876 (tests that copy their own bun no longer trip the review fetch check), #4868
  (*"Keep home paths and Capy ids out of PR bodies on public repos"*), #4875 (`/gstack-ship` keeps settled findings
  closed), #4867 (five review-record gaps; `--for gstack-ship` installs the ship skill), #4866 (hidden line-break
  characters stripped from the weekly benchmark line), #4860/#4859 (`/design-html` first-call crash; design lint
  paths through symlinks).
- `gstack-evals` — 17 commits, all `GEVA-587` except the last: #467 (§1), #468 (closed unmerged, §1), #469
  (*"Make weekly result commands work without a Bun preload"*, `15:17:11Z`). No other result.
- `g-harness-evals` — 16 commits. §2 and §5 cover the ones with a claim; the rest are export hygiene (#649 owner-
  identity generator no longer depends on directory order; f5a973ea *"refresh the hashes-only markers, and unlink
  links into unpublished paths"*), a preregistration (#632: does gstack lift particle-1 more than Opus 5.5 and
  GPT-6.2 Sol, *"priced from its pilot"*), #638 (QM's cells added to the MCP-at-scale eval by Amendment 6, with
  held-call grading), #650 (*"count a QM trial only when the model saw its instructions"*), #651/#659 (adapters stop
  cleanly on bash 5.2 outside a container) and #658 (§2). **No verdict was published today.**
- `amd/gaia` — 100 commits (page cap). §6-§7 cover the two claim families; the bulk is Agent-UI localisation and RTL
  fixes (`fix(ui)`), plus #9300 (*"read 'ran the tests to confirm they pass' as a claim"*), #9029 (*"running the
  program it just wrote counts as testing it"*), #9191 (a skill removal blocked by an open file now explains
  itself), #9168 (a pasted link that finds nothing names the link), #8885 (both agents driven through daemon, app
  backend and TUI against a server they must find), #8328 (*"let the agent read /etc/passwd; keep it write-protected"*).
- `UKGovernmentBEIS/inspect_ai` — **4 commits, all test maintenance, no release** (0.3.292 still newest): #6811/#6812
  move live Anthropic and OpenAI tests off retiring model ids *"before they retire"*; #6815 (an operator-cancel timing
  test fails on a loaded runner); #6807 (docker cleanup report tests picked up the eval's own task panel). A class
  worth noting: pinned model ids in a test suite are a dated dependency.
- `EveryInc/compound-engineering-plugin` — **1 commit** (#2112, merged `16:13:12Z`, §below), release still v3.38.3.
  The commit is a **fifth harness target**: a native `.antigravity-plugin/plugin.json` verified by `agy plugin
  validate .` (*"38 skills discovered"*), with symlinks under `.agy/` so `--strict` reports *"0 errors, 0 warnings,
  0 notes"*. It also deletes the root `GEMINI.md`, because *"modern Antigravity plugins ignore root rule files …
  opening this repository in Antigravity loaded `GEMINI.md` as a workspace rule whose legacy extension-user
  instructions contradicted `AGENTS.md`"* — the two-carriers-of-one-rule defect (`gstack` #440/#4484) measured in a
  third place, and fixed by deleting the stale carrier.
- `kunchenguid/no-mistakes` — **1 commit** (#1851, `2026-11-27T22:08:35Z`): two tests that later landed resolved
  "real git" through `exec.LookPath("git")` and then prepended a shim directory to `PATH`, so *"If a passthrough git
  wrapper is on the developer's PATH, that wrapper becomes 'real git' and the shim and wrapper can forward into each
  other without bound"*, and *"Nothing stopped a third site."* The fix is a **static test over the module's
  `*_test.go` files read as plain source regardless of build tags** (`TestNoPATHGitLookupInTests`) — the
  recurrence-lint shape.
- `mattpocock/skills` — 3 commits (one PR): `to-tickets` names the parent issue's title in a ticket's `Parent`
  section (#1495). Release still v1.3.2.
- `cursor/plugins`, `anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `vercel-labs/skills`,
  `agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
  `ai-evals-course/evals-skills`, `prime-radiant-inc/superpowers-evals`, `prime-radiant-inc/smevals` — **0 commits**
  each. `turn.finish.before` is still observation-only in the hooks protocol draft. `anthropics/skills` remains
  **6** commits past our pin `683bc88e`, and its `claude-api` description still parses to 1,068 (§6).
- Feeds, no movement on their row's question: Fowler `2026-11-20`; Ronacher's newest post still `2026-11-25`; Gilad
  `2026-11-17`; Cagan `2026-11-06`; Torres's newest podcast `2026-11-24` (read in `24`); Doshi `2026-10-01`; Beck
  `2026-11-25`; Pragmatic Engineer `2026-11-25`; both Reforge and Amp returned no dated in-window item (Amp's index
  tops out at August 2026 entries); Latent Space's newest is an `[AINews]` roundup.
- `agentskills.io` + `skills-ref` — **not re-read today**; last read `2026-11-24`, unchanged (`description` max
  1024, `compatibility` max 500, "under 500 lines", **0** `triggers`). Our three measured violations stand; §6 now
  gives one of them a measured consequence. This row is "not checked", not "nothing moved".

## 11. Measured here this scan

- **Gate**: normal run unchanged — four `ok` lines, `spec check: 61 checked, 2 error(s) all accepted, 3 warning(s)`,
  the known-bad fixture rejected, `protocol: all checks passed`, exit **0**. Against a throwaway empty directory in
  `%TEMP%` it printed `ok no notes/ directory in this repo`, `ok no spec checker in this repo`, `ok no dashboard in
  this repo`, `protocol: all checks passed`, exit **0** — `15`'s defect on its thirteenth day, `Pass`-on-absence at
  **`:27`, `:40`, `:96`**, summary a single `Write-Output` at **`:99`** with no arm count. `tools/spec-baseline.txt`
  is **13** lines / **2** entries; `tools/fixtures/` holds **one** directory (`bad-skills/`) and no known-good tree.
- **Wrapper** (`tools/daily-harness-scan.cmd`): last two lines are still `endlocal & exit /b %RC%` then
  `rmdir /s /q "%LOCK%" 2>nul`, so the release cannot run; the only release is the next run's one-day `forfiles`
  sweep (`26` §10).
- **Runtime**: `omp` **19.2.1**; no `~/.omp/agent/hooks`, no `~/.omp/agent/extensions` — the `session_stop` gate
  `20` §7 documented is available and unused.
- **Vendor tree**: **60** `SKILL.md`; descriptions **20,445** characters by PyYAML, max **1,068**
  (`anthropic-skills/skills/claude-api`), **1** over 1,024, **0** `triggers:`, **0** `allowed-tools:`, one duplicate
  `name:` (`test-driven-development`, in `agent-skills` and `superpowers`). Three pins still match by content
  (`agent-skills 1401c8b803`, `anthropic-skills 683bc88e56`, `superpowers 8ca22dba9a`); the trees hold no `.git`, so
  "matching" is content identity, not `rev-parse` (`21`'s correction).
- **`AGENTS.md`** is **416 lines**, **4** `skill://` occurrences naming **2** handles — the described entry route
  `#366` measured at 0 of 60. §2's C2 eval is the instrument that would answer for it.
- **Driver moved today, three commits**: `run-plan: rebuild the release binary after the loop bumps the version`
  (`43ecb28`), `a version.py repository is bumped on its own VERSION line` (`1b2075d`), and
  `a repository that tracks its logs is not dirtied by the driver, and a rebase only when the trunk moved`
  (`2d63c54`, head). Its lock is still age-only and its `wip:` path still stages by name-agnostic add; both were
  read in `27` §12 and are unchanged in these three commits. **A driver run is live** (118 tasks, 117 `done`), so
  nothing in `C:/Users/kevin/iimage` was touched.
- **Logs**: **118** `iimage/logs/plan-*.log`; **61** carry a `TIMEOUT:` line; **0** carry a `session exited` line.
- **Ledger**: `docs/PLAN.json` **118** tasks, **117** `done`, **48** with a `claimed` stamp, **0** with a cost, model
  or harness field. The one open task is the run in flight.
- **Working tree**: one untracked `.empty-sGvS/`, left by an earlier scan's empty-repo test and not this scan's to
  commit or delete. This scan's own empty-repo test used `%TEMP%` and removed it.
- **New observation, free to fix**: the gate's success line is *"2 error(s) all accepted"* — the only place an
  accepted error is visible, and it prints a **count** rather than the entries, so the two acceptances have never
  been re-read by a check. `#4865`'s two assertions (every exemption exists; every exemption still fails) would
  close this, and it is the same file as item 2.
