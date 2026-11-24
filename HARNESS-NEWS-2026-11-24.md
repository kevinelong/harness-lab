# HARNESS-NEWS-2026-11-24 - the fix made the skill run in every session and it still named fewer flaws than no skill at all, and a release gate that reads a harness benchmark was wired up on the same day

**Scanned 2026-11-24**, window = `2026-11-23T16:15Z` -> `2026-11-24T16:15Z` (since `23`'s report was written).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack-evals`, `garrytan/gstack`, `garrytan/g-harness-evals`,
`amd/gaia`, `UKGovernmentBEIS/inspect_ai`, `kunchenguid/no-mistakes`, `EveryInc/compound-engineering-plugin`, `cursor/plugins`,
`anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `vercel-labs/skills`, `mattpocock/skills`,
`agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`; `curl` over ten feeds/pages (Willison, Fowler, Ronacher,
Latent Space, Pragmatic Engineer, SVPG, Product Talk, Tidy First, Gilad, `agentskills.io` spec); `omp --version`;
`find`/`grep`/`python` over `C:/Users/kevin/.omp` (60 vendored `SKILL.md` frontmatter); `powershell -File
tools/protocol-check.ps1` twice, once against a throwaway empty directory inside this repo (removed); `grep` over
`C:/Users/kevin/iimage/logs` and `sed` over `C:/Users/kevin/iimage/scripts/run-plan.ps1` (read only). Nothing written outside
this repository.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts), `11` (a published eval
found its own images leaking the answer), `12` (three of four eval stages stopped for supply), `13` (a decision router
cost 29.7% more), `14` (two harnesses found the gate defect from opposite signs), `15` (our gate passes on a repository
with no instruments), `16` (the enforcement point lost to prose), `17` (a plain request beat the engineered chain by
37.9 points), `18` (the described skill-entry route measured 0 of 60), `19` (the route that fires is a line before the
turn), `20` (the route got better and the outcome did not move), `21` (the front page lost the claim), `22` (a
description that orders a load loses on fit), `23` (a helper's refusal scored as non-exposure).

**The day's result is the before/after of a skill repair, and it is a null against the skill.** `gstack-evals` **#447**
(merged `2026-11-24T03:03:43Z`) reran `/cso` on the **same 52 real advisories** after the fixes `23` described. The fixes
worked exactly as designed: the procedure ran in **104 of 104** sessions (Opus 40 of 52 before, particle-1 52 of 52), no
session was stopped by the symlink refusal, no session hit a limit, and `/cso` cost **$0.77 a session against $3.90** for
a plain "audit this repo" request. The named rate did not move: Opus 5.5 **4 of 51 against the plain audit's 12 of 51**
(**-15.7 points, 95% interval -28.6 to -4.1**, Holm p 0.021), particle-1 **7 of 52 against 13 of 52** (**-11.5 [-23.1,
-2.0]**, p 0.028), and against `/cso` **before** the fixes Opus went **3 of 52 -> 4 of 52** (**+1.9 [0, +6.3]**), particle-1
**7 -> 7**. Both models are **CUT-CANDIDATE** under the preregistered rule. The mechanism the post names is an instrument
parameter, not a skill defect: `/cso` reports **1.7 findings a session against 14.8**, and only the **first 10 findings** of
each session are judged - within that window the hit rate is about the same (4 of 89 scored findings against 13 of 385 on
Opus), so a short list at the same precision names fewer flaws.

**And on the same day a harness-level benchmark became a release gate.** `gstack` **#4755** (merged `2026-11-24T06:47:22Z`)
makes every stable release plan print one `BENCHMARK:` line read from `gstack-evals`' weekly record - *"Is Gstack this week
significantly better than last week?"* (Garry, 2026-11-21) - with the code to hold a cut on a measured drop tested and
**switched off until two weekly records have arrived on time**, and a live read today printing `BENCHMARK: none (no weekly
record published yet) (report only)`. That line is the shape our own gate lacks: absence announced, the gate's power
disabled, and a stated condition for enabling it.

**Measured here:** our gate still returns `protocol: all checks passed`, **exit 0**, on a directory with no instruments at
all (re-run today against an empty throwaway directory inside this repo), so the defect `15` found on 2026-11-15 stands
nine days later - while `#4755`'s absence branch names the absence and keeps the hold off. And our driver's lock is still
decided by **age** (`run-plan.ps1:232`, `$age.TotalMinutes -gt 2`), with no owner recorded and no takeover line.

## 1. `gstack-evals` #447: the repair that worked, the verdict that did not move, and the 10-finding window

`#447` (GEVA-583, merged `2026-11-24T03:03:43Z`) publishes `wiki/board/2026-11-24-geva-583-cso-rerun-results/README.md`,
run against the preregistration `#445` merged `2026-11-23T15:27:54Z`. Paid spend **$74.45**, every lease settled, one VM,
destroyed. Arms: new `/cso` at gstack `a3ecfd53` (104 sessions), the plain audit and old `/cso` at `5afef04e` reused from
the parent's stage 2, on the parent's 52 stage-2 units with the tree digest checked before each session.

| measure | result |
|---|---|
| Exposure, new `/cso` | **52 of 52** on each model; helper reported partial scope in 102 of 104, "not assessed" in 2 |
| Named, Opus 5.5 (51 pairs) | **4 (7.8%) vs plain audit 12 (23.5%)**, -15.7 [-28.6, -4.1], Holm p **0.021**, 9 plain-only / 1 cso-only |
| Named, particle-1 (52 pairs) | **7 (13.5%) vs 13 (25.0%)**, -11.5 [-23.1, -2.0], Holm p **0.028**, 6 plain-only / 0 cso-only |
| New vs old `/cso`, named | Opus **4 of 52 vs 3 of 52** (+1.9 [0, +6.3], p 0.64); particle-1 **7 vs 7** (0 [-9.4, +9.6]) |
| Findings per session, new / plain / old | Opus **1.71 / 14.80 / 0.73**; particle-1 **3.13 / 14.33 / 2.02** |
| Sessions with no finding, new / plain / old | Opus **28.8% / 0% / 57.7%**; particle-1 **13.5% / 30.8% / 40.4%** |
| Pooled precision over scored findings | Opus **4 of 89 (4.5%)** vs **13 of 385 (3.4%)**; particle-1 **7 of 163 (4.3%)** vs **14 of 343 (4.1%)** |
| Cost per session, new vs plain | Opus **$0.77 vs $3.90**; particle-1 **$0.15 vs $1.51** |
| Failed tool calls | **47 of 104** sessions in the new arm against **22 of 104** in the old |

- **The measurement hole is printed, not hidden**: *"Only the first 10 findings in each session are scored ... Whether the
  plain audit's findings past the 10th hit at the same rate was not measured."* The plain audit went past 10 findings in
  **43%** of Opus sessions and **56%** of particle-1 sessions; `/cso` never did. So the session-level "named" verdict is
  robust, and the *precision* comparison is a comparison inside a window only one arm fills.
- **The judge check passed on the fallback route**: GPT-6.2 Astra on 85 parent gold reports + 10 pilot + 24 counted new
  reports drawn by the frozen seed, every gate met including the 100-gold floor, the check itself sealed, only release
  booleans printed.
- **Three infra ends, one guard that did not hold**: three counted cells died in under a minute with `No such image`
  because two parallel lanes building one unit share a tag and one build's cleanup removed the image the other was about
  to tag; each got the plan's one whole-session retry and completed. A refused launch then raised a finalize halt the
  driver stored under a different event than its list of standing halts reads - *"The halt above should have held the next
  launch until a relaunch named it. It didn't"* - fixed in this PR with a test.
- **What gstack's maintainer is told**: the fixes raised how much `/cso` reports and made it run every time; the named rate
  did not move; the open question is a version that *"doesn't narrow its final report"*.

**Does it apply here?** Two things, one of them about our gate and one about how we read our own numbers.

1. **A repair that fixes the exposure can leave the outcome flat, and only the exposure column shows it.** Our nearest
   analogue is the census from `19`: **0 of 114** driver briefs name a skill handle. If a brief is edited to name one, the
   census will report exposure - and it will still tell us nothing about whether the task came out better, because our
   ledger has no outcome column (`PLAN.json`: 110 tasks, all `done`, 0 timed out).
2. **The scoring window is a verdict parameter.** `#447` decided "named" over whole sessions (robust) and "precision" over
   the first 10 findings (a window only one arm fills). Our instruments have the same silent cap: `tools/protocol-check.ps1`
   prints `spec check: 61 checked, 2 error(s) all accepted, 3 warning(s)` - the "61 checked" is the only denominator
   printed, and no line states how many checks the *gate* ran against how many exist.

**Files**: `tools/protocol-check.ps1` (print `checks=N of M`; a `no-instruments/` fixture whose absence must fail);
`docs/EVAL-CELL.md` (a row per cause, and an `outcome` column beside `exposure`).
**Instrument**: `tools/protocol-check.ps1 -Repo <empty dir>` must exit non-zero - measured today it exits **0**, so this
instrument already catches the defect and currently fails.
**Cost**: about an hour, no model spend.

## 2. `gstack-evals` #446: the review moved what the builder avoided and not what its tests caught, and the judge's allowed revision made it worse

`#446` (GEVA-543, merged `2026-11-24T01:52:46Z`) publishes attempt 3 of plan-eng-review on **64 real merged fixes** from
52 repositories (Go 31, Python 20, Node 11, Rust 2), each fix public from 2026-07-01 (after Opus 5.5's stated cutoff), the
functions the fix touched stubbed out and a plan written that says nothing about the bug. **576 reviews and 704 builds**,
no gaps, no limit stops, coverage 1.00 in every arm. Scoring needs no judge: half for passing the real fix's own failing
cases (avoid), half for a test that fails on the real buggy tree and passes on the fixed one (catch).

| Arm | Composite | Minus plain [95% CI] | p | Holm p | MDD of this reading | Exposed |
|---|---|---|---|---|---|---|
| plain (no gstack) | 39.5 (avoid 50.9, catch 28.1) | | | | | |
| standalone `/plan-eng-review` | 40.8 | **+1.2 [-4.1, +7.4]** | 0.68 | 0.68 | 8.3 | 189 of 192 |
| autoplan's eng phase | 42.6 | **+3.1 [-2.0, +8.6]** | 0.23 | 0.47 | 7.6 | 190 of 192 |

- **The split is the finding**: eng phase's **avoid +8.8 [+3.9, +14.7], p 0.0003** (1 unit worse) against **catch -2.6
  [-10.6, +5.3]**; standalone **avoid +4.0 [-1.3, +10.4]**, **catch -1.6 [-8.9, +5.7]**. Skill-reviewed builders wrote
  more test lines (274.3 and 217.0 against 201.7) and **more of their tests failed to compile when moved onto the buggy
  code** (catch-transplant drops 63 and 59 of 192 against 46). The post's own reading: *"the test-plan half of the review
  ... doesn't produce tests that catch the bug more often than a plain review"*.
- **A review of any kind barely moved the builds**: plain review against none **+4.3 [-2.2, +11.1]**; the fixed 120-word
  generic checklist scored **34.0**, below no review's **35.2**.
- **The judge failed its check twice**: GPT-6 Astra reached **kappa 0.743** against two-labeller gold on the original
  rubric, then *"credited the fixed generic checklist (the stock control, which should never score)"*, and the plan's one
  allowed rubric revision fell to **0.373** against the 0.60 bar. Judged numbers are reported as description only, both
  rubrics side by side.
- **Cost and length**: skill reviews averaged **6,007 and 5,928 words** against **1,363**, at **$1.98 / $1.96 a review
  against $0.42**; builds $0.77 / $0.67 against $0.51.
- **Exposure by a different route than the skill list**: *"No session in any arm called the Skill tool. Both skill arms
  opened their skill files by path"*, with a Stop hook holding the session until the procedure's outputs existed, and the
  frozen detector reading 189 of 192 and 190 of 192 as having run the procedure.
- **The pilot carried the movement**: eng phase **+9.2 [+1.7, +19.2]** on the 20 pilot units against **+0.3 [-5.4, +6.2]**
  on the 44 units outside the pilot. The length-adjusted sensitivity line extrapolates to +10.2 / +22.6 "at equal review
  words" (slope -2.0 / -4.2 a 1,000 words) and the post labels it *"a line fit, not a measured effect"*.
- **Seven of 153 planted cases fail by runtime error rather than assertion, and plain and both skill arms passed none of
  them.**

**Does it apply here?** This is the cheapest borrowable *unit* in the queue: a real merged fix, the touched functions
stubbed, a plan that is silent about the bug, and two automatic scores that need no model judge. We already own the pieces
(`run-plan.ps1` opens a branch per task and runs a suite gate) and do not own the scoring. It also states the one thing our
own briefs get wrong: our tasks are graded by whether the suite passes, not by whether the diff would fail on the tree
before the fix.

**Files**: `docs/EVAL-CELL.md` (the unit recipe and the avoid/catch split as two columns); nothing in `run-plan.ps1` on this
evidence.
**Instrument**: none new - it needs paid sessions on a frontier model, which this scan does not run.
**Cost**: reading only, today.

## 3. `gstack` #4755 / #4782 + `gstack-evals`' `weekly-stable` lane: a harness benchmark as a release gate, with absence announced

**#4755** merged `2026-11-24T06:47:22Z`. `gstack-evals` now publishes a **`weekly.json`** record *"every Saturday"*
answering "is gstack this week significantly better than last week"; the release tool reads those records and prints one
`BENCHMARK:` line on every cut plan, dry runs included, using *"the same rule gstack-evals uses to decide which record
counts"*. Holding is implemented, tested and **off**: *"it stays switched off until two weekly records have arrived on time;
security, data-loss and regression fixes always ship"*, a hand cut can pass a hold with a `benchmark_waiver` input *"which is
written into the release tag so a retried cut is not held again"*, and today's live read against `garrytan/gstack-evals`
printed `BENCHMARK: none (no weekly record published yet) (report only)`. Its first review round found one blocker - *"a
malformed weekly record could crash every cut, report-only included"* - reproduced and fixed with a regression test.

**#4782** merged `2026-11-24T08:00:20Z` closes the two notes that fix left open: an unreadable record's **reason** could
carry raw record text *"such as an unknown verdict with a newline in it, which the job log could read as a command"*, so the
reason is cleaned before printing; and model rows live in a map with no prototype, so *"a row named `__proto__` still counts
toward the verdict"*, while two names that read the same after cleaning make the record **unreadable instead of one
silently replacing the other**.

**The lane behind it** (`lanes/weekly-stable/README.md`, plan `wiki/plans/2026-11-22-geva-573-weekly-stable-prereg`): every
Saturday at 06:00 UTC, the newest main commit gstack's release gate reads as green is measured against the current stable
release and against no gstack, on **130 frozen SWE-rebench Python bug fixes** with Opus 5.5 in Claude Code, three parts on
three hosts, **$610 across the week** ($204 + $203 + $203) under a **$645 week stop**, with a meter reading older than 60
minutes refused. The record is `HOLD`, `GAIN`, `NO CHANGE` or `INCOMPLETE` plus `FLAG` lines; **a HOLD never goes stale and
a candidate a standing HOLD names is never measured again**; one interim look is allowed, its rows frozen with a sha256 and
a stopped report reading only those rows and refusing them if the digest changed; an `INCOMPLETE` record *"carries no model
rows, areas or realized figure"*; the record carries no task id, repository name or task text, and a published release is
never edited - a correction takes the next `-r<k>` tag.

**Does it apply here?** This is the first release gate in the queue that reads a *harness-level* number, and its absence
branch is the exact inverse of ours:

| | gstack, today | ours, today |
|---|---|---|
| input missing | `BENCHMARK: none (no weekly record published yet) (report only)` | `ok no spec checker in this repo` -> `protocol: all checks passed` |
| gate power | hold implemented, tested, **off** until two records arrive | pass, with no condition for when the pass becomes meaningful |
| a malformed input | first round found it crashed every cut; now unreadable, announced | a checker that exits 1 is judged correctly (`08`); a *missing* checker is not |
| a second run of the same thing | waiver written into the tag so a retried cut is not held again | lock cleared silently when older than 2 minutes |

**Files**: `tools/protocol-check.ps1` (a `Pass`-on-absence becomes `SKIPPED: <what is missing>` and the summary line states
how many arms ran); `tools/fixtures/no-instruments/` (the known-bad case the gate must reject).
**Instrument**: the two-line throwaway already used today - `protocol-check.ps1 -Repo <empty dir>` - which exits 0.
**Cost**: about an hour for the gate; the weekly shape is a design, not a build (we have no weekly run to point it at).

## 4. `addyosmani/agent-skills` 0.6.18: a per-skill install broke 26 links, a guard printed the secret it was screening for, and a fixture invented the developer's git hooks

Release **0.6.18**, published `2026-11-24T07:11:18Z`, ten merged PRs. Four matter to a harness:

- **#670** (merged `2026-11-24T07:07:39Z`): *"Twelve skills link the shared checklists in the repo-root `references/` as
  `../../references/<file>.md`. `npx skills add` copies only `skills/<name>/`, so after a single-skill install ... those 26
  links point at a directory that was never created"* - measured with `npx skills@1.7.2`, *"all six of their checklist
  links broken, on macOS and on Windows"*. Each skill now carries a generated copy under `references/shared/`, written by
  `scripts/sync-shared-references.js`, **byte-identical** to the root file (git stores one blob), and CI runs `--check`
  *"on Ubuntu, macOS and Windows"* and fails on *"a copy that is missing, stale or unused"*. The root stays the only place
  to edit.
- **#806** (merged `2026-11-24T07:08:37Z`): the floor-guard reference said it *"reports the rule and the location, never
  the matched secret value"*, but `flag()` kept **the first 120 characters of the matched diff line** and printed them to
  stderr, so *"a value on a `// gitleaks:allow` or `// TODO KEY=...` line ended up in terminal output and agent logs"*.
  Findings are now `file:line`, numbered from `@@` hunk headers, removed lines marked `(removed)`, detection and exit codes
  unchanged.
- **#769** (merged `2026-11-24T07:08:49Z`): *"A global `core.hooksPath` with a failing pre-commit hook prevents behavioral
  eval fixture setup"*; `core.hooksPath=/dev/null` is now set **only in each temporary eval repository**, and the regression
  *"installs a failing hook through an isolated global Git config, checks both commits succeed, and verifies that global
  config is unchanged"*, failing before the fix.
- **#773** (merged `2026-11-24T07:09:14Z`): the version-validator tests *"duplicate the production comparison logic, so
  replacing the validator with a no-op still leaves them green"*; they now run the real CLI in subprocesses against
  temporary manifests, 27 tests, *"replacing the CLI with a no-op makes the suite fail"*.
- Also in the release: **#809** marks the SSRF precheck example *"as partial"* - it was labelled GOOD, but *"`fetch`
  resolves DNS again after the check"*; **#810** resolves the a11y script from the installed skill; **#807** lets `/plan`
  defer to a configured tracker; **#771** the sdd-cache hook now caches large WebFetch bodies (*"a 2 MiB body used to
  fail"* on argv limits).

**Does it apply here?** Three transfers, all cheap:

1. **#806 is our rule 6 in the security direction.** Our gate's job is to *not* print what it screens; `#806`'s guard
   printed the line it flagged into agent logs. Check `tools/protocol-check.ps1` and `tools/check-skills-spec.py` for any
   path that echoes the offending text (at present both print a message and a count, so this is a check, not a fix).
2. **#769 is a defect class our fixtures have not been tested against**: `tools/fixtures/bad-skills/` is a directory on
   this machine, and a global `core.hooksPath` is exactly the kind of inheritance that makes a fixture "fail" for the wrong
   reason. The known-bad fixture passes today (`ok spec checker rejects the known-bad fixture`), so nothing is broken -
   what is missing is a fixture whose failure does not depend on the developer's global git config.
3. **#670 is the distribution question `vercel-labs/skills` raised on 2026-11-09** and it now has a measured answer: a
   skill that links outside its own directory is broken on a per-skill install. Our 60 vendored skills are a git clone, so
   the links resolve - and would not if we ever installed them one at a time.

**Files**: `tools/check-skills-spec.py` (echo-nothing check on failure paths); `tools/fixtures/` (a case that must fail for
its own reason, not the machine's git config).
**Instrument**: run the checker against `tools/fixtures/bad-skills` with `core.hooksPath` pointed at a failing hook; today
the verdict should be unchanged, and that invariance is the assertion.
**Cost**: minutes.

## 5. `gstack` #4754 / #4763: which tree a green run proved, and a land that decided on a stale run list

- **#4754** merged `2026-11-24T02:41:52Z`: `/ship` now *"counts a clean base merge as reviewed"* when *"your own lines, file
  modes and symlink targets come through byte-identical"*, and lets CI check the head instead of asking for another reader;
  *"a file mode that differs between the reviewed and current heads, or a diff git prints with bytes that are not UTF-8,
  now counts as a real change and gets a full review"*. Cases where main replaced the lines a change replaces, or added
  lines at the same spot, still get one scoped reader on those lines.
- **#4763** merged `2026-11-24T03:31:22Z`: a land that waits on an earlier CI run now *"decides on what it saw while
  polling"* - *"a red rerun refuses as red, a slow one times out naming the run, and only a run that was already finished
  green and no longer proves the tree gets a fresh dispatch"* - and main's reuse *"passes over cancelled runs"*, so with
  *"an older green run and a newer cancelled one, main now reuses the green run instead of running the suite again"*.
- **#4783** merged `2026-11-24T08:52:14Z` reverses yesterday's narrow re-check within a day: round 2 after a blocking fix
  is *"always a full review, with every reviewer recorded alongside the pass, instead of a narrower re-check whose reply
  could go missing"*, because *"the narrower re-check ran one reviewer outside the pass record, so a missing reply or a
  blocker it found never reached the verdict"*.

**Does it apply here?** This is `23`'s shortlist item 6 arriving with code. Our driver merges and runs the suite and records
neither the base sha nor whether the passed tree is the merged one; and `run-plan.ps1:1026` still returns
`"session exited $($process.ExitCode)"`, so a run that ended for a second reason loses the first. `#4783` is the same
lesson one layer up: **a check that runs outside the record cannot change the verdict**, which is what our ledger does to
every suite check - the suite result reaches `PLAN.json` as `done`, not as an assertion with a tree.

**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (a `tree=` / `base_moved=` receipt on the merge row; keep the first
terminal reason).
**Instrument**: re-read the last 20 `plan-*.log` entries and check whether the head that passed is the head that was
merged - today the log carries no such field, which is the measurement.
**Cost**: about two hours, no model spend.

## 6. `UKGovernmentBEIS/inspect_ai` 0.3.292 and #6732 / #6735: a cache read that could execute code, and a cancel that answered `changed: true` twice

Release **0.3.292** published `2026-11-23T17:57:50Z`, 20 commits in the window.

- **#6732** merged `2026-11-24T00:32:14Z`: the model output cache *"stored each entry with `pickle` and read it back with
  `pickle.load()` on every lookup"*, and *"Loading a cache file should never execute code, whatever bytes the file holds,
  and `pickle.load()` can."* Entries are now two-line JSONL files validated with Pydantic; *"Lookup treats a file whose
  header or body does not parse or validate as a miss"*; `cache list --pruneable` and `cache prune` read only the header
  line, **bounded at 4 KiB**, and open only files named like an entry; **entries from earlier versions are not reused**
  (`inspect cache prune` removes them).
- **#6735** merged `2026-11-24T12:13:25Z`: a second `inspect ctl sample cancel` replaced the first and *"ctl reports
  `changed: true` both times"*. Two repro cases: cancel-then-score ended the sample scored, so *"the operator's cancel is
  lost"*; and score-then-cancel *"answers `changed: true`, but nothing changes"* - *"ctl says it applied a cancel that has
  no effect"*. `ActiveSample.interrupt` now keeps the first action it is given, matching the task-cancel sweep and the
  documented behaviour that a cancel of something *"already cancelling"* is `changed: false`.
- **Breaking in 0.3.292**: `exclude_samples()` and `zero_samples()` return `None`; sandbox providers' `task_init` and
  `task_cleanup` run in the **launch** directory, and a non-Docker provider whose `task_init_environment` returns variables
  now fails setup with `PrerequisiteError`. Features: per-Task `max_samples` (**#6642**), `--delete-shards` after a merge
  (**#6697**), opt-in explicit prompt caching when a base URL is configured (**#6416**), tasks added mid-run start as soon
  as a `max_tasks` slot frees (**#6671**), and an eval-sharding design doc *"as built"* (**#6724**).

**Does it apply here?** #6735 is `11`'s CE #2059 finding again, from the control-channel side, and it is the exact shape of
our driver's own control path: a second signal must not overwrite the first, and an acknowledgement must not be a claim
about an effect. `run-plan.ps1` collapses every non-zero exit into one string at `:1026` and clears a stale lock silently at
`:232` - the first loses the first reason, the second reports success for a takeover nobody sees. #6732's lesson is smaller
and worth one line in our notes: a cache whose miss and whose corruption look the same must say which it was, and our
session store is the one cache we read every scan.

**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (first-reason-wins for stop/timeout/exit; announce a lock takeover).
**Instrument**: the `23` instrument for the lock (create it, kill the holder, run the next claim) plus a planted
double-signal run.
**Cost**: about two hours.

## 7. Briefs, cheaply: `/reframe` lists the readings before it teaches, and `chief-of-staff` delegates with pointers

- **`cursor/plugins`** (pstack) **#1326** merged `2026-11-24T00:41:30Z`, version 0.15.48: `/reframe` gains *"one paragraph
  before step 1. If the description could name more than one problem, it lists two or three, each with the term that names
  it and the sign that tells it apart from the others. Then it teaches the words for the most likely one and says why it
  picked it."* Verified on **three vague prompts**, *"each run named three readings"*. **#1324**, merged `2026-11-23T22:32:44Z`,
  added `/reframe` itself: *"learn the expert words for what you're building"*.
- **`mattpocock/skills`** **#1473** merged `2026-11-24T14:30:48Z` and **#1474** at `14:43:03Z`: `chief-of-staff` cut from
  **75 to 55 lines** and refocused on two jobs - *"**delegate** every task to a fresh subagent briefed with context
  pointers, relaying results in 2 to 4 lines, and **remember** in the dated, commit-cited wiki so the next session picks up
  the thread"*, with the wiki query also run *"before briefing a subagent"*.

**Does it apply here?** Both are answers to standing question 4 that cost us nothing to test, and one of them is
inadmissible here:

- `/reframe`'s move is the one our briefs never make: **state the readings before choosing one**. A driver task brief that
  names two or three plausible readings of the issue and the sign that separates them is a brief whose failure is legible.
  It is also a skill, so it inherits what `18`-`22` measured: it will not fire unless named - `cursor/plugins` made it a
  command.
- `chief-of-staff`'s **"context pointers, 2-4 line relay"** is the cheap half of a brief and matches what our own
  `local://` spill and `agent://` handles do. Its **delegate to a fresh subagent** half is forbidden on this box by the
  lab's one-agent rule, so the skill is read as a shape, not adopted.

**Files**: none today; the `/reframe` paragraph shape belongs in whatever writes briefs (`iimage`'s brief generator).
**Instrument**: take ten of the 114 `logs/brief-*.md` and count how many name more than one reading of the issue - today the
answer is zero by construction, because the template has one field for the task.
**Cost**: minutes to count, an hour to change the template.

## 8. People: Torres moved and supplies the vocabulary for what our gate cannot say; Willison moved with no instrument

**Teresa Torres**, "Bugs - All Things Product Podcast with Teresa Torres & Petra Wille" (**2026-11-24T14:00Z**), with the
episode summary as the readable text: *"With deterministic code, a bug is black and white ... But as Teresa builds AI
products ... an agent's output isn't right or wrong so much as better or worse, and 'good enough' turns out to be the
hardest bar of all. They dig into why you can't fix AI bugs one at a time - the trap of overfitting - and why the real work
is reducing whole categories of error."*

**Row's question - how does she test assumptions cheaply?** Not answered by this episode; what it answers is the row's
other half, the one our gate is silent on. Our ledger has two states, `done` and not-`done`, and `23` measured that **54 of
61** timeouts carry no commit count, so even "done" is partly unverifiable. The transferable claim is that a per-observation
fix overfits - which is what a `spec-baseline.txt` line is - and that the durable move is a class of error. Our baseline has
**2** entries; the honest reading is that we have fixed two observations, not two categories.

**Simon Willison**: moved - "GLM-5.4: Toward Generalized Coding with Our First Loop Transformer"
(**2026-11-23T23:40:49Z**, a link post quoting Z.ai's looped-transformer description: *"a group of weight-shared layers runs
for multiple iterations, refining the hidden states from the previous pass"*), plus `datasette-charts 0.2a0`
(`2026-11-24T04:24:29Z`) and `datasette-agent 0.7a1` (`2026-11-24T03:45:57Z`). **Row's question - any new instrument? No.**
Model architecture and plugin releases, nothing that makes a failure visible in a harness.

## 9. Measured here this scan (not from any queue row)

- **Our gate passes on a repository with nothing in it, today.** `powershell -File tools/protocol-check.ps1 -Repo
  <empty dir inside this repo>`: three `ok` lines - `no notes/ directory in this repo`, `no spec checker in this repo`,
  `no dashboard in this repo` - then `protocol: all checks passed`, **exit 0**. The `Pass`-on-absence branches are at
  **`:27`**, **`:40`** and **`:96`** of `tools/protocol-check.ps1`, unchanged since `4f7bed2`. This is the defect `15`
  recorded on 2026-11-15, re-measured, not re-confirmed from the note.
- **The normal run is unchanged**: `ok spec check: 61 checked, 2 error(s) all accepted, 3 warning(s)`, `ok spec checker
  rejects the known-bad fixture`, `ok dashboard carries its generation time`, exit 0. `tools/spec-baseline.txt` still holds
  **2** entries; `tools/fixtures/` still holds **one** directory (`bad-skills/`) and no `no-instruments/`; `docs/` holds
  five files and `docs/EVAL-CELL.md` still does not exist.
- **Vendored tree unchanged**: **60** `SKILL.md`, all three pins matching (`agent-skills 1401c8b8`,
  `anthropic-skills 683bc88e`, `superpowers 8ca22dba`), one duplicate `name:` (`test-driven-development` in two packs),
  **0** with `triggers:`, **0** with `REQUIRED` in frontmatter. Parsed description total **20,450** characters, max
  **1,068** (`anthropic-skills/claude-api`); **18 of 60** begin with "Use" and **44 of 60** contain "use when". `23`
  reported **43 of 60** "open with Use when" from a block-aware parse, so the two counts are not comparable - this scan's
  numbers are the ones above, with the parse stated.
- **`AGENTS.md` is 416 lines / 28,788 characters**, with **4** `skill://` occurrences naming **2** concrete handles
  (`using-agent-skills`, `lab-evidence-discipline`). `omp` is **19.1.0**; no hooks and no extensions installed.
- **Driver unchanged** at `83bc7df` (2026-11-14): lock created by `New-Item -ItemType Directory` at **`:227`**, staleness by
  `$age.TotalMinutes -gt 2` at **`:232`**, `TIMEOUT:` at **`:1020`**, `"session exited N"` at **`:1026`**. **61 of 114**
  `iimage/logs/plan-*.log` still carry a `TIMEOUT:` line.
- **The weekly benchmark's input does not exist yet**: `gstack`'s live read prints `BENCHMARK: none (no weekly record
  published yet) (report only)`, and `garrytan/gstack-evals` has a `lanes/weekly-stable/` lane but no published
  `weekly.json` in the tree today.

## 10. Ranked shortlist

Ordered by evidence strength times cheapness; every item is local work with no paid model spend.

1. **Make absence fail, or state that it did not run** (from §3, §9). The empty-repository run exits 0 today, measured.
   Adopt `#4755`'s shape: `SKIPPED: <what is missing>` plus a summary that says how many arms ran, and a
   `tools/fixtures/no-instruments/` the gate must reject. Cost: ~1 h. Files: `tools/protocol-check.ps1`,
   `tools/fixtures/no-instruments/`.
2. **Print the denominator for the gate, not just for the checker** (from §1). `spec check: 61 checked` is the only count;
   no line says how many gate arms ran against how many exist. Cost: ~30 min. File: `tools/protocol-check.ps1`.
3. **First reason wins in the driver** (from §6). A second stop, timeout or claim must not overwrite the first, and a lock
   takeover must print `LOCK_TAKEOVER:` with the owner it judged dead (the lock records no owner today, `:227`/`:232`).
   Cost: ~2 h. File: `iimage/scripts/run-plan.ps1`.
4. **A tree receipt on the merge row** (from §5). Record the base sha, whether base moved, and that the suite ran on the
   merged head - the field `gstack` `#4754`/`#4763` now decides a review on. Cost: ~2 h. File: `run-plan.ps1`.
5. **Fixture independence** (from §4, agent-skills #769). Show that `tools/fixtures/bad-skills` fails for its own reason
   with `core.hooksPath` pointed at a failing hook, so a green gate cannot be a git-config accident. Cost: minutes.
   Files: `tools/protocol-check.ps1`, `tools/fixtures/`.
6. **Count the readings in our own briefs** (from §7, pstack `/reframe`). Ten `logs/brief-*.md`, how many name more than
   one reading of the issue - zero by construction today. Cost: minutes to count, ~1 h to change the template. File: the
   `iimage` brief template.
7. **Watch #448 and the weekly record** (from §3). `gstack-evals` **#448** (merged `2026-11-24T15:13:15Z`) adds a research
   post planning four ranked evals for state machines and formal verification - *"pstack's tests check that its
   /statechart tool reports what TLC reports; its formal verification skills ship no test or eval"*, and *"a model check is
   not a regression test; replay its counterexample as a code test"*. Nothing to build; it decides whether modelling
   enters a plan review at all.

## 11. Checked and nothing moved

| source | state at 2026-11-24 |
|---|---|
| `kunchenguid/no-mistakes` | **0** commits in the window; release still v1.111.0 (2026-11-05) |
| `anthropics/skills` | **0** commits; `main` head `e4bb5d96` (2026-11-16), still past our pin `683bc88e` |
| `vercel-labs/skills` | **0** commits; release v1.9.0 (2026-11-16) |
| `obra/superpowers` | **0** commits; still not registered |
| `agenthooksprotocol/agent-hooks-protocol` | **0** commits; `turn.finish.before` still observation-only |
| `dsifry/harnesseval` | **0** commits since 2026-10-27 |
| `garrytan/g-harness-evals` | **0** commits; newest is `74f0de6` (2026-11-22T17:14:34Z) |
| `EveryInc/compound-engineering-plugin` | **release only**: v3.38.3 published `2026-11-23T23:51:00Z`, packaging the `18`-`21` fixes (#2086, #2088, #2093, #2092); no new harness claim |
| `agentskills.io` + `skills-ref` | **re-read, unchanged**: `dateModified 2026-08-04T22:53:14.470Z`; **0** occurrences of `triggers` |
| `martinfowler.com` (Böckeler row) | newest still "Fragments: November 20" (`2026-11-20T13:38:00-05:00`, read in `21`) |
| `lucumr.pocoo.org` | no new post since `2026-11-09` |
| `newsletter.pragmaticengineer.com` | newest still `2026-11-19` (read in `20`) |
| `svpg.com` | newest still "AI and the Future of the Product Role" (`2026-11-06`) |
| `itamargilad.com` | newest still `2026-11-17` (ICE scoring, read in `22`) |
| `tidyfirst` | feed returns no entries again; unread, not "nothing moved" |
| `latent.space` | newest are `[AINews]` roundups; the formal-verification piece read in `21` remains the last harness item |
| `ampcode.com` / `thorstenball.com` | feed returns no entries; last dated item remains `2026-11-17` |
| `reforge.com` | feed 301s to a page with no dated entries; the 2026-08-21 item stands |
| `asmartbear.com` | feed 404s; the artefact row stands as read `2026-11-07` |
| `shreyasdoshi.com` | feed 404s; row unchanged since `11` (no framework in the free posts) |

## 12. Notes and limits

- **What this scan did not do**: no paid run, no paid judge, no benchmark of ours. Every number quoted is from the cited
  artefact with its date; the numbers marked "measured here" come from local commands over files on this machine.
- **`#447`'s precision comparison is inside a window only one arm fills**, and the post says so; it is not used here as a
  precision verdict.
- **`#446`'s secondary readings carry no correction for multiple looks**, and the post says that too; the avoid/catch
  split is quoted because its effect is larger than its own interval would survive alone, not because it is a verdict.
- **`#446`'s length-adjusted line is an extrapolation** - skill reviews ran about 4,600 words longer on every unit, so no
  unit sits near equal words.
- **`gstack`'s weekly benchmark is report-only today.** No `weekly.json` is published, so the gate's behaviour on a real
  record is untested by anything but unit tests - which the PR states.
- **The 43-to-44 "use when" difference against `23` is a parse difference**, not movement of the tree: the 60 files and all
  three pins are identical to yesterday.
