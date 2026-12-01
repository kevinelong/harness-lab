# HARNESS-NEWS-2026-12-01 — an eval stopped because the procedure "didn't run" while the same lab was fixing its own counter, and the fix names our census's blind spot

**Scanned 2026-12-01**, window = `2026-11-30T16:15Z` -> `2026-12-01T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack-evals`, `garrytan/gstack`,
`garrytan/g-harness-evals`, `amd/gaia`, `UKGovernmentBEIS/inspect_ai`, `kunchenguid/no-mistakes`,
`EveryInc/compound-engineering-plugin`, `cursor/plugins`, `vercel-labs/skills`, `mattpocock/skills`,
`anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `agenthooksprotocol/agent-hooks-protocol`,
`dsifry/harnesseval`, `asmartbear/asb-skills`, `ai-evals-course/evals-skills`, `prime-radiant-inc/*`;
`curl` over `raw.githubusercontent.com` (one results page), `agentskills.io/specification`, four blog feeds
and `ampcode.com/news`; `omp --version`; `git -C` over the three vendor trees; `find`/`ls` over
`C:/Users/kevin/.omp/vendor` and `C:/Users/kevin/.omp/agent`; one `python` pass over the 60 vendored
`SKILL.md` frontmatters; `powershell -File tools/protocol-check.ps1 -Repo <empty %TEMP% dir>` once (created and
removed); and read-only `git log` / `grep` / `json` over `C:/Users/kevin/iimage`. Nothing written outside this
repository. The wrapper was **not** run: `SCAN-OK` reaches a real `omp` session, which this scan's rules forbid.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could
not fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images
leaked the answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two
harnesses found the gate defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point
lost to prose), `17` (a plain request beat the chain), `18` (the described route measured 0 of 60), `19` (the route
is a line before the turn), `20` (the route improved, the outcome did not), `21` (the front page lost the claim),
`22` (an ordering description over-fires), `23` (a helper's refusal scored as non-exposure), `24` (the repair ran in
104 of 104 and named fewer flaws), `25` (every judged number rested on model-made labels), `26` (a skill was deleted
on its own numbers), `27` (the shootout shipped, and 14 of 29 calls turn on one classification), `28` (an eval
stopped for supply, and the stop rule was checked at launch), `29` (a refusal on HTTP 200 read as an ordinary
reply), `30` (a correct refusal with the wrong blast radius).

Pages read first-hand, one per claim family below:
the results page under
`https://github.com/garrytan/gstack-evals/blob/main/wiki/board/2026-11-27-geva-590-review-models-results/README.md` ,
https://github.com/garrytan/gstack-evals/pull/466 , https://github.com/garrytan/gstack-evals/pull/504 ,
https://github.com/garrytan/gstack-evals/pull/506 , https://github.com/garrytan/gstack-evals/pull/508 ,
https://github.com/garrytan/gstack-evals/pull/502 ,
https://github.com/garrytan/gstack/pull/4965 , https://github.com/garrytan/gstack/pull/4963 ,
https://github.com/garrytan/gstack/pull/4964 , https://github.com/garrytan/gstack/pull/4962 ,
https://github.com/garrytan/gstack/pull/4957 , https://github.com/garrytan/gstack/pull/4932 ,
https://github.com/garrytan/gstack/pull/4973 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/6834 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6840 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2124 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2119 ,
https://github.com/vercel-labs/skills/pull/2869 , https://github.com/mattpocock/skills/pull/1478 ,
https://www.producttalk.org/chs-12-13-managing-discovery-cycles-showing-your-work/ ,
https://simonwillison.net/2026/Nov/30/week-progress/ .

**The day in one sentence: the review-models eval closed with no model ranked because gstack `/review`'s own
procedure ran in 0, 0, 0 and 1 of 10 reviews as its frozen reader read them — while, fourteen hours earlier, the
same lab merged a fix showing that this class of reader misses runs that happened, 5 of 30 live `/review`
sessions on Claude Code — and both facts land on the instrument our own skill census is.**

- `gstack-evals` **#466** (merged `2026-12-01T10:27:06Z`) publishes the stop: exposure `0 of 10` in three arms,
  `1 of 10` in the fourth, against a plan that required `9 of 10`; no counted unit ran; **$450.21** of a $1,034
  envelope spent on a comparison that ranks nothing; **18** defects in the eval's own code stay unresolved and are
  listed one by one as prerequisites to reopening.
- `gstack-evals` **#504** (`2026-11-30T22:48:41Z`) counts a slash-command expansion as opening a skill, because
  *"a prompt like `/review ...` loads the skill with no tool call, so we missed 5 of 30 live /review sessions"* —
  gstack arms `25/30 → 30/30` on replay, no-gstack arms unchanged at `0/14`.
- The reader defect #466 names is the same shape: it *"takes a Codex thread's first user message as its prompt. In
  units that carry an AGENTS.md, Codex puts that file in first"*, so both voice passes were filed under the wrong
  gate.
- `inspect_ai` **#6834** shows the scorer half of the same disease — a verdict word starting with `C` was read as
  `C`, so *"GRADE: Cannot determine"* scored **CORRECT**.
- `compound-engineering-plugin` **#2124**: an eval driver *"dropped such arguments without a word"*, so a quoted
  `"--ref <sha>"` made the *pre* arm *"run the current worktree instead of the old ref, and the before/after
  result was wrong with no warning"*.

Commit counts in the window: `gstack` 40, `inspect_ai` 20, `gstack-evals` 16, `vercel-labs/skills` 15,
`compound-engineering-plugin` 5, `cursor/plugins` 6, `g-harness-evals` 2, `mattpocock/skills` 1; **zero** in
`no-mistakes`, `anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `agent-hooks-protocol`,
`harnesseval`, `asb-skills`, `evals-skills`, `superpowers-evals`, `smevals`. `amd/gaia` returned the 100-commit
page cap and was swept, not read (see §7).

## 1. `gstack-evals` #466: the eval stopped, and the stop's own numbers say the reader, not the model, failed first

The results page is the day's most useful document because it counts the same 40 sessions three ways and each
reading is a different claim:

| reading | Opus+Sol | Opus+Astra | Fable+Sol | Fable+Astra |
|---|---|---|---|---|
| the frozen reader, as run | 0 of 10 | 0 of 10 | 0 of 10 | 1 of 10 |
| the reader with its rollout defect fixed | 0 of 10 | 0 of 10 | 1 of 10 | 3 of 10 |
| most generous: ignore selection-line wording, count the voice as run whenever its Codex rollouts exist | 0 of 10 | 0 of 10 | **7 of 10** | **7 of 10** |

The plan needed the procedure in **9 of 10** per arm. Nothing reaches it. The page states the disclosure that
matters: *"That reader has a defect (below), but even the most generous reading of the raw sessions gives 0, 0, 7
and 7."* The defect, in the page's words: *"the reader takes a Codex thread's first user message as its prompt. In
units that carry an AGENTS.md, Codex puts that file in first, so both voice passes were filed under the adversarial
gate and the structured pass read as 'no rollout'."*

A second count the page publishes is worth more than the verdict: *"In 16 of the 17 reviews with no selection line,
the session still launched other subagents, so dispatch happened without the printed line in most of them."* The
marker the reader looked for was absent while the work it certifies was done — the same gap `27` §3 (#464: frozen
detector read 0 because it expected capitalised markers and the model answered in prose) and `23` §1 (#444:
*"models trim tool output, and that trimming hid runs here"*) measured, now with a count on both sides.

What did work is reported per component, and one line is a warning to anyone using a pilot as an estimate:
*"as pre-run change 3 set, each unit's install and test commands were `true`, so no dependencies were installed and
no unit tests ran"* — the supply path was *"structural checks only"*, and all 11 unit trees passed.

Costs, ledger upper bounds, per arm:

| arm | ran | parsed review | spend | per attempted review | mean wall |
|---|---|---|---|---|---|
| N, plain Opus 5.5 | 11 | 11 | $4.18 | $0.38 | 1.1 min |
| OS, Opus + Sol voice | 11 | 10 | $21.61 | $1.96 | 3.6 min |
| OA, Opus + Astra voice | 11 | 11 | $21.61 | $1.96 | 3.8 min |
| FS, Fable 5.2 + Sol | 11 | 9 | $196.31 | $17.85 | 24.8 min |
| FA, Fable 5.2 + Astra | 11 | 8 | $206.51 | $18.77 | 22.3 min |

The judge never qualified, and the reason is `29`'s rule firing for the first time in a live run: Grok 4.7 labelled
9 reviews, *"The 10th reply came back HTTP 200 with no provider named and no usage, so the send stopped on
E_CSO_PROVIDER_DRIFT, discarded that reply and sent nothing more."* The validation batch needed **100** labels and
the pilot could only ever have given **44**.

The closure is the pattern to copy: eighteen defects (seven from the final code review, eleven from a read-only
review after the merge with main) are published by number, and *"this branch closes the paths that reach them
instead of fixing them"* — `E_RM_CLOSED` refuses *"before they read, write or spend anything"*. Two of the
eighteen are our own disease in someone else's code: *"A keyless run against a stub upstream labels its arms live in
arm.json, so scoring cannot tell stub output from model output"*, and *"A resumed run does not compare the
`--unit-repos` manifest digest, so a rebuilt unit set can reuse the old trees and refusals."*

**Does it apply here?** Twice, and one of them is free. (a) Our skill census is a **tool-call census**: `19` §3
counted `skill://` handles and `SKILL.md` opens over 33 `-iimage` sessions and 5,967 calls and found **0**, with
`111` calls in 26 `-harness-lab` sessions as the positive control. A route that pastes the skill body without a
tool call — `#504`'s slash expansion — is invisible to it, and `omp` has a typed-handle route (`20` §11 records
`session_stop`-era docs and the marketplace; `gaia` v0.27.0's release notes, `29` §4, name *"`/` plus a skill's
name runs that skill"*). So a census that reports 0 must say **which routes it looked for** and how many sessions
it could not read, or 0 is a claim about the counter, not the harness. (b) The reader's AGENTS.md defect is the
one that transfers most directly: our briefs and our `AGENTS.md` are the first thing in a session, and any future
census that keys on "the first user message" will read the wrong text by construction.
**Files**: `tools/skill-census.ps1` (new; or the census section of a report), `HARNESS-NEWS-<date>.md` (a zero
states its routes and its unreadable count). **Instrument**: re-run the `-iimage` census counting three routes —
tool read, `skill://` handle, typed slash — and print `sessions=33 readable=33 routes=3`; today one route exists
and the report says 0. **Cost**: ~1 hour, no model calls.

## 2. `gstack-evals` #504: the counter was the instrument, and it counted a tool call

Merged `2026-11-30T22:48:41Z`, fourteen hours before #466 closed. The claim, verbatim:

> *"Skill-use counts now include Claude Code's own slash-command expansion: a prompt like `/review ...` loads the
> skill with no tool call, so we missed 5 of 30 live /review sessions."*

The rule as implemented is deliberately narrow — all three facts are required: the driver's own prompt starts
with `/<skill>` or `/<namespace>:<skill>`, the main session's first init lists that exact name *"as both a slash
command and a skill"*, and *"a non-error main reply follows"*. *"Tool output, a subagent's init and a mid-prompt
mention never count."* Replay over 44 archived sessions: *"gstack arms go from 25/30 to 30/30, and no-gstack arms
stay at 0/14."* A real-CLI test pins it: `/demo ...` *"sends the skill body upstream with no tool call and records
opened"*, while the same skill without the command stays unopened.

Three gate rules ride along, each one this queue has paid for before:

- *"A malformed or incomplete review-units pass now stops the smoke with `E_TRY_SMOKE`, even though review-units
  itself exits 0 under `--allow-coverage-gaps`"* — a component's success flag no longer certifies the composite.
- *"A keep needs full no-gstack data. Any unscored no-gstack cell makes a win inconclusive"* — a comparison cannot
  be won on a partial control.
- A grid with no scored pair *"keeps its outputs and complete arms, then stops at a new `compare` stage."*

**Does it apply here?** It is the same question our `agentskills.io` entry has been circling: our **60** vendored
skills carry **0** `triggers:` and **0** `allowed-tools:` (re-measured today), so no skill of ours can be routed by
name except through the prompt. #504 says the counter that decides "did the skill reach the model" is not the tool
log. **Files**: the census instrument (as §1), and no vendor file yet. **Instrument**: as §1. **Cost**: none extra.

## 3. `gstack-evals` #506 + `gstack` #4963: the judge panel now needs three provider families and a 15% can't-tell ceiling

Both merged `2026-12-01T06:34:00Z` / `05:49:42Z`, and they are the first change in this queue that treats the
*panel* rather than the judge as the unit of validity:

- *"Judge panels now exclude the judge's entire provider family (plus optional `--exclude-family` labs) and seat
  independent backup families so every panel spans at least three provider families"*, backfilled in deterministic
  order from `x-ai/grok-4.7`, `deepseek/deepseek-v4-pro`, `meta/muse-spark-1.3`, pinned to zero-retention endpoints
  with `zdr: true`.
- *"Calibration fails when more than 15% of items drop as `cant_tell`"* (was 20%), with *"exact `BigInt`
  comparison"*, and every receipt now records an explicit `regime` (`"amended"` / `"legacy"`) so a rule change
  cannot re-judge an old receipt.
- Scoring reports *"the Fleiss, Cohen, and Everitt (1969) large-sample 95% confidence interval for Cohen's kappa
  (`kappa_ci95`)"* — the same interval-not-point discipline `30` §6 asked of our budget line.
- The stated reason is a measured failure mode: *"excluding only the judge's model left just two provider families
  (or let a Google sibling vote on a Google judge), causing frequent ties and allowing one family to lean the
  majority."*
- #506 also un-hid source paths: `blindText()` *"keeps ordinary relative repository source paths readable while
  redacting all absolute filesystem paths"*, because *"broad relative-path stripping hid repository file names
  from code reviewers"* — blinding that removes the evidence the reviewer needs.

`gstack` #4963 mirrors the rule into `/eval-plan`'s own Step 1 text, with exact Stage-0 bounds ($500 or more paid;
smoke strictly under $25) and the explicit freeze: *"plans frozen before 2026-12-01 keep 2 families and 20%"*.

**Does it apply here?** Only as vocabulary today — we run no judged eval. It lands the day we build one, and the
transferable part is the **regime field**: a rule with a date, so old receipts are not silently rescored under a
newer rule. Our `tools/spec-baseline.txt` is the opposite shape (`30` §4: a non-reproducing entry is *"a note and
does NOT fail"*). **Files**: `tools/spec-baseline.txt`, `tools/protocol-check.ps1`. **Instrument**: see §9 item 2.
**Cost**: ~40 minutes, unchanged from `30`.

## 4. `inspect_ai` #6834: a verdict that is not a grade was scored as the grade its first letter spells

Merged `2026-12-01T02:55:47Z`, `fix:` not `feat:`:

> *"With non-empty custom `instructions` and no `grade_pattern`, `model_graded_qa` / `model_graded_fact` read the
> verdict with `DEFAULT_GRADE_PATTERN`, which captures a single `[CPI]` letter. A verdict word that only starts
> with C, P or I is scored by that letter: `GRADE: Cannot determine` and `GRADE: Contradicts the expert answer`
> score CORRECT, and `GRADE: CI` scores C."*

The repair rejects anything that is not a whole grade word (`C`/`P`/`I` or `Correct`/`Incorrect`/`Partial`) and
scores it *"unscored with `reason="grader_failed"`"*. Validation separates the arms: **11 of 27** added tests fail
on main, 16 are controls that pass on both. The PR also names the diagonal case that a regex cannot see: *"An
earlier `GRADE: C` followed by a final verdict that is not a grade (`X`, `7`, empty, punctuation only) is now
unscored, instead of falling back to the earlier `C`."*

This is `29` §1's rule — *"a missing stop field … is `unavailable`, never natural"* — one layer below the judge, in
the scorer. The family now has four members in this queue: an ungradeable reply recorded as `unknown` (#472), a
refusal on HTTP 200 read as an ordinary reply (#472), a frozen detector reading 0 where prose answered (#464), and
now a letter prefix standing in for a verdict (#6834).

**Does it apply here?** Yes, as a rule for `tools/check-skills-spec.py`: it reports an error count, and an error
whose message cannot be matched to a baseline entry is currently *accepted* (`30` §4). The `#6834` shape — a
parser that accepts a prefix of the value it was asked to read — is what a YAML block scalar did to our checker on
2026-11-07 (`07` §9: a `description` parsed as 2 characters and the checker went green). **Files**:
`tools/check-skills-spec.py`, `tools/spec-baseline.txt`. **Instrument**: a fixture skill whose `description` parses
to a value the checker did not measure; the checker must report it, not pass. **Cost**: ~40 minutes.

## 5. `compound-engineering-plugin` #2124 + #2119: an argument nobody read, and a read-back that costs no eval

**#2124** (`2026-11-30T19:30:40Z`) is the day's cleanest statement of the defect our gate has:

> *"`bun run test:skill-eval-cell` and `bun run test:skill-eval-judge` now refuse any argument they do not read.
> Before, they dropped such arguments without a word. In a real run, `"--ref <sha>"` passed as one argv element was
> ignored, so the "pre" arm ran the current worktree instead of the old ref, and the before/after result was wrong
> with no warning."*

The repair is complete rather than local: *"`test:skill-eval-pack` already had this check. It now lives in
`tests/skill-eval-cell/cli.ts` and all three drivers share it. Each driver checks its command line first, before
any workspace or host CLI starts"*, exiting 2 with usage. A disclosed limit survives: *"a value that starts with
`-` counts as a missing value"*. Tests cover the space-joined `"--ref x"` token and fail before the helper existed.

**#2119** (`18:48:51Z`) is a cheap instrument we could run on our own 60 descriptions: *"Fresh agents on several
hosts are shown the edited text and a realistic prompt, without the intended reading, and each says what it would
do. The author compares the answers with the intent. This catches misreadings early and cheaply"* — a soft target
read as a hard cap, an offer read as a mandate. It is explicitly bounded: *"the read-back reports only what agents
say they would do, so it does not replace a behavioral eval and does not count as one."* And its authoring audit
is a null worth reading: about 100 numeric length targets examined via `git log -S`, GitHub, and *"local session
transcripts from Claude Code (234 sessions that invoked plugin skills)"*, conclusion *"There was no such evidence,
so nothing under `skills/` changed"* — and one transcript that *is* a hard-cap reading, with nothing showing the
parent needed what was cut.

**Does it apply here?** Both. (a) Our gate invokes `tools/check-skills-spec.py` and reads its exit code and parsed
JSON; it records neither the argv it passed nor the interpreter that ran (`30` §3's open item). #2124's rule is one
line of code and closes the "a parameter I ignore changes the arm under test" class. (b) The read-back is the
cheapest possible test of the thing `22` §1 measured: an imperative description wins by *"overriding the model's
judgment on every task"*. Reading our 60 descriptions back would show which of them a fresh agent would over-apply,
without a single counted session. **Files**: `tools/protocol-check.ps1`, and a read-back note beside
`tools/spec-baseline.txt`'s two accepted findings. **Instrument**: the gate prints `argv=<...> instrument=<path>`;
a read-back asks one fresh session per description what it would do. **Cost**: ~45 minutes for (a); (b) spends
model calls, so it is a proposed experiment, not this scan's work.

## 6. `gstack` #4965: a local parallel-worker controller with a per-file lane check and queued merges

Merged `2026-12-01T08:33:40Z`. This is the first published implementation of the pattern `harness-lab/docs/PARALLEL-WORKERS.md`
describes from our own side, and it differs from ours in one place that matters:

- *"Every worker runs in its own worktree with explicit tool allowlists or workspace-write sandboxing, per-worker
  spend and timeout limits, durable crash recovery, and queued merges."*
- It *"checks planned-file overlap via `crew/lib/lane-ownership.ts`"* — a **file-level** claim, where our rule is a
  **repository-level** disjointness (*"only on disjoint repositories"*, `AGENTS.md`).
- Defaults: `--max-budget-usd` **$10** and a 1800 s timeout per lane, caps at $10,000 / 21,600 s / concurrency 16;
  `SIGTERM` then a 2 s grace then `SIGKILL` *"across its process group"*; state under
  `$GSTACK_STATE_ROOT/crew-local/<repo>-<hash>/` with `0600` atomic writes under a file lock.
- Unpriced or unset Codex models are conservatively priced at `gpt-6.2-astra` ($8/$40 per MTok) rather than free —
  the "a fallback must announce itself" rule with a number attached.
- Its own documented gap is honest about the limit of the guarantee: *"The `Git 2.20+` prerequisite has no matching
  check in source and stays unverified"*, and the docs-debt table lists five flag families present only in
  `--help`.

**Does it apply here?** As a design to read before our next two-worker window, not as code to take (it is a
TypeScript controller for Claude Code and Codex CLIs; we drive `omp` from PowerShell). Two facts transfer: the
claim unit should be the **file set a worker plans to touch**, which is stricter than "a different repository" and
is what `iimage`'s `PLAN.json` already carries in `files` (71 rows); and the *merge* is a queue rather than a race,
which is the second lock `PARALLEL-WORKERS.md` records as still open. **Files**: `harness-lab/docs/PARALLEL-WORKERS.md`
(note only), `run-plan.ps1` (proposal, other repo). **Instrument**: before a two-worker window, intersect the two
rows' `files` arrays; a non-empty intersection refuses the second claim. **Cost**: ~20 minutes for the check once
the field is trusted; nothing today.

## 7. Smaller movements, each one rule

- **`gstack` #4932** (`2026-11-30T18:57:31Z`) — on a safety-check change, *"a clean review pass now asks for the
  second-model review before it says review is done"*; before, the planner printed `next=done` and the release
  record refused to be written, so *"both bugs stalled a real release … which had to be finished by hand."* Same
  PR: *"a CRITICAL testing finding on a test file the change leaves alone is a blocking defect"*. Its own ruled
  note discloses the stand-in: *"the broken-test rule uses whether a test file is in the diff as a stand-in for
  'this test fails'."* The rule: **a step that certifies work must be ordered after the work it certifies** — and
  `mattpocock/skills` **#1478** (`2026-11-30T22:42:01Z`) is the same defect in a skill's prose: `implement` called
  `code-review` before committing, and *"`code-review` diffs `<fixed-point>...HEAD`. That diff only covers
  committed work, so the review saw nothing."* Fixed by reordering, with the tempting fix refused *"on purpose"*
  because it *"changes `code-review` for every caller"*.
- **`gstack` #4973** (`2026-12-01T11:35:52Z`) — the prompt router read pasted text as an instruction: *"Pasted PR
  titles, descriptions, diffs, commit logs, and blockquotes no longer count as fix requests or test-check
  instructions"*, `pull request` normalises to `pr`, and ties prefer read-only skills over edit-making ones. For
  us: a brief that quotes an issue can trip a router, and the cost of the fix is stripping before scoring.
- **`gstack` #4964** (`05:09:58Z`) — the front page drops the loss bullet: *"Removes the 'No gain in fix rate'
  bullet from the Measured section"* (`58` fixed with gstack against `61 of 99` without, `−4.0, 95% range −11.0 to
  +2.2`). The eval and every result stay linked, and *"We delete what loses"* stays. Recorded, not judged: the
  front page now carries three wins and a link; the loss is one click away.
- **`gstack` #4957** (`03:38:48Z`) — `docs/skills.md` gains an **Evidence** column *"filled from the recorded test
  results"*, plus a page listing deleted skills with the numbers behind each cut, and *"`bin/gstack-inventory
  --check` now fails when either page falls behind the recorded test results."* A documentation page that cannot go
  stale silently is the shape our README report table does not have.
- **`gstack` #4962** (`04:34:58Z`) — a team spend playbook: *"list price only"* because *"a bring-your-own-key or
  subscription route bills little or nothing and hides real spend"*; warnings at 75% and 100%; a daily audit that
  flags *"threads that reread far more than they write"* with cache reads kept apart; and a *"blind self-review by
  two or three model families, read-only and capped at $15"*. Run live against 13 threads.
- **`vercel-labs/skills` #2869** (`06:22:20Z`) — `skills update` now warns when upstream content a security audit
  flags is about to land: `[SKILLS_AUDIT_FLAGGED] Security audits on skills.sh flag alpha: Gen: high risk, Socket:
  2 alerts`, *"medium risk or higher, or any Socket alert"*, private and unconfirmed repos never sent, and *"A
  failed or slow audit request is skipped. It never fails an update"* — right for a notice, wrong for a gate
  (`30` §3's rule).
- **`inspect_ai` #6840** (`2026-11-30T19:08:25Z`, **breaking**) — appending a scorer could change the epoch reducer
  under old results, so *"a custom mean converter or an `at_least` threshold can give the new scorer an accuracy of
  1.0 on append and 0.0 on recomputation"*. Now a conflicting append raises. A number that changes when the same
  data is recomputed is the measurement analogue of a non-repeatable test.
- **`g-harness-evals` #680** (`2026-11-30T17:16:04Z`) — *"When the last pull from a Ubicloud VM can't read a ledger
  in full, the VM is now kept rather than destroyed, so its spend can't be undercounted. A resumed shard now books
  its whole lease before another fan-out can claim that room."* Operator rule stated: *"never resume one shard from
  two places at once, and resume at the same `lease_usd` as the launch it continues."*
- **`gstack-evals` #502** (`18:41:18Z`) — live smoke runs *"hit transient 402 `E_ALLOWANCE` refusals when parallel
  specialist subagents overlapped reservations milliseconds before an earlier call settled, leaving headroom unused
  while killing specialists"*, and the grid then ran out of disk on 1.34 GB unit trees. Fix: an opt-in
  `reservationWaitMs` queue, tree cleanup, *"and propagates `cost.refused` onto `ArmSession.refused` so smoke
  rejects sessions with proxy refusals as `E_TRY_SMOKE`."*
- **`gstack-evals` #508** (`09:14:53Z`) — an *"opt-in `strictExposure` requiring active hook or skill execution
  rather than passive pack presence, while keeping the frozen default `exposure()` unchanged"*, because *"the legacy
  `h2h` bug exposure detector counted an installed pack as exposed even when no hook or skill fired."* That is the
  half `30` §1's pilot table could not show: agent-skills read `10/0` (installed, never ran) under the old rule.
- **`amd/gaia`** — 100 commits (API page cap), swept from titles, not read; nothing in the titles names the
  harness-improvement claim this queue tracks. No claim made.
- **`cursor/plugins`** — a catalogue addition (Ploid, #1387) and a **revert** of the Jobber entry (#1386, `17:11Z`)
  eight days after it merged. A marketplace entry is reversible work; the plugin model is unchanged.

## 8. People

Two rows read: the Torres row (product) and the Willison row (instruments). Ball and Doshi were checked and did
not move (§10).

**Teresa Torres** (question: *how does she test assumptions cheaply?*) — **moved, and does not answer the
question, for the second time.** In-window: *"Chs. 12 & 13: Managing Discovery Cycles & Showing Your Work"*
(2026-11-30) and *"Clarity: All Things Product podcast"* (2026-12-01). The first is a book-club reading guide for
*Continuous Discovery Habits*' fifth anniversary — chapter list, preview videos, *"Individual and team discussion
questions"*, *"Team exercises"*, *"Additional reading"* — with no measurement and no experiment design. `19` §10
recorded the same shape (a workflow shipped as a plugin). **What it would change here**: nothing directly; the
useful observation is structural — a practitioner with a book to promote produces **guides**, and a scan that
keeps asking her for an instrument will keep getting syllabi. The row stays open as a partial.

**Simon Willison** (question: *any new instrument — a test, a trick to make a failure visible?*) — **moved, and the
answer is no, but the tool is instructive.** *"Week Progress"* (2026-11-30T19:57:27Z), tagged Tool: *"my Anthropic
subscription limits reset every Wednesday at 11am, but Claude Code reports quotas in terms of percentages. I'm
currently 72% of the way through my allowance and it's Monday at 2:30pm — so I built this tool to visualize my
progress through the week as a percentage that I can compare with my Anthropic allowance."* It makes a **rate**
visible against a **meter**, which is the shape `30` §6 asked of our budget line and the shape `#4962` (§7) ships
for spend. It is not an instrument for a failure: it tells you how fast you are spending, not whether the work was
right.

## 9. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | The gate fails on absence and counts its arms (`15`'s sixteenth day; `#502`'s enumeration) | `tools/protocol-check.ps1` | `-Repo <empty dir>` must exit non-zero; it exits **0** today | ~1 h |
| 2 | An allowlist entry expires; stale fails, not notes (`#489`; fourth day) | `tools/spec-baseline.txt`, gate | a third entry quoting a string the checker never prints must fail the gate | ~40 min |
| 3 | The receipt names the instrument: path, argv, sha, verdict (`#2124`, `30` §3, §5) | `tools/protocol-check.ps1` | shadow the checker on `PATH` with an `exit 0` script; the gate must not go green | ~45 min |
| 4 | A zero states its routes and its unreadable count (`#466` §1, `#504`) | census instrument, report template | the census prints `routes=3 sessions=33 readable=33`; today it counts one route | ~1 h |
| 5 | An unreadable value is never a pass (`#6834`'s `grader_failed`, `07` §9's 2-character description) | `tools/check-skills-spec.py` | a fixture whose `description` parses to something the checker did not measure | ~40 min |
| 6 | Every detector gets a good input and a bad one (`#485`'s grader pair) | `tools/fixtures/good-skills/` (new) | the checker runs against both trees; today only `bad-skills/` exists | ~1 h |
| 7 | A refusal names its scope and a stop is visible (`#475`, `30` §1 item 4) | `run-plan.ps1:1566` (proposal, other repo) | resume a copy of real records with one already-open row; the run finishes the rest | ~2 h |

Items 1-3 and 5-6 are one file's worth of work plus one fixture tree and should land together; item 2 is its
fourth day on this list. Item 4 is today's new entry and the only one whose *instrument* is the report itself —
it is what keeps a measured 0 from being read as "the harness does not use skills". Item 7 is another
repository's script, so it is a proposal here.

## 10. Checked, nothing moved

| source | state |
|---|---|
| `kunchenguid/no-mistakes` | **zero commits**; release still v1.111.0 |
| `anthropics/skills` | **zero commits**; pin `683bc88e` (2026-10-05) unchanged, still 6 past |
| `addyosmani/agent-skills` | **zero commits**; pin `1401c8b` (2026-10-03) unchanged |
| `obra/superpowers` | **zero commits**; pin `8ca22db` (2026-09-25) unchanged, still unregistered |
| `agenthooksprotocol/agent-hooks-protocol` | **zero commits**; `turn.finish.before` still observation-only |
| `dsifry/harnesseval` | **zero commits**; still nothing after 2026-10-27 |
| `asmartbear/asb-skills`, `ai-evals-course/evals-skills`, `prime-radiant-inc/superpowers-evals`, `prime-radiant-inc/smevals` | **zero commits** each |
| `agentskills.io` specification | **re-fetched, unchanged, and dated** — `dateModified 2026-08-04T22:53:14.470Z`; `description` *"Max 1024 characters"*, *"Keep your main `SKILL.md` under 500 lines"*, `compatibility` max 500. Its docs index now lists `skill-creation/optimizing-descriptions.md`; not read, no date claimed |
| Thorsten Ball (`ampcode.com`) | **no in-window post** — the news index's newest entries are *"Stick a Fork in It, It's Done"* (2026-01-13) and *"TODOs Are Done"* (2026-01-12); the dated artefact about a loop's stopping conditions remains his 2026-02-05 "Feedback Loopable" and Amp's "Bye Bye, Dial" (2026-11-12) |
| Shreyas Doshi (`shreyasdoshi.substack.com`) | **no movement** — free feed's newest item is 2026-10-01 |
| Martin Fowler (`martinfowler.com`) | **no movement** — feed `updated` still 2026-11-20T13:38 −05:00 ("Fragments: November 20", read in `30`) |
| Kent Beck (`tidyfirst` / `newsletter.kentbeck.com`) | **not read** — no in-window item surfaced; no claim made |
| `latent.space`, `reforge.com`, `svpg.com` | **checked, nothing in-window on their rows** — no new dated item fetched today |
| `newsletter.pragmaticengineer.com` | **no movement in-window** — newest feed item still 2026-11-25T17:31Z (read in `27`) |

## 11. Measured here today: the gate is on day sixteen, `omp` is 19.4.0, and our own driver's preflight was quoting a vacuous pass

Run in-window, on our own surfaces only. `iimage` and `local-llm-lab` were read, never written.

- **`tools/protocol-check.ps1 -Repo <empty %TEMP% dir>`**: `ok no notes/ directory`, `ok no spec checker`,
  `ok no dashboard`, then `protocol: all checks passed`, **exit 0** — sixteenth consecutive day of `15`'s finding,
  and the file has not moved since `4f7bed2` (2026-11-09).
- **`tools/fixtures/`** holds one directory, `bad-skills`. **`tools/spec-baseline.txt`** holds **2** accepted
  entries, both dated 2026-11-08, and its own header still says a non-reproducing entry is *"a note and does NOT
  fail"*.
- **`omp --version` reads `omp/19.4.0`** (was 19.3.0 on `30`). Neither `~/.omp/agent/hooks` nor
  `~/.omp/agent/extensions` exists: **zero** hooks, **zero** extensions.
- **Vendor tree**: **60** `SKILL.md`, all three pins match by content (`agent-skills 1401c8b`, `anthropic-skills
  683bc88`, `superpowers 8ca22db`); frontmatter `description` totals **20,445** characters, max **1,068**
  (`anthropic-skills/skills/claude-api`), **8** over 500, **0** `triggers:`, **0** `REQUIRED`.
- **`iimage` moved, and the movement is this week's theme in our own code.** `scripts/run-plan.ps1` head is
  **`5eb48e6`** (2026-11-29, `0.194.5`), *"preflight quotes the gate's own failure line, not a vacuous pass"*. Its
  commit body is the sharpest local instance of §1's family:
  > *"The three trash gates print 'gate: the behaviour is not proven - exit 0, the test is not named, 0 passed',
  > which contains no FAIL token - so the evidence quote fell through to the last line and preflight cited 'test
  > result: ok. 0 passed' as the reason a row was released."*
  and a second defect in the same nine lines: *"The split was wrong too: `` `r?`n `` is three literal characters,
  so the text was never split and the search ran over one blob."* So our driver released a row on a quote of a
  vacuous pass, for as long as that path existed.
- **`iimage` is live**: `docs/PLAN.json` holds **132** tasks, **131** `done`, **55** `claimed`, and now carries
  `evidence` and `discovered` beside the old fields; `logs/` holds **131** `plan-*.log`, **61** carry a `TIMEOUT:`
  line, **0** carry `session exited`, so the abnormal-end population is unchanged in size and still unclassified —
  `run-plan.ps1:1566` still returns `"session exited $($process.ExitCode)"`.
- **`image-models-20261020` was not re-read today**, and no claim is made about it. Nothing in this scan's
  findings names a file there that `07`-`30` does not already propose; the comparison this report leans on is
  `iimage`'s driver, above, because that is the instrument today's sources are about.

---

**Correction policy**: claims above are dated by GitHub commit or merge time, by the page's own date, or by the
local command that produced them. Anything inferred rather than observed is marked; nothing in this report was
measured by running a model, a third-party tool or a benchmark.
