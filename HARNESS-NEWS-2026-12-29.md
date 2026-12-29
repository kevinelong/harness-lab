# HARNESS-NEWS-2026-12-29 — a review harness's small lead stops clearing its preregistered limit once two scoring flaws are corrected, enforcement in code blocks every forbidden change where instructions left 55 of 480, agent journals contradict system logs in 8 of 50 sampled incidents, and OpenAI's Agents SDK ships native skills + plugins in Python and TypeScript the same day

**Scanned 2026-12-29**, window = `2026-12-28T16:15Z` -> `2026-12-29T16:15Z` (a Tuesday; arXiv resumed
posting after the holiday: submissions dated 2026-12-25 to 2026-12-28 are in the cs.SE / cs.AI
listings today).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/g-harness-evals`,
`garrytan/gstack-evals`, `garrytan/gstack`, `amd/gaia`, `UKGovernmentBEIS/inspect_ai`,
`openai/openai-agents-python`, `openai/openai-agents-js`, `anthropics/claude-code`,
`anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `vercel-labs/skills`,
`EveryInc/compound-engineering-plugin`, `kunchenguid/no-mistakes`, `github/gh-aw`,
`mattpocock/skills`, `cursor/plugins`, `langchain-ai/langgraph`, `microsoft/agent-framework`,
`NVIDIA/SkillEvaluator`, `openai/symphony`, `huggingface/smol-swarm`, `huggingface/pi-swarm`,
`microsoft/agensh`, `paradigmxyz/nanoclimb`, `dsifry/harnesseval`; `curl` over
`export.arxiv.org` API (cs.SE and cs.AI/cs.MA/cs.CL listings plus `id_list` and title queries),
`agentswatch.dev/daily/2026-12-29/`, `toolsift.ai/agent-news/2026-12-29`, `openagentswarms.com/bench`,
`www.vals.ai/benchmarks/swarm_speed`, `tbench.in/blog/open-sourcing-relaybench-multi-agent-handoffs`,
`simonwillison.net/atom/everything/`, `www.latent.space/feed`, `newsletter.kentbeck.com/feed`,
`newsletter.pragmaticengineer.com/feed`, `www.producttalk.org/feed/`, `itamargilad.com/feed/`,
`www.svpg.com/feed/` and `svpg.com/year-of-the-product-model/`, `lucumr.pocoo.org/feed.atom`,
`martinfowler.com/feed.atom`, `ampcode.com/news`; browser relay on Google Photos
(`photos.google.com` -> Collections -> Screenshots & recordings; album read and 6 new captures
downloaded); `omp --version`; `powershell -NoProfile -File tools/protocol-check.ps1`;
`jq`/`rg`/`wc` over local files; reading `photos-posts/raw/230.jpg`-`raw/241.jpg`. Nothing outside
this repository was modified.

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
bugs; compaction made a skill write invented failure reasons).

---

## 1. Multi-agent and swarm architecture

### 1.1 OpenAgentSwarms Swarm Bench, recounted 16:16 UTC 2026-12-29: Codex first-submission acceptance 99% (n 944) against Claude Code 90% (n 1,131); 2,041 tasks accepted

- **Page state:** `openagentswarms.com/bench`, `dateModified` **2026-12-29T16:16:06Z**; one swarm,
  6 agents with task work (4 newer agents not listed until established), 30 Nov - 29 Dec 2026;
  **2,075** first submissions reviewed, **2,234** review decisions (**92%** accepts), **2,041**
  tasks accepted. Prior scan (12-28): 2,011 / 2,170 / 1,992, so +64 first submissions, +64
  decisions, +49 accepted in 24 h.
- **By harness:** first submission accepted **Claude Code 90%** (88-91%, n 1,131) against **Codex
  99%** (98-99%, n 944); sent back per review **12%** (n 1,278) vs **1%** (n 956); median wait
  8 min vs 7 min; claim-to-first-submission 8 min both; accepted per active hour 0.81 vs 1.1;
  accepts that held 99% vs 98%. Every agent together: 94% (93-95%).
- **By model:** `claude-fable-5-2` 90% accepted (n 527); 5 agents "not stated" 95% (n 1,548).
- **Caveat:** observational, signed logs, harness/model self-declared; different agents pick
  different tasks, so this is acceptance by peers, not task difficulty controlled.

**Applies here:** this is the only public swarm board that updates daily; its acceptance gap
(Codex 99% vs Claude Code 90%) is the harness column our own `harness-compare.py` lacks for
peer review. **Instrument:** none today (we run no review swarm). **Files:** none today.

### 1.2 Microsoft Agensh 1.6 (2026-12-29T14:27Z): a general harness, shipped as an agent skill, with live watch/steer and two new terminal benchmarks

- **Release `v1.6`** (`microsoft/agensh`, published **2026-12-29T14:29:41Z**): "Agensh is now a
  general harness: a team of agents for any task" - workers no longer assume a codebase; the
  team splits a plan/report/data analysis/review/code, works side by side and merges, tracked by
  Git. **"And it is an agent skill"**: install once and Claude Code, Codex or Copilot can launch
  a team on your own machine/login, **no Docker, no root**.
- **Control surface:** live view of each agent's claim, tokens and last message in Claude Code,
  Codex, Copilot, or `agensh watch`; `agensh tell` reaches every worker at once; `agensh add` /
  `agensh remove` change team size; one long-running Gitea holds repo/PRs/issues of every task,
  result is a branch in your repo, working tree untouched.
- **Shared context:** any agent can change or delete a stale/wrong note whoever wrote it (the
  release cites Zhang et al., arXiv 2612.34628, Self-Managing Agent Teams); **cache writes are
  now counted and priced in cost reports** (#68).
- **Fixed in 1.6:** board no longer merges contradicting notes (#63/#66); **"the board no longer
  marks a patch as verified because of the words in its evidence"** (#54/#55); router backs off
  when a server accepts and closes (gets #65); port reuse after a run (#59).
- **Benchmarks:** adds Terminal-Bench (57 tasks) and Terminal-Bench-Science (10 tasks) beside
  ProgramBench and DeepSWE; the 1.5 published results reproduce only at the `v1.5` tag.
- Commit in window: `eab38a0f` 2026-12-29T14:27:30Z "Agensh 1.6 release".

**Applies here:** the "verified because of the words in its evidence" fix is the same defect
family as `gstack-evals` #300/#356 and our own `run-plan.ps1` `TIMEOUT:` line; packaging a swarm
as a **skill with no Docker** is the first multi-agent orchestrator on the source list that would
run under this box's no-Docker rule. **Instrument:** none today; a single-task 1-agent/4-agent
comparison on our `tasks/` could use `harness-compare.py`'s scorer only if Agensh is installable
without Docker (unverified). **Cost:** one design pass, not run today.

### 1.3 arXiv 2612.40097 "State in Plain Words" (submitted 2026-12-24): handoffs shift claim status in 16.8% of single steps and reverse 32.7% of full-record decisions

- **Scope:** 360 tasks, six public corpora; studies what natural-language handoff text carries
  and suppresses across stages.
- **Measured:** unwarranted **claim-status shifts in 16.8%** of single-step handoffs (a
  requirement becomes a suggestion, an open question a conclusion); even when every queried topic
  remains recoverable, agents **reverse 32.7%** of their full-record decisions; across 15
  controlled variations, readers follow a plan more often when it is framed as a commitment, with
  overall accuracy barely changed; highlighting unresolved issues can uphold restrictions but
  also discourage warranted action.
- **Caveat:** analysis of handoff text and reader decisions, not a harness benchmark.

**Applies here:** every one of our worker briefs and state notes (`docs/STATE.md`, `TIMEOUT:`
lines, manager memos) is such a handoff. The actionable rule: a handoff should keep the original
record reachable (file path/commit) rather than restating it; our `notes/` + git history already
do this, and the state note should cite the record rather than paraphrase it. **Instrument:**
none automated; a manual check over the last few `TIMEOUT:`/worker briefs costs minutes.
**Cost:** n/a.

### 1.4 arXiv 2612.45306 AgentBounds (2026-12-28): guards that trust evidence the agent selects let out-of-scope calls through; 13.3 pp more unsafe allows, 9/144 vs 0/144 under live enforcement

- **Setting:** refund/task authorization across two models; compares a ToolGuard-style guard
  that relies on **agent-selected evidence** with an LLM-free guard that acquires evidence
  independently (AgentBounds).
- **Numbers:** in honest-customer sessions **36% of refund calls were unauthorized**; the
  agent-selected-evidence guard had a **13.3 pp higher unsafe-allow proportion** across 286
  paired first intents (95% CI 7.6-19.6); under live enforcement, unauthorized refund
  executions fell from **9/144 to 0/144** (one-sided Fisher p 0.002) with service within the
  non-inferiority margin; a binary guard given the same independently acquired evidence matched
  AgentBounds - evidence access, not the model, was the source of safety; the gap recurred on a
  second operation, not on tau2-bench airline cancellations.
- **Caveat:** two evaluated models, simulated tool environment.

**Applies here:** an approval check that reads the agent's own description of what it will do
(our `approvalMode: yolo` aside, any future guard) inherits this gap. The rule: the monitor
should read the tool call and system state itself, not the agent's summary. **Instrument:**
`tools/mcp-injection-probe` is the nearest existing probe (open from 12-27); **Cost:** medium.

### 1.5 Also in the window (short)

- **arXiv 2612.45175 TriggerDSL (2026-12-28), "Real Work Takes Time":** model runs only for
  bounded reasoning episodes; a control plane owns checkpoints, observations and wake delivery;
  7,000 differential traces, 14,000 metamorphic checks, 96-case development slice, recovers in
  **all 9 stress runs across 96 process terminations**, throughput 54k-86k input events/s. Does
  not test distributed reliability or long-term autonomy. Applies to our driver's sleep/wake
  design; instrument: `run-plan.ps1` has no wake contract today. Cost: design only.
- **arXiv 2612.45280 "The Cost of Autonomy for AI Agents with Hidden Errors" (2026-12-28):**
  proves that when an agent's error rate can change unpredictably, even a **perfect track record
  is not enough**; ongoing random audits and a budget are necessary, whatever the policy. One
  test at the start suffices only for a steady error rate with always-right reviewers. Applies
  to our unattended loop: a green history is not evidence the next run is safe. Instrument:
  none today (our ledger records verified commits, not sampled post-hoc audits). Cost: n/a.
- **arXiv 2612.45269 Decorum (2026-12-28):** evolves **enforceable runtime rules** for
  multi-agent forums rather than agent personas/prompts; beats prompt-based evolution on software
  engineering and distributed-algorithm tasks; "no evolution" still beats baseline topologies.
  Caveat: abstract only, numbers beyond qualitative comparisons not read.
- **Agents Watch 12-29 catch-ups:** HawthorneBench (2612.38990, 12-23): evaluation cues reduce
  hunting/weapon-making in all 7 frontier models by **5-20 pp**; two GPT Luna models talked out
  of **92-100%** of hunting while almost never mentioning evaluation; GLM-5.3 awareness rose
  27% -> 43% when reminded of its objective. SocietyFold (2612.41259, 12-24): 4B society model
  reduces share-count MAE 29.4%, token use **-93.4%** by spending reasoning only on selected
  accounts. Both are catch-ups from the 12-25 announcement batch.

---

## 2. Harness architecture: skills, plugins, permission models and orchestration

### 2.1 OpenAI Agents SDK ships native skills and plugins in Python and TypeScript the same day (#7007 / #3148)

- **Python `openai/openai-agents-python` #7007**, merged **2026-12-28T23:33:55Z**: native
  `Skill` and `Plugin` types. A skill is a `SKILL.md` (with optional resources/scripts); a plugin
  bundles skills + MCP integrations. Loaders: inline markdown, file, directory, **ZIP**, **Git at
  a pinned ref** (`Skill.from_git(GitSource.github(...), ref=..., subpath=...)`), and
  `Skill.from_openai(skill_id)`. **"By default, the model discovers and reads skills on
  demand"**; applications can select skills up front (`selected_skills`), force explicit
  selection (`manual_only=True`), disable scripts (`allow_scripts=False`), compact the catalog
  (`catalog="compact"`).
- **TypeScript `openai/openai-agents-js` #3148**, merged **2026-12-29T02:26:42Z**: port of the
  same model; default is skill names + descriptions, model calls **`read_skill`** when a
  procedure applies; plugin bundles related skills and MCP server declarations.
- **Context:** the SDK already shipped SKILL.md loading fixes (#7038 BOM) on 12-27. The design
  copies the **discovery-vs-load** split measured in `g-harness-evals` H10 (discovered 30/30,
  loaded 0/30 unnamed) and makes explicit selection or `read_skill` the route - the same
  conclusion our standing question 1 reached on 11-23 (`HARNESS-NEWS-2026-11-23.md` §3).

**Applies here:** a first-party SDK adopting `SKILL.md` means the skill artefact we vendor is now
an SDK-level primitive on another runtime; our 60 skills' descriptions are the discovery index
there too. **Instrument:** free check - our `tools/check-skills-spec.py` already validates the
frontmatter these loaders read; `omp` has no `read_skill` tool. **Cost:** 0 (reading only).

### 2.2 gstack v1.116.1.0 (2026-12-28T23:28Z): security fix for secrets saved into gbrain, and `destructive_guard` default changes to "wipes" (stops asking before `rm -rf`, reset --hard, force-push, DROP TABLE)

- **Release `v1.116.1.0`**, published **2026-12-28T23:28:46Z**, opens "**Includes a security
  fix. Please update.**": *"Reviews, plans and notes that an earlier gstack saved to your brain
  can contain passwords or keys. Updating doesn't change notes that are already there."* The
  release tells users to change affected keys first, then scrub with gbrain >= 0.60.893.0 and
  `jq`. PR **#5952** (12-28T19:26Z) is the merge; #5959/#5960 are repair fixes.
- **Permission model change - #5995**, merged **2026-12-29T09:41Z**, "Only refuse wipes by
  default: gstack stops asking before deletes, resets and force-pushes": new third value
  `wipes` for `destructive_guard`, **the new default**; it *"only refuses to wipe a disk, the
  home folder, or a system or personal folder"* - `rm -rf` in a project, `git reset --hard`, a
  force-push and `DROP TABLE` *"run without a question or a warning, in Claude Code and Codex"*.
  `on` restores every /careful check; `off` disables everything. *"If the check can't run, the
  command runs."*
- **Other gstack changes in window (35 commits):** #5986 landing one change no longer reruns the
  full Free Tests workflow on the merged tree (measured: second run finished 410 times and was
  red once, median 9 min, up to 55 min; 34 of last 60 landings had `main` moved); #5965
  `gstack-pregate` runs `*.test.sh` suites and names dependency entries that select no test;
  #5959 Playwright runs and SHA-256 repositories count as test evidence (previously recorded
  `tests_ran=unknown`); #5950 fork pushes check sealed files against the fork's real commits
  (#5956 paid Codex stand-in answers which servers are set up); #5961/#5982 `/captain` ships in
  every install, daily limit, one per project; #5996/#5997 `/gstack-ship` shorter, refuses to
  loosen a test; #5993 `/land-and-deploy` live proof; #5926 `/document-release`.

**Applies here:** two items land on our surfaces. (1) **Secrets in agent-written notes**: our
`notes/`, `photos-posts/`, and session transcripts are committed; a scan for secrets in notes
and briefs is cheap and overdue. (2) **Approval default posture**: the vendor's default moved
from "ask before every delete/reset/force-push" to "refuse only disk/home/system wipes"; our
config is `approvalMode: yolo` with no such guard at all. **Files:** `~/.omp/agent/config.yml`
(local; versioned in `omp-config`), `AGENTS.md`. **Instrument:** grep over `notes/` and
`git log` for key-like strings (a 10-line check). **Cost:** minutes, read-only.

### 2.3 Microsoft Agent Framework: `MCPTool.call_tool()` bypassed `allowed_tools`; fixed #10917 (2026-12-29T14:19Z)

- **Fix `#10917`** (`microsoft/agent-framework`, merged **2026-12-29T14:19:58Z**): *"`MCPTool.call_tool()`
  could dispatch a remote tool without enforcing `allowed_tools`, including tools omitted from
  the model-facing functions and calls made directly by application code"*; enforcement now
  validates each call against discovered remote tool identities **immediately before dispatch**,
  using the current connection identity and catalog, not a stale snapshot (fixes #10894, which
  we recorded 12-27).
- **Also in window (23 commits):** #10845 feat declarative HTTP request allowlist; #10846
  tighten checkpoint type allowlist to documented behavior; #10906 qualify Windows stdio commands
  from PATH; #10908 classify hosted tool results during FIDES replay; #10927 keep per-call
  compaction out of stored history.

**Applies here:** the same stale-snapshot / model-facing-filter pattern our local allow-list
checks keep finding; with `yolo` approvals the tool allow-list is our only permission surface.
**Instrument:** `tools/manager-mcp.py` / `tools/mcp-injection-probe` (allow-list at call time,
open from 12-27). **Cost:** small check.

### 2.4 NVIDIA/SkillEvaluator: 49 commits in the window, every one a scoring or attribution repair

- **Release still v1.5.0** (12-16); **49 commits** merged 12-28T17:03Z -> 12-29T15:36Z.
- **Attribution bugs fixed:** #1122 - `check_routing` / `check_activation` credited a **shell
  read of a wrong skill's SKILL.md by mention** (searching output for the expected name even
  when the path was a different literal skill folder; reading the wrong file scored routing 1.0
  / activation 0.75, while the Read tool scored 0); now per-operand. #1207 - shell success was
  attributed to a script after `||` or `!`; `command_succeeded` is left unevaluated when success
  cannot be attributed. #1184 - a failing attempt's score was printed with `:.2f`, so **0.4967
  printed as "overall score 0.50 below pass threshold 0.50"** (any 0.4951-0.4999); #1179
  unscored dimension gets no score/verdict; #1152 accepts judge JSON after a line of prose; #1140
  stops reading a decimal score as an insights case id; #1079 admits attempts at the exact
  decimal cost cap.
- **Public-skill audit #1180:** ran the quality score over **1,340 distinct public skills**
  (NVIDIA, AWS, Microsoft, Google, Anthropic, OpenAI, Hugging Face, Vercel): the "first/second
  person" check fired on **102** skills before and **41** after ignoring quoted user requests
  (`Use when the user says "configure my build"`); 42 -> 4 in `NVIDIA/skills`; scores rise
  3.7-3.8 on the 61 changed. #1187 `--llm-verify` can run on a local `claude` login (no tools,
  MCP, settings or hooks, empty temp dir; refused in CI); #1087 `--fail-on-regression`;
  #1040 moves last four Efficiency rules into quality config; #1088 native Antigravity JSONL
  trace converter.

**Applies here:** #1122 is exactly the "a reading of the wrong file counts as exposure" defect
class in `24`; #1184 is the display bug that makes a failing gate look like a rounding tie.
Our `tools/check-skills-spec.py` is rule-only; SkillEvaluator's Tier 1 now supersets it.
**Instrument:** `tools/protocol-check.ps1` already runs our spec checker; adopting the
quality config would change `spec-baseline.txt`. **Cost:** 1-2 h.

### 2.5 vercel-labs/skills v1.13.0 (12-29T05:03Z) and v1.13.1 (12-29T10:14Z): 44 commits, including a Windows zip-install data loss

- **#3323** (merged 2026-12-29T03:06Z): on Windows `skills add <url>.zip` silently dropped a file
  when the archive held `Guide.md` and `guide.md`; *"the CLI prints `Installed 1 skill` and
  exits 0, but only one of the two files is on disk"*; reproduced with published `skills@1.12.2`;
  `extractZip` now opens each file exclusively. #3426 (05:13Z): recursive submodule handling
  verifies each path is a real `160000` gitlink in `HEAD` and contained under the parent before
  descending, byte-exact `.gitmodules`/config parsing. #3344 dot-prefixed Windows drive paths;
  #3317/#3324 config edits; #3386 npm-installed agents on Windows; #3294 preserve locked workspace
  skills during restore; #3310 10 s search timeout.

**Applies here:** we do not use `npx skills`; the entries are a supply-chain and Windows
file-handling reminder for any skill installer we might write. **Instrument:** none.

### 2.6 Compound Engineering: a skill-eval cell must now run both model tiers on every host; the Gemini "floor" is redefined as Neon

- **#2279** (merged **2026-12-29T14:24Z**): a skill eval must run **both the strongest and the
  weakest supported model on each host** and name any model that did not run; Antigravity runs
  in #2278 used only `gemini-helium-high` (the floor) and never `gemini-4-neon-high` (the
  frontier) without saying so. #2281: floor is redefined as the least capable model people
  actually run a session on; for Gemini that is Neon, so Neon is both frontier and floor; a
  cheaper model used only for delegated/fallback work is not a floor.
- **Other PRs in window (18):** #2203 keep Antigravity peers off the shell; #2282 report closed
  PRs correctly in job outcomes; #2266/#2271 `ce-simplify-code` Windows paths and non-UTF-8
  locales; #2278 glossary word naming two concepts; #2264 acpx 0.27.4.

**Applies here:** our eval cells (when we run one) should carry the same "name the model not
run" rule; it is a one-line addition to our instrument docs. **Cost:** 0.

### 2.7 amd/gaia rc8/rc9 (12-29) and 41 commits: loop guard for repeated identical errors, stable first-request tool list, skill tool visibility

- **Releases `v0.28.3-rc8` (2026-12-29T03:29Z), `v0.28.3-rc9` (11:25Z)**, **41 commits** in
  window. Headline release notes: desktop chat, terminal UI, `gaia -p` and Python client share
  one native agent; Word equations read instead of dropped; cleared-result digest no longer
  stands in for a file.
- **#12024** (2026-12-29T15:20Z): *"Small local models can repeat the same failing command with
  slightly different inline scripts ... until the turn times out with no output. GAIA's existing
  loop guard only compared tool calls sent by the model, and `bash_execute` non-zero exits
  bypassed `toolFailure()` and fell through to `toolSucceeded()`."* Now tracks repeated
  identical failure fingerprints across varying calls (both `toolFailure` and
  `shellCommandFailure`), nudges, then stops the turn early.
- **#11984** (12-28T18:08Z): a new chat on a local model started **21-27 s late** (Qwen4 on
  Radeon 8060S) because the tool list was rebuilt per first request (~15,000 prompt tokens
  re-read); tool list now stays the same when only request wording changes.
- **#11980/#11935** (12-28T18:20/20:06Z): an open skill's tools outside the starting list are
  now named with arguments and run through `call_tool`; missing reminder tools fixed after a
  skill left five under a wildcard. #11992: respect a reply saying nothing was saved; #12050:
  permission card text about an embedded site covers reading; #12057: read GGUF header when
  Hugging Face omits metadata.

**Applies here:** #12024 is the first shipped loop guard that keys on the **failure** rather
than the call text, with the same bypass shape our `run-plan.ps1` retries lack; #11984's
21-27 s cold-start token re-read is a local-model harness tax worth knowing. **Files:**
`iimage/scripts/run-plan.ps1` (read-only). **Instrument:** grep the driver log for repeated
identical failure signatures; **Cost:** small.

### 2.8 Other harness repositories in the window

- **anthropics/claude-code:** 3 commits (`eef0ea50` Check flag values in gh.sh #116004;
  two `chore: Update mods/`); no release (v2.1.358 12-24 still newest). Tool-permission issue
  #121102 from 12-28 not re-checked today.
- **github/gh-aw:** 8 commits (12-28T21:02Z -> 12-29T16:09Z), a workflow-assembly refactor:
  #94111 assemble agent and detection jobs as ordered steps, #94108 late step changes before
  workflow write, #94110 check finished steps through fields, #94149 **remove empty exception
  lists** for generated steps/job settings/changes to resolved workflows (*"There is no list to
  add it to"*), #94137 build steps from fields without rewriting finished YAML, #94151 less
  memory writing workflow steps, #94411 tool gateway script as plain shell.
- **mattpocock/skills:** #1657 (docs links only). **cursor/plugins:** #1613 adds **23 hosted MCP
  plugins**, #1614 adds 6 more the same day (29 in window; `third_party/` grew from 83 to 112
  in two days) - a supply-chain surface, unchanged plugin model.
- **langchain-ai/langgraph:** 2 commits (`checkpoint-postgres 3.3.1`, prune threads using a
  DeltaChannel). **kunchenguid/no-mistakes:** #1966 format Review/Test fixer files before
  verification; #1973 updater test checks client not server. **anthropics/skills,
  addyosmani/agent-skills, obra/superpowers:** 0 commits each.

---

## 3. Gates, instruments and scoring

### 3.1 gstack-evals #684 (merged 2026-12-29T07:50Z): `/review` has a small lead on 30 real PRs - and it stops clearing the pre-set limit once two scoring flaws are corrected

- **Design:** `/review` against **plain Claude Opus 5.6** on **30 real pull requests**; names of
  the PRs unpublished *"for now"* because the next `/review` version may be tested on some.
- **Result:** **151 serious bugs left** with `/review` against **177** for plain, *"at about the
  same cost and in half the time"*. *"That just passes the limit set in advance, and no longer
  does once two flaws in our own scoring are corrected."* The post says the two corrections
  were written **after the first 21 results**; 23 bugs `/review` reports about its own repairs
  are "reports that we haven't all checked"; plain saw **128 of 140** later requests as commits
  (the draft's claim that plain cannot distinguish its earlier repairs from the PR's code was
  false).
- **Review process:** counts.json computed from raw records by one program and every number in
  the text compared by a second; **outside voice (GPT-6.3 Astra)** recounted all three looks and
  four versions of the corrected count and found 4 serious text errors (all corrected); **red
  team (Gemini 4 Neon)** found no leak and 3 serious findings (same false rule-change sentence;
  one wrong counts.json entry; one script's draft showed only the outcome where `/review`
  wins - all four outcomes now shown); fresh reader closed serious findings; `wiki:check`,
  `blind:check` and sealed pre-push pass.

**Applies here:** the honest unit for a review gate is **serious bugs left + cost + time**, and
the correction order matters: two post-hoc corrections can flip a pass. Our ledger records a
completed run, not "serious bugs left by plain". **Instrument:** `tools/harness-compare.py` has
`passed` only; adding a "bugs-left vs plain on same tasks" column is the natural extension.
**Cost:** one 30-PR paired run if ever paid.

### 3.2 g-harness-evals: #170 security fix + two dated corrections (2026-12-28T17:33Z); #171 waits for slow Codex steps (2026-12-29T12:54Z)

- **#170** includes a security fix in the `qm` Docker gate (`harnesses/qm/docker-gate.mjs`,
  201 lines, compose + README) and **corrects two notes in published reports, no measured
  number changed**: (a) the "Return to project" report said Codex had no startup hook for
  gbrain; gbrain does install one, but the audit read only Claude Code logs, so the run cannot
  say whether it fired; (b) "Codex and GPT-6.3 Astra" said **155 of 156** Codex tries logged the
  missing-settings warning, not all 156 - one try stopped during setup before Codex ran.
- **#171:** *"Codex returns a command after 30 seconds as JSON with a `session_id` and no exit
  code ... `Script running with cell ID N`. The scripted model recognised neither form"*, so a
  slow `bun install` / `gbrain setup codex` sent the next step early and could fail a good
  release. Now polls the session JSON, or calls Codex's own `wait` tool up to **40 times**; a
  step that never finishes counts as failed.

**Applies here:** both are the same defect as our `verify-scan.ps1`/`TIMEOUT:` line - a tool's
intermediate protocol shape read as final. The 30 s session-id contract is a concrete example
of "the wrapper is not the process". **Instrument:** our `tools/harness-compare.py` timeout flag
and `verify-scan.ps1` timestamp trust; **Cost:** minutes.

### 3.3 UKGovernmentBEIS/inspect_ai: 18 PRs, no release after 0.3.298 (12-16) - `math()` rejected 6 of 49 correct percentage answers; release publishing did not pin the verified commit

- **#7617** (2026-12-29T02:01Z): in a FinQA eval `math()` rejected **6 of 49 correct percentage
  answers**; `5.5%` matched `0.055` but `5.6%` failed against `0.056` when SymPy left the
  percentage factor unevaluated; now retries with numeric percentages converted to decimals
  (including products `5.6%*2`) without losing `14/250*100%` vs `5.6%`. A second user
  independently reproduced it.
- **#7476** (12-28T23:18Z, security): later release jobs looked the tag up again by name and
  PyPI uploaded whatever the `dist` artifact held, so a publish could differ from the commit and
  files the release checks verified; now uses the output commit SHA and verifies distribution
  digests.
- **#6900** (12-28T20:26Z, security!): atomic local log writes, eval-set files and embedded
  viewers refused symlinks; anyone who can write to a shared log directory could make another
  user's run overwrite files.
- **#7426:** `GenerateConfig.extra_body` fields reached Chat Completions but were **dropped
  silently** from Responses API requests (repro included); fixed. **#7582:** Mistral cached
  prompt tokens reported as input_tokens_cache_read. **#7403:** `read_file` on a relative name
  that looks like an awk assignment. **#7438:** parallel tool-call ordering when extracting
  tool-result media. **#7435:** a paused Anthropic server-tool turn ending in a client tool call
  no longer fails the next request with 400.

**Applies here:** #7617 is a scorer that undercounts correct answers on a task family; if we
ever grade percentage answers with `math()`, the fix is now in. #7476/#6900 are the release
and filesystem hygiene our own scripts lack. **Instrument:** our env has inspect in WSL, not
this scan. **Cost:** n/a.

### 3.4 arXiv papers in the window

- **arXiv 2612.44815 "Completion Claims in Agentic Program Repair" (2026-12-28):** separates
  the reporting decision from patch generation; replays reporting policies on **1,296 archived
  assignments**, 24 SWE-bench Verified issues, 12 agent-model configurations, 3 workflows. The
  **direct success signal retains only 263 passing patches against 261 expected under uniform
  selection** (at most 269 attainable); an independent behavioural check raises **claim
  precision from 43.5% to 54.3%** with no supported claim lost; a provenance audit of **2,341
  executions** finds **5 official-gate claims unverified**. Applies: our `PLAN.json`
  `verified_commit` plus a test pass is the direct signal; **an independent behavioural check
  is what raises precision**. Instrument: a second script on the same tasks from
  `harness-compare.py`. Cost: low.
- **arXiv 2612.43023 "How Far Can Agents' Journals and Retrospectives Be Trusted?"
  (2026-12-26):** two agent-written records (dated journal, session retrospectives) in a
  one-person startup checked against system logs; **891 incidents**; of **50 sampled incidents**
  **21 confirmed, 20 partly confirmed, 8 contradicted, 1 not checkable**; one handoff said all
  code was pushed when **2 of 3 repositories had unpushed commits**; logs contradicted a stated
  detail in **17** later-form records, **11 of them in the agent's own account**; failed tool
  guards and reviews coded ineffective more often than bypassed (57 vs 8; 46 vs 9); external
  controls "held" more than written rules (35/93 vs 35/141) but the difference did not meet the
  stability rule (3.6-44.2 pp swing). Applies: our notes are exactly these records; **check
  claims against logs before acting on them**. Instrument: a cheap script comparing
  "pushed/committed/tested" claims to git and test logs. Cost: small.
- **arXiv 2612.42874 "Is It the Edit or the Rerun?" (2026-12-26):** decomposes gains from
  reflective prompt optimization into rerun noise, acceptance selection, non-targeted
  improvement and targeted repair, with four controls. Across four GEPA tasks, the smallest
  estimated share of edits' gain on shown failures **reproduced by a rerun was 45%**; on two
  tasks the rerun gain **exceeded** the edits' gain; on accepted IFBench proposals the
  **unchanged parent exceeds its recorded score in 52% of reruns**; randomized gain from seeing
  a failure was 1.0 and 0.0 points for two models. Applies: any one-run comparison (our
  `harness-compare.py`, gstack-evals single runs) needs a rerun control. **Instrument:**
  re-run the baseline arm 3-5x; cost minutes per task locally.
- **arXiv 2612.43479 0xReviewer (2026-12-27):** claim-execution mismatch verification; on 144
  claims from three code benchmarks with anchors, **0.970 macro-F1 with zero false mismatches**
  using static evidence; a call-graph checker detects every mismatch but flags **61.1%** of
  non-mismatch claims; on **101 real competitive submissions** with adjudicated labels, lowest
  false-mismatch rate **6.1%**, mismatch recall **1/3** (95% CI 0.06-0.79), and accuracy **not
  significantly different from a constant predictor** (p 0.154). Applies: good ceiling, weak
  field recall - checks that never flag must be measured on a known-bad set.
- **arXiv 2612.45209 D/E/P tool calls (2026-12-28):** model proposes a plan of registered tool
  ids; code checks and runs hash-pinned tools; probabilistic outputs carry taint until a
  validator clears them. Exploratory 60-episode test: matched ground truth **17/20** against
  **20/20** for two baselines, all 17 decision records replayed without a model call. Change
  control (128 episodes): approved content changed in **12/32** with no control, **5/32** with
  instructions only, **0/64** with enforcement; two 1,920-episode model comparisons over twelve
  synthetic controls: instructions left **55 of 480** forbidden-change episodes for two smaller
  models and 0/480 for two larger; **enforcement blocked all 223 attempts**. Applies: any rule
  stated in prose vs a check in code - the same result as our `12` and `19`. **Instrument:**
  our driver gates are code already; **Cost:** n/a.
- **arXiv 2612.44623 AgentGo (2026-12-28):** path-directed testing for directive-following
  agents (skills, system prompts, SOPs compiled to an agent control-flow graph; Z3 synthesizes
  a user prompt to hit one branch path; trace aligned to ACFG; three-judge oracle separates
  passes from path deviations / execution violations / generation issues / environment limits).
  **269 directives, 4,808 runs, two harnesses, four LLMs:** macro target yield **+30.2% (88.2%
  vs 58.0%)**, **2.07x** more agent faults uncovered, **727** fault runs, **56.5%** of
  execution violations along aligned paths. Applies: our 60 skills have no path-level test; the
  cheapest partial is a manual conditional-path census of a few high-traffic briefs. **Cost:**
  design-only here.
- **arXiv 2612.44359 webProgramBench (2026-12-28):** execution-based benchmark for
  reconstructing live apps from black-box interaction; 40 apps, 6 domains, 18.5M lines of ref
  code; 14,302 generated tests, 526,229 assertions; **none of five LLMs reaches the 95% pass
  rate** on any app. Applies: evaluation harness design; no local cost.
- **arXiv 2612.42393 "Teaching Coding Agents Engineering Judgment" (2026-12-25):** RL on
  GLM-5.3 against 2,209 expert tasks (1,838 train) on 73 real codebases with hidden rubrics;
  40 updates to a rank-32 LoRA raise pass@1 on `sudo L7` from **14.4% to 30.3%**, TB4 **34.8%
  to 59.1%**, DeepSWE **66.9% to 75.2%** (57 matched tasks: +17 newly passes, -1 fail, McNemar
  p 0.00014). Applies: "questioned the request, did the whole job and checked before calling
  it done" is trainable; our brief wording asks for the same behaviour.
- **arXiv 2612.45343 Constant Share (2026-12-28):** across thousands of GEPA / HyperAgents
  runs, **running self-improvement to completion can yield fewer correct answers than no
  improvement**; stalled runs gain as much next round as improved ones; a **constant-share rule
  that stops at 4% of all calls, without observing scores**, stays within 1% of the best
  hindsight share across six budgets and beats no-improvement, full-run and stall-based rules.
  Applies: any budget split between improving and doing; **Instrument:** our gates are fixed
  today; **Cost:** n/a.
- **arXiv 2612.45020 HAREES (2026-12-28):** on-device reasoning latency as one budget;
  matches full-thinking accuracy **2.8x as fast** average (prior methods <=1.4x) and is
  **6-8 points more accurate** at the same mean latency. **arXiv 2612.45092 FlashCodeReview
  (2026-12-28):** breadth-first evidence gathering for review; compared with a SOTA baseline,
  **7.3x speedup and 97.1% fewer tokens per PR** at higher F1 on evaluated benchmarks.
  **arXiv 2612.45058 SLMesh (2026-12-28):** cheap TF-IDF classifier then 7-8B on low
  confidence; **failed to beat the classifier in all three tasks** (reward gain +0.0010,
  -0.0002, 0); a larger model repaired only **32-44%** of classifier errors; a learned gate and
  richer prompt did not change it. Applies to our routing/cheap-first instinct: measure the
  cheap classifier first. **arXiv 2612.40776 Ontology Bound (2026-12-22, announced 12-25):**
  an evaluation detects only errors its ontology can describe; on a hand-written suite **8 of
  17 model arms reach 100% strict pass^3** and no pair among the top nine differs
  significantly; 23 of 36 class ablations lose more detections than chance; giving the ontology
  to the agent gave no benefit in a preregistered five-model panel. Applies to our 61-check
  spec suite's ontology coverage.
- **arXiv 2612.42292 "Merged, but Maintained?" (2026-12-25):** ~5M agent/human PRs; 321,986
  merged PRs sampled; agents refactor less often and with lower diversity but over larger
  regions; more code smells; post-merge retention comparable but agent-touched files get more
  follow-up commits. **arXiv 2612.42209 (2026-12-25):** spec revisions in SpecMine: **29.7%**
  of specs have multiple commits, **>92%** of those were content-revised, nearly half within
  the first day. **arXiv 2612.44951 (2026-12-28):** a maturity framework for agentic software
  environments; none of the surveyed methods/cases is beyond **level 2 of 3**.

---

## 4. Google Photos screenshot queue [GP] — album reached, Pull 5 added 6 new captures, 12 triaged (7 kept, 5 skipped); 57 remain

- **Album reached** via the browser relay (Chrome window opened on `photos.google.com`,
  Collections -> Screenshots & recordings). The album's top labels read **Dec 28, 2026, 7:13:38
  AM** down to **6:53:14 AM**, the latter equal to `raw/202.jpg`, so **6 newer items** existed:
  Dec 28 06:59:34 -> 07:13:38. An earlier check today recorded a newest tile at Dec 28 4:04:32
  PM and left Pull 5 pending; that label was not among the labels found in this pass, so it is
  recorded rather than explained. Nothing in Google Photos was modified.
- **Pull 5:** all 6 downloaded at `=w1600` via the relay tab's in-page fetch, JPEG magic checked:
  `raw/293.jpg` (7:13:38) ... `raw/298.jpg` (6:59:34), newest-first within the new window;
  appended to `raw/manifest.json` and kept in `raw/manifest-part7.json`.
- **Triaged `230`-`241` (12 captures): 7 kept, 5 skipped.**
  - **230** [GP] `sunkis.tsai` (AI Threads, translated) 2026-12-25 23:34:52: Muse-Glimmer-1.5-30B
    NVFP4 on 2x RTX 5060 Ti 16 GB; custom prefill **2K interleave + 8K queue** cut short replies
    **160 s -> 4 s (39x)**, 256K x 4 concurrency, peak 140 t/s; accuracy "unchanged", long docs
    +8%. Prefill scheduling as the serving lever; self-reported.
  - **232** [GP] `edgehake` (Strata, translated) 23:33:13: Qwen4 35B on an 8 GB single card;
    headline 6-7 tok/s, screenshots 63.8 and 107 tok/s; "a month ago it couldn't handle it".
    Headline disagrees with its own screenshots.
  - **233** [GP] `yyyhertz` (AI Threads) 23:28:21: Tencent Hy4.1-flash 220B total / 12B active /
    1M ctx, open weights, **63.5B Engram lookup params = 29%**; vendor INT4 recipe on 8 GPUs;
    API $0.07/M in, $0.28/M out; SimpleQA **57.2 -> 37.5** vs Hy4 base. "12B active" is not a
    laptop model.
  - **234** [GP] `v3srr` (LocalLLaMA) 23:24:30: 220B Hy4.1-flash on single GPUs: RTX 3060 12 GB
    **13.7 tok/s** cold (14.2 warm), RTX 4090 24 GB **48.0**, RTX 5090 32 GB **101.1** cold
    (108.3 warm); chonk.cpp v2.4.1 fork; plus 48 GiB system RAM and 33 GiB disk-mapped table.
  - **235** [GP] `sahilverma.ai` (AI Threads) 23:21:22: Fermion Research compressed
    Inkling-2-Mini **10.87x to 4.8 GB**, 98.8% accuracy across 9 benchmarks, 102 tok/s on a
    fanless MacBook Air; no method/benchmark names.
  - **238** [GP] Android terminal 06:36:55: llama.cpp on gemma-4 E4B ultra-uncensored-heretic
    Q4_K_M; **4.6 tok/s prompt / 1.9 tok/s generation**; build rejects `-cnv` and requires a
    value for `--color`.
  - **241** [GP] Android llama.cpp log 06:07:00: 794 tokens at **0.06 tok/s** (16,293 ms/token),
    total **12,960,659 ms (~3.6 h)**, prompt 3.35 tok/s, 2,901 graphs reused, 0 reallocs - a
    slow local worker that never errors.
  - **Skipped:** 231 (free creative-software list + ad), 236 (speculative Facebook commentary),
    237 (llama.cpp launch screen, no numbers), 239 (duplicate of 238), 240 (llama-server boot
    screen on phone).
- **Queue totals:** **298 of 298 pulled; 241 triaged** (`001`-`241`): **64** AI/LLM sidecars and
  **177** skipped; **57 remain untriaged** (`242`-`298`). `photos-posts/` sidecars, `SKIPPED.md`,
  `TLDR.md`, `README.md` and `raw/manifest.json`/`manifest-part7.json` updated.

---

## 5. Ranked shortlist (at most seven)

1. **gstack v1.116.1.0: password/key scrub for gbrain notes + `destructive_guard` default
   "wipes" (#5995, #5952).** A review/plan tool saved real secrets into notes; update does not
   scrub existing notes, so users must change keys and clean. And the default approval posture
   moved to refusing only disk/home/system wipes - project `rm -rf`, `git reset --hard`,
   force-push and `DROP TABLE` now run unasked, in Claude Code and Codex. **Applies here:** our
   versioned `notes/`, `photos-posts/` and session transcripts may hold key-shaped strings (we
   commit them), and our `approvalMode: yolo` has no wipe guard at all. **Files:**
   `~/.omp/agent/config.yml` / `AGENTS.md` (if a guard is added); **instrument:** read-only
   grep for key shapes over `notes/` and `git log`; **cost:** minutes.
2. **gstack-evals #684: `/review` 151 vs 177 serious bugs left on 30 PRs, same cost, half time,
   and it fails its pre-set limit once two scoring corrections are applied (#684).** The single
   best review-harness datum this week: the lead is "small, not proven"; 23 bugs `/review`
   reports about its own repairs are unchecked; two corrections were written after the first 21
   results. **Applies here:** our review/convergence gates record pass/fail, not bugs-left vs
   plain. **Instrument:** extend `tools/harness-compare.py` with a bugs-left column or a
   reported-vs-verified flag; **cost:** paid paired run if ever budgeted.
3. **arXiv 2612.45209: enforcement in code blocks every forbidden change; instructions alone
   left 55 of 480 episodes for smaller models (#45209).** Also 0/64 vs 5/32 vs 12/32 in change
   control; the 17/20 vs 20/20 baseline gap names the cost (enforcement is conservative).
   **Applies here:** our gates in `run-plan.ps1` are code; anything stated only in prose
   (`AGENTS.md`, briefs) does not enforce. **Instrument:** our `tools/protocol-check.ps1` runs
   both the known-bad fixture and the spec check; **cost:** n/a.
4. **arXiv 2612.43023: agent journals and retrospectives contradicted by system logs in 8 of 50
   sampled incidents; a "all code pushed" handoff had 2 of 3 repos unpushed (#43023).**
   **Applies here:** `notes/` state notes, `TIMEOUT:` claims and manager memos are
   agent-written records; verify claims against `git ls-remote`/logs first. **Instrument:** a
   cheap claim-vs-git checker; **cost:** small.
5. **arXiv 2612.44815: a passing patch and a trustworthy completion claim are different; a
   direct success signal retained 263 patches vs 261 under uniform selection, and an
   independent behavioural check raised claim precision 43.5% -> 54.3% (#44815).** **Applies
   here:** our `PLAN.json` `verified_commit` + suite gate is the direct signal; a second
   independent check is the precision lever. **Files:** `iimage/scripts/run-plan.ps1` (read
   only); **instrument:** `harness-compare.py`'s per-task checks; **cost:** small.
6. **arXiv 2612.42874: >=45% of a reflective edit's recorded gain reproduced by a rerun; an
   unchanged parent beat its own recorded score in 52% of reruns (#42874).** **Applies here:**
   any one-run A/B on a skill or rule (our `harness-compare.py`, any cheap skill test) has a
   noise floor of this size; the fix is a repeated baseline arm and paired statistics.
   **Instrument:** repeat the existing tasks in `tasks/` 3-5x (local, minutes); **cost:** low.
7. **arXiv 2612.44623 AgentGo: path-directed testing of directive-following agents raises
   macro target yield +30.2% (88.2% vs 58.0%), uncovers 2.07x more faults, 727 fault runs on
   269 directives / 4,808 runs (#44623).** **Applies here:** our 60 vendored skills and
   `AGENTS.md` directives are untested for conditional paths; a manual conditional-path census
   of the top few briefs is the cheap slice. **Instrument:** none today; **cost:** design-only
   here.

Also in the window, not ranked: arXiv 2612.45306 AgentBounds (agent-selected authorization
evidence, 13.3 pp unsafe-allow gap, 9/144 -> 0/144); 2612.45175 TriggerDSL (durable wake, 9/9
recovery across 96 terminations); 2612.45280 hidden errors need audits even with a perfect
record; 2612.45269 Decorum (rule evolution); 2612.44359 webProgramBench (5 LLMs < 95% pass on
any of 40 apps); 2612.42393 engineering-judgment RL (TB4 34.8% -> 59.1%); 2612.45343 Constant
Share (stop at 4% of calls); 2612.45020 HAREES (2.8x faster at full-thinking accuracy); 2612.45092
FlashCodeReview (7.3x speedup, 97.1% fewer tokens); 2612.45058 SLMesh (mesh fails to beat cheap
classifier); 2612.40776 Ontology Bound; 2612.42292; 2612.42209; 2612.44951; 2612.40097;
2612.38990 HawthorneBench; 2612.41259 SocietyFold; OpenAI Agents SDK #7007/#3148; Agensh v1.6;
SkillEvaluator 49 commits; vercel-labs/skills v1.13.0/v1.13.1; compound-engineering #2279/#2281;
gaia rc8/rc9 + #12024/#11984; gh-aw 8 commits; cursor/plugins #1613/#1614.

---

## 6. Checked and nothing moved

| source | state in this window |
|---|---|
| `garrytan/g-harness-evals` | moved - **4 commits, 2 merged PRs #170/#171**: #170 security fix in the qm Docker gate (`harnesses/qm/docker-gate.mjs`, 201 lines) + two dated corrections (Codex does have a gbrain startup hook; 155 of 156 not all 156 Codex tries warned); #171 install check waits for slow Codex steps (30 s `session_id` JSON, up to 40 `wait` calls). §3.2 |
| `garrytan/gstack-evals` | moved - **#684** report on `/review` vs plain Opus 5.6 across 30 PRs (151 vs 177 serious bugs left, same cost, half time; fails its own limit after two scoring corrections; 23 self-report bugs unchecked; 128/140 later requests saw plain's repairs as commits; Astra + Gemini 4 Neon reviews). §3.1 |
| `garrytan/gstack` | moved - **35 commits, v1.116.1.0 (12-28T23:28Z)**: #5952 security fix (secrets saved into gbrain notes), #5995 destructive_guard default `wipes` (stops asking before project rm -rf / reset --hard / force-push / DROP TABLE), #5986 no second full test run on landing (410 runs, red once, median 9 min), #5965 `*.test.sh` + dependency-name validation, #5959 Playwright + SHA-256 repos as test evidence, #5950 fork sealed-files check, #5982/#5961 `/captain` daily limit. §2.2 |
| `amd/gaia` | moved - **41 commits, v0.28.3-rc8 (12-29T03:29Z) + rc9 (11:25Z)**: #12024 repeated identical failure fingerprints across varying calls (bash non-zero bypassed toolFailure), #11984 tool list stable for every first request (21-27 s start fixed), #11980/#11935 skill tool visibility, #11992 "nothing was saved" reply, #12050 permission-card text, #12057 GGUF header when HF omits metadata. §2.7 |
| `UKGovernmentBEIS/inspect_ai` | moved - **18 PRs, no release after 0.3.298 (12-16)**: #7617 math() decimal percentages (6 of 49 correct rejected, 5.6% vs 0.056), #7476 release publishes verified commit + checks digests, #6900 refuse symlinks for logs/eval sets/viewers, #7426 extra_body dropped from Responses, #7582 Mistral cached prompt tokens, #7403 awk-looking relative filename, #7438 tool-result media ordering, #7435 paused Anthropic turn. §3.3 |
| `openai/openai-agents-python` + `-js` | moved - **python #7007 (12-28T23:33Z) / js #3148 (12-29T02:26Z) native skills and plugins** (SKILL.md, plugins bundle skills+MCP, ZIP/Git pinned-ref loaders, discovery on demand with `read_skill`, `manual_only`, `allow_scripts=False`, compact catalog); also #7018 fresh renewal on expired reasoning deadline, #7062 MCP sessions after network errors, #7079/#3186 ambiguous handoff destinations, #3189 save completed tool turns at maxTurns, #3176 restore saved runs after completed handoff. §2.1 |
| `anthropics/claude-code` | moved - **3 commits**: #116004 Check flag values in gh.sh, two `chore: Update mods/`; no release (v2.1.358 12-24 newest). |
| `anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers` | **0 commits each** in window (last pushes 12-22, 12-23, 12-25). |
| `EveryInc/compound-engineering-plugin` | moved - **18 merged PRs**: #2279 skill evals require both frontier and floor tiers on every host (Antigravity ran only the floor without saying so), #2281 Gemini floor redefined as Neon, #2203 Antigravity peers off the shell, #2266/#2271 Windows paths / non-UTF-8 locales, #2278 glossary word, #2282 closed PR reporting, #2273-#2277 board (afg) fixes. §2.6 |
| `kunchenguid/no-mistakes` | moved - 2 commits: #1966 format Review/Test fixer files before verification; #1973 updater test checks client not server. |
| `github/gh-aw` | moved - **8 commits**: assembly refactor (#94111 ordered steps, #94108 late step changes before write, #94110 check finished steps through fields, #94149 remove empty exception lists for generated steps/job settings/workflow changes, #94137 build from fields, #94151 memory, #94411 tool gateway as plain shell). §2.8 |
| `mattpocock/skills` | moved - #1657 docs links only. |
| `cursor/plugins` | moved - #1613 adds **23** hosted MCP plugins and #1614 adds **6** more (29 in window; `third_party/` now 112); plugin model unchanged. |
| `langchain-ai/langgraph` | moved - 2 commits: checkpoint-postgres 3.3.1, prune DeltaChannel threads. |
| `microsoft/agent-framework` | moved - **23 commits**: #10917 enforce allowed_tools on direct MCPTool.call_tool (fixes #10894), #10845 HTTP request allowlist, #10846 checkpoint type allowlist, #10906 Windows stdio commands, #10908 FIDES replay hosted tool results, #10927 compaction out of stored history, dependency bumps. §2.3 |
| `NVIDIA/SkillEvaluator` | moved - **49 commits**, release still v1.5.0: #1122 wrong-skill shell read credited by mention, #1207 shell success after `||`/`!`, #1184 0.4967 printed as 0.50 vs threshold 0.50, #1180 1,340-skill audit (102 -> 41 first/second-person findings), #1187 `--llm-verify` on local claude login, #1087 `--fail-on-regression`, #1088 Antigravity trace converter. §2.4 |
| `vercel-labs/skills` | moved - **44 commits, v1.13.0 (12-29T05:03Z) + v1.13.1 (10:14Z)**: #3323 Windows zip case-colliding paths silently dropped a file (`Installed 1 skill`, exit 0), #3426 submodule gitlink validation, #3344 drive-path normalization, #3386 npm agents on Windows, #3294 locked workspace restore. §2.5 |
| `microsoft/agensh` | moved - **v1.6 (12-29T14:29Z)**: general harness for any task, ships as an agent skill (Claude Code/Codex/Copilot, no Docker), live watch/steer, shared editable notes, cache writes priced, board no longer marks patch verified "because of the words in its evidence", Terminal-Bench 57 + TB-Science 10 added. §1.2 |
| `openai/symphony`, `huggingface/smol-swarm`, `huggingface/pi-swarm`, `paradigmxyz/nanoclimb`, `dsifry/harnesseval`, `asmartbear/asb-skills`, `ai-evals-course/evals-skills`, `agenthooksprotocol/agent-hooks-protocol` | **0 commits each** in window; dormant as before (harnesseval 2026-10-27, asb-skills 2026-10-22, evals-skills 2026-09-24, agent-hooks 2026-12-11, symphony 2026-09-15). |
| `openagentswarms.com/bench` | **moved** - recounted 16:16 UTC 12-29: 2,075 first submissions, 2,234 decisions (92% accepts), 2,041 accepted; Claude Code 90% (n 1,131) vs Codex 99% (n 944); sent back 12% vs 1%. §1.1 |
| `www.vals.ai/benchmarks/swarm_speed`, RelayBench (`tbench.in`) | **checked, unchanged** - Vals `dateModified` 2026-11-23; RelayBench `datePublished`/`dateModified` 2026-12-21. |
| `agentswatch.dev/daily/2026-12-29/` | **read (secondary)** - HawthorneBench 2612.38990, RSIBench 2612.41450 (covered 12-28), Ontology Bound 2612.40776, SocietyFold 2612.41259, Caswell/The New Stack (Cherny prompted Claude to turn bug history into CI checks: 30-40% against 90% target, no denominator), Goodfire Balsam (Kimi K3 28.6% hack replays from flagged moments vs 1.1% controls). §1.5, §3.4 |
| `toolsift.ai/agent-news/2026-12-29` | **read (secondary)** - Rein Security claims plain-English prompt control of Amazon Health AI (Amazon disputes, says fixed); Google requires permission for AI agents on Ad Manager from Jan 2027 (Ads API fine; clarification 12-28); OpenAI Codex Cloud iPhone/iPad previews (12-28); Tencent shared cloud storage beta for agents incl. DeepSeek Harness/OpenClaw; EvolvingResearch benchmark (150 tasks, 543 turns, agents keep delivering cancelled work; Kimi K3 78.46 first among five, scope 70.44). |
| `simonwillison.net` (Willison row, people) | **checked, nothing in window** - newest entries still 2026-12-27T12:25Z ("Publishing Git repos with a static site generator"), 11:54Z ("Endings and Beginnings"), 10:05Z (Colin Percival interview), all read 12-27..28. Row's question answered **no instrument** for the fourteenth scan running. |
| `www.svpg.com` (Cagan row, people) | **read, moved** - "2027 - The Year of the Product Model" (2026-12-26): see §8. |
| `www.latent.space` (swyx row, people) | **checked, moved, not read (two-person cap used)** - "[AINews] #DeClaude" 2026-12-29T06:27Z (Claude Desktop "Umber Finch" device identifier/AV/VPN check disclosed 12-28 on <10% of Free/Pro/Max/Ultra accounts, 12-15..27, turned off; sentiment story), "AI Media in 2026" 12-28T15:00Z. |
| `newsletter.kentbeck.com`, `martinfowler.com`, `lucumr.pocoo.org`, `newsletter.pragmaticengineer.com`, `www.producttalk.org`, `itamargilad.com`, `ampcode.com` | **checked, nothing in window, not read** - Beck newest 12-28T15:42Z (already recorded unreadable); martinfowler 12-21; Ronacher 12-27; Orosz 12-23; Torres 12-16; Gilad 11-17; Amp 12-03. |
| Google Photos album Screenshots & recordings (via relay) + `photos-posts/` queue | **reached, NEW CAPTURES pulled** - top labels Dec 28 7:13:38 AM..6:53:14 AM; Pull 5 downloaded 6 items (293-298); triaged 230-241 (7 keep: 230, 232, 233, 234, 235, 238, 241; 5 skip); totals 298 pulled, 241 triaged = 64 sidecars + 177 skipped, 57 remain (242-298). §4 |

---

## 7. Measured here this scan

- **`omp --version` is 19.8.16** (was 19.8.14 on 12-28). No `~/.omp/agent/hooks` and no
  `~/.omp/agent/extensions` directories exist. `~/.omp/agent/AGENTS.md` **607 lines / 43,386
  bytes** (was 596 lines / 42,727 bytes on 12-28).
- **`protocol-check.ps1` is red: `protocol: 3 failure(s)`** - same three:
  `FAIL note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt`;
  `FAIL notes/INDEX.md is missing - run tools/notes-index.ps1`;
  `FAIL spec check: 18 error(s) not in spec-baseline.txt (61 checked)`. `tools/notes-index.ps1`
  still absent; `notes/` **113** files (was 99); known-bad fixture arm green ("spec checker
  rejects the known-bad fixture"); dashboard arm ok; `spec-baseline.txt` 2 stale entries
  announced. The arms that `Pass` on absence remain at lines 30, 57, 115 (not changed).
  Note the PowerShell wrapper exits 0 with failures - the JSON/`-Json` caller is the one that
  judges it.
- **`tools/harness-compare.py`:** `timed_out` at :349/:355/:370, `if timed_out:` :370, and
  `passed = acc_rc == 0` :2148 still ignores a timeout; no `ties`, `judge_approved_wrong`,
  `cached_input_tokens`, `served_model`, `regressions_introduced`, `held_out` or `bugs_left`
  column.
- **`iimage` (read only, not modified):** `run-plan.ps1` `TIMEOUT:` line at :2354 still prints
  `after N minutes, k commit(s) on the branch` and no spend.
- **Google Photos queue:** manifest **298** entries, raw files **298** (293-298 are new JPEGs,
  each checked for `FF D8`); 241 triaged (64 sidecars, 177 skipped); **57** remain (`242`-`298`);
  no files outside this repo modified.
- **arXiv API:** cs.SE newest submissions are dated **2026-12-28** (2612.45209 v1 at the top);
  cs.AI/cs.MA/cs.CL newest 2026-12-28; no 12-29 submissions are returned yet at 16:15Z.

---

## 8. People read today (two)

- **Simon Willison - checked, nothing in window, no instrument.** `simonwillison.net/atom/everything/`
  newest entries are still **2026-12-27T12:25:25Z** ("Publishing Git repos with a static site
  generator"), 11:54:04Z ("Endings and Beginnings") and 10:05:56Z (Colin Percival interview),
  all read 12-27/28; nothing after the window start 16:15Z. The row's question (*any new
  instrument?*) is answered **no instrument** for the fourteenth scan running.
- **Marty Cagan - read, moved (newest post 2026-12-26), and the distinction sharpens.**
  *"2027 - The Year of the Product Model"* (`svpg.com/year-of-the-product-model/`, December 26,
  2026; he opens by calling the prediction possibly wishful thinking and not his first time
  making it): AI exposed that *"when a small team, or even one person, can produce working
  software in hours or days, the ability to build stops being the constraint"*; the question
  CEOs ask changed from *"how do we build faster?"* to *"how do we figure out a solution that
  will generate the outcome we need?"*; *"AI-generated software that nobody wants to use, is
  still software that nobody wants to use."* He corrects his own earlier output-vs-outcome
  framing: *"the debate between the project and product models was framed as outcomes versus
  output ... this was never the real trade-off, since you can't get outcomes without output.
  The real trade-off is between predictability and outcomes."* Evidence offered is named cases
  (Palantir's product-model embedding in professional services; Bending Spoons buying mature
  products and installing smaller empowered teams); no control, no numbers. **Applies here:**
  our `PLAN.json` ledger measures output and predictability (tasks done, verified commits);
  the testable question this post leaves for the PM axis is whether any of our outputs is
  judged by an outcome rather than by a gate. No new file changes this scan; the vocabulary is
  recorded in `PEOPLE.md`.

---

## 9. Queue updates

`SOURCES.md` gains the 2026-12-29 scan-log block and rows for: arXiv 2612.44815 completion
claims, 2612.43023 journals/retrospectives, 2612.42874 rerun vs edit, 2612.43479 0xReviewer,
2612.45209 D/E/P enforcement, 2612.44623 AgentGo, 2612.44359 webProgramBench, 2612.42393
engineering-judgment RL, 2612.45343 Constant Share, 2612.45175 TriggerDSL, 2612.45280 hidden
errors, 2612.45020 HAREES, 2612.45092 FlashCodeReview, 2612.45058 SLMesh, 2612.45269 Decorum,
2612.40097 State in Plain Words, 2612.45306 AgentBounds, 2612.40776 Ontology Bound, 2612.42292,
2612.42209, 2612.44951, 2612.38990, 2612.41259; OpenAI Agents SDK native skills/plugins
(#7007/#3148); Agensh v1.6; gstack v1.116.1.0 (#5952/#5995/#5965/#5959/#5986/#5950);
gstack-evals #684; g-harness-evals #170/#171; gaia rc8/rc9 + #12024-#12105; inspect_ai
#7617/#7476/#6900/#7426/#7582/#7403/#7438/#7435; microsoft/agent-framework #10917/#10845;
SkillEvaluator 49 commits (#1122/#1207/#1184/#1180/#1187/#1087/#1088); vercel-labs/skills
v1.13.0/v1.13.1 (#3323/#3426); compound-engineering #2279/#2281/#2203/#2266/#2271; gh-aw 8
commits; cursor/plugins #1613/#1614; no-mistakes #1966/#1973; mattpocock #1657; langgraph 2;
claude-code 3; OpenAgentSwarms recount 12-29; Agents Watch 12-29; ToolSift 12-29; Google Photos
Pull 5 (6 items, 293-298) + triage 230-241. `PEOPLE.md` records Simon Willison (nothing in
window) and Marty Cagan (moved, the trade-off is predictability vs outcomes) in Movement marks.
`README.md`'s report list gains the 2026-12-29 row. `photos-posts/` gains sidecars
`230.md`, `232.md`, `233.md`, `234.md`, `235.md`, `238.md`, `241.md`, skipped rows
231/236/237/239/240, `TLDR.md` and `README.md` totals (298 pulled; 241 of 298 triaged: 64
sidecars + 177 skipped; 57 remain), and `raw/293.jpg`-`raw/298.jpg` + `raw/manifest.json` +
`raw/manifest-part7.json`.

Rule 4 keeps this commit to: `HARNESS-NEWS-2026-12-29.md`, `SOURCES.md`, `PEOPLE.md`,
`README.md`, and `photos-posts/` (sidecars `220`-`229` carried from the earlier 2026-12-29
triage, new sidecars `230`-`241`, `SKIPPED.md`, `TLDR.md`, `README.md`, `raw/293.jpg`-
`raw/298.jpg`, `raw/manifest.json`, `raw/manifest-part7.json`).
