# HARNESS-NEWS-2026-11-10 — the eval lab behind gstack's retirements is public, and its own pages say neither cut came from a frozen rule

**Scanned 2026-11-10.** Reading only: no clones, installs, builds, no third-party code run, no inference.
Local commands run today: `omp --version`, `omp read omp://hooks.md` (one line, to confirm the surface is
unchanged), `curl` over GitHub's REST API and `raw.githubusercontent.com`, and `tools/protocol-check.ps1`
(the gate, once). Nothing was written outside this repository.

Previous: `06` (seed), `06b` (our pin's upstream), `06c` (Torres), `06d` (harnesseval), `07`
(README-vs-report correction), `08` (our protocol gate could not fail), `09` (a 45-run audit of one skill).
**Today's item is one we have been guessing at for four days:** `garrytan/gstack-evals` returned 404 on
2026-11-08 and 2026-11-09, so `08` §2 and `09` §3–§6 quoted PR bodies quoting reports. It is readable
today (`private: false`, created 2026-10-27T22:59Z, last push 2026-11-10T16:10Z), and reading it **corrects
what we said on 2026-11-08 about how gstack decides to retire a skill**. The correction is appended to that
report, not folded into this one.

## 1. `garrytan/gstack-evals` is public: the scorecard, read first-hand

Repository: `garrytan/gstack-evals`, MIT, 3 stars, `VERSION`-less, `bin/gstack-evals` as its runner,
`docs/all-results.md` as the index of every result including the ones still waiting for a check. Its README
opens with the honest summary: *"So far, gstack's full code review found more known blocking bugs than the
same model without it … Opening a skill is not the same as solving more tasks. Every other checked
comparison showed no difference we could measure or got no verdict, and one scored lower without the drop
being confirmed."*

The scorecard's four rows that matter, verbatim with their intervals:

| row | model | no gstack | with gstack | difference [95%] | verdict |
|---|---|---|---|---|---|
| `/review`, full procedure | Opus 5.5 | 3.6% (3 of 84) | 26.2% (22 of 84) | **+22.6** [+11.0, +33.7] | helps |
| plan-ceo-review | Opus 5.5 | 34.3% | 34.3% | +0.0 [−7.3, +7.2] | no difference we could measure |
| plan-ceo-review | particle-1 | 22.6% | 13.1% | −9.5 [−17.9, −1.2] | lower, not confirmed |
| plan-eng-review and autoplan | Opus 5.5 | 100% (22 of 22) | not reported | not reported | couldn't test yet |

Two footnotes carry the weight: the `/review` row's own note says *"Nearly all test bugs came from reviews by
gstack or its close relatives, so the test may suit gstack. A gstack session cost **8.9 times** as much"*;
the plan-eng-review row's says *"Plain Opus solved every finished trial, leaving no room for a gain, so the
comparison never ran."*

**The mechanism is stated as a rule, not a habit** (`docs/reading-this-repo.md`, README "How a test works"):
a preregistration *"merges in its own pull request before any result, so the git history shows what was
decided before the data"*; since **2026-10-31** every comparison includes a no-gstack arm and many add a
**placebo** — *"gstack's skill files with their instructions swapped for plain text of the same length, so
the agent sees the same skill list but gets no procedure"*; *"A run that hits its spend cap stops and is
reported as incomplete. It is never rerun to change a verdict."*

## 2. The correction our own record needs: neither retirement came from a frozen rule

`08` §2 said gstack *"**retires skills on evidence**"* and named two: `/plan-eng-review` *"cut (plain Opus
5.5 found planted flaws 15/16; skill session cost 7.1×)"* and `/investigate` *"cut on a preregistered
18-task×20-trial eval (+2.8 pts, 95% CI −5.8..+11.4 …)"*. Those were the changelog's and PR bodies' words.
The report says, in its own words, dated 2026-11-06 and 2026-11-07 and indexed today:

- **`/plan-eng-review` — the 15/16 figure measured no skill effect.** `docs/all-results.md`: *"in a set of
  plans with planted flaws, plain Opus found nearly every flaw meant for the engineering and
  developer-experience reviews … **No gstack setup ran, so no skill effect was measured.**"* And the
  corrections section: *"**Neither are plan-eng-review and plan-devex-review.** The planted-flaw panel ran no
  gstack setup, so it measured no skill effect, and the skills' main aims are untested."*
- **Its own admission run could not run it either** (`wiki/board/2026-11-06-geva-364-g-admission-results`,
  `status: superseded`): plain Opus solved **22 of 22** valid trials (100%, Clopper-Pearson 84.6–100%) on a
  12-task slice; the prereg's headroom band was 20–80%; so *"admitG stops both skills at item 1 with route
  **FIX-METHOD (saturation)**, and items 2 to 5 were not read."* Exposure: *"the frozen exposure detectors
  found the procedure in **0 of 18** scored told plan-eng-review trials and **0 of 23** scored told autoplan
  trials"*, and *"Under R56's fair-test rule both read **untested** on Opus 5.5, because exposure was zero."*
  The **7.1× cost figure is confirmed exactly** (*"Told sessions cost 7.1 times a none session for
  plan-eng-review and 19.7 times for autoplan"*), and it is the only part of `08` §2's sentence that is.
  The **CUT-CANDIDATE** was an *R48* routing *"sent to the project owner, decision pending"* — and the
  2026-11-09 corrections now say it is **not** a removal candidate.
- **`/investigate` — its own page says it is not a cut.** `wiki/board/2026-11-07-geva-380-r3c-results.md`
  (`status: done`), the page `08` cited as unreadable: none 170/360 = **47.2%**, told 180/360 = **50.0%**,
  **+2.8 pts [−5.8, +11.4]**, 18 tasks × 20 replicates = 720 trials, MDD frozen at 10 points, exposure
  **358 of 360 (99.4%, gate 90%)**, cost *"about 1.52 times a none trial, and a pass cost about 43% more
  told than none"*. Then, verbatim: *"The frozen rule reads FIX-METHOD (power): the primary is above zero and
  its interval includes zero. **It is not a CUT-CANDIDATE.**"*

So the numbers in `08` §2 were right and the conclusion attached to them was not: gstack **retired two
skills whose own frozen decision rules did not classify either as a cut**. That is a different and more
useful lesson than "retire on evidence" — it is the `09` §1 lesson at the org level, *a policy that fires
correctly but silently is indistinguishable from a bug*, here with the policy reading `untested` and
`FIX-METHOD` while the changelog says `cut`. Reported honestly, gstack's own pages are the most valuable
thing in this queue precisely because they print the losing verdicts: three of four `/investigate` pages
read *couldn't test*, and the one gain is labelled *"helps (opens only)"*.

- **Applies here:** directly, and it is a *format* change rather than a new rule. Our reports already say a
  verdict is only as good as the artefact that prints it (`07` §1's lesson); what we lacked is the
  mechanism that keeps a wrong verdict from sitting in a merged file. gstack-evals' answer: *"a merged post
  never changes"* — a correction ships as a **new page** whose `status` supersedes the old one, and
  `docs/all-results.md` carries the current reading. `tools/protocol-check.ps1` should require that every
  `HARNESS-NEWS-*.md` claim of the form "X is cut/retired/won" names the page *and its `status`*. Cost:
  minutes, no inference.
- **Which file changes:** this report's own successor, plus the gate (`tools/protocol-check.ps1`) when the
  rule is adopted; the correction itself is appended to `HARNESS-NEWS-2026-11-08.md` today.

## 3. The scorecard's most transferable positive result: **installed skills do not run**

One sentence in README "What we learned" outranks every item in this queue:

> *"Without a push, agents often ignored skills: in one test where no task named a skill, Opus 5.5 and
> particle-1 opened **none in 363 trials** with gstack installed."*
> and *"in most sessions it ran only after a gstack hook blocked the agent for skipping it."*

So the only measured gain in the whole repo (+22.6 points on `/review`) is **attributable to the hook, not
to the skill's availability**: the skill text alone was opened zero times in 363 opportunities across two
models. README draws the operational conclusion itself: *"You should make sure the steps that matter
actually run, for example with a hook (we haven't run the full review with its hook switched off, so this is
advice, not a measured result)."*

And its next-test list is standing question 2's experiment, already preregistered:
*"**A rule as a hook against the same rule as text.** Is 'run a test after your last edit before you stop'
followed more often when a gstack hook enforces it than when it sits in a skill's text?"*
(`wiki/plans/2026-11-09-geva-448-harness-mechanics-prereg/README.md`).

- **Applies here:** our 25 vendored skills and 4 `~/.omp/skills` entries are delivered by an index in the
  system prompt, which is closer to "text" than to gstack's hook. `09` §7 measured that omp's `turn_end` has
  no return shape, so a Stop-style gate is not expressible; if GEVA-448 finds the hook form beats the text
  form, the honest response is not to write a hook we cannot write but to move the load-bearing rule into
  the **driver** — which is the conclusion `09` §11 item 6 already reached from the other direction.
- **Which file changes:** none today. `docs/EVAL-CELL.md` gains the no-skill / placebo control as the
  default `none` arm; `C:/Users/kevin/iimage/scripts/run-plan.ps1` is where a rule that must run belongs.
- **Instrument + cost:** the zero-open measurement is session-log reading (`subagent`/skill-load records);
  no inference, under an hour. A hook-vs-text arm is a driver change plus one session per arm.

## 4. The claim check: 437 numbers walked back, 8 wrong, 45 that no step prints

`garrytan/gstack-evals` #311, "Publish four corrected results pages after a claim check and a clean-machine
rerun", merged **2026-11-10T10:12:16Z**:

> *"A model from another lab checked each page against its data, and a separate team reran every number from
> a clean machine."* … *"The rerun covered **437 numbers. 384 matched, 8 did not, and 45 are not printed by
> any step.** All 8 mismatches had already been found by the claim check, and each new page corrects them.
> **No verdict or headline moved.**"*

The eight, as the PR lists them, are the shape a numeric audit actually finds: `p = 0.273` not `0.272`; *"2
trials got no verifier reward, and both count as not passing"*; *"The old placebo page's redaction claim was
wrong"*; a gap row *"missing 7 of 12 value fields, not every field"*; *"2 different sessions ran the two
procedure steps"*; *"the planning page's turn counts are 3 to 12, counted over whole sessions"*. Two rules
come with it: **`45` numbers that no step prints are treated as unverifiable, not as verified** — the third
state again — and a superseded page *"can change only its status"*, so the correction is a new file, never
an edit.

- **Applies here:** our reports make numeric claims and no instrument walks them back. `06d` printed a
  README's matrix as a report's finding, and `08` §2 printed a changelog's `cut` as an eval's verdict; both
  would have failed a claim check that asked *which file prints this number*. The `45 not printed by any
  step` category is the one we would fail hardest: `08` §2's "18-task × 20-trial" is printed by the page,
  but "**is cut**" is printed by no page in the lab.
- **Which file changes:** a new `tools/claim-check.py` (not written today), plus `README.md` rule 6 gains
  the missing clause: *a claim must name the artefact that prints it, and its status.*
- **Instrument + cost:** the existing gate is the home; about two hours of operator time; the known-bad
  case already exists (`08` §2) so the checker can be shown red before it is trusted (rule 7).

## 5. `EveryInc/compound-engineering-plugin` v3.37.1 (2026-11-09T22:23:10Z): our own harness is the thing that lied

`09` §12 recorded "no release after v3.37.0". There is one now, and three of its nine fixes are about **omp**:

- **#2043 — omp cannot attest its own serving model, and the skip was routine.** *"Under oh-my-pi (omp) the
  host-attestation snippet leaves the serving family `unknown`, which is correct because **omp sets
  `CLAUDECODE=1` whatever model serves it**. The cross-model worker then refuses an unknown family before
  any egress … **In one real session a six-lens review shipped without its independent lens.**"* The fix
  reads omp's own record: *"`PI_SESSION_FILE` points at a session JSONL whose `model_change` entries carry
  `provider/id`"*; first-party prefixes only (`anthropic/claude-*`, `openai/gpt-*|codex-*|o<digit>*`,
  `xai/grok-*`, `google/gemini-*`); *"The latest default-role entry names the model. Entries for other
  roles (`smol`, `subagent:*`) are ignored"*; a `fallback`/`temporary` switch or a torn `jq` parse *"fails
  closed to `unknown`"*. And the reporting half: the orchestrator now says *"report a worker skip of `host
  serving family unattested` plainly in Coverage instead of as a routine not-run."*
- **#2045 — a test that skipped where the tool was absent reported green, and the CLI contract moved under
  it.** *"Starting with omp 18.18, `omp install --dry-run --json <local path>` returns only `{dryRun,
  action: "link", path}` and never reads `package.json`, so the test's name and manifest assertions failed
  on any machine with a current omp. **CI runners have no omp, so CI skipped the test and missed the
  failure.**"* The replacement runs a real `omp plugin link` into a throwaway `HOME`, `PI_CODING_AGENT_DIR`
  and `XDG_*_HOME`, *"passes on omp 18.18.5"*, and the existing `~/.omp/plugins/node_modules/…` symlink was
  unchanged afterwards.
- **#2044 — what a subagent brief owes the child.** *"A subagent brief now has to carry what the child cannot
  recover on its own: **the user's stated limits on its work, a stop rule that says what to hold and what may
  continue, and a report of anything refused, skipped, or left unverified**"*, because *"One recorded Codex
  `ce-code-review` brief said exactly that and still dropped a constraint the user had given."* The stop
  rule's wording is the transferable part: *"when the harness refuses an action or a step can't run here:
  hold that step, don't reach the same result another way, keep finished edits, and finish the independent
  parts."* Evidence: live A/B cells on Claude and Codex, one trial per cell, fixtures added to
  `tests/skill-eval-cell/catalog.ts`.

Also in the release, unrelated but on our axis: #2041 *"ignore fork PRs in manual parent/dependent
discovery"* — `gh pr list --head/--base` *"match by branch name only, not by repository"*, so a stranger's
fork branch named `dev` became our PR's parent. Name-as-identity, third instance in two days (§7, §11).

- **Applies here:** all three. (a) `PI_SESSION_FILE` is the only durable record of *which model served this
  turn* — our lab's whole "route local vs cloud by task shape" discipline and any artefact header should
  quote it rather than guess, and `lab-evidence-discipline` gains "an attestation that cannot know says so
  in the result, not in a log". (b) Our `tools/protocol-check.ps1` has the same skip-reports-green shape that
  #2045 fixed: it must distinguish *checked and clean* from *could not check*. (c) `run-plan.ps1`'s brief is
  #2044's object.
- **Which file changes:** `skill://lab-evidence-discipline` (attestation rule), `tools/protocol-check.ps1`
  (skip vs pass), `C:/Users/kevin/iimage/scripts/run-plan.ps1` (§9).
- **Instrument + cost:** (a) read one `PI_SESSION_FILE`, minutes; (b) the gate's four arms, minutes;
  (c) the brief edit is free, the A/B is one session per arm.

*[Inference, stated as such]* CE validated #2045 against **omp 18.18.5**; our `omp --version` is
**18.18.3**, so the release line has moved at least two patches past this box. That is not a defect, but the
vendor-pin question (`09` §7) is now also a *tool* version question, not only a skills one.

## 6. gstack #4258 (merged 2026-11-10T01:33Z): a partial record verified as a full pass

The audit's reproduction is four lines long and is the best worked example this month of a gate that reads a
record it did not write:

> *"After a full run failed on `secrets` (`github.pat`), following pregate's own 'rerun `--stage tests`'
> hint gave `PREGATE_VERIFY: ok` with the token still in HEAD. `gstack-pregate --only strays` (checks=1)
> also verified as a full pass. docs/pregate.md already called such runs 'not evidence', but the code didn't
> enforce it."*

The fix has three parts worth copying: `verifyPregate` refuses `PREGATE_INCOMPLETE` *"unless the record holds
every registered check"* and *"The message names what is missing: `pregate.json holds checks=1 of 8 (missing:
regen, secrets, …)`"*; the printed line becomes `PREGATE: checks=N of M`; and a same-tree re-run **keeps the
checks it did not run from the record it replaces** (`PREGATE_MERGED: kept …`), *"so a same-tree rerun can no
longer drop an earlier `secrets` failure."* Its test *"failed 5 of 5 on main f75ce6f (including the audit
repro) and passes 5 of 5 here."*

- **Applies here:** `run-plan.ps1`'s suite gate and `tools/protocol-check.ps1` both judge a *result*, never a
  *record's completeness*. A suite gate re-run after a partial run is exactly the shape that would let a
  failure disappear here, and the fix is data, not prose: the record carries `checks=N of M`, a re-run merges
  by tree rather than replacing.
- **Which file changes:** `tools/protocol-check.ps1` (`checks=N of M` on the pass line, incomplete = refuse),
  and a driver task for `run-plan.ps1`.
- **Instrument + cost:** one fixture — a record with 1 of 8 checks — in `tools/fixtures/`; minutes, no
  inference. This is the first gate improvement in three days with a *known-bad* case already published.

## 7. gstack's release and the day's other merges: markers, origin, and someone else's worktree

**Released v1.99.0.0 (2026-11-10T01:29:14Z, `VERSION` = 1.99.0.0, changelog entry dated 2026-11-09).** The
entries that matter to us, in its own words:

- **The phase marker must survive the harness's own paraphrase.** `/autoplan` *"no longer stops after a phase
  with `publication_missing` when Claude Code saves the phase report as a summary that opens with another
  sentence"*; the guard *"only counted a phase declaration at the start of a line, so the run died after
  Phase 1"*. It now *"also counts one that starts a sentence in plain prose"* and still refuses *"a
  declaration inside quotes or inline code, one after an example or template introduction on the same line, a
  negated or future one, a list item, a heading and another phase's number …"*. That accept/refuse list is
  the operational form of `09` §11 item 6: enforcement lives in the ledger, so the marker grammar has to
  tolerate the host's summarisation **and** refuse the lookalikes — a negated marker is not a marker.
- **The archive check gained the third state.** *"It now accepts only `OPEN`, `CLOSED` and `MERGED` and exits
  **3** with `ARCHIVE_PR_STATE_UNKNOWN` on anything else, on both `thread` and `landed`"*; a failed CI read
  shows as `ci=unknown (CI read failed: <reason>)` *"and the open PR still refuses"* — the refused action
  survives a failed read instead of defaulting to "closed".
- **A per-note process spawn was three months from a lock it could not release.** `land --pin` rebuilt queue
  state by running *"one `git cat-file blob` process per note, so every land and first READY took 14 to 15 s
  on the live 1,442 notes and grew about 8 s a week, on course to pass the **120 s command timeout** in about
  three months, **where a killed land leaves the land lock held**"*; one `git cat-file --batch` takes *"about
  120 ms per rebuild … byte-identical records"*.

**Merged today, each with a rule attached:**

- **#4270 (2026-11-10T06:36Z)** — *"Warn when a branch-only run hides a red PR check, and make ready refuse
  when its note or base is missing"*, with **#4254** *"refuse when its READY note doesn't reach origin"*. This
  is our `AGENTS.md` rule *"Verify `origin`, not the tree"* (learned 2026-11-07) finally enforced by a tool.
- **#4267 (07:15Z) and #4282 (09:34Z)** — `gstack-uninstall` *"no longer deletes work that #4241 still lost
  on main: a worktree nested inside another `.gstack-worktrees/` checkout, a locked worktree, a submodule
  commit that exists nowhere else, a `.gstack/` that is its own git repo … and a worktree edited while the
  confirmation prompt waits"*, exit **2** with a `fix:` line. The doc that said `rm -rf .gstack
  .gstack-worktrees` was rewritten.
- **#4284 (15:55Z, GST-2338)** — six more checks that *"failed on correct work or raced their own fixtures"*,
  the second daily pass in two days (`09` §3 was the first, seven checks). Three shapes: an eval fixture's
  *"command interface never listed"* the command the skill tells the model to run, so *"The model followed the
  interface, refused to run the undeclared command and stopped"*; a detector that counted *"Aside isn't
  available"* as an Aside drive; a defer detector that counted *"the step stays blocked on you"* as an offer
  to defer. Each repair keeps its negative controls *"written down, not assumed"*.

- **Applies here:** (a) the marker grammar is the same artefact our ledger markers are, and a negated marker
  counted as a marker is exactly how a gate is fooled; (b) `/tmp`-style cleanup is what `docs/PARALLEL-WORKERS.md`
  tells a worker to do to its worktree, and gstack's list of what it nearly deleted is a free specification of
  what "safe to delete" must exclude; (c) #4270/#4254 is the mechanical form of a rule we only have in prose.
- **Which file changes:** `docs/PARALLEL-WORKERS.md` (the delete-time exclusion list), `run-plan.ps1` (verify
  the merge by ref, not by a local branch), and the marker grammar wherever the driver prints a phase line.
- **Instrument + cost:** a locked-and-dirty worktree fixture plus a two-line delete check; no inference.

## 8. Moved, with no finding for us

- **`vercel-labs/skills`** — six commits today, 2026-11-10T07:13Z to 08:29Z, all in the installer and the
  lock, and two are data-loss class: #2723, *"Installing a flat skill whose name matches a category … ran
  `rm -rf` on `~/.hermes/skills/research/` and deleted every nested skill, even with `-y`"* (new
  `SKILLS_CATEGORY_DIR_CONFLICT`, and a category is distinguished from an installed skill by *"A category
  never has a root `SKILL.md` and an installed skill always does"*); #2724 *"check all install targets
  before writing, so a refused symlink install leaves no canonical copy"*; #2726 *"Project updates read the
  locked `skillPath` directly from the clone … a symlinked skill directory or `SKILL.md` could resolve
  outside the clone"*, now requires the realpath of both to stay inside the realpath of the clone, else full
  discovery. Release still **v1.7.6 (2026-11-03)**. That is the vendor-lock idea of `09` §8 arriving with
  its safety rules attached; still not installable mid-scan (Node >= 22.20, telemetry).
- **`UKGovernmentBEIS/inspect_ai` #6428 (merged 2026-11-10T14:08Z)** — *"each separate `eval()` or
  `eval_set()` call gives the task a new `task_id`, while reuse is decided by task identifier"*, so a failed
  run followed by a successful one *"re-runs every sample, and every later call returns two success logs for
  the one task"*. Name-vs-id again, in the runner we would use for a config axis.
- **`cursor/plugins`** — moved today (2026-11-10T03:28Z) with two third-party plugin additions
  (`metricool-plugin`, Databricks Genie). No change to the plugin model; standing question 1 unchanged.
- **`amd/gaia` v0.26.0-rc16 (2026-11-10T15:36:44Z)** — new to this queue; an agent product whose marketing
  claims it *"uses coding-agent skills, evals and an auto-fix loop to build and improve agent harnesses"*.
  The release notes are about *"Dynamic tool loading is on by default"* plus a `search_tools` tool that
  *"finds any tool or installed skill it missed"* — tool *retrieval* instead of loading every tool, a
  plausible answer to skill-index growth in a system prompt. Its commit `1a0328d7` *"stop edits to files
  owned by another process"* is our "one writer per file" as code. Recorded as a source, not a finding: the
  harness-improvement claim is on its marketing page and no dated artefact backs it.
- **`no-mistakes`** — moved twice, both useful: **#1754 (2026-11-10T14:02Z)**, *"`Host.GetChecks` was
  combining stdout and stderr … A warning on stderr broke JSON parsing even when the command succeeded"*,
  fixed with the existing `stdoutOnly` helper while *"When `gh` fails, the step still fails closed"* and
  keeps the stderr text; and **#1748 (2026-11-09T18:29Z)**, a **read-only** `axi pr-verify` that *"reuses
  that parser and reports match, mismatch, malformed, or absence with a reason"* — explicitly *"before
  spending another such run"*, with four outcomes and no writes. Our gate already prefers stdout; what it
  lacks is the read-only verdict command that answers "is this record mine?" without a run.

## 9. People: Gergely Orosz (2026-10-20) and Latent Space's harness essay (2026-08-22)

Two rows read, as the queue allows. Both predate this window; neither row had been read, so these are queue
findings, not news, and the dates are stated for that reason.

**Gergely Orosz, "What's the ROI of software engineers' spending on AI?"** (`newsletter.pragmaticengineer.com`,
published **2026-10-20**, `meta-article:modified_time` 2026-10-21T15:11Z; paid after section 4, so I report
only what the free part prints). The row's question — *what are teams actually paying for, in harness terms?*
— gets a measured answer that splits spend from throughput:

- CodeRabbit: **+113%** weekly and **+127%** monthly PRs, and on 20,000 tracked devs **+128%**; Gitar's
  tiers include teams at **60+ PRs/dev/week**.
- 27 companies: spend is unrelated to size (a 2-person .NET shop at **$3,000/dev/month** doing *"1-2 PRs per
  day, and now it's 10+"*, against a 1,500-engineer public company capping at **$150**); a quant shop at
  **$8M/month** (16× January) and *"$1,600/dev/month"*; spend *"peaked during the summer, and is falling"*.
- **The harness-shaped finding: throughput and spend diverge, and the discriminator is whether the team kept
  its review standard.** A $1,500/dev hospitality company: *"We aim to maintain the previous PR standard in
  terms of PR size and quality … PR frequency has not much changed"*, with an agent built *"to review PRs and
  point out, e.g., large PRs, verbose code"*. A 5,000-engineer public company: **PR frequency flat while
  "PRs have exploded in size and have 3x as many lines of code per change request as before"** — Beck's
  square law (`09` §9), from an independent source eleven days older. A $2,000-cap company's *"AI skill that
  looks for common reasons why you might be burning tokens … whether you are running too many loops, or
  using subagents"*, before a human approves any increase — a **spend-diagnosis skill as the gate**, which is
  the productised form of the cost-per-outcome calculator `07` §8 asked for.
- Orosz's own section 7 title is the answer to his row's question: *"What's the ROI of AI? A question that
  few companies seem able to answer – at least for now."*
- **What it changes here:** nothing in a file, but it ranks our gaps: our ledger can price a task and cannot
  say whether the *team's* standard held, and the two cheapest instruments named by a third party are PR size
  at merge and a spend-diagnosis pass. `docs/EVAL-CELL.md` should record the no-change-in-frequency /
  3x-in-size pair as the expected signature of a harness that adds throughput without adding trust.

**Dan McAteer, "The Evolution of the Agent Harness"** (`latent.space`, **2026-08-22**, 9 min). The queue's row
is `swyx / Latent Space` — this is the outlet, not swyx's byline, and that difference is recorded rather than
smoothed. The essay answers the row's question (*which harness patterns are being productised?*) with a
sequence rather than a list: Harness 1.0 *"Bolt-On"* (ReAct on paper -> AutoGPT's premature autonomy ->
Cursor/Copilot's *"Retreat to Human in the Loop"*, where *"95% reliability per-step over a 20-step task
results in a ~36% average success rate"*), Harness 2.0 *"Co-Training"* (RL inside the harness; the model
absorbs compaction, so *"the harness can shed the scaffold"* — Anthropic *"recently deleted 80%"* of Claude
Code's system prompt), Harness 3.0 *"Attention"*: *"The measure of the pace of agent harness evolution is how
much of the harness you get to delete, while retaining the same capability level"*, and
*"The harness becomes the agent's interface to the human that operates it"* — his prediction that within a
year every agentic company ships a *"human attention policy surface"* the way they all shipped `AGENTS.md`.
Its citation for "half the agent is the harness" is **Harness-Bench**, which I read instead of the summary:
arXiv **2605.27922**, published **2026-05-27**, 106 sandboxed offline tasks, **5,194 trajectories**, and the
abstract's own conclusion: *"agent capability should be reported at the model-harness configuration level
rather than attributed to the base model alone"*, with *"recurring execution-alignment failures, where
plausible reasoning becomes decoupled from tool feedback, workspace state, evidence, or verifiable output
contracts."*
- **What it changes here:** the vocabulary for our own ledger and eval cells (`docs/EVAL-CELL.md`): a cell is
  a **configuration**, and a model-only claim is not a claim. The essay's 52.4–76.2 spread figure is the
  blog's reading of the paper; the paper I read supports the design and the configuration-level conclusion,
  and I am not restating a spread the abstract does not print.

## 10. Ranked shortlist (7)

1. **A claim must name the artefact that prints it, and that artefact's status.** `08` §2's "cut" is printed
   by no page in gstack-evals; today's §1–§2 is what reading the report instead of the changelog costs.
   Adopt gstack-evals' mechanism: a correction is a new page with `status: superseded` on the old one, never
   an edit. *Why first:* our own record is the only instrument every other item depends on, the correction
   has to ship today, and the known-bad case is in the repo.
2. **`tools/claim-check.py`: walk every number in a report back to the file that prints it** (§4: 437
   numbers, 384 matched, 8 wrong, **45 printed by no step**, and *no verdict moved*). Show it red on `08` §2
   before trusting it (rule 7). *Why second:* no inference, two hours, and it is the mechanism behind item 1.
3. **Report the model-harness configuration, not the model** (§9: Harness-Bench, 106 tasks, 5,194
   trajectories, "capability should be reported at the model-harness configuration level"). Our 9/9-across-
   four-tiers extraction result is a statement about one configuration, and should say so. *Why third:*
   free to adopt, and it fixes the framing of every future cell.
4. **A rule that must run belongs in the driver, not in a skill's text** (§3: **0 opens in 363 trials**; the
   one measured gain fires *after* a hook blocks the agent; `09` §7 says omp cannot express that hook). Move
   the load-bearing checks into `run-plan.ps1` and treat skill text as advice. *Why fourth:* it is the
   operational conclusion of two independent sources and of our own harness limit.
5. **A record's completeness is part of its verdict** (§6: `PREGATE_INCOMPLETE`, `checks=N of M`, and a
   same-tree re-run that *keeps* checks it did not run). Our gate prints `2 error(s) all accepted, 3
   warning(s)` and never says `checks=N of M`. *Why fifth:* the fix is a fixture plus one line, and a
   published reproduction exists.
6. **Subagent briefs: user limits, a stop rule, and a report of what was refused or unverified** (§5 CE
   #2044, with the recorded brief that dropped a user constraint anyway). Edit the brief template in
   `run-plan.ps1`. *Why sixth:* free to write; the A/B costs one session per arm; and it is the only item
   that changes what a worker *does* rather than what we record.
7. **Do not send grading to the cheap tier** (§1 README's Jev replay: routing to a fast decision model cost
   *"0.2% to 6.8%"* but *"lost accuracy on gstack's grading calls (−9.9 points [−18.5, −1.2])"*, and
   particle-1 alone matched or beat the routing on **7 of 8** decision points). Our `smol`/`plan` roles are
   DeepSeek flash; keep judgement and grading off them. *Why last:* it is a config rule outside this repo
   (`~/.omp/agent/config.yml`), so it lands as a note, not an edit.

**Deferred, deliberately:** adopting `npx skills` or its lock (§8 — the six commits show the shape and its
hazards, but Node >= 22.20 and a harness change mid-scan stay out of a reading-only run); `amd/gaia` (§8 —
one pattern, no dated claim behind the harness-improvement marketing); re-deriving gstack's hook-vs-text
answer (§3 — GEVA-448 is preregistered, so waiting is cheaper than a second experiment); the Cohere/Dziri
agent-team cost claim, which appears only in aggregator articles (`pivotbuild.ai`, `pulse.adyog.com`) with no
primary artefact located today — recorded as **unconfirmed**, not as a finding; and the skill-directory
aggregators (`openagentskill.com` filled today's search results with machine-generated "Eval report" pages,
"Trust Score 89", no method) — noise, as `09` recorded.

## 11. Checked and nothing moved

- **`anthropics/skills`** — `pushed_at` 2026-11-06T22:32Z, unchanged since `07` §2; still 4 commits past our
  pin `683bc88`, and `AGENTS.md`'s "source-available only, do not redistribute" line is still false after the
  Apache-2.0 relicence. Re-measured today, not fixed.
- **`addyosmani/agent-skills`** — `301b02b1` (2026-11-01T19:24Z), unchanged; vendored at `1401c8b`.
- **`obra/superpowers`** — upstream `22f0b463` (2026-11-03T23:24Z), release still **v7.0.2**; vendored
  `8ca22db`, still unregistered.
- **`mattpocock/skills`** — newest default-branch commit still **`4ae2317d` (2026-10-31T14:23Z)**; the
  2026-11-09T14:03Z `pushed_at` is the issue comment `09` §12 already identified. Release v1.3.2 (2026-10-29).
- **`dsifry/harnesseval`** — `fc46fb01` (2026-10-27T02:06Z). **`prime-radiant-inc/superpowers-evals`** —
  pushed 2026-10-21, newest commit `e64684cd` (2026-09-12). **`ai-evals-course/evals-skills`** — commit
  `80d5f7b0` (2026-09-24), `pushed_at` 2026-10-24. **`asmartbear/asb-skills`** — `fe5c300f` (2026-10-22).
  **`prime-radiant-inc/smevals`** — 2026-08-11. All dormant, none re-read.
- **`agentskills.io` specification** — not re-read: undated page, no changelog, `08` recorded it unchanged on
  2026-11-08. A source limit, not a finding.
- **`omp`** — `omp --version` still **18.18.3**, same as `09` §7; `omp read omp://hooks.md` still lists
  `turn_end`/`agent_end` with no return shape, so `09` §11 item 6 stands unchanged. CE's #2045 ran green on
  18.18.5, so the release line is ahead of this box (§5).
- **`garrytan/gstack`** — released **v1.99.0.0** today, so this is movement, not a quiet item; listed here
  only because `09` §12 said "unreleased on 1.98.0.0" and that is now false.
- **Inference** — none run, no benchmark, no gate lowered. `09`'s rule stands: a marginal-gain measurement
  costs a lab slot, and this scan had no lab slot to spend.

## 12. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `garrytan/gstack-evals` | **now readable, read first-hand** — public (3 stars, created 2026-10-27); scorecard read; **corrects `08` §2**: `/plan-eng-review`'s 15/16 panel *"ran no gstack setup, so it measured no skill effect"* and its admission run read FIX-METHOD (saturation) at **0/18** exposure, while `/investigate`'s page says *"It is not a CUT-CANDIDATE"*; 7.1× cost confirmed; #311 claim check (437 numbers: 384 matched, 8 wrong, 45 unprinted) |
| `garrytan/gstack` | **moved** — v1.99.0.0 (2026-11-10T01:29Z): phase-declaration grammar, `ARCHIVE_PR_STATE_UNKNOWN` exit 3, note rebuild 15 s → 120 ms; #4258 `PREGATE_INCOMPLETE`, #4270/#4254 refuse an unreached READY, #4267/#4282 uninstall keeps locked/nested/dirty worktrees, #4284 six more misreading checks |
| `EveryInc/compound-engineering-plugin` | **moved** — v3.37.1 (2026-11-09T22:23Z): #2043 omp attestation via `PI_SESSION_FILE` (omp sets `CLAUDECODE=1` for any model), #2045 `omp install --dry-run --json` contract change and a test that skipped where omp was absent, #2044 the subagent-brief contract |
| `kunchenguid/no-mistakes` | **moved** — #1754 stdout-only CI JSON, #1748 read-only `pr-verify` verdict before another run |
| `vercel-labs/skills` (`npx skills`) | **moved, unreleased** — six installer/lock commits 2026-11-10T07:13–08:29Z incl. a category-dir `rm -rf`, check-all-targets-before-write, and realpath containment for locked paths |
| `inspect` (`UKGovernmentBEIS/inspect_ai`) | **moved** — #6428 `eval_set` task-identity bug (re-runs and double-returns a task logged by separate runs) |
| `Harness-Bench` (arXiv 2605.27922) | **new** — 2026-05-27, 106 tasks, 5,194 trajectories; capability belongs at the model-harness configuration level |
| `latent.space` (Dan McAteer) | read — "The Evolution of the Agent Harness" (2026-08-22): harness 1.0/2.0/3.0, deletion as the progress metric, the attention-interface prediction |
| `newsletter.pragmaticengineer.com` (Gergely Orosz) | read — "What's the ROI of software engineers' spending on AI?" (2026-10-20, paid after §4): PR throughput up 2× platform-wide, spend unrelated to size, one company flat on frequency with **3× PR size**, and a spend-diagnosis skill as the gate |
| `amd/gaia` | **new, no finding** — v0.26.0-rc16 (2026-11-10T15:36Z): dynamic tool loading + `search_tools`; harness-improvement claim is marketing only |

---

## Correction appended 2026-11-11 (this report's claims are unchanged)

**`docs/EVAL-CELL.md` does not exist.** §3 and §10 both say a change lands in `docs/EVAL-CELL.md`, and no such
file was ever written: `harness-lab/docs` holds `DASHBOARD.md`, `GITHUB-PROJECTS.md`, `PARALLEL-WORKERS.md` and
`UX-EXPECTATIONS.md` only, and `ls`/`find … -iname '*EVAL*'` at depth 3 over `harness-lab`, `iimage`,
`ai_bench/image-models-20261020` and `local-llm-lab` finds no `EVAL-CELL` file (checked 2026-11-11). The cells
referenced are real (`EveryInc/compound-engineering-plugin/tests/skill-eval-cell/`, gstack-evals' preregistration
trees); the file named as their home here was a plan, and a named target that does not exist reads exactly like a
target that does. The items stand; their destination is "create `docs/EVAL-CELL.md` first". Recorded in
`HARNESS-NEWS-2026-11-11.md` §12.
