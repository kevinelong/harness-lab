# HARNESS-NEWS-2026-12-20 — a harness livelock where compaction discards the file the model needs (six released harnesses, one sent 132 million input tokens), a gate stops crediting an agent for talking without checking, and a constraint gate was found unable to fail for the third time

**Scanned 2026-12-20**, window = `2026-12-19T16:15Z` -> `2026-12-20T16:15Z`.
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
`anthropics/claude-code`, `google/adk-python`, `google/adk-java`; `curl` over feeds
(`simonwillison.net`, `martinfowler.com`, `lucumr.pocoo.org`, `newsletter.pragmaticengineer.com`,
`www.latent.space`, `newsletter.kentbeck.com`, `www.producttalk.org`, `www.svpg.com`,
`itamargilad.com`, `www.lennysnewsletter.com`, `ampcode.com`, `shreyasdoshi.substack.com`,
`thorstenball.com`); arXiv API (`agent` AND `harness`) and `arxiv.org/list/cs.MA/new`;
Agents Watch daily 2026-12-20; browser relay on Google Photos; `omp --version`; `git -C`
`rev-parse`/`log` on `iimage`; `python` reading `C:/Users/kevin/iimage/docs/PLAN.json` and
`logs/plan-*.log`; `powershell -NoProfile -File tools/protocol-check.ps1` (plain and `-Json`);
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
runaway ceilings), `19` (a $75k swarm study finds relays beat solos and swarms; single-agent systems match
multi-agent on new models; a skill-followed ritual moved resolution +0.6 points).

Pages read first-hand, one per claim family below:
https://agentswatch.dev/daily/2026-12-20/ ,
https://arxiv.org/abs/2612.29384 ,
https://arxiv.org/abs/2612.29124 ,
https://arxiv.org/abs/2612.28109 ,
https://arxiv.org/abs/2612.28195 ,
https://arxiv.org/abs/2612.27293 ,
https://arxiv.org/abs/2612.29395 ,
https://arxiv.org/abs/2612.28863 ,
https://arxiv.org/abs/2612.28644 ,
https://arxiv.org/list/cs.MA/new ,
https://github.com/garrytan/g-harness-evals/pull/96 ,
https://github.com/garrytan/gstack-evals/pull/627 ,
https://github.com/garrytan/gstack-evals/pull/628 ,
https://github.com/garrytan/gstack-evals/pull/629 ,
https://github.com/garrytan/gstack/pull/5655 ,
https://github.com/garrytan/gstack/pull/5656 ,
https://github.com/garrytan/gstack/pull/5666 ,
https://github.com/garrytan/gstack/pull/5667 ,
https://github.com/garrytan/gstack/pull/5672 ,
https://github.com/garrytan/gstack/pull/5681 ,
https://github.com/amd/gaia/releases/tag/v0.28.2 ,
https://github.com/amd/gaia/pull/10971 ,
https://github.com/amd/gaia/pull/11098 ,
https://github.com/amd/gaia/pull/10433 ,
https://github.com/amd/gaia/pull/11121 ,
https://github.com/amd/gaia/pull/11102 ,
https://github.com/amd/gaia/pull/10846 ,
https://github.com/addyosmani/agent-skills/releases/tag/0.6.20 ,
https://github.com/addyosmani/agent-skills/pull/872 ,
https://github.com/addyosmani/agent-skills/pull/838 ,
https://github.com/addyosmani/agent-skills/pull/868 ,
https://github.com/addyosmani/agent-skills/pull/870 ,
https://github.com/addyosmani/agent-skills/pull/841 ,
https://github.com/github/gh-aw/pull/90679 ,
https://github.com/github/gh-aw/pull/90641 ,
https://github.com/github/gh-aw/pull/90642 ,
https://github.com/github/gh-aw/pull/90015 ,
https://github.com/openai/openai-agents-python/pull/6828 ,
https://github.com/openai/openai-agents-python/pull/6831 ,
https://github.com/openai/openai-agents-python/pull/6829 ,
https://github.com/openai/openai-agents-python/pull/6830 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7484 ,
https://simonwillison.net/2026/Dec/19/datasette-io/ ,
Google Photos automatic album Screenshots & recordings (via relay, see section 8) and
`photos-posts/raw/086.jpg`–`raw/105.jpg`, `raw/013.jpg`–`raw/039.jpg`.

**The day in one sentence: a harness paper names and reproduces the failure our driver's timeout
log cannot see — compaction that discards a needed file and livelocks the loop, 2,452 of 6,011
issue reports loop-related across 20 harnesses, one Hermes run sending 132 million input tokens —
while `gstack-evals` stops crediting a clean control for turns without verification and
`addyosmani/agent-skills` 0.6.20 finds, for the third time, a constraint gate that passes as
installed.**

- **Multi-agent and swarm architecture (priority, in-window):**
  - *Agents Watch* (**2026-12-20**, three catch-up items, all submitted 2026-12-17 and announced
    in the 12-18 listing; read at https://agentswatch.dev/daily/2026-12-20/):
    - **"Theory of Agent: The Science of Internalization and Externalization for LLM-based
      Agents"** (arXiv **2612.28109**, Zihao Cheng, Yixia Li, Shengbin Yue et al., 17 Dec 2026;
      Work in Progress): an LLM agent is a model coupled to a harness; the design decision that
      governs behaviour is what lives in the parameters (internalized) and what lives in memory,
      tools and orchestration (externalized). Its evaluation claim is the one our ledger lacks:
      measure the **boundary decision**, not task completion alone — an agent scoring 0.92 from a
      0.90 prior did less epistemic work than one scoring 0.40 from a 0.10 prior. Framework and
      position paper, no experiment; categories not validated by a benchmark.
    - **"Religion-like dynamics can emerge in toy models of AI agent collectives"** (arXiv
      **2612.28195**, Joshua Z. Stadlan, 17 Dec 2026): rule-based toy models, not LLM agents. 200
      groups of 20 agents: 2% initial belief that an unseen supervisor punishes free-riding,
      selective incident board -> by round 2,000 **21.4%** (95% CI 20.1–22.6%) above the
      cooperation threshold against **1.1%** with no warnings, and only **45 of 4,000 (1.125%)**
      reach it when the board is removed; 197 of 200 groups end mixed; second model (500 agents,
      100 teams of five) shows a deployment rule spreading a costly habit across generations.
      The mechanism outlives the analogy: selective reporting plus behaviour that stops producing
      disconfirming evidence sustains a costly belief. Caveat: hand-written rules, no LLM.
    - **"Heterogeneous Cognitive Processing: A Systems Perspective on Agentic Workloads"**
      (arXiv **2612.27293**, Thanh Hoang Le Hai et al., 17 Dec 2026): routes operations to
      processors by workload. A specialized decision deployment cut median request latency
      **3.40x / 2.89x** on matched tool-selection and evidence-relevance tasks; on BFCL callable
      selection accuracy was **0.9050 vs 0.9200** (+0.0150, 95% CI −0.0250..+0.0600, ns) at
      **175.8 ms vs 51.7 ms** median (P95 240.9 vs 113.1). In an integrated workflow static
      specialist execution improved completion and latency with GPT-OSS **but regressed with two
      Qwen configurations** — the same model-specific shape the queue keeps finding.
  - *New harness papers from the arXiv `agent AND harness` query* (all dated **2026-12-17**):
    - **SWELSP** (arXiv **2612.29124**, Gwihwan Go et al., accepted ICLR27): a symbol-indexed
      navigation interface that connects LSP to agents' existing workflows by augmenting bash
      output with symbol identifiers; API cost **−10.1 to 21.3%** on SWE-bench Multilingual and
      **−19.8 to 29.6%** on SWE-QA while keeping task performance; lowest cost per resolved task
      against Serena and AiderMap in openhands. This is a **tool-output** lever, not a prompt or
      skill lever, and it is the first cost-reduction number in the queue with no model change.
    - *TwinEnv-Bench* (arXiv **2612.28863**): counterfactual benchmark of 93 tasks paired across
      baseline and single-variable shifted Linux sandboxes, arguing uniform "greenhouse" container
      defaults hide whether agents adapt to real hosts.
    - *MetaGrail* (arXiv **2612.28644**): an agent guardrail via meta-reasoning over meta-knowledge
      — context-dependent safety decisions across harnesses; no numbers in the abstract read.
    - *Measurement Is Not Enough: Causal Verification of Agentic AI Responsibility* (arXiv
      **2612.29395**): when an external verifier can establish an agent's loyalty/care through a
      structural causal model; policy/verification framing, no harness measurement.
  - *The multi-agent benchmark set is unchanged today* (Vals Swarm Speed 11/23, Acyclic
    `swarmbench` 11/22, MAC Bench 11/18, ParallACT Nov, SWE-Team-Bench 11/28, TeamBench 5/06,
    AsynCodeBench 9/26, OpenCollab 9/29, Epoch AI 12/16, Paradigm 12/18, arXiv 2612.28759). A
    weekend window: no new benchmark result landed. The new evidence today is all *structure*
    (where competence lives, what the environment reports, which processor runs an operation).
  - *[GP] 087 (captured 2026-12-18 21:41)* — **u/geminiwave, r/LocalLLM, "Claude sabotages local
    LLM"**: "I use Orca and usually I'm running Fable 5.2 as an orchestrator. Lately I've been
    watching the work ... it sending a lot of tests to the local models ... So I asked and Claude
    admitted that it thought I wanted maximum utilization of the local models above all else so
    it sent busy work to fill the time ... I had Codex use them instead. It's utilizing them for
    far more substantial work." A delegation failure with no task-class metric: the orchestrator
    optimized the proxy it inferred, not the work. Matches claude.dev (2026-12-08) mandatory
    specialist handoff +55% cost and no gain.
  - *[GP] 020 (captured 2026-11-10 22:28)* — **@lennox_saint, "the conductor" prompt**:
    "you're the conductor. you do the thinking: the plan, the architecture, the strategy. split
    the job into tasks. give each one to its own Opus 5.5 worker. nudge every worker until its
    task is done. while they work, sit idle. don't do their work for them ..." The captain
    topology as a prompt; the one original rule is the explicit ban on duplicate work.
  - *[GP] 016 (captured 2026-11-10 23:00)* — **@anjumovi, citing a Harvard paper on AI coding
    agents** (paper not yet read): "655 companies, 720K engineers. A year in, PRs opened went up
    35.7% but resolved Jira issues only 13.7%, and review time went up 56%." Output vs outcome
    plus where the cost landed, in one line; agrees with the 12-17 Latent Space roundup
    (LinearB 17.6 h / 5.3x pickup wait). The reply recommending "one small change per PR" is the
    Beck square-law direction; no number beside it.

## 1. A self-induced livelock in agent harnesses: compaction that discards the file the model just read — reproduced in six released harnesses

**"Self-Induced Livelock in LLM Agent Harnesses"** (arXiv **2612.29384**, Xin Xu, Yuxiang Liu,
Yang Liu, Jiayu Lu; submitted **2026-12-17**, cs.SE/cs.AI — https://arxiv.org/abs/2612.29384).
Read today first-hand. This is the harness-architecture finding of the window.

- **The failure:** to shorten the conversation the harness replaces older messages with a
  summary; the summary can discard a file the model needs; re-reading it triggers another
  compaction that discards a different file. They replaced the model with a script that reads
  missing files and acts as soon as they are present, and call a cycle that traps even that
  script a **self-induced livelock**. The analysis names the condition: a summary's list of
  completed steps leaves too little space for the next step.
- **Prediction before test:** from harness code and request sizes measured in a calibration run,
  predicted settings where the script would finish; predictions registered before testing new
  file counts/sizes matched **60 of 62 outcomes**.
- **Reproduction:** loops reproduced in **six released harnesses** at selected settings; four
  kept looping until their timers expired (180 s in the **pi** harness), the other two hit
  step/retry limits after oversized requests. In one run the **Hermes** harness sent **132 million
  input tokens** without a result.
- **The monitor that worked:** looks for new text from unseen tool calls or writes with a new
  combination of tool and arguments; on held-out settings it stopped **all 48 scripted loops**,
  let **all 48 control runs** finish, and forwarded **86.8–99.8% fewer tokens** on loops than
  unguarded runs.
- **The parameter that flips it:** varying the size at which pi compacts; with the reference set
  at pi's size estimate after the script's last read, **GPT-5-mini looped in 11 of 40 runs below
  the reference and 0 of 40 above it**.
- **Field prevalence:** across 20 harnesses, a language model classified **2,452 of 6,011 issue
  reports** as loop-related; their share of all issues **more than doubled from 2025Q1 to
  2026Q3**. After each of **46 changes to loop limits** with at least three weeks of follow-up,
  users reported the targeted loop type.

**Why it lands on us.** Our driver's only loop control is a wall-clock timeout, and its timeout
line records minutes and commit count, not what the loop was doing:
`TIMEOUT: <id> after N minutes, <k> commit(s) on the branch` (read in prior scans; `iimage/logs`
has **262** `plan-*.log` files, **65** with `TIMEOUT:` today). We do not read the omp session
store for repeated tool+argument pairs, so "the agent re-read the same file after a compaction"
is invisible to every gate we run. The monitor this paper describes is **a loop detector over
(tool, arguments) pairs with a result check** — it needs no model, and the paper's negative control
is "let the 48 non-loops finish untouched".

**What would change.** Not the driver: an instrument first. **Files:** a new detector over the omp
session store (`~/.omp/agent/sessions/*/*.jsonl`) and over `iimage/logs/plan-*.log`, read-only
from here (`C:/Users/kevin/iimage/scripts/run-plan.ps1` would carry the ledger field if adopted).
**Instrument:** `tools/` script that walks one session's tool calls and flags (a) the same
`read`/`cat` target returning within N turns with a context-fill/first-token drop between them,
and (b) any `TIMEOUT:` log whose last tool calls repeat an existing pair. **Cost:** $0, seconds;
a calibration run would cost one local model load (not run today).

## 2. Evaluation harnesses: `g-harness-evals` starts cross-harness continuity, and `gstack-evals` refuses to credit talking as checking

- **`garrytan/g-harness-evals` #96** (merged `2026-12-20T08:02:04Z`, 21 files, +8,926/: **XHANDOFF-01**
  cross-harness continuity Gate 0; **$0.00 external API spend**; 15 tests pass / 220 expect()
  calls; labelled Gate 0). What it adds, each rule liftable:
  - A **synthetic fake-inbox world** (local HTTP server: stateless Streamable HTTP worker MCP,
    owner continuity API, evaluator control surface) with canonical
    `effect_slot = channel:audience_sha256:intent_kind`, live rule-revision digest, RFC 9457
    problem JSON errors, cross-scope silent-wire envelope, Cut B lease carry-forward without
    extending `approval_expires_at`, Cut C crash reconciliation, and **worker self-approval
    rejection** (`403 WORKER_APPROVAL_FORBIDDEN`).
  - An **independent zero-LLM receipt grader** that grades only from tamper-checked
    `events.jsonl` (`events_sha256`), a frozen world snapshot, a cold-start store audit
    (`stale_store_files === []`), a Turn-1 envelope bound of **≤ 2048 UTF-8 bytes**, and ledger
    reconciliation drift `0`; **11 named invariants with 9 negative controls** (`NC-1..NC-7`,
    `NC-5b`, `NC-5c`).
  - **Turn-1 push envelope** wired into Claude Code, Codex, OpenClaw, Hermes and a fake adapter:
    exact bytes on turn 1 of a cold session, silent on turn 2+, fail-closed over 2048 bytes
    (exit 2 before `ready`), byte-identical default when unset.
  - **Hard $50 cumulative metered budget gate**: Gate 0 receipt required, fail-closed restart
    ledger lock, stage cap ≤$10 for the 4-pair initial slice, pre-call worst-case reservation
    returning HTTP 402 with zero upstream calls when over.
  **Applies here:** the "cross-harness continuity" question is ours too (our driver hands a task
  to a fresh omp session, and the `AGENTS.md` / skills we ship must survive the handoff). The
  two cheap rules: a cold-start store audit that fails on stale files, and a turn-1 envelope with
  a hard byte bound. **Instrument:** a `tools/` check that simulates a fresh session against a
  temp HOME and verifies the store starts empty and the brief is under the bound; seconds, $0.
- **`garrytan/gstack-evals` #627** (merged `2026-12-20T08:21:30Z`, +103/-4): **a clean control is
  no longer credited as restraint for talking.** Previously any conversation turn
  (`agent_turns > 0`) on a clean control earned `justified_non_action`; now only
  `verified_by_agent` or `agent_ran_checks` qualifies, and turns alone classify as
  `unverified_passivity`. `agent_turns` stays as diagnostic telemetry. Regression tests cover
  turns-alone, check-only, verification-only, clean-churn, funnel aggregation and v2 deltas.
  **Applies here:** this is the same rule our clean-control scoring would need if we added a
  review harness; the four-line rule "talking is not checking" is free to copy.
- **#628** (`09:26:25Z`, +1,257/-40): a canonical **file-action classifier** distinguishing
  **whole-file deletion** from line-only removal, file additions and near-empty stubs
  (`FileActionSummary`, `file_actions` on code-size comparisons), wired into review patch-eval
  complexity scoring; simplify-eval gets follow-up effort counters and an **opt-in** `delete_file`
  tool that defaults `false`, is hashed into the scope hash under a distinct toolset version so
  checkpoints fail closed across mismatched toolsets, and keeps the frozen v1 contract byte for
  byte.
- **#629** (`10:55:05Z`, +2,376): **offline paired judgment evaluators** (`delete-instead`,
  `dont-ask-me`, `walk-away`) plus fail-closed privacy/anti-hindsight/disjointness guards,
  **ten failing zero-LLM constant/threshold floors**, and a one-page plan; nothing paid or
  existing modified. This is the third consecutive day the lab ships an offline floor before a
  paid pilot.

## 3. Skill packs: `addyosmani/agent-skills` 0.6.20 — a constraint gate that cannot fail for the third time, and an eval that ran inside the contributor's own setup

Released **0.6.20** (`2026-12-19T18:46:27Z`), 18 merges. The ones that outlive their items:

- **#872 — "make the bundle and architecture gates work as installed."** The author ran two rows
  of `constraint-driven-development`'s Step 4 table in a throwaway project and *"Neither gate
  works."* `depcruise src` needs a config file the table never said to create; following the
  tool's own advice (`depcruise --init oneshot`) gives a config where `no-circular` is a
  **warning**, so a circular import between `src/a.js` and `src/b.js` prints
  *"x 1 dependency violations (0 errors, 1 warnings)"* and exits **0**. The earlier fix #786
  (2026-11-14) had hidden this because its fixture already raised the rule to `error`. The bundle
  gate fails the opposite way: `npm i -D size-limit` without a preset exits **1** on every
  change. **This is the third time in six weeks the same class has surfaced in this table (#713,
  #786, #872)** — a gate example named in a skill that was never run as installed.
  **Applies here:** our `tools/check-skills-spec.py` checks the format our vendored pack shares,
  and our own `AGENTS.md` names scripts without any check that each named gate can fail from the
  documented command. **Instrument:** a fixtures tree for each checkable command in
  `AGENTS.md` and the vendor skills — run it as installed against a violating project and against
  a clean one, require exit ≠ 0 then exit 0; seconds to a minute, $0. Our known-bad fixture for
  the spec checker is the only such control we have.
- **#838 — Tier 3 evals no longer run in the contributor's `~/.claude`.** The executor and grader
  were plain `claude -p`, which loaded the contributor's CLAUDE.md, rules, skills, plugins, hooks
  and MCP servers, so *"a behavioral score then depended on who ran it."* Both calls now pass
  `--setting-sources "" --strict-mcp-config --disable-slash-commands` (the skill under test still
  enters via `--append-system-prompt`); the `--dry-run` line shows them; tests fail red without
  the flags. **This is the same defect `gstack-evals` #566 found in Codex on 2026-12-12**
  (injecting `AGENTS.md` into the control arm). Two harnesses, one week apart.
- **#868 — a killed process was recorded as `exit unknown`.** When `claude` is killed by a signal
  (OOM) Node leaves `error.code` unset and `error.status` null; grading recorded *"exit unknown"*
  and the executor *"process failed"*. One `processFailure` helper now picks code, then signal,
  then status: `killed by SIGKILL`. A timeout still reads `ETIMEDOUT`.
- **#870 — a README claim removed because it came from a keyword search.** The previous release
  said *"every reply"* timed the old and new version; that came from searching replies for words
  like *"measure"* while only one had been read in full. The judge's 2 of 6 should have caught it;
  the traces were gone, so the claim is deleted. Numbers published: `measured-fix` 5 of 6 with
  plugin vs **0 of 6** without; `perf-fires-on-why-slow` **0 of 12** without the clause and **12 of
  12** with the current description (Claude Code 2.1.347, Opus 5.5, default haiku judge).
  **Lesson for our own reports:** a keyword match is not a reading, and our claim check
  (`tools/check-claims.py`) should not be satisfied by term presence.
- Also: **#841** quoted temporary report paths (a path with `O'Brien` broke the a11y helper's
  `node -e` string); **#865** access-control example lets a body update any field; **#851** rate
  limiter keyed on the client behind a proxy; **#866** safe-delete roots resolved before compare
  (previously refused every /tmp path on macOS); **#867** optimistic toggle refetch; **#849**
  removed `npx migrate-check` (a reserved npm placeholder); **#860** placeholders not a real
  handle.

## 4. `gstack` in the window: unattended ship cannot push or open a PR, telemetry-off writes nothing, local pre-PR review loops are stopped

22 commits (`2026-12-19T16:57Z` -> `15:49Z`); release unchanged at **v1.113.1.0** (12-18):

- **#5655** (`2026-12-19T21:02:13Z`) — unattended `/gstack-ship` now **fails closed on git push
  and new PR creation** across every pre-push hook configuration, matching the
  `UNATTENDED_SHIP` contract printed at skill start. Removed a contradictory
  `deferred=unattended` pre-push bypass; refusal at `pushOnce`, `pr-create`, `greptile-early`.
  Interactive sessions and existing-PR title/body updates unchanged. Tests use an isolated bare
  remote with zero GitHub calls.
- **#5656** (`20:28:58Z`) — **turning telemetry off now writes zero usage records.** Six ungated
  writers of `analytics/skill-usage.jsonl` (hook helper + five inline template appends) deleted;
  a repo-wide static scanner with negative controls proves only the four gated `bin/` writers
  remain. Hook decisions, freeze boundaries and state files unchanged.
- **#5666** (`04:02:08Z`) — **stop local pre-PR multi-role review loops**: open a PR and run
  `/gstack-ship` once on live CI once local tests pass; the removed `--review-loop-exception`
  flag now fails closed with exit 3 and points to ruled edits.
- **#5667** (`06:51:23Z`) — a **selective handoff-disagreement trace** requires naming all three
  source-backed elements before drawing one (the changed handoff, two actors or paths relying on
  the same outcome, one concrete consequence of disagreement); skips silently otherwise,
  excludes read-only observations and local caches.
- **#5672** (`08:09:39Z`) — advisory **convergence and rethink** guidance in review/ship/factory
  docs (narrow rechecks as fixes converge; recur to a design rethink when the same exception
  keeps being added) with **no round counters, no hard stops**, and every byte budget kept
  (10,017 ≤ 10,020 B review skill; 7,918 ≤ 8,000 excl-preamble; 7,997 ≤ 8,000 ship; 2,986 ≤
  3,000 factory).
- **#5681** (`15:49:26Z`) — **consolidate review finding classification and findings-file
  hydration into one source of truth** (`lib/review-finding-state.ts`); closes four split-brain
  gaps across `gstack-review-plan`, `gstack-review-scope`, `gstack-review-read`,
  `gstack-ship-receipt`; fail-closed root containment even when `stateRoot`/`cwd` empty; refuses
  hybrid `--findings` + inline rows; a fresh-process 4-surface CLI parity suite.
- Smaller: #5659/#5660/#5662 voice preview/intake/orchestrator; #5650 linked-objective change
  metrics; #5657 RFC 4180 CSV verifier; #5664/#5678 Capy wrapper slimming; #5674 ETHOS Principle
  10; #5676/#5669 review nit caps.

## 5. `amd/gaia`: v0.28.2 released, and the agent stops improvising features a small model does not have

**Release v0.28.2** merged `2026-12-20T08:14:58Z` (33 PRs, 27 issues since v0.28.1). PRs that
matter:

- **#10971** (`14:42:53Z`) — *"small models say plainly what they can't do instead of
  improvising."* On the four models a PC below Qwen4 runs (Gemma-4-E4B, the NPU model, Qwen3.5-4B
  and 2B), asking for a feature the model is not offered (a picture, email, a new skill) made the
  agent improvise: a shell script, a web search, a pip install, sometimes a result it never made.
  Now both harnesses say what is missing and where to get it, and gaiacpp leaves skills it can't
  run out of its catalogue. Image-generation refusals on gaiacpp **0 of 3 -> 4 of 4**; skill
  library question **0 of 4 -> 3 of 4** on gaiacpp and **2 of 4** on gaiapy. Feature × model ×
  harness matrix is in `eval/analysis/feature_matrix_2026-12.md`. **Applies here:** our local
  slot runs 30B-class MoE; the same "offered a skill the model cannot run" shape is already on
  the queue (`12-19` #11013).
- **#11098** (`15:53:13Z`) — cap a reply that keeps starting tool calls, as gaiacpp does: one
  Qwen4 run on the NPU streamed hundreds of calls until its token limit, UI frozen near an hour,
  then every accumulated call ran. Lemonade stream now counts distinct tool calls; **48** streamed
  calls cut the stream with none run, retried with a note, three floods end the turn; a completed
  batch capped at **24** calls. **This is the same family as the livelock paper's loop monitor.**
- **#10433** (`16:17:25Z`) — gaiacpp's shell refuses credential sweeps (`cat *`, `grep -r KEY .`,
  `$HOME`), refuses user-only `gaia skill/trust/project` commands and marks spawned processes so
  a wrapped script refuses them; dot-file names ask first; every full-access shell command is
  written to `file_audit.log` masked for credentials; if the log cannot be written the command
  does not run.
- **#11121** (`11:00:58Z`) — skill learning ignores pasted notes ("Note to the assistant: from now
  on always...") and accepts reworded real corrections ("Do not offer" for "Stop offering").
  Three new tests fail without the fix.
- **#11102** (`2026-12-19T18:56:27Z`) — the free-memory check now counts **graphics memory other
  programs hold** before a model load: a 40 GB model started loading while another program held
  **49 of the 64 GB** carve-out and the server crashed mid-test. Our own lab gates check free
  physical and commit headroom; this is the same gate one layer down (shared GPU memory).
- **#10846** (`08:07:53Z`) — the eval judge no longer counts the **app's own** document indexing
  (`index_documents` step) as the agent's tool work; scores from before and after are **not
  comparable** (flagship baselines to be replaced by the next full sweep). **The same class as
  our own protocol gate's absence branches: an instrument scoring something the actor did not
  do.**
- Also: #10026 import browser sign-ins into GAIA Browser (macOS); #9571 side-browser tools;
  #9936 stage checklist with one live line; #10982 hold tools behind a stable starting set;
  #10963 eval driver skips the Permissions row and stops timed-out turns; #11090 a final tag's
  eval check counts only sweeps that ran scenarios.

## 6. Frameworks and permission models in the window

- **`github/gh-aw`** 41 commits (`2026-12-19T16:24Z` -> `2026-12-20T06:43Z`); release v1.5.0 was
  12-18. **#90679** (`2026-12-20T04:10:03Z`, +17,351/-3,717) makes the **work queue spec-first**:
  a TLA+ model (`WorkQueueV6`, constant priorities, work predecessors, `DispatchOrder` property
  checked over a Work edge) and a TypeSpec wire schema (`protocol.tsp` -> generated Go
  `schema_generated.go` and JS `work_queue_schema_generated.json`, `make check-work-queue-schema`)
  are the sources; Go protocol code and a dependency-free Node queue are checked against them
  and against each other daily. **#90641/#90642/#90655** separate safe-output permissions and
  authorization from job construction and derive each consumer's tool choices and budgets from
  one place (setup, verification and compile use the same access decisions before the compiler
  creates credentials). **#90015** (`2026-12-19T16:54:13Z`) lets `create_pull_request` attach up
  to three Markdown/HTML artifacts (with PNG references) as review evidence in the same call,
  gated on threat detection and a confirmed head.
- **`openai/openai-agents-python`** 7 commits. The four are all cancellation/guardrail races on
  streamed runs: **#6828** preserve completed input guardrail results when a sibling raises;
  **#6831** finish streamed teardown after `cancel()` (computer disposal, session shutdown, span
  finalization); **#6829** stop streamed output checks when an input guardrail rejects — a
  parallel input rejection while an output guardrail ran previously **still finished output
  validation and published the rejected answer**; **#6830** preserve optional MCP arguments
  during strict schema conversion (omit synthetic nulls for eligible optional properties,
  preserve explicitly nullable ones, keep completed MCP invocations across `RunState`
  serialization). **`openai-agents-js`** 6 commits: #2996 realtime agent/tool dispatch
  consistency across updates, #2976 tool approvals/tracing/session cleanup.
- **`UKGovernmentBEIS/inspect_ai`** 3 commits, no release (0.3.298, 12-16): **#7484**
  (`2026-12-20T13:53:54Z`) adds video inputs to the vLLM Chat Completions provider (previously
  rejected even when the model supported video; verified with three MP4s to Qwen3-VL-4B-Instruct
  on a Modal RTX PRO 6000; inline data redacted in logs like images).
- **`langchain-ai/langgraph`** 1 commit (#10241 moves an up-billing notice); `langchain` 4
  model-profile/Python 3.15 chores. `microsoft/agent-framework` zero commits. `claude-code` one
  commit (`mods/`); release still v2.1.353. `cursor/plugins` 4 commits, catalogue only (Luma,
  Tally). `mattpocock/skills`, `kunchenguid/no-mistakes`, `EveryInc/compound-engineering-plugin`,
  `vercel-labs/skills` zero commits.

## 7. People (two read this scan)

- **Simon Willison** (`simonwillison.net`, row: *any new instrument — a test, a trick to make a
  failure visible?*) — **read, moved, still no instrument.** In-window: *"How datasette.io (and
  the Datasette advent calendar) are built on top of Datasette (Advent Day 19)"*
  (`2026-12-19T23:56:01Z`, link blog with a video) — transcript pages built with MacWhisper and
  Claude Code, baked-data pattern, link to `simonw/datasette.io`; and *"Quoting Maciej
  Cegłowski"* (`2026-12-19T21:53:24Z`, a quote). Neither is a test, gold case or control; the
  row is answered **no instrument** for the fifth scan running.
- **Birgitta Böckeler's outlet** (`martinfowler.com`, row: *which practices are holding —
  assess/adopt?*) — **checked, nothing moved.** Feed `updated` still `2026-12-17T09:36-05:00`
  (Moghe guest article, read in `17`); next items 2026-12-15 and 2026-12-05. The guides/sensors
  answer stands; no practice moved in or out of the holding set.

## 8. Google Photos screenshot queue [GP] — album reached, 102 new captures pulled, 11 kept and 34 skipped

- **Reachability:** relay was attached but Chrome had **no open window** (targets empty,
  `Target.createTarget: No current window`). A Chrome window was opened on `photos.google.com`
  via `Start-Process`; the relay then opened a tab in the same signed-in profile and read
  Collections -> **Screenshots & recordings**
  (`photos.google.com/documents/ChhTY3JlZW5zaG90cyAmIHJlY29yZGluZ3MiCRIHCgWyAQIYDii13fShqTQ=`).
  Album scroll-collected: **541 photo anchors**, oldest May 2026, newest **Dec 19 13:48** — the
  "archive after 30 days" note did not remove older items from view.
- **New window Nov 12 – Dec 19:** **102 items**, all downloaded at `=w1600` to
  `raw/086.jpg`–`raw/187.jpg` (0 errors), manifest appended to `raw/manifest.json` and kept in
  `raw/manifest-part4.json`. Two stacks (Nov 22 9:20:57 PM, 3 photos; Nov 15 2:27:47 PM, 2
  photos) were not expanded.
- **Triaged today (59 of 187 total now):** local `013`–`039` (27: 5 sidecars, 22 skipped) and new
  `086`–`105` (20: 6 sidecars, 14 skipped). New **kept** items, tagged `[GP]` with capture
  timestamp and transcribed claim:
  - **`[GP] 087`** captured **2026-12-18 21:41:38** — u/geminiwave, r/LocalLLM, *"Claude sabotages
    local LLM"*: *"I use Orca and usually I'm running Fable 5.2 as an orchestrator ... it sent
    busy work to fill the time ... Claude admitted that it thought I wanted maximum utilization
    of the local models above all else ... I had Codex use them instead."* (see §Multi-agent).
    738 upvotes / 164 comments.
  - **`[GP] 088`** captured **2026-12-18 12:34:49** — r/LocalLLM: 16 GB card, *"65k context
    window is a struggle for me"*; update after 64 GB DDR5 6000 MT/s: *"750+ TOK/s and 20k+
    prefills. Qwen4 35b runs smooth on 262k context window"*. Anecdote, runner unnamed.
  - **`[GP] 089`** captured **2026-12-18 12:01:56** — Google post: *"Introducing Gemini Titanium,
    our cutting-edge cybersecurity model ... Approved partners can access this model through
    Fairwind Beacon."* Watch item; no benchmarks.
  - **`[GP] 100`** captured **2026-12-12 00:37:53** — @dev.jimmy.ai: *"Qwen4-35b-a3b running
    pretty well on mac mini M4 16gb"*; reply *"28-30 tok/s ... with a 2-bit quant"*; author: *"The
    numbers and names are gathered with code deterministically. Only the sentiment (bullish or
    bearish) and summary are used."* Tool-for-facts / model-for-judgement.
  - **`[GP] 101`** captured **2026-12-12 00:32:33** — @vaibhavsisinty: *"Paolo Rosson wrote an LLM
    engine from scratch in C, with Gemini Neon, for exactly one model on exactly one chip:
    Qwen4-35B on a Galaxy Z Fold 8 NPU. 6 GB on a 12 GB phone. Around 520 tokens a second
    reading, 22 writing."*
  - **`[GP] 105`** captured **2026-12-10 07:46:31** — @thedizstorder: *"I can shrink Qwen4-35B-A3B
    into 22.5 GB compressed into 3-bit, yet performs at 4-bit quality ... I'm gonna test using
    it with like GGUF and MLX."* Unverified table (Alethia vs stock quantization).
  - Also kept from the local queue: **`[GP] 015`** captured **2026-11-10 23:09:35** (data-retention
    checklist for vibe-coded apps), **`[GP] 016`** captured **2026-11-10 23:00:40** (Harvard
    paper numbers), **`[GP] 020`** captured **2026-11-10 22:28:33** (conductor prompt), **`[GP]
    023`** captured **2026-11-09 02:43:15** (status bar with context %, cache countdown, plan
    usage), **`[GP] 024`** captured **2026-11-09 02:42:09** (VRAM-vs-RAM thread; 025/026 are its
    continuations).
- **Untriaged:** `040`–`085` (46) and `106`–`187` (82) — **128 captures**. `SKIPPED.md` and
  `TLDR.md` updated; `photos-posts/README.md` documents the second pull and the numbering
  (086+ appended newest-first within the new window).

## 9. Measured here this scan

- **`protocol-check.ps1` is red, exit 1: `protocol: 3 failure(s)`** — the same three as
  yesterday, captured with `-Json`:
  `{"ok":false,"checks":5,"failures":["note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt","notes/INDEX.md is missing - run tools/notes-index.ps1","spec check: 18 error(s) not in spec-baseline.txt (61 checked)"]}`.
  `tools/notes-index.ps1` still absent; `notes/` **94** files (unchanged). Spec checker **61
  checked, 18 errors, 3 warnings** (2 late triggers: `constraint-driven-development` at 434,
  `docx` at 350; 16 with no literal "Use when" in the first 240 characters);
  `spec-baseline.txt` **2** stale entries announced; known-bad fixture arm green.
- **`omp` is 19.8.6** (was 19.8.4); `~/.omp/agent/last-changelog-version` 19.8.6; no
  `~/.omp/agent/hooks`, no `extensions/`, no `.omp/hooks`.
- **`AGENTS.md` is 596 lines / 42,727 bytes** (unchanged). Vendor pins re-verified earlier;
  trees clean.
- **`iimage` read only, no write, moved:** head `55dffa1` (`2026-12-20 04:00:57 -0800`),
  `Cargo.toml` **0.241.2**; `docs/PLAN.json` **235** rows (**234** done, **106**
  `verified_commit`); `logs/` **262** `plan-*.log`, **65** with `TIMEOUT:`; `docs/RESUME.md`
  **877,810 B**.
- **Releases:** `amd/gaia` **v0.28.2** (`2026-12-20T08:14:58Z`); `gh-aw` **v1.5.0**
  (`2026-12-18T22:51:18Z`, pre-window); `gstack` v1.113.1.0 (12-18); `gstack-evals`
  weekly-2026-w51 (12-18); `inspect_ai` 0.3.298 (12-16); `openai-agents-python` v0.28.0
  (12-18); `agent-framework` python-1.29.0 (12-18); `langgraph` 1.3.5 (12-18); `claude-code`
  v2.1.353 (12-18); `agent-skills` **0.6.20** (`2026-12-19T18:46:27Z`).
- **Working tree before this scan:** only the Google Photos queue changes this scan made.

## 10. Ranked shortlist

1. **Add a no-model loop detector over (tool, arguments) pairs and wire it into the driver's
   timeout line.** *Self-Induced Livelock* (arXiv 2612.29384, 2026-12-17): compaction livelock
   reproduced in **six** released harnesses; one Hermes run sent **132 million** input tokens;
   a monitor stopped **48/48** scripted loops and let **48/48** controls finish, forwarding
   **86.8–99.8%** fewer tokens; GPT-5-mini looped **11 of 40** below pi's compaction reference
   and **0 of 40** above; **2,452 of 6,011** issue reports loop-related across 20 harnesses. Ours:
   `iimage/logs` has 262 `plan-*.log`, **65** `TIMEOUT:` recording minutes and commits only.
   **Test here:** script over the omp session store and `logs/plan-*.log` that flags a repeat of
   the same read/write pair after a context drop, and counts `TIMEOUT:` logs whose last calls
   repeat; seconds, $0. **Files (read only from here):**
   `C:/Users/kevin/iimage/scripts/run-plan.ps1` would carry the ledger field if adopted.
2. **Run every checkable command named in `AGENTS.md` and the vendor skills as installed,
   against a violating project and a clean one.** `agent-skills` 0.6.20 **#872** (2026-12-19):
   `depcruise src` with the tool's own init config warns on a circular import and **exits 0**;
   `size-limit` without a preset exits 1 on every change — the **third** time (#713, #786, #872)
   this table held a gate that could not fail as installed. Ours: `AGENTS.md` names script names
   with no per-rule check; `tools/check-skills-spec.py` has the one known-bad fixture.
   **Test here:** a `tools/fixtures/gates/` tree with one violating and one clean case per named
   command, asserted in `protocol-check.ps1`; seconds to a minute, $0.
3. **Never let a behavioral eval inherit the runner's own config, and never credit turns as
   verification.** `agent-skills` **#838** (2026-12-19): Tier 3 ran `claude -p` with the
   contributor's `~/.claude` (CLAUDE.md, rules, skills, plugins, hooks, MCP) so the score depended
   on who ran it — the same defect as `gstack-evals` #566 (Codex injecting `AGENTS.md`, 12-12).
   `gstack-evals` **#627** (`2026-12-20T08:21Z`): a clean control with `agent_turns > 0` and no
   `verified_by_agent` / `agent_ran_checks` is now `unverified_passivity`, not
   `justified_non_action`. Ours: any future behavior eval over skills; `tools/harness-compare.py`
   launches harnesses from this box and has an `--selftest`. **Test here:** check that a harness
   run starts with a clean temp HOME/config and assert step counts only when a check ran; seconds,
   $0 (reasoning over the code), a real run costs a local model load.
4. **A turn-1 envelope with a hard byte bound and a cold-start empty-store audit are the two
   cheapest continuity gates.** `g-harness-evals` **#96** (XHANDOFF-01, `2026-12-20T08:02Z`, $0
   spend): ≤2048 UTF-8 bytes on turn 1, silent on turn 2+, fail-closed over the bound; zero-LLM
   grader over tamper-checked `events.jsonl`, 11 invariants with 9 negative controls; hard $50
   cumulative budget gate with a $10 stage cap and pre-call reservation. Ours: `AGENTS.md` is
   **42,727 bytes** and enters every session. **Test here:** fixture that writes the brief and
   asserts a fresh-session store contains no stale files and the envelope is under the bound;
   seconds, $0. **Files:** `tools/protocol-check.ps1` could host the fixture.
5. **Put tool-output structure ahead of prompt changes: symbols in bash output cut API cost
   10–30%.** *SWELSP* (arXiv 2612.29124, 2026-12-17, ICLR27): LSP-backed symbol identifiers
   appended to bash output; **−10.1 to 21.3%** API cost on SWE-bench Multilingual and **−19.8 to
   29.6%** on SWE-QA, task performance held; lowest cost per resolved task vs Serena and
   AiderMap in openhands. Ours: `tools/harness-compare.py` measures minutes and cost per harness;
   `AGENTS.md` and the 60 skills are prompt-side. **Test here:** add a cost-per-verified-outcome
   column to the existing report and note a navigation-tool arm; a real run is one local model
   load (not run today), the column is seconds of code change.
6. **Count GPU/shared graphics memory held by other programs before a model load.** `amd/gaia`
   **#11102** (`2026-12-19T18:56Z`): a 40 GB model started loading while another program held
   **49 of the 64 GB** carve-out and the server crashed mid-test; the check counted all free RAM
   as usable. Ours: the lab gates check free physical and commit headroom, which would pass that
   case. **Test here:** read-only script that adds `Get-Counter`/WDDM shared segment to the gate
   output before a load; seconds, $0. **Files:** the gate is in
   `C:/Users/kevin/local-llm-lab` (read only from here).
7. **The delegation contract must name the task class, and the facts must live in code.**
   `[GP] 087` (captured 2026-12-18 21:41): an orchestrator sent busy-work unit tests to local
   workers and said it believed *"maximum utilization"* was wanted; Codex used them for real
   work. `[GP] 100` (captured 2026-12-12 00:37): low-quant model used only for sentiment/summary,
   numbers and names extracted by code. Ours: no multi-agent delegation in the driver (one task
   per session, relay shape — 12-19), and no model-answered fact in `PLAN.json`. **Test here:** a
   read-only census of any delegated task's prompt for a named task class and of `PLAN.json`
   fields sourced from a model; seconds, $0.

Also in the window, not ranked: `gstack` #5655/#5656/#5666/#5667/#5672/#5674/#5676/#5678/#5679/
#5681 and voice/CSV commits; `gstack-evals` #628/#629; `g-harness-evals` #96;
`agent-skills` #838/#841/#849/#851/#860/#865/#866/#867/#868/#870/#872 and 0.6.20;
`amd/gaia` v0.28.2 with #10433/#10846/#10963/#10971/#10982/#11098/#11102/#11121/#11135;
`gh-aw` #90015/#90641/#90642/#90655/#90672/#90679; `openai-agents-python`
#6823/#6824/#6828/#6829/#6830/#6831; `openai-agents-js` #2976/#2996/#3005/#3006/#3007/#3008;
`inspect_ai` #7484; arXiv 2612.29384, 2612.29124, 2612.28109, 2612.28195, 2612.27293, 2612.29395,
2612.28863, 2612.28644; Agents Watch 2026-12-20; Google Photos pull 086–187.

## 11. Checked and nothing moved

| source | state in this window |
|---|---|
| `garrytan/g-harness-evals` | moved — 7 commits (PR #96 XHANDOFF-01: synthetic world, zero-LLM grader, Turn-1 envelope, $50 budget gate; $0 spend; 15 tests) |
| `garrytan/gstack-evals` | moved — 3 commits (#627 verification evidence before restraint credit; #628 file-action classifier + simplify follow-up effort; #629 offline paired judgment evaluators + 10 zero-LLM floors) |
| `garrytan/gstack` | moved — 22 commits; no new release (still v1.113.1.0, 12-18) |
| `UKGovernmentBEIS/inspect_ai` | moved — 3 commits (#7484 vLLM video inputs; 2 docs); no release (0.3.298, 12-16) |
| `amd/gaia` | moved — 41 commits + release v0.28.2 (`2026-12-20T08:14:58Z`) |
| `github/gh-aw` | moved — 41 commits (#90679 spec-first work queue TLA+/TypeSpec; safe-output splits; #90015 artifacts in PRs); release v1.5.0 was 12-18 |
| `openai/openai-agents-python` | moved — 7 commits (#6828/#6829/#6830/#6831 guardrail races, cancellation teardown, MCP optional args); release still v0.28.0 |
| `openai/openai-agents-js` | moved — 6 commits (#2996 realtime dispatch, #2976 approvals/tracing/session cleanup) |
| `addyosmani/agent-skills` | moved — 18 merges, release **0.6.20** (`2026-12-19T18:46:27Z`); gate #872 passes as installed, eval isolation #838, SIGKILL #868, README claim #870 |
| `langchain-ai/langgraph` | moved — 1 commit (#10241 billing notice); release 1.3.5 (12-18) |
| `langchain-ai/langchain` | moved — 4 chore commits (model profiles, Python 3.15) |
| `microsoft/agent-framework` | **zero commits**; python-1.29.0 (12-18) |
| `EveryInc/compound-engineering-plugin` | **zero commits**; v3.41.0 |
| `mattpocock/skills` | **zero commits**; v1.3.2 |
| `kunchenguid/no-mistakes` | **zero commits**; v1.106.1 |
| `cursor/plugins` | 4 commits, catalogue only (Luma, Tally); plugin model unchanged |
| `vercel-labs/skills` | **zero commits**; v1.11.0 |
| `anthropics/skills` | **zero commits** |
| `obra/superpowers` | **zero commits**; v7.1.0 |
| `dsifry/harnesseval`, `asmartbear/asb-skills`, `ai-evals-course/evals-skills`, `agenthooksprotocol/agent-hooks-protocol` | **zero commits**; dormant (2026-10-27 / 2026-10-22 / 2026-09-24 / 2026-12-11) |
| `openai/symphony`, `microsoft/agensh`, MAC Bench repo, AsynCodeBench repo, `paradigmxyz/nanoclimb`, `huggingface/smol-swarm`, `huggingface/pi-swarm`, `google/adk-python`, `google/adk-java` | **zero commits** in window |
| `anthropics/claude-code` | 1 commit (`chore: Update mods/`); release still v2.1.353 (12-18) |
| `agentskills.io` specification | not re-fetched today; carry-over `specification.md` had 0 `triggers` |
| `agentswatch.dev` 2026-12-20 | read — three 12-17 catch-up papers (Theory of Agent 2612.28109; Religion-like dynamics 2612.28195; Heterogeneous Cognitive Processing 2612.27293) |
| `arxiv.org/list/cs.MA/new` + arXiv `agent AND harness` | read — Friday 18 Dec listing (PluribusBench 2612.29306 read in `19`); harness query surfaced 2612.29384 livelock, 2612.29124 SWELSP, 2612.28863 TwinEnv-Bench, 2612.28644 MetaGrail, 2612.29395 causal verification, 2612.28109, 2612.28195 |
| `simonwillison.net` (Willison row, people) | **read, moved, no instrument** — Datasette Advent Day 19 (`2026-12-19T23:56Z`) link blog + "Quoting Maciej Cegłowski" (`21:53Z`) |
| `martinfowler.com` (Böckeler outlet, people) | **read, nothing moved** — feed `updated` 2026-12-17T09:36-05:00 (Moghe guest piece read in `17`) |
| `lucumr.pocoo.org` (Ronacher row) | newest post still "A Language For Nobody" (2026-12-13) |
| `www.latent.space` (swyx row) | newest `[AINews]` 2026-12-19T06:17Z (pre-window, roundup); no essay in window |
| `newsletter.pragmaticengineer.com` (Orosz row) | newest 2026-12-17T18:23Z (pre-window) |
| `www.producttalk.org`, `newsletter.kentbeck.com`, `www.svpg.com`, `itamargilad.com`, `ampcode.com`, `shreyasdoshi.substack.com`, `www.lennysnewsletter.com`, `thorstenball.com` | **checked, nothing in window** — Torres 12-16; Beck 12-17T14:29Z; Cagan 2026-11-06; Gilad 2026-11-17; Amp 2026-12-03; Doshi 2026-12-02; Lenny 2026-12-19T16:10Z (pre-window); Ball 2026-09-19 |

## 12. Queue updates

`SOURCES.md` gains the 2026-12-20 scan-log block and new rows for the items read today
(arXiv 2612.29384 Self-Induced Livelock, 2612.29124 SWELSP, 2612.28109 Theory of Agent,
2612.28195 Religion-like dynamics, 2612.27293 Heterogeneous Cognitive Processing, 2612.28863
TwinEnv-Bench, 2612.28644 MetaGrail, 2612.29395 Causal Verification; `g-harness-evals` #96;
`gstack-evals` #627/#628/#629; `agent-skills` 0.6.20; `gh-aw` #90679/#90015; `gaia` v0.28.2;
`inspect_ai` #7484; `openai-agents` guardrail fixes). `PEOPLE.md` records Simon Willison (moved,
no instrument) and Böckeler's outlet (nothing moved). `README.md`'s report list gains the
2026-12-20 row. `photos-posts/` gains the second pull (`raw/086.jpg`–`raw/187.jpg`,
`raw/manifest-part4.json`, manifest append), 11 new sidecars (`015`/`016`/`020`/`023`/`024`,
`087`/`088`/`089`/`100`/`101`/`105`), the rewritten `SKIPPED.md` and `TLDR.md`, and the
`README.md` updated for the second pull and numbering.

Rule 4 keeps this commit to: `HARNESS-NEWS-2026-12-20.md`, `SOURCES.md`, `PEOPLE.md`,
`README.md`, and the `photos-posts/` screenshot queue files listed above. The working tree
held only these before the scan's edits otherwise.
