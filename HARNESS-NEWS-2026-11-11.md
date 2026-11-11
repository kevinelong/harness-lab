# HARNESS-NEWS-2026-11-11 — the published eval found its own task images leaking the answer through git, and the checks that failed on correct work outnumbered the features

**Scanned 2026-11-11**, window = `2026-11-10T16:10Z` → `2026-11-11T16:15Z` (since `10`'s last push).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `omp --version`, `omp read omp://hooks.md` (the event table, to re-check the
`turn_end` surface), `grep`/`ls` over `tools/`, `docs/`, `iimage/scripts/run-plan.ps1` and
`ai_bench/image-models-20261020` (read only), `curl` over GitHub's REST API and `raw.githubusercontent.com`,
and `tools/protocol-check.ps1` once. Nothing written outside this repository.

Previous: `06` (seed), `06b` (our pin's upstream), `06c` (Torres), `06d` (harnesseval), `07`
(README-vs-report correction), `08` (our protocol gate could not fail), `09` (a 45-run audit of one skill),
`10` (the gstack eval lab retracts its own two cuts). **Today's headline is not a release.** It is a
containment note gstack-evals published this afternoon about its *own* published numbers, and it is the
most useful thing this queue has produced for us: the measurement was contaminated by the repository the
agent worked in, and every affected post still had to be read again without the contaminated tasks.

## 1. `gstack-evals` #330 (merged 2026-11-11T15:42Z): the task image contained the fix, and `git diff` printed it

One new wiki post, `wiki/board/2026-11-11-geva-517-git-history-leak-containment.md`, linked from the posts
it affects and superseding none. Quoted:

> *"**SWE-rebench.** 144 of 345 task images keep refs past the task's starting commit, so `git log --all`
> and `git show` can print the fix or hidden tests. particle-1 used that in **68 of 400** L1 sessions (62
> passed). Opus 5.5 used it in **0 of 2,394** sessions. GPT-6.1 Sol used it in **6 of 1,152**, and all 6
> failed."*

> *"**Terminal-Bench 2.** fix-code-vulnerability's image keeps the fix in HEAD and deletes it from the
> working tree, so `git diff` prints it. **113 of 153** sessions on the task saw it, and **all 153
> passed**."*

Three things make this more than a defect report. (a) It is **measured per model**, and the exposure rate is
the interesting number: a small model goes looking through history in 17% of sessions, a frontier model in
0% of 2,394. (b) The **containment is a re-read, not a retraction**: *"Each post's frozen analysis was rerun
without the exposed tasks or the leaking task. No verdict moves"* — with two honest downgrades, particle-1's
clean-task numbers marked *descriptive* *"because the frozen coverage rule gives no outcome on 58 of 80
tasks"*, and Run D's Sol skill-open line becoming an upper bound (*"fewer than 15.3%"*). (c) The advice is
specific and mechanical: *"Strip refs past the starting commit, check the object store, and check the
working tree against HEAD with `git diff HEAD`. Rebuild history so no commit holds the fix, or drop
`.git`."* The review record shows why `git diff` is the wrong command twice over: an outside reviewer
found that *"committing the broken file still leaves the fix at `HEAD^`"* and *"plain `git diff` compares
against the index, not HEAD"*.

- **Applies here:** directly, and it is the first item in this queue that would invalidate a measurement
  rather than improve one. Every instrument we have that grades an agent runs it **inside a git worktree of
  a real repository** — `run-plan.ps1` creates a worktree per task, and a worktree shares the object store
  and *all* refs with the parent. Our frozen rule ("the FIRST measurement stands") makes a contaminated
  reading permanent; this note is the case where the honest repair was *re-reading under the same frozen
  analysis*, which is not the same thing as re-running to change a verdict.
- **Which file changes:** a check in `tools/fixtures/` plus its gate arm in `tools/protocol-check.ps1`; the
  rule itself belongs in `skill://lab-evidence-discipline` (a measurement declares which refs and which
  working-tree state the agent could read). Any future eval cell must carry it.
- **Instrument + cost:** three commands per task image (`git log --all`, `git rev-list --all` against the
  start commit, and `git status`/`git diff HEAD` on a clean start), minutes, no inference. The known-bad
  case is published by a third party: 144 of 345 images, so the check can be shown red before it is trusted
  (README rule 7).

## 2. `gstack-evals` #328 / #326: the planning skill's eval stops at the floor, and a judge that spent its cap answering nothing

**#328 (merged 2026-11-11T14:13:18Z)** is the stage 1 report `10` §2 said was coming:

> *"Plain Opus 5.5's test plans named **8.7%** of where real changes' later bugs, follow-up tests and CI
> changes landed (95% CI 0.7% to 19.1%, 16 changes) … That is under the **0.10 admission line set in
> advance**, so stage 1 reads **FLOOR** and no skill comparison ran. The R48 verdict is **FIX-METHOD on
> task fit**. The post says plainly that this tells us nothing about whether any gst[ack skill helps]."*

A judge that passed its own check graded it (GPT-6 Astra, weighted kappa **0.949**). So `10` §2's reading
holds one day later from a second, independent page: for plan-eng-review the task, not the skill, is the
problem.

**#326 (merged 2026-11-11T11:15:15Z)** records a failure mode no gate of ours names:

> *"Opus at maximum effort spent its whole **32,000-token output cap on thinking and returned no text, on
> both tries**"* — fixed by asking *"up to 64,000 output tokens, still at maximum effort. Every other judge
> and prompt keeps its frozen cap. That includes Astra's and Gemini's audit calls, so Astra's cached
> first-packet answer still holds."*

- **Applies here:** (a) an arm that returns no text must not be read as a result — it is the empty-answer
  version of the third state, and our own cheap-tier roles make a cap-reached-empty turn plausible; (b) the
  repair discipline is the transferable half: **raise the ceiling for the one arm that needed it and leave
  every other frozen cap and cached answer alone**, so a fix cannot become a re-freeze of the whole cell.
- **Which file changes:** `skill://lab-evidence-discipline` (an empty response is `no answer`, never a
  low score); `~/.omp/agent/config.yml` notes only if a role starts hitting its cap.
- **Instrument + cost:** the config rule is free; the A/B is a session per arm and is not worth running on
  the strength of one judge packet.

## 3. `EveryInc/compound-engineering-plugin` #2059 (2026-11-11T06:39Z): an interrupt read as a failed pass, and the pass re-run

> *"Pressing Ctrl-C while `bun run test` is killing a wedged pass now stops the run with the signal's
> status (130 for SIGINT). Before, an interrupt that landed while the runner was killing a lost-exit pass
> started a second full pass, and one that landed during a stall kill returned 1 with the 'no junit report'
> message, **as if tests had failed**."*

Cause, in its words: *"four independent flags on the pass result whose precedence came from the order of
`if` statements in `main`, with the lost-exit check ahead of the interrupt check."* The fix is a table, one
outcome per finished pass decided in one function: `1 interrupted → return the signal's status, no re-run`;
`2 lost exit → re-run once, then fail`; `3 stalled → fail, no re-run`; `4 exited → exit code, then the
existing TimeoutError re-run logic`.

The validation sentence matters as much as the fix: *"The bug was found by reading the code, not reproduced
end to end: the window is the moment between the runner's kill and the pass exiting, which a test cannot
hit reliably. New tests pin the outcome function instead."* That is an honest statement of what its test
proves.

- **Applies here:** `C:/Users/kevin/iimage/scripts/run-plan.ps1` decides a session with one line —
  `if ($process.ExitCode -ne 0) { return @{ failure = "session exited $($process.ExitCode)"; … } }` — so a
  killed or interrupted session is **indistinguishable from a failing one**, and the suite gate that
  follows cannot tell "the work is wrong" from "the harness stopped it". A timeout is already handled
  separately one screen above (`"timed out after {0} minutes … the clock is not a verdict on the work"`);
  the interrupt case is the missing row in the same table.
- **Which file changes:** `run-plan.ps1` (an outcome function returning `interrupted | lost-exit | stalled |
  exited`, and no re-run for the first and third), mirrored by `tools/protocol-check.ps1`'s pass line.
- **Instrument + cost:** the interrupt row is testable by killing a stub child at a known point — a fixture,
  minutes, no inference. The published bug also has a published *non*-reproduction, so the test must pin the
  decision function, not the race.

## 4. `compound-engineering-plugin` #2056 (06:34Z) and #1632 (02:40Z): a claim recorded after the write, and a lookup that could not be read read as an answer

**#2056** — the ownership bug our own claim lock would have:

> *"An install that failed partway used to leave skills, prompts, or agents that never updated again: every
> later `install --to …` skipped them with 'existing unmanaged directory (not overwritten)'. … The writers
> recorded ownership in `install-manifest.json` **only after every file was written**, so files from a
> failed run were on disk with no manifest claiming them, and the next run read them as the user's own.
> Each writer now records its claim **before** it writes."*

It also names the trade it accepted rather than hiding it: *"A path is now claimed before it exists. If an
install fails before creating it and the user then puts their own file at that exact path, the next install
replaces it … Paths that already hold something unowned (a user's directory, a symlink, a store that
resolves outside the root) are still never claimed."*

**#1632** — the third state, for the fourth day running, now in a *lookup* rather than a status:

> *"`ce-babysit-pr` no longer treats a review lookup it could not finish as proof that no review is
> coming. Before a PR can be called ready, a place that failed to load or stopped at a page limit now holds
> the bounded review wait until a full re-read shows nothing pending."*

And it deletes 16 tests that measured text, not behaviour: *"the 16 regexes in
`tests/skills/ce-babysit-pr-settle-acquisition.test.ts` checked only that certain sentences existed, and the
next plain-language rewrite would…"* — the same class `09` §1 measured at 60%.

- **Applies here:** both are our own files. `run-plan.ps1`'s claim for a task is written into the ledger,
  and a driver killed between acquiring a worktree and writing its claim leaves a row indistinguishable
  from a user's; `docs/PARALLEL-WORKERS.md` tells a worker to claim, so the order of claim vs write is a
  documented practice, not an implementation detail. #1632 is the rule for `tools/protocol-check.ps1`'s
  unfinished arm: a lookup that could not run is `unread`, never `clean`.
- **Which file changes:** `run-plan.ps1` (claim before write, and a startup pass over rows whose process is
  gone — the shape `no-mistakes` `1cde687d` already published on 2026-11-08), `docs/PARALLEL-WORKERS.md`,
  `tools/protocol-check.ps1`.
- **Instrument + cost:** a fixture that fails an install partway and re-runs — one script, minutes. Their
  test exists; ours does not.

## 5. `vercel-labs/skills` **v1.8.0** (2026-11-10T18:29:49Z) and **v1.8.1** (23:59:25Z): the lock we lack, now with a verifiable hash and a restore path

`10` §8 saw six installer commits and called the lock not installable mid-scan. Twelve hours later it is a
minor release whose changelog is the design:

- **`feat(lock): verifiable, portable computedHash and lock v2` (#2685)** — the pin is a hash, not a sha in
  prose.
- **`fix(cli): restore skills-lock.json with `skills install`/`skills i` and no source` (#2683)**, plus
  **`feat(install): link restored skills into agent directories` (#2681)** and **`feat(install): keep
  restoring when a lock entry fails` (#2680)** — a restore that reports the failed entry and continues
  instead of stopping, which is the announced-fallback rule as code.
- **`fix(add): report lock file write failures instead of ignoring them` (#2606)** — a lock write that fails
  silently is a vendored tree with no pin.
- **`fix(installer): check all install targets before writing` (#2724)** and **`fix(installer): never delete
  agent category dirs on install` (#2723)** — the data-loss pair `10` §8 recorded, now shipped.
- **`fix(git): enable core.longpaths so long Windows paths can be checked out` (#2637)** and
  **`test: relax vitest timeouts on windows` (#2720)** — relevant only because this box is Windows.
- v1.8.1 is three fixes, one of them the CLI subpath export (**#2734**), i.e. a release that broke its own
  API for a few hours.

- **Applies here:** our three vendored packs are git clones pinned by a sha **written in prose**
  (`SOURCES.md`, `AGENTS.md`), and "is this tree still the pin?" is answered by a human reading a log. Lock
  v2 answers it with a hash and can restore. What we still should not do is adopt the CLI: Node ≥ 22.20,
  telemetry, and a harness change inside a reading-only run.
- **Which file changes:** `SOURCES.md`'s vendor rows and `AGENTS.md`'s pins gain a `computedHash` column, or a
  `vendor.lock.json` beside them; no code.
- **Instrument + cost:** a script that hashes each vendored tree and compares it with the recorded value —
  an hour, no inference, and it would have caught `06b`'s 803-commit drift at commit 1 rather than day 1.

## 6. `gstack-evals` #327 (2026-11-11T13:03Z) and #331 (15:24Z): a gate cache keyed by every input that can change the verdict, and a dependency installed by checksum

**#327** is the second and last pre-data PR for the pstack checks eval, and its containment gate is the
pattern:

> *"The containment gate digests the tree volume **before the image build and again after the check**. It
> reuses a record only when both digests match it; otherwise it runs the check and stores no reusable
> digest."* … *"The reuse key adds the sha256s of `fix.patch`, `test.patch`, the fail-to-pass ids and the
> image build script, plus the base commit."*

Every item was written test-first and *"each test fails on the old code and passes on the new"*.

**#331** exists because a required check failed for a reason unrelated to the change:

> *"CI's required `checks` job now installs age from its official GitHub release instead of from Ubuntu's
> apt mirrors, so the job no longer fails when those mirrors are unreachable"* — four tries at 15/30/60 s,
> a pinned SHA-256, the release's Sigsum proof checked with `sigsum-verify` v0.13.1, and *"It fails unless
> the unpacked `age` reports v1.3.2"*. The same outage is visible in #330's own test section: *"its 'Install
> age' step stopped because the runner couldn't resolve Ubuntu's apt mirrors … The same step fails on main's
> own push, so this is a runner outage, not this change."*

- **Applies here:** both are about a gate's own dependencies. Our `tools/protocol-check.ps1` shells out to
  `python`; a missing interpreter is `Fail 'no python interpreter for check-skills-spec.py'` (correct), but
  nothing pins the interpreter or its version, and nothing keys a cached result to the inputs that produced
  it. The `git diff HEAD` lesson from §1 is the same shape: an identity that omits an input is not an
  identity.
- **Which file changes:** `tools/protocol-check.ps1` (require a tool version and print it), plus a reuse key
  if we ever cache a fixture result.
- **Instrument + cost:** assert `python --version` and the checker's own version on the pass line; minutes.

## 7. `amd/gaia` v0.26.0-rc17 (2026-11-10T21:50:56Z), `no-mistakes` #1760, `cursor/plugins`, and the rest of the day

- **`amd/gaia` rc17** turns the `rc16` change into a **breaking** one: *"Dynamic tool loading is on by
  default, and its old settings are gone — `GAIA_DYNAMIC_TOOLS_TAU` and `GAIA_DYNAMIC_TOOLS_MAX` no longer do
  anything, and a choice made under the old Beta toggle is not carried over."* Still no dated artefact for
  the "builds and improves harnesses" claim, so it stays a source, not a finding. The one transferable line
  is unchanged from `10` §8: tool *retrieval* instead of a full tool list, which is a candidate answer if
  our skill index ever outgrows the system prompt.
- **`no-mistakes` #1760 (2026-11-11T02:00:45Z)** — docs only: *"explain readable squash-merge commits"*. No
  gate change; the read-only `pr-verify` from `10` §8 is still the interesting part and still unimplemented
  here.
- **`cursor/plugins`** — five PRs, all catalogue churn: Canva added **#1209 (04:41Z)** and reverted **#1210
  (05:03Z)** twenty-two minutes later, Framer **#1208** and Jobber **#1207** removed, Eight Sleep **#1212**
  added. Plugin model unchanged; standing question 1 unchanged.
- **`UKGovernmentBEIS/inspect_ai` 0.3.289 (2026-11-10T16:55Z)** and a cancel-path cluster: **#6455** *"an
  operator cancel during scoring no longer hides a scorer error"*, **#6457** *"a retry chosen in the cancel
  dialog no longer re-runs a task cancelled with `inspect ctl`"*, **#6267** (2026-11-11T16:01Z) *"a second
  eval() in the same process ignores a changed display setting"* — process state carried across cells. The
  first two are §3's family in the runner we would use for a config axis; recorded, nothing to do until we
  have cells.
- **The one new artefact the search turned up** is §8 below, and the rest was noise: marketplace pages with
  no dates, a `DevAgentRadar` "harness" landing page, and generated skill directories — the same class `09`
  and `10` already recorded as unreadable.

## 8. New source: the **Agent Hooks Protocol** draft — turn end is *observe-only* there too

Found by search (PyPI `agenthooksprotocol` 0.11.0, Apache-2.0, ~1 week old, 556 weekly downloads), then
read at the source: `agenthooksprotocol/agent-hooks-protocol`, created **2026-08-25T14:15Z**, last push
**2026-11-04T10:29Z**, 2 stars, 11 open issues, Apache-2.0, Rust tooling. Its README: *"The project is at an
early stage. All current protocol artifacts are Working Drafts."* The abstract:

> *"AHP defines a vendor-neutral interface through which an agent harness can ask an external backend to
> inspect and control an impending runtime operation. … Implementations advertise the events, modes,
> targets, and operations they can faithfully support; the schema catalogue does not require every harness
> to implement every boundary."*

Two facts are checkable and they answer standing question 1 for the fourth time, from a third direction:

1. **The turn boundary in the catalogue is observation.** The fixtures
   `catalogue-turn.finish.before.valid.json` and `catalogue-turn.end.valid.json` both use
   `"method": "hooks/observe"` — no decision field. The abstract says so explicitly: *"Observations do not
   make decisions."*
2. **The decision-capable boundary is tool interception**, which has its own conformance profile
   (`conformance/draft/profiles/tool-interception.md`) alongside `lifecycle-observation.md`.

So `09` §7's finding — omp's `turn_end` has no return shape, so a Stop-style turn gate is inexpressible —
is not an omp shortcoming: the vendor-neutral protocol also treats turn end as an observation, and puts
interception at the tool call. Our conclusion (enforcement lives in the driver) is where the ecosystem's
protocol currently sits.

- **Applies here:** nothing to adopt today — no harness we use implements it, and a draft with 2 stars is
  not a dependency. What is liftable is its **frozen-snapshot discipline**: four parallel `draft/` trees
  (spec, schema, fixtures, conformance) with one mutable key `draft` and *"no `latest/` alias: use `draft`
  for current work or an exact `YYYY-MM-DD` date for a published snapshot"*. That is our "frozen evidence"
  rule stated as a version scheme, and it is the cheapest possible answer to "which snapshot did this
  verdict read?".
- **Which file changes:** `SOURCES.md` (new row, question attached); `skill://lab-evidence-discipline` if the
  snapshot-key idea is adopted.
- **Instrument + cost:** none. Reading only.

## 9. People: Itamar Gilad (2026-06-21) and Shreyas Doshi (2026-07-02)

Two rows, as the queue allows. Both predate the window; both were unread, so these are queue findings and
the dates are stated for that reason.

**Itamar Gilad, "How To Measure Development Productivity?"** (`itamargilad.com`, published
**2026-06-21T13:42Z**, modified 2026-06-23; the row's question is *where does evidence outrank the plan*).
The answer inverts the question — it is not about evidence beating a plan, it is that **output metrics are
the plan**, and they are harmful:

- *"commits, pull requests, and tokens suffer from the exact same problem as lines of code did in the
  1980s — they say nothing about the real value the software creates."* The KLOC story is IBM/Microsoft,
  via Ballmer; the current version is *"with AI we're back to measuring success by lines of code"*.
- Output is the second wrong answer, for three stated reasons: **uncertainty** (experiment success rates
  *"33% or less"*, so *"if you ramp up output you also ramp up the waste"*), **perverse incentives** (*"once
  they realize they are measured on output, that's what they'll optimize for"*), and **system effects**
  (bloat, WIP — citing Cuttler).
- His alternative is goal-outcome measurement with dev metrics *"in a supporting role, rather than take
  center stage"*, and his own simulation: an outcome-driven team at 10% less throughput producing **9×** the
  value of an output-optimising one over two years — his numbers, from his simulation, not measured.
- **What it changes here:** our ledger counts tasks done and prices them; that is the KLOC of 2026 by this
  argument, and it is now the **third** independent PM source to say so (Cagan 2026-11-06 via `09` §10;
  Orosz 2026-10-20 via `10` §9). No file changes: the honest entry is that our gap is named and unfilled,
  and the cheapest unfilled part is still `10` §9's pair — PR size at merge, and a spend-diagnosis pass.

**Shreyas Doshi, "The Fundamental Cognitive Bias of Product Builders"** (`shreyasdoshi.substack.com`,
**2026-07-02**; his site root 404s, the Substack archive does not). The row asks for a framework of *when
not to automate*, and **the free post does not give one**: it is a four-belief compound bias (*"My product
is great, but it isn't successful because I have a marketing & distribution problem"* … *"To succeed, I must
just keep making my product better"*) whose explanation is an off-site Claude chat link, not the post. Two
things survive for us: the fourth belief is *"just keep making the product better"* — the default a nightly
loop institutionalises — and the top comment (2026-07-03, liked by the author) supplies the harness
connection the post omits: *"AI probably makes the reflex worse because it lowers the cost of adding more
product instead of forcing the harder question."* Recorded as a **partial read with no framework**; the row
stays open.

## 10. Ranked shortlist (7)

1. **Ask whether the answer was in the repository the agent worked in** (§1: 144/345 SWE-rebench images,
   68/400 sessions for one model, 113/153 on one Terminal-Bench task with all 153 passing). Three commands
   per task image; the repair is a re-read under the frozen analysis, not a re-run. *Why first:* it is the
   only item that can silently invalidate every other number we produce, it costs minutes, and the
   known-bad case is published by the lab that found it.
2. **An interrupt is not a failure** (§3: precedence from `if` order produced a second full pass and a `1`
   *"as if tests had failed"*; the fix is one outcome function, with `130` for SIGINT). Our
   `run-plan.ps1` maps every non-zero exit to `"session exited N"`. *Why second:* it changes what a worker's
   turn is recorded as, the row already has a published shape, and our timeout path shows the table is
   half-written.
3. **Claim before write** (§4: ownership recorded after the write left files that *"never updated again"*;
   the fix claims the path before it exists, and states the trade it accepted). *Why third:* the same
   ordering bug is in our claim flow, and `docs/PARALLEL-WORKERS.md` already tells workers to claim.
4. **Unread is not absent, and empty is not a low score** (§4 #1632: a lookup that failed *"holds the
   bounded review wait"*; §2 #326: a judge that burned its cap and *"returned no text"*). Our gate has a
   `note` for the un-compared case and no third state on its pass line. *Why fourth:* it is a wording and
   exit-code change in `tools/protocol-check.ps1`, and it is the fourth consecutive day this class appeared.
5. **A lock that can be restored, with a hash** (§5: `computedHash` lock v2, restore with no source,
   `keep restoring when a lock entry fails`, `report lock file write failures`). Our three vendor pins are
   prose shas. *Why fifth:* it makes `06b`-class drift detectable at commit 1, but no file in this repo is
   broken by its absence today.
6. **A record's completeness is part of its verdict** (`10` §6, carried: `checks=N of M`, incomplete
   refuses; now with §7's `cancel hides a scorer error` as the same family). *Why sixth:* still a fixture
   plus one line, still not written, and it has now survived two scans without being done — which is
   itself the finding.
7. **A gate fix freezes nothing it did not measure** (§2 #326: one judge's cap raised, *"every other judge
   and prompt keeps its frozen cap"*; §6 #327: a cache reused only when both tree digests match). *Why
   last:* we have no cells to freeze yet, so this lands as a rule in the eventual eval-cell doc, not as
   code.

**Deferred, deliberately:** `npx skills` v1.8.x adoption (Node ≥ 22.20, telemetry, harness change mid-scan —
the lock *shape* is item 5 and is liftable without the CLI); the Agent Hooks Protocol (§8 — draft, 2 stars,
no harness we use implements it; the snapshot-key idea is recorded, not adopted); `amd/gaia` rc17 (marketing
claim, no dated artefact); inspect's cancel-path cluster (§7 — nothing to run until a config axis exists);
and the plan-eng-review question itself (§2 — stage 1 read FLOOR on **task fit**, so a further skill
comparison would be measuring the wrong thing).

## 11. Checked and nothing moved

- **`anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `mattpocock/skills`,
  `dsifry/harnesseval`, `prime-radiant-inc/superpowers-evals`, `ai-evals-course/evals-skills`,
  `asmartbear/asb-skills`, `prime-radiant-inc/smevals`** — the commits API returns **zero commits** for all
  nine in the window (`since=2026-11-10T15:30:00Z`). Our pins are unchanged: `683bc88e`, `1401c8b`,
  `8ca22db`. `AGENTS.md`'s "source-available only, do not redistribute" line about the four Office skills is
  still false after the Apache-2.0 relicence recorded on 2026-11-07.
- **`garrytan/gstack`** — no release after **v1.99.0.0** (2026-11-10T01:29Z); two merges today, both
  repaired checks rather than features. **#4293 (14:37Z)**: *"Any release that adds no new ship-policy key,
  such as the v1.99.1.0 release PR #4291, used to fail free-tests on one doctor test"* — and the
  before/after *image* could not be captured because *"the screenshot tool's secret scanner reads the
  version numbers as public IP addresses and refuses the capture"*, so the evidence is text. A checker that
  fails correct work, inside the tool that would prove the fix. **#4286 (2026-11-10T17:37Z)**: on Windows,
  *"/review and /ship stopped at their first step"* under non-Claude hosts because a copied install omitted
  three source files — recorded because this box is Windows and our vendored packs are copied trees.
- **`tools/protocol-check.ps1`** — unchanged, and it still prints `spec check: N checked, E error(s) all
  accepted, W warning(s)` with no `checks=N of M` (`10` §6), and still has no third state on its pass line.
  Both items are in today's shortlist as 4 and 6; re-read, not fixed.
- **`omp`** — **18.18.8** today, up from the **18.18.3** recorded on 2026-11-09/10: five patch releases past
  this box's last measurement, and CE validated #2045 against 18.18.5. `omp read omp://hooks.md` still
  lists `agent_start`/`agent_end`/`turn_start`/`turn_end` with **no return shape**, while `tool_call` and
  `tool_result` carry documented overrides — `09` §7 holds after the upgrade, and §8 above says the
  ecosystem's own draft agrees.
- **`agentskills.io` specification** — not re-read: undated, no changelog, unchanged on 2026-11-08. A source
  limit, not a finding. We still violate it in the three places `07` §9 measured.
- **Inference** — none run, no benchmark, no gate lowered. The lab's RAM gate was not consulted today
  because no load was attempted.

## 12. One correction to `10`, and it is the cheapest kind

`10` §3 and §10 both say a change lands in `docs/EVAL-CELL.md`. **No such file exists** in `harness-lab/docs`
(which holds `DASHBOARD.md`, `GITHUB-PROJECTS.md`, `PARALLEL-WORKERS.md`, `UX-EXPECTATIONS.md`), in
`iimage/docs`, in `ai_bench/image-models-20261020` or in `local-llm-lab` at depth 3 — checked by `ls` and by
`find … -iname '*EVAL*'` today. The cells are real (`EveryInc/…/tests/skill-eval-cell/`, gstack-evals'
preregistration trees); the *file we said would hold our version of them* is a plan that was never
written. A dated correction is appended to `HARNESS-NEWS-2026-11-10.md`; the item is unchanged, its target
is now "create `docs/EVAL-CELL.md`", and this is README rule 6's failure at its smallest scale — a claim
whose artefact does not exist reads exactly like a claim whose artefact does.

## 13. Sources marked read in `SOURCES.md` by this scan

| source | verdict |
|---|---|
| `garrytan/gstack-evals` | **moved, and it is the day** — #330 (15:42Z) git-history leak containment: 144/345 SWE-rebench images, particle-1 68/400 sessions, Terminal-Bench 113/153 with all 153 passing, frozen analyses re-read without the exposed tasks, *"No verdict moves"*; #328 (14:13Z) plan-eng-review stage 1 = **FLOOR** (8.7% [0.7, 19.1], 16 changes, judge kappa 0.949), no skill comparison, R48 FIX-METHOD on task fit; #326 judge returned no text at its 32k cap; #327 containment gate keyed by tree digests + patch sha256s; #331 age installed by checksummed release |
| `vercel-labs/skills` (`npx skills`) | **moved to v1.8.0 (2026-11-10T18:29Z)** — lock v2 `computedHash` (#2685), restore with no source (#2683), link restored (#2681), keep restoring past a failed entry (#2680), report lock write failures (#2606), check all targets before writing (#2724), never delete category dirs (#2723); v1.8.1 (23:59Z) restores the CLI subpath export (#2734) |
| `EveryInc/compound-engineering-plugin` | **moved, no release** — #2059 interrupt no longer re-runs the suite (one outcome function, 130 for SIGINT, validated by reading the code); #2056 claim before write; #1632 unread lookup is not "no review coming", and 16 wording-pin regexes deleted; #2055/#2053/#2057/#2058 also merged |
| `garrytan/gstack` | **moved, no release** — #4293 a release-stamp test that failed on correct releases (and a screenshot tool that refused the capture after reading version numbers as IPs); #4286 copied Windows installs lost three files |
| `kunchenguid/no-mistakes` | **moved, docs only** — #1760 readable squash-merge commits; no gate change |
| `cursor/plugins` | **moved, catalogue churn** — Canva #1209 added / #1210 reverted 22 minutes later; Framer #1208 and Jobber #1207 removed; Eight Sleep #1212 added |
| `inspect` (`UKGovernmentBEIS/inspect_ai`) | **moved** — 0.3.289 (2026-11-10T16:55Z); #6455 a cancel during scoring hid a scorer error, #6457 a retry re-ran a cancelled task, #6267 a second `eval()` ignores a changed setting |
| `amd/gaia` | **moved** — v0.26.0-rc17 (2026-11-10T21:50Z): dynamic tool loading default and its old settings removed (breaking); still no dated artefact behind the harness-improvement claim |
| `agenthooksprotocol/agent-hooks-protocol` | **new, read** — Apache-2.0 working draft, created 2026-08-25, last push 2026-11-04, 2 stars, SDK 0.11.0; `turn.finish.before` and `turn.end` are `hooks/observe` (no decision), tool interception has its own conformance profile; frozen snapshots keyed by date with *"no `latest/` alias"* |
| `itamargilad.com` (Itamar Gilad) | read — "How To Measure Development Productivity?" (2026-06-21): KLOC → commits/PRs/tokens are all activity; his simulation's 9× outcome advantage is his own fictional model |
| `shreyasdoshi.substack.com` (Shreyas Doshi) | read, **no framework found** — "The Fundamental Cognitive Bias of Product Builders" (2026-07-02) is a four-belief bias whose explanation links off-site; the row stays open |

## 14. One operational fact about this run: the disk filled mid-write

`C:` was at **0 bytes available** when this report's edits ran (`df`: 929G used of 929G, 100%). One write failed
with `ENOSPC: no space left on device` and left **`PEOPLE.md` truncated to 0 bytes**; it was restored from `HEAD`
by `git checkout -- PEOPLE.md` and re-edited, and `git diff` shows no other loss. Space was recovered by deleting
exactly two stale files from `%TEMP%` — a 245 MB VS Code installer from 2026-11-10 and a 127 MB `wct2435.tmp` from
2026-10-23 — leaving **355 MB** free; nothing else was deleted, no process was killed, and no project file outside
this repo was touched.

Two consequences worth recording rather than smoothing over. (a) An edit tool that truncates before it writes turns
a full disk into **data loss in a tracked file**, which is the same class as §1's finding: the failure was invisible
until `git status` was read, and only version control made it a one-command repair. (b) A scan that reports "written"
on a full disk is the third state again — the report exists, the *edit* did not, and the gate in this repo checks
skill specs, not whether its own writes landed. If this recurs, the scan should check free space before writing
rather than after a failure.
