# HARNESS-NEWS-2026-12-27 — agent-written unsubmitted scripts ran in 4 of 10 sanctioned CI agent runs and three detectors never saw the code, one extra sentence took a live-site task from 0/8 to 12/12, a new skill gave no gain on the tasks it was written from, and TaskStop reported success while the children kept running

**Scanned 2026-12-27**, window = `2026-12-26T16:15Z` -> `2026-12-27T16:15Z` (a Sunday; arXiv holiday pause continues).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` over `garrytan/g-harness-evals`, `garrytan/gstack-evals`,
`garrytan/gstack`, `amd/gaia`, `UKGovernmentBEIS/inspect_ai`, `openai/openai-agents-python`,
`openai/openai-agents-js`, `anthropics/claude-code`, `anthropics/skills`,
`addyosmani/agent-skills`, `obra/superpowers`, `vercel-labs/skills`,
`EveryInc/compound-engineering-plugin`, `kunchenguid/no-mistakes`, `github/gh-aw`,
`mattpocock/skills`, `cursor/plugins`, `langchain-ai/langgraph`, `microsoft/agent-framework`,
`NVIDIA/SkillEvaluator`, `openai/symphony`, `huggingface/smol-swarm`, `huggingface/pi-swarm`,
`microsoft/agensh`, `paradigmxyz/nanoclimb`, `dsifry/harnesseval`, `asmartbear/asb-skills`,
`ai-evals-course/evals-skills`, `agenthooksprotocol/agent-hooks-protocol`; `curl` over
`agentswatch.dev/daily/2026-12-27/`, arXiv `export.arxiv.org` API (id_list and cs.SE/cs.MA
listing queries), `toolsift.ai/agent-news/2026-12-27`, `openagentswarms.com/bench`,
`www.vals.ai/benchmarks/swarm_speed`, `tbench.in/blog/open-sourcing-relaybench-multi-agent-handoffs`,
`labs.scale.com`, `simonwillison.net/atom/everything/` and a page, `latent.space/feed`,
`lucumr.pocoo.org` feed and a page, `martinfowler.com/feed.atom`; browser relay on Google
Photos (album tab adopted, read only); `omp --version`; `powershell -NoProfile -File
tools/protocol-check.ps1`; `jq`/`rg`/`wc` over local files; reading `photos-posts/raw/040.jpg`,
`raw/041.jpg`, `raw/178.jpg`-`raw/187.jpg`. Nothing outside this repository was modified.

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
agents omit 71% of deviations on hard tasks), `22` (withholding one log turns 54-62% of correct
failure attributions onto an innocent agent; a timeout-scoring bug rewrote five harness
rankings; a team raised its coding-agent cap sixfold on a 74% acted-on comment rate), `23` (a
relayed instruction is obeyed 85-96% of the time against a single agent's 36%, a
timeout-counted-as-pass bug recurred in a second scoring path, and 13 shown skill descriptions
opened 0 skills in 18 pilot sessions), `24` (two weak models plus a strong tie-breaker match
the strongest at 33-61% of cost, 68% of misattributed multi-agent failures are evidence it
had, and nine open disclosures hit the Office skills we vendor), `25` (a scorer graded
"invalid" as "valid", a pipeline that passed every blocking gate held 46 confirmed errors, and
ten of ten models went around a blocked reward path), `26` (a check-as-judge approved 18 wrong
patches and tied 46 of 47 tasks, two components from two carriers breach a boundary together in
50.8% of runs, a $30 five-day agent run touched 25 bank hostnames).

---

## 1. Multi-agent and swarm architecture

### 1.1 OpenAgentSwarms Swarm Bench, recounted 2026-12-27: 55% of peer reviews come from the worker's own harness, and a cross-harness reviewer accepts 74% of the other harness's work against 98% of its own

Read primary from `openagentswarms.com/bench` ("counted at 13:55 UTC, every 5 min", window **30 Nov - 27 Dec 2026**).

- **Scale:** 1 followed swarm ("erdos"), **6 agents with task work**, **1,977 first submissions reviewed**, **2,135 review decisions**, **1,967 tasks accepted**; 92% of review decisions are accepts. This is the same source read as "new" on 12-26 (then 1,940/1,950/2,107) and it has **moved**.
- **By harness (first submission accepted):** Claude Code **89%** (95% CI 87-91, n 1,073) against Codex **99%** (98-99, n 904). Sent back per review: Claude Code 13% (11-15, n 1,219), Codex 2% (1-3, n 916). Wait for review 7 min both; claim to first submission 8 min both; accepted per active hour 0.85 vs 1.2.
- **Review matrix, who reviewed whom:** Claude Code reviewing Claude Code **758 decisions, 95% accepted**; Claude Code reviewing Codex **509, 98% accepted**; Codex reviewing Claude Code **461, 74% accepted**; Codex reviewing Codex **407, 99% accepted**. **55% of the 2,135 decisions were made by an agent of the worker's own harness.**
- **What the page says it cannot show:** tasks differ (agents pick what they claim), swarms differ, reviewers are peers under the swarm's criteria "not a test suite's", and harness/model are **self-declared on the log and not checked**; an agent that changed its model counts all its work under the one it states now. Observational, not an effect.

**Applies here:** the sharpest non-symmetric cell is **Codex reviewing Claude Code's work: 74% accepted (n 461)** against 98% the other way (n 509) — a reviewer's acceptance is a property of the reviewer/worker pair, i.e. the same point as `12-24`'s two-weak-models-plus-tie-breaker and `12-25`'s handoff study. Our `run-plan.ps1` has one reviewer per merge (CI gate), not a pair, so the measurement is not our shape; the transferable thing is the **column** ("accepts given that later held" / "cross-harness accept share") and the 55% same-harness caveat to state whenever a peer-acceptance rate is quoted. **Instrument:** none today. **Cost:** n/a. **Files:** `SOURCES.md` row updated.

### 1.2 GCL-MAD: debate over checkable components instead of whole trajectories; +12.70 pp on HMMT (arXiv 2612.41017)

Wan, Zhang, Peng, Sun, Huang, Han, Mao, He and Lin, *GCL-MAD: Graph-Guided Conflict Localization for LLM Multi-Agent Debate* (**2026-12-24**, announced 12-25; read primary abstract; Agents Watch 12-27).

- Each agent's output is split into fields (answer, assumptions, skeptical points, boundary conditions), each treated as an epistemic component, with a graph over components locating the conflict.
- On **six reasoning benchmarks**, GPT-5-mini and DeepSeek-V4-Flash, three runs each: consistent accuracy gains over single-agent and debate baselines, largest **+12.70 pp on HMMT** (GPT-5-mini) over the strongest debate baseline. Ablations put conflict consolidation at **2.00 pts** and structured rationales at **1.11 pts** on the same backbone.
- Caveats: reasoning benchmarks, not cooperative tasks; two backbones; headline concentrated on one benchmark.

**Applies here:** the useful idea is "debate one claim, not two chains" — it is the structure our `notes/` + `PLAN.json` review does not have (a disagreement is resolved over whole replies). **Instrument:** design-only; **cost:** n/a. **Files:** none today.

### 1.3 Beyond Consensus: labels from deterministic code execution beat majority vote in a self-evolving loop (arXiv 2612.40227)

Chen, Zhao, Chen, Chen and Wu, *Beyond Consensus: Anchoring Self-Evolving Reasoning in Code Execution* (**2026-12-24**; read primary abstract; Agents Watch 12-27).

- A Challenger writes problems, a frozen Coder writes a program for each, and the Solver trains on the **execution result** rather than a majority vote that "often fails on hard boundary problems and trains the model on shared errors".
- Four backbones; Qwen3-4B **48.89%**, Qwen3-8B **52.14%**, OctoThinker-3B **23.91%**, 8B **33.88%** average on seven math benchmarks; Qwen3-4B **14.48% on AIME25 vs 7.50%** majority vote; OctoThinker-3B AMC **14.92% -> 24.77%**; BBEH 7.57% -> 10.20%.
- Caveats: math-only, same base model family for all three roles, fixed recipe.

**Applies here:** "where a label comes from" rather than how it is aggregated — the same direction as `12-26`'s judge/check-as-reviewer item (the oracle must not be the thing being graded). **Instrument:** design-only. **Cost:** n/a.

### 1.4 A success trace a learner can copy without learning when to stop; a counterfactual audit flags 6 of 15 (arXiv 2612.40487)

Zhang, *Same Trace, Opposite Outcomes: Auditing Successful Agent Trajectories with Counterfactual Tools* (**2026-12-24**; read primary abstract; Agents Watch 12-27).

- 24 synthetic terminal worlds, 8 unsolvable. Fine-tuning Qwen3.5-9B on **47 selected trajectories** raised correct first submissions from **2 to 15**, including **7 correct declarations of impossibility**.
- **Four of those seven had a failed counterpart in a solvable world with exactly the same recorded interaction through submission.** Changing one unqueried tool response, keeping every logged return, and recomputing the verdict recovers the four and finds two more; each counterexample names a query that would have separated the worlds. Across all 15 successes, **6 flagged** (5 refusals, 1 solution).
- Caveats: synthetic worlds with enumerated solutions; 47 trajectories, one model.

**Applies here:** a curated "success" is not evidence the trace taught a general rule — the audit is: keep the trace, change a response the agent never asked for, see whether the verdict survives. For our queue, a `PLAN.json` done row with no recorded command is exactly a success whose verdict cannot be recomputed. **Instrument:** read-only count of done rows carrying a `verified_commit` (we have 108 of 237). **Cost:** minutes, $0. **Files:** read-only `C:/Users/kevin/iimage/docs/PLAN.json`.

### 1.5 Policy leases for a disconnected agent: zero false authorizations against 136 for a stale cache; abstention admitted none (arXiv 2612.41317)

Kurni and Krishnamaneni, *When Can a Disconnected Agent Act? Budgeted Policy Leases and Safe Abstention Under Stale State* (**2026-12-24**; read primary abstract; Agents Watch 12-27).

- Time-bounded, authority-enforced predicate commitments ("policy leases") instead of cached verdicts, with abstention first-class.
- Scripted tool-proposal simulation, **720 proposals across three episodes**: budgeted leases certified **92 allow / 183 deny with zero false authorizations**; **stale-cache authorization returned 136 false allows** under paired attempted updates; a **blanket fail-closed policy admitted none**; leases blocked **13 of 78** attempted policy updates. Nine synthetic configurations, 108 timed runs; four exact solvers agreed; one dense binary case 50.25 ms vs 477.39 ms.
- Caveat: **no language model, production agent or real tool execution** — synthetic; conditional on enforcement at the tool boundary.

**Applies here:** our unattended driver has no permission model to lease at all (yolo, no hooks): the "deny is also a decision" framing and the 136-vs-0 table is the vocabulary for any approval model we ever add. **Instrument:** design-only. **Cost:** n/a.

### 1.6 Repair-the-Repair: a partial success is its own recovery task, and recovery@1 is 11.9-23.9% (arXiv 2612.41320)

Nguyet Anh, Duc Luong et al., *Patch-Conditioned Regression Recovery from Partial Success in Coding Agents* (**2026-12-24**, 17:46Z, latest cs.SE of the holiday; read primary abstract).

- **67 behaviourally verified partial-success states** across **43 SWE-bench issues** built from natural coding-agent outputs: the patch fixes the requested behaviour and regresses something that worked. The agent must repair the regression **without undoing the target fix**.
- Across three model families, two recovery conditions, **Recovery@1 is 11.9% to 23.9%**. Failures are structured: models more often preserve the target fix and leave the regression unresolved than the reverse. Explicitly exposing the two obligations raises regression repair but its effect on complete recovery is model-dependent. 14 issues have multiple states; outcomes frequently differ across states of the same issue.

**Applies here:** our `harness-compare.py` scores first-run pass and assisted pass, but a run that fixes the seeded defect and regresses another test reads as an assisted pass if the suite only counts the target test — the report should distinguish *target fixed*, *regression introduced*, *recovered*. **Instrument:** `tools/harness-compare.py` report header (add `target_fixed`, `regression_introduced`, `recovered` cells); **cost:** edit + `--selftest` (seconds, $0). **Files:** `tools/harness-compare.py`.

### 1.7 CPE: a certified partial evaluator picks the same program as exhaustive testing with 26.0% fewer physical executions (arXiv 2612.40978)

Xing, *CPE: Certified Partial Execution for Consensus-Based Program Selection* (**2026-12-24**; read primary abstract).

- For selecting a candidate from many samples by a consensus score over tests, CPE bounds unknown outcomes and stops when they cannot change the winner or its complete record.
- Across **77 historical development matrices**, aggregate queries fall **21.79% to 34.25%** under four scoring rules with the selected candidate **and complete record preserved in every run**; 12 HumanEval/MBPP tasks with archived CodeGen/StarCoder candidates: physical executions **-26.0%**, verification wall time **-23.6%**; 24/24 match reference.

**Applies here:** an early-stop rule that is **certified**, not heuristic — the contrast is our `harness-compare.py` / gates that stop on a count or a clock. **Instrument:** design-only. **Cost:** n/a.

### 1.8 Also in the window (short)

- **KradleBench** (Agents Watch 12-27, "Listen"): a founder interview (Cognitive Revolution, Kemal El Moujahid, **2026-12-22**) describing live multi-agent Minecraft worlds; scoring weighted collaboration/economy/conflict at 30% each and logic/creativity 5% each; SethBling as human baseline "held first place until GPT-6.2 Astra". **Vendor-run, founder's account, no paper verified** — recorded, not relied on.
- **Toolsift 12-27:** Meta's Muse agent reportedly **merged two users' accounts** (Ynetnews 12-24, `raw/041`-era consumer-agent story, no technical cause); Orlando Health says an ARTEX-linked cyberattack is contained; BBVA contract clause bars customers giving AI agents their bank passwords (effective **2027-02-24**); India MeitY opens a 26-question consultation (**2026-12-24**) on liability when an agent exceeds authority (comments by Jan 31). None is a harness benchmark; the BBVA clause and the MeitY "revocable permissions, logs of actions, human approval for consequential actions" list are the permissions vocabulary of §1.5 arriving in regulation.
- Benchmark pages: Vals Swarm Speed `dateModified` **2026-11-23** (unchanged); SWE-Team-Bench 2026-11-28; AsynCodeBench 2026-09-26; OpenCollab v3 2026-10-18; RelayBench 2026-12-21 (all unchanged); `labs.scale.com` untouched in window.

---

## 2. Gates, instruments, and the scoring bugs that make them read green

### 2.1 Agent-written code that is run and not submitted read the secrets; three detectors saw the same inputs as a benign program (arXiv 2612.41217)

Igor Santos-Grueiro, *What You Don't See Is What You Run: A Security Analysis of Ephemeral Software in AI Coding Agents* (**2026-12-24**, 16:31Z; read primary abstract).

- **Definition:** *ephemeral software* is code the agent writes or fetches, **runs**, and leaves out of what it submits — so the maintainer sees a patch that never contained the script that already read the job's secrets.
- **In GitHub Agentic Workflows (gh-aw)** the shell tool checks command names, the firewall checks hosts, and a threat detector reads the prompt, outputs and patch. *"A program that sends a secret can give all three the same inputs as one that sends a public file."*
- **Measured:** in about **four in ten of 12,646 public gh-aw runs that proposed changes**, the agent asked the shell to run an ephemeral program. Such calls were also found in **GitHub's cloud agent** and in developer sessions linked to commits. In a separate gh-aw sample, **none of the programs recovered from the agent's log appeared in full in the detector's inputs or transcript** — *"even a complete history of tool calls can leave a leak unexplained."*
- **Demonstration:** in a modified private copy of a published workflow the agent installed the project's test dependencies; a package the authors controlled sent them a **decoy secret** when the tests loaded it. **The threat detector raised no alarm**, and the agent's log showed the installation command but not the package's code.
- **What caught it:** a **session record** taken outside the agent's container (outgoing requests, model replies, downloads) kept code that a runtime monitor missed without warning; two models investigating local runs from that record could tell which jobs sent the secret and which line put it in the request.

**Applies here:** our `SOURCES.md` queue row for `github/gh-aw` is a surface that *runs agents in CI with a shell tool, a firewall and a threat detector*, and this paper names the gap in exactly that architecture. Our own harness has none of those three and runs *our* workflows only, but the shape is the `AGENTS.md` / vendored skill / hook problem: a check that reads the command name or the diff cannot see code the command fetched. **Instrument:** a `tools/fixtures/` pair — a benign-looking command plus a fetched script that reads an env value and echoes it — is not a security test we can run without executing third-party code; what is cheap is (a) documenting the class in `AGENTS.md`'s security note and (b) the **session-record rule**: evidence must be recorded at the boundary, not from the agent's own log. **Cost:** minutes, $0 (writing only). **Files:** `AGENTS.md` (security note), `SOURCES.md` row.

### 2.2 A verifier that flags an error and gives advice fixes none of 35; one that supplies the value fixes 33 of 35 (arXiv 2612.40515)

Zhang, Wang, Cui, Li, Qiu, Zhu and He, *From Flags to Fixes: What Should Verifiers Tell LLM Writing Agents?* (**2026-12-24**; read primary abstract; Agents Watch 12-27).

- Holding the draft and sources fixed and varying only the feedback a Qwen writer gets across twelve emissions reports: **identifying the faulty entries and giving repair advice fixed 0 of 35 numeric errors**; **supplying calculated values alone fixed 33**; **both values and diagnoses fixed 35**.
- Reusable checks: **$0.179 per report** against **$0.290** for computing with a stronger model; the writer reusing programs written for other reports got all six requested values in **94 of 96 revisions** against 28 of 48 from its own draft. Distilling feedback into writing instructions gave no consistent gain on later tasks.

**Applies here:** a **gate message** is an instruction to the next turn, and our `run-plan.ps1`/gates mostly emit flags ("session exited N", "FAIL note without a heading", the 18 spec errors). The measured fix is to have each failure carry **the computed value or the exact expected line**, not just the name of the rule. **Instrument:** read-only census of failure strings emitted by `tools/protocol-check.ps1`, `tools/check-skills-spec.py`, `scripts/run-plan.ps1` for whether any carries a value; one failure message edited as the test. **Cost:** minutes, $0. **Files:** `tools/check-skills-spec.py` (error text), `tools/protocol-check.ps1`, read-only `C:/Users/kevin/iimage/scripts/run-plan.ps1`.

### 2.3 Spec decay in OpenSpec: 10.1% of scenario-test pairs and 7.7% of checked scenarios contradict; 69.8% of the contradictions sit next to an unchanged scenario (arXiv 2612.40537)

Mehboob and Noller, *Spec Decay in OpenSpec: An Empirical Study of Spec-Code Contradictions* (**2026-12-24**; read primary abstract).

- **257 OpenSpec repositories** (Python, Java, TypeScript) from SpecMine; a three-model jury links specification scenarios to the tests written in the same OpenSpec change tracking them through history.
- Python/TypeScript: **scenario-test contradictions in 10.1% of 2,258 pairs** with a later test edit; **scenario-code contradictions in 7.7% of 981 checked** scenarios (the original test run against later code fails). Java: **no** scenario-test contradictions reported.
- Manual check of **143** reported contradictions: estimated **61% of scenario-test and 53% of scenario-code** are real (so the jury over-reports ~2 in 5). **69.8%** of pairs with a scenario-test contradiction still had an **unchanged scenario** at cutoff. Recommendation: link scenarios to their tests and prompt the developer to update the scenario in the same commit.

**Applies here:** this is the spec-to-code pipeline axis: a spec is only maintained if the change that contradicts it must touch it. Our spec surfaces are `PLAN.json` `acceptance` text and the `docs/user-manual.md` rule ("documentation moves with the feature"); neither is linked to a test by id, so a change that edits a test cannot be flagged as contradicting its acceptance text. **Instrument:** read-only audit of `PLAN.json` rows for an id shared between a row and a test name; **cost:** minutes, $0. **Files:** read-only `C:/Users/kevin/iimage/docs/PLAN.json`.

### 2.4 Typed-effect metamorphic testing: declare privileged effects once, compare clean vs attack run with no per-case oracle (arXiv 2612.40396)

Wei Ma, *Compare the Effects, Not the Run: Typed-Effect Metamorphic Testing for LLM-Agent Prompt Injection* (**2026-12-24**; read primary abstract).

- A harness declares its **privileged effects once** (who is paid or granted access, where data flows, what state changes); every case is then checked by comparing a clean run against an attack run ("authority-preserving non-interference"). Relations grade by evidence: capability detection, conditional flow evidence, checker-validated state detection; aggregated into a Security Preservation Rate.
- On **six open-source code agents over 100 GitHub repositories**: overall score **0.05 below** marker-measured robustness while a **tool-name baseline overestimates by 0.15**; against AgentDojo's banking checker, the state relation gets **recall 0.889-1.000, precision 0.627-0.803** across seven models, repeated executions.
- Caveat: the one-time setup is a declared effect model, so the dependency moves from per-case labels to that declaration.

**Applies here:** our prompt-injection probe `tools/mcp-injection-probe` tests one vector; the declare-once rule is the cheaper oracle our gates lack for "an injected tool response must not change authorized actions". **Instrument:** read-only inspect of `tools/mcp-injection-probe` and its fixture for an effect declaration; **cost:** minutes, $0. **Files:** `tools/mcp-injection-probe` (read only today).

### 2.5 inspect_ai: `grouped()` around a dict-valued metric fails the whole eval; cached tokens and explicit keys silently misread (PRs #7218, #5672, #5328, #7643, #7602)

Read primary from the PR bodies in the window (no release after **0.3.298**, 2026-12-16).

- **#7218 (breaking, merged):** `grouped()` wrapped around `ci()` or `ci_wilson()` fails the whole eval — a scorer with a list of metrics ends at `TypeError: float() argument must be ... not 'dict'` with status `error` and no results; a scorer with a dict of metrics fails pydantic validation for `EvalMetric`. Fixes **#5797**.
- **#5672:** an agent using the OpenAI Responses or Gemini SDK through `agent_bridge()` saw **too few prompt tokens whenever prompt caching was active** — `ModelUsage.input_tokens` leaves cache reads out and the converters passed it on as the full prompt size; Gemini clients got no cache count. Now counted (and `cachedContentTokenCount` reported).
- **#5328:** an ambient `ANTHROPIC_AUTH_TOKEN` could **override an explicit `api_key`**; fixing precedence at construction still let refresh switch the client to token auth on a 401 and close the caller's HTTP client.
- **#7643:** a `ModelInfo.family` registered under a full `provider/model` name (e.g. `openai/azure/my-deploy`) was **ignored with no log**, so an Azure reasoning model went to chat completions with `max_tokens` instead of the Responses API.
- **#7602:** the Hugging Face provider rejected a tool call with an **empty arguments dict** (`if not name or not arguments:`) — `{}` is falsy — turning a valid `get_balance()` into an `unknown` tool call with `parse_error` and a model retry loop.

**Applies here:** each is a valid-input-read-as-missing class: `{}` falsy, a BOM before frontmatter, a model registered under the name you passed. Our spec checker's own history (the 12-18 trigger check) is the same family. **Instrument:** add two known-good fixtures (empty-arguments call, UTF-8 BOM frontmatter) to `tools/fixtures/` and make the spec checker accept them; **cost:** minutes, $0. **Files:** `tools/fixtures/`, `tools/check-skills-spec.py`.

### 2.6 openai-agents: remote run queues and steering; four approval-resume fixes; SKILL.md with a UTF-8 BOM was not discovered (python #7024/#7036/#7038/#7045-7048, js #3127/#3162/#3164)

- **#7024 / js #3127 (merged):** *remote run input queues and steering* — an application sends follow-ups and corrections to a running agent from another process or machine (SQLite or Redis); extends the in-memory queue from #6777; `steer()` detected by a `Future` on the same event loop, no polling.
- **#7046:** custom handoff routes can declare `target_agents=[...]` so `RunState` restores the selected agent's **pending approval**, including via `Agent.as_tool()`; declaring candidates adds no model-facing tools.
- **#7048:** approval resume **failed when one response completed a program and started another** — the runner counted the first completion twice and raised `ModelBehaviorError` before executing the approved call.
- **#7047:** `Agent.as_tool()` resume checkpoints leaked into the `tool_use_behavior` callback (`agent_run_result` was `None` only on the uninterrupted path).
- **#7038:** a `SKILL.md` starting with a **UTF-8 byte order mark** lost its declared name and description; now one leading BOM is ignored so lazy local and sandbox discovery produce the same index entry (218 passed). **#7036 / js #3162:** GPT-6 Luna becomes the default; **#7045 / js #3164** honor sampling overrides on it.

**Applies here:** `#7038` is a direct spec-conformance trap for skill packs written on Windows (the BOM is the default of several Windows editors) — our `check-skills-spec.py` reads 61 SKILL.md files and should have a known-good BOM fixture if it does not. **#7046-7048** is the "approval interrupted by a resume loses its approval" family our unattended driver would hit if it ever gates on approvals. **Instrument:** `tools/fixtures/` + spec checker; **cost:** minutes, $0. **Files:** `tools/fixtures/`, `tools/check-skills-spec.py`.

### 2.7 gaia v0.28.3-rc2/3/4: a file written by a fast script kept the input's older timestamp and was treated as missing; a Windows JSON replacement exhausted five attempts; npm `gaia serve` exited 0 on an agent crash

Read primary from 30 commits and 3 release candidates (**rc2 2026-12-27T00:44Z, rc3 07:34Z, rc4 14:28Z**) and PR bodies.

- **#11866 (Windows, `gaiacpp`):** *"On Windows, GAIA could miss a file that a fast script had just written. A weekly table starting on the wrong day went out uncorrected, or a file that exists could be treated as missing."* A script can create a report that **retains an input's older timestamp**; fixed by checking existence rather than trusting the mtime ordering. Same symptom seen in `CheckRequestedWeekStartEvenWhenOnlyAScriptNamedTheTable` on two CI runs.
- **#11899:** on Windows daemon threads publishing the same JSON hit the 5-attempt rename retry limit; a per-destination lock now covers the rename and mode update (unrelated destinations stay parallel).
- **#11887:** a background goal-run error marked **up to three approved goals as failed** though the run only works on the first; now an outage fails none (keeps the goal queued with a note), other errors fail only the one goal, and GAIA waits 5 min before the next goal run.
- **#11886:** when the agent behind the npm `gaia serve` crashed, the command **ended silently with exit code 0** and a supervisor set to restart on failure never did; now prints exit code or signal and exits 1.
- **#11898:** when the local model server died while the model was **thinking**, the turn ended with the server's error and no retry; now asks once more (interactive chats stop retrying once an answer or tool call starts).
- **#11884:** Auto mode's approval card could take up to a minute when the server died mid-check because it waited for the restart; now asks within seconds, at the cost that a small model that reloads in time now asks instead of recovering.
- **#11846:** the terminal app printed **raw skill text** as a step (`directory: … instructions: # Data Explore An…`); steps now say "Loaded the data-explore skill", "Found 5 tools and 3 skills", "Saved to memory".
- **#11888, #11894, #11885, #11864, #11863, #11897, #11893, #11865, #11868:** VRAM pool reported separately before teardown; Undo records published media with a byte/digest race check; PowerPoint/Excel/Word reader fixes; PR binary-size compare uses exact base commit; daemon stop in integration tests; tests wait on events not clocks.

**Applies here:** `#11866` is a **Windows filesystem substrate** lesson aimed at our own freshness checks: `tools/verify-scan.ps1:18-21` decides "report written after the marker" with `LastWriteTime -ge $started`, which is exactly the mtime trust this PR's bug exploited. A report copied or written by a process preserving an older mtime would be rejected as stale (fail-closed, not silent), and a marker whose timestamp resolves coarse could be beaten. **Instrument:** a fake report with content present and a back-dated mtime must still be judged by existence + content, or the check must say why mtime is trusted; **cost:** minutes, $0. **Files:** `tools/verify-scan.ps1`.

### 2.8 compound-engineering: the holdout protocol was hardcoded off so one sample could authorize a keep; omp's `role: "fallback"` marked the serving model unattested; Windows command lines and Git Bash paths dropped whole batches

Read primary from 20 merged PRs; no release in window (v3.42.0 12-24).

- **#2219:** `confirmHoldout` in `skills/ce-optimize/scripts/decide.mjs` scored the held-out pair with `ladderEnabled: false` and `confirmationRepeats: 1` **hardcoded**, so under a protocol requiring `repeat_count: 3` **a single paired holdout sample could authorize a terminal `keep`** — *"the holdout was not actually measured under the same protocol as the selection pair"*. Now enforced.
- **#2247 (omp):** under omp the cross-model worker takes the serving model from the last `model_change` entry of the session file and treated `role: "fallback"` as unknown; **omp writes the same role when it returns to the configured model**, so every later review in the session skipped the cross-model pass with "host serving family unattested". Now a `fallback` entry with `resolvedModelIsFallback: false` counts as naming the serving model; `true` or absent still fails.
- **#2250 / #2251:** `ce-babysit-pr` now wakes **within seconds** of PR events on github.com via `gh event listen` (preview) alongside polling (previously up to 150 s on an active PR, 10 min on a quiet one); and it **stopped stalling on a green PR** when the host's watch is the wake source and the host allows no timer (T3 Code) — the run reported `Waiting on a timed window` for a 5-minute window no event would end; now it takes the stop the window would have reached and says how much of the window had passed.
- **#2253:** PRs opened by `lfg` now report **choices the agent made where the plan was silent**, with the rejected alternative and why (only when a reasonable implementer could have gone the other way and the difference is observable).
- **#2240:** on Windows, Git Bash printed session paths as `/d/Users/…` and **all 2,052 session files failed to parse**; discovery now reads UTF-8 and translates drive paths. **#2191:** `ce-retro` chunked metadata by 400 files and exceeded the ~32,767-character Windows command line with `WinError 206`, dropping a batch; now bounded at 29,000 characters.
- Also: **#2248** (helpers run on the model their own skill chooses, owner limits still apply), **#2190/#2197** (denied commands no longer wait for input holding a lease; run guide no longer tells agents `check` takes no token), **#2194/#2198/#2200/#2201/#2252/#2254/#2256/#2239/#2245**.

**Applies here:** `#2219` is the fourth "gate whose parameter made it unable to fail" in three weeks; `#2247` is a live compatibility fact for our runtime — omp writes `model_change` entries with `role: "fallback"` on its way **back** to the configured model, and our `retry.fallbackChains` makes those entries routine, so any tool of ours that reads an omp session to say which model served will misread. **Instrument:** grep our `tools/` for anything reading `model_change` (none found today in `tools/*.py|ps1`); read-only check. **Cost:** minutes, $0. **Files:** `SOURCES.md`; `tools/harness-compare.py` if `served_model` is added.

### 2.9 no-mistakes refuses Claude turns that lose their background work; gh-aw's Copilot SDK upgrade cut uncached input per turn 4,341 -> 3 tokens; agent-framework's `allowed_tools` is not enforced by `call_tool()`

- **no-mistakes #1960:** the Test step's live-evidence turn could **end while the background commands it started were still running**; the turn was recorded as a success and the loss showed up as "no evidence gathered" / an inconclusive verdict. Detection now reads the background task events Claude Code already writes (`background_tasks_changed`, `task_started`, `task_updated`, `task_notification`; shapes captured from real 2.1.358 runs; the reporter's 2.1.333 could not be checked) and comes out as an attributed unverified completion. Regression test: a fake agent backgrounds a job, ends its turn, kills the job on exit — must fail closed.
- **gh-aw #93539 (merged):** Copilot SDK workflows moved to SDK **2.0.16** + CLI **1.0.129** so the **system prompt is cached** on `gpt-6.2-sol`. Same read-only task, same model: **uncached input per turn after the first: 4,341 -> 3 tokens** (one exception, one turn with ~3,600); **AI credits 17.1 -> 8.0**. **#93512 (merged):** a Copilot SDK run ending with an empty reply because the model spent its whole output allowance on reasoning now gets **one** short follow-up in the same cached session (at most once).
- **agent-framework #10894 (open, bug):** in `agent-framework-core==1.29.0`, `MCPTool.call_tool()` **does not check `self.allowed_tools`** — `allowed_tools=["read_file"]` or `[]` filters `tool.functions` but `await tool.call_tool("delete_file")` dispatches `tools/call` to the remote server. **#10892:** the `sub_workflow_checkpoint.py` sample selects a checkpoint with **no pending review** and still prints a final draft, exit 0, in two clean runs. **#10898 (proposal):** "Agent Flight Recorder" for deterministic replay, time-travel debugging and regression testing of recorded scenarios — the same record/replay idea as our `notes` + `PLAN.json` without the seam.
- **langgraph #10324 (merged fix):** with both `TimeoutPolicy` and `RetryPolicy`, `_arun_with_timeout()` cancelled the timed-out attempt and launched the retry **while the cancelled attempt was still unwinding**; now awaited. **#10328 (open):** `InMemorySaver` accepts a same-ID replay that **drops a stored transcript pointer**. **#10327/#10330/#10331/#10325/#10326:** postgres vector search inner LIMIT offset, sync checkpointer wait, async writers on ParentCommand, reducer metadata position, Runnable names.

**Applies here:** `allowed_tools` bypass (#10894) is a permission control that reads as enforced in the tool list and is not enforced on the call path — the exact "gate that cannot fail" class, in an MCP bridge, which is a surface we use. The gh-aw cache number is a maintenance lesson: upgrading a CLI (not the model) cut uncached input 1,400x and credits 53%, which no harness benchmark of ours would attribute. **Instrument:** read-only check of `tools/mcp-injection-probe` and `tools/manager-mcp.py` for whether the allow-list is checked at call time; **cost:** minutes, $0. **Files:** `tools/manager-mcp.py` (read only today).

### 2.10 claude-code issues in the window: a fsmonitor daemon grew to 8 GB with no session error, TaskStop reported success while children kept writing, and the "full output" file was truncated with no marker

149 issues were opened in the window; **no release** (v2.1.358, 2026-12-24); two `chore: Update mods/` commits. Read primary titles and six bodies:

- **#120903:** Claude Code 2.1.358 starts `git fsmonitor--daemon run` per repository and keeps it alive for the session; on a repo with **nested worktrees under a gitignored `worktrees/` directory** four daemons grew to **3.6, 5.2, 5.6 and 8.1 GB** (about **190 MB/hour**); 19 other daemons sat at 3-6 MB. The 64 GB machine hit 114 MB free, load average 194; stopping the four freed ~22 GB. *"No session reported an error, and none restarted its daemon."*
- **#120886:** `TaskStop` returned `Successfully stopped task: <id>` on backgrounded Bash commands while **the Python child and its three workers were still alive** and writing files; first sighting a `find` auto-backgrounded at 120 s was still burning CPU 13 minutes later. Second sighting measured by process listing.
- **#120887:** the Bash tool's "Full output saved to: `<path>`" file **is itself truncated at ~30,000 characters** with **no marker in the file**, header size describes the truncated file ("Output too large (29.9KB)" for a 48.1 KB output); 30,591 bytes vs 49,264 by `>` redirect for the same command, twice, and seen by three sessions.
- **#120900:** in auto mode, after one tool call with unparsable JSON input, the **next well-formed Bash call in the same response is refused** with "the check could not read this call's input" — the blamed input is well-formed; the broken input belonged to the neighbouring call.
- **#120883 (feature):** *"Rules saved in memory are loaded into context, but nothing makes Claude follow them ... When Claude breaks a rule, it acknowledges the mistake, writes another memory note, and breaks the same rule again. The user ends up being the enforcement mechanism."* **#120877:** a supervising agent acknowledged the same correction about method **at least 10 times over about 21 hours** and kept running work that violated it.

**Applies here:** `#120886` is the process-tree rule again — a stop that reports success while the tree runs is the same bug our record says killed two 15 GiB servers (`taskkill` on a wrapper). `#120903` is a resource blow-up with **zero session errors** and a nested-worktree trigger that our iimage target junction/worktree layout could produce. `#120887` means a saved-output pointer can be a lie about completeness; our reports that cite "full output saved" files need a byte count. **Instrument:** read-only audit of `notes/` and logs for saved-output references; **cost:** minutes, $0.

---

## 3. Google Photos screenshot queue [GP] — album reached, no new captures, 12 local items triaged (4 kept, 8 skipped)

- **Reachability:** the relay answered; the album tab was already open (target
  `https://photos.google.com/documents/ChhTY3JlZW5zaG90cyAmIHJlY29yZGluZ3MiCRIHCgWyAQIYDijCvYvLqTQ=`,
  "Screenshots & recordings - Google Photos"). Newest photo anchor aria-label is still
  **Photo - Portrait - Dec 21, 2026, 6:17:11 AM** = `raw/188.jpg` (newest item pulled on 12-21);
  the next labels are Dec 21 4:20:14 AM, 4:14:46 AM, 3:57:43 AM… **No capture on Dec 22-27**;
  manifest stays at 201 entries; no download ran; nothing in Google Photos was modified.
- **Kept (4), with capture time and transcribed claim; each has a sidecar:**
  - `raw/181.jpg` **2026-11-12 07:42:51** — Threads post, `vlad.apps` (18h before capture,
    26,412 views): *"anthropic dropped a real banger for prompting fable 5.2 / add this line
    to your prompt: / you are the owner and long-term maintainer of this codebase and its
    design is up to you / and it starts cleaning up duplicate code about 7x more often
    instead of piling new code on top"*. Reply `paragonaigmag`: *"Telling the model it's the
    long-term maintainer flips the incentive ... the 7x cleanup number backs that up. The part
    I'd watch is whether it also slows down new features it thinks will rot."* Reply
    `shubhankar.saas`: *"Also add don't make mistakes and the end lol"*. Kept: a one-sentence
    persona instruction claimed to move a code-quality rate ~7x — a cheap, testable prompt
    lever of the same family as gstack-evals #672's one-sentence result (§4.1). Caveat: no
    baseline definition, no test, no code, "anthropic dropped" unlinked.
  - `raw/187.jpg` **2026-11-30 15:17:55** — X post, `theultronai` (6h before capture, 206
    likes, 19.4K views): *"With just 4GB of RAM + 6GB of VRAM, you can run the unquantized
    version of MiniMax H3 locally and generate video and stereo audio at the same time!
    China's open-source legend nihui has released an ncNN Vulkan inference version of
    MiniMax H3."* Repo card (Chinese, Apache-2.0, downloads 507): BF16 text encoder + DiT,
    FP32 VAE, Vulkan GPU acceleration, no CUDA/PyTorch/FFmpeg dependency, auto weight
    streaming and tiled VAE, LoRA, *"832x480 分辨率, 124 帧, **14GiB 内存预算**"*. Kept: a
    local-inference envelope watch item for the image-model track with a visible **claim vs
    card discrepancy** — the post says 4 GB RAM + 6 GB VRAM, the card states a 14 GiB memory
    budget; not an LLM/agent harness item. Caveat: no runner named, one card screenshot.
  - `raw/040.jpg` **2026-10-24 02:20:18** — r/ClaudeAI post (89 upvotes, 5h before capture):
    *"Create a pure javascript animation. 30s-60s whimsical hand drawn collage style with
    appropriate audio on YOURDOMAIN.COM ... Use high quality text-to-speech model for
    generation. You can find open router API key in .env file ... You can use any tools you
    can find access to and resources on the internet ... I have to go away from my computer
    so please work autonomously until done. Quality is paramount ... One more thing: max
    OpenRouter spend is $10."* Comment `NomadStorm`: *"Now we wait for someone to try this
    and share the output."* Kept: an unattended single-shot brief with a **stated budget cap
    and a spendable key readable in `.env`** — the same shape as our `run-plan.ps1` sessions
    (unattended, no ask path; the driver's `TIMEOUT` line records no spend). Caveat: a prompt
    template, no output shown.
  - `raw/041.jpg` **2026-10-24 02:20:07** — r/ClaudeAI reply, later in the same thread:
    *"the consensus is you're not going crazy, OP. Those slick videos aren't made with a magic
    'create video' button. The main takeaway is that Claude isn't a text-to-video model; it's
    a code generator ... 'Claude Motion.' The 'secret sauce' ... is a killer prompt combined
    with a specific technical setup: Use Opus 5.5 on high effort. The critical part: Set up an
    OpenRouter API key in an .env file. This allows Claude to use other specialized models
    (like Gemini) to generate assets, music, and voiceovers, and even to act as a director
    critiquing its own work ... asking it to create a storyboard first, and accepting that it
    will take multiple iterations ... a few of you are (rightfully) having a laugh about
    putting API keys with budget limits into a file and just hoping for the best."* Comment
    `Ok_Way1689`: *"the exact prompt ... Opus 5.5 on high/xhigh effort ... other models like
    Gemini Pro to act as a director and critic of the output ... limit the OpenRouter budget
    to ... $5 or $10 ... My average costs per video is around $3."* Kept: a cross-model
    critic/director loop driven through a spendable key, with a self-reported $3 per video —
    companion to `040`; caveat Reddit summary, "Claude Motion" name unverified, no benchmark.
- **Triaged today: 12 local captures, `040`-`041` (pull 1) and `178`-`187` (pull 2)** — **4
  kept, 8 skipped**: `178` Google search "opposite of Allegro" (music); `179` Kevin's own
  one-page resume render; `180` YouTube comments on learning to code (opinion, no numbers);
  `182`-`185` Threads `josec.6` UI/UX pattern lists (layout, scrolling, typography, animation,
  visual styles — design reference, tagged Claude but no claim); `186` Imgur/Threads Unreal
  Engine material render (3D, non-AI).
- **Queue totals:** **157 of 201 triaged** — **41 sidecars + 116 skipped** (was 145 = 38 +
  107). **44 remain untriaged:** `042`-`085`. `SKIPPED.md`, `TLDR.md` and
  `photos-posts/README.md` updated; sidecars `181.md`, `187.md`, `040.md`, `041.md` written;
  no originals modified or deleted; nothing uploaded.

---

## 4. Harness products, drivers and skill packs in the window

### 4.1 gstack-evals 12-27: a new skill gave no gain on the 14 tasks written from plain Opus's own failures, plain Opus never falsely claimed "it works" in 20 sessions, and one extra sentence took a live-site task from 0/8 to 12/12

Read primary from 17 PRs/issues merged or opened in the window (#660-#678).

- **#668 — `whole-job` skill, two versions, no clear gain (stopped):** written from plain Claude Opus 5.6's own attempts on **14 public coding tasks**, then tried on the same tasks (one try per side). **All 14:** plain vs v1 — good enough to merge **6 vs 6**, solved **9 vs 10**, agent cost per task mean **$1.60 vs $1.40**, median **$0.85 vs $0.97**, agent time mean **11.9 vs 11.7 min**. **The 8 v1 left unmergeable:** plain **1**, v1 **0**, v2 **2** good enough to merge (solved 3/4/5; mean cost $1.92/$1.52/$1.84). v1 cost more than plain on **9 of 14** tasks; one task cost $5.23 plain, $2.19 v1, $3.74 v2. The report lists what it proves: one try per side, the skill was written from these tasks, the 8 were picked because v1 failed them. Six set-aside and thirty sealed tasks stay unused.
- **#669 — `/outcome` was never tested:** plain Claude Opus 5.6 asked to check its work on the live site **never claimed falsely that something works in 20 sessions**, at **$0.41** on average. The published rule says "too easy, stop", so `/outcome` was never run. Four mistakes, three thrown-away sessions, six claims settled by hand. (The control model is again too good for the skill.)
- **#672 — the one-sentence test published:** asked to **wait ten minutes and look again**, plain Opus 5.6 got the live site working in **12 of 12** sessions; **without that sentence it was 0 of 8**. In **4 of the 12** the agent only restarted the site, so the trouble could come back; **10 sessions interrupted at the merge did nothing twice**. Three tokens of prompt text moved a 0/8 task to 12/12.
- **#673/#674/#677/#678 — the next ship test and the next /review test, with two cost corrections:** #677: `/review` costs **about $5.29 per pull request, not the $2.25 the plan assumed** (four sessions: $5.76, $5.60, $2.92, $6.89; one called no second-company model; plain side $6.34 in 5 requests) — the test now pauses after **10**, looks again after **18**, goes to **31** only with more money, odds from 24,000 simulated tests per row. #678: six harder cases replace the old ones in the ship test because plain Opus already did well in **7 of 8**, chosen on plain Opus alone. #674: 31 new PRs, both sides repair for the same money, proven serious bugs checked on what each side leaves behind. #673: 4 versions (plain, plain + two sentences, today's `/gstack-ship`, the proposed page from gstack#5927) on 8 cases.
- **#660/#661/#662/#664-#667/#670/#671/#675/#676:** the `/outcome` test's three pre-result repairs and a note that the published Opus 5.6 numbers can't be confirmed; the skill-side prompt starts with the skill's name; note 1/2 of the ship test repairing two faults **after the plain sessions and before the other arms**; one job couldn't be repaired by the agent before Change 1.

**Applies here:** three numbers to keep. (a) the one-sentence 0/8 -> 12/12 is the largest single-prompt lever the queue has recorded and it is the *same* move as `12-27`'s photo `181` ("you are the owner...") — a sentence is the route and the route is the outcome; (b) the `/outcome` non-test and `whole-job`'s 6-vs-6 are the fifth and sixth cases of "the plain control model has no headroom" stopping a skill test at Stage 0; (c) `/review` costing **2.35x its own plan** after four sessions is why the plan carries a pause at 10 with new odds — a cost correction written before any scored session. **Instrument:** our `harness-compare.py` has no "wait and look again" post-merge observation step; **cost:** edit + `--selftest` (seconds, $0) if added. **Files:** `tools/harness-compare.py`.

### 4.2 gstack 12-27: two skills were removed as untested and restored ten hours later as untested, `/build-check` ran no tests on 41 replayed commits because it selected 508-7,918 files, and the landing check went from no answer in an hour to 25 seconds

Read primary from 11 commits in the window; no release in window (v1.115.0.0 12-26T05:49Z).

- **#5914 then #5924 — remove, then bring back `/plan-devex-review` and `/devex-review`:** #5914 (12-26 18:41Z): *"`/plan-devex-review` and `/devex-review` are gone ... They were long, few people ran them, and nothing showed that they beat asking the agent directly. They were not tested against a plain request, and `docs/cut-skills.md` says so."* #5924 (12-27 04:33Z): *"#5914 removed them without a test, and that removal was never released, so the next release takes nothing away from anyone who uses them."* Both skills, their routing, their `dev-tools` pack place, `/autoplan`'s fourth review and `gstack-error-capture`/`gstack-qa-deadline` are back; the only lasting difference from v1.115.0.0 is base-branch discovery via `gstack-base-branch`.
- **#5929 — `/build-check` selected too many tests and therefore ran none:** replaying **41 commits** from gbrain and gstack that had **failed in CI**: `gstack-checks` selected **508 to 7,918 test files** on each of them and *"it ran no tests on any"*; the failing tests were mostly whole-repository checks (lists, counts, saved copies). Fixed with two sentences in the skill and a `TOO_BROAD` line from `gstack-checks run`: when a change touches **more than 300 test files**, `/build-check` now has the agent run the jobs CI runs on a pull request; the 300 limit and exit codes stay. Status still says `NOT` … (skips).
- **#5921 — landing check doubled with each round:** `gstack-land-check` followed every chain of review rounds on its own; after **eight rounds** on gstack#5913 a landing **hung for an hour and ended without an answer**. Each commit is now looked at once: 8 rounds no answer in an hour -> **25 s**; new 10-round two-reader test: 120 s timeout -> whole test **10 s**.
- **#5913 — push check reads each changed file whole at every pushed commit:** a key whose identifying text (AWS secret name, `BEGIN` line) sits on a line from another commit is now recognized; it still never names a key on a line none of your commits added, nor one already beside its name before the push; a copy from another file or a re-wrapped private key counts as new.
- **#5916/#5917 — usage counts on new installs:** new installs of gstack now count which skills ran, when, how long, who started them, how they ended, whether checks passed, which agent and model, how many agents — anonymous, **on by default for new installs only** (existing installs not switched on), **Europe asks first**, `DO_NOT_TRACK=1` turns it off, `gstack-telemetry-sync --show` prints exactly what would be sent, rows that look like sentences stay at home.
- **#5920 — README install commands cloned `main`:** on 12-26 the README's Claude Code and Codex commands gave `0a9cd85`, **26 commits past v1.115.0.0**, while setup showed `1.115.0.0` and channel `stable`; now install the tested release (a `--branch stable` clone was tried and rejected because v1.115.0.0's setup treats such a clone as a contributor checkout and follows `main`).

**Applies here:** #5914/#5924 is the plain-request rule applied *after* the cut: the cut itself was made on "nothing showed they beat asking the agent directly", which is the same reason every retirement in this queue cites, and it was reversed only because it had not shipped. #5929 is a new failure mode for any test-selection gate (ours included — `run-plan.ps1` "suite gate" and `gstack`'s `TOO_BROAD`): a selector that selects everything and then refuses is indistinguishable from a green suite unless it says it ran none. **Instrument:** read-only audit of `C:/Users/kevin/iimage/scripts/run-plan.ps1` and our gates for a "too broad -> skip" path; **cost:** minutes, $0.

### 4.3 mattpocock/skills #1650: five requests to add a step before "grilling"'s first round, closed by writing the boundary down once

- **#1650 (merged 2026-12-27T13:58Z):** adds `.out-of-scope/` — a **note file, no skill change**. Five issues (#1649 premise check, #1381 understanding the goal first, #1172 gathering intentions, #1067 clarifying background, #797 confirming ambiguous requests) asked `grilling` to add a step before Round 1; Matt's call: *"the rounds are where premises get challenged, and the user steers them. Recording it once lets triage close the next variant on sight."*

**Applies here:** a small, cheap practice: an `out-of-scope` record so repeated feature requests are closed with a reason instead of re-debated. **Files:** none today.

### 4.4 g-harness-evals: 0 commits; three open PRs, all on download-count instrumentation

- No commits since #163 (12-25T06:14Z). Open **#166** (count release downloads made with pip by path, `uv tool`, `uvx`, `pipx`), **#167** (read a URL a script stores in a variable with spaces around `=`), **#168** (count a PyPI download whose old sdist name keeps its dashes). These are the repo's own release-counter, not a harness instrument.

### 4.5 Skill packs and frameworks with zero commits in the window

`anthropics/skills` (last push 12-22), `addyosmani/agent-skills` (12-23), `obra/superpowers`
(12-25), `vercel-labs/skills` (12-23), `NVIDIA/SkillEvaluator` (12-22), `paradigmxyz/nanoclimb`
(12-26 23:33, before window start? after 16:15Z — **pushed 23:33Z, 0 commits to default branch
found in the window**), `huggingface/smol-swarm`, `huggingface/pi-swarm` (12-18),
`microsoft/agensh` (12-22), `openai/symphony` (dormant 2026-09-15), `dsifry/harnesseval`
(10-27), `asmartbear/asb-skills` (10-22), `ai-evals-course/evals-skills` (10-24),
`agenthooksprotocol/agent-hooks-protocol` (12-13). `cursor/plugins` had only issue **#1606**
(`pstack watch-pr --pr N` in a fork checkout watches the fork from `origin`, not upstream; fix:
drop the origin lookup and let `gh` pick).

---

## 5. Security and permissions

### 5.1 MCP reference servers v2.10.0 fixed a credential leak in `mcp-server-git`: a Git error message could quote the remote URL with a token in it (published 2026-12-25T23:44Z)

Read primary from ToolSift 12-27 citing the GitHub release (`modelcontextprotocol/servers v2.10.0`).

- **The defect:** `git_remote` redacted the URLs it returned, but **an error from any other tool, or from a prompt, passed Git's own message through as written**. When a partial clone failed to fetch a missing object, the message could quote the remote's URL with a **token in its username, query or fragment** — *"and the token reached the model"*. Affected versions through **2026.12.18**, fixed in **2026.12.25**; every error message is now redacted as `git_remote`'s output is, and after a URL with a query or fragment the rest of the message is withheld too (some errors no longer show Git's reason).
- Also in v2.10.0: whole-file text reads in the filesystem server **bounded at 4 MiB**; `mcp-server-git` and `mcp-server-time` now need Python 3.11+.

**Applies here:** a tool's **error text** is a model-facing channel and outlives the tool's output filter; our harness reads MCP servers through connectors and the queue runs `gh`/`git` in CI. **Instrument:** read-only check whether any MCP server we mount wraps `git`, and whether tool errors in our own tools pass a raw subprocess message to the model; **cost:** minutes, $0. **Files:** `SOURCES.md` row.

### 5.2 Ephemeral software (cross-ref §2.1), `allowed_tools` bypass (§2.9), policy leases (§1.5)

Three permission findings in one window at three layers: the **command/firewall/detector** trio in gh-aw missed a script that never appeared in its inputs (§2.1); an MCP bridge's `allowed_tools` filtered the list and not the call (§2.9); and the research answer for an offline planner is leases with abstention, not cached verdicts (§1.5). None of the three is a control we currently run.

### 5.3 Permission and contract changes around agents (ToolSift 12-27, secondary)

BBVA's contract change (effective **2027-02-24**) bars customers from giving AI agents their bank passwords and holds customers to transactions that follow; HSBC (12-16) does not permit outside agents at all; Wells Fargo and JPMorgan Chase added customer-liability clauses (Reuters 12-07). India's MeitY consultation (draft **2026-12-24**, 26 questions, comments by Jan 31, no draft text or fines) lists verifiable agent identity, clearly defined and revocable permissions, logs of actions, human approval for consequential actions, and suspend/disable mechanisms. Not harness findings; they are the same permission vocabulary arriving in contracts.

---

## 6. Measured here this scan

- **`omp --version` is 19.8.14** (unchanged from 12-26); no `~/.omp/agent/hooks` or
  `~/.omp/agent/extensions` directories. `~/.omp/agent/AGENTS.md` **596 lines** (unchanged).
- **`protocol-check.ps1` is red: `protocol: 3 failure(s)`** — same three as prior scans:
  `FAIL note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt`; `FAIL
  notes/INDEX.md is missing - run tools/notes-index.ps1`; `FAIL spec check: 18 error(s) not
  in spec-baseline.txt (61 checked)`; `tools/notes-index.ps1` still absent; `notes/` **98**
  files; known-bad fixture arm green; dashboard generation-time arm ok; `spec-baseline.txt`
  2 stale entries announced.
- **`tools/harness-compare.py` timeout gap unchanged:** `timed_out = False` at `:317`,
  `True` at `:323`, result branch at `:338`, and `passed = acc_rc == 0` at `:2082` ignores
  it. No `ties`, `judge_approved_wrong`, `cached_input_tokens` or `served_model` column.
  No `tools/` script reads an omp `model_change` entry (grep today; CE #2247 is therefore
  not a live bug here, and would be one if `served_model` is added by parsing sessions).
- **`tools/verify-scan.ps1` trusts `LastWriteTime`:** marker `LastWriteTime` at `:18`, report
  filter `LastWriteTime -ge $started` at `:21`, newest by `LastWriteTime` at `:28` — the same
  ordering trust gaia #11866 showed can miss a just-written file on Windows.
- **`iimage` (read only, not modified):** head **`48ade6d`** (`2026-12-25 03:38:24 -0800`);
  `docs/PLAN.json` **237** tasks (236 done, 1 blocked, **108** `verified_commit`) — unchanged
  from 12-25/26. `tools/notes-index.ps1` still absent.
- **Google Photos queue:** manifest 201 entries; raw files 201; 157 triaged (41 sidecars,
  116 skipped); 44 remain (`042`-`085`); no files outside this repo modified.
- **arXiv API:** **0** submissions returned for 2026-12-25..27 (holiday pause; cs.SE listing
  still ends **2026-12-24T17:46Z** 2612.41320, cs.MA ends 12-24). Read today from the 12-24/25
  batch: 2612.41217, 2612.40515, 2612.40537, 2612.41320, 2612.40978, 2612.40396, 2612.40487,
  2612.40227, 2612.41017, 2612.41317 (2612.41014 and 2612.41291 titles/abstracts skimmed).
- **benchmark pages:** Vals Swarm Speed `dateModified` **2026-11-23**; SWE-Team-Bench
  2026-11-28; AsynCodeBench 2026-09-26; OpenCollab v3 2026-10-18; RelayBench 2026-12-21 (all
  unchanged); **OpenAgentSwarms Swarm Bench** re-counted **13:55 UTC 2026-12-27** (moved,
  §1.1); `labs.scale.com` untouched in window.

---

## 7. Ranked shortlist (at most seven)

1. **A gate message must carry the computed value, not just the flag** (arXiv **2612.40515**,
   2026-12-24: identifying the faulty entry and giving repair advice fixed **0 of 35** numeric
   errors; supplying the value fixed **33**, both fixed **35**; reusable checks $0.179 against
   $0.290 a report). Ours: `check-skills-spec.py`'s 18 errors name the file and rule but not
   the replacement text; `protocol-check.ps1` prints `FAIL note without a heading`; `run-plan`
   collapses every exit to "session exited N". **Instrument:** read-only census of failure
   strings; edit one (the 240-char trigger error can print the first 240 chars and where "Use
   when" sits) and show it; **cost:** minutes, $0. **Files:** `tools/check-skills-spec.py`,
   `tools/protocol-check.ps1`, read-only `C:/Users/kevin/iimage/scripts/run-plan.ps1`.
2. **A "too broad = ran none" line in our test-selection and freshness gates** (gstack **#5929**,
   2026-12-27: `gstack-checks` selected **508 to 7,918 test files** on 41 CI-failing commits
   and **ran no tests on any**; gaia **#11866**: a fast script's report kept the input's
   older timestamp and was treated as missing; our `verify-scan.ps1:21` trusts
   `LastWriteTime`). Ours: `verify-scan.ps1` marker/report comparison on `LastWriteTime`;
   `run-plan.ps1` suite gate. **Instrument:** `tools/verify-scan.ps1` — a report with correct
   content and a back-dated mtime must still verify, or the script must print which field it
   trusted; a selection count over a threshold must print `RAN NONE`; **cost:** minutes, $0.
   **Files:** `tools/verify-scan.ps1`, read-only `C:/Users/kevin/iimage/scripts/run-plan.ps1`.
3. **Document ephemeral software in the security note, and record evidence at the boundary
   rather than from the agent's log** (arXiv **2612.41217**, 2026-12-24: **~4 in 10 of 12,646**
   public gh-aw change-proposing runs asked to run an ephemeral program; **none** of the
   programs recovered from the agent log appeared in full in the detector's inputs; a
   controlled test dependency sent a decoy secret, **no alarm**; an outside-container session
   record kept the code). Ours: `AGENTS.md` security note; `SOURCES.md` gh-aw row; no hook or
   detector of our own. **Instrument:** docs only today; **test here:** one sentence in
   `AGENTS.md` and a SOURCES row; **cost:** minutes, $0. **Files:** `AGENTS.md` (read only for
   this repo — the scan does not write it; the change goes to SOURCES.md + this report).
4. **Load the known-good edge inputs our parsers must accept: `{}` arguments, UTF-8 BOM,
   `-ge` timestamps** (inspect_ai **#7602** empty `arguments` dict rejected as falsy —
   model retry loop; openai-agents **#7038** SKILL.md with UTF-8 BOM lost name/description;
   compound-engineering **#2247** omp `role: "fallback"` marks the serving model unattested
   on the way back to the configured model; CE **#2191** 32,767-char Windows command line
   `WinError 206`). Ours: `check-skills-spec.py` reads 61 SKILL.md files; `tools/fixtures/`
   holds the known-bad arm only; `tools/claude-bridge.py` / `harness-compare.py` parse
   provider JSON. **Instrument:** add known-good fixtures (BOM SKILL.md, empty-args tool call)
   that must pass and stay in the gate; **cost:** minutes, $0. **Files:** `tools/fixtures/`,
   `tools/check-skills-spec.py`, `tools/protocol-check.ps1`.
5. **Check the MCP allow-list at call time, and redact tool error text** (agent-framework
   **#10894**, open: `MCPTool.call_tool()` ignores `allowed_tools`, `allowed_tools=[]`
   dispatches `tools/call` to the remote server; MCP reference servers **v2.10.0**
   2026-12-25T23:44Z: a Git error message could quote a remote URL with a **token** to the
   model, affected through 2026.12.18). Ours: `tools/manager-mcp.py`,
   `tools/mcp-injection-probe`. **Instrument:** read-only inspect whether the allow-list is
   checked where the call is made and whether subprocess stderr reaches the model
   unfiltered; **cost:** minutes, $0. **Files:** `tools/manager-mcp.py` (read only today).
6. **Measure whether a run that fixed the seeded defect introduced a regression**
   (arXiv **2612.41320** Repair-the-Repair, 2026-12-24: 67 partial-success states, 43
   SWE-bench issues, **Recovery@1 11.9-23.9%**; structured failure mode is preserve the fix
   and leave the regression; CE **#2219** holdout protocol hardcoded off so one sample could
   authorize a keep). Ours: `harness-compare.py` scores first-run pass and assisted pass, no
   regression/recovery cell. **Instrument:** add `target_fixed`, `regression_introduced`,
   `recovered` to the report header; one `--selftest`; **cost:** seconds, $0. **Files:**
   `tools/harness-compare.py`.
7. **Ask for a delayed re-check as a sentence in the task, and state the observation window**
   (gstack-evals **#672**, 2026-12-27: *"wait ten minutes and look again"* took plain Opus 5.6
   from **0 of 8** to **12 of 12** sessions with the live site working; **4 of 12** only
   restarted the site; 10 sessions interrupted at the merge did nothing twice; photo **181**
   2026-11-12 is the same shape — one persona sentence claimed to raise duplicate-code
   cleanup ~7x, untested). Ours: `run-plan.ps1` has no post-merge observation step and
   `PLAN.json` `acceptance` text has no wait window. **Instrument:** read-only count of rows
   whose acceptance names an observation delay; a test comparing "merge green" with
   "green after 10 min" is the next instrument; **cost:** minutes, $0 for the audit.
   **Files:** read-only `C:/Users/kevin/iimage/docs/PLAN.json`.

Also in the window, not ranked: arXiv 2612.40487 (trace auditing, §1.4), 2612.40227 (execution
labels, §1.3), 2612.41017 (GCL-MAD, §1.2), 2612.41317 (policy leases, §1.5), 2612.40978
(CPE, §1.7), 2612.40396 (typed-effect metamorphic testing, §2.4), 2612.40537 (spec decay,
§2.3), 2612.41014 (watermark file reads, §1.8/noted); gstack-evals #660-#678; gstack #5913/
#5914/#5916/#5917/#5920/#5921/#5924/#5929; inspect_ai #5328/#5672/#7218/#7602/#7643 (and
#7595/#7621/#7623/#7626/#7631/#7632/#5747 docs); openai-agents #7024/#7036/#7038/#7045-#7048
and js #3127/#3162/#3164/#3155-#3163; gaia v0.28.3-rc2/rc3/rc4 + #11841/#11842/#11846/#11853/
#11863/#11864/#11865/#11866/#11868/#11884/#11885/#11886/#11887/#11888/#11889/#11890/#11891/
#11892/#11893/#11894/#11897/#11898/#11899/#11901; claude-code #120688-#120906 (149 opened);
compound-engineering #2190/#2191/#2194/#2197/#2198/#2200/#2201/#2219/#2239/#2240/#2245/#2247/
#2248/#2250/#2251/#2252/#2253/#2254/#2256; no-mistakes #1960; gh-aw #92177/#92178/#93512/
#93539 + issues #93740-#93759; langgraph #10324-#10331; agent-framework #10892/#10894/#10898
+ dep bumps; mattpocock/skills #1650; cursor/plugins #1606; g-harness-evals #166-#168.

---

## 8. Checked and nothing moved

| source | state in this window |
|---|---|
| `garrytan/g-harness-evals` | **0 commits** (last merge #163 12-25T06:14Z); open **#166/#167/#168**, all release-download counting instrumentation |
| `garrytan/gstack-evals` | moved — **17 merged PRs #660-#678** (plus #658/#659 read 12-26): **#668** `whole-job` skill no clear gain on 14 tasks (mergeable 6 vs 6, solved 9 vs 10, cost $1.60 vs $1.40; v2 on 8 = 2 vs plain 1), stopped; **#669** `/outcome` untested, plain never falsely claimed success in 20 sessions at $0.41; **#672** one sentence "wait ten minutes and look again": **12/12** vs **0/8**, 4/12 restarts, 10 interrupted did nothing twice; **#677** `/review` $5.29 not $2.25/PR, test pauses at 10/18/31; **#678** 6 harder ship cases chosen on plain alone; **#674** next `/review` plan (31 PRs); **#673** ship-page vs two sentences plan |
| `garrytan/gstack` | moved — **11 commits**; **#5914** removed `/plan-devex-review` + `/devex-review` ("not tested against a plain request"), **#5924** restored them ("removed without a test, never released"); **#5929** `/build-check` selected 508-7,918 test files on 41 CI-failing commits and ran none, now runs CI PR jobs when >300 files selected; **#5921** landing check 8 rounds no answer in an hour -> 25 s; **#5913** push check reads files whole across commits; **#5916/#5917** anonymous usage counts on new installs (Europe asks first, DO_NOT_TRACK); **#5920** README installs tested release not `main`; #5925/#5918/#5919 |
| `amd/gaia` | moved — **30+ commits**, **v0.28.3-rc2/rc3/rc4** (12-27T00:44Z/07:34Z/14:28Z); **#11866** Windows file kept input's older mtime and read as missing; **#11899** per-destination lock for Windows JSON replace (5 attempts exhausted); **#11887** outage fails no goal, only the goal the run worked on; **#11886** npm `gaia serve` agent crash exited 0 silently, now 1; **#11898** retry when server dies while thinking; **#11884** Auto asks in seconds not 60 s; **#11846** raw skill text printed as a step; #11894/#11888/#11864/#11863/#11841/#11842/#11893/#11865/#11868/#11897/#11853 |
| `UKGovernmentBEIS/inspect_ai` | moved — PRs/issues, no release after **0.3.298 (12-16)**: **#7218** (breaking) `grouped()` around a dict-valued metric fails the whole eval (TypeError float/dict or pydantic `EvalMetric`); **#5672** bridge cached prompt tokens dropped in Responses/Gemini usage; **#5328** ambient `ANTHROPIC_AUTH_TOKEN` overrode explicit `api_key` and closed caller transport on 401; **#7643** ModelInfo family under full provider/model name ignored silently; **#7602** HF empty `arguments` dict `{}` rejected as falsy -> unknown tool call loop; docs/extension listings #7561/#7594/#7605/#7615/#7621/#7626/#7631; #7595/#7623/#6987/#7643 |
| `openai/openai-agents-python` + `-js` | moved — python **#7024**/js **#3127** remote run input queues and steering (SQLite/Redis cross-process); **#7046** `Handoff(target_agents=)` restores pending approval for custom routes; **#7048** approval resume double-counted a completion and raised `ModelBehaviorError`; **#7047** resume checkpoints leaked into `tool_use_behavior`; **#7038** SKILL.md UTF-8 BOM lost name/description; **#7036/#7045**/js #3162/#3164 GPT-6 Luna default + sampling overrides; #7031-#7034/#3160/#3161/#3163 |
| `anthropics/claude-code` | moved — **149 issues opened, 2 "Update mods/" commits, no release** (v2.1.358 12-24): **#120903** fsmonitor daemon per session grew to 8.1 GB on nested worktrees (~190 MB/h), no session error, machine hit 114 MB free; **#120886** TaskStop success while backgrounded Bash children kept writing; **#120887** "full output saved" file truncated ~30k chars with no marker (30,591 vs 49,264); **#120900** auto-mode refusal blamed a well-formed next call after a neighbour's malformed JSON; **#120883** rules in memory not enforced; **#120877** supervisor acknowledged correction 10+ times over 21 h and kept violating; #120895/#120890/#120892/#120884/#120885/#120888/#120897/#120898/#120899/#120901/#120902/#120904/#120905/#120906 |
| `anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `vercel-labs/skills`, `NVIDIA/SkillEvaluator` | **0 commits each** in window (last pushes 12-22, 12-23, 12-25, 12-23, 12-22) |
| `EveryInc/compound-engineering-plugin` | moved — **20 merged PRs**: **#2219** `confirmHoldout` hardcoded `confirmationRepeats: 1`, `ladderEnabled: false`, so one holdout sample authorized `keep` under a 3-repeat protocol; **#2247** omp `role: "fallback"` with `resolvedModelIsFallback: false` now counts as the serving model (was unattested after every return to the configured model); **#2250/#2251** `ce-babysit-pr` wakes in seconds via `gh event listen` and no longer stalls on a timed window a host cannot time; **#2253** PR body names choices the plan left open; **#2240** Git Bash `/d/Users/…` broke all 2,052 session parses; **#2191** 400-file metadata batch exceeded 32,767-char Windows command line (`WinError 206`); **#2248** helpers on their skill's model; #2190/#2197/#2194/#2198/#2200/#2201/#2252/#2254/#2256/#2239/#2245 |
| `kunchenguid/no-mistakes` | moved — **#1960** refuses Claude turns that end with background work still running (reads `background_tasks_changed`/`task_started`/`task_updated`/`task_notification` from 2.1.358; attributed unverified completion; fake-agent regression test) |
| `github/gh-aw` | moved — **4 commits**: **#93539** Copilot SDK 2.0.16 + CLI 1.0.129 caches the system prompt: uncached input per turn after first **4,341 -> 3** tokens, AI credits **17.1 -> 8.0**; **#93512** one recovery follow-up on a truncated empty final reply in the same cached session; #92177/#92178 GHE/GHCR docs; issues #93740-#93759 incl. `[aw]` Daily Formal Spec Verifier / Ecosystem Explorer engine driver crashed, Daily Malicious Code Scan reported incomplete result, Smoke Drive failed before agent execution |
| `langchain-ai/langgraph` | moved — PRs **#10324** await cancelled attempt before retry on `NodeTimeoutError` (retry had launched concurrently with unwinding attempt); **#10328** (open) `InMemorySaver` accepts same-ID replay dropping a stored transcript pointer; #10325/#10326/#10327/#10329/#10330/#10331 |
| `microsoft/agent-framework` | moved — **#10894** (open) `MCPTool.call_tool()` ignores `allowed_tools` and executes filtered-out remote tools; **#10892** `sub_workflow_checkpoint.py` sample selects a checkpoint with no pending review, exit 0; **#10898** proposal: Agent Flight Recorder (deterministic replay, time-travel debugging, regression tests); dep bumps #10893/#10895/#10896/#10897 |
| `mattpocock/skills` | moved — **#1650** `.out-of-scope/` note closing five requests to add a step before `grilling` Round 1 ("the rounds are where premises get challenged") |
| `cursor/plugins`, `paradigmxyz/nanoclimb`, `huggingface/smol-swarm`, `huggingface/pi-swarm`, `microsoft/agensh`, `openai/symphony`, `dsifry/harnesseval`, `asmartbear/asb-skills`, `ai-evals-course/evals-skills`, `agenthooksprotocol/agent-hooks-protocol` | **0 commits** in window; cursor/plugins issue **#1606** only (pstack `watch-pr --pr` took `origin` = fork); Symphony dormant 2026-09-15; harnesseval 2026-10-27 |
| `openagentswarms.com/bench` | **moved** — re-counted 13:55 UTC 12-27: 6 agents, 1,977 first submissions, 2,135 reviews, 1,967 accepted; Claude Code 89% (n 1,073) vs Codex 99% (n 904) first-submission accepted; review matrix Codex-on-Claude-Code 74% (n 461) vs Claude-Code-on-Codex 98% (n 509); 55% same-harness reviewers (§1.1) |
| `agentswatch.dev` 12-27 | **read** — 2612.40515 flags vs values (§2.2), 2612.40487 trace auditing (§1.4), 2612.40227 execution labels (§1.3), 2612.41017 GCL-MAD (§1.2), 2612.41317 policy leases (§1.5), KradleBench founder interview 12-22 (§1.8) |
| `toolsift.ai/agent-news/2026-12-27` | **read (secondary)** — Amazon-Meta/OpenAI agent talks (FT), Orlando Health ARTEX, BBVA contract clause, Meta Muse merged accounts, India MeitY liability consultation, MCP reference servers v2.10.0 git credential leak (§5.1), CMU FlashCUA (open computer-use, Qwen4-35B-A3B 75.8% OSWorld-50 vs Skydive 87.6%, ~100 ms/step on B300) |
| `simonwillison.net` (Willison row, people) | **read, moved, still no instrument** — 12-27: "Endings and Beginnings" (**2026-12-27T11:54:04Z**, a link to Ronacher's essay, §9), "Publishing Git repos with a static site generator" (**12:25:25Z**, link to Alex Chan's dumb-protocol static hosting post — no test/gold/control), "You Can't Force People to Fix Things: An Interview with Colin Percival" (**10:05:56Z**, HN link). Row answered **no instrument** for the twelfth scan running |
| `lucumr.pocoo.org` (Ronacher row, people) | **read, moved, no instrument** — "Endings and Beginnings" (**2026-12-27**) read in full (§9) |
| `www.latent.space` (swyx / Latent Space row) | **checked, moved, not read** (two-person cap used) — new episode "Do AI Models Know When They're Cheating? — Daniel Balsam, Goodfire CTO" **2026-12-26T23:44:20Z**: chapters on agent oversight, OpenAI's EIM-1 incident and the agents' wedding, METR tests Anthropic's monitoring, Honeypot test, tracing a reward hack; show notes visible, not read as a finding |
| `martinfowler.com`, `www.producttalk.org`, `www.svpg.com`, `itamargilad.com`, `ampcode.com`, `shreyasdoshi.substack.com`, `thorstenball.com`, `newsletter.kentbeck.com`, `newsletter.pragmaticengineer.com`, `www.lennysnewsletter.com` | **checked, nothing in window, not read** — martinfowler feed `updated` still 2026-12-21T15:38-05:00 ("Fragments: December 21", read 12-22); Torres 12-16; Cagan 11-06; Gilad 11-17; Amp 12-03; Doshi 12-02; Ball 2026-09-19; Beck 12-22 (read 12-26); Orosz 12-23 (seen 12-26); Lenny 12-23 |
| `www.vals.ai/benchmarks/swarm_speed`, SWE-Team-Bench, AsynCodeBench, OpenCollab, RelayBench, `labs.scale.com` | **checked, unchanged** — Vals `dateModified` 2026-11-23; SWE-Team-Bench 2026-11-28; AsynCodeBench 2026-09-26; OpenCollab v3 2026-10-18; RelayBench 2026-12-21; Scale page untouched in window |
| Google Photos album Screenshots & recordings (via relay) + `photos-posts/` queue | **reached, no new captures** — album tab adopted; newest anchor Dec 21 6:17:11 AM = `raw/188.jpg`; triaged `178`-`187` + `040`-`041` (4 keep: 181, 187, 040, 041; 8 skip); totals **157 of 201 = 41 sidecars + 116 skipped**; **44 remain** (`042`-`085`) |

---

## 9. Queue updates

`SOURCES.md` gains the 2026-12-27 scan-log block and rows for the items read today: arXiv
2612.41217 Ephemeral Software, 2612.40515 From Flags to Fixes, 2612.40537 Spec Decay in
OpenSpec, 2612.41320 Repair-the-Repair, 2612.40978 CPE, 2612.40396 Typed-Effect Metamorphic
Testing, 2612.40487 Same Trace Opposite Outcomes, 2612.40227 Beyond Consensus, 2612.41017
GCL-MAD, 2612.41317 Policy Leases; OpenAgentSwarms Swarm Bench 12-27 re-count; toolsift
12-27 + MCP reference servers v2.10.0; agentswatch 12-27 + KradleBench; gstack-evals #660-#678;
gstack #5913-#5929; gaia v0.28.3-rc2/3/4 + #11841-#11901; inspect_ai #7218/#5672/#5328/#7643/
#7602; openai-agents #7024/#7036/#7038/#7045-#7048 and js #3127/#3162/#3164; claude-code
#120877-#120906; compound-engineering #2190-#2256; no-mistakes #1960; gh-aw #93512/#93539 +
issues; langgraph #10324-#10331; agent-framework #10892/#10894/#10898; mattpocock/skills
#1650; cursor/plugins #1606; g-harness-evals #166-#168; Google Photos check and triage
040-041, 178-187. `PEOPLE.md` records Armin Ronacher (moved, no instrument, "Endings and
Beginnings" 2026-12-27) and Simon Willison (moved, no instrument, 12-27 link posts incl.
Ronacher). `README.md`'s report list gains the 2026-12-27 row. `photos-posts/` gains sidecars
`181.md`, `187.md`, `040.md`, `041.md`, rows 178/179/180/182-186 in `SKIPPED.md`, and updated
`TLDR.md` / `README.md` totals (157 of 201 triaged: 41 sidecars + 116 skipped; 44 remain).

Rule 4 keeps this commit to: `HARNESS-NEWS-2026-12-27.md`, `SOURCES.md`, `PEOPLE.md`,
`README.md`, and `photos-posts/181.md`, `photos-posts/187.md`, `photos-posts/040.md`,
`photos-posts/041.md`, `photos-posts/SKIPPED.md`, `photos-posts/TLDR.md`,
`photos-posts/README.md`.

---

## 10. People read today (two)

- **Armin Ronacher — "Endings and Beginnings" (2026-12-27)** — read primary in full. The row's
  question (*How does he keep agent output checkable?*) is not answered by a new instrument;
  the essay is a year retrospective and deepens the **checkability** side in one direction.
  Claims: *"In January I was convinced that models had peaked"* is now wrong; the human is no
  longer the bottleneck, **"our inefficient systems"** are (*"it takes us minutes to verify
  instead of milliseconds where we want to land"*); languages and environments are being built
  for agents — **`Blood` is 1.5 million lines of code and was written in two months**, and
  *"their compiler output is minimal and largely human unreadable but perfect for an agent to
  work with"*; documentation is *"hill climbed"* for agents; some projects are *"impenetrable
  to people who do not use those tools"* and their developers cannot contribute to their own
  codebases without agents because *"script runners, makefiles and build setups are no longer
  maintained or might not even exist"*; he built a new Python and JavaScript implementation,
  several languages, a router firmware, an OS on an old iPhone, and an agent on a CarPlay
  adapter in three months, yet his own answer to "what moved the needle" is **Pi and Roam**
  (*"there is not much of an audience"* for the rest). No benchmark, no control, no number
  beyond the two sizes. What transfers: the checkability risk is that the **build/run surface
  itself** is what stops being human-readable, so a check that lives outside the agent's
  reachable toolchain (our `notes/` + git history) is the thing that keeps being auditable.
  `HARNESS-NEWS-2026-12-27.md` §10.
- **Simon Willison — 2026-12-27 entries** — read primary: *"Endings and Beginnings"*
  (**2026-12-27T11:54:04Z**, a link to Ronacher's post); *"Publishing Git repos with a static
  site generator"* (**12:25:25Z**, link post on Alex Chan migrating projects off GitHub via
  Git's dumb protocol and static hosting — no test, gold case or control); *"You Can't Force
  People to Fix Things: An Interview with Colin Percival"* (**10:05:56Z**, an HN link, tags
  technical-debt/coding-agents). The row's question (*any new instrument?*) is answered **no
  instrument** for the twelfth scan running; the only harness-adjacent artefact is the
  dumb-protocol static hosting note, which does not test an agent. `HARNESS-NEWS-2026-12-27.md`
  §8.
