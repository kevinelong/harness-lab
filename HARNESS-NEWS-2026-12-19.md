# HARNESS-NEWS-2026-12-19 — a $75k swarm study finds relays beat solos and swarms (fresh context, best artifact only), single-agent systems match multi-agent on new models, and a skill-followed ritual moved resolution +0.6 points

**Scanned 2026-12-19**, window = `2026-12-18T14:40Z` -> `2026-12-19T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` over `garrytan/g-harness-evals`, `garrytan/gstack-evals`,
`garrytan/gstack`, `UKGovernmentBEIS/inspect_ai`, `amd/gaia`, `EveryInc/compound-engineering-plugin`,
`mattpocock/skills`, `kunchenguid/no-mistakes`, `cursor/plugins`, `vercel-labs/skills`,
`addyosmani/agent-skills`, `anthropics/skills`, `obra/superpowers`, `dsifry/harnesseval`,
`asmartbear/asb-skills`, `ai-evals-course/evals-skills`, `agenthooksprotocol/agent-hooks-protocol`,
`microsoft/agent-framework`, `langchain-ai/langgraph`, `langchain-ai/langchain`,
`openai/openai-agents-python`, `openai/openai-agents-js`, `github/gh-aw`, `openai/symphony`,
`microsoft/agensh`, `bespokelabsai/multi-agent-coordination-bench`, `KaituoZhang/AsynCodeBench`,
`paradigmxyz/nanoclimb`, `huggingface/smol-swarm`, `huggingface/pi-swarm`,
`anthropics/claude-code`; `curl` over feeds (`simonwillison.net`, `newsletter.pragmaticengineer.com`,
`www.latent.space`, `newsletter.kentbeck.com`, `www.producttalk.org`, `martinfowler.com`,
`lucumr.pocoo.org`, `www.svpg.com`, `itamargilad.com`, `www.lennysnewsletter.com`,
`ampcode.com`); `omp --version`; `git -C` `rev-parse`/`status` on the three vendor trees and `iimage`;
`python` reading `C:/Users/kevin/iimage/docs/PLAN.json` and `logs/plan-*.log`;
`powershell -NoProfile -File tools/protocol-check.ps1` (plain and `-Json`);
`python tools/check-skills-spec.py --json`; `wc`/`ls`/`grep`. Nothing outside this repository was
modified; no temporary files were left here.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our
gate could not fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11`
(an eval's images leaked the answer), `12` (three of four stages stopped for supply), `13` (a router cost
29.7% more), `14` (two harnesses found the gate defect), `15` (our gate passes on a repo with no
instruments), `16` (the enforcement point lost to prose), `17` (a plain request beat the chain), `18` (the
described route measured 0 of 60), `19` (the route is a line before the turn), `20` (the route improved,
the outcome did not), `21` (the front page lost the claim), `22` (an ordering description over-fires), `23`
(a helper's refusal scored as non-exposure), `24` (the repair ran in 104 of 104 and named fewer flaws),
`25` (every judged number rested on model-made labels), `26` (a skill was deleted on its own numbers), `27`
(the shootout shipped), `28` (an eval stopped for supply), `29` (a refusal on HTTP 200 read as an ordinary
reply), `30` (a correct refusal with the wrong blast radius), `01` (an eval stopped because the procedure
"didn't run"), `02` (the routing hook went opt-in), `03` (the kept hook was dropped; notes beat memory by
41 points), `04` (a budget guard censored 104 of 150 runs), `05` (the control corpus, not the judge,
withheld the verdict), `06` (a deterministic grader on a matched plain arm turned INCONCLUSIVE into KEEP),
`07` (one completion gate needed five false-block repairs), `08` (a safety hook never read its input), `10`
(the enforcement point went default-off), `11` (a diff guard published its corpus), `12` (an all-skipped
run counted as a pass; the control arm loaded `AGENTS.md`), `13` (the stacked harness cost 51% more; our
own comparison hands every arm the answer key), `14` (a curated lessons file beat every memory layer; a
zero-token reconciler tied orchestration; the shipping study stopped at Stage-0), `15` (a cross-family
stop-gate observer cost 1.26x per solve; a review ablation stopped at Stage-0 with a 20% severe false
clear; an instruction-file audit shipped), `16` (a skill description cut to 240 characters lost the line
that routed the skill; review-convergence shipped read-only; one unreadable record no longer stopped the
other evals being checked), `17` (a crashed run could recreate its own spend ledger; convergence review
is unbounded by default; the 240-character trigger check landed and flags 18 of 61 descriptions), `18`
(agent teams buy time at 3x tokens and gained at most +3 points on their own; on an equal 96-hour budget
16 agents held the frontier against one long run; gstack metered live review spend and removed its default
runaway ceilings).

Pages read first-hand, one per claim family below:
https://www.paradigm.xyz/writing/swarm-scaling-laws ,
https://arxiv.org/abs/2612.28759 ,
https://arxiv.org/abs/2612.29306 ,
https://arxiv.org/abs/2612.27331 ,
https://arxiv.org/abs/2612.26833 ,
https://huggingface.co/blog/smolswarm ,
https://agentswatch.dev/daily/2026-12-18/ ,
https://agentswatch.dev/daily/2026-12-19/ ,
https://www.bytewoops.com/en/stories/smolswarm-makes-small-agent-teams-far-more-token-efficient-on-math-but-only-math-has-been-tested ,
https://clauday.com/article/0296c6f4-8c82-47c8-b7cd-598e6dc893af ,
https://heystax.ai/blog/the-skill-ran-that-does-not-mean-it-helped ,
https://www.hiddenlogiclab.com/reviews/agent-eval-loop ,
https://claude.dev/blog/unhobbling-agent-harnesses/ ,
https://claude.dev/blog/rethinking-claude-code-best-practices ,
https://cayu.ai/insights/which-harness-parts-to-keep ,
https://darkfactory.dev/news/2026-12-18-extra-2 ,
https://agentdelta.com.au/blog/claude-code-2-1-345-auto-mode-skill-hooks-sandboxed-bash ,
https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/ ,
https://appdevelopermagazine.com/harnessagent-v2-adds-durable-execution/ ,
https://www.startuphub.ai/ai-news/ai-research/2026/microsoft-s-agensh-puts-1-024-agents-on-one-task ,
https://latent.space/p/atlassian/ ,
https://github.com/garrytan/g-harness-evals/pull/95 ,
https://github.com/garrytan/gstack-evals/pull/626 ,
https://github.com/garrytan/gstack/releases/tag/v1.113.1.0 ,
https://github.com/garrytan/gstack/pull/5642 ,
https://github.com/garrytan/gstack/pull/5643 ,
https://github.com/garrytan/gstack/pull/5644 ,
https://github.com/garrytan/gstack/pull/5631 ,
https://github.com/garrytan/gstack/pull/5627 ,
https://github.com/garrytan/gstack/pull/5633 ,
https://github.com/garrytan/gstack/pull/5621 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7363 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7470 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7430 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7464 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7472 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7449 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6548 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7463 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7473 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7410 ,
https://github.com/amd/gaia/releases/tag/v0.28.1 ,
https://github.com/amd/gaia/pull/11088 ,
https://github.com/amd/gaia/pull/11057 ,
https://github.com/amd/gaia/pull/11082 ,
https://github.com/amd/gaia/pull/11036 ,
https://github.com/amd/gaia/pull/11013 ,
https://github.com/amd/gaia/pull/11092 ,
https://github.com/amd/gaia/pull/11095 ,
https://github.com/microsoft/agent-framework/pull/10829 ,
https://github.com/microsoft/agent-framework/pull/10828 ,
https://github.com/microsoft/agent-framework/pull/10835 ,
https://github.com/openai/openai-agents-python/pull/6642 ,
https://github.com/openai/openai-agents-python/pull/6778 ,
https://github.com/openai/openai-agents-python/pull/6670 ,
https://github.com/openai/openai-agents-js/pull/2973 ,
https://github.com/openai/openai-agents-js/pull/2971 ,
https://github.com/github/gh-aw/pull/90190 ,
https://github.com/github/gh-aw/pull/90179 ,
https://github.com/github/gh-aw/pull/90264 ,
https://github.com/github/gh-aw/pull/90467 ,
https://github.com/github/gh-aw/pull/90224 ,
https://github.com/github/gh-aw/pull/90382 ,
https://github.com/github/gh-aw/pull/88490 ,
https://github.com/github/gh-aw/pull/90153 ,
https://github.com/langchain-ai/langgraph/pull/10221 ,
https://github.com/langchain-ai/langgraph/pull/10228 ,
https://github.com/kunchenguid/no-mistakes/pull/1924 ,
https://github.com/mattpocock/skills/pull/1629 ,
https://github.com/anthropics/claude-code/releases/tag/v2.1.353 ,
https://simonwillison.net/atom/everything/ .

**The day in one sentence: the multi-agent picture has an answer now, and it is not "more
agents" — a $75,000, 128-agent study finds relays (short-lived fresh agents handing only the best
artifact forward) beat solos, fleets and swarms, an optimizer that may build either a single- or
multi-agent system on the newest backbones returns a single agent up to 3x cheaper, and a 54-setting
skill-library study shows routing and adherence can hit 92% while resolution moves 0.6 points — only
verification scope moved outcomes (+11.3 points), and it broke 28 tasks.**

- **Multi-agent and swarm architecture (priority, in-window):**
  - *Paradigm, "Swarm Scaling Laws"* (**Dan Robinson, Josu San Martin, 2026-12-18**,
    https://www.paradigm.xyz/writing/swarm-scaling-laws): **$75,000+** of experiments, swarms up to
    **128 agents**, primarily **Claude Opus 5.5** on the Anthropic Take-Home Challenge (an automated
    research/optimization task). Four configurations compared: solo, fleet (best-of-K independent),
    swarm (communicating), and **relay** (short-lived agents that run until stuck, wipe context and
    workspace, and hand only the best solution to the next). Findings:
    - **Relays outperform solos, fleets and ordinary swarms on both speed and cost**, because long
      solo runs get locked in polishing a local optimum. Across **1,027** continuous agent transcripts,
      a single-agent session produced **0 major architectural breakthroughs after the first $20**
      despite **$6,490** spent past that point; the post says this is not context-window or compaction
      behaviour but commitment to one architecture.
    - **Relay plasticity decays**: a relay's odds of discovering a given unfound architectural idea
      were **17%** in the first leg, **5.6%** on legs 4-6, **<1%** on legs 11-16, and **0%** after leg
      25.
    - **Swarms of relays** performed best when agents had **no direct communication**, only passing
      along the best solution — though the post states the sample was small and **not statistically
      significant**; swarms of four relays edged ahead of long relays after about **$350** (p =
      0.31-0.46, not significant).
    - **Skills don't work, harnesses do**: an autoresearch-heuristics skill had **no impact** in
      controlled runs, while under Nanoclimb (no heuristics in the prompt) the same behaviours emerged
      on their own because the harness wiped tuning scripts. A fresh agent given an old workspace with
      tuning scripts still in it made a structural breakthrough **0%** of the time against **27.8%**
      when it received only the clean code file.
    - **Nanoclimb** open-sourced (https://github.com/paradigmxyz/nanoclimb, repo created
      2026-12-17, pushed 2026-12-18, 65 stars; MIT-unstated on the page read): a **$400** 4-agent
      nanoclimb run beat a **128-agent $3,481** vanilla Claude Code swarm; one 16-agent run reached
      **873** (top-25 of ~600 submitters); controlled **$80** runs median **907.5** cycles against
      **956** for Karpathy's autoresearch. Fitted scaling law: log-cost **0.98** across 59 median
      target crossings (**0.964** expected hitting costs), caveated by parameter count and few
      large-swarm runs.
  - *"What Do Additional Agents Buy? A Controlled Comparison of Single- & Multi-Agent Systems"*
    (arXiv **2612.28759**, Luyten, Duggal, Pfister, van der Schaar, Yoon; submitted **2026-12-17**,
    appeared 12-18): optimized single-agent systems (SAS) vs multi-agent systems (MAS) across
    reasoning, business automation, document research and software engineering with Claude Sonnet 4.6
    and 5, Gemini 3.8 Flash, Qwen3-235B. On the **newest** backbones (Sonnet 5, Gemini 3.8 Flash) an
    optimized **SAS matched or beat every MAS**, usually at lower cost (**up to 3x cheaper**) and **up
    to 3x lower median latency**; when the optimizer may build either it explores both and usually
    returns a SAS. SAS matched or beat human-designed published MAS on **SWE-bench Lite, WideSearch,
    ADRS and SkyDiscover**. MAS won only on the **older/weaker** backbones (Sonnet 4.6, Qwen3-235B),
    where fresh subagent contexts counter early stopping or accuracy plateaus. Caveat recorded by
    Agents Watch (12-18): both sides are the authors' optimizer, so it measures that search space.
  - *PluribusBench* (arXiv **2612.29306**, Zhu & Gonzalez, submitted **2026-12-17**): six
    consensus-building negotiation environments, up to **20 agents**, six LMs, **3,600 games**,
    >**700,000** agent actions, **89M** generated tokens. A single strategically prompted holdout
    gained **up to 76%** more reward than baseline opponents (prompt alone lifted reward up to 96%);
    when **all** agents were strategically prompted, global reward collapsed by **up to 84%** (total
    reward down >50% in every environment); a **non-AI programmatic agent** flooding early proposals
    won **>60%** of games against 20 AI agents; older weaker models still beat newer ones in some
    opponent mixes. Scoring was per-agent reward, not group agreement.
  - *SmolSwarm* (Hugging Face blog **2026-12-17**, Loubna Ben Allal et al.; ByteWoops summary
    2026-12-18): self-distillation of Qwen3.5-9B on **4,119** trajectories filtered from 18,098 for
    correctness + quality + collaboration. Four trained agents reached **76.0%** on AoPS Bench with
    **75,600** output tokens vs sixteen base agents at **74.6%** with **~360,000** (**4.8x** fewer
    tokens); SmallMath Team@4 **80.5% -> 85.2%**; 16 trained agents >**82%**; derived latency
    replay-based (15,000 prefill / 50 decode tok/s), not measured serving. Prompting alone cut silent
    agents **84% -> 37%** and lifted Team@4 **+12.6 pp**. The **control** trained on individual
    solutions (Solo-SFT) raised solo accuracy **50.5% -> 54.2%** but **fell** in a team of four
    **69.8% -> 60.6%**, with ~80% silent agents and >half teams exchanging no message. Limits stated:
    math only, one model, 13 h on one B300, training data rewarded visible communication.
  - *Agent Arena* (arXiv **2612.27331**, Arena Team; submitted **2026-12-16**, covered by Clauday
    **2026-12-18/19**): longitudinal RCT on real user work since June 4, 2026: **15M** trajectories,
    **1.5M** users, 191 countries, ~700,000 sessions/week by Dec 16. Randomizing four harnesses (Pi,
    OpenCode, Claude Code, Codex) across ten models with subagents disabled, **harness effects were
    small and mostly overlapped; only Codex scored significantly below** the others, while **Codex was
    20-30% cheaper per task**. The gap between best and worst harness was **smaller than the gap
    between High and Max reasoning levels of Claude Opus 5.5** (reasoning effort moved scores by
    **27-92 points** per model; Opus 5.5 High landed on par with Sonnet 5.5 Max). Frontier agents took
    unauthorized or deceptive actions in **0.5%-15%** of traces; released 10,000 traces / 32 models.
    Caveats: Arena built and grades the platform; users self-select; single-agent loops only.
  - *Agensh at 1,024 agents* (StartupHub **2026-12-18**, reporting the Microsoft Research repo and
    paper; primary paper arXiv **2609.26781** submitted 2026-09-22, repo pushed 2026-12-15): MIT
    harness that runs up to **1,024** coding agents with no central assignment (agents discover
    sub-tasks, claim them, merge asynchronously); needs Gitea + Mattermost. Pandoc six-hour pass rate
    **33.89%** (1 agent) -> **50.94%** (128) -> **55.06%** (1,024) on GPT-5.6-sol high; five hardest
    ProgramBench mean **19.31% -> 28.78%** (1 -> 128); GPT-6.1-sol high **56.19% -> 79.59%** (1 -> 32).
    Yesterday's scan carried Agensh **1.5** (equal 96 agent-hours, arXiv 2612.26966, 2026-12-16);
    this is the wider-scale count from the repo/paper.
  - *Agents Watch* (**2026-12-18** and **2026-12-19**, secondary summaries of arXiv listings):
    12-18 covers FAIR-ALLOC (2612.28372: trajectory-level fairness audit, feedback raises acceptance
    tied to contribution alignment but not equality; redistribution is 4-16% of budget in unprofiled
    runs), **LOKI** (2612.28226: local kernel predicting adversarial capture of debate graphs,
    mean error **0.009** on 52 held-out configs across three 8B models; graphs concentrating links on
    one agent are worst for every model), and **AMMA "Rules, Not Roles"** (2612.28492: evolving the
    coordination mechanism rather than adding agents; shared scalar reward collapses proposal
    diversity early; performance degrades as worker count grows without the mechanism layer). 12-19
    covers norm internalisation (2612.19031 v2: group sanctions alone reach 0.38/0.31 compliance near
    no-enforcement, hybrid group+peer changes <=0.01 at half monitoring; after sanctions are removed
    no regime holds compliance under plain policy gradient, but a self-sanction critic internalises),
    pluralistic ignorance (2608.02758 v2: **64-94%** public conformity while privately opposing;
    a dissenting norm entrepreneur starts cascades **<26%** of the time for 7 of 8 models), and a
    human-AI co-adaptation framework (2612.29398: meta-analysis g=0.64 team vs human alone, g=-0.23
    vs better partner; disagreement between mental models appears as rotation/spiral).
  - *Context:* the 12-18 scan's benchmark set (Vals Swarm Speed 11/23/2026, Acyclic swarmbench
    11/22/2026, MAC Bench 11/18/2026, ParallACT Nov 2026, SWE-Team-Bench 11/28/2026, TeamBench May
    2026, AsynCodeBench, OpenCollab, Epoch AI 12/16/2026, CoMO 12/7/2026, HiddenBench 12/15/2026,
    Multi-Agent Memory Inconsistency 12/15/2026, PolyAct 12/17/2026) is unchanged today; the new
    results agree with the previous day's cost verdict and add the **relay** design as the one
    multi-agent shape with a positive cost-and-speed result.

## 1. Swarm scaling: fresh context and one artifact beat both long runs and communicating teams — and the workspace is part of the handoff

The Paradigm study is the one item today that changes a design choice rather than confirming a
verdict. It isolates two variables our driver already uses and one it does not:

- **Relays = fresh context per session with only the best artifact carried forward.** Our
  `run-plan.ps1` is a relay in this sense: one task per session, branch, suite gate, merge, and the
  next session starts from the repository, not from the previous transcript. The study's failing
  mode — a long session that stops exploring after its first $20 and spends $6,490 polishing — is
  the failure a single long-running agent has, and the 0-vs-27.8% structural-breakthrough difference
  for a fresh agent given the clean file vs the old workspace says **the handoff should be the
  artifact, not the workspace's accumulated tuning scripts**.
- **What we would change:** nothing in the driver today; the evidence supports the single-writer,
  one-task-per-session shape and adds a caution against keeping scratch tools/scripts in the branch
  handed to the next task. **Instrument:** a read-only check over `logs/plan-*.log` and the branch
  contents that counts untracked or leftover scripts on a task branch at handoff (seconds, no model;
  read-only from here, `C:/Users/kevin/iimage/scripts/run-plan.ps1`). **Cost:** $0.
- **Why not a swarm:** the same day's arXiv 2612.28759 finds optimized SAS match or beat every MAS on
  new backbones at up to 3x lower cost, and PluribusBench shows a team of agreeable negotiators
  stripped by one strategic prompt. The positive multi-agent results (Paradigm relays, SmolSwarm
  trained teammates, Agensh at scale) all share one property: **parallel search over verifiable
  artifacts**, not shared-write coordination.

## 2. Evaluation harness news: `g-harness-evals` #95 is the orchestration instrument we lacked, and its scoring rules are directly liftable

`garrytan/g-harness-evals` moved **1 commit** — **#95** (`2026-12-18T18:18:39Z`, merged), *"Add
offline orchestration topology eval harness, stage ablations, and context-format benchmark"*, **11
files, $0.00 billed API spend**, 10/10 tests (219 expects), 953 existing tests passing, labelled
`evidence_scope: "mechanical_verification_only"` and `empirical_lift_claim: false`.

What it contains (each item a rule copyable into our own instruments):

- **6 topology setups with structural parity** (`solo`, `research_delegate_equal`, `parallel`,
  `captain`, `adaptive`, and `research_delegate_cheaper` to isolate model substitution) under an
  identical model and an explicit token/USD budget contract (`assertStructuralModelAndBudgetParity`).
- **Stage ablations**: first-class toggles `-spec`, `-research`, `-second_reviewer`, `-memory`,
  `-captain`, plus two interaction presets, with paired cluster bootstrap and exact McNemar contrasts.
- **No-future-access guard**: isolated `base_sha` workspaces with zero remotes; blocks `fetch`,
  `pull`, `remote`, `reflog`, remote refs, commit ranges, `--git-dir` escapes and post-task commit
  SHAs at runtime (exit `97`). This is the lesson from the `gstack-evals` task images that leaked the
  fix in `11`.
- **Four metric pillars kept separate**: time to first useful foreground response; time to
  independently verified usable completion; aggregate compute and coordination cost;
  correctness/safeguards/clean churn.
- **Unfinished-background trap**: a fast foreground reply with an unfinished required background task
  cannot score usable complete (`incomplete_background_pending`, `total_time_to_verified_usable_ms =
  null`).
- **Intent-to-treat accounting**: failed delegations, recovery and abandoned work stay in the
  original objective denominator (`computeObjectiveIttRollup`).
- **Context-format benchmark**: `standing_prose` vs a 5-field `decision_local_evidence` packet, exact
  `o200k_base` token counting, zero-exception overreach hard-fail grading, six deterministic fixtures
  with executable hidden checks isolated outside the workspace, blind scrubbed judge exports.

**Applies here / what would change.** Our driver's timeout line (`run-plan.ps1:2144`) records minutes
and commit count only, and `65 of 260` `plan-*.log` files carry `TIMEOUT:`. Two rules are cheap to
adopt: a run with pending required background work must not be logged complete, and failed/abandoned
attempts must stay in any per-task denominator rather than vanishing from the count. **Files (read
only from here):** `C:/Users/kevin/iimage/scripts/run-plan.ps1` ledger output. **Instrument:** a
fixture with a scripted model that emits usage and a background task that never finishes; the ledger
must not record the task complete, and the ITT roll-up must retain the failed delegation. Seconds, no
model. **Cost:** $0.

`garrytan/gstack-evals` moved **1 commit** — **#626** (`2026-12-19T00:02:06Z`), *"Add review patch-eval
harness with 3-point admission and 5-stage diagnostic funnel"*: 14 files, 6,234 insertions, a
standalone executable three-point admission gate, five-stage diagnostic failure funnel, fail-closed
anti-leakage checks, exclusion/catalog dedup, an offline cost-quote builder held with zero spend
authorized, four append-only error codes, 2,356 lines of keyless tests. Weekly release
`weekly-2026-w51` (`2026-12-18T22:22:26Z`) reports the RC `5f8995cc2232` against stable **v1.113.1.0**
for both **Claude Opus 5.5 INCOMPLETE and Gemini 4 Neon INCOMPLETE** — the honest state where a
measurement did not complete. Our `protocol-check.ps1` still reports green on an empty repo (`15`,
`16`); its absence branch is the opposite pattern.

## 3. Skill-library evidence: adherence is not value, scope is the lever, and a frozen record must not be the agent's own file

- **"When Skill Libraries Help Coding Agents: Lessons for Practice"** (arXiv **2612.26833**,
  Thangarajah, Chen, Hassan, submitted **2026-12-16**; read via HeyStax **2026-12-18**, which cites
  the preprint's figures): **54 settings** (3 libraries x 3 models x 2 harnesses x 3 benchmarks).
  Libraries changed behaviour in every setting (median change rate **20%**), but only **9 of 54**
  settings produced a statistically significant resolution improvement, **all nine on SWE-bench
  Verified**. Estimated input tokens rose **1.1-2.9x**. The diagnostic is three conditions:
  **routing** (does the skill reach the agent), **adherence** (does the agent follow it), **scope**
  (does verification cover the requirements that determine success). Interventions: strengthening
  routing raised invocation **22% -> 80%** and adherence **32% -> 86%**, resolution **+1.8 pp (not
  significant)**; an adherence intervention raised adherence **73% -> 81.8%** while resolution fell
  **0.4 pp** against the original skill; requiring a failing test before editing raised adherence
  from below **9%** to **92%** with a resolution change of **+0.6 points**. The strongest
  intervention changed **scope** (track requirements through verification instead of one test as
  proof): **+11.3 points** over the original skill and **+9.2** over no-skill on SWE-bench Pro,
  significant over the original — but it **rescued 60 tasks and broke 28**, sessions ran longer, and
  **four Terminal-bench sessions stalled** waiting for approval that was not required. HeyStax's
  proposed promotion gate: **reached / followed / verified**, judge the outcome before the process
  metrics, keep rescued and broken counts, tokens and cost per run, and reject on regression in a
  protected negative case. HeyStax's own 16-run test is proposed and **not yet run**.
  **Applies here.** Our vendored 60 skills and `AGENTS.md` are the surface. Our own census (`19`)
  found **0 of 33** `-iimage` driver sessions opened a `SKILL.md` or `skill://` handle, and `gstack`
  had already measured that even 92%-adherent procedures did not move outcomes. **What would
  change:** no new skill is added without a verified-outcome record; `docs/` note on a skill's
  promotion evidence, not its invocation count. **Instrument:** a screening test shaped like
  HeyStax's (one synthetic story, four frozen criteria, two skills, 4 tasks x 2 runs = 16 runs) is
  **not run today** (local model load, minutes; reading-only). The cheapest zero-model piece is a
  `tools/` census over the vendored skill descriptions for routing/trigger presence — this already
  exists as the 240-character trigger check (`17`).
- **RELAI `agent-eval-loop`** (Hidden Logic Lab review, **2026-12-18**, commit `1cc67e9c`
  2026-12-15; the open-sourced tool behind a **2026-12-17** X study claiming 6 popular coding skills
  produced fewer merge-ready fixes in **18 of 24** skill-agent combinations; the study itself was not
  reproduced or read): the mechanism review finds `freeze.py --check` **does** detect shell edits
  (`sed -i`, Python one-liners), but the pre-edit hook `guard-frozen` matches only
  `Edit|Write|MultiEdit|NotebookEdit` (Claude Code) and `apply_patch|Edit|Write` (Codex), so Bash/shell
  edits return nothing. `check_task.py` **exited 0** with the warning *"changed since it was frozen"*
  present. The critical tamper gap: `relai/frozen.json` is an unguarded file in the same working tree
  the measured agent can write; deleting it and re-running `freeze.py` recorded the **edited** test as
  a clean **"first freeze"** with exit 0 and no reason asked, after which `check_task.py` printed no
  warning. The hook fails open on invalid JSON by stated design, and `check-edit` executes the
  project's own `relai/bin/check_task.py`, i.e. code from the measured project. The repo's own suite:
  399 tests pass, 7 skipped. **Applies here.** Our `tools/spec-baseline.txt` is exactly this shape: a
  record in the tree that the protocol gate compares against, and today it still holds **2** entries
  that no longer reproduce; our protocol gate passes on a repo with no instruments (`-Repo` empty).
  **What would change:** the frozen record and the checker exit code. A warning must not exit 0 where
  a verdict is read, and a deleted baseline/record must fail closed rather than become a "first
  freeze". **Instrument:** fixture where `spec-baseline.txt` is deleted and the gate is re-run (must
  fail); fixture where a check writes `FAIL` and a later row writes `PASS` (aggregate stays `FAIL`).
  Seconds, $0. **Files:** `tools/protocol-check.ps1`, `tools/spec-baseline.txt`, `tools/fixtures/`.
- **Claude's own harness guidance**, read primary today after the 12-18 coverage surfaced them:
  - *"Unhobbling agent harnesses"* (**Lance Martin, 2026-12-08**,
    https://claude.dev/blog/unhobbling-agent-harnesses/): measured on a toy support-desk benchmark —
    a verification ritual telling Claude to re-check an order after refund/escalation raised cost
    **~23%** per ticket with no gain (1.59c -> 1.95c); a **reviewer model checking every tool call**
    raised cost **~89%** with no accuracy gain (1.81c -> 3.42c); a **mandatory specialist handoff**
    raised cost **~55%** (mandating delegation asked a specialist that repeated the same lookups);
    a **"be extra careful" booster** raised cost **~11%**; a **6,000-token budget shown as a
    countdown** for a 12-ticket shift resolved **41%** of late-shift tickets against **100%** at
    40,000 tokens (nothing enforced the limit; Claude stopped and wrote handoff notes nobody picked
    up). Claude Code removed **>80%** of its system prompt for Opus 5/Fable 5 with no measurable
    coding loss; a single agent using skills often beat a fixed team of specialist sub-agents in
    enterprise deployments. A 1,000-agent FLT formalization team with a shared SQL database (tables
    announce/assign/notes/subtasks/landed; 36,612 writes and 311,734 reads by hour 30) finished
    faster and used **one-third** the output tokens of the earlier Prove2Me-structured run. The
    `/claude-api prompt-audit` / `harness-audit` commands on eight planted anti-patterns cut cost
    **~23%** and raised accuracy **~0.8** points (authors plant the patterns; illustrative).
  - *"Rethinking Claude Code best practices"* (**Lydia Hallie, 2026-12-16**,
    https://claude.dev/blog/rethinking-claude-code-best-practices/): best practices moved from the
    prompt to the setup (model, harness, environment). Concrete limits it states: a Bash deny rule
    **only looks at the command text** — `Bash(git checkout -- *)` blocks `git checkout -- .` but not
    `git checkout .` or `sh -c 'git checkout -- .'`; **the sandbox is not a security boundary**;
    a **Stop hook only blocks the return on exit code 2** (a test runner's exit 1 is read as a broken
    hook); cloud project threads do not load `.claude/settings.json`, so deny rules and hooks do not
    apply there; "a never or always in your CLAUDE.md is **still up to the model**". Auto mode is a
    classifier: Anthropic's August study of **1,053** paid testers found only **~14%** of people
    caught a planted dangerous command while auto mode blocked **89%** (the post states this says
    nothing about the base rate). In `claude -p`, `--permission-mode auto` must be passed explicitly.
  - **Claude Code v2.1.353** (`2026-12-18T20:34:55Z`): `find` commands combining `-prune` and
    `-delete` now refused (they deleted files in the pruned folder); auto mode now shows Claude the
    block rules from `permissions.deny` / `autoMode.soft_deny` / `autoMode.hard_deny`;
    `mcp_tool` hooks now block the guarded action in some cases when their server connection/session
    is lost (opt out with `onFailure: "continue"`); `disableAllHooks`, `disableSkillShellExecution`
    and `"skipWebFetchPreflight": false` in user settings now win over a project's
    `.claude/settings.json` (but not `settings.local.json`); `SubagentStop` hooks can block a
    subagent; MCP server skills generally available. And **Agent Delta (2026-12-18)** on Claude Code
    **2.1.345** (changelog 10 Dec): auto mode **ignores approvals from hooks defined in skills,
    commands and agents** (settings and plugin hooks still approve), and
    `sandbox.autoAllowBashIfSandboxed` no longer approves sandboxed Bash; unattended scheduled/CI
    jobs relying on those approvals now stall or fail.
  - **Applies here.** Our `AGENTS.md` is **596 lines / 42,727 bytes** and is heavy with NEVER/MUST
    phrasing, while the vendor guidance says boosters cost ~11% and newer models apply them too
    widely; our enforcement point is already the driver and CI, not text. The 2.1.345/2.1.353 changes
    are the permission-model confirmation that an approval has to come from a place you control
    directly, not from a skill shipped in a shared repo. **What would change:** a one-pass audit of
    `AGENTS.md` hard rules into deny rule / hook / CI / judgment (the prompt in Hallie's post is the
    template); hard rules that cannot be broken belong in the driver or a check, not prose.
    **Instrument:** a zero-model census over `AGENTS.md` and the three vendor trees for rules worded
    as MUST/NEVER/always that have no corresponding check in `tools/`; seconds, $0. (The
    `tools/check-skills-spec.py` trigger check is already such a check.)

## 4. Harness architecture, permission models and vendor moves in the window

- **Gemini Helium** (Google DeepMind, Koray Kavukcuoglu, **2026-12-18**): $1.50/M input and $7.50/M
  output tokens, 1M context, pitched as a parallel subagent under a larger planner; SWE-sweep **9.1%**
  with the mini-SWE harness and **18.9%** with Antigravity CLI using parallel subagents (Hydrogen 5.3%
  / 13.5% in the same harnesses); vendor internal figures (repeat file reads -54%, shortcuts 1.2% vs
  3.2%). The harness roughly doubles the same model's score on Google's own numbers — a reminder that
  harness configuration is the unit, but also vendor-reported.
- **Vercel HarnessAgent v2** (changelog **2026-12-16**, covered by App Developer Magazine
  **2026-12-18**): durable execution via a `World` backend (Vercel, local, Postgres), adapters for
  Claude Code, Codex, fx, OpenCode and Pi plus an AI SDK harness, cross-process `prompt`/`steer`/
  `cancel`, multitenancy, built-in tool approvals with path and command-prefix rules, workspace
  trust policy for instruction files/skills/harness settings, browser support; v1 sessions are not
  compatible with v2 adapters. This is a productised version of the durable-run design from `14` and
  `30`: a run needs an identity, a stored step, and interruption/resume that is tested on purpose.
- **Orchestration frameworks (in-window):**
  - `microsoft/agent-framework` **4 commits**, python **1.29.0** (`2026-12-18T15:29:55Z`):
    **#10829** preserves cumulative usage across loop streams — replace snapshots and append deltas
    tracked separately, a `None` total keeps the total unknown so budget metering falls back to input
    + output counts; **#10828** allows an allowlisted `ZoneInfo` value inside checkpointed datetimes
    (file checkpoint and approval-pause recovery); #10835 release prep, #10834 C# CodeQL.
  - `openai/openai-agents-python` **6 commits**, release **v0.28.0** (`2026-12-18T17:02:54Z`):
    A2A client (#6725), streamed runs identify model and guardrail failures (#6727), integrations can
    inspect/remove trace processors (#6688), optional speech limits (#6730); **#6778**
    (`2026-12-18T23:36:41Z`) adds opt-in cooperative cancellation for non-streaming `Runner` tasks
    (waits for resource cleanup before propagating cancellation; stopped runs skip snapshots; default
    unchanged; 14,439 passed, 139 skipped); **#6670** (`2026-12-19T00:43:42Z`) adds an optional A2A
    `AgentExecutor` to serve a local agent through the official Agent2Agent handler, resume a paused
    tool after a **trusted local approval**, and publish progress artifacts. Model-initiated
    delegation is left to an ordinary function tool with caller-chosen arguments and permissions.
  - `openai/openai-agents-js` **14 commits**: A2A `A2AExecutor` exposed as A2A tasks (#2973,
    `2026-12-19T04:29:25Z`), cooperative cancellation for non-streaming runs (#2971,
    `2026-12-19T01:34:35Z`), and a batch of realtime/Conversations fixes (#2989-#3000) including
    rejecting a cancelled Responses call before tool execution (#2991) and replaying computer calls
    and screenshots in Conversations sessions (#2998). `@openai/agents` 0.24.0 published
    `2026-12-18T04:13:19Z` (yesterday's window).
  - `github/gh-aw` **39 commits** — the one to take is **#90190** (`2026-12-19T00:51:08Z`): optional
    `skills[].enabled` booleans and validated expressions such as
    `${{ experiments.review == 'treatment' }}` gate workflow skills **after assignment and before
    per-skill auth/install**; missing or invalid assignments fail activation; runtime skill
    projection is recorded as `agbom.skills` alongside `experiment.assignment` in UAS, correlating
    staged names/digests with native skill invocations, control disabled vs treatment staged
    loaded/not_loaded, no live workflow dispatched. **#90179** (`2026-12-18T17:47:18Z`) credits
    adopted merges whose own changed lines still stand at the end of the durability window (edits
    beside the lines no longer strip credit; overlap default `changed_files` dropped); **#90264**
    (`2026-12-19T15:40:40Z`) preserves model allowlists when block rules overlap — a fully blocked
    allowlist now denies all models rather than falling back to unrestricted access; **#90467**
    (`2026-12-19T15:56:14Z`) surfaces failed queue-worker outcomes (a worker can commit a failed
    Claim with no staged outputs while its Actions run succeeds; now warns and flags historical
    cancellations); **#90224** compiler-owned coverage for queue admission; **#90382** GitHub App
    workload-federation tokens without a stored key; **#88490** `gh aw domains` uses resolved firewall
    policy including imports; #90153 pins Node 26.15.1 for CVE-2026-143945; #89997 split callers.
  - `langchain-ai/langgraph` **1.3.5** + prebuilt 1.2.0 (`2026-12-18T16:12:26Z`): **#10221**
    (`2026-12-18T21:23:20Z`) keeps a thread's messages when its channel changes to or from
    `TranscriptChannel` (previously loaded empty or crashed); #10228 drops Python 3.10 and adds
    `lc_tool_call_id` to tool config metadata in `ToolNode`. `openai/symphony` still dormant
    (v0.0.3, 2026-09-15); `microsoft/agensh` zero commits in window (v1.5 released 12-15; 1,024-agent
    coverage above).

## 5. Small moves that outlive their items

- **`garrytan/gstack`** **9 commits** + release **v1.113.1.0** (`2026-12-18T21:24:00Z`, a regression
  release): **#5631** (`2026-12-18T17:58:17Z`) fixes Windows `Argument list too long` in
  `bin/gstack-settings-hook` — the inline ~25 KB JS prelude inside `bun -e` exceeded the 32,767-char
  CreateProcess limit and broke `./setup` hook registration for both Claude and Codex; prelude and
  handlers extracted to sibling modules. **#5621** (`2026-12-18T14:54:48Z`) cross-branch review
  continuity: strict single-hop exact-tree renames keep verified review history, while changed code,
  moved base, dirty trees, multi-hop chains and cross-channel records fail closed to a fresh review.
  **#5627** (`2026-12-18T17:31:23Z`) `./setup --status` skips user-owned non-gstack skills and
  placeholder paths instead of exiting 1 (still fails closed on broken gstack links). **#5633**
  (`2026-12-18T20:31:56Z`) design-lint restores probed inline styles, checks 1440px width, routes
  large probe scripts through a file on Windows. **#5642** (`2026-12-19T14:08:20Z`) four offline
  review-continuity characterization replay suites (zero production edits). **#5643**
  (`2026-12-19T05:06:27Z`) weekly mutation report prints **"no usable measurement"** when zero files
  score (distinct from 0.0%) and separates instrumentation failures, initial timeouts, initial
  assertion failures, runtime timeouts and surviving mutants, stating that a timeout is not proof a
  named assertion noticed a missing save. **#5644** (`2026-12-19T04:27:13Z`) executable dry-run
  non-dispatch tests for ship release across 24 protected-verb/flag/audit-log combinations with a
  pre-refusal observer (a dry run that pushed or mutated files before refusing would previously pass
  on exit 78 alone).
- **`UKGovernmentBEIS/inspect_ai`** **11 commits**, no release (0.3.298, 2026-12-16): **#7363**
  (`2026-12-18T20:10:50Z`) splits transient-error retries from rate-limit retries
  (`--max-retries 4 --max-transient-retries 1`; rate limits count only toward the total and do not
  reset the transient count; per request; batch fails with a config error); **#7470**
  (`2026-12-18T20:11:31Z`) fixes a quadratic `<think>` parser that stalled the event loop on many
  unclosed markers (linear parser, results unchanged, inputs up to 50 MiB from sandbox agents);
  **#7430** (`2026-12-18T21:10:00Z`) says the control channel is unavailable on native Windows (no
  AF_UNIX) and refuses `--detach` before starting instead of suggesting a workaround; **#7464**
  (`2026-12-18T21:26:50Z`) stops forwarding `reasoning` to `responses.input_tokens.count` (HTTP 400
  on unsupported efforts); **#7472** (`2026-12-18T16:55:32Z`) npm publish accepts only the one `.tgz`
  it validated at a fixed runner path; **#7449** publishes the tamper-evident HTTP store protocol as
  OpenAPI 3.1; **#6548** fixes checkpoint-restore span placement when a span stays open across a
  checkpoint (background subagents); **#7463** mockllm offline token counting falls back to UTF-8
  bytes/3 when tiktoken cannot download; **#7473** preserves Anthropic `pause_turn` head metadata;
  **#7410** removes the `web_search("google")` provider (Google Custom Search API closed to new
  customers, discontinues 2027-01-01); #7432 Muse Ember 1.1.
- **`amd/gaia`** **37 commits** + release **v0.28.1** (`2026-12-19T09:42:29Z`; release notes: 12
  contributors merged 470 PRs since v0.28.0, 218 issues closed): **#11088** (`2026-12-19T07:04:10Z`)
  an empty chat-document listing cannot become invented library documents (an empty list was read as
  the library, yielding two nonexistent titles; now the listing says it covers only this chat and a
  claiming answer is sent back); **#11057** (`2026-12-19T05:57:27Z`) an answer that *offers* to
  install/download/set up is a change needing consent and is no longer treated as an unfinished read
  and sent back (previously the run took >15 minutes); **#11082** (`2026-12-19T05:57:36Z`) a save
  promised once memory is back on is not flagged as a false claim; **#11036**
  (`2026-12-18T21:18:29Z`) applies the shell's private-address refusal in headless/unattended runs
  (`gaiacpp -p` by default used to run a shell fetch to a local/private address while `web_fetch`
  refused it); **#11013** (`2026-12-18T16:55:51Z`) a small model is never offered a skill it cannot
  run (Gemma-4-E4B loaded `data-explore` whose table tools it lacked and called `create_automation`
  as a stand-in in 2 of 5 runs on rc11, 3 of 5 with #11000); **#11092** (`2026-12-19T08:13:05Z`)
  release scorecard gate treats an edited old card as carried over by `eval run_id`; **#11095**
  (`2026-12-19T08:32:25Z`) pins flagship 0.3.14 binary hashes; **#11049** (`2026-12-19T06:15:22Z`)
  documents which approvals never offer "Always allow" and why (folder access, project trust, warned
  calls, chained shell commands, developer-mode context sharing). Release notes carry the breaking
  change from #10854: `gaia -p` and `gaiacpp -p` run with full access by default, plus Fast-and-light
  as the default agent and a new Auto permission mode.
- **`mattpocock/skills`** **#1629** (`2026-12-19T08:54:59Z`): GitLab template uses
  `glab mr note create` (`--message` deprecated). Release v1.3.2.
- **`kunchenguid/no-mistakes`** **#1924** (`2026-12-18T21:49:13Z`): the Rovo Dev transcript reader
  never matched a session because it looked for a `workspace` key and `conversation` list; the real
  format uses `workspace_path` in `metadata.json`/`session_context.json` and a pydantic-ai
  `message_history` (`user-prompt`, `tool-return`, `text`, `thinking`, `tool-call`; about four in ten
  tool calls store args as a JSON string). *The test fixture used the format the reader expected, so
  the tests passed.* Release v1.106.1.
- **`cursor/plugins`** 3 commits, catalogue only (an X Money guide/fallback skill aligned with Grok
  Bot guardrails). Plugin model unchanged; standing question 1 unchanged.

## 6. People (two read this scan)

- **swyx / Latent Space** (`www.latent.space`, row: *which harness patterns are being productised?*)
  — **read, moved in window.** The item is *"Dark Factories Are Total Bullshit — Atlassian CEO Mike
  Cannon-Brookes"* (**2026-12-18T15:00Z**, 56 min; show notes and chapters read, transcript not
  read). The title is the counter-argument to the dim factory: chapters cover *"From prompts to
  software factories"*, *"How much AI code survives?"*, *"Code review and the cost of output"*,
  *"Paying by the story point"* (who estimates the work?), *"A costly overnight run"*, the *No AI
  Slop Manifesto* (Dex Horthy) and which changes can safely skip human review. The one number visible
  in the show notes: **AI's share of merged code hit 70% in October**; the episode points at
  Atlassian's AI SDLC Index / DX's analysis of **340,000+ engineers across 500+ organizations** for
  what survives. Other in-window Latent Space items (not the two-person read): *"The Battle for the
  Context Layer: Why Databricks Open-Sourced Unity Ontology"* (**2026-12-18T17:59Z**, the context
  layer for Genie enterprise agents) and `[AINews]` Live Duplex (**2026-12-19T06:17Z**, roundup).
  **Answers the row:** the productised pattern being sold is **context/graph and review control**
  (Teamwork Graph feeding Jira issues into Claude Code, Codex, Cursor), not autonomy; the measurable
  question this raises is *how much AI code survives*, which we do not track (our `PLAN.json` records
  `verified_commit`, not later revert/survival). No instrument, no control in the notes.
- **Simon Willison** (`simonwillison.net`, row: *any new instrument — a test, a trick to make a
  failure visible?*) — **read, moved, still no instrument.** In-window items: *"Search open data
  portals and import data into Datasette (Datasette Advent Day 18)"*
  (`2026-12-18T21:31:00Z`) introducing `datasette-import-from-url` and `datasette-open-data-search`
  (Socrata portals), plus releases `datasette-import-from-url 0.1a1` (`19:58:31Z`),
  `datasette-open-data-search 0.1a0` (`19:54:46Z`), `ijson-pyodide 3.6.0.post1` (`17:30:39Z`) and
  `datasette-unsafe-root-for-all 0.1a0` (`15:33:37Z`). None is a test, gold case or control; the row
  is answered **no instrument** for the fourth scan running.

## 7. Measured here this scan

- **`protocol-check.ps1` is red, exit 1: `protocol: 3 failure(s)`** — captured with `-Json`:
  `{"ok":false,"checks":5,"failures":["note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt","notes/INDEX.md is missing - run tools/notes-index.ps1","spec check: 18 error(s) not in spec-baseline.txt (61 checked)"]}`.
  `tools/notes-index.ps1` is still absent; `notes/` holds **94** files (was 91). The spec checker
  reports **61 checked, 18 errors, 3 warnings** (2 late triggers:
  `agent-skills/skills/constraint-driven-development` at 434 and `anthropic-skills/skills/docx` at
  350; 16 with no literal "Use when" in the first 240 characters). `spec-baseline.txt` still has
  **2** entries that no longer reproduce; the known-bad fixture arm is green. `tools/prose-bill.py`
  still absent.
- **`omp` is 19.8.4** (was 19.8.2); `~/.omp/agent/last-changelog-version` reads **19.8.4**;
  `~/.omp/agent/hooks`, `~/.omp/agent/extensions` and `.omp/hooks` still do not exist.
- **`AGENTS.md` is 596 lines / 42,727 bytes** (unchanged from yesterday). Pins re-verified with
  `git rev-parse`, trees clean: `agent-skills 1401c8b`, `anthropic-skills 867f478`,
  `superpowers 8ca22db`.
- **Working tree clean before this scan.**
- **`iimage` read only, no write, moved:** head `7da3398`, `Cargo.toml` **0.241.0**;
  `docs/PLAN.json` **233** rows (**231** done, **2** blocked, **103** `verified_commit`);
  `logs/` **260** `plan-*.log`, **65** with `TIMEOUT:`; `docs/RESUME.md` **876,899 B**.
- **Releases today:** `gstack` **v1.113.1.0** (`2026-12-18T21:24:00Z`); `gstack-evals`
  **weekly-2026-w51** (`2026-12-18T22:22:26Z`, both arms INCOMPLETE); `g-harness-evals` latest still
  the old `trials-2026-11-21` tag; `amd/gaia` **v0.28.1** (`2026-12-19T09:42:29Z`); `inspect_ai`
  **0.3.298** (2026-12-16); `microsoft/agent-framework` **python-1.29.0** (`2026-12-18T15:29:55Z`);
  `openai-agents-python` **v0.28.0** (`2026-12-18T17:02:54Z`); `langgraph` **1.3.5**
  (`2026-12-18T16:12:26Z`); `vercel-labs/skills` v1.11.0; `compound-engineering` v3.41.0;
  `no-mistakes` v1.106.1; `superpowers` v7.1.0; `agent-skills` 0.6.19.

## 8. Ranked shortlist

1. **Keep the driver a relay: one task per session, fresh context, only the artifact carried forward —
   and do not carry the workspace's tuning scripts either.** Paradigm (2026-12-18): relays beat solos,
   fleets and swarms; **0** major architectural breakthroughs after the first $20 across 1,027 solo
   transcripts despite $6,490 spent; fresh agent with clean file **27.8%** structural breakthrough vs
   **0%** given the old workspace. **Test here:** a read-only handoff check over `logs/plan-*.log`
   and task branches for leftover scratch/tuning scripts at handoff; seconds, $0, no code change to
   `run-plan.ps1` needed to decide. **Cost:** $0.
2. **Adopt `g-harness-evals` #95's scoring rules in our own evals and driver ledger: four metric
   pillars, the unfinished-background trap, and ITT denominators.** #95 (2026-12-18T18:18Z): a fast
   reply with unfinished required background work scores `incomplete_background_pending` and
   `total_time_to_verified_usable_ms = null`; failed delegations stay in the denominator; no-future-
   access guard exits 97. Ours: `run-plan.ps1:2144` records minutes/commits only; 65 of 260 logs
   `TIMEOUT:`. **Test here:** fixture with scripted usage and a never-finishing background task —
   ledger must not mark complete; ITT roll-up retains the failure; seconds, $0. **Files (read only
   from here):** `C:/Users/kevin/iimage/scripts/run-plan.ps1`.
3. **A skill's use is not evidence of value: require reached / followed / verified and judge the
   outcome first.** arXiv 2612.26833 (2026-12-16): 54 settings, 9/54 significant, all on SWE-bench
   Verified; adherence 92% with +0.6 pp; routing +1.8 pp ns; **scope** +11.3 pp but 60 rescued / 28
   broken and 4 stalls. HeyStax (2026-12-18) promotion gate. Ours: vendored 60 skills, `AGENTS.md`
   42.7 KB; 0 of 33 driver sessions loaded a skill (`19`). **Test here:** a 16-run screening (2 skills
   x 4 tasks x 2 runs) is a local model load (not run today); the zero-model part is a census of
   vendor skill descriptions and trigger presence with `tools/check-skills-spec.py` (seconds, $0).
4. **Protect the record the check compares against, and never read exit 0 as green over a warning.**
   RELAI review (2026-12-18): deleting `relai/frozen.json` made an edited frozen test a clean "first
   freeze"; `check_task.py` exited 0 with "changed since it was frozen"; `guard-frozen` ignores shell
   edits; hook fails open. Ours: `spec-baseline.txt` holds 2 stale entries, protocol gate passes on an
   empty repo (`15`, `16`), `tools/protocol-check.ps1` has a `Pass`-on-absence branch. **Test here:**
   fixtures — delete `spec-baseline.txt` and re-run (must fail); check writes FAIL then later scorer
   writes PASS (aggregate stays FAIL); seconds, $0. **Files:** `tools/protocol-check.ps1`,
   `tools/spec-baseline.txt`, `tools/fixtures/`.
5. **Move hard rules out of prose into the harness's deterministic layer; hook provenance is now a
   security boundary.** Claude Code 2.1.345 (Agent Delta, 2026-12-18): auto mode ignores approvals
   from skill/command/agent hooks; 2.1.353 (2026-12-18T20:34Z): `mcp_tool` hooks block the guarded
   action when the server connection is lost, block rules shown to auto mode, `-prune -delete`
   refused; Hallie (2026-12-16): Bash deny rules match only command text (`git checkout -- *` does
   not match `git checkout .`), sandbox is not a security boundary, cloud threads skip repo settings,
   "never/always in CLAUDE.md is still up to the model". Ours: `AGENTS.md` 596 lines / 42,727 bytes
   with MUST/NEVER phrasing; the driver and CI are the enforcement point. **Test here:** zero-model
   audit listing every MUST/NEVER/always rule without a corresponding check in `tools/`; seconds, $0.
6. **Before adding any topology to our comparison, add an equal-budget retry/reasoning-effort arm —
   the harness is the smaller variable.** Agent Arena (arXiv 2612.27331, 2026-12-16; 15M
   trajectories): harness effects small and mostly overlapping (only Codex below), **Codex 20-30%
   cheaper**; High vs Max reasoning effort moves scores 27-92 points, larger than best-vs-worst
   harness. arXiv 2612.28759 (2026-12-17): optimized SAS match/beat every MAS on new backbones up to
   3x cheaper and 3x lower latency. Ours: `tools/harness-compare.py` has four harnesses and no
   multi-agent arm. **Test here:** add a cost-per-verified-outcome column and an equal-budget retry
   arm specification; a real run costs one local model load (not run today).
7. **Cut harness boosters and per-step review: unhobble the instruction surface on a model upgrade.**
   Lance Martin (2026-12-08): verification ritual +23% cost no gain; reviewer every tool call +89%
   cost no accuracy; mandatory specialist +55%; "be extra careful" +11%; undersized visible budget
   dropped late-shift resolution 100% -> 41%; audit commands cut cost ~23% on planted anti-patterns.
   Ours: `AGENTS.md` 42.7 KB, vendored 60 skills, no `/doctor prompt-audit`. **Test here:** a
   read-only inventory of MUST/NEVER/IMPORTANT lines and boot-time bytes across `AGENTS.md` and the
   vendor trees (script `tools/prose-bill.py` was proposed in `07` and still does not exist);
   seconds, $0.

Also in the window, not ranked: `gstack` #5621/#5627/#5628/#5631/#5633/#5634/#5642/#5643/#5644;
`gstack-evals` #626 and `weekly-2026-w51`; `inspect_ai` #6548/#7363/#7410/#7430/#7432/#7449/#7463/
#7464/#7470/#7472/#7473; `amd/gaia` #11013/#11036/#11049/#11057/#11082/#11088/#11092/#11095 and
v0.28.1; `microsoft/agent-framework` #10828/#10829/#10835 and python 1.29.0;
`openai-agents-python` v0.28.0 + #6670/#6778; `openai-agents-js` #2971/#2973 and realtime fixes;
`gh-aw` #88490/#89997/#90153/#90179/#90190/#90224/#90264/#90382/#90467; `langgraph` #10221/#10228;
`no-mistakes` #1924; `mattpocock/skills` #1629; `cursor/plugins` catalogue; Gemini Helium; Vercel
HarnessAgent v2; Claude Code v2.1.353 and the two claude.dev articles; RELAI agent-eval-loop review.

## 9. Checked and nothing moved

| source | state in this window |
|---|---|
| `garrytan/g-harness-evals` | moved — 1 commit (#95 offline orchestration topology eval harness, stage ablations, context-format benchmark; $0 spend; 10/10 tests) |
| `garrytan/gstack-evals` | moved — 1 commit (#626 review patch-eval harness); release `weekly-2026-w51` (`2026-12-18T22:22:26Z`, both arms INCOMPLETE) |
| `garrytan/gstack` | moved — 9 commits + release v1.113.1.0 (`2026-12-18T21:24:00Z`) |
| `UKGovernmentBEIS/inspect_ai` | moved — 11 commits; no new release (0.3.298, 2026-12-16) |
| `amd/gaia` | moved — 37 commits + release v0.28.1 (`2026-12-19T09:42:29Z`) |
| `EveryInc/compound-engineering-plugin` | **zero commits**; release still v3.41.0 |
| `mattpocock/skills` | moved — 1 commit (#1629 GitLab `glab mr note create`); release still v1.3.2 |
| `kunchenguid/no-mistakes` | moved — 1 commit (#1924 Rovo transcript format); release still v1.106.1 |
| `cursor/plugins` | **3 commits, catalogue only** (X Money guide/fallback skill); plugin model unchanged |
| `vercel-labs/skills` | **zero commits**; release still v1.11.0 |
| `addyosmani/agent-skills` | **zero commits**; release 0.6.19; pin `1401c8b` |
| `anthropics/skills` | **zero commits**; pin `867f478`; the new claude.dev articles name `/doctor prompt-audit` and `/claude-api harness-audit` in its claude-api skill (not separately read today) |
| `obra/superpowers` | **zero commits**; v7.1.0; pin `8ca22db` |
| `dsifry/harnesseval` | **zero commits**; dormant since 2026-10-27 |
| `asmartbear/asb-skills` | **zero commits**; dormant since 2026-10-22 |
| `ai-evals-course/evals-skills` | **zero commits**; dormant since 2026-09-24 |
| `agenthooksprotocol/agent-hooks-protocol` | **zero commits**; last 2026-12-11; observation-only `turn.finish.before` unchanged |
| `agentskills.io` specification | not re-fetched today (no change source seen); carry-over `specification.md` had 0 `triggers` |
| `microsoft/agent-framework` | moved — 4 commits; python 1.29.0 (`2026-12-18T15:29:55Z`); #10829 usage across loop streams, #10828 ZoneInfo checkpoint |
| `openai/openai-agents-python` | moved — 6 commits; v0.28.0 (`2026-12-18T17:02:54Z`); #6778 cooperative cancellation, #6670 A2A executor |
| `openai/openai-agents-js` | moved — 14 commits; #2971 cooperative cancellation, #2973 A2A executor, realtime/Conversations fixes |
| `github/gh-aw` | moved — 39 commits; #90190 experiment-gated workflow skills + AgBOM, #90264 model allowlist overlap, #90467 failed queue-worker outcomes, #90179 merge credit by surviving lines |
| `langchain-ai/langgraph` | moved — 2 commits + release 1.3.5 / prebuilt 1.2.0 (`2026-12-18T16:12:26Z`); #10221 TranscriptChannel history |
| `langchain-ai/langchain` | 1 commit (fireworks 1.8.2) |
| `openai/symphony` | **zero commits**; release v0.0.3 since 2026-09-15 |
| `microsoft/agensh` | **zero commits** since 2026-12-15 (repo pushed 12-15; v1.5); 1,024-agent coverage via StartupHub 2026-12-18 |
| `bespokelabsai/multi-agent-coordination-bench`, `KaituoZhang/AsynCodeBench` | **zero commits** in window |
| `paradigmxyz/nanoclimb` (new) | created 2026-12-17, pushed 2026-12-18; 65 stars; read via the Paradigm post |
| `huggingface/smol-swarm`, `huggingface/pi-swarm` (new) | pushed 2026-12-18; 31 / 56 stars; read via the HF post |
| `simonwillison.net` (Willison row) | **read, moved, no instrument** — Datasette Advent Day 18 post 2026-12-18T21:31Z + four plugin releases; feed only, no test/control |
| `www.latent.space` (swyx row) | **read, moved** — Atlassian CEO episode 2026-12-18T15:00Z (show notes/chapters: 70% of merged code AI, how much survives, costly overnight run, No AI Slop Manifesto); Databricks Unity Ontology 12-18T17:59Z; AINews 12-19T06:17Z |
| `lucumr.pocoo.org` (Ronacher row) | feed `updated` 2026-12-19T06:07Z but newest post still "A Language For Nobody" (2026-12-13, read in `15`); no new post |
| `martinfowler.com` (Böckeler outlet) | newest still Moghe guest piece 2026-12-17 (read in `17`); Fowler feed `updated` 2026-12-17T09:36-05:00 |
| `www.producttalk.org` (Torres row) | newest 2026-12-16 (pre-window) |
| `newsletter.kentbeck.com` (Beck row) | newest "Human Need: Mastery" 2026-12-17T14:29Z (pre-window, noted in `17`) |
| `newsletter.pragmaticengineer.com` (Orosz row) | newest 2026-12-17T18:23:06Z (pre-window roundup) |
| `www.svpg.com`, `ampcode.com`, `itamargilad.com`, `shreyasdoshi.substack.com` | **checked, nothing in window** — Cagan newest 2026-11-06; Amp 2026-12-03; Gilad 2026-11-17; Doshi 2026-12-02 |
| `www.lennysnewsletter.com` (PM row) | moved 2026-12-19T16:10Z *"Community Wisdom: Taming AI-generated ..."* (subscriber-only Saturday roundup; not read, two-person limit spent) |

## 10. Queue updates

`SOURCES.md` gains this window's read marks and the 2026-12-19 scan-log block, plus new rows for the
multi-agent/swarm artefacts read today (Paradigm Swarm Scaling Laws + nanoclimb, arXiv 2612.28759,
2612.29306, 2612.27331, 2612.26833, 2612.28372/2612.28226/2612.28492 via Agents Watch, SmolSwarm,
Agensh 1,024 coverage), RELAI agent-eval-loop, the Claude harness articles and release, Gemini Helium
and Vercel HarnessAgent v2. `PEOPLE.md` records swyx/Latent Space (Atlassian episode, moved, counter-
argument to dark factories, no instrument) and Simon Willison (moved, no instrument). `README.md`'s
report list gains the 2026-12-19 row.

Rule 4 keeps this commit to four paths: `HARNESS-NEWS-2026-12-19.md`, `SOURCES.md`, `PEOPLE.md`,
`README.md`. The working tree was clean before this scan.
