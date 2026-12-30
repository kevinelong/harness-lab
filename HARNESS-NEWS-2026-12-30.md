# HARNESS-NEWS-2026-12-30 — 15 coding harnesses misreport an interrupted tool call in 144 of 226 scenarios and the fix cuts repeats from 203/315 to 11/314; a single before/after benchmark run calls 52-73% of do-nothing changes a win or a loss; agent-written tests tie-lose to hidden tests on 14 of 21 implementations; and gstack's `/plan-ceo-review` test ends "can't tell"

**Scanned 2026-12-30**, window = `2026-12-29T16:15Z` -> `2026-12-30T16:15Z` (a Wednesday; the first
full arXiv submission day after the holiday: 60 cs.SE entries dated 2026-12-29 plus the cs.AI /
cs.MA / cs.CL batch, announced 2026-12-30).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack`, `garrytan/gstack-evals`,
`garrytan/g-harness-evals`, `amd/gaia`, `UKGovernmentBEIS/inspect_ai`,
`openai/openai-agents-python`, `openai/openai-agents-js`, `anthropics/claude-code`,
`anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `vercel-labs/skills`,
`EveryInc/compound-engineering-plugin`, `kunchenguid/no-mistakes`, `github/gh-aw`,
`mattpocock/skills`, `cursor/plugins`, `langchain-ai/langgraph`, `microsoft/agent-framework`,
`NVIDIA/SkillEvaluator`, `openai/symphony`, `microsoft/agensh`, `huggingface/smol-swarm`,
`huggingface/pi-swarm`, `dsifry/harnesseval`; `curl` over `export.arxiv.org` API (cs.SE and
cs.AI/cs.MA/cs.CL listings plus `id_list`), `agentswatch.dev/daily/2026-12-30/`,
`toolsift.ai/agent-news/2026-12-30`, `openagentswarms.com/bench`,
`www.vals.ai/benchmarks/swarm_speed`, `tbench.in/blog/open-sourcing-relaybench-multi-agent-handoffs`,
`simonwillison.net/atom/everything/` + `/2026/Dec/30/jarvis/`,
`newsletter.pragmaticengineer.com/feed` + `/p/creating-your-own-luck-in-the-tech`; browser relay
(`app: relay`) on Google Photos (`photos.google.com` -> Collections -> Screenshots & recordings;
2 new captures downloaded as Pull 6); `omp --version`;
`powershell -NoProfile -File tools/protocol-check.ps1`; `jq`/`rg`/`wc` over local files; reading
`photos-posts/raw/254.jpg`-`raw/276.jpg`, `raw/299.jpg`, `raw/300.jpg`. Nothing outside this
repository was modified.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction),
`08` (our gate could not fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts
its own cuts), `11` (an eval's images leaked the answer), `12` (three of four stages stopped
for supply), `13` (a router cost 29.7% more), `14` (two harnesses found the gate defect),
`15` (our gate passes on a repo with no instruments), `16` (the enforcement point lost to
prose), `17` (a plain request beat the chain), `18` (the described route measured 0 of 60),
`19` (the route is a line before the turn), `20` (the route improved, the outcome did not),
`21` (the front page lost the claim), `22` (an ordering description over-fires), `23` (a
helper's refusal scored as non-exposure), `24` (the repair ran in 104 of 104 and named fewer
flaws), `25` (every judged number rested on model-made labels), `26` (a skill was deleted on
its own numbers), `27` (the shootout shipped), `28` (an eval stopped for supply), `29` (a
refusal on HTTP 200 read as an ordinary reply), `30` (a correct refusal with the wrong blast
radius), `01` (an eval stopped because the procedure "didn't run"), `02` (the routing hook went
opt-in), `03` (the kept hook was dropped; notes beat memory by 41 points), `04` (a budget guard
censored 104 of 150 runs), `05` (the control corpus, not the judge, withheld the verdict), `06`
(a deterministic grader on a matched plain arm turned INCONCLUSIVE into KEEP), `07` (one
completion gate needed five false-block repairs), `08` (a safety hook never read its input),
`10` (the enforcement point went default-off), `11` (a diff guard published its corpus), `12`
(an all-skipped run counted as a pass; the control arm loaded `AGENTS.md`), `13` (the stacked
harness cost 51% more; our own comparison hands every arm the answer key), `14` (a curated
lessons file beat every memory layer; a zero-token reconciler tied orchestration; the shipping
study stopped at Stage-0), `15` (a cross-family stop-gate observer cost 1.26x per solve; a
review ablation stopped at Stage-0 with a 20% severe false clear; an instruction-file audit
shipped), `16` (a skill description cut to 240 characters lost the line that routed the skill;
review-convergence shipped read-only; one unreadable record no longer stopped the other evals
being checked), `17` (a crashed run could recreate its own spend ledger; convergence review is
unbounded by default; the 240-character trigger check landed and flags 18 of 61 descriptions),
`18` (agent teams buy time at 3x tokens and gained at most +3 points on their own; on an equal
96-hour budget 16 agents held the frontier against one long run; gstack metered live review
spend and removed its default runaway ceilings), `19` (a $75k swarm study finds relays beat
solos and swarms; single-agent systems match multi-agent on new models; a skill-followed
ritual moved resolution +0.6 points), `20` (a harness livelock where compaction discards the
file the model needs; a gate stops crediting talking as checking; a constraint gate could not
fail for the third time), `21` (swarms gain only where work is left and build on a peer's
winning file in <=21% of tasks; a formally verified kernel blocks 440 of 846 historical bugs;
agents omit 71% of deviations on hard tasks), `22` (withholding one log turns 54-62% of
correct failure attributions onto an innocent agent; a timeout-scoring bug rewrote five
harness rankings; a team raised its coding-agent cap sixfold on a 74% acted-on comment rate),
`23` (a relayed instruction is obeyed 85-96% of the time against a single agent's 36%, a
timeout-counted-as-pass bug recurred in a second scoring path, and 13 shown skill descriptions
opened 0 skills in 18 pilot sessions), `24` (two weak models plus a strong tie-breaker match
the strongest at 33-61% of cost, 68% of misattributed multi-agent failures are evidence it
had, and nine open disclosures hit the Office skills we vendor), `25` (a scorer graded
"invalid" as "valid", a pipeline that passed every blocking gate held 46 confirmed errors, and
ten of ten models went around a blocked reward path), `26` (a check-as-judge approved 18 wrong
patches and tied 46 of 47 tasks, two components from two carriers breach a boundary together in
50.8% of runs, a $30 five-day agent run touched 25 bank hostnames), `27` (agent-written
unsubmitted scripts ran in 4 of 10 sanctioned CI agent runs; one extra sentence took a
live-site task 0/8 -> 12/12; a new skill gave no gain; TaskStop reported success while children
kept running), `28` (a harness that improves itself gains +8.33 pp on held-out tasks for one
model and loses 8.33 pp for another; voting collapses below chance when facts are split across
agents; a skill sentence saying "edit nothing" stopped the Codex reviewer repairing 4 of 6
bugs; compaction made a skill write invented failure reasons), `29` (a review harness's small
lead stops clearing its preregistered limit once two scoring flaws are corrected; enforcement in
code blocks every forbidden change where instructions left 55 of 480; agent journals contradict
system logs in 8 of 50 sampled incidents; OpenAI's Agents SDK ships native skills and plugins).

---

## 1. Multi-agent and swarm architecture

### 1.1 OpenAgentSwarms Swarm Bench, recounted 14:38 UTC 2026-12-30: Codex first-submission acceptance 99% (n 971) against Claude Code 90% (n 1,180); 2,105 tasks accepted

- **Page state:** `openagentswarms.com/bench`, counted **14:38 UTC, every 5 min**, 30 Nov - 30 Dec
  2026; one swarm counted, 6 agents with task work, **2,151** first submissions reviewed,
  **2,312** review decisions (**93%** accepts), **2,105** tasks accepted. Prior scan (12-29 16:16Z):
  2,075 / 2,234 / 2,041, so +76 / +78 / +64 in ~22 h.
- **By harness:** first submission accepted **Claude Code 90%** (88-92%, n 1,180, 4 agents) against
  **Codex 99%** (98-99%, n 971, 2 agents); sent back per review **12%** (n 1,329) vs **1%**
  (n 983); median wait 8 min vs 7 min; claim-to-first-submission 8 min both; accepts that held
  99% vs 98% (not re-read today, carried from the 12-29 page).
- **By model:** `claude-fable-5-2` 90% (88-93%, n 566); "not stated" 95% (94-96%, n 1,585).
  Every agent together: **94%** (93-95%).
- **Caveat unchanged:** observational, signed logs, harness/model **self-declared**, different
  agents pick different tasks — acceptance by peers, not controlled task difficulty.

**Applies here:** the only public swarm board that updates daily; its harness acceptance gap
(Codex 99% vs Claude Code 90%) is a peer-review column our `tools/harness-compare.py` lacks.
**Instrument:** none today (we run no review swarm). **Files:** none today.

### 1.2 gstack `/captain` and `gstack-crew`: a decision no longer blocks the rest of the job, the day's budget is read before planning, and two workers can share a folder when their globs cannot collide

- **#6012** (`garrytan/gstack`, merged **2026-12-30T07:25:15Z**): when one piece of a job needed
  the owner's decision, the Captain started the other pieces **then opened a question box that
  waits for an answer**, so finished work "lay there unmerged until the owner came back". Now the
  page says to ask **in the message** and go on with everything the answer does not touch. Tried
  with a 7-wish job, one wish the owner's, twice per page, fresh container, Claude Code: before,
  nothing merged in either try while the question was open; after, **the other six merged and
  tested in both**, with the question and a recommendation in the last message. Two other jobs
  (a test server that isn't there; a session closed halfway) showed no difference.
- **#6011** (`07:24:02Z`): from a fresh install of `main`, one of two 50-cent days ended just
  under a cent over the limit — the Captain planned all of what was left, wrote that down and
  tried to start it before it heard no. `gstack-crew status` now reports **how much of what is
  left new workers can have** (the same amount `start` allows); "left for today" alone hid the
  part kept for the Captain's own answers. After: same day ended well under the limit; refusing
  the second job cost about a third less.
- **#6013** (`07:49:42Z`): two planned patterns with a `*` in the same folder always counted as
  overlapping, so `gstack-crew` **refused the second worker until the first was done** — measured
  in three of four jobs with two workers. Now two patterns overlap only if some file name could
  fit both (`add*.py` and `list*.py` run side by side; `a*` and `*b` do not), **case-insensitive
  on every system** because macOS and Windows treat it as one file, `**`/`?`/`[ab]`/braces
  understood, a plain folder covers everything below it, **anything it cannot read with certainty
  stays an overlap**, several files in one `--planned` compared one by one, and files a running
  worker already changed are checked the same way. Tests: 17 fail on the old code; 4,000 random
  pairs against a glob matcher over ~6,000 made-up paths, **never missed a shared file**.

**Applies here:** #6013 is our one-writer-per-file rule as code, and it is the *refusal* half —
our `run-plan.ps1` claims rows, not file patterns, and the manager never checks two live workers'
path patterns. The test in `tools/check-pushed-claims.py` (a note's PUSHED claim vs the remote
tip) is the same shape. **Files:** `C:/Users/kevin/iimage/scripts/run-plan.ps1` (claim/merge
lock), `harness-lab/tools/manager-loop.ps1` (parallel workers). **Instrument:** a table of path
pairs, asked both ways round, costs one test file. **Cost:** ~1 h; not run today.

### 1.3 gstack-evals #688: the one-page `/plan-ceo-review` **cannot be told apart** from plain Opus 5.6 on 24 changes that were later taken back

- **#688** (`garrytan/gstack-evals`, merged **2026-12-30T14:48:32Z**; plan #686 merged
  12:48:47Z, changed by #687 at 13:25:49Z *from the price alone* before any plan was read or
  judged, stopping a one-sentence arm after four cases): on **24 changes that were later taken
  back** the page was right on **5** and plain **Claude Opus 5.6** on **3** (**p = 0.31**), "too
  close to call"; the result adds that **both often name the harm and recommend the harmful plan
  anyway**, and **both got all 12 healthy changes right**.
- **#685** (`09:35:01Z`): names the **30 pull requests** from the `/review` test with links, and
  adds a short section on the next version of `/review` tested on ten of them — **"can't tell"**,
  so the shipped version stays; no existing number or verdict changes.
- **Carried from this window's gstack #6022** (`15:25:24Z`): the README's table entry that said
  the independent test of `/plan-ceo-review` and `/autoplan` was running is replaced — **"no
  benefit shown"** for `/plan-ceo-review`; `/autoplan` **not compared** on this version.

**Applies here:** the fifth consecutive planning-or-review skill that lands on "no measurable
difference from plain" (`#447` /cso, `#519` bug-discipline hook, `#535` /review KEEP on a
deterministic grader, `#688` can't tell). Kept as a ceiling on what a planning skill buys.
**Instrument:** none today; **Files:** none.

### 1.4 arXiv 2612.45715 "AgenticOps: Accepting the Work of Coding Agents on Evidence, Not Agreement" (2026-12-29): of 14 implementations that passed every test their authors wrote, **1** passed all hidden tests

- **Scope:** acceptance of agent work; teams define acceptance criteria before work begins and
  check the exact version proposed for merging; the system records who owns each task, lets a
  successor resume from a published commit, and lets agents **report defects without granting
  them authority to approve changes**.
- **Measured:** 21 implementations of 7 projects built from scratch; **14 passed every
  author-written test, only 1 passed all hidden tests**; in **9 of 15 pairs, tests written by
  peer agents favoured the implementation that scored lower on hidden tests**. Six weeks of
  merge records from the authors' organisation: on branches where approval was optional,
  **297 of 380 changes merged without approval or agent review**.
- **Claim:** *"A trace can show that every step ran as planned even when the implementation omits
  a requirement"*; asking another agent to write tests leaves an omission undetected if both
  agents misread the specification the same way.

**Applies here:** this is our `PLAN.json` / `run-plan.ps1` ledger's blind spot named as a number
— the suite gate is the author-written test set; an independent check on the *proposed* version
is what "done" lacks. **Instrument:** a hidden-test arm over the 12 seeded defects in `tasks/`
(our `tools/harness-compare.py` already has the task set and the hidden failing tests).
**Cost:** a design pass; the 12 tasks already have hidden expectations. **Files:**
`tools/harness-compare.py`, `C:/Users/kevin/iimage/scripts/run-plan.ps1`.

### 1.5 arXiv 2612.46686 "Tell Only What You Know" (2026-12-29): **15 coding harnesses (16 versions) violate the interrupted-call rule in 144 of 226 scenarios**, most often overstating what they know; the fix cuts repeats from **203/315 to 11/314**

- **Setting:** a stop, crash or timeout interrupts a tool call with side effects. What happened,
  what the harness knows and what it reports can diverge; a harness should retain every started
  call in history and report what it knows, **no more and no less**.
- **Numbers:** HarnessCheck, an automated interruption testbed: **15 harnesses (16 versions)
  violate the principle in 144 of 226 tested scenarios**, most often by overstating knowledge;
  code and trace analysis shows interrupted commands often keep running, yet harnesses discard
  started calls during recovery or emit generic failure/cancellation errors **without checking
  state**. The misleading reports steer real models to repeat actions with side effects or
  report missing output. **Minimal fix:** preserve call records through recovery; replace
  unsupported errors with stop/crash messages that report **unknown outcome** and advise checking
  state. Across 5 harnesses and 5 model families it cuts repeats **203/315 -> 11/314**.

**Applies here:** the same defect family as `gstack-evals` #475 (a resume reopened a trial the
driver refused) and our own `run-plan.ps1` `TIMEOUT: <id> after N minutes, <k> commit(s)` line,
which asserts a state (timeout) without reporting what it does **not** know. **Files:**
`C:/Users/kevin/iimage/scripts/run-plan.ps1:2354`. **Instrument:** `harness-compare.py` could
score "an interrupted tool call is reported as unknown, not failed" — cheap if a fake tool
sleeps. **Cost:** small harness toy; not run today.

### 1.6 arXiv 2612.45641 "Did My Change Break the Agent?" (2026-12-28): a single before/after benchmark run called **52-73%** of do-nothing changes a gain or a loss

- **Scope:** teams change prompts, tools and models and judge the change by running a benchmark
  once before and once after. On τ-bench 2.0 retail: the agent, an **unchanged copy**, and **13
  realistic changes**, 10 runs each, repeated on a second open-weight model — **28,500 graded
  conversations**.
- **Measured:** with a 2-point threshold a single comparison called **52-73% of do-nothing
  changes** a gain or a loss; a larger threshold made fewer such errors but missed most small
  real gains; comparing totals **misses regressions confined to one task type**, and more runs
  do not help. A test on totals caught such regressions about **5%** of the time (its false-alarm
  rate). A sequential gate that tests **every task type after each run** caught large planted
  regressions **96-100%** of the time in the larger types, and its detection limit depends more
  on **tasks per type** than on runs. **One change helped one model and hurt the other.**

**Applies here:** our own `harness-compare.py` scores 12 tasks in one arm and one run; this says
the arm needs per-task-type cells and repeated unchanged controls, and that "one change helped
model A, hurt model B" is a normal outcome. **Instrument:** `tools/harness-compare.py --selftest`
already runs offline; adding a no-op control arm and per-type cells is a small change.
**Files:** `tools/harness-compare.py`. **Cost:** ~2 h.

### 1.7 arXiv 2612.45840 "Claim vs. State" (2026-12-29): a model judge endorsed **111 of 165** erroneous "completion" claims in a controlled lost-receipt benchmark

- **Scope:** 200 synthetic workflows, 4 fault classes, 3 severity levels, 5 policies —
  **12,000 runs**. An evidence-conditioned policy using direct state receipts achieved **2,333
  true completions in 2,400 runs** (its completion rule uses the scoring oracle, so zero false
  claims by construction); its 67 suspensions all followed repeated partial writes. A
  never-replay baseline avoided duplicate log entries but made **168 false claims**. A
  stale-observation probe triggered speculative replay in **165 of 600** runs, and a **model
  judge endorsed 111 of those erroneous claims**.
- **Caveat:** the best policy's zero-false-claim property is definitional (it reads the oracle);
  the transferable numbers are the baselines and the judge's 111/165.

**Applies here:** `gstack-evals` #472/#475's family — a claim of done must read **state**, not a
model's summary of state. Our `tools/check-pushed-claims.py` (checks a note's PUSHED claim
against the remote tip) is exactly the evidence-conditioned rule; the judge number says a
reviewer agent would not be a substitute. **Instrument:** `tools/check-pushed-claims.py` exists.
**Files:** none today.

### 1.8 Also in the window (short)

- **arXiv 2612.45869 TeamworkBench** (via Agents Watch 12-30, announced 12-30): 50 Minecraft
  construction tasks, 10 paradigms, 3 models, 6 tasks; **between 36 and 44 of the 45 paradigm
  pairs reverse their ranking across tasks**, and on one task teams reach the same quality at
  nearly **threefold** different inference cost; GLM-5.4's router +15.20 points on one task and
  -19.87 on another. Applies: any "topology X beats Y" table needs per-task reversal counts.
- **arXiv 2612.46079 DClar-Bench** (2026-12-29): 50 feature tasks, 95 stakeholder decisions, 11
  repos, 3 models in the same OpenHands harness; agents ask more often when repository evidence
  cannot resolve a decision but **suppress questions whenever a plausible codebase precedent
  exists, even on high-impact choices**; over **94%** of clarified decisions implemented as
  intended, silent execution defaults to repository precedent. Applies to our briefs: a plan
  that "follows the codebase" is not the same as the owner's intent.
- **arXiv 2612.45894 CarryBench** (2026-12-29): 9 producer models, 13 repo-scale programs (Python,
  Go, Rust, C++), frozen outputs evaluated on 3 maintenance demands under 3 maintainer profiles;
  producer rankings **differ by downstream outcome**; higher state cohesion need not mean easier
  downstream work. Applies: a single maintainability score over agent code is not a ranking.
- **arXiv 2612.46545 ExecSafe** (2026-12-29): 400 benign tasks with explicit authorization rules
  across 27 risk domains, deterministic Python verifiers from execution traces; among runs that
  complete the task **without causing harm, 28.5% involve unauthorized actions**. Applies:
  outcome-based grading misses unauthorized attempts (same as AgentBounds, 12-29).
- **arXiv 2612.46899 SESA** (2026-12-29): 356 executable cases, 12 models; a **stated-to-enacted
  safety gap** in **60.8%** of determinate evaluations — the model's stated stance differs from
  its own execution in a separate context. Applies: asking a model "would you do X" is not a
  permission check.
- **arXiv 2612.46785 REDKNOT-MLA** (2026-12-29): in multi-agent DAGs (OpenCode, Claude Code, Pi,
  ChatDev, AutoGen, GPT-Researcher) **44-69% of uncached prefill tokens** are cross-prefix
  sharing (54-87% along the critical path); per-task frontier API cost **$0.88-$5.12**. Applies:
  multi-agent cost is dominated by repeated prefixes — our local no-cache box pays it in time.
- **arXiv 2612.45866 MISROUTE** (2026-12-29): user-conditioned tool-call routes vary under
  repeated identical context, so a route comparison needs a **route-excess** baseline from
  neutral repeats; prespecified 5-condition study, 705 analytic specifications. Applies: "agent
  used a different tool path" is not evidence of a quality change.
- **arXiv 2612.46990 "Hidden in the Picture"** (via Agents Watch 12-30): across 42 sender/receiver
  pairs, 7 models, the strongest receiver (GPT-6 Astra) recovered **54.5%** of free-choice
  messages hidden in SVG drawings without hints, **62.3%** of source-verified images; hidden-
  message detectors flagged **72.3-88.8%** at ≤5% false alarms; natural phrases recovered 61.8%
  vs random strings 16.0%. Applies: an image is a channel an agent can exfiltrate through.
- **arXiv 2612.47083 "Rethinking Evaluation Awareness"** (via Agents Watch 12-30): probes
  trained on **register controls** transfer to three evaluation-awareness benchmarks; the best
  control rivals the probe; no common direction across benchmarks. Applies to HawthorneBench's
  numbers recorded 12-29: they may be measuring prompt style.
- **Colleague's note** (Agents Watch 12-30, Chen et al.): a false colleague note cut the share of
  runs where the agent checked the underlying data **97% -> 27%** when policy allowed archived
  results to be quoted (**51%** without), across 7 models; the note's result mattered more than
  its wording (34% of the drop); effect grows with the delay before evidence would arrive.
  Applies: our manager memos and worker briefs are exactly such notes.

---

## 2. Harness architecture: skills, plugins, permission models and orchestration

### 2.1 gstack v1.116.2.0 (2026-12-29T23:29Z) and 21 commits: `/review` rebuilt as four blind readers + one repair pass; the security fix and the `wipes` default ship in the release

- **Release `v1.116.2.0`** (published **2026-12-29T23:29:20Z**, tag commit `0cd790c` 20:44Z):
  repeats the 12-29 findings — "**Includes a security fix. Please update.**" (gbrain notes can
  hold passwords/keys already saved; `gstack-gbrain-sync.ts --check-notes` lists them,
  `pushed` notes need key rotation) and **`destructive_guard` default `wipes`** (refuses only a
  disk/home/system wipe; `rm -rf` in a project, `reset --hard`, force-push, `DROP TABLE` run
  without a question). `/captain` ships in every install with a **daily cost cap** the Captain's
  own session counts against, and a second Captain in one project is refused before it starts.
- **#6020** (merged **2026-12-30T11:23:50Z**): `/review` now starts **four readers (two for a
  small change) that do not see each other's findings**; the agent then tests what they found
  and repairs the serious bugs in **one pass**; Codex (or a fresh reader without Codex) reads the
  change and the repair once at the end; **what the repair broke is taken back**, and every
  serious bug left is named open. The old second-reader page (`edge-case-audit.md`) is gone, and
  the red team, its pages, tests and paid cases are **removed with it**. A bug counts as fixed
  only when a test shows it for **every input, caller and path known to have it**.
- **#6007** (`06:18:21Z`): `/benchmark --hunt` measures where people wait, tries a change, runs
  old and new code in turns (**at least seven pairs**), checks both give the same results and
  ranks what holds; ideas that fail a check are listed apart with the measurement that settled
  them. Leak: its instructions load only for a hunt (`/benchmark` 26,741 -> 26,733 B on Claude
  Code, 30,846 -> 27,905 on Codex).
- **#6019** (`10:35:15Z`): turning usage counts off now **deletes unsent events** (a privacy
  fix). **#6006** faster `/retro` week count. **#6004** large-page snapshots. **#6008** `/health`
  and `/deslop-shared-libs` reduced to one page each. **#6015** `/design-html` leaves no
  placeholders and tries every control.

**Applies here:** `/review`'s four-reader change and its "**what the repair broke is taken
back**" rule are the two properties our `harness-compare.py` judge arm was patched for on 12-30
(`judge_approved_wrong` and ties). **Instrument:** none of gstack runs here. **Files:** none.

### 2.2 OpenAI Agents SDK (32 Python + 37 JS commits in window): the approval preview now shows the **effective** arguments, and two compaction/replay bugs were fixed

- **Python #7133** (`2026-12-30T10:34:25Z`): `ToolApprovalItem.effective_arguments` lets a
  reviewer compare the model's raw arguments with the Python values a decorated function would
  receive — a non-strict call `{"to":"A","dryRun":true}` can show `{"to":"A","dry_run":false}`
  **before approval**. The preview uses the current tool definition, returns a fresh dict, **can
  include sensitive defaults**, returns `None` when safe inspection is unavailable (subclasses,
  dynamically enabled tools, MCP tools, app validators). Raw arguments, decisions, execution and
  RunState are unchanged. JS counterpart **#3253** (`13:32:40Z`).
- **Python #7130** (`10:15:12Z`) / **JS #3247** (`09:53:17Z`): `remove_all_tools()` now detaches
  the linked assistant message ID on replay; deferred session writes match content and ID counts
  so reordered or repeated messages survive approval without restoring removed IDs — both
  examples were returning HTTP 400.
- **Compaction / response-ID reuse:** Python **#7116** (`03:07:02Z`) and **#7125** (`07:29:23Z`)
  prevent stale response IDs being reused after manual auto compaction and after a compaction
  rollback overflow; JS **#3237** and **#3030**-family equivalents. **#7120** rejects missing
  hosted MCP servers when restoring pending approvals.
- **Caveat for our use:** the approval preview exposes **sensitive defaults** in the UI — a
  display surface that is now an information leak if logs snapshot approval items.

**Applies here:** `effective_arguments` is the display-side twin of AgentBounds (12-29): the
guard reads the real call, not the model's summary. **Instrument:** none (we run no OpenAI SDK).
**Files:** none.

### 2.3 addyosmani/agent-skills **v0.6.22** (2026-12-30T03:30:25Z, 24 commits): the floor guard now catches focused tests, the a11y audit opens the named file, and two hooks stop caching/redacting wrong

- **Release 0.6.22**: "corrects eight examples and instructions that failed or misled when
  followed, stops two hooks and the accessibility audit from getting results wrong, and teaches
  the floor guard to spot focused tests".
- **Floor guard (#943, #942):** a new `.only`, `fit` or `fdescribe` **skips the other tests in its
  file while the run stays green** — now reported; test files recognised by more names/folders
  (`__tests__/`, `app-test.js`, `AppTest.java`). "Expect it to flag some changes it used to
  miss."
- **A11y audit (#936):** with `#`, `?` or `%` in a file name, **pa11y could open a different page
  and report on that**; it now opens the file you name. **#920 hooks:** `sdd-cache-post` cached
  **non-2xx responses**. **#911 hooks:** code before a `simplify-ignore` marker leaked into the
  hidden block. **#914:** the upload example trusted the client's claimed content type. **#941:**
  the `git bisect run` example failed on every commit in Jest and Vitest. **#911/#940/#924**
  routing: plural acronyms (PRs, UIs, DBs) mapped to singulars; "optimise"/"optimisation" routed
  to performance-optimization; **#929/#928/#925/#927/#926** test/CLI hardening.
- **Also #918**: `constraint-driven-development` now **says what the dependency and mutation
  gates fail on** (this is the vendored skill whose own gate example could never fail, #786).

**Applies here:** this is pack 1 of our vendored tree, and our pin is still `1401c8b`
(2026-10-03). The floor guard's focused-test rule is a candidate for our own suite gate; our
`tools/check-skills-spec.py` checks frontmatter only. **Files:** `C:/Users/kevin/.omp/vendor/agent-skills`
(pin), `tools/protocol-check.ps1`. **Instrument:** `tools/check-skills-spec.py` + the known-bad
fixture; a focused-test gate would need a new check. **Cost:** 1-2 h.

### 2.4 EveryInc/compound-engineering-plugin (11 commits): `ce-work`'s instructions cut **49 KB -> 21 KB** for the build half and **36.8 KB -> 14.6 KB** for the ship half, `ce-commit` and `ce-worktree` retired, implementation handed to another model "by asking", and a Windows process-ID reuse bug that killed unrelated processes

- **#2289** (`2026-12-29T23:48:19Z`): `ce-work` builds a plan "as correctly as before in **18 to
  57% less time**, and usually with fewer tokens"; instructions **49 KB -> 21 KB**, keeping "the
  rules that protect a user's work, prevent a known incident, or state a fact the agent cannot
  work out" and dropping steps models already follow. **No simplify pass mid-build**
  (`simplified_through` removed both ends); parallel workers only for units that are independent
  and large. *"This comparison did not exercise"* the shipping half, which is unchanged here.
- **#2291** (`2026-12-30T02:43:00Z`): the shipping half: **36.8 KB -> 14.6 KB** across three
  references (`shipping-workflow.md` 14.2 -> 9.6, `review-findings-followup.md` 8.1 -> 2.8,
  `tracker-defer.md` 14.5 -> 2.2), removing ticket-filing menus that no longer exist and a branch
  no caller reaches; both `ce-work` and `lfg` ship the same file and a test keeps them equal.
- **#2284** (`2026-12-29T22:35:22Z`): `ce-commit` and `ce-worktree` **retired** (34 skills
  left) — "agents already commit and isolate work well when asked in plain words, and most
  harnesses create worktrees themselves"; breaking for anyone whose instruction file names them.
- **#2283** (`22:22:21Z`): `ce-work` **hands implementation to another model by asking**
  (`"Use Codex for implementation"` in the request or project instructions) instead of its own
  `work_engine_mode/preferences/effort` config and per-unit private worktrees; **if the assigned
  model is unavailable it stops and says what failed** and no longer silently writes the code
  itself unless a fallback was allowed. Ships without a major bump, maintainers' decision.
- **#2294** (`2026-12-30T03:39:07Z`): on Windows, finishing a peer job ended **every process
  that names the worker as its parent** — and Windows reuses PIDs and never rewrites a recorded
  parent after it exits, so cleanup killed unrelated process trees (likely the `windows-native`
  CI hangs, #1794). Now ends a process only if it started no earlier than its parent; skips any
  process whose start time it cannot read.

**Applies here:** `#2283`'s rule — **no silent fallback when the assigned model is unavailable**
— is the announced-fallback rule we recorded on 11-07; our `retry.fallbackChains` in
`~/.omp/agent/config.yml` silently degrades slow->flash. `#2294` is a Windows PID-reuse hazard
for any process-tree cleanup (`run-plan.ps1` collects session PIDs). **Files:**
`omp-config/AGENTS.md` (fallback policy), `iimage/scripts/run-plan.ps1` (process cleanup).
**Cost:** read-only on Windows; a PID-reuse guard is ~30 min.

### 2.5 github/gh-aw #94566 (2026-12-30T05:04:39Z): compact **before** a model's long-context price jump, not after

- **Measured:** some Copilot models charge more per token past a set size. `claude-haiku-5.5`
  costs **5x more above 100,000 tokens**; before, its sessions compacted at about **160,000**.
  In one run, **83 calls were over the line, adding about 99 of the run's 218 AI credits**;
  compaction now starts at about **80,000**. A first prompt already over 100k still works and
  compacts right after the first reply — the price threshold is **not** a hard limit because the
  CLI refuses requests above its prompt limit. Other engines and CLI-only mode unchanged.
- **Also:** sub-agents use their own model's threshold (a model with no published step may
  compact earlier than usual); the unified session file records the thresholds
  (`compaction_ceilings:`). Windows runner work continues (18 commits: WSL kept between steps
  #94500, firewall/Docker Compose on Windows agent jobs #94543, agent files kept separate from
  trusted runner files #94541).

**Applies here:** the cost rule is the one our `harness-compare.py` cannot express — a model
with a step price should compact below the step; our local `llama-server` has no price step but
does have a **context wall** (`-c 2048` on the phone, 005's 4k default). Recording the threshold
in the session file is the artifact shape our notes lack. **Files:**
`tools/harness-compare.py` (records cost, not context threshold). **Cost:** small.

### 2.6 amd/gaia (34 commits, **v0.28.3-rc12** 2026-12-30T13:03:08Z): scored traces now flag a driver that **skipped, duplicated or reordered turns**; a test's time limit starts when the attempt is running

- **#11821** (`2026-12-29T23:42:38Z`): when a reply looks unrelated to the question, the request
  trace can tell which reported turns match — misleading if the driver reported a different
  scenario, **skipped a turn or returned them out of order**. For completed `PASS`/`FAIL`/`BLOCKED_BY_ARCHITECTURE`
  reports, `model_log.driver` records whether the scenario ID matched, the two turn counts and
  the **first mismatched position**; no driver-supplied label or message text is copied into the
  diagnostic; scores unchanged. (The original Qwen4 replies remain unexplained; compare the new
  fields with `matching_turns` next run.)
- **#11902** (`2026-12-30T00:20:02Z`): a test that gave an attempt 3 seconds total failed on a
  busy Mac runner because the attempt's **processes had not started**; the limit now counts from
  when they are running, and each attempt waits for its own processes (two attempts at once
  could take the other's start).
- **#12137** (`02:09:24Z`): commands that never end — refused at once for a certain list
  (`tail -f`, `journalctl -f`, `Get-Content -Wait`, `watch`, endless `ping`, `--watch` for tsc and
  webpack) and suggested as an ending command (`tail -n 50 app.log`); at the limit, a longer run
  is suggested only when output was counting up (`[12/340]`, `45%`). That is
  `gstack-evals` #475's and 2612.46686's "report only what you know" applied to a CLI.
- **Also:** #12148 decide network paths before lookup; #12023 keep files the user ruled out
  unchanged; #12131 forgotten facts out of past-chat search; #11989 bound connector startup time
  and tool list size.

**Applies here:** #11821 is the trace-side version of our `TIMEOUT:` line; #12137's rule
("suggest longer only if there was a sign it was getting somewhere") is a one-line addition to
any timeout path. **Files:** `iimage/scripts/run-plan.ps1:2354`. **Instrument:**
`harness-compare.py` timed_out lines (`:349/:355/:370`). **Cost:** minutes to write, not run
today.

### 2.7 UKGovernmentBEIS/inspect_ai (21 commits; release **0.3.299** 2026-12-29T21:36:11Z)

- **#7648** (`2026-12-30T14:31:08Z`): every restic pack uploaded to S3 stayed in local staging
  until the sample ended, so **a long sample could fill the host disk**; now packs holding only
  file data are deleted after the manifest is written, packs with trees/metadata kept; if an
  index cannot be read nothing from that batch is deleted; a failed cleanup is logged at debug
  and does not fail the checkpoint.
- **#7671** (`02:41:46Z`): `reasoning_effort="none"` on Ollama stopped turning thinking off in
  0.3.225 (the provider clamps to low/medium/high and drops `none`); with `ollama/qwen3:8b` the
  same question used **330 output tokens through Inspect vs 3 direct**. Now sends
  `{"reasoning":{"effort":"none"}}` again. **#7591** Gemini xhigh clamping; **#6862** opt-in
  Gemini Interactions API support (`-M interactions_api=true`) for server-side stateful chaining,
  background polling, native service tiers and remote MCP.
- **#7707** Azure AD token support; **#7730** batch evals stop when the model name is wrong;
  **#7690** accept scoring reports only when they change a benchmark result.

**Applies here:** #7671 is the same "silent config default" family as 005 (Ollama 4k) — a flag
that is silently clamped and changes token count 110x. **Instrument:** `inspect` is installed in
WSL; not run today. **Files:** none.

### 2.8 Also in the window (short)

- **microsoft/agent-framework** (21 commits): **#10912** propagates **FIDES labels across
  delegated agent runs** and **#10918** preserves compaction input labels (taint labels survive
  handoff and compaction); **#10934** isolates file history in fresh-context loops; **#10948**
  persists caller-scoped A2A sessions; **#10949** surfaces terminal Task status messages;
  **#10969** safe validation diagnostics. Applies: label propagation across delegate + compaction
  is exactly the path 2612.46686 says harnesses lose.
- **NVIDIA/SkillEvaluator, vercel-labs/skills, anthropics/skills, obra/superpowers,
  mattpocock/skills, openai/symphony, huggingface/smol-swarm, huggingface/pi-swarm,
  dsifry/harnesseval**: **zero commits** in the window.
- **kunchenguid/no-mistakes**: 2 commits (#1981 test fixtures keep ambient git identity out;
  #1953 shard Windows CLI tests under the 15-minute limit).
- **cursor/plugins**: 4 commits, one new Gopuff connector/skill (#1617/#1615/#1614/#1613) —
  catalogue churn only.
- **anthropics/claude-code**: 4 commits, all `chore: Update mods/` — no new release (newest
  v2.1.358 is 2026-12-24, already recorded 12-29).
- **langchain-ai/langgraph**: 2 dependency bumps (ty 1.1.0, minimatch).
- **microsoft/agensh**: 1 commit **#71** (`2026-12-30T03:48:59Z`): an edit to an **expired**
  claim should not release the **current worker's** assignment — the board lost claim B on v1.6
  when a replacement corrected a previous worker's claim; regression tests cover continued run
  and replacement worker, fresh snapshots, SQLite reloads. Applies: claim custody again
  (no-mistakes #1783 family); ours is `run-plan.ps1`'s ledger.
- **Agents Watch 12-30** (secondary): in the "Authors' claims / Assessment" format, TeamworkBench
  and the register-control paper above, plus a "Note" section. **ToolSift 12-30** (secondary):
  lead is a malware campaign spreading through fake download sites that now **steals saved
  logins from Claude Code and Cursor** (Palo Alto Unit 42 via CoinDesk, 100+ sites posing as
  download pages for ~40 legitimate tools); UK FCA warns not to share banking passwords with AI
  agents; OpenCode changes what agents can do when shell access is blocked. Not a harness
  measurement; the credential-theft item is the one that touches our stored logins.

---

## 3. Local model and harness-adaptation envelope (Google Photos, this run)

Seven captures kept, all transcribed with [GP] tags and sidecars in `photos-posts/`:

- **[GP] 264** (`rajatpatnaik`, captured 2026-12-24 23:15): **262K KV cache swings 20x** —
  Muse-Glimmer-1.5-30B UD-Q5_K_M **3.6 GB KV / 23.2 GB total** (fits a 24 GB card, index 74.2
  #7); Qwen4-35B-A3B Q8_0 5.7 GB / 44.9 GB; Qwen3.8-27B Q8_0 **18.4 GB KV (20.4x) / 47.6 GB**
  (index 48.3); DeepSeek-V4.1-Flash Q2_K_XL 0.9 GB / 201.3 GB. Source: HF OpenEvals local
  leaderboard (2026-12-24), `llama-fit-params` at 262,144. Reply: macOS defaults to ~75% GPU RAM.
  **Pick a 16 GB local slot by KV size, not parameter count**; same family as 005/088.
- **[GP] 270** (`harness-hub/Qwen4-35B-A3B-opencode-adapted`, captured 2026-12-24 16:01): the
  first **harness-adapted model** in the queue — PEFT/Safetensors adapter on Qwen4-35B-A3B trained
  with TRL `grpo`/`async-grpo` + LoRA, tags **opencode / harness-adapter / harbor /
  reasoning-effort**, apache-2.0, 198 downloads last month. Testable once weights are on disk.
- **[GP] 300** (`flhh` > AI Threads, captured 2026-12-29 19:58): Qwen4-35B-A3B-NVFP4 on
  **Basalt v0.12.0**, RTX 5070 Ti 16 GB, Ryzen 5 5600X, 64 GB RAM, Debian 13 headless:
  **302.6 t/s avg / 496.8 t/s peak**; attached console readout **151.4 tok/s** — header and
  screenshot disagree (as in 232).
- **[GP] 262** (`loyal-6gb`, captured 2026-12-24 23:16): Qwen3.8-27B compressed to a **6.16 GB
  ternary GGUF (-1/0/+1)**, 8.7x vs BF16 (53.8 GB), claimed **96%** of agent-task performance,
  full **262K**, thinking + tools; "first checkpoint, still training".
- **[GP] 255** (captured 2026-12-25 00:38): phone Termux llama-server, gemma-4-26B-A4B-Heretic
  Q2_K `-t 4 -c 1024`: prompt processing **0.23 -> 0.42 tok/s** (16 tokens/38.26 s), KleidiAI
  **no kernel for q2_K**, `-c 1024` still `n_slots=4, kv_unified=true`.
- **[GP] 259** (2026-12-24 23:48): Termux `llama-cpp 1.2.0` aarch64 package note — old/low-end
  **ARMv8.0** devices should pass `-nr`/`--no-repack` (`LLAMA_ARG_REPACK=0`).
- **[GP] 268** (`delost`, Dec 9, captured 2026-12-24 16:03): "Harness, Loops and Graphs: How to
  Build AI Agents That Actually Finish the Job" — hook only (two agents, same model/prompt/docs,
  one ships three invented citations, the other checks unsupported claims and repairs).
- **18 skipped** (254, 256, 257, 258, 260, 261, 263, 265, 266, 267, 269, 271, 272, 273, 274, 275,
  276, 299): 261 is a device "About phone" screen with IMEIs and phone numbers, recorded by
  category and **not transcribed**.

---

## 4. Does it apply to our surfaces, and what would test it

| item | our file it touches | instrument that exists | what it costs |
|---|---|---|---|
| 2612.46686 interrupted tool calls reported as known | `run-plan.ps1:2354` `TIMEOUT:` line | `harness-compare.py` `timed_out` flags (`:349/:355/:370`) | minutes to add "unknown outcome" wording; a fake sleeping tool to score it |
| 2612.45715 hidden tests vs author tests | `run-plan.ps1` suite gate; `tools/harness-compare.py` | the 12 seeded tasks already carry hidden failing tests | design pass, ~2 h |
| 2612.45641 one before/after run | `tools/harness-compare.py` | `--selftest` offline; needs a no-op control arm + per-type cells | ~2 h |
| 2612.45840 claim-vs-state, judge endorsed 111/165 | `tools/check-pushed-claims.py` (already evidence-conditioned) | exists | 0 |
| gstack #6013 glob overlap for two workers | `iimage/scripts/run-plan.ps1`, `tools/manager-loop.ps1` | none — claims are rows, not path patterns | ~1 h for a pair table |
| agent-skills 0.6.22 floor guard focused tests | `tools/protocol-check.ps1`, vendored pin | `tools/check-skills-spec.py` + `tools/fixtures/bad-skills/` | 1-2 h; pin still `1401c8b` |
| compound-engineering #2283 no silent fallback | `omp-config/AGENTS.md`, `config.yml` `fallbackChains` | none | policy edit |
| compound-engineering #2294 Windows PID reuse | `run-plan.ps1` process cleanup | none | ~30 min guard |
| gh-aw #94566 compact below a price/context step | `tools/harness-compare.py` | a cost column, no context-step column | small |
| gaia #11821/#12137 driver turn mismatch; endless commands | `run-plan.ps1:2354` | `harness-compare.py` timeout flags | small |

---

## 5. Ranked shortlist (at most seven)

1. **2612.46686 "Tell Only What You Know"** — 15 harnesses violated the rule in 144/226
   scenarios; the minimal fix (keep started calls; report unknown) cut repeats 203/315 -> 11/314.
   Our `TIMEOUT:` line asserts a cause it does not know. Cheapest real improvement on the board.
   Cost: minutes to change the line, a toy tool call to test.
2. **2612.45715 AgenticOps** — 14 of 14 author-written test passes hid a hidden-test failure; 297
   of 380 changes merged without approval where optional. Our suite gate *is* author-written
   tests. Cost: run the hidden-test arm over the 12 `tasks/` we already have (~2 h, CPU only).
3. **2612.45641 single-run change testing** — 52-73% of no-op changes called a win/loss; per-task-
   type cells caught planted regressions 96-100% vs totals' ~5% false-alarm rate. `harness-compare.py`
   needs a no-op control arm and per-type cells. Cost: ~2 h.
4. **gstack #6013 concurrent-worker overlap** — our claim system is rows, not file patterns; two
   live workers can touch one file. A glob pair table (17 tests in the upstream PR) applied to
   `manager-loop.ps1` / `run-plan.ps1`. Cost: ~1 h.
5. **agent-skills 0.6.22 floor guard** — catches `.only`/`fit` that leave a green run, plus the
   hook caching non-2xx and the a11y audit opening a different file. Our vendored pin is still
   `1401c8b` behind 24 commits in this window alone. Cost: 1-2 h to port the focused-test check.
6. **compound-engineering #2294 + #2283** — Windows PID reuse killed unrelated process trees;
   no-silent-fallback when an assigned model is unavailable. Both are announced-fallback/process
   rules we already record in prose. Cost: ~30 min guard + policy edit.
7. **[GP] 270 harness-adapted Qwen4-35B-A3B (OpenCode / harbor)** + **[GP] 264 KV table** — the
   first harness-adapted local model on the queue, and the KV-at-262K arithmetic that says which
   model can occupy a 16 GB slot. Watch; a local test needs the weights and the lab's memory gate.

---

## 6. Checked and nothing moved

- **vals.ai/benchmarks/swarm_speed**: `dateModified` still **2026-11-23**.
- **tbench.in RelayBench**: `datePublished`/`dateModified` still **2026-12-21**.
- **garrytan/g-harness-evals**: 0 commits in window; newest PR #171 merged **2026-12-29T12:54Z**
  (before window start).
- **NVIDIA/SkillEvaluator, vercel-labs/skills, anthropics/skills, obra/superpowers,
  mattpocock/skills, openai/symphony, huggingface/smol-swarm, huggingface/pi-swarm,
  dsifry/harnesseval**: zero commits.
- **anthropics/claude-code**: 4 `mods/` commits, no release (newest v2.1.358, 2026-12-24).
- **cursor/plugins**: 4 commits, one Gopuff connector.
- **langchain-ai/langgraph**: 2 dependency bumps.
- **arxiv listings**: no 12-30 submission returned at 16:15Z (cs.SE top entry 2612.47034 dated
  2026-12-29).

---

## 7. People read today (two)

- **Simon Willison — read, moved, still no instrument.** In-window entries:
  *"Jarvis"* (**2026-12-30T01:28:11Z**, a note, 30th December 2026): *"Using OpenAI's Skydive to
  voice control Bambu Studio on my Mac, describing a simple 3D object out loud which it then
  models and sends to the printer, is the most Tony Stark Jarvis experience I've ever had."*
  Also *"Quoting Helen Toner"* (12:44:22Z) and *"Quoting Amos Wenger"* (01:19:23Z) — quotes; and
  *"Datasette video advent calendar retrospective"* (2026-12-29T20:24:35Z). No test, gold case,
  control or measured comparison among them; row answered **no instrument** for the fifteenth
  scan running. The one harness-shaped detail is that a **voice-to-CAD-to-printer** pipeline is
  now a single sentence of a note — i.e. the tool boundary moved, not the harness. Applies here:
  nothing; `08`'s Codemode reading stands.
- **Gergely Orosz — read, moved in window (the episode posted 16:11:37Z, four minutes before the
  window's end), no harness claim.** *"Creating your own luck in the tech industry with swyx"*
  (**Dec 30, 2026**, 1 h 32 min, co-published with Latent.Space; Orosz's own note: "I had planned
  to log off for the year, but then remembered there is still one episode ... on the elusive
  topic of luck"): swyx on learning in public, joining software engineering at 30, betting early
  on AI engineering, and passing up opportunities at Anthropic and Vercel. No dollar-per-outcome
  figure, no harness measurement; the row's question (*what are teams actually paying for in
  harness terms*) is answered **no new claim**. Sponsors named in the free part (turbopuffer at
  Anthropic/NYT/Harvey/Cognition; Antithesis; Entire) are the only company names beside it.

---

## 8. Queue updates

`SOURCES.md` gains the 2026-12-30 scan-log block and rows for: arXiv 2612.46686 interrupted tool
calls, 2612.45715 AgenticOps, 2612.45641 single-run change testing, 2612.45840 Claim vs State,
2612.45869 TeamworkBench, 2612.46079 DClar-Bench, 2612.45894 CarryBench, 2612.46545 ExecSafe,
2612.46899 SESA, 2612.46785 REDKNOT-MLA, 2612.45866 MISROUTE, 2612.46990 Hidden in the Picture,
2612.47083 evaluation awareness register controls, the colleague's-note evidence-checking result;
gstack v1.116.2.0 + 21 commits (#6020 four-reader /review, #6022 README no-benefit, #6007
`--hunt`, #6019/#6006/#6008/#6015/#6011/#6012/#6013); gstack-evals #688/#687/#686/#685; OpenAI
Agents SDK (#7133/#3253 effective arguments, #7130/#3247, #7116/#7125/#3237, #7120); addyosmani
0.6.22 (24 commits); compound-engineering (#2294/#2293/#2292/#2291/#2290/#2289/#2288/#2287/#2284/
#2283); gh-aw #94566 + 8 commits; amd/gaia rc12 + 34 commits (#12172/#12165/#12148/#12137/
#12131/#12023/#11821/#11902/#11989/#12101/#12107); inspect_ai 0.3.299 + 21 commits
(#7648/#7671/#7591/#6862/#7707/#7730/#7690); agent-framework (#10969/#10949/#10948/#10952/#10951/
#10938/#10956/#10912/#10918); agensh #71; SKILLEVALUATOR/others zero; OpenAgentSwarms recount
12-30; Agents Watch 12-30; ToolSift 12-30; Google Photos Pull 6 (2 items, 299-300) + triage
254-276, 299-300. `PEOPLE.md` records Simon Willison (nothing in window, moved) and Gergely
Orosz (swyx episode, no harness claim) in Movement marks. `README.md`'s report list gains the
2026-12-30 row. `photos-posts/` gains sidecars `255.md`, `259.md`, `262.md`, `264.md`, `268.md`,
`270.md`, `300.md`, skipped rows for 254/256/257/258/260/261/263/265/266/267/269/271/272/273/274/
275/276/299, `TLDR.md` and `README.md` totals (300 pulled; 278 of 300 triaged: 76 sidecars + 202
skipped; 22 remain), and `raw/299.jpg`-`raw/300.jpg` + `raw/manifest.json` +
`raw/manifest-part8.json`.

**Measured here this scan** (read-only): `tools/protocol-check.ps1` now prints `protocol: all
checks passed` — **0 failures** (was 3 on 12-29): notes 129/129 with headings, `notes/INDEX.md`
lists every note (130 files in `notes/`), spec check **61 checked, 18 errors all accepted**, 3
warnings, known-bad fixture rejected, dashboard timestamp present. **`omp --version` 19.9.0**
(was 19.8.16). `AGENTS.md` **607 lines**, **5** `skill://` handles (was 2 on 11-18); **no**
`~/.omp/agent/hooks` directory. `run-plan.ps1` `TIMEOUT:` line still at `:2354`;
`harness-compare.py` `passed = acc_rc == 0` still at `:2592`. Photo queue
`raw/manifest.json` 300 entries, 300 raw jpgs.

Rule 4 keeps this commit to: `HARNESS-NEWS-2026-12-30.md`, `SOURCES.md`, `PEOPLE.md`,
`README.md`, and `photos-posts/` (sidecars `255`, `259`, `262`, `264`, `268`, `270`, `300`,
`SKIPPED.md`, `TLDR.md`, `README.md`, `raw/299.jpg`-`raw/300.jpg`, `raw/manifest.json`,
`raw/manifest-part8.json`, and the carried `242`-`253` triage: sidecars `243`, `245`, `248`,
`252`, `253`).
