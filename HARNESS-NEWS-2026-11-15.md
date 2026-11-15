# HARNESS-NEWS-2026-11-15 — our gate says "all checks passed" on a repository with no instruments, and two other harnesses shipped the rule that would catch it

**Scanned 2026-11-15**, window = `2026-11-14T16:15Z` → `2026-11-15T16:15Z` (since `14`'s last push).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over GitHub's REST API, `curl` over `agentskills.io`, the `read` tool over
`lucumr.pocoo.org`, `thorstenball.com`, `ampcode.com` and `granary`-less `ampcode.com/chronicle`, `omp --version`, `omp read
omp://hooks.md`, `git log`/`grep`/`sed`/`head`/`fd` over this repo and `C:/Users/kevin/.omp/vendor` (read only), one
`git -C C:/Users/kevin/iimage log`/`show`/`sed` of `scripts/run-plan.ps1` (read only), and **one `powershell -File
tools/protocol-check.ps1 -Repo <temp dir>` against a throwaway copy of the gate** — measurement of our own instrument, no
third-party code. Nothing written outside this repository.

Previous: `06`–`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our protocol gate could
not fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts), `11` (a published eval
found its own images leaking the answer through git), `12` (three of four eval stages stopped for *supply*), `13` (a decision
router cost 29.7% more, and caching was proved not to be why), `14` (two harnesses found the gate defect from opposite signs).

**Today's headline is our own gate, and it is not the defect `08` recorded.** `08` measured a gate that read the checker's
prose and called `Pass` on it. That was fixed. What is still there is the third sign of the same disease: **every one of the
gate's three arms passes when its instrument is absent.** Measured this morning on a throwaway copy with no
`tools/check-skills-spec.py`, no `dashboard.html` and no `notes/`:

```text
ok    no notes/ directory in this repo
ok    no spec checker in this repo
ok    no dashboard in this repo
protocol: all checks passed          exit=0
```

That is an empty repository graded green. `08`'s fix made the gate judge a checker that runs; it never asked whether the
checker is there. The same window produced the rule that closes it, from two unrelated directions: `gstack-evals` #350 makes a
CI test **recount every published count** from the frozen data it came from, and our own plan driver shipped `0.143.0`
(`doc-counts.ps1`) which **fails naming the file, the line, the number claimed and the number measured**. And the day's
largest item is the eval we keep answering by taste: a preregistered head-to-head of **six agent skill packs against plain
Claude Code**, built so the lab's own pack can lose.

## 1. `tools/protocol-check.ps1` passes on a repository that has nothing to check — measured, all three arms

The three `Pass`-on-absence branches, read at `4f7bed2` (2026-11-09) and unchanged in the window (`git log -- tools/` shows
only `aae1a7b`, the dashboard commit, after it):

```text
tools/protocol-check.ps1:40   if (-not (Test-Path -LiteralPath $spec))    { Pass 'no spec checker in this repo' }
tools/protocol-check.ps1:93   } else { Pass 'no dashboard in this repo' }
arm 1                          'no notes/ directory in this repo'
```

Each line is defensible in isolation — a gate that hard-fails on a repo without a dashboard cannot be shared — but this
repository is *defined* by having all three, and the gate cannot tell "this repo does not use that instrument" from "the
instrument was deleted". The run above is the known-bad case the README's rule 7 demands: a checker must catch one
known-bad case, and here it is a whole-repo one, reproducible in seconds, with no fixture to build.

Note what did *not* need fixing: `Fail` on a missing python interpreter (line 42), `Fail` on unparsable JSON (line 51), `Fail`
when the known-bad fixture is absent (line 85, *"a checker that has never failed reads green when it has checked nothing"*),
and the `-SpecRoot` correction of 2026-11-09 that stopped calling a correct baseline stale. The remaining hole is absence,
not execution.

- **Applies here:** this is the third sign of the class `08` opened and `14` found twice elsewhere. gstack **#4348**
  (2026-11-13T23:46Z) failed a *green* test it never ran; `agent-skills` **#786** (2026-11-14T04:26Z) passed a gate over a real
  violation; ours passes a gate over *nothing*. All three are "the check did not execute and the result was still read".
- **Which file changes:** `tools/protocol-check.ps1` lines 40 and 93 — absence of the instrument this repo ships must be a
  `Fail` with the path named, and `tools/spec-baseline.txt`'s header is where the rule belongs ("a gate states the
  instrument it found and the count it judged against").
- **Instrument + cost:** the run above, as a `tools/fixtures/` case: copy the gate into a temp repo, require exit 1 and the
  word `FAIL` naming `tools/check-skills-spec.py`. Seconds, no inference, no new dependency. It is also the one item today
  whose fix is three lines.

## 2. Two harnesses shipped "recount the published number" in the same window — and it fails naming the line

**`garrytan/gstack-evals` #350, merged 2026-11-15T08:35:53Z** — *"Keep frozen data files under wiki/plans out of model
review"*:

> *"These data files leave model review because a CI test recounts every published count from them."*

The mechanism is a policy file read **from main only**, so a branch cannot exclude its own files: `review_exclude_paths` holds
exactly three git globs (`wiki/plans/*/*-frame.json`, `*-repos.json`, `*-licences.json`), and
`tests/ci/review-exclude-policy.test.ts` asks git which paths they match against *"a scratch repository of near misses"* —
other folders, a nested post folder, `.gz`, `.jsonl`, `.ts`, `.py`, `prereg.json`, `README.md` — and fails on any match
outside `wiki/plans` or on anything that is not a `.json`. Widening a pattern to `wiki/plans/**/*-frame.json` or
`**/*-frame.json` also fails it. Measured effect on #349: reviewers' diff falls from **4,785,015 bytes to about 1.15 MB**
(7 files, 3,497,262 bytes leave) because gstack hands one reviewer 2 MB at most.

**`C:/Users/kevin/iimage` `83bc7df`, 2026-11-14 11:48:38 −08:00, version `0.143.0`** — our own plan driver, in the window:

> *"scripts/doc-counts.ps1 runs the suite once, sums the three `test result:` lines and reads every count the documents state
> about them — the total, the unit binary, each file in tests/ — failing with the file, the line, the number claimed and the
> number measured. … Measured: 514 across three binaries (503 + 6 + 5, 2 ignored not counted), 4 claims agree; README's 514
> edited to 342 fails at README.md:1810 with MEASURED 514 (-172) and exits 1."*

And the line that makes it a gate rather than a script: *"scripts/run-plan.ps1's per-task gate hands it the transcript cargo
just printed, so no second run"* — the third state is solved by refusing to pay for it twice. `test-doc-counts.ps1` then
proves the **claim/record** distinction on fixtures: *"a `- done (0.x.y)` bullet, a quoted sentence, a dated research note and
docs/RESUME.md are records, not claims about this tree."*

- **Applies here:** this repository is prose full of counted claims, and `14` §11 item 6 already caught one drifting —
  `compare 1401c8b8...main` reads **210 commits / 134 files** today against the **803 commits** recorded on 2026-11-06 for
  the same pin, so the number is not stable across an upstream rewrite and cannot be compared year to year. Two of today's
  own claims are the same shape: `SOURCES.md` says the pins are "a git clone pinned by a sha written in prose", and this
  report's own drift numbers are computed by hand.
- **Which file changes:** a `tools/recount.py` beside `tools/check-skills-spec.py`, invoked from `tools/protocol-check.ps1`
  as a fourth arm, reading the four numbers that recur across reports (vendor HEAD vs prose pin per pack, `SKILL.md` count,
  `spec-baseline.txt` entry count, `omp --version`) and **failing with the report name, line and both numbers**. Rule 7's
  known-bad case is free: the 803.
- **Instrument + cost:** one script, four `git rev-parse`/`fd` calls and one `omp --version`. Under two seconds, no
  inference; the only cost is that a report quoting a number must now quote a *recomputed* one.
- **Caveat the sources themselves state:** #350's recount test *"is not in this tree. It arrives with the first pull request
  that adds such files (#349)"* — the exclusion was merged before its stand-in, and the PR says so rather than implying it.

## 3. `gstack-evals` #349 (preregistered 2026-11-15T12:53:40Z): six skill packs against plain Claude Code, built so gstack can lose

The preregistration and keyless harness for a head-to-head of **gstack, Superpowers, agent-skills, GSD, pstack and tstack**
against plain Claude Code, all on **Claude Opus 5.5**, on real bug fixes each project's own hidden tests score. *"It serves
the repo's goal of measuring whether gstack helps, built so gstack can lose: the result is published whichever way it lands,
and a gstack tie with plain Claude Code on ordinary bugs takes the generic-coding gain claims out of gstack's README and
docs."*

The frozen design, in the order it matters to us:

1. **Seven arms, one model, one task text, one machine, one allowance**, each pack *"installed at a pinned commit the way its
   README says and started with the command its own docs name. No arm gets a pack-specific unattended setting."* The install
   recipe is the pack's, not the lab's — which is the difference between measuring a pack and measuring a paraphrase of it.
2. **Two unit classes:** ordinary fixes from SWE-bench-Live MultiLang (newest first from March 2026), and breadth units mined
   for this eval — security fixes from reviewed advisories, and *"bugs only a real browser shows"*. **Repositories of the
   packs under test and of the project owner are excluded before any draw**, and only permissively licensed ones qualify.
3. **The primary outcome needs no judge:** *"a verified-correct fix: the hidden fail-to-pass tests pass and no test that
   passed before breaks. No model judges anything."*
4. **Twelve primary contrasts** (gstack against each other arm, in each class) *"under one Holm family, with a
   repository-clustered McNemar test, 95% intervals and the smallest detectable difference stated in advance."*
5. **Exposure sits in the same row as every verdict**, and *"a pack whose procedure ran in under 80% of its sessions is
   reported as not exercised as designed."* This is the rule `08`–`10` were missing: the scorecard's transferable result was
   **0 skill opens in 363 trials** without a push.
6. **A decision table** mapping each way the result can land to what happens to gstack — *"the result decides whether gstack
   builds the ledger…"* is #348's version of the same device.
7. **A sealed pilot with frozen responses to every reading, then the confirmatory run**, and **terms.md records the outside
   terms read at freeze.**

Money, stated before any call: *"h2h-smoke $85, h2h-pilot $383, h2h-opus $2,128, h2h-qa $61, h2h-pony $288, h2h-labels
$40, h2h-vms $480 … Total $4,835 central, $8,881 at caps."*

- **Applies here:** this is standing question 3 answered as a procedure, over exactly the artefacts we vendor — two of the
  six packs (`agent-skills`, `Superpowers`) are in `C:/Users/kevin/.omp/vendor`. We have never measured whether either
  helps, and `docs/EVAL-CELL.md` still does not exist. Two parts are liftable *now* at zero model spend: the **exposure
  detector** (an assertion that the skill's procedure ran, in the same row as any claim), and the **decision table** (write
  down what a null result would change *before* running).
- **Which file changes:** `docs/EVAL-CELL.md` (new) carrying the seven fields — arms, pin, unit class, primary outcome,
  judge-or-no-judge, exposure rule, decision table; `SOURCES.md`'s own surface table gains "no pack has a measured effect".
- **Instrument + cost:** not runnable on this box as designed ($4,835 central, Docker, 4 VMs, paid models; and the lab's
  fixed runners forbid concurrent inference). The cheap half is: for one task, log whether the named skill was opened, and
  print it next to the outcome. That is a grep over a transcript, and it is the half that killed the last three eval stages.
- **One disclosed weakness, from the same PR:** the exposure detector *"lists tracked base files, so a repo that already
  commits .planning/quick or .planning/debug counts for GSD"*, deferred with a **condition on the results branch's first
  commit** rather than waved through: *"The Captain's go for any paid call waits for that commit's sha with green CI and no
  prereg digest or frozen number changed."*

## 4. `garrytan/gstack` #4375 (merged 2026-11-15T02:11:18Z): `/plan-eng-review` is back, and nothing in the eval lab asked for it

`08` recorded the retirement: #4108 cut `/plan-eng-review` after an eval reported **7.1× cost for +2.8 points inside a CI
that could not detect 10**. `10` recorded that the same eval's own pages said *"no skill effect was measured"* (no gstack
arm) and that exposure was **0 of 18**. Today, the restore:

> *"`/plan-eng-review` is back as its own command on every host that had it before #4108, and architecture-review requests
> route to it again. Why: many people run it on its own (Garry, 2026-11-15), and cutting it took that away."*

Three things are worth taking, and none is the command:

1. **The reason is usage, not evidence** — a dated product judgement (*"Garry, 2026-11-15"*) reopening a decision an eval had
   closed on *cost*. `/investigate` stays retired *"through the same mechanism"*, so the two cases now differ by a judgement
   recorded in a PR body, not by a measurement.
2. **The restore had to re-write the retirement's own tests** because the cut deleted them: *"The one RH-1 hunk replaces the
   retirement tests in `test/retired-skills.test.ts` with restore tests"*, and the paid standalone cases
   (`plan-eng-plan-mode`, `plan-eng-finding-floor`, `plan-eng-review-artifact-full`, `carve-section-loading-plan-eng-review`)
   *"stay deleted"*, with `plan-eng-multi-finding-batching` out of the weekly run.
3. **The exempt list became a list of two jobs:** *"`RETIRED_SKILLS` no longer drives the autoplan sibling. A new
   `AUTOPLAN_SIBLING_METHODOLOGIES` list … makes `gen-skill-docs` emit the same render twice on external hosts"* — a
   retirement flag was silently doing double duty, the name-vs-behaviour confusion `docs/PARALLEL-WORKERS.md` warns about.

- **Applies here:** our equivalent flag is `tools/spec-baseline.txt`. Its header already knows the hazard — *"If an entry
  stops reproducing … the entry then has to be deleted, otherwise a future regression would be silently accepted"* — but it
  has no *restore* state: an accepted violation is a mute that only deletion lifts, and deletion is *"a review action"* with
  no test that the violation is still the same violation. gstack's restore is what an accepted-finding's exit looks like:
  a diff that replaces the acceptance test with the opposite test.
- **Which file changes:** `tools/spec-baseline.txt` (a `restored <date>` line, and the gate announcing it), plus
  `tools/protocol-check.ps1`'s stale-entry note, which today only *asks* for deletion.
- **Instrument + cost:** the fixture already exists. Feed the checker a root where the `description` violation is fixed;
  the gate must print that the entry was restored rather than "no longer reproduces". Minutes.
- **Release state to keep honest:** `v1.99.4.0` is published (2026-11-15T01:08:54Z) and the `v1.99.5.0` stamp merged at
  02:31:11Z — the stamp-ahead-of-release-page pattern `14` §1 resolved in favour of the release landing later.

## 5. `gstack-evals` #347 (2026-11-15T08:23:56Z) and #335 (2026-11-14T17:24:33Z): two stages reported as *not run*, with the supply measured

#347 is the design-plan-review eval reported as an **incomplete run**: *"eleven launches stopped in the code that starts a run
and no review session ran, so plan-design-review is untested. … The verdict is FIX-METHOD on supply."* Supply as measured at
the last launch: **21 eligible apps, 5 sessions, 1 qualified.** Two bugs were found *after* the run, at the tag
`design-eval-launch-11`: *"a recipe check that rejects port strings for a field nothing reads, and a sandbox that was never
created counted as an audit failure"* — and the PR states the consequence plainly: *"Because of the first, supply wasn't
measured fairly."* What a future attempt must prove: *"starting with a supply screen that spends nothing."*

#335 is the office-hours founder eval's stage 1, and it is the sharper lesson, because the numbers look like a result:

> *"Plain Opus 5.5 never let the simulated founder answer before advising, in 69 of 69 sessions, and almost never named the
> first customer or offering the founder's evidence supports (1 of 69, then 0 of 69 on the rerun). Given every fact up front,
> it named one in 96% to 98% of sessions."*

That contrast is exactly the kind of finding a scan wants to quote — and the PR refuses it: *"The instrument failed for two
reasons. The simulated founder volunteered facts and failed its audit … The procedure check read office-hours as exposed in
0 of 18 sessions on both smokes, the second time because a repair sentence we wrote told the skill to take its own
recommended option at every decision, so it stopped giving the founder a turn. … The verdict is FIX-METHOD on the instrument,
with no CUT-CANDIDATE. No comparison ran, so nothing here says whether office-hours helps."*

- **Applies here:** two of our three standing questions have been "answered" by reports whose stages stopped, and the honest
  form is a row that says **untested with a measured supply**, not a verdict. `SOURCES.md`'s scan log already does this for
  sources; `PLAN.json` does not for tasks, and `run-plan.ps1` folds an interrupt, a halt and a failed suite into one string
  (`14` §12), which is the same collapse at the driver level.
- **Which file changes:** `docs/PARALLEL-WORKERS.md` (a stopped task records *why*: supply, instrument, or effect — and a
  supply number), `scripts/run-plan.ps1` (outcome codes, in iimage; read only from here).
- **Instrument + cost:** the driver already writes a ledger row per task; classifying the existing rows by hand once would
  show whether any of our "blocked" outcomes were instrument failures. No model calls, one pass over the ledger.
- **Also from #347, a measurement-method detail worth copying:** the eval's code *"is not merged and stays at the tag
  design-eval-launch-11"*, so the report is reproducible from a tag while the lane stays out of main.

## 6. `amd/gaia` #8223 (2026-11-15T04:43:05Z): a loop state that neither counts an attempt nor ends — now stalled after ten

> *"A background goal that only ever asks to check back later is now marked stalled after 10 check-backs in a row, with the
> agent's last reason, instead of running until the hourly cap."*

The mechanism is the finding: *"Ending a run with `set_loop_state('scheduled')` holds the goal without counting a try, which
is right for work still under way, but nothing limited how many times in a row it could happen. On a local model, or with no
monthly spending limit, the spending check never stops it either, so a goal stuck waiting on something that never finishes
ran every time it woke, indefinitely."* The fix is a `check_backs` column, `GOAL_MAX_CHECK_BACKS = 10`, a `Stalled:` note on
the existing `failed` status (*"so the Goals page and API need no change"*), and three rules that keep it a count rather
than a timer: an unfinished run ends the row, alternating is still bounded by the 3 tries, and re-queueing clears the counter.

Evidence, before and after, 11 wakes on a stubbed relay:

```text
===== main =====     wakes due: 11, runs: 11, status: queued
===== this PR =====  wakes due: 11, runs: 10, status: failed
note: Stalled: checked back 10 times in a row without finishing. The last check said: the export is still running
```

- **Applies here:** our driver's stop conditions are the task clock and the ledger's attempt count — and `14` §12 records
  the clock *"is not a verdict on the work"* in its own timeout message. A wake that neither finishes nor fails is the
  unattended loop's characteristic hang, and our `PLAN.json` has a status enum, not a reason taxonomy: "waiting" and
  "stuck waiting" are the same row.
- **Which file changes:** `scripts/run-plan.ps1` (a consecutive-deferral counter per task, cleared by a real attempt);
  `docs/PARALLEL-WORKERS.md` (the rule and the number).
- **Instrument + cost:** the ledger already has timestamps; counting consecutive rows of one task with no branch commit is
  a `jq`/PowerShell pass with no inference. The known-bad case exists in `PLAN.json` if any task has been claimed twice
  without a diff.

## 7. `amd/gaia` #8109 (2026-11-15T01:18:07Z): an answer that claims "every one" is checked against what was opened — and the check stays quiet when it cannot know

> *"Asked to inventory 1000 files with file tools only, the agent opened 93 of them, filled in the rest from searches and
> listings, and answered 'I read the actual content of every one'. GAIA showed that answer as is, so the user had no reason
> to doubt hundreds of wrong rows."*

The guard keeps the answer's text and adds a closing note, and it is worth reading for its **three quiet conditions**, which
are the design: *"The check stays quiet when a script or indexer ran (it could have read them all), when the answer gives no
count to compare against, and when at least half the files were opened."* Ambiguity also silences it — *"Another number in
front of the claim in the same sentence makes it ambiguous, so it is skipped"* — and the outcome is a status, not a
correction: *"The note is a closing caveat (`completion_gaps`), so the turn's status is `incomplete`; no correction is sent
to the model, which would only start hundreds of reads."* Validation is a replay: *"Replayed over every recorded run of the
long-horizon ladder, it fires on that run only"* — a false-positive rate measured against history rather than asserted.

- **Applies here:** every one of our reports makes claims of the form "read", "checked", "zero commits" and "unchanged".
  The evidence exists (`gh api`, `git rev-parse`), so the instrument is a *claim extractor over prose compared with recorded
  tool calls* — and #8109 shows the discipline that keeps it usable: a count to compare against, a quiet case for "could
  have", and an `incomplete` status rather than a rewrite.
- **Which file changes:** `tools/recount.py` (§2) is the same instrument with one extra rule: a claim in a report must be
  traceable to the command output it came from, or be reported as `unverified`.
- **Instrument + cost:** for one report, list the sentences carrying a number and mark each against today's command output —
  about an hour by hand, and it is the honest cost of the 803-style drift; automating it is §2's item.

## 8. Amp, "Bye Bye, Dial" (published 2026-11-12T17:14:44Z): the tier ladder is withdrawn for an explicit selector, and the switch is priced

The harness company whose co-founder writes this queue's loop notes removed its four modes (`low`, `medium`, `high`, `ultra`)
and shipped a model selector with mid-thread switching:

> *"In January we explained why Amp does not have a model selector. In July we then shipped the Dial so you could focus on how
> hard a task is instead of thinking about model names and version numbers. And it worked: when we changed the default model
> behind the Dial, nobody complained. But then we added the ability for Amp to bring your own subscriptions and keys … That
> changed what the selected model does. Not only is it what produces the tokens, but it also started to decide who gets
> billed."*

Two consequences any harness with a tier ladder should copy verbatim:

1. **A tier is not a model; it is a model plus its own prompt and tools.** *"You pick the model, and we build the harness
   around it: each model in the selector gets a system prompt and tools optimized for it, and both switch when you switch
   models in a thread."* An escalation that swaps the model and keeps the prompt is measuring a hybrid nobody optimised.
2. **Switching costs a cache rewrite, and they say so:** *"Prompt caches belong to one model, so the new model reads the
   whole thread uncached, and the first message after a switch costs more."* Also disclosed: the old modes were
   `low: GLM-5.3-Flash`, `medium: Claude Opus 5.5`, `high: GPT-6 Astra`, `ultra: Claude Fable 5.2`, and *"A thread that
   started in `high` continues on the model it ran."*

- **Applies here:** this is standing question 1's residual — *when* to escalate a model tier — arriving as a product
  retreat, and it lands on `config.yml`'s `retry.fallbackChains`: a fallback that silently changes model both loses the
  cache (measured, `14` §4, GAIA #8195) and changes the prompt/tool pairing. Our ladder is `smol`/`plan`/`default`/`slow`
  with flash fallbacks; nothing states what a fallback does to the harness around the model.
- **Which file changes:** `C:/Users/kevin/.omp/agent/config.yml` (a fallback names the prompt/tool caveat, or the chain
  stays same-family), `AGENTS.md`'s model-roles paragraph (a switched model loses the cache, so a fallback is a cost event).
- **Instrument + cost:** count fallback events in a session's usage output over a week and price the cache rewrite; that is a
  log read, no inference. **Not measurable here today** — no session logs were read; the claim is the vendor's, dated.

## 9. `UKGovernmentBEIS/inspect_ai` 0.3.290 (2026-11-14T21:14:27Z): billed tokens were undercounted ~150× on a compacting request

The publishable number is in the PR, not the changelog — **#6390**, merged 2026-11-15T03:33:36Z:

> *"For an Anthropic request that compacts its context, `ModelUsage` omits billed tokens. Streamed responses (the default)
> lose `usage.iterations`, and neither transport sums cache tokens over them. … Live, with the issue's script, the base
> reports 911 tokens non-streamed and 395 streamed against `usage.iterations` sums of 61015 and 60940. This change reports
> the sum on both (60869 and 60887)."*

So a cost axis built on this runner would have measured **1.5%** of the real input for a compacting call, and *"Costs and
`cost_limit` change for these calls"*. Two more of the window's 8 commits are the same family: **#6458** — a tool parameter
defaulting to a plain `Enum` member (or `date`, `Path`) *"failed every sample on its first model call with `TypeError: Object
of type Unit is not JSON serializable`, on every provider and on `mockllm`"*, i.e. a schema bug that reads as a model failure;
and **#6383**/**#6436** are dependency and compaction-crash hygiene.

- **Applies here:** if we ever price a config axis (standing question 3), the instrument's own accounting is a source of
  error larger than any effect we would look for, and both of these defects produce *plausible* numbers. It also restates
  `14`'s lesson in runner form: a timeout with no `reason` and an undercount with no warning are the same missing field.
- **Which file changes:** nothing local today; it changes what we would trust from `inspect` and it belongs in
  `SOURCES.md`'s inspect row (updated below).
- **Instrument + cost:** none here — no Docker, no provider keys, and running a runner is out of scope for this scan.

## 10. People: two reads — Thorsten Ball's row (answered by his employer's 2026-11-12 post) and Armin Ronacher (no harness finding)

**Thorsten Ball — the row asks what he says an unattended loop must *not* do.** His own prose has not moved (`thorstenball.com`
is an about page; *Register Spill* #100 is 2026-09-20 and is a link round-up), so the readable artefact is Amp's, and it is
dated: **"Bye Bye, Dial" (2026-11-12T17:14:44Z, §8)**. The answer his company now gives, and it is a reversal of its own
January position, is: **do not let the loop decide the model on your behalf — the choice determines who is billed, and a
switch rewrites the harness and re-reads the cache.** The transferable rule for us: a tier decision is a *cost and
configuration* event, not a routing detail. Recorded as Amp's position, not Ball's byline (`10`'s practice with the Latent
Space essay).

**Armin Ronacher, "AI and Irontown" (`lucumr.pocoo.org`, written 2026-11-09). No harness finding.** The row asks how he keeps
agent output checkable; this post is a reading of *Princess Mononoke* about AI as iron — *"The question is not whether there
will be iron, but what kind of Irontown we build with it"* — with no instrument, gate or workflow claim in it. His last
harness-relevant post remains "What is Codemode" (2026-10-06, read 2026-11-08). Recorded rather than paraphrased, as `07` did
for Doshi and `14` for Beck.

## 11. Ranked shortlist (7)

1. **A gate whose instrument is absent must fail, and ours passes three times over** (§1, measured today). The known-bad case
   is a throwaway repo and the run above; `08` fixed judgement, this is existence, and `14` found the same class in gstack
   #4348 (*"no test files matched"*, exit 1 on a green test) and `agent-skills` #786 (`--validate src`, exit 0 on a
   violation). *Why first:* it is the only item where our own gate is green over nothing, it costs three lines and seconds,
   and it is the eligibility condition for every other instrument we claim in these reports.
2. **Recount every published number from the data it came from, and fail naming file, line and both numbers** (§2). Two
   harnesses shipped it in one window, one of them ours (`iimage 0.143.0`), and the known-bad case is a number this
   repository has already printed wrong — 803 commits against today's 210 for the same pin. *Why second:* it is the fix for
   the class §1 is an instance of, it needs no model spend, and `docs/` is currently unguarded prose.
3. **A cut needs an admission path back, or the retirement flag becomes a second job** (§4). `/plan-eng-review` was retired
   on cost, untested (0/18 exposure), and restored on usage nine days later; the restore had to rewrite the retirement's own
   tests. Ours: `tools/spec-baseline.txt` accepts a violation forever and asks only that it be deleted. *Why third:* cheap,
   and it converts an accepted finding from a mute into a dated state with an exit.
4. **Report a stopped stage as untested with a measured supply, never as a verdict** (§5). #335 has numbers that read like a
   result (69/69, 96–98%) and refuses them because the instrument failed; #347 states supply as *21 eligible apps, 5 sessions,
   1 qualified* and prescribes *"a supply screen that spends nothing"*. *Why fourth:* it is the standing answer to questions
   1–3, and our driver currently collapses supply, instrument and effect into one string.
5. **The skill-pack eval has a frozen design; take the two fields that cost nothing** (§3). Arms pinned and installed by the
   pack's own docs, primary outcome scored by hidden tests with **no judge**, twelve contrasts under one Holm family,
   **exposure in the verdict's row**, and *"not exercised as designed"* under 80%. *Why fifth:* it is the eval of exactly
   what we vendor, but $4,835 central and a Docker/VM rig put the run out of reach; the exposure assertion and the decision
   table are not.
6. **A loop state that neither counts an attempt nor ends needs its own counter** (§6). `set_loop_state('scheduled')` held a
   goal without counting a try, so 11 wakes produced 11 runs and no verdict; now 10 runs and `Stalled:` with the last reason.
   *Why sixth:* our clock already *"is not a verdict on the work"*, so a deferral counter is the missing half, and the ledger
   holds the evidence for free.
7. **A model switch is a cache rewrite and a different harness, so a fallback is a cost event** (§8). Amp withdrew its tier
   ladder when the tier started deciding who pays, and prices the switch honestly; GAIA measured the re-bought cache
   (`14` §4). Ours is `retry.fallbackChains`. *Why last:* nothing here measured it — no session logs were read today — so
   it is a costed hypothesis, not a finding.

**Deferred, deliberately:** Amp "Boxes" (2026-11-10) and "Portals on Your Runner" (2026-11-09) — products, no harness claim;
`gstack-evals` #348's ask-ledger replay (§9's family: deterministic scoring, non-inferiority guard, sealed real asks — the
design is copyable but the question is not ours); #349's `tree.tar` base-file exposure defect (disclosed, deferred to the
results branch under a Captain ruling); `cursor/plugins` #1236 (pstack code churn, plugin model unchanged); `amd/gaia`
#8196's per-turn hybrid router and the other 30 titles (no dated artefact behind the *harness-improvement* claim);
`no-mistakes` #1733 (a per-run integration remote, with *"Six compiled-product live scenarios passed"* but the S1 closure
proof recorded untested); `inspect` #6383/#6436 (dependency and compaction hygiene).

## 12. Checked and nothing moved

- **`tools/protocol-check.ps1`** — unchanged since `4f7bed2` (2026-11-09); `git log -- tools/` shows only `aae1a7b` after it.
  Re-read lines 29–93: the three `Pass`-on-absence branches (§1) are still there, the pass line is still
  `"spec check: {0} checked, {1} error(s) all accepted, {2} warning(s)"`, and the arms that *do* fail (no interpreter, no
  JSON, no fixture) are unchanged. `tools/spec-baseline.txt` still holds **2** entries. `docs/EVAL-CELL.md` and
  `docs/CACHE-COST.md` still do not exist.
- **`omp`** — **18.19.0** (unchanged since `13`). `omp read omp://hooks.md` re-read: `turn_end` is listed at line 136 among
  the events and still carries **no return shape**, so `08` §7 / `09` §7 / `11` §8 / `12` §11 / `14` §12 hold — a turn-level
  gate stays inexpressible and enforcement stays in the ledger.
- **`C:/Users/kevin/iimage/scripts/run-plan.ps1`** — **moved in the window**, `83bc7df` (2026-11-14 11:48:38 −08:00,
  **0.143.0**), for the doc-counts gate (§2). The line `14` §12 quoted is unchanged: `if ($process.ExitCode -ne 0) { return
  @{ failure = "session exited $($process.ExitCode)"; … } }` — an interrupt, a halt and a failed suite are still one string.
  Read only.
- **Vendored packs** — **60** `SKILL.md` files, the same single duplicate name (`test-driven-development` ×2), and all three
  vendor HEADs still match the prose pins: **`agent-skills 1401c8b8`**, **`anthropic-skills 683bc88e`**,
  **`superpowers 8ca22dba`**. Drift figures are *not* restated here without recomputation (§2's caveat).
- **`agentskills.io` specification** — re-read: `lastModified: 2026-08-04T22:53:14.470Z` (unchanged since 2026-08-04). Our
  three measured violations stand; two are accepted in the baseline.
- **Zero commits in the window** (`since=2026-11-14T16:15Z`): `addyosmani/agent-skills`, `anthropics/skills`,
  `obra/superpowers`, `mattpocock/skills`, `EveryInc/compound-engineering-plugin` (release still v3.38.1),
  `vercel-labs/skills` (v1.8.1), `ai-evals-course/evals-skills`, `asmartbear/asb-skills`,
  `prime-radiant-inc/superpowers-evals`, `prime-radiant-inc/smevals`, `agenthooksprotocol/agent-hooks-protocol`,
  `dsifry/harnesseval`, `multica-ai/andrej-karpathy-skills`, `affaan-m/ECC`, `georgewangyu/GeorgeCodingAgent`.
- **`garrytan/gstack`** — 4 commits; `v1.99.4.0` published 2026-11-15T01:08:54Z and the `v1.99.5.0` **stamp** merged
  02:31:11Z with no release page yet. #4373 (`gstack-redact` names its 16 MiB ceiling, three tests that fail on main) is a
  good small read — its own review notes keep two CRITICAL advisories open below the blocking floor, including that
  *"`--from-file` on a FIFO … reports size 0, passes the statSync ceiling check"*, so the new *"always refused"* wording
  overclaims on one path. Noted, not ranked: the defect is theirs, the practice (ship the fix, disclose the overclaim) is one
  we use.
- **`EveryInc/compound-engineering-plugin`, `addyosmani/agent-skills`, `anthropics/skills`** — the three packs whose changes
  drove `12`–`14` are quiet today, so nothing here supersedes those reports.
- **Inference** — none run; no benchmark, no gate lowered, no RAM gate consulted (no load attempted).

## 13. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `garrytan/gstack-evals` | **moved, 5 commits, the day's densest** — **#349 (2026-11-15T12:53Z)** preregisters six packs (gstack, Superpowers, agent-skills, GSD, pstack, tstack) against plain Claude Code on Opus 5.5: 7 arms pinned to commits and installed by each pack's own README, two unit classes (SWE-bench-Live MultiLang + mined security/browser units), primary outcome = hidden fail-to-pass tests with **no model judge**, 12 contrasts under one Holm family with repository-clustered McNemar, **exposure in the verdict's row** and *"not exercised as designed"* under 80%, sealed pilot, decision table, $4,835 central / $8,881 at caps. **#347 (08:23Z)** reports the design-plan-review eval as an **incomplete run** — eleven launches never reached a review session, supply *21 eligible apps, 5 sessions, 1 qualified*, verdict FIX-METHOD on supply, two post-hoc bugs at tag `design-eval-launch-11`, *"a supply screen that spends nothing"*. **#335 (2026-11-14T17:24Z)** office-hours stage 1: 69/69 sessions advised before the founder could answer, 1/69 then 0/69 on the rerun, 96–98% when given the facts, **instrument failed** (exposure 0/18 both smokes), no CUT-CANDIDATE. **#350 (08:35Z)** keeps frozen data out of model review with a main-only policy and a CI test that recounts every published count, cutting #349's reviewer diff 4,785,015 → ~1.15 MB. **#348 (11:03Z)** preregisters an ask-ledger replay over 346 real asks with a deterministic scorer and a 5-point non-inferiority guard |
| `garrytan/gstack` | **moved, 4 commits** — **#4375 (2026-11-15T02:11Z)** brings `/plan-eng-review` back: *"many people run it on its own (Garry, 2026-11-15), and cutting it took that away"*, `/investigate` stays retired, the paid standalone cases stay deleted, `RETIRED_SKILLS` no longer drives the autoplan sibling (new `AUTOPLAN_SIBLING_METHODOLOGIES`), and the retirement tests become restore tests (one RH-1 hunk). #4373 `gstack-redact` names its 16 MiB ceiling with three tests failing on main, and leaves two CRITICAL advisories open below the blocking floor. #4374 documents how outside reports land. Release `v1.99.4.0` published 01:08Z; `v1.99.5.0` stamp 02:31Z |
| `amd/gaia` | **moved, 34 commits** — **#8223 (2026-11-15T04:43Z)** marks a goal stalled after **10 check-backs in a row** (`GOAL_MAX_CHECK_BACKS`, `check_backs` column): *"Ending a run with `set_loop_state('scheduled')` holds the goal without counting a try … nothing limited how many times in a row it could happen"*; evidence 11 wakes → 11 runs/`queued` on main vs 10 runs/`failed` + `Stalled:` here. **#8109 (01:18Z)** appends a note when an answer claims it read every one of N files: 93 of 1000 opened, three quiet conditions (a script or indexer ran, no count to compare, ≥half opened), `incomplete` status, and a replay over every recorded long-horizon run that fires on one. **#8229 (05:17Z)** turns a skill suggestion (*"load them with load_skill before starting"*) into an offer, after a wrong match scored 0.57 against real matches at 0.30–0.67 — and discloses it could not reproduce the documented calibration (precision 0.82 / recall 0.87 vs 0.84 / 0.93). Also #8196 per-turn hybrid router, #8260 approval-then-write re-check, #8129 no tool lesson learned from failing tests |
| `UKGovernmentBEIS/inspect_ai` | **moved, 8 commits, release 0.3.290 (2026-11-14T21:14:27Z)** — **#6390** (2026-11-15T03:33Z): `ModelUsage` omitted billed tokens for a compacting Anthropic request; base reports **911** non-streamed and **395** streamed against `usage.iterations` sums of **61015**/**60940**, now 60869/60887, and *"Costs and `cost_limit` change for these calls"*. **#6458** (03:36Z): a tool parameter defaulting to a plain `Enum` member (or `date`, `Path`) *"failed every sample on its first model call"* on every provider — `Unit` is not JSON serializable. #6436 streamed compaction crash with an image/file; #6383 `drop_duplicates(inplace=True)`; docs commits for Gemini/anchorset/Scorio |
| `kunchenguid/no-mistakes` | **moved, 1 commit** — #1733 (2026-11-14T22:01Z) `axi run --base-remote` binds base checks, trusted config, fetches, integration, PR/MR routing and recovery to one persisted destination, defaulting to `origin`, refusing a missing or changed selection, with *"Six compiled-product live scenarios passed"* and the S1 closure proof recorded **untested** under an explicit Test exception. Release still v1.111.0 |
| `cursor/plugins` | **moved (1 commit, pstack code)** — #1236 (2026-11-15T03:36Z) new default models, one-file why/how, statechart fixes. Plugin model unchanged; standing question 1 unchanged |
| `thorstenball.com` / `ampcode.com` (Thorsten Ball row) | **read, moved** — his own site is an about page and *Register Spill* #100 is 2026-09-20; the dated artefact is Amp's **"Bye Bye, Dial" (2026-11-12T17:14:44Z)**: the four-mode Dial is replaced by an explicit model selector with mid-thread switching, because *"it also started to decide who gets billed"*; each model gets its own system prompt and tools which switch with it; a switch re-reads the whole thread uncached. Plus "Boxes" (2026-11-10), "Portals on Your Runner" (2026-11-09) |
| `lucumr.pocoo.org` (Armin Ronacher row) | **read, moved, no harness finding** — "AI and Irontown" (written 2026-11-09) is a *Princess Mononoke* reading about AI as iron; no instrument, gate or workflow claim. Harness-relevant post remains "What is Codemode" (2026-10-06) |
| `agentskills.io` (+ `skills-ref`) | **re-read, unchanged** — `lastModified: 2026-08-04T22:53:14.470Z` |

## 14. What this scan did not do

No clone, no install, no build, no third-party code run, no model call, no benchmark, nothing written outside
`C:/Users/kevin/harness-lab`. `C:/Users/kevin/ai_bench/image-models-20261020` was read only through the interpreter path the
gate names; `C:/Users/kevin/local-llm-lab` was not read today (no item needed it, and the measurement gates are unchanged
since `13`). `C:/Users/kevin/iimage` was read, not written — its `0.143.0` is quoted from `git show`, not applied. The one
executable step was our own gate run against a throwaway directory, and its temp directory was removed.
