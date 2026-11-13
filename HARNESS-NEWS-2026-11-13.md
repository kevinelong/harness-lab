# HARNESS-NEWS-2026-11-13 — a decision router made a frontier agent cost 29.7% more, and the correction proved caching was not the reason by taking caching away from every arm

**Scanned 2026-11-13**, window = `2026-11-12T16:15Z` → `2026-11-13T16:15Z` (since `12`'s last push).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` / `gh auth status` over GitHub's REST API, `curl` over
`raw.githubusercontent.com`, `martinfowler.com`, `simonwillison.net` and `agentskills.io`, `omp --version`,
`omp read omp://hooks.md`, `fd`/`grep`/`wc`/`cmp` over `C:/Users/kevin/.omp/vendor` and `C:/Users/kevin/.omp/skills`
(read only), and `git -C C:/Users/kevin/iimage log/status` plus one `sed` read of `scripts/run-plan.ps1` (read only).
Nothing written outside this repository.

Previous: `06`–`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our protocol
gate could not fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts),
`11` (a published eval found its own task images leaking the answer through git), `12` (three of four eval stages
stopped for *supply*, and a supply count taken outside the frozen sandbox collapsed from 21 to 2).

**Today's headline is a published result and the same day's correction of it.** `gstack-evals` shipped its
decision-routing eval (279 paired GitHub issues, two frontier models) with a preregistered **NO SAVING**: routing a
coding agent's small decisions to a cheap calibrated decider raised the bill by **29.7%** on Opus 5.5 and **18.8%** on
GPT-6.1 Sol with no measurable success change. Then an independent claim check found the post's *explanation* said
more than its attachments, and the correction's method is the transferable part: it removed the proposed cause from
**every arm** instead of arguing about it, and the loss got *bigger* — so prompt caching is not why routing lost. The
same day, Google shipped a first-party decision-model API that productises the hypothesis the eval had just refuted.

## 1. `gstack-evals` #337 (merged 2026-11-12T22:31:44Z): routing small decisions cost 29.7% / 18.8% more, success unchanged

Preregistered on 2026-11-09 (`2026-11-09-geva-411-decision-routing-prereg`), run on **279 real GitHub issues from
SWE-rebench** with mini-swe-agent, the hidden tests deciding success and the metered bill deciding cost. Title, as
merged:

> *"Routing a coding agent's small decisions to Jev, then particle-1, made it cost more, not less: 29.7% more on
> Opus 5.5 (95% interval 19.8% to 40.4% more) and 18.8% more on GPT-6.1 Sol (9.2% to 28.9% more), with no measurable
> change in task success, and particle-1 alone matched the router"*

| Arm | Success | Bill vs plain | Time vs plain |
|---|---|---|---|
| plain Opus 5.5 | 175/279 = **62.7%** | control | control |
| Jev router + particle-1, Opus | +1.1 pts (−2.2 to +4.3; MDD ≈4.6) | **+29.7%** (19.8–40.4) | **1.822×** (1.629–2.053) |
| plain GPT-6.1 Sol | 158/279 = **56.6%** | control | control |
| Jev router + particle-1, Sol | +1.1 pts (−1.1 to +3.3; MDD ≈3.0) | **+18.8%** (9.2–28.9) | **2.038×** (1.887–2.203) |
| router vs particle-1 alone | within margin, both models | ratio 0.966 / 0.992, intervals span 1 | — |

What the run *did* find good, and it is the part that touches our harness: the decider itself was well calibrated
and fast — **ECE 0.041** on command safety over 11,219 answered decisions, **99% right** at confidence 0.9–1.0 over
7,928 decisions, **158–182 ms** median, 11.3× faster than the frontier model on the same typed question. And the
plain agent's bill was small partly because **91.1%** (Opus) and **88.5%** (Sol) of its main-model input tokens were
cache reads.

- **Applies here, directly to the ledger.** Every model call our gates make is a call the plain loop never paid for:
  a judge, a summariser, an eval re-run, a second opinion. This post is the first measurement in the queue of the
  general claim *"an extra deciding layer in front of a frontier agent is a cost increase, not a saving"*, and the
  number is not marginal (1.8–2.0× wall time). Its one-line lesson, quoted from the post: *"You should turn on prompt
  caching and keep a coding agent's small decisions inside its own turns before you reach for a decision router."*
- **Which file changes:** `docs/EVAL-CELL.md` (still absent — §11) gains a *cost-attribution* line per arm: bill,
  wall time, cache-read share, and main-model calls per task. No code.
- **Instrument + cost:** none new — this is a measured result we are reading, and the cell it belongs in does not
  exist. Writing that one line costs minutes; running anything like it costs infrastructure we do not have.

## 2. `gstack-evals` #339 (merged 2026-11-13T00:50:42Z): an independent check reproduced every interval and still narrowed three explanations — by removing the cause

The correction post's own title is the finding:

> *"Corrected decision-routing results: both verdicts stand and an independent rerun reproduces the intervals, but the
> plain agent was cheapest only among setups led by Opus 5.5 or GPT-6.1 Sol, caching isn't why routing lost, and
> Sol's PARTICLE-1 ALONE IS ENOUGH is one task from flipping"*

Three explanations were wrong in the *why*, with the numbers unchanged:

1. **Scope.** The post said the plain agent *"was the cheapest setup we ran"*. It was the cheapest only among setups
   **led by** Opus or Sol; particle-1 as the whole agent cost **0.072** of plain Opus's bill and **0.145** of plain
   Sol's on the 95 subset tasks, with a success gap to plain Opus of −2.1 points (−7.3 to +2.9).
2. **Caching is not the mechanism**, and this is the method worth taking. The post said *"Prompt caching is a large
   part of why"* the plain agent was cheapest. The correction removed caching from **every** arm and recomputed:
   pricing the cache away multiplies the plain agent's bill by **4.15** (Opus) and **3.46** (Sol) — but the router's
   by **4.41** and **3.71**, and *"without caching the router's loss grows, from 29.7% more than plain to 37.8% more
   on Opus, and from 18.8% to 27.5% more on Sol."* The router's main model even reads slightly more of its input from
   cache (92.5%/90.3% against 91.1%/88.5%). **A cause whose removal makes the effect worse is not the cause.**
3. **"Every check it routed was a new call" describes Sol's spend, not Opus's.** On Opus **84%** of the router's
   extra spend per session is the *main model's own* — **2.4 more main-model calls a session**, after blocked
   commands and "not done" answers — and 16% is the deciders. On Sol it splits 42%/58%.

And one measured bug the correction refuses to exaggerate: the scorer grouped 279 tasks into **186** repository
groups while the draw counted **185**, because the scorer keeps the task id's case — `idaholab__MontePy-850` lands in
`idaholab/MontePy`, `idaholab__montepy-882` in `idaholab/montepy`. The note then checks whether it mattered rather
than stopping at the bug: *"averaged over 22 seeds, no primary success bound moves by more than 0.01 points, and no
ratio bound by more than 0.0015, between the three groupings."* The independent rerun also stated its expected
agreement *before* comparing (0.08–0.12 points on a success bound, 0.003–0.004 on a bill ratio).

- **Applies here:** three things. (a) A cluster/ownership key built by string-concatenating a *name* inherits that
  name's case and its spelling — the same class as `11` §1, gstack #4297, inspect #6428, inspect #6231 (below), and
  now MontePy. (b) An explanation is a claim and needs a test with a direction: remove it and see if the effect
  shrinks; if it grows, say so and drop the explanation. (c) Late last: when two independent computations are
  compared, **state the agreement you expect before you look**.
- **Which file changes:** `skill://lab-evidence-discipline` (a cause must be tested by removal in every arm, and its
  expected agreement stated before comparison); `HARNESS-NEWS-*.md` method note in `README.md` rule 6's neighbourhood.
- **Instrument + cost:** no new instrument. This is a rule for the reports we already write.

## 3. `gstack-evals` #336 (merged 2026-11-12T18:54:54Z): the leak count was too high, the session count was too low, and caches add nothing

The containment note from `11` §1 was corrected, and the correction moves no verdict:

- **108 to 110 of the 345** SWE-rebench images keep the fix or hidden tests in git, *"not 144. 144 is the count with
  any later history."* The difference is the difference between *had later history* and *had the answer*.
- **particle-1 saw an answer in 73 of its 400 L1 sessions, not 68** — *"An independent check found our fix-commit rule
  missed two equinor/ert fixes, and rereading the uncounted searches turned up 5 more exposed sessions."*
- **Search rates per model:** particle-1 searched all of git history in **174 of 400** sessions, Sol in **42 of
  1,152**, Opus 5.5 in **8 of 2,394** — *"so Opus's zero mostly means it didn't look."*
- A new cache audit across all 345 + 39 Terminal-Bench 2 images: *"No cache names a hidden test"*; two keras images
  keep a cached wheel with the fix and one keeps a second fixed file in `site-packages`; **no session used either**.

- **Applies here:** "Opus's zero mostly means it didn't look" is the cleanest statement in the queue of why a null is
  not a negative when exposure is unmeasured — and it is the same failure our own `note`-on-missing-baseline entry
  can produce (a gate that never fires because the input never arrived). A count with a loose rule over-reports
  (144 → 108–110) and a count with a strict rule under-reports (68 → 73): both directions, same note.
- **Which file changes:** none. Recorded because it is the second correction to the same finding in two days and it
  keeps `11` §1's numbers honest.
- **Instrument + cost:** for any exposure claim we ever make, print both `n_seen` and `n_capable_of_seeing`, the way
  `12` §2 asked every gate to print `accepted / seen`. Free.

## 4. `gstack-evals` #340 (merged 2026-11-13T05:27:51Z): the base filter that never finished at 900 s now takes 2 s, and the fix is a stream not an argument list

A pre-data build change to the state-machines containment check, measured on the check itself:

> *"On an 82 MB tree of 20,000 files with 1,661 names, today's git grep was still running when killed at 900 s; the
> one pass took 2 s and found the same names."*

The change: check (d) no longer issues two `git grep` calls over the tree. It *"streams want's regular-file blobs once
through `git cat-file --batch=`, with an empty line between blobs, into GNU grep under `LC_ALL=C` with the same flags
(`-a -o -F -w -f names` and `-a -F -f markers`)"*. The same PR makes foreign git stores and tracked `.gitmodules`
pass containment **only** when they hold none of the unit's post-base blob ids and none of its hidden test names — it
fails closed on every lookup error, on a patch that does not apply, on an empty patch list, and on a `commondir` that
points elsewhere. Tests were written first and each failed before its change.

Its own review records the honest cost of the fix, unfixed and filed as informational: `cat-file --batch-all-objects
--batch=` inflates every object once per outside store, so *"A large outside clone, such as a package-manager index or
a registry checkout, can stream many GB into grep. That brings back the 30-minute docker-limit risk that this PR's
base-filter change removed."*

- **Applies here:** this is `12` §10 item 4 continuing to pay out. Yesterday's version was an **argv limit** (needles
  passed as individual arguments crash at 40,000 lines); today's is a **time limit** (1,661 names, a real tree,
  900 s+). Both are answered by the same shape: *one stream in, one pattern file in*. Our own bulk path does not exist
  yet, so this is a constraint to build with, not a defect to fix — and the note in #340 is the reason to bound it:
  the streaming form is fast on the reproducer and can still time out on someone else's store.
- **Which file changes:** whatever finds `11` §1's leak check, when it is written — `git grep -f` / `--batch`, never
  one argv per needle. No file today.
- **Instrument + cost:** the reproducer is publishable from the PR: a synthetic tree at 5, 300 and 40,000 added lines
  (the #334 case) plus an 82 MB / 20,000-file / 1,661-name tree (this case). Generating the second one is a few
  minutes of disk and no inference.

## 5. `UKGovernmentBEIS/inspect_ai`: a score can now be *excluded*, a log rewrite no longer loses the sandbox, and `eval()` no longer runs a different task under the same name

17 commits in the window, no release (still **0.3.289**, 2026-11-10T16:55:29Z — everything below is on `main`).

**#6528 (2026-11-12T22:01:12Z)** — `excluded` and `zeroed` become operator score reasons, and an excluded epoch is
taken out of reduction. The bug it names is exactly the third-state problem: *"An operator who excludes one epoch of a
sample records it as a score edit with reason `"excluded"` and a `NaN` value. That epoch still reaches the epoch
reducer. Reducers that count `NaN` then change the result: `majority` over `[C, excluded]` reduces to `NaN`, and a
custom reducer that turns `NaN` into `0.0` makes a fully excluded sample count as a failure."* After: *"If every epoch
of a sample is excluded, the reducer is not called … and counts as unscored."* Also stated: *"Other `NaN` scores, such
as `grader_failed`, still reach the reducer as before."* Eight new tests, seven of which fail on `main`.

**#6112 (2026-11-12T17:25:36Z, breaking)** — a round-trip loss: reading a log dropped the per-sample sandbox, *"and
reading a log and writing it back (`write_eval_log`, `inspect log convert`) writes the event without the sandbox, so
the loss becomes permanent."* The cause is a silent fallback: `Sample.__init__` passed every unrecognised value to
`resolve_sandbox_environment()`, *"Everything else became `None`"*. The fix reads the two serialized forms found in
logs **and** *"Any other value now raises `ValueError` instead of becoming `None`."*

**#6231 (2026-11-12T17:11:49Z)** — `eval()` looked a `@task` function up by registry name, so *"If another `@task`
was registered under the same name later, `eval()` silently runs that task instead of the function you passed"*. It now
raises `PrerequisiteError` naming both definitions; two objects with the same source file and qualified name still
count as one.

**#6542 / #6513 (2026-11-12T21:42–23:25Z)** — a judge's time is attributed as *waiting*, not working: *"a sidecar call
that ends a sample on a token, cost or turn limit shows only the model's time"*, because the limit path raised after
recording the event but before returning it. The stated goal is a behavioural invariant, not a number: *"An eval run
through a sidecar should look the same when opened."*

- **Applies here:** all four are our gate's missing pieces in upstream vocabulary. (a) `unread` is no longer a
  made-up state — `excluded`/`zeroed`/`None` are the published names for "not counted, and not a failure". (b) A
  silent `None` on an unrecognised input is the `AGENTS.md` rule *"a fallback must announce itself"* with a
  measurement: the value survived the read and died on the write-back. (c) Name-keyed registries silently substitute —
  fourth instance this week. (d) Cost must be attributed to the thing that spent it, and the same run must look the
  same through every wrapper.
- **Which file changes:** `tools/protocol-check.ps1` (`checks=N of M`, a third state on the pass line, and `FAIL`
  rather than `note` when an arm did not run); `docs/EVAL-CELL.md` (whose-cost column).
- **Instrument + cost:** the existing fixture arm is the incomplete case — delete `tools/fixtures/bad-skills` and the
  gate must print `checks=2 of 3`, not `ok`. Minutes.

## 6. `vercel-labs/skills` #2735 (2026-11-12T23:14:13Z) and #2722 (23:25:23Z): a lock that could *verify* a version but not *restore* it, and two sources shipping one name

**#2735** is the sharpest small finding of the day:

> *"`skills install --frozen-lockfile` could not restore a GitHub skill after its upstream repository changed. The
> project lock stored only `ref` (a branch or tag name) and `computedHash`. A restore fetched the current tip of
> `ref`, its hash no longer matched, and the install failed. There was nothing in the lock to fetch the old version
> with."*

The fix records the installed `commit` and fetches `<source>#<commit>`, while *"The lock still records the original
`ref`, so `update` keeps tracking the branch, and a non-frozen restore leaves the lock byte-identical."* It also
refuses to write a commit it cannot vouch for: *"It returns the commit only if it is still the commit the tree was read
from, so a branch that moved between the two requests records no commit instead of a wrong one."*

**#2722** adds `--rename` for a real collision: *"Two sources can publish skills with the same name, and installing the
second one silently replaces the first."* The lock gains `skillName`, `list` shows `(renamed from <name>)`, and both
"no two skills may end up with one name" and "keys must match a skill being installed" are checked before anything is
written.

**Measured here, today (this is the item's own instrument, run):** across our three vendored packs there are **60**
`SKILL.md` files (agent-skills 25, anthropic-skills 20 — one of which is the `template/` starter — superpowers 15)
and **exactly one** duplicate `name:`: **`test-driven-development`**, in `agent-skills/skills/test-driven-development/`
(**398 lines, 16,517 bytes**) and `superpowers/skills/test-driven-development/SKILL.md` (**330 lines, 9,578 bytes**).
`cmp` says the two files are **not** identical; their `description` fields differ too. Our vendor HEADs still match the
prose pins: `agent-skills 1401c8b8`, `anthropic-skills 683bc88e`, `superpowers 8ca22dba`.

The collision is **inert today only because `superpowers` is deliberately unregistered** — registering it (which `07`
§3 considered) would shadow one of the two silently, and `07`/`09`'s work was specifically about which skills actually
run.

- **Applies here:** (a) our pins are shas in prose, so they *can* restore — but nothing checks that the tree and the
  prose agree, which is #2735's first half in our form; (b) the collision is #2722's class, measured, and would be
  silent.
- **Which file changes:** `tools/check-skills-spec.py` (a third check: no two vendored skills share a `name`, and each
  pack's `rev-parse HEAD` equals the sha written in `SOURCES.md`/`AGENTS.md`). `SOURCES.md`'s vendor-pin sentence
  gains the check's name.
- **Instrument + cost:** seconds, no inference. The known-bad case is real and reproducible today:
  `test-driven-development` ×2. The README's rule 7 is satisfied by construction — the checker must name both paths in
  its failure message.

## 7. `EveryInc/compound-engineering-plugin` #2067 (07:36:04Z) and #2069 (08:54:45Z) — a symlink that killed every cell, and a narrowing that preserved the slop it removed

Release is still **v3.38.1** (2026-11-12T04:00:42Z); both PRs are on `main`.

**#2067** — one symlink to a file inside a skill folder under `~/.agents/skills`, *"such as a bundled Python binary"*,
made the eval-cell runner die before any host started: *"the scan that disables the operator's skills for Codex
followed that link, called `readdirSync` on a file, and threw `ENOTDIR`. Nothing caught the error, so the run died
before any host started, Claude and Grok cells included."* Now any link that does not resolve to a directory is
skipped, and the regression test seeds the file symlink so it fails with `ENOTDIR` without the fix.

**#2069** — a constraint that narrows the blast radius can preserve the very thing the old blunt behaviour removed as
a side effect. The rule already said *"a sentence that passes stays as written"*; the fix moved the procedure into
`references/patterns.md` because *"`SKILL.md` is 48 bytes under its 4,096-byte kernel limit"*. Then:

> *"The first draft only bounded the edit, and two hosts regressed. Claude kept "I'm thrilled to share", and Grok kept
> "Hassan! Great catch." after deleting only "You're absolutely right". The pre-change skill had been rewriting that
> whole sentence and removed the opener as a side effect; once edits stopped at the span a rule names, the opener
> survived because no rule named it."*

Measured, with the tier that mattered run separately (Haiku 5.5, SKILL.md + both references injected, five trials per
fixture): `main` **29 of 40** passing with **6 of 10** edit-scope runs rewording a passing sentence; the branch
**60 of 60** passing with **0 of 15** rewording. The PR also says what its numbers are: *"Every row is one trial per
host except where noted, so these are evidence, not a rate."* And it names the guard it did not add: a test that the
phrase *left* `ce-promote` but not that it *arrived* here.

- **Applies here:** #2067's bug class is a scan that dies on one unexpected entry, which is the failure mode of any
  index-walker over the vendor tree; #2069's is subtler and lands on `tools/check-skills-spec.py` — the checker was
  narrowed to the rules it names, so anything the old sweep caught incidentally is now unguarded and nothing says so.
- **Which file changes:** `tools/check-skills-spec.py` (a scan must skip, not raise, on a non-directory entry — and
  say how many entries it skipped); `tools/spec-baseline.txt` header (name the rule that a narrowed check's
  previously-incidental findings are re-checked once, not assumed).
- **Instrument + cost:** a fixture tree containing a symlink-to-file and a `SKILL.md` at the pack root — minutes. The
  known-bad case is the `ENOTDIR` itself.

## 8. The rest of the day, briefly

- **`kunchenguid/no-mistakes` #1775 (2026-11-13T10:12:07Z)** — `stepGitRunCapturing` folds a failed git command's
  **stdout** into the error beside stderr, so a local `pre-push` hook's message (lefthook, prek) is no longer lost —
  *"Before, only stderr was shown."* The validation is the shape we want: a real git repo, a real hook that prints
  `lefthook: lint job failed` and exits 1, and the same scenario run with the fold disabled to prove the test can fail.
  Release still v1.111.0 (2026-11-05). **Applies:** `run-plan.ps1` captures both streams into one log file but maps the
  exit code to a single string (§11).
- **`garrytan/gstack`** — only one commit: the **v1.99.3.0 release stamp** (#4342, merged 2026-11-13T14:11:16Z),
  folding `docs-audit-accepts-bracketed-route-paths`, `fix-flaky-checks-2026-11-12` and
  `tests-only-diffs-get-one-reviewer`. The releases API still returns **v1.99.2.0 (2026-11-12T19:23:37Z)** as newest,
  so the stamp exists in git and the release page does not yet — recorded as-is rather than inferred. The land rule is
  worth one line: a release PR *"needs no /ship receipt"* because `land` checks the head is *"exactly the release stamp
  of its merge base (RELEASE_STAMP_INVALID otherwise)"*.
- **`cursor/plugins`** — catalogue churn only: PayPal **#1217 (2026-11-12T18:48Z)**, Rippling's MCP setup link
  **#1219 (2026-11-13T02:11Z)**, the Engine plugin **#1223 (13:55Z)**. Plugin model unchanged; standing question 1
  unchanged.
- **`amd/gaia`** — v0.26.0-rc22 (2026-11-12T21:28:53Z), rc24 (03:30:44Z), rc25 (06:04:56Z); rc23 does not appear among
  the six newest. Still no dated artefact behind the "builds and improves harnesses" claim; recorded, not adopted.
- **`mattpocock/skills`** — zero commits in the window (last read 2026-11-12).
- **`opensource.googleblog.com` (AAIF)** — not re-read: `12` §7 read it on 2026-11-11 and nothing in the window
  suggests a rules change; `agentskills.io/specification` still reports `lastModified: 2026-08-04T22:53:14.470Z`,
  *"1024 characters"*, *"under 500 lines"* (re-read today). We violate it in the same three places.

## 9. People, two reads: Simon Willison (the market shipped the hypothesis the eval refuted) and Matteo Vaccari on `martinfowler.com` (the contract belongs in data, and the mutation must complain)

**Simon Willison, "Gemini Decisions API" — link post, 2026-11-11T22:03Z.** The row's question is *any new instrument*,
and the answer is not an instrument but the strongest counter-signal of the day: Google shipped a first-party model in
the exact category the eval measured.

> *"Google join Jev and OpenAI in the decision model category with "Gemini Decision 1". This new model API is almost
> identical to Jev: it supports the same three types of questions (yes/no, choice, and rubric-scoring) and even reuses
> Jev's term "Noul" for a yes/no question."*

Prices: **10 cents per million input tokens, output free**; Jev *"remains the cheapest of the three, at 4.2 cents"*.
The one behavioural difference he measures rather than repeats: *"Jev and OpenAI both return 1.0 or 0.0 for yes/no
questions, but Gemini insists on being a little less confident than that"* — his four test questions returned
`0.0497`, `0.9234`, `0.0833`, `0.9230` on a video. Dated and outside `12`'s coverage (it fell inside `12`'s window but
was not read), so it is recorded here as a late read.

- **What it changes here:** nothing in code, and it is not a reason to build a decider. It is the clearest available
  example of a *market* move and a *measured* negative pointing opposite ways in the same week, which is what standing
  question 3 needs to stay honest: a category existing is not evidence it pays. The 4.2¢/10¢ price pair is also the
  first hard number we have for what a routed decision costs at the unit level.

**Matteo Vaccari, "Tests as data: ensuring AI-generated code does what we want" — `martinfowler.com`, 11 November
2026.** The PEOPLE row is Birgitta Böckeler's (*which practices are holding*), and this is a `martinfowler.com` guest
article by Vaccari, not hers; the attribution is stated rather than smoothed, as `10` did for swyx/Latent Space. Her
own newest post is a Bliki entry (2026-11-12).

Three claims, quoted from the abstract: *"(1) when AI writes the code, developers become its customers; (2) therefore
customer tests, not developer tests, become the primary contract between humans and AI; (3) moving that contract into
test data rather than test code makes it easier to protect it from unexpected modifications by coding agents."*

The section that lands on us, **Protecting the test harness**: *"One problem with coding agents is that they may
sometimes "cheat"; in the rush to claim task completion, they might take shortcuts, such as weakening or disabling
tests. … when the important part of the tests is in text files, the developers can protect those files from
modification, when no changes to the spec are expected, or at least, they can check that those files are not
unexpectedly modified in source control."* It carries a table of what may change under which kind of change:

| Change | Expect production code changes? | Expect test data changes? | Expect test runner changes? |
|---|---|---|---|
| Implementing new functionality | Yes | Yes | No |
| Refactoring production code | Yes | No | No |

**Validating the tests** gives the rule our README's rule 7 is one third of: *"we inject intentional faults in
production code, and see if any test breaks, and if it breaks, check that the error message is correct and
informative."* And its limit: *"Mutation testing proves that the tests are effective in detecting faults, but it does
not protect us against the risk that the tests themselves are specifying something that is not correct."*

- **What it changes here:** it is the **third independent source in three days** saying the same thing about our gate:
  a contract that lives where the agent can edit it is not a contract (gstack #329 on 2026-11-11, `no-mistakes` #1765
  on 2026-11-12, Vaccari on 2026-11-11). That upgrades `12` §10 item 1 from one lab's incident to a consensus, and the
  change-expectation table gives it the missing half: not "never edit the baseline" but *which* edits each kind of
  change is allowed to make. Our fixtures and `tools/spec-baseline.txt` are exactly "tests as data".
- **Which file changes:** `docs/PARALLEL-WORKERS.md` (the table, as the rule for a gate-file change);
  `skill://lab-evidence-discipline` (the mutation must be *named* in the failure, not merely rejected).
- **Instrument + cost:** one assertion on the fixture's failure text — the gate must fail with the violation's path
  and rule, not merely exit non-zero. Minutes.

## 10. Ranked shortlist (7)

1. **The trusted copy of a gate's baseline must be outside the agent's reach, and the allowed edits named by change
   kind** (`12` §10 item 1, now corroborated three ways: gstack #329's baseline the agent *"could edit or delete"*,
   `no-mistakes` #1765's trusted-default-branch-only instructions, §9's *"protect those files from modification"* and
   its Yes/Yes/No table). Ours is `tools/spec-baseline.txt`, read from the working tree, and it is the one file whose
   edit mutes every other finding. *Why first:* unchanged from yesterday, still one fixture, still the only item that
   can turn our gate green over a violation we already measured.
2. **Count the extra main-model turns a decision layer causes, not only the calls it adds** (§1–§2: on Opus **84%** of
   the router's extra spend was **2.4 more main-model calls a session**, 16% the deciders; on Sol 42/58). *Why
   second:* it is the mechanism behind a 29.7% cost increase, it is readable from logs we already have, and our ledger
   records a slot's wall time and a green tick and cannot say which half was the model re-looping after a gate said no.
3. **Check that a vendored tree is the pin the prose claims, and that no two vendored skills share a name** (§6: a
   lock with `ref` + hash *"had nothing in the lock to fetch the old version with"*; `--rename` because a second
   install silently replaces the first; measured here: **60** skills, **one** duplicate, `test-driven-development` ×2,
   398 vs 330 lines, different content, inert only while `superpowers` is unregistered). *Why third:* seconds to run,
   a real known-bad case today, and it guards the exact decision `07` §3 left open.
4. **A mutation must fail with the violation named, not merely fail** (§9: *"check that the error message is correct
   and informative"*; §5 #6112: a silent `None` that a rewrite made permanent). *Why fourth:* README rule 7 already
   demands a known-bad case; this raises the assertion from "rejected" to "rejected and said why", one line.
5. **`checks=N of M` on the pass line, and a third state that is not a failure** (§5 #6528: `excluded` / `zeroed`,
   *"counts as unscored"*, and `None` = unknown; §3: *"Opus's zero mostly means it didn't look"*). *Why fifth:* third
   day unwritten; the vocabulary now exists upstream, so the argument is over.
6. **A gate's bulk path streams; it never passes one argument per item** (§4: **900 s** vs **2 s** on 82 MB /
   20,000 files / 1,661 names, with the same result; #334's argv crash at 40,000 lines; and #340's own informational
   finding that the streaming fix reintroduces a 30-minute limit on a large foreign store). *Why sixth:* a constraint
   to build with rather than a defect, and cheap now.
7. **An explanation is a claim: remove it from every arm and check the effect shrinks** (§2: caching was named the
   cause; priced away, the router's loss *grew* from 29.7% to 37.8%, so it was not the cause; and the rerun stated its
   expected agreement before looking). *Why last:* pure method, no instrument — but it is the reason today's
   correction exists at all, and our reports make causal sentences every day.

**Deferred, deliberately:** Gemini Decision 1 (§9 — a product launch, no eval, and the one eval that exists cuts the
other way); `vercel-labs/skills`' `--rename`/`skillName` mechanics (§6 — read for the rule, we do not install skills
with a CLI); gstack's release-stamp land rule (§8 — a lander is not a thing we have); `amd/gaia` rc22–rc25 (§8);
`cursor/plugins` churn (§8); inspect's sentinel attribution cluster (§5 — nothing to run until a config axis exists).

## 11. Checked and nothing moved

- **`tools/protocol-check.ps1`** — unchanged since `4f7bed2` (2026-11-09 08:19 −08:00). Re-read: the pass line is
  still `"spec check: {0} checked, {1} error(s) all accepted, {2} warning(s)"` (line 64), so a run in which an arm did
  not reach its comparison prints the same line as a complete one; it still reads `tools/spec-baseline.txt` from the
  working tree with no comparison to `HEAD`; `tools/spec-baseline.txt` still holds **2** entries. Shortlist items 1, 4
  and 5 are all this file. Re-read, not fixed.
- **`omp`** — **18.19.0** (was 18.18.8 on 2026-11-12). `omp read omp://hooks.md` re-read: `agent_start`, `agent_end`,
  `turn_start` and `turn_end` still carry **no return shape**, while `session_before_*`, `context`,
  `before_agent_start`, `tool_call` and `tool_result` all do. `09` §7, `11` §8 and `12` §11 hold unchanged: a
  turn-level gate is not expressible here, so enforcement stays in the driver.
- **`C:/Users/kevin/iimage/scripts/run-plan.ps1`** — **moved**, and the conclusion did not. Three commits landed after
  the last scan: `23e66b1` (2026-11-12T17:13Z, *"0.130.0: a task declares what it waits for, and the claimer honours
  it"*), `e2b11f3` (18:23Z, 0.130.1, *"the runner stops serialising twice"*), `ef4cfe8` (18:24Z, *"the driver owns the
  version bump"*). The line `12` cited as 1037 is now **1026**, and the behaviour is identical:
  `if ($process.ExitCode -ne 0) { return @{ failure = "session exited $($process.ExitCode)"; … } }` — an interrupt, a
  halt and a failed suite are still one string. Read only; nothing written outside this repository.
- **`vercel-labs/skills`, `anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `dsifry/harnesseval`,
  `prime-radiant-inc/superpowers-evals`, `ai-evals-course/evals-skills`, `asmartbear/asb-skills`,
  `prime-radiant-inc/smevals`, `agenthooksprotocol/agent-hooks-protocol`, `mattpocock/skills`,
  `multica-ai/andrej-karpathy-skills`, `affaan-m/ECC`, `georgewangyu/GeorgeCodingAgent`** — **zero commits** in the
  window for thirteen of them (`since=2026-11-12T16:00:00Z`). Our pins are unchanged and re-verified against the
  trees: **`agent-skills 1401c8b8`, `anthropic-skills 683bc88e`, `superpowers 8ca22dba`**. `AGENTS.md` line 92 still
  says the four document skills *"are source-available only, so do not redistribute them"* — false since the Apache-2.0
  relicence recorded on 2026-11-07, checked again today and now stale by six days.
- **`agentskills.io` specification** — re-read: `lastModified: 2026-08-04T22:53:14.470Z`, *"1024 characters"*,
  *"under 500 lines"*; same rules. `07` §9's three violations stand; two are accepted in the baseline.
- **This repository's own surfaces** — `docs/` still holds `DASHBOARD.md`, `GITHUB-PROJECTS.md`,
  `PARALLEL-WORKERS.md`, `UX-EXPECTATIONS.md`; **`docs/EVAL-CELL.md` still does not exist**, so `11` §12's correction
  stands and shortlist items 1, 2 and 5 have no home for their cell shape.
- **Inference** — none run, no benchmark, no gate lowered, no RAM gate consulted (no load attempted).

## 12. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `garrytan/gstack-evals` | **moved, and it is the day** — #337 (2026-11-12T22:31Z) decision-routing results: Jev router **+29.7%** bill on Opus 5.5 (19.8–40.4) and **+18.8%** on Sol (9.2–28.9), success +1.1 pts on both with intervals spanning zero, 1.822×/2.038× wall time, 279 paired SWE-rebench issues; Jev ECE 0.041 over 11,219 decisions, 99% right at confidence 0.9–1.0; caching 91.1%/88.5% of plain input tokens. #339 (2026-11-13T00:50Z) correction: verdicts stand, intervals reproduce, three explanations narrowed — plain agent cheapest only among Opus/Sol-led setups, **caching is not the cause** (priced away, the loss grows to 37.8%/27.5%), Opus's extra spend is 84% main-model turns (2.4 more calls/session); 186 vs 185 groups is MontePy's case, measured not to matter (<0.01 pts over 22 seeds). #336 (2026-11-12T18:54Z) containment corrected: **108–110 of 345**, not 144; particle-1 73 of 400; caches add no exposure. #340 (2026-11-13T05:27Z) base filter **900 s → 2 s** via `cat-file --batch` into `grep -f`. #338 index pages |
| `garrytan/gstack` | **moved, release only** — v1.99.3.0 release stamp #4342 (2026-11-13T14:11Z); releases API still newest v1.99.2.0 (2026-11-12T19:23Z); land accepts a release PR with no `/ship` receipt by checking the head is the stamp of its merge base |
| `UKGovernmentBEIS/inspect_ai` | **moved, no release** (0.3.289, 2026-11-10) — #6528 `excluded`/`zeroed` score reasons kept out of epoch reduction, all-excluded counts as unscored; #6112 (breaking) sandbox lost on log read and made permanent by a rewrite, unrecognised values now raise instead of becoming `None`; #6231 `eval()` raises rather than running a differently-registered task of the same name; #6542/#6513 a judge's time counted as waiting on the limit path |
| `vercel-labs/skills` | **moved** — #2735 (2026-11-12T23:14Z) lock entries record the installed `commit` because `ref` + `computedHash` *"had nothing … to fetch the old version with"*; #2722 (23:25Z) `--rename` + `skillName` because two sources can ship one name and the second silently replaces the first. Release still v1.8.1 (2026-11-10) |
| `EveryInc/compound-engineering-plugin` | **moved, no release** (v3.38.1, 2026-11-12T04:00Z) — #2067 a file symlink in a skill folder threw `ENOTDIR` and killed every eval cell before any host started; #2069 narrowing the edit to the failing span preserved the slop the blunt edit had removed as a side effect (Haiku 5.5: 29/40 → 60/60 passing, 6/10 → 0/15 rewording) |
| `kunchenguid/no-mistakes` | **moved** — #1775 (2026-11-13T10:12Z) a failed push now folds the `pre-push` hook's **stdout** into the error, validated against a real hook and with the fold disabled to prove the test can fail. Release still v1.111.0 (2026-11-05) |
| `cursor/plugins` | **moved, catalogue churn** — PayPal #1217, Rippling #1219, Engine #1223; plugin model unchanged |
| `amd/gaia` | **moved** — rc22 (2026-11-12T21:28Z), rc24, rc25 (06:04Z); no dated artefact for the harness-improvement claim |
| `agentskills.io` (+ `skills-ref`) | **re-read, unchanged** — `lastModified: 2026-08-04T22:53:14.470Z`, 1024-char `description`, body *"under 500 lines"*; our three violations stand |
| `martinfowler.com` (Böckeler row) | **read (late, 2026-11-11)** — Vaccari, "Tests as data" (11 Nov 2026): *"customer tests, not developer tests, become the primary contract"*, the contract *"into test data rather than test code"* *"makes it easier to protect it from unexpected modifications by coding agents"*, a Yes/Yes/No change-expectation table, mutation testing that must also check the message, and its limit (*"does not protect us against … the tests themselves specifying something that is not correct"*) |
| `simonwillison.net` (Willison row) | **read (late, 2026-11-11T22:03Z)** — "Gemini Decisions API": Google, Jev and OpenAI now all sell decision models; Gemini Decision 1 at 10¢/M input, output free, Jev cheapest at 4.2¢, and it returns probabilities (0.0497/0.9234/0.0833/0.9230) where the others return 0/1 — the market shipping the hypothesis `gstack-evals` #337 refuted the next day |
