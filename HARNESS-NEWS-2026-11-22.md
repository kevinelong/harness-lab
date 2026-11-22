# HARNESS-NEWS-2026-11-22 - a description that orders the model to load a skill beat the hook on bug fixes and misfired on 24 of 27 feature requests, and the day cut a rule that was followed 80% and fixed nothing

**Scanned 2026-11-22**, window = `2026-11-21T16:15Z` -> `2026-11-22T16:15Z` (since `21`'s report was written).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack`, `garrytan/gstack-evals`, `amd/gaia`,
`UKGovernmentBEIS/inspect_ai`, `kunchenguid/no-mistakes`, `EveryInc/compound-engineering-plugin`, `cursor/plugins`,
`anthropics/skills` (pin compare + one blob); `curl` over seven feeds/pages (Willison, Ronacher, Fowler, Itamar Gilad,
agentskills.io spec, Amp); `omp --version` and `omp read omp://...`; `find`/`grep` over `C:/Users/kevin/.omp/{agent,vendor}`;
`powershell -File tools/protocol-check.ps1` (this repo's own gate); `python` over `C:/Users/kevin/iimage/docs/PLAN.json`
and `logs/` (read only). Nothing written outside this repository.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts), `11` (a published eval
found its own images leaking the answer), `12` (three of four eval stages stopped for supply), `13` (a decision router
cost 29.7% more), `14` (two harnesses found the gate defect from opposite signs), `15` (our gate passes on a repository
with no instruments), `16` (the enforcement point lost to prose), `17` (a plain request beat the engineered chain by
37.9 points), `18` (the described skill-entry route measured 0 of 60), `19` (the route that fires is a line before the
turn), `20` (the route got better and the outcome did not move), `21` (the front page lost the claim, and the eval plan
began paying for its own failure modes).

**Yesterday's open item closed today, and it closed against the cheap fix.** `gstack-evals` **#432** (merged
`2026-11-22T10:32:03Z`) is the result `21` §11 item 7 was waiting for: on 160 paired bug fixes with Opus 5.5, a
skill's own description loaded it in **0 of 81** sessions, a 546-character "use when" description in **2 of 160**, and a
289-character description written as an order in **155 of 160** - whose steps were then followed in **85 of 160** against
the routing hook's **61 of 160** (**+15.0 points, 95% interval +6.8 to +22.8**). But that same description loaded the
skill on **24 of 27 feature requests**, against a plan bound of **9**. No rewrite ships; the hook stays.

**And the same repo cut a rule it had just proved people follow.** `gstack-evals` **#426** (merged
`2026-11-22T10:11:33Z`) ran 183 real Python bugs, three models, 2,196 sessions: the test-first steps were followed in
**80.1%** of sessions against **3.3%** with gstack alone, and the fixes came out **-1.5 points (-3.8 to +0.9)**, with a
regression test **+1.6 (-1.0 to +4.3)**. `gstack` **#4707** (merged `2026-11-22T14:58:07Z`) then stopped naming the
bug-fix skill on bug reports and dropped "a focused failing test first" from its `CLAUDE.md` line - the first time in
this queue that a measured null removed a shipped instruction rather than a skill.

**The day's second thread is eval records that must refuse to settle.** `gstack-evals` **#433**/**#436**/**#439** made a
weekly benchmark refuse a verdict when a part's records were never pulled, freeze the rows an interim look read by
`sha256`, and stop paid work after a stop; then **#439** found that *"one finished recovery could hide a later loss, so a
cap stop could be missed and a wrong verdict published"*. And **#438** corrected two of its own posts, because each said
its `counts.json` held every Result count and it did not.

**Measured here:** the accepted spec violation in `anthropic-skills/skills/claude-api` is **not** fixed upstream - the
five commits since our pin touch that skill and leave its description at exactly **1,068** characters - so the baseline
line's stated fix ("theirs") is still outstanding and a pin move would not clear it. See §10.

## 1. `gstack-evals` #432 / B1f: the description is a route only when it is an order, and an order does not know what fits

Merged `2026-11-22T10:32:03Z` (GST-3177). The post is `wiki/board/2026-11-22-capy-b1f-description-rewrite-results/`,
160 counted tasks of 162 planned, 763 session rows plus 14 pilot rows, one model (Opus 5.5 in Claude Code), one skill
(gstack's prove-it), four arms that differ only in how the skill can be found, plus a no-gstack arm.

| arm | description | loaded | steps followed |
|---|---|---|---|
| hook (gstack default) | a line on the request naming the skill | 143 of 160 had the route line; 135 loaded | **61 of 160** |
| own | prove-it's own 81-character description | **0 of 81** | 0 of 81 (none) |
| long | 546 chars, "use when" triggers | **2 of 160** | - |
| required | 289 chars: *"REQUIRED before any bug fix in this repository ... invoke this skill first"* | **155 of 160** | **85 of 160** |

- **The winning contrast**: *"15.0 points more, 95% interval +6.8 to +22.8 on 160 paired tasks"*, always loading at the
  first tool call.
- **The failure that decides it**: it *"also loaded prove-it on 24 of 27 feature requests, where the skill doesn't fit,
  far past the plan's bound of 9"*. The mechanism is named: *"they win by overriding the model's judgment on every task,
  not just the ones they fit."*
- **Loading is still not following**: *"even when prove-it loaded, its steps were followed in 61 of 135 hook sessions and
  85 of 155 REQUIRED sessions"*.
- **The long rewrite is a clear loss** against the hook (-44.6 to -29.3 points on loads) and a null only against `own`.
- **The hook's own over-fire is reported, not judged**: it names prove-it alone on **13 of 27** feature requests.
- **Verdict by the plan's own table**: KEEP for the hook; *"no description rewrite ships"*; and *"the next thing to fix
  is why a loaded skill's steps are skipped about half the time"*.
- **Cost and limits**: planned paid spend **$399**, under the $500 threshold, so no interim look was fixed and none was
  taken; pilot cells settled at $14.28 (hook, long, required) and $7.14 (own) against a shared $50 cap. One skill, one
  task family, one model, one harness; each arm carries 63 gstack skills beside prove-it; own and none ran only the 81
  primary tasks. *"Any rewrite gstack ships needs a quick look with GPT-6.2 Sol in Codex first, because a REQUIRED
  wording could over-load there too."*

**Does it apply here?** It is the answer to the half of standing question 1 that was open since `21`: the route a
vendored pack can take without a hook. Three consequences for us, in order of cost:

1. **Our 0-of-60 problem is not a wording problem.** `own` - a skill that exists, is listed, and describes itself - was
   loaded **0 of 81** when nobody typed its name. That is our situation exactly: 60 `SKILL.md` files, **0** with
   `triggers:`, and a brief that names a handle only when a human writes one (`0 of 114` driver briefs name one,
   measured in `19` §3).
2. **The imperative style is not a cheap fix, it is a different failure.** Rewriting our descriptions to say "REQUIRED"
   would buy compliance on tasks the skill fits and fire on tasks it does not - and our 60 skills are narrower than
   prove-it (docx, xlsx, brand-guidelines, deprecation, security), so the over-fire population is larger.
3. **The one claim worth copying into our report rules**: a load is not a follow, and a follow is not an outcome. B1f
   reports loaded / followed / passes separately, and `21` §11 item 1 already put that into `docs/EVAL-CELL.md`.

**Files**: `docs/EVAL-CELL.md` (three columns now: loaded, followed, outcome; plus an over-fire row), `AGENTS.md` only if
we ever adopt imperative descriptions - **not** recommended on this result.
**Instrument**: none needed; the countable first step is our own over-fire census - of the 60 descriptions, how many name
a task family they don't fit (e.g. `test-driven-development` vs `code-simplification`). **Cost**: an hour, no model spend.

## 2. `gstack-evals` #426 / B2: test-first steps were followed 80% of the time and fixed no more bugs, and one line did the job the typed skill did

Merged `2026-11-22T10:11:33Z`. 183 real Python bugs, 549 paired task-trials in 126 repositories, 2,196 sessions, three
models (Opus 5.5, GPT-6.2 Sol, particle-1), one planned interim look at the first 92 tasks (z **-0.199** against a stop
bound of 2.917, so the run went to the end).

| outcome, prove-it minus gstack, pooled | points | 95% interval | z | bar |
|---|---|---|---|---|
| passes (primary) | **-1.5** | -3.8 to +0.9 | -1.222 | 2.068 |
| passes with a regression test | **+1.6** | -1.0 to +4.3 | +1.219 | 2.576 |

- **The procedure gate passed by a wide margin**, which is what makes the null interpretable rather than a delivery
  failure: steps followed in **80.1%** of prove-it sessions against **3.3%** with gstack alone (gap **+76.9**, bar 20),
  and **73.2%** of Opus's prove-it sessions (bar 50).
- **Per model, passes out of 183**: Opus 115 / 116 / 119 / **113** (none / line / gstack / prove-it); Sol 96 / 92 / 97 /
  **92**; particle-1 112 / 113 / 110 / **113**.
- **The agents already ship tests**: *"Without any instruction, 90% of Opus's passing fixes and 88% of particle-1's
  carried a test file."* The test-first arms raised that to 100%, and the planned comparison *"did not clear its bar"*.
- **One line in the instructions file is the whole effect**: with the line **73% to 86%** of sessions followed the steps,
  with the typed skill **73% to 87%**, and *"the skill fixed no more bugs than the line on any model"*. On particle-1 the
  typed skill was followed **7.1 points** more often [+0.7, +13.6].
- **And the typed skill costs real time**: *"about twice as long per session as the line on Opus, and about five times as
  long on Sol"* - mean tokens Opus 491k (line) vs **820k** (prove-it), Sol 296k vs **1,263k**.
- **Spend**: **$496.26** paid (pilots $15.72, Opus $284.48, Sol $119.74, particle-1 $76.32) against caps of $1,365;
  about **$600** all-in against the $1,860 stop.
- **The verdict**: CUT-CANDIDATE, then cut - see §3. The post is `status: superseded` by **#434** (§4).

**Does it apply here?** It is standing question 4 answered with a price instead of an opinion, and it inverts yesterday's
reading. `19`'s finding stands (a brief that names no skill routes to none); B2 adds that **naming a procedure buys
compliance and not outcomes**, and that the cheapest form of a procedure is one line in the instructions file rather than
a skill or a typed command. Our driver's briefs (`iimage/logs/brief-*.md`, 114 of them) carry procedure: *"run the suite
gate"*, a tree rule, a budget. That is the shape B2 measured as followed-but-not-improving. The transferable pair is
**followed vs fixed**, and the cost column nobody writes: the typed-skill form of the same procedure costs 2-5x wall time.
**Files**: `docs/EVAL-CELL.md` (a `followed` column beside every outcome, and a wall-time/token column),
`C:/Users/kevin/iimage/scripts/run-plan.ps1` (its brief template states procedure and never says what the procedure is
for). **Instrument**: `run-plan.ps1` already logs wall time and commit counts per task (`20` §10); the missing half is
the outcome. **Cost**: two fields, minutes; the comparison costs paid runs we do not have.

## 3. `gstack` #4707: the cut shipped, and it shipped with a replay of every fixture

Merged `2026-11-22T14:58:07Z`, hours after B2 merged. The hook no longer names an installed bug-fix skill on bug reports,
and both `CLAUDE.md` copies (this repo's, and the routing section older projects still carry) drop *"a focused failing
test first"*.

- **What it says it is reacting to**: *"in gstack-evals#426, on 183 real Python bugs, naming that skill got its steps
  followed in 80% of sessions against 3%, but fixed no more bugs (-1.5 points, 95% interval -3.8 to +0.9)."*
- **Two pieces stay, with reasons**: the bug-report signs and the feature-title rule from **#4694** still decide whether
  a prompt reads as a bug report - *"it still keeps a reported defect away from /review and /qa ... Removing either would
  change how gstack's own skills route"*.
- **The blast radius is measured, not asserted**: *"a before/after replay of all 222 prompts in the router's fixtures
  (60 synthetic, 60 first-draft, 8 QA-overlap, 34 feature-title probes, 60 plain), on Claude and Codex, with and without
  prove-it installed (**888 decisions**) ... ran the real `routePrompt` on main (`f528f5ba`) and this branch: with
  gstack's skills alone, **0 of 444** decisions change; with prove-it installed, **234** change, every one from naming
  prove-it to exactly what main routes without it (**224 to no skill, 10 to /verify**)."
- **Its own reviewer raised two blocking findings and the PR records both**: one deferred as pre-existing code, one
  skipped with the reason *"main already treated exactly those triggers as a bug-fix skill's and named that skill alone
  on every bug report, which is the behavior this change cuts"*. Five advisory findings ship named.

**Sibling, same day**: **#4694** (merged `2026-11-22T12:47:36Z`) fixed the opposite error - a feature request mentioning
an error was routed to the bug-fix skill, *"13 of 27 feature-titled tasks"* in the eval runs. Its evidence is the
practice worth copying: *"A probe set of 34 synthetic prompts ... was written and committed **before the rule**"* - 16
feature requests and 18 bug reports - and it reports all three heads:

| | feature requests **not** routed to the bug-fix skill | bug reports routed to it first |
|---|---|---|
| main | 4 of 16 | 16 of 18 |
| #4674 (previous attempt) | 3 of 16 | 18 of 18 |
| #4694 | **15 of 16** | **18 of 18** |

**Does it apply here?** Twice. The **probe-before-rule** discipline is rule 7's shape (a checker must catch one known-bad
case) applied to *routing* rather than specs, and it is free: the fixture is 34 lines and it caught that #4674 made the
feature-request error worse (4 -> 3 of 16) before anyone shipped it. The **replay** discipline is the one our own gate
lacks: `tools/protocol-check.ps1` reports `61 checked, 2 accepted, 3 warnings` today and has never been run
before-and-after over its own fixtures to count *how many verdicts moved*. #4707's version of that number - **0 of 444
without the feature, 234 of 444 with it, in the direction intended** - is what a change of a gate's acceptance rule should
publish.
**Files**: `tools/fixtures/` (a probe set for the rule being changed), `tools/protocol-check.ps1` (a `--replay` mode that
prints changed verdicts, not just errors). **Instrument**: the gate itself, run twice over the same frozen corpus.
**Cost**: the `bad-skills/` fixture exists; a replay harness is an afternoon with no model spend.

## 4. `gstack-evals` #434: the correction says the cut itself is untested, and that the skipped split was skipped

Merged `2026-11-22T14:28:02Z`. A new post `wiki/board/2026-11-22-geva-569-b2-test-first-correction/` supersedes B2; *"no
number changes"*.

- **Four statements, each of which would have been wrong if left implicit**:
  1. *"the bug-report-only task-fit split was not run because the tasks were never classified, not because it couldn't
     be"* - `21` §12 recorded the B2 body's "could not be run" as a follow-up; it is now a correction.
  2. *"B2's arms add test-first steps on top of gstack. None removes the two pieces, so the cut itself is untested
     here."*
  3. The owner decided on 2026-11-22 to cut both pieces; the change lands in gstack, and *"gstack's weekly benchmark ...
     reads the candidate that carries the removal; it measures the whole candidate, so it won't isolate the two
     pieces."*
  4. `refusals.ts` / `refusals.tsv` attach the *"11 refused commands in 732 Sol sessions"* figure (prove-it 4, none 3,
     line 2, gstack 2) so a reader can recount it - the figure `21` §12 flagged as having no column.
- **What it opens**: four named limits on `refusals.ts` itself (trusts rollout presence, would double-count an ordinary
  output that reproduces Codex's rejection envelope, keys dedupe on trial alone, does not log near-misses).

**Does it apply here?** Yes, and it is the sentence to put at the top of any cut we make: **adding a rule and removing a
rule are different experiments.** B2's arms added; the cut removed. Our own history has the same hole - the 2026-11-21
shortlist item 5 would add cost fields to `run-plan.ps1`, and nothing in this repo's record would tell a later reader
whether the added field changed a decision. The transferable artifact is the one-line status vocabulary: `supersedes`,
`untested`, `not run because X` - each of which prevents a summary from quietly becoming a claim.
**Files**: `docs/EVAL-CELL.md` (an "what this run did not exercise" line, mandatory), and this report's own convention.
**Instrument**: none. **Cost**: free.

## 5. The weekly benchmark learned to refuse: `#433`, `#436`, `#439` - and `#439` found what `#433` missed

Three PRs, `2026-11-22T11:21Z` to `15:55Z`, on `lanes/weekly-stable`. This is a **recurring harness-level regression
test** - each week's release candidate against current stable against no gstack - which no other item in this queue has.

| rule now enforced | what it prevents |
|---|---|
| a week whose look never became ready reports only **INCOMPLETE** and says so (`#433`) | a verdict from a partial week |
| the look waits for every arm of the first 65 tasks, attempt-2 reruns included (`#433`) | a look over whichever rows happened to land first |
| the look writes `look-rows.jsonl` and its `sha256` into `week.json`; a stopped report reads only that file and refuses it if changed (`#433`) | a look re-read after the data moved |
| after a recorded **stop**, `prepare`/`host-up`/`launch`/`relaunch`/`rerun` are refused (`#433`) | paid work continuing past a stop |
| the stop boundary needs the interval *wholly* beyond the bound, **2.797 SE at the look, 1.977 at the end**, exact equality is no stop (`#433`) | a stop decided by a rounding |
| a full report needs **every part's result file** (`#433`, `#436`) | *"a part whose records were never pulled can't settle the week"* |
| a host counts as settled only when `recover.json` is complete **and names the newest lost host** (`#439`) | *"one finished recovery could hide a later loss, so a cap stop could be missed and a wrong verdict published"* |
| a torn or unreadable host log leaves the part unsettled; `recover` writes results by rename and a rerun keeps the first confirmed-gone time (`#439`) | a resumed recovery inventing a new timeline |

- **`#439` is the interesting one**: `#433` shipped a host-settling check, and the follow-up found that a *later* loss
  behind an *earlier* recovery published SETTLED. Eight new tests failed on the base commit and pass after.
- **What stays open, by design, and stated**: *"The lane defends against rig and run failures, not against a skipped
  runbook or hand-edited inputs"* - a row from another week, a JSONL edited by hand, a pilot not gating the first counted
  week in code.
- **`#438`** then corrected both guard posts (`#394`, `#437`): each claimed its `counts.json` held every Result count and
  did not, and one label was wrong - *"the 9055979 incident set ran through /careful, not the default hook"*. The two
  posts move to `superseded` with their bodies untouched.

**Does it apply here?** `#439` is our driver's own shape, one layer up. Our 114 driver logs contain **61** `TIMEOUT:`
lines and **54** of them cannot say whether a commit landed; the newest is 2026-11-13. That is the same failure: a later
event (the kill) competing with an earlier one (the last recorded progress), and no rule for which wins. The weekly lane's
answers are cheap to copy: a terminal state that must be *earned* (every part's file, the newest loss named), a frozen
artifact with its digest, and a stop that ends paid work rather than being a number in a report.
**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (`:1020` timeout line, `:1026` exit line), `docs/PLAN.json` (no
`incomplete` status exists today: 110 tasks, all `done`). **Instrument**: the driver's own log store - 114 files, free to
analyse. **Cost**: an hour to add `INCOMPLETE` and a "records never pulled" refusal; no model spend.

## 6. `amd/gaia`: the scorecard now names its harness, and a skill's tools belong to the chat that loaded them

- **#8779** (merged `2026-11-22T11:26:56Z`): *"A scorecard now records which harness answered, and `--compare` refuses to
  diff two from different harnesses, so a gaiacpp run is never read against the gaiapy baselines as a list of
  regressions."* Also: a baseline with no harness counts as `gaiapy`; a resumed run refuses to continue on another
  harness; an unknown `flagship_agent` value loads the UI and fails only at launch, *"nothing quietly runs a different
  agent in its place"*. TUI's `harnesses.json` mirrors the Python table under a drift test.
- **#8824** (merged `2026-11-22T14:08:01Z`): a skill loaded in one chat leaked its tools into every later chat, because
  `register_skill_tools` writes into the process-wide `_TOOL_REGISTRY` and `_snapshot_tools()` copied all of it -
  *"a later chat agent got `browser-pane/*` while its `loaded_skills` was empty"*, and the permission check raised a raw
  `SkillContextError` that failed the turn. Now the snapshot omits unloaded skills' tools, `_execute_tool` refuses such a
  tool with `NOT_EXECUTED` and a "load the skill" remedy, and a crashing preflight comes back as a tool error the model
  can relay.
- **#8820** (merged `2026-11-22T15:58:01Z`): an approval card could display a look-alike of what would run - `inv` +
  U+200D + `oice.txt` rendered as `invoice.txt`, direction marks and variation selectors the same way. Every one-line
  field (path, URL, id, command words, "always allow" label) now writes them as `[U+XXXX]`; write/edit bodies keep prose
  rules so emoji sequences and Persian/Indic text still read normally. A JSON parity fixture is generated from Python and
  replayed in vitest.
- **#8813** (merged `2026-11-22T15:28:54Z`): a repeated identical **declined** call is refused without a card, for the
  rest of the chat, until the user asks again (a new message naming the command or saying "run it again"); non-ASCII
  whitespace makes it a different call. The design sentence is the one to keep: *"A wrong guess here only shows the card
  again; it never runs anything without asking."*

**Does it apply here?** Three of the four, concretely:

1. **A scorecard without a harness field is not a comparison** (#8779). Our ledger's keys are
   `id, status, title, acceptance, origin, note, finished, size, files, owner, claimed, minutes, minutes_source` - there
   is no model, no harness, no version, so a `--compare` between two of our runs could silently mix `omp` 19.0.1 with
   19.1.0, or a brief written by one driver version with another's. That is one field.
2. **A skill's tools must be scoped to the session that loaded it** (#8824). This is the mechanism behind the
   `--no-skills` claim `21` §11 item 6 asked us to check: a withheld or unloaded skill whose tools remain registered is
   exactly the leak gaia found. We cannot test omp without running it, so the deliverable is the sentence in
   `AGENTS.md`'s session discipline plus the check to run when a lab screen is next launched.
3. **The display of a name must equal the name used** (#8820, #8813). Our gate prints paths and error strings; the class
   is worth one line in `tools/protocol-check.ps1`'s output rules, not a project.

**Files**: `docs/PLAN.json` (harness/model field), `AGENTS.md`, `tools/protocol-check.ps1` (output escaping note).
**Instrument**: the gate, plus a one-off `jq` over `PLAN.json` to prove the field is absent (done today). **Cost**:
minutes for the field; an hour to write the rule down.

## 7. `inspect_ai`: a sidecar that frees a sample's facts, and model metadata that loses a cross-region prefix

- **#6648** (merged `2026-11-21T23:37:18Z`): *"feat(sentinel): a sentinel sidecar can free a sample's facts once its runs
  end"* - the eval runner grew a way to release memory per sample rather than at process end.
- **#6709** (merged `2026-11-22T14:38:59Z`): *"Bedrock models named with a cross-region prefix (us., eu., global.) have
  no model info or context window"* - a resolver that keyed on the exact model id and not its prefix.
- **#6708**: Claude Mythos 5.2 added to the model database. Four small doc/import fixes elsewhere in the window
  (#6701, #6699, #6688, #6700); **#6518** replays Codex subagent messages that carry an id through the agent bridge.

**Does it apply here?** Only as a pattern, and it is the same one as #6709's: **an identifier with a prefix is a
different identifier**. Our own readings have been bitten by it - the `-iimage` project-session selector in `19` §3, and
`plan-<stamp>-<task>.log` globbing in `21` §10. It costs a review line, not code. **Files**: nothing yet.
**Instrument**: none. **Cost**: free.

## 8. `gstack` #4676: the control arm was reading the repository's own instructions

Merged `2026-11-22T11:25:59Z` (plan only, no paid run). Preregisters whether `/ship`'s review panel finds more planted
bugs than **two plain reads plus the second-model reviewer** - 30 paired cases, 3 trials each, both models, one look at 15
cases, *"about $1,200, capped at $1,500"*.

- **The lead it is testing**: *"Merging two of the existing plain reads would have caught about 70%, close to the panel,
  at a fraction of its reader spend."*
- **What the review caught before any session**: *"The repository's AGENTS.md and CLAUDE.md are removed from every case
  checkout, so the plain reads load no gstack guidance."* Six findings were fixed pre-merge, including *"plain reads that
  could load the repository's own instructions"* and *"two decision rules that could both apply to one result"*.
- **The open hole, stated**: *"a case whose own change touches the root AGENTS.md or CLAUDE.md keeps that file. The new
  audit rule would then score every plain read on that case as zero ... That favours the panel."* Counted: **1 of 50**
  recent main commits touch those paths.
- **The decision rules** now say which result wins when both bars pass (P better than N2V wins), and what an `INCOMPLETE`
  run does (no decision; the panel stays; every finished trial reported).

**Does it apply here?** Yes, and it is a defect class our own future eval cells would hit on the first run. Any control
arm executed inside `C:/Users/kevin/iimage` or this repo loads that repo's `AGENTS.md`/`CLAUDE.md`, so the "no skills"
arm is not a no-guidance arm. `#4676`'s two mitigations are cheap: strip the files from every checkout, and **count the
cases where you cannot** (1 of 50) so the bias has a denominator. The second half is the rule for our `docs/EVAL-CELL.md`:
a control that cannot be made clean must be reported as an arm-strength, not silently dropped.
**Files**: `docs/EVAL-CELL.md` (control-arm hygiene row). **Instrument**: none needed; a `grep` over our repos for
`AGENTS.md`/`CLAUDE.md` per eval case is free. **Cost**: free to specify, an hour when a cell exists.

## 9. Smaller instruments, same day

- **`gstack-evals` #437 / #438** (merged `2026-11-22T13:23:08Z` / `13:44:22Z`): the destructive-command guard replayed at
  gstack main `9055979` catches **931 of 948** destructive commands (stable `ab6a38b7`: **930**) and still asks on **981
  of 253,084** harmless ones (**0.39%**), *"with no command moving toward allow"*. The post states what the win is not:
  *"the one new catch may not be a real save, that a device-node delete through a loop variable still runs with no
  prompt, and that the corpus's own system-folder deletes still get no prompt."*
- **`gstack` #4604** (merged `2026-11-22T11:52:02Z`): the guard change itself - catches more force pushes and outside
  deletes, *"stops asking about quoted spellings"*.
- **`gstack-evals` #433**'s sibling **#435** (merged `11:21:00Z`): *"Keep the trial image's digest stable across rebuilds
  so the Docker-tier rig tests stop filling the disk"* - an experiment's image drifting between arms is a confound, and
  it was filling disks.
- **`kunchenguid/no-mistakes` #1822** (merged `2026-11-22T02:35:18Z`): Bitbucket Cloud retires SSH on `bitbucket.org`
  **after 2026-12-10**, so the only working remote becomes `git@ssh.bitbucket.org:<workspace>/<repo>.git`; the scp-form
  parser matched only the literal `git@bitbucket.org:` prefix and fell through to `url.Parse`, which rejects it. Fixed
  with `isBitbucketHost`; look-alike hosts (`bitbucket.org.evil.example`, `evilbitbucket.org`) rejected, with tests.
- **`cursor/plugins`**: 3 commits, catalogue only (a Gong logo fix, a Tailscale guide). Plugin model unchanged.

**Does it apply here?** `#437`'s pair of numbers is the instrument `21` §11 item 2 asked for - a guard scored on **both**
error directions over a frozen corpus - and it is now available twice over with the counts attached after `#438`. `#1822`
is a **dated substrate change with a migration deadline** (2026-12-10): nothing of ours pushes to Bitbucket, so it is a
watch item, not a task.

## 10. Measured here this scan (not from any queue row)

- **`omp` is 19.1.0** (was 19.0.1 yesterday); `~/.omp/agent/last-changelog-version` also reads `19.1.0` and
  `omp://hooks.md` / `omp://extensions.md` still carry the shapes read in `20`, including `session_stop` with
  `{ decision: "block", reason }` and the 8-continuation advisory cap. There is **no** `omp://changelog.md` (the docs
  index lists 135 files and no changelog), so a version bump here is verifiable as a version and not as a change set.
  Zero hooks, zero extensions installed: no `~/.omp/agent/hooks`, no `.omp/` in this repo.
- **The vendor tree is unchanged**: **60** `SKILL.md`, exactly one duplicate `name:` (`test-driven-development` x2),
  **0** with `triggers:`, **0** with `allowed-tools:`. `AGENTS.md` is **416 lines**, four `skill://` occurrences naming
  **two** handles (`using-agent-skills`, `lab-evidence-discipline`).
- **Our gate ran and passed with its known shape**: `tools/protocol-check.ps1` (still `4f7bed2`) printed
  `ok no notes/ directory`, `ok spec check: 61 checked, 2 error(s) all accepted, 3 warning(s)`,
  `ok spec checker rejects the known-bad fixture`, `ok dashboard carries its generation time`,
  `protocol: all checks passed`, **exit 0**. `tools/spec-baseline.txt` still holds **2** accepted entries;
  `tools/fixtures/` still holds **one** directory (`bad-skills/`) and no `no-instruments/`; `docs/` holds five files and
  `docs/EVAL-CELL.md` is still absent.
- **The accepted violation is not fixed upstream, and this is now measured rather than assumed**: `anthropics/skills` is
  **6** commits past our pin `683bc88e` and every one touches `skills/claude-api/**`; the description at `main`, parsed
  as a YAML block scalar, is **1,068** characters - identical to the pinned copy the checker flags. So the baseline line's
  stated fix (*"the fix is theirs"*) has not happened, and moving the pin would not clear the entry. The second entry
  (`template/SKILL.md` name mismatch) is untouched by those commits.
- **The driver is idle since 2026-11-13**: `scripts/run-plan.ps1` still `83bc7df` (2026-11-14 11:48:38 -08:00); `logs/`
  holds **114** `plan-*.log`, the newest `plan-20261113-002632-an-image-from-the-clipboard-becomes-a-picture.log`;
  **61** carry a `TIMEOUT:` line, **0** a `session exited` line.
- **`docs/PLAN.json`: 110 tasks, 110 `done`, 27 with `minutes`, and 0 with any cost or model field.** Keys measured
  today: `acceptance, budget, claimed, depends_on, files, finished, id, minutes, minutes_source, note, origin, owner,
  result, size, status, title`. `#8779`'s harness field and `#426`'s token column have nothing to land in.

## 11. Ranked shortlist

1. **Write `docs/EVAL-CELL.md`, and the new mandatory rows are `followed` vs `fixed` (`#426`), `loaded` vs `followed`
   (`#432`), an over-fire count, a harness/model/version field (`#8779`), and "what this run did not exercise"
   (`#434`).** The file has been absent for ten scans; today it gained three rows it did not have yesterday, and one of
   them (`#432`) is exactly the measurement that decides whether a description rewrite is worth trying. **Change**: one
   new file. **Cost**: free.
2. **Give `tools/protocol-check.ps1` a `--replay` that counts changed verdicts over its own fixtures** (`#4707`'s 0 of
   444 -> 234 of 444, in the direction intended; `#4694`'s 34 probes committed before the rule). It is the only
   instrument in this repo that can say *"this rule change did what it claimed"*, and today it says nothing of the kind.
   **Change**: `tools/protocol-check.ps1`, `tools/fixtures/`. **Cost**: an afternoon; no model spend.
3. **Add the `no-instruments/` fixture and the false-positive corpus** - still owed from `15`/`21`, and `#437` now
   supplies the second number to report beside the first (931 of 948 caught, 981 of 253,084 asked). **Change**:
   `tools/fixtures/`, the three `Pass`-on-absence arms (`:27`, `:40`, `:96`). **Cost**: an afternoon.
4. **Add `INCOMPLETE` to the driver and make it earn its way out** (`#433`'s "every part's result file"; `#439`'s "the
   newest lost host must be named"). Our terminal state is `done` or a timeout that answers nothing: 54 of 61 timeouts
   carry no commit count. **Change**: `run-plan.ps1` (`:1020`, `:1026`), `docs/PLAN.json` status vocabulary.
   **Cost**: ~1 hour.
5. **Give `docs/PLAN.json` a `usd`/`tokens`/`harness` field while the population is closed** (110 tasks, 0 cost fields,
   driver idle since 2026-11-13). `#426` prices the same procedure at 2-5x wall time and up to 4x tokens; `#8779` says a
   scorecard without a harness is not a comparison. **Change**: the per-task write, the schema. **Cost**: minutes.
6. **Do not rewrite any of the 60 descriptions into an order, and record why** (`#432`): it wins on tasks the skill fits
   (+15.0 followed) and fires on **24 of 27** tasks it does not, which for narrower skills than prove-it is a worse
   trade. Write that sentence into `AGENTS.md`'s session discipline next to the `--no-skills` note - the one place a
   future session would otherwise reach for the cheap fix. **Change**: `AGENTS.md`. **Cost**: free.
7. **Treat our own repos as hostile in any control arm** (`#4676`): plain reads that load `AGENTS.md`/`CLAUDE.md` are not
   a control, and a case that cannot be cleaned must be counted, not dropped. **Change**: `docs/EVAL-CELL.md`'s
   control-hygiene row. **Cost**: free to specify.

## 12. Checked and nothing moved

- **`agentskills.io` + `skills-ref`**: re-fetched `specification.md`, unchanged - `description` *"Max 1024 characters"*,
  `compatibility` *"Max 500 characters"*, *"Keep your main `SKILL.md` under 500 lines"*, `allowed-tools` still marked
  *(Experimental)*, and still **no** `triggers:` key. Our three measured violations stand; two accepted in the baseline.
- **Zero commits in the window**: `anthropics/skills` (6 commits **behind** the pin, all `skills/claude-api/**`, checked
  in §10), `addyosmani/agent-skills` (release 0.6.17, 2026-11-18), `obra/superpowers`, `mattpocock/skills` (v1.3.2),
  `vercel-labs/skills` (v1.9.0, 2026-11-16), `ai-evals-course/evals-skills`, `asmartbear/asb-skills`,
  `prime-radiant-inc/superpowers-evals`, `prime-radiant-inc/smevals`, `dsifry/harnesseval`,
  `multica-ai/andrej-karpathy-skills`, `affaan-m/ECC`, `georgewangyu/GeorgeCodingAgent`,
  `EveryInc/compound-engineering-plugin` (newest commit still `58d1a83`, 2026-11-20T19:45Z).
- **`agenthooksprotocol/agent-hooks-protocol`: moved, 9 commits, authentication only** - scope-decision procedure per
  SDK (#49), client-credentials DCR, Bearer `token68` challenge parsing, destination checks. **No turn or tool boundary
  touched**; `turn.finish.before` remains observation-only. Standing question 1 unchanged.
- **Sites checked, no movement**: `lucumr.pocoo.org` (newest post still "AI and Irontown", 2026-11-09; the feed's
  `updated` stamp moved again to 2026-11-22T06:08Z), `martinfowler.com` (newest "Fragments: November 20", read in `21`),
  `ampcode.com` (no new post), `svpg.com` (2026-11-06), `producttalk.org` (2026-11-18), `tidyfirst.substack.com`
  (2026-11-12, paywalled), `shreyasdoshi.substack.com` (2026-10-01), `newsletter.pragmaticengineer.com` (2026-11-19),
  `reforge.com`, `latent.space` (no new harness item in the window).
- **Not read, and recorded as not read**: `gstack` **#4602**-adjacent items beyond titles (#4700, #4703, #4706, #4708,
  #4710 - `/ship` receipt and test-stability fixes), `gstack-evals` **#430** (weekly benchmark safety, the parent of
  #433), `#436` (read via #439's summary only), and `inspect_ai` #6701/#6699/#6688/#6700 (doc/import fixes).

## 13. People read: two, one with a finding on our own ranking practice

- **Itamar Gilad**, *"5 Ways You're Misusing ICE Scoring"* (`itamargilad.com/ice-antipatterns/`, **2026-11-17**, the item
  `21` §12 queued). The row's question is where evidence outranks the plan; this post answers a narrower question we ask
  every scan, because this report ends in a ranked list.
  - **Confidence pulled from opinion is the first anti-pattern**: *"The right thing to do is to enter the guess with a low
    confidence score, typically 0.1 out of 10 or less"* - and the four rationales he names (self conviction, pitch deck,
    thematic support, consensus) are all *"very weak"*.
  - **Scores are not comparable across confidence levels**: *"The score itself is meaningless ... its only use is for
    choosing between ideas that have a similar level of confidence"*. His example compares two ideas over five validation
    steps and shows the ranking inverting.
  - **And the ranking is not the decision**: *"it is very naive to assume that it can capture all of the complexity of
    the choice"*; comparing ideas *"by impact, ease, or confidence, makes more sense than comparing them by the ICE
    score"*.
  - **Staging**: a few minutes per idea for triage, a candidates list *"no longer than 30-40 ideas"*, deeper work only on
    a subset; and *"Moving the Goal Posts"* - adding a second metric when the first scores badly.
  - **Does it apply here?** Yes, and it indicts the §11 list above. Every item today carries a cost and a file but no
    **confidence**, and the items differ wildly in evidence: item 1 rests on ten scans of absence, item 7 on one plan that
    has not run. Two of his anti-patterns are live in our own format: ranking items whose confidence differs (a spec
    fixture and a paid eval cell in one list), and *"moving the goal posts"* - `21` §11 item 1 now cites `#406`, `#412`
    and `#4591` for one file, none of which it had when the item was first written. **Files**: this report's §11 (a
    one-word evidence grade per item), `PEOPLE.md`. **Cost**: free.
- **Simon Willison**, link post **"Muru"** (`simonwillison.net/2026/Nov/21/muru/`, **2026-11-21T23:56Z**). The row asks
  for a new instrument; this is not one. It is a pointer to Graham Dumpleton's daily project record (18 posts in three
  weeks) and quotes the division of labour: *"The AI may be doing a lot of the work on the surface, but deciding what
  isn't good enough yet is still down to me."* Recorded as **no instrument**, with the one transferable line being the
  acceptance criterion staying human - which is the same claim `21` §9 quoted from Clark Barrett about *"how do you know
  when you're done"*.
