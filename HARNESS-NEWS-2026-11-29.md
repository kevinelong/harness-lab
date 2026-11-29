# HARNESS-NEWS-2026-11-29 — "no answer" and "unknown answer" read the same, and a screen the check could not measure passed

**Scanned 2026-11-29**, window = `2026-11-28T16:15Z` -> `2026-11-29T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` / `gh release view` over `garrytan/gstack-evals`,
`garrytan/g-harness-evals`, `garrytan/gstack`, `UKGovernmentBEIS/inspect_ai`, `amd/gaia`,
`EveryInc/compound-engineering-plugin`, `kunchenguid/no-mistakes`, `cursor/plugins`, `anthropics/skills`,
`addyosmani/agent-skills`, `obra/superpowers`, `vercel-labs/skills`, `mattpocock/skills`,
`agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
`ai-evals-course/evals-skills`, `prime-radiant-inc/*`; `curl` over nine feeds and two articles; `omp --version`;
`git -C` over `C:/Users/kevin/iimage`; `find`/`grep`/`python` over `C:/Users/kevin/.omp/vendor`,
`C:/Users/kevin/.omp/agent`, `C:/Users/kevin/iimage` and (read only) `C:/Users/kevin/ai_bench/image-models-20261020`;
`powershell -File tools/protocol-check.ps1` twice, the second against a throwaway directory in `%TEMP%`
(created and removed). Nothing written outside this repository. The wrapper was **not** run: `SCAN-OK` reaches a
real `omp` session, which this scan's rules forbid.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could
not fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images
leaked the answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two
harnesses found the gate defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point
lost to prose), `17` (a plain request beat the chain), `18` (the described route measured 0 of 60), `19` (the route
is a line before the turn), `20` (the route improved, the outcome did not), `21` (the front page lost the claim),
`22` (an ordering description over-fires), `23` (a helper's refusal scored as non-exposure), `24` (the repair ran in
104 of 104 and named fewer flaws), `25` (every judged number rested on model-made labels), `26` (a skill was deleted
on its own numbers), `27` (the shootout shipped, and 14 of 29 calls turn on one classification), `28` (an eval stopped
for supply, and the stop rule was checked at launch).

Pages read first-hand, one per claim family below:
https://github.com/garrytan/gstack-evals/pull/472 ,
https://github.com/garrytan/gstack/pull/4886 , https://github.com/garrytan/gstack/pull/4889 ,
https://github.com/garrytan/gstack/pull/4893 , https://github.com/garrytan/gstack/pull/4894 ,
https://github.com/garrytan/gstack/pull/4877 , https://github.com/garrytan/gstack/pull/4880 ,
https://github.com/garrytan/gstack/pull/4882 , https://github.com/garrytan/gstack/pull/4895 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2106 ,
https://github.com/amd/gaia/pull/9210 , https://github.com/amd/gaia/pull/9257 ,
https://github.com/cursor/plugins/pull/1366 ,
https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/ ,
https://itamargilad.com/ice-antipatterns/ .

**The day in one sentence: two labs repaired the same class of defect within a day of each other — the judge's record
could not tell a refusal delivered as HTTP 200 from an ordinary reply, and a second-model review could not count at
all unless both model families were recognised and differed — while the design check that could not measure a
crowded screen used to count that screen as passing.**

- `gstack-evals` **#472** (merged `2026-11-29T15:50:27Z`) is one PR and one sentence of cause: *"an ungradable reply
  was recorded as `unknown`, like a valid unknown, and a refusal, filter or length stop on an HTTP 200 looked like an
  ordinary reply"*. It adds provenance fields and **no retry**.
- `gstack` **#4886** (merged `2026-11-28T22:51:30Z`) makes a review count only when *"its family and the author's
  family are both recognized and differ; anything else is recorded as unavailable"* — and states the rule that makes
  it usable: *"when the second model can't run (Codex down, rate-limited or refused), that is still recorded and
  never blocks shipping"*.
- `gstack` **#4894** (merged `2026-11-29T09:51:15Z`) closes four ways a first-use layout check *"could let a crowded
  screen pass"*, and adds a threshold: a screen with more than 2,000 line boxes is *"reported as not measured, with
  the new code `TOO_MUCH_TEXT` (exit 4), so `gstack-first-use layout` fails closed. Before, the extra text was
  skipped and the screen could pass."*
- Three of `gstack`'s own ship limits had been counting the wrong thing — idle minutes as active, an earlier run's
  tokens against this run's cap, a re-tested batch twice in the red rate — and a fixed hour had killed a slow suite
  and printed `unreadable (exit 143)`, which *"read like a crash"* (`#4877`, `#4882`, `#4880`, `#4895`).

Our own gate is on its fourteenth day: `tools/protocol-check.ps1 -Repo <empty dir>` prints three `ok` absence lines
and `protocol: all checks passed`, exit **0** (§11).

## 1. `gstack-evals` #472: the record could not say why a judge reply was ungradable

The day's only commit in the eval lab, and small on purpose. Context in its own words:

> *"GST-4196 asked for one metered repeat of a malformed judge reply. The judge runner could not tell a format error
> from a refusal, a filtered or truncated reply, or a valid unknown, so the gstack-evals Captain approved only this
> diagnostic step."*

What it adds to each `adjudication.ndjson` line:

- **`provider_stop`** = `{ class, signal, refusal_part }`. `class` is `natural`, `truncated`, `refusal`, `filtered`,
  `other` or `unavailable`. `signal` keeps only an allowlisted provider value (Anthropic `stop_reason`, OpenAI
  `status` + `incomplete_details.reason`, OpenRouter `finish_reason`), else `"unlisted"`, `"error"` for an error
  object inside a 200, or null. No response text is kept.
- **The default is `unavailable`, not `natural`**: *"A missing stop field, a status other than 200, an unreadable
  body or a timeout is `unavailable`, never natural."*
- **`parse`** = `verdict`, `malformed` or `empty`, *"using the scorer's own pattern, so it always agrees with the
  judgment"*; null when the judge session did not complete.
- **The limit of the two fields is stated**: *"A natural stop with malformed text can still be a refusal written as
  prose. Neither field alone says a reply was a format error."*
- **Blast radius**: both fields feed the session cache key, so *"a run started on an older commit cannot resume on
  this one (E_CACHE_STALE)"* — finish in-flight runs on the pinned commit.

**Does it apply here?** It is our gate's success line, written by someone who paid for the lesson. Our gate prints
`spec check: 61 checked, 2 error(s) all accepted, 3 warning(s)` — an accepted error, a clean run and a run whose
checker never executed all reach the same final line, `protocol: all checks passed`, and the only place an
acceptance is visible is a **count**. #472's shape is the fix: each accepted entry records *how it ended* (still
reproducing / fixed upstream / not measurable) and the gate treats a missing answer as `unavailable`, never as clean.
**Files**: `tools/spec-baseline.txt`, `tools/protocol-check.ps1`.
**Instrument**: add an acceptance whose fixture no longer reproduces and require the gate to announce it; today
nothing asserts that path runs.
**Cost**: ~40 minutes. (Present in `28`'s shortlist as item 2, unbuilt: second day.)

## 2. `gstack` #4886 + #4889: a review counts only when the reviewer is recognisably a second family

Two PRs that turn review provenance into a gate rather than a claim.

- **#4886** (`22:51:30Z`, GST-4140): after a first second-model review leads to fixes, the review now re-reads the
  fixes instead of being skipped. `gstack-review-dispatch collect` *"writes down the provider, model and family of
  every second-model review and refuses one from the author's own family (`COLLECT_SAME_FAMILY`)"*; *"the family
  always comes from the model id; a bare router prefix such as `bedrock/` names none"*; a review *"counts as
  completed only when its family and the author's family are both recognized and differ; anything else is recorded
  as unavailable"*. `verify` prints `OUTSIDE_VOICE_RECORD:` only on a clean record, and the shipping receipt gains an
  `outside_voice` field that *"refuses a completed review it cannot prove came from a second family"*.
- **#4889** (`2026-11-29T01:30:01Z`, GST-4148) is the case that motivated it: a Codex second-model review *"now
  counts"*, where before it did not.
- **The two rules that keep the gate from becoming a blocker**: an unavailable second model *"is still recorded and
  never blocks shipping"*; and a family that cannot be parsed from the id is `unavailable`, not a pass.

**Does it apply here?** Twice. (a) This is `25`'s `Labels by:` rule one layer down: that scan found the check was a
**word list** that accepted `gpt5` and rejected a correct line; this one derives the family from the model id and
refuses a family it cannot parse. (b) The failure it fixes is *ours*: our gate's `ok spec checker rejects the
known-bad fixture` line and the checker share one implementation, one family, and no record of which one produced a
green — the same "author reviews own work" shape, with no receipt field to inspect.
**Files**: `tools/protocol-check.ps1` (each arm names what produced its verdict), `HARNESS-NEWS-<date>.md` template
(a verdict names the instrument and its version).
**Instrument**: the gate's output today already prints per-arm lines; the missing half is that the summary does not
count them (§11).
**Cost**: ~30 minutes.

## 3. `gstack` #4893 + #4894: four ways a crowded screen passed, and one new "not measured"

`#4893` (`08:47:35Z`) is the first-use layout check that catches cut-off and overlapping text on crowded web screens;
`#4894` (`09:51:15Z`) is its repair, an hour later, from its own final review. The four gaps, in its words:

- **Below the fold**: *"Before, anything below the window counted as hidden."* Now the point is scrolled into view
  and *"counts the text as hidden only when the hit lands on the card"*.
- **Nested cuts**: *"Before, the outer box was dropped whenever an inner box also cut"* — text inside a box that
  already reports a cut now counts only toward that box, and the outer box reports the rest it cuts, including a
  scaled child, a label that escapes a clipping wrapper, and Tailwind's `truncate`.
- **Too much text**: a screen with more than 2,000 line boxes is *"reported as not measured, with the new code
  `TOO_MUCH_TEXT` (exit 4), so `gstack-first-use layout` fails closed"*.
- **Two known limits, named in the review notes**: a point that cannot be scrolled into view *"counts as not
  covered. This can give a false overlap but never hides one"*; and the scroll during a hit test *"can fire the
  page's"* own handlers.

**Does it apply here?** This is the closest published instrument to our `image-models` UI gate, and the comparison
is specific. That repo's checks are arithmetic on widget geometry:

```python
need, have = app.actions.winfo_reqwidth(), app.actions.master.winfo_width()
check('the action bar is not clipped', need <= have, '%d needs %d' % (need, have))
```

(`C:/Users/kevin/ai_bench/image-models-20261020/test_gallery_ui.py:1238-1239`, read only.) Requested-versus-allotted
width catches "asks for more than it has" and cannot see text painted over by a sibling, a cut inside a nested
container, or content below the fold — three of #4894's four gaps, structurally. The rule to take is the small one:
**a screen the check could not measure is not a pass**, and the exit code says so. Our gate does the opposite on
absence (§11).
**Files**: `tools/protocol-check.ps1` (absence is a failure, not an `ok`); a proposal note for the image-models
gates, which this scan may read and not write.
**Instrument**: hit-test rendered text at a point and report `TOO_MUCH_TEXT` rather than skipping; the image-models
suite already drives a real Tk window, so it can be done there without a browser.
**Cost**: ~1 hour for the gate half; the Tk half is a task for that repo, not this one.

## 4. `gstack` #4877 + #4882 + #4880 + #4895: four limits, each counting something that was not the work

One story across four PRs, all measured on gstack's own users:

- **#4877** (`2026-11-28T16:56:17Z`, GST-4109): the 100-minute stop *"now counts only active minutes"* — *"any
  stretch over 5 minutes with no gstack call in this checkout counts only its first 5 minutes"* — and the token cap
  *"counts only the run's own tokens"*, because `budget start` *"used to re-attach any open budget file on the
  record, so a later /gstack-ship in the same thread kept the earlier run's baseline and start time"*. A finished
  run now ends its own record, *"so the next /gstack-ship on the same checkout starts without anyone abandoning it by
  hand"*. Cause, from three users: *"The 100-minute stop fired mid-run. The default 50M cap tripped on work done
  before /gstack-ship."*
- **#4882** (`18:47:13Z`, GST-4132): *"#4877 left five ways around or past it"* — a mid-run `budget start` could
  mint a fresh (or no) cap; now it applies a stricter cap (`CAP: lowered`), prints `CAP: kept` for a looser one,
  refuses an earlier run's budget file by path/symlink/hard link, and *"the 100-minute clock counts a call only when
  its directory's git toplevel is the run's checkout"*.
- **#4880** (`16:34:01Z`, GST-4128): the factory scorecard's red rate *"now counts each tested batch of PRs once, by
  its branch"*, because *"a red batch that was bisected and rebuilt added extra runs to both the red count and the
  total, so the rate could swing without any new batch running"*. The failing-first case: *"2 red of 3; main's code
  gives 3 of 6"*; the published week recounts to *"1 red of 22"*.
- **#4895** (`2026-11-29T15:41:44Z`, GST-4192): a fixed hour *"cut off gbrain's slow suite and read like a
  crash"* — the step printed `unreadable (exit 143)` and no hint. Now `--step-timeout` / a checked
  `step_timeout_s` (1..86400 or null, else `PREGATE_CONFIG_INVALID`), and on expiry a line that says what happened:
  `PREGATE: time limit hit (... no verdict)`.

**Does it apply here?** Our driver has the same three defects and one of them is measurable today. Its loop default
budget is *"p90 of the finished tasks"* (`scripts/run-plan.ps1:571-587`), computed over the tasks that carry
`minutes` — **32 of 129** rows, against **125 done**. The 93 done rows without a measurement contribute nothing, and
the log line at `:1493` prints the budget without naming its population. #4877's pair is the fix: record active
versus parked time, and name what the number was computed from. #4880's is the recount: our loop writes one log per
attempt, and nothing counts attempts per task, so a re-run task is a second data point in any count over logs.
#4895's is the smallest and the most directly ours: `session exited N` (`:1566`) is `unreadable (exit 143)`'s
sibling — an end class that reads as a crash and says nothing.
**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (proposal only, other repo), `HARNESS-NEWS-<date>.md`
template (a number states its population).
**Instrument**: print `budget: N min (p90 over 32 of 129 rows)`; today it prints neither.
**Cost**: ~30 minutes for the budget line; ~1.5 hours for an attempt count.

## 5. `EveryInc/compound-engineering-plugin` #2106: a live check aimed at what the tests leave open

Merged `2026-11-28T17:25:05Z`; release **v3.39.0** was cut the next morning (`2026-11-29T07:31:26Z`). `ce-test-browser`
now reads what the project's own tests assert about the affected pages *"before it opens the browser"*, and spends
its live interactions on what those tests leave unproven. The definition it adopts:

> *"An expectation is covered only when a test exercises the real behavior. A test that mocks or stubs the network,
> the backend, the database, auth, or a third-party service proves the code up to that boundary. The real call past
> it stays open."*

And the two failure modes that motivated it: *"A run re-drove flows a real test already covers and missed behavior
hidden behind a mocked API. What it found was gone once the run ended."* The output gains an **Existing Coverage**
section and a **Recommended Regression Tests** section — *"The recommendations are text. The skill writes no
tests."* The idea is credited to `cursor/plugins#1290`, *"adapted to how this plugin works rather than copied"*.

**Does it apply here?** It is the missing predicate under standing question 4 (a cheaper brief without worse
outcomes). Our briefs say "run the test" and never ask **what the test mocks**, so a green suite whose assertions
stop at a stub is accepted as evidence for the thing past it — the same shape as our gate accepting a checker's
exit code without asking which branch produced it. One line per brief fixes the acceptance question; the second
transferable rule is that the finder recommends a test and does not write one.
**Files**: the brief template (`HARNESS-NEWS-<date>.md` items for our own repos; the driver's task `acceptance`
text in `C:/Users/kevin/iimage/docs/PLAN.json`).
**Instrument**: none; a grep over briefs for a boundary sentence is inspection, not measurement.
**Cost**: ~10 minutes per brief template.

## 6. `amd/gaia` #9210 + #9257: a detector with no scope predicate, and a filename clipped at its first space

Two claim-detector repairs, same week as `28`'s three, from the same file.

- **#9210** (merged `2026-11-28T10:06:47Z`): `GaiaAgent::reviewAnswer` *"previously matched `absentClaim` on any turn
  that called no lookup tool, regardless of whether the turn had anything to do with disk or tools"*. Asking *"What
  does HTTP 404 mean?"* triggered a retry telling the model to check local files first: on local Gemma 4 E4B *"that
  pushback replaced the entire reply with an apology about checking files; on cloud models, it forced bogus `ls -la`
  shell commands on the user's folder"*. The fix extracts `unlookedAbsentNote(request, answer, calls)` and gates the
  nudge on *"a lookup target being present in the request"* (named file, path, URL, folder noun, skills, memory,
  MCP). Two new fixtures: `GeneralKnowledgeAbsenceIsNotSentBack` and `UnlookedWorkspaceAbsenceIsStillSentBack`.
- **#9257** (`11:25:04Z`): a saved file whose name had a space — `meeting notes.txt` — had its name *"clipped at the
  space, claimed the file was missing, and sent the agent into a multi-step retry loop"*; third-person prose
  (*"In 1920, the explorer wrote journal.txt before vanishing."*) was read as a missing save. Now delimited names are
  extracted first, and passive third-party prose is filtered while first-person and tool claims still match.
  1,915/1,915 pass; live run down *"from 5 to 7 steps"* to 3.

**Does it apply here?** It is the general form of every regex in our gate: a pattern matched on the text without a
predicate on the **turn**, the **request** or the **state**. Our dashboard marker is
`if ($body -match 'Generated \d{4}-\d\d-\d\d')` (`tools/protocol-check.ps1:94`) — a date-shaped line anywhere in
the file satisfies it, including a stale one, which is the clipped-filename bug in a different medium. Read with
`28` §7 (#9212's false positives changed the exit code), the count is now **five** detector repairs in one lab in one
week, each shipping a fixture that fails on the old code — and our `tools/fixtures/` still holds one directory.
**Files**: `tools/protocol-check.ps1` (the marker check gains a scope), `tools/fixtures/good-skills/` (new).
**Instrument**: the checker runs against a known-good tree as well as `bad-skills/`; today it has one.
**Cost**: ~1 hour. (Present in `28`'s shortlist as item 3, unbuilt: second day.)

## 7. `cursor/plugins` #1366: a proof checker enters the plugin catalogue (watch, no action)

Merged `2026-11-29T05:18:33Z`, pstack `0.15.49`: `/statechart` gains **Lean 4 proof compilation**, *"supports
`statechart FILE.lean THEOREM` to emit lemma dependency charts, proof trees, and audit reports"*, with `--view` and
`--tactics`. First artefact in this queue that turns a plugin's output into something a proof checker must accept.

**Does it apply here?** Not today. It is a placement datapoint for standing question 1 — the extension point stays
skills/plugins, and what is being added at that layer is **verification**, not routing. Nothing in our harness would
change; the reason to record it is that "the agent wrote a statechart" and "Lean accepted the statechart" are the two
halves our evidence rule keeps demanding, and one plugin now ships the second half.
**Files**: `SOURCES.md` (`cursor/plugins` row).
**Instrument**: none.
**Cost**: none.

## 8. People

Two rows read: one moved in-window, one late with no movement since its last post.

**Simon Willison** (instrument question) — **moved, and the finding is a competitor, not an instrument**.
"Code-driven AI illustrations are more useful than images from dedicated image models" (`2026-11-28T17:45:40Z`).
His argument, from his own transcript with Gemini 4 Neon prompted to `Create an SVG poster` with *"research details
first"*: *"because these images are defined using code you (or the model) can make further edits to them without any
of the weirdness that comes from iterating with a text-input, image-output model"*, and — the sentence that lands on
our other project — *"a model hooked up to a coding agent environment can execute code to generate images … any
image mechanism that can be represented by a file on disk or the output of a script can be targeted by a model with a
coding agent."* The numbers are checked, not asserted: AI Studio *"ran Google searches to find those numbers—I've
checked and they are all correct"*. **No instrument**, so the row's answer is still **no**; the transferable claim is
an axis `image-models-20261020` does not measure — text-to-bitmap models against a coding agent writing SVG — and it
is his comparison, not a measurement here.

**Itamar Gilad** (evidence-guided roadmap) — **late read, no movement since `2026-11-17`**. "5 Ways You're Misusing
ICE Scoring" (2026-11-17T09:45:48Z). The row's question gets a sharp answer: the score *"is meaningless — it doesn't
tell you if an idea is worth building or not — its only use is for choosing between ideas that have a similar level
of confidence"*, and confidence is entered *"pulled out of thin air"* — the right value for an untested idea is
*"typically 0.1 out of 10 or less"*, while teams enter 8 or 9 on *"self conviction … pitch deck … thematic
support … other's opinions"*. Using it as a planning tool is a named misuse, because *"the score of an idea can
change as we validate it (it usually goes down)"*. **What it would change here**: `docs/PLAN.json` ranks work by
`size` and buys it minutes by `budget`, with no confidence column and no evidence type — a row scored from a
description and a row scored from a measured failure look the same. Cheap version: a `confidence` field whose value
must name its evidence (a log line, a commit, a fixture), not a number.

## 9. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | The gate fails on absence and counts its arms (`15`'s fourteenth day; `#4894`'s "fails closed") | `tools/protocol-check.ps1` | `-Repo <empty dir>` must exit non-zero; it exits **0** today | ~1 h |
| 2 | An accepted error records how it ended, and `unavailable` is never clean (`#472`) | `tools/spec-baseline.txt`, gate | an acceptance that stops reproducing is announced, and a test asserts it | ~40 min |
| 3 | Every detector gets a positive and a negative fixture (`#9210`/`#9257`; five repairs, five fixtures) | `tools/fixtures/good-skills/` (new), gate | the checker runs against both trees; today one exists | ~1 h |
| 4 | A number states its population, and an end class is not a message (`#4877`/`#4880`/`#4895`) | `run-plan.ps1:571-587`, `:1566` (proposal, other repo) | budget line names `32 of 129` rows; `session exited N` gains a class | ~30 min |
| 5 | Each arm names what produced its verdict (`#4886`'s family rule, `#4889`) | `tools/protocol-check.ps1` | the summary counts arms and names the checker's own identity | ~30 min |
| 6 | A brief asks what the test mocks (`#2106`: "proves the code up to that boundary") | brief template, task `acceptance` (proposal) | none; a grep over briefs for the boundary sentence | ~10 min/brief |
| 7 | Watch: verification entering the plugin layer (`#1366`, Lean 4) | `SOURCES.md` row | none | none |

Items 1-3 are one file's worth of work and should land together; item 2 is now on its second day. Item 4 is another
repo and lands as a proposal with a measured population, not an edit. Nothing here needs a model call, a benchmark or
a clone.

## 10. Checked and nothing moved

- `garrytan/gstack-evals` — **1 commit**, #472 (§1). No result published; `#469` (weekly commands without a Bun
  preload) was `2026-11-28T15:17Z`, before the window.
- `garrytan/gstack` — **15 commits in the window and three version stamps**, but only **one** tag and one release
  page: `v1.104.5.0` (`2026-11-29T08:44:59Z`). `v1.104.3.0` (`18:55Z`) and `v1.104.4.0` (`23:56Z`) exist as commit
  subjects; the tags list goes `v1.104.5.0` then `v1.104.2.0`, so the two middle stamps were superseded inside one
  night — the stamp-then-page pattern from `14` §2, now with two stamps and no page. §2-§4 cover the claims; the
  release page's own notes also carry PRs merged before this window, listed here only because `v1.104.5.0` is the
  page that names them: #4888 (`browse` keeps untrusted pages off local and private network addresses), #4885
  (server-backed Playwright tests excluded from the local pre-merge run), #4884 (a file deleted after the final
  review ships as a ruled note), #4872 (`Capy` ids mistaken for ordinary text), #4871/#4869 (secrets check: Google
  keys in encoded text, later declarators, provider keys reported once; JSON key paths and base64 noise no longer
  flagged), #4868 (home paths out of PR bodies on public repos), #4866 (C1 controls and U+2028/9 stripped from the
  weekly benchmark line).
- `garrytan/g-harness-evals` — **0 commits in the window**; newest is the public export at `2026-11-28T10:02:22Z`.
  C2 standing rules unchanged since its freeze.
- `UKGovernmentBEIS/inspect_ai` — **0 commits in the window** (newest `32f7dfe`, `2026-11-28T15:30:20Z`). No release
  past 0.3.292.
- `amd/gaia` — §6 covers the two detector repairs. The release **v0.27.0** was published `2026-11-29T12:52:32Z`
  (`rc24` `2026-11-28T18:57:36Z`): *"22 contributors merged 544 PRs and closed 390 issues since v0.26.0"*, with the
  route datapoint standing question 1 keeps asking about — *"`/` plus a skill's name runs that skill"* in the
  desktop UI, i.e. the typed command, not a description.
- `EveryInc/compound-engineering-plugin` — **6 commits, release v3.39.0** (`2026-11-29T07:31:26Z`). §5 is the claim;
  the rest is packaging and transport: #2105 (`gh` output decoded as UTF-8), #2117 (acpx transport and ACP adapter
  architecture documented), #2114 (subagent model selection and async collection for Antigravity), #2111 (guide link
  at its current host).
- `kunchenguid/no-mistakes` — **0 commits**; head `ffe70cb` (`2026-11-27T22:08:34Z`), release still v1.111.0.
- `cursor/plugins` — **1 commit**, #1366 (§7). Catalogue quiet since `folk` on 2026-11-26.
- `mattpocock/skills` — 1 commit: #1505 (`2026-11-29T14:31:56Z`) — `to-tickets` *"omit the Parent section when there
  is no parent issue"*, the follow-on to `28`'s #1495. Release still v1.3.2.
- `anthropics/skills` (head `e4bb5d9`, 2026-11-16; still **6** past our pin `683bc88e`), `addyosmani/agent-skills`
  (0.6.18), `obra/superpowers` (7.0.2), `vercel-labs/skills` (v1.9.1), `agenthooksprotocol/agent-hooks-protocol`
  (head 2026-11-22; `turn.finish.before` still observation-only), `dsifry/harnesseval` (2026-10-27),
  `asmartbear/asb-skills` (2026-10-22), `ai-evals-course/evals-skills` (2026-09-24),
  `prime-radiant-inc/superpowers-evals` (2026-09-12), `prime-radiant-inc/smevals` — **0 commits each**.
- `agentskills.io` + `skills-ref` — **re-read, unchanged**: `dateModified` still `2026-08-04T22:53:14.470Z`. Our
  three measured violations stand; two accepted in the baseline.
- Feeds, no movement on the row's question: Fowler `2026-11-20`; Ronacher still `2026-11-25`; Beck `2026-11-25`;
  Gilad `2026-11-17` (§8, late read); Orosz `2026-11-25`; Shreyas Doshi `2026-10-01`; Pragmatic Engineer's feed
  `updated` unchanged at the `2026-11-25` podcast; `svpg.com/feed/` returned a 162-byte body and
  `producttalk.org/feed/` 39 bytes (empty, so unread rather than quiet); Latent Space's newest is the
  `2026-11-28T03:45Z` `[AINews]` roundup, before the window; Reforge returned HTTP 500; `asmartbear.com/feed`
  redirects to an HTML page rather than a feed, and Amp's index returned no bytes.

## 11. Measured here this scan

- **Gate**: normal run unchanged — four `ok` lines, `spec check: 61 checked, 2 error(s) all accepted, 3 warning(s)`,
  the known-bad fixture rejected, `protocol: all checks passed`, exit **0**. Against a throwaway empty directory in
  `%TEMP%`: `ok no notes/ directory in this repo`, `ok no spec checker in this repo`, `ok no dashboard in this repo`,
  `protocol: all checks passed`, exit **0** — `15`'s defect on its **fourteenth** day, `Pass`-on-absence at
  **`:27`, `:40`, `:96`**, the summary a single `Write-Output` at **`:99`**. `tools/spec-baseline.txt` holds **2**
  entries; `tools/fixtures/` holds **one** directory (`bad-skills/`).
- **Wrapper** (`tools/daily-harness-scan.cmd`): the last two lines are still `endlocal & exit /b %RC%` then
  `rmdir /s /q "%LOCK%" 2>nul`, so the release cannot run and a same-day second run exits 3 with one log line.
- **Runtime**: `omp` **19.3.0** (was 19.2.1); still no `~/.omp/agent/hooks` and no extensions.
- **Vendor tree**: **60** `SKILL.md` (25 / 20 / 15); descriptions **20,445** characters by PyYAML, max **1,068**
  (`anthropic-skills/skills/claude-api`), **1** over 1,024, **8** over 500, **18 of 60** opening with "Use",
  **0** `REQUIRED`, **0** `triggers:`, **0** `allowed-tools:`, one duplicate `name:` (`test-driven-development`, in
  `agent-skills` and `superpowers`). Pins still match by content (`agent-skills 1401c8b803`,
  `anthropic-skills 683bc88e56`, `superpowers 8ca22dba9a`); the trees hold no `.git`, so "matching" is content
  identity.
- **Spec checker warnings**: the three warnings are all body length — `claude-api` 605 lines,
  `subagent-driven-development` 568, `writing-skills` 681, against the spec's *"under 500 lines"* recommendation.
  The two errors are the accepted pair.
- **`AGENTS.md`**: **416 lines**, **4** `skill://` occurrences naming **2** handles
  (`lab-evidence-discipline`, `using-agent-skills`).
- **Driver** (other repo, read only): head **`9eaceb0`**, `0.194.3`, `2026-11-29T07:50:08-08:00`. It moved four
  versions in a day (`0.194.0` a pull request carries its own bump and acceptance result, `0.194.1` a review round is
  counted and its worktree removed, `0.194.2` the summary also lands in `logs/runs.log`, `0.194.3` a refused pull
  request no longer merges anyway) and gained a **DETACH** path at `:214`. The defects this scan would report are in
  the same file: the loop's default budget is a p90 over the rows that carry `minutes` (`:571-587`), the release lock
  is cleared by **age only** (`:598`, `$age.TotalMinutes -gt 2` → silent `Remove-Item`), `TIMEOUT:` at `:1558`
  carries the commit count, and the non-timeout failure is still `session exited N` at `:1566`.
- **Ledger**: `docs/PLAN.json` **129** tasks — **125** `done`, **4** `pending` (three `trash-*` features at
  `budget` 40 and `bump-subject` at 60). Fields now include `budget` (**12** rows), `minutes` (**32**),
  `minutes_source` (**21** `measured`), `files` (71), `kind` (13), `owner` (50), `claimed` (50), and **1** each for
  `result` and `verified_commit`. So **93 of 125 done rows carry no measured duration** and **128 of 129 carry no
  `result`** — the population behind every "average task" claim.
- **Logs**: **122** `iimage/logs/plan-*.log`; **61** carry a `TIMEOUT:` line; **0** carry `session exited`.
- **Working tree**: one untracked `.empty-sGvS/`, left by an earlier scan's empty-repo test; not this scan's to
  commit or delete. This scan's empty-repo test used `%TEMP%` and removed it.
- **Inside this repo, unchanged and worth naming once**: `tools/devloop.ps1` and the `devloop -Status` commits are
  another writer's instrument, read here only for the state it prints.
