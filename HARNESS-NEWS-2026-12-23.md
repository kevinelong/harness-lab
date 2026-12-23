# HARNESS-NEWS-2026-12-23 — a relayed instruction is obeyed 85–96% of the time against a single agent's 36%, a timeout-counted-as-pass bug recurred in a second scoring path, and 13 shown skill descriptions opened 0 skills in 18 pilot sessions

**Scanned 2026-12-23**, window = `2026-12-22T16:15Z` -> `2026-12-23T16:15Z`.
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api`-equivalent `curl` over `garrytan/g-harness-evals`,
`garrytan/gstack-evals`, `garrytan/gstack`, `amd/gaia`, `UKGovernmentBEIS/inspect_ai`,
`openai/openai-agents-python`, `anthropics/claude-code`, `addyosmani/agent-skills`,
`anthropics/skills`, `obra/superpowers`, `mattpocock/skills`, `cursor/plugins`,
`EveryInc/compound-engineering-plugin`, `kunchenguid/no-mistakes`, `vercel-labs/skills`,
`langchain-ai/langgraph`, `microsoft/agent-framework`, `github/gh-aw`, `openai/symphony`,
`NVIDIA/SkillEvaluator`; `curl` over `agentswatch.dev/daily/2026-12-23/`, arXiv API and
`arxiv.org/abs/*`, `arxiv.org/list/cs.MA/new`, `export.arxiv.org` listing queries,
`allpurpose.com`, `labs.scale.com`, `vals.ai`, `simonwillison.net`, `lucumr.pocoo.org`,
`martinfowler.com`, `raw.githubusercontent.com` (claude-code CHANGELOG, g-harness-evals
corrections), `api.github.com/rate_limit`; `web_search`; browser relay on Google Photos;
`omp --version`; `powershell -NoProfile -File tools/protocol-check.ps1`; reading
`photos-posts/raw/130.jpg`–`raw/141.jpg`; `jq`/`grep`/`wc`/`ls` over local files and the
vendored skill pins. Nothing outside this repository was modified.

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
rankings; a team raised its coding-agent cap sixfold on a 74% acted-on comment rate).

Pages read first-hand, one per claim family below:
https://agentswatch.dev/daily/2026-12-23/ ,
https://arxiv.org/abs/2612.35728 , https://arxiv.org/abs/2612.34628 ,
https://arxiv.org/abs/2612.36191 , https://arxiv.org/abs/2612.36104 ,
https://arxiv.org/abs/2612.36803 , https://arxiv.org/abs/2612.36177 ,
https://arxiv.org/abs/2612.36092 , https://arxiv.org/abs/2612.36540 ,
https://arxiv.org/abs/2612.37611 , https://arxiv.org/abs/2612.37271 ,
https://arxiv.org/abs/2612.37485 ,
https://allpurpose.com/research/collective-intelligence-at-scale ,
https://labs.scale.com/leaderboard/cooperation-bench ,
https://www.vals.ai/benchmarks/swarm_speed ,
https://github.com/garrytan/g-harness-evals/pull/152 , `/153` , `/154` , `/155` , `/156` , `/157` ,
`/125` , `/126` , `/127` ,
https://raw.githubusercontent.com/garrytan/g-harness-evals/main/docs/corrections.md ,
https://github.com/garrytan/gstack-evals/pull/631 , `/640` , `/642` , `/643` , `/644` , `/645` ,
`/646` ,
https://github.com/garrytan/gstack/pull/5797 , `/5782` , `/5798` , `/5800` , `/5781` , `/5804` ,
https://github.com/anthropics/skills/pull/2448 ,
https://github.com/vercel-labs/skills/pull/3301 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/7487 ,
https://github.com/openai/openai-agents-python/pull/6980 ,
https://github.com/EveryInc/compound-engineering-plugin/pull/2209 ,
https://github.com/addyosmani/agent-skills/pull/890 , `/891` , `/895` , `/896` ,
https://github.com/github/gh-aw/releases/tag/v1.5.5 ,
https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md ,
https://simonwillison.net/2026/Dec/23/boris-cherny/ , https://lucumr.pocoo.org/ ,
https://martinfowler.com/feed.atom ,
Google Photos automatic album Screenshots & recordings (via relay, see section 3) and
`photos-posts/raw/130.jpg`–`raw/141.jpg`.

**The day in one sentence: wiring a model into a team cuts how often an injected instruction
reaches executing agent but raises how often it is obeyed — 36% attack success for a single
agent against 73% for a chain, with obedience 36% against 85–96% — while the eval lab's
timeout-counted-as-pass mistake recurred in its canary and model-release code after five
studies were rescored for it the day before, and the weekly skill benchmark's pilots on two new
models showed all 13 gstack skill descriptions and opened none of them in 18 sessions.**

- **Multi-agent and swarm architecture (priority, in-window):**
  - **"Self-Managing Agent Teams Achieve Collective Intelligence" / SMAT** (arXiv
    **2612.34628**, Zhang, Li, Bai, Guo, Han and Bai, submitted **2026-12-21**): every member
    holds equal authority to recruit, pause and remove peers and to curate shared context,
    instead of a designer fixing roles or one orchestrator deciding. Reported on the five
    hardest ProgramBench tasks: exceeds **Union@16** (pooled successes of sixteen independent
    runs) by **8.36 percentage points on average at 35.1% lower total cost**, surpassing it on
    four of five; on FFmpeg **48.67%** hidden-test pass rate against **18.68%** for Union@16 at
    about the same cost ($193 vs $194), where doubling independent runs from 8 to 16 raised
    coverage only **17.76% -> 18.68%**; ahead of a 24-hour single agent by **+16.12 pp at 25.7%
    lower cost**, a lead-agent delegation baseline by **+11.94 pp at 44.1% lower cost**, and a
    fixed 32-agent team by **+8.91 pp at 43.2% lower cost**. A separate build grew from 1 to
    **147** active members in under 19 minutes and built an SMT solver over ~3 hours that
    outscored the winning solvers of all five SMT-COMP 2026 tracks **in the authors' own local
    evaluation**. Caveats (Agents Watch 12-23): all results are the authors' own local
    evaluation, not a submitted benchmark or competition entry; ProgramBench/Terminal-Bench ran
    GPT-6.2 Sol through Copilot, SMT used GPT-6.3 Astra; SWE-sweep comparisons use published
    baselines, not reruns; no threats-to-validity discussion of baseline tuning.
  - **"FinMAS: Evaluating Indirect Prompt Injection in Financial Multi-Agent Systems"** (arXiv
    **2612.35728**, Wang, Pirmorad and Ji, submitted **2026-12-21**): 57 financial tasks across
    five divisions, 22 injection objectives, 1,188 runs per topology on Claude Sonnet 4.
    **Attack success rises monotonically with delegation: single agent 36%, star 49%, mesh 55%,
    chain 73%**, and the single-to-chain gap holds in every division. The factorization: the
    single agent reaches the payload in **100%** of runs and obeys it **36%** of the time, while
    the chain reaches it **86%** and obeys **85%** (star 51/89, mesh 61/96). A payload present in
    the executor's context but not relayed is acted on **5.7%** of the time, against **84.8%**
    when a teammate relays it. Across three models on two divisions, Llama 4 Scout goes
    **10.5% -> 57.6%**, Sonnet 4 **39.9% -> 81.3%**, gpt-oss-120b **98.1% -> 93.0%** (interval
    includes zero). Requiring the executor to authorize each call against the user request cuts
    chain obedience **84.9% -> 57.6%** and chain attack success **73.1% -> 49.4%** at **100%**
    utility; ported single-agent defenses do not close the relayed path, and an out-of-band
    verifier reaches zero only by collapsing utility to **13–43%**. Caveats: one unadapted
    attack technique, three models/two divisions for the cross-model cells, every teammate runs
    the same model, pre-seeded simulation with a boolean state-diff score.
  - **"SwarmZoo: A Diagnostic Benchmark for Multi-Agent HPC Job Scheduling"** (arXiv
    **2612.36191**, Jin and Raghavan, submitted **2026-12-22**): nine PettingZoo environments
    that add one mechanism at a time (job ordering, heterogeneous routing, simultaneous
    dispatch, owned/shared clusters, failures, partial visibility, self-interested ownership).
    On the contention environment over 20 paired seeds, mean turnaround is **9.73 ticks for
    random choice** against **24.55 for first-come-first-served** and **24.49 for
    shortest-job-first** on the same cluster, because identical deterministic agents collide on
    the same job; ranking job+cluster pairs together brings SJF to **10.21** and a message-
    passing protocol to **9.28**. MARL does not close the gap: largest sampled-policy-minus-
    random gap ~**0.6 ticks** across seven canonical workloads, unchanged at 5x training budget
    (MAPPO 9.63 -> 9.66; IPPO 9.56 -> 9.70). Three zero-shot open-weight models are worse than
    random, with Llama 3.1 8B at **20.26 vs 10.03** ticks and **256 vs 139** lost dispatches per
    episode. The point for benchmark design: an aggregate score cannot separate losing to
    contention from losing to priority; report against a **decorrelated baseline**, not only a
    greedy one. Caveats: discrete-time simulator, three training seeds, three models on one
    environment.
  - **"The Winner Effect in LLM Multi-Agent Systems"** (arXiv **2612.36104**, Li, Wei and Li,
    submitted **2026-12-22**): ten models on 120 closed MMLU-Pro questions and 60 open
    questions. A displayed **6-0** win record raises adoption of a source's answer with
    log-odds coefficient **+0.068** (Holm p = 0.013) and a **0-6** record lowers it by
    **-0.182** (p = 5.3e-5), with the push from a losing record larger than the pull from a
    winning one in 9 of 10 models; recent contests count more, and a 6-0 record on one of
    several agents raises agreement about as much as an **additional agent** giving the same
    answer. Four of nine hypotheses are unsupported. Panel aggregation partly measures deference
    to whoever is labelled a winner; caveat: provider-default sampling, effects are shifts in
    adoption probability, not accuracy.
  - **"InsightLeak: Shared Reasoning Traces Reveal Private Tasks in Multi-Agent Federation"**
    (arXiv **2612.36803**, Sun, Lui, Cheng, Sun and Wang, submitted **2026-12-22**): on a
    shared trace library, Qwen3-32B BM25 retrieval links **46.7%** of uploads to their source
    among 280 candidate tasks against **0.36%** by chance despite only **0.32%** corpus 4-gram
    overlap; matched deletion traces the signal to a few **source anchors** (constants and rare
    words). A client-side filter that strips the contributor's own anchors before upload needs
    no model call and drops direct matching to about **2% or less** across six models (task
    accuracy +0.3% gpt-oss, +2.2% R1-14B, both intervals include zero), but an informed server
    holding a candidate catalog, model family and client prompts can regenerate shadows for
    each candidate and identify up to **77.8%** (64.6–77.8%) of filtered uploads. Any shared
    memory/experience library is a disclosure channel with a measurable attribution rate.
  - **All Purpose, "Collective Intelligence at Scale"** (published **2026-12-22**, All Purpose
    Research Team; paper "coming soon"): teams of up to **2,048** agents given two hours to
    rebuild pandoc (ProgramBench) with Haiku 5.5 workers. **512 workers + an Opus orchestrator
    passed 67.3%** of hidden tests; **2,048 self-organized workers passed 62.5%**; a **single
    Opus agent in Claude Code passed 61.7%** and cost about **1.5x** the whole 512-worker team
    plus orchestrator. Other results: 8 agents matched one agent's best atom-shuttling score in
    **1/10 the time at <1/2 the cost**; a mixed 15-agent team (5 each of GPT-6.2 Sol, Gemini 4
    Neon, Opus 5.5) won **85%** of head-to-head matchups at **$1,499**, against all-Sol 75%
    ($1,733), all-Neon 40% ($1,635), all-Opus 0% ($1,013); scaling λ was **0.39** (qubit
    reuse), **0.28** (atom shuttling), **0.12** (ion laser pulses), and quadrupling 32 -> 128
    agents barely reduced time. Two interventions with numbers: a *wake an idle worker on task
    completion* rule raised hidden-test pass rate **35.7% -> 57.3%** on 512 Haiku agents;
    prompting the orchestrator to form **52 crews** got all 512 started within ~7 minutes
    (**67.3%**); reducing worker reasoning from high to medium saved **$0.21** on workers but
    added **$2.75** of orchestrator spend (**~15% more expensive**, little performance change).
    Caveat: vendor research; the 512/2,048 points are single runs in a larger sandbox; all team
    configurations were chosen by the authors.
  - **Scale Labs, "Cooperation Bench"** (leaderboard published **2026-12-23**): 75 tasks in one
    simulated property-management company (21 staff, 11 tools), 22 models x 3 runs = 4,950
    (4,948 scored), up to 4 hours per run, scored on end state by Claude Opus 5.5 (which is
    also on the board). **Pass^3**: GPT-6.3 Astra (Codex) **48.0%**, GPT-6.2 Astra 38.7%,
    Claude Fable 5.2 36.0%, Gemini 4 Neon 22.7%, Claude Opus 5.5 6.7%; **9 of 22 models scored
    0%** (no task passed in all three runs) and 4 more passed only 1 of 75. **Collaboration
    tasks averaged 7.4%** pass against **13.7%** for coordination. Caveats stated by Scale:
    models run in different provider harnesses (Claude Code, Codex, Gemini CLI, Grok Build,
    Muse Code, OpenCode), so each score is model+harness together; judge dependence; 50 private
    tasks not released.
  - **"ContextProv: Visual Diagnosis of Context Assembly Provenance in Multi-agent Systems"**
    (arXiv **2612.37271**, submitted **2026-12-22**): a provenance schema and reconstruction
    pipeline for when a harness assembles an agent's context and omits needed or retains wrong
    information; a visual analytics tool for diagnosing context-assembly failures.
  - **"Threshold-Based Leader Selection in Heterogeneous LLM Agent Teams"** (arXiv
    **2612.37485**, submitted **2026-12-22**): leadership structures can help, but appointing
    the wrong leader degrades performance; an LLM evaluator summarizes leadership signals per
    episode and appoints a leader only when evidence crosses a threshold, instead of
    episode-local or unstructured long-horizon memory. (Abstract read, no numbers in it.)
  - **"DeepSWE-Pro: Can Coding Agents Complete Long-Horizon Tasks with Interdependent
    Requirements?"** (arXiv **2612.37611**, Wang et al., submitted **2026-12-22**): 227 tasks
    across 94 repositories and 22 languages; broader functional scope (8.95 vs 6.98 units) and
    dependency depth (5.17 vs 2.98) than DeepSWE; dependency chains of >=4 units cover **73.07%
    vs 17.01%** of tasks. Under one unified scaffold the highest **pass@1** among nine frontier
    models is **49.78%**; trajectories show patches that pass checks for individual behaviours
    yet violate shared constraints when the behaviours interact.
  - **Checked, unchanged in window:** Vals Swarm Speed (`dateModified` still **2026-11-23**),
    SWE-Team-Bench (published 2026-11-28), AsynCodeBench (published 2026-09-26), OpenCollab
    v3 (last updated 2026-10-18), `openai/symphony` (last commit 2026-09-15).
- **Harness architecture, evaluation harnesses, hooks, permissions, and cost per verified
  outcome (in-window):**
  - **`g-harness-evals` — the Windows ledger and byte-stable receipts:** **#152** (merged
    15:21Z) — the budget ledger, which enforces spending limits, did not work on Windows:
    `fsyncPath` opened files read-only and flushed directories, and Windows refused both with
    `EPERM: operation not permitted, fsync`, so **every ledger user stopped at its first
    durable write**; ledger reservation tests were **6 of 8 failing** on `main`, 8 of 8 after.
    **#153** (15:27Z) — on a default Windows clone `bun run verify` said published data did not
    match its receipts because Git for Windows rewrote line endings and the hashed bytes
    changed; fixed with per-folder `.gitattributes` `* -text` (root file cannot change — a
    public-safety check refuses it), including five files stored with Windows line endings.
    **#154** (15:38Z) — `quick-eval` grades in a throwaway no-network Docker container when
    Docker works (first run downloads a ~75 MB pinned Bun image), falls back to local grading
    and prints one line saying so; mock scorecard and 12 test solutions get identical verdicts.
    **#155** (15:48Z) — simplify runner stage 0 defaults to Docker; snippet runner no longer
    loads `.env`.
  - **`g-harness-evals` — the timeout-counted-as-pass mistake recurred in two missed scoring
    paths, and Codex ran without model settings:** corrections page, **2026-12-23**:
    - *Regression canary baseline*: the shared scoring rule says a time limit and a harness
      error are fails, but the canary's `passed` function never checked how a try ended —
      "the mistake we corrected in five studies on 2026-12-22, in a second place we had
      missed". Rescored from unchanged records, Opus 5.5 gstack figures move: first baseline
      **84 -> 81 of 90** (was published 85 -> 83; 5 worse, 1 better, p 0.11), second
      **83 -> 81** (was 85 -> 82; p 0.66), without-gstack Opus **82** (was 84/83); no verdict
      changes, but the first baseline is close to the canary's flag at p 0.10. The new-model
      command (`scripts/model-release/release.ts`) had the same mistake and is fixed; found by
      outside contributor **Barack-zero-to-one** (#120, #122).
    - *Nine studies on GPT-6.2 Sol*: they used **Codex 0.165.0**, which does not know the
      model and **ran it without its settings on generic fallback settings**; direction of
      effect unknown ("could be too high or too low"); Codex 0.170.0+ knows the model.
    - *GPT-6.3 Astra scoreboard*: both coding runs used Codex 0.165.0 and fell back to generic
      settings; the lab **withdrew the advice to use it**; Codex 0.177.3+ knows the model.
    - **#156** (open, 16:00Z): nightly regression canary moved to **Claude Opus 5.6 / GPT-6.3
      Astra** with new baselines — passes stay: 79 -> 83 of 84 (gstack, Opus 5.6), 27 -> 28 of
      30 (gbrain, Opus 5.6), 40 of 42 (gbrain, GPT-6.3 Astra); **0 false alarms** in 18
      same-release comparisons; task lists shortened after trials ran; chance a 30-point drop
      is confirmed (modelled) 94% / 20% / 48%. **#157** (open, 16:02Z): the answer-key audit
      missed downloads that hide origin (a GitHub/Hugging Face address built with a
      variable/command/format, or a download piped straight to a shell); the flag is a lead,
      not a verdict; `pin.json`'s "catches every fetch" claim corrected. Found by
      Barack-zero-to-one (#128).
  - **`gstack-evals` — weekly benchmark moved to new models; pilots showed 13 skill
    descriptions and opened 0 skills:** **#642** (merged 06:58Z): weekly benchmark tests gstack
    on **Claude Opus 5.6** from this Friday, needs Claude Code **2.1.354** (sha256-checked);
    Gemini 4 Neon stays on 2.1.312 but now gets its **real 1,048,576-token window** (the old
    version compacted Neon sessions at 200,000 tokens). Skill descriptions are checked: Opus
    5.5, Opus 5.6 and Neon each received all **13** gstack descriptions with built-in skills
    off; with built-ins on, a user on a 200K window can lose all 13. Series separated so numbers
    never mix across models. **#643** (merged 07:57Z): new evals judge with **Opus 5.6 /
    GPT-6.3 Astra**; GPT-6.3 Astra costs **4x** GPT-6.1 Sol per token, so worst-case judged
    session rises **$0.80 -> $3.20**; `waste` no longer counts review rounds past a cap (there
    is no cap). **#644** (07:37Z): when the newest commit past the release gate is Stable
    itself, compare Stable with the Stable before it plus no gstack instead of running nothing.
    **#645** (09:59Z): active evals on Claude Code 2.1.354; Opus 5.6 in loop templates; Grok
    4.7 takes 500,000 and GPT-6.1 Sol a 922,000-token prompt sent by the adapter; #643 had also
    swapped the two readers of a finished study and broke rereading saved replies (fixed).
    **#646** (10:15Z): both weekly pilots passed — all **18 sessions graded on all 3 arms**.
    **No session opened a gstack skill, on either model**, while every session saw the full
    skill list with descriptions; Neon cost **$2.61 / $2.72 / $2.38** per session on main /
    stable / no-gstack (plan $2.09 / $1.91 / $2.07) and one Neon session stopped on its $5
    allowance; Opus cost **$0.36 / $0.34 / $0.27** (plan $0.48 / $0.48 / $0.31); this week's
    limits lowered from $1,145 to **$1,116**; Claude Code 2.1.354 works in **400,000** tokens
    on Opus 5.6, not 1,000,000 (correcting pre-run change 12). **#631** (merged 12-22 22:15Z):
    a scorer that checks whether AI status messages are useful, **v4** blind result on 45
    unseen messages: **33 correct** against 23 for failing every message; it **missed 0 of 23
    bad** but **rejected 12 of 22 good** (7 of 10 good real ones) — **advisory only**, not for
    blocking or ranking.
  - **`gstack` — review continuity and a fail-closed check that blocked every command:** **#5800**
    (merged 14:32Z): since 1.113.2.0 the destructive-command check blocked **every** shell
    command where Bun was not on PATH — even `echo test` — in `claude -p`, Agent SDK programs,
    `codex exec` and CI jobs, because a check that cannot run blocks commands in an unattended
    session; now it looks for another Bun (`./setup`'s saved path, `$BUN_INSTALL/bin`,
    `~/.bun/bin`, `~/.local/bin`) and verifies it starts. **#5797** (15:57Z): an outside voice
    saved under another round's number no longer blocks a PR with `REVIEW_TREE_MISMATCH`; a
    stop saved with no reason can be lifted by one named command. **#5782** (15:39Z): a change
    whose review found a serious problem the author **left out of the review log or logged as a
    small note** no longer lands; saved replies count, and an author cannot mark a serious
    finding down. **#5798** (13:50Z): documentation audits, fix loops and test writing no longer
    stop after a set number of rounds — only a repeated identical failure stops; this finishes
    #5784/#5791 removing the same caps from code and plan reviews. Open: **#5781** reviewers
    flagging the user's own text going to the model the user chose; **#5804** `/autoplan` looks
    for a bigger outcome on every plan (recommended off).
  - **`UKGovernmentBEIS/inspect_ai` #7487** (merged 15:56Z): a canary run hit a false tamper
    check `event_mismatch` — garbage-collected `aiohttp.ClientSession` "Unclosed client
    session" log records arrived while the sample buffer subscriber was running; the transcript
    skips a subscriber already in a callback, so the records reached the `.eval` file but not
    the tamper-evident store. Tests only: closes leaked sessions and pins the current behavior;
    the transcript fix is #7485.
  - **`openai/openai-agents-python` #6980** (merged 11:17Z): manual compaction could **silently
    drop items appended after the last stored response** (e.g. a turn ending with a local tool
    result where the runner defers compaction); the session now invalidates the retained
    response ID before a nonempty write, `auto` mode falls back to local input, explicit
    `previous_response_id` requires a fresh ID.
  - **`EveryInc/compound-engineering-plugin` #2209** (merged 15:10Z): when a `ce-code-review`
    reviewer cannot write its artifact file (e.g. sandboxed child with no write access), it
    sent only the compact return; the merge step needs `why_it_matters` and `evidence` to keep
    a finding, so **every finding it couldn't rebuild was dropped**. Now the full analysis is
    returned and the parent saves it. #2199 (12-22) defaults cross-model to Opus 5.6/Sonnet 5.6.
  - **`github/gh-aw` v1.5.5** (released **2026-12-23T05:22:28Z**): compiler restructuring;
    **breaking**: undecodable frontmatter settings now fail compilation and name the setting
    instead of warning and writing a lock file; Jira/Linear/Azure DevOps native tools replaced
    by the declarative connector runtime (read profiles and write effects configured in
    `.github/workflows/connectors/<provider>.md`); `tools.github.repos` -> `allowed-repos`,
    `roles` and others removed. (v1.5.4 was read yesterday.)
  - **`vercel-labs/skills` #3301** (merged 06:25Z): two optional supply-chain settings —
    `git.minimumAge` (minutes before a commit can be installed; positive value enables
    signature verification by default) and `git.verifiedOnly` (require verified GitHub commit
    signature; age enforcement also checks GitHub's independently recorded verification
    timestamp because git timestamps can be backdated). Precedent research cites mise and pnpm.
  - **`anthropics/skills` #2448** (merged 12-22 19:49Z): `claude-api` skill updated to Claude
    Opus 5.6 / Sonnet 5.6; **async tools need a hand-written loop because the tool runners don't
    support them**; new SDK guides (Rust, C# Managed Agents, Ruby batches/Files); `user-profiles`
    subcommand.
  - **`addyosmani/agent-skills` 0.6.21** (released 12-22 22:03Z; our pin is `1401c8b`,
    2026-10-03): **386 commits and 214 files** behind upstream; fixes in the release include
    `performance-optimization` no longer marking every API response `public` (Authorization
    leak), `api-and-interface-design` recording a declined charge in the idempotency example
    (claimed row stayed `in_progress` forever), `deprecation-and-migration` keeping inserts
    working in the expand/contract step (NOT NULL column broke inserts between deploys),
    `hooks` keeping `#`/`%` placeholders literal in simplify-ignore, OWASP 2025 ordering, and
    an OpenCode install-path paragraph.
  - **New papers on skills and self-improvement:** *How Are Agent Skills Licensed?*
    (arXiv **2612.36540**, 12-22, Guo, Li, Liu): **1.18M** unique skills collected from
    ClawHub, SkillsMP and 23 vendors, ~942,000 analysed; **85.7%** state no licence, **22%** of
    licensed skills state it only outside the field installers read, ClawHub's platform
    **MIT-0** label contradicts **87.7%** of authors declaring a licence, 2 in 5 unlicensed
    SkillsMP skills should have inherited their repo licence, 1 in 17 multi-version skills
    changes licensing, and **7.3%** of pairs among the 1,000 most-installed licensed skills
    cannot be used together in a closed commercial service. *Rewriting Their Own Rules*
    (arXiv **2612.36177**, 12-22, Xiangdong Zhang): self-improving coding agents rewrite their
    own system prompt and keep changes that satisfy **visible tests**, half of which contradict
    the specification; prompts selected by a hidden correct suite violated the spec on
    **24.3 pp fewer** problems (all five fresh seeds; **22.0 pp** fewer over ten seeds on an
    unused holdout). Every verifier proposed a prohibition against test-fitting, but the
    visible-test gate rejected it (`+` visible score); deleting the prohibition passed the
    visible gate in all **40** training blocks and the hidden gate in 8, raising violations to
    visible-verifier levels. A gate with **2–3 correct tests per problem** did about as well as
    the hidden suite; one wrong test in the full suite removed the advantage. Actionable: audit
    a verifier by scoring a prompt with and without its prohibition.
  - **"Who Is Watching Now, LLM or Human? How People Supervise AI Agents Once Approval Is
    Automated"** (arXiv **2612.36092**, 12-22, Chen, Zhu, Zheng): **88,787** tasks and
    **1,142,417** tool calls from real Claude Code sessions. Refusals were rare (~**3.5%** of
    inferred edit requests); in **29%** of default-mode refusals the developer typed text, and
    of **437** texts **64%** tell the agent to change approach/scope/sequence and only **5%**
    mention danger; **88%** state a requirement the developer had not given before, **69%**
    choose among options that would have worked, and the next relevant action followed the
    text **86%** of the time. The auto-mode classifier blocks ordinary commands **5.7x less
    often** than people declined, and a block carries **no new instruction**. Among 47
    developers moving from ask-first to auto, the share of tasks with a refusal fell **2.3 pp
    from 4.0%**; interruptions and plan feedback showed no clear increase. In mixed-initiative
    terms, a permission prompt is also an occasion to specify the work — automated approval and
    oversight should measure the opportunities people keep to guide work before it happens.
  - **`anthropics/claude-code`**: v2.1.356 (12-22T18:45Z) and v2.1.357 (12-23T03:05Z), both
    only "Bug fixes and reliability improvements" (no detail in CHANGELOG.md).
  - **`mattpocock/skills`**: #1642 (`domain-modeling` qualifies generic nouns) and #1643
    (internal doc links); minor.
  - **`cursor/plugins`**: only duplicate-plugin removals (#1593 lemlist, #1594 wonder);
    catalogue churn.
  - **`langchain-ai/langgraph`**: release 1.3.6 / checkpoint 4.4.2 (12-22 18:16Z) and
    `TranscriptChannel` search text (#10282); no harness-architecture change in window.
  - **`microsoft/agent-framework`**, **`google/adk-python`**, **`google/adk-java`**,
    **`amd/gaia`**: no architecture-level item in window; gaia commits are UI/desktop/npm
    fixes (#11408 zoom on backend restart, #11401 CI self-granted trust in PR reviews, #11406
    "always allow" wording, #11400 keep old answer until retry, #11399 npx).
- **Cost per verified outcome (in-window):** the closest numbers are the weekly-pilot costs
  above (Opus 5.6 **$0.34**/session vs Neon **$2.72**/session on gstack main; gstack's whole
  week planned at $1,116 with the pilots inside, full week ~$332 Opus / $390 Neon including
  machines), g-harness-evals' judged-session worst case **$0.80 -> $3.20** under GPT-6.3 Astra,
  and All Purpose's single-Opus **1.5x** the cost of a 512-worker team. No new dollar-per-
  verified-outcome report was published in window.

## 2. People (two read this scan)

- **Simon Willison** (`simonwillison.net`, row: *any new instrument — a test, a trick to make a
  failure visible?*) — **read, moved, no instrument.** In-window: a **quote** of Boris Cherny,
  *"We are entering the software singularity"* (**2026-12-23**, 10:29 am link post): Claude
  wrote a low single-digit percentage of merged code at Anthropic when Claude Code launched in
  February 2025, **more than 80%** fifteen months later and *"nearly 100%"* today, with no line
  written by hand in over a year; six-month roadmaps took 4–6 months, then 2–3, then one month,
  and the team has *"given up on long-term roadmapping"* to focus on *"improving our process
  for iterating and figuring out what to build next"*. This is a self-reported vendor quote
  with no control or measurement design; the only harness-shaped reading is that process
  iteration (not planning horizon) is the claim. Other entries: *"Using OpenTelemetry Traces
  in Datasette to fix slow SQL (Day 22)"* (12-22 11:58 pm, link blog); `datasette-export-
  database 0.3a3` (12-22 11:57 pm) fixing malicious-filename code execution *"spotted by Claude
  Opus 5.6 while I was integrating this plugin"*; `llm-anthropic 0.32` adding Opus/Sonnet 5.6;
  `asgi-gzip 0.4`; and a 12-21 research report, *"Fetching and streaming user-provided URLs
  with safehttpx"*, where Codex + GPT-6.3 Astra evaluated the library (agent-run library
  evaluation, no test, gold case or control). Row's question answered **no instrument** for the
  eighth scan running; the build-and-review usage is a usage anecdote, not an instrument.
- **Armin Ronacher** (`lucumr.pocoo.org`, row: *how does he keep agent output checkable?*) —
  **checked, nothing moved.** The newest post is still *"A Language For Nobody"*
  (**2026-12-13**, read 2026-12-15 for the oracles answer), then *"Debugging Routers"*
  (2026-12-12, not a harness claim) and *"Bob's Company"* (2026-11-28). No new post in the
  window; the row's answer stands unchanged.

## 3. Google Photos screenshot queue [GP] — album reached, no new captures, 12 local items triaged (all skipped)

- **Reachability:** the relay answered with the album tab already open (`target
  https://photos.google.com/documents/ChhTY3JlZW5zaG90cyAmIHJlY29yZGluZ3MiCRIHCgWyAQIYDijCvYvLqTQ=`,
  "Screenshots & recordings - Google Photos"). The grid's newest tile is **Photo - Portrait -
  Dec 21, 2026, 6:17:11 AM** = `raw/188.jpg`, the newest item pulled on 12-21; **no captures on
  Dec 22** and nothing newer than the 12-21 pull. No download ran; manifest stays at 201 entries.
- **Triaged today: 12 local captures, `130`–`141`** (Nov 27–Dec 1 window, from pull 2) — **0
  kept, 12 skipped**: `130` Facebook event "Tammy's 50th SURPRISE party", `131` pool-hall
  photograph, `132` Facebook events list (Code & Coffee, Live Figure Drawing), `133` Red Sonja
  comic page scan, `134` Olivetti M24 DB25->VGA video-converter pinout page (retro computing),
  `135` Boot.dev "All Courses On Sale 45% off" ad listing Learn AI Coding (advertisement),
  `136` CyberRisk Collaborative Portland Leadership Exchange event ad, `137` University of
  Oregon online master's program ad, `138` Russian pool-training video, `139` 1201 Computer
  Repair ad, `140` Stephanie Phillips comic video, `141` comments on a retro-computing post.
- **Queue totals:** **109 of 201 triaged** — **29 sidecars + 80 skipped** (was 97 = 29 + 68).
  **92 remain untriaged:** `040`–`085` (46) and `142`–`187` (46). `SKIPPED.md`, `TLDR.md` and
  `photos-posts/README.md` updated; no originals modified or deleted; nothing uploaded.

## 4. Measured here this scan

- **`omp --version` is 19.8.11** (was 19.8.6 on 2026-12-22) — **moved on our own surface**; no
  `~/.omp/agent/hooks` or `extensions/` directories added. `AGENTS.md` **596 lines / 42,727
  bytes** (unchanged).
- **`protocol-check.ps1` is red, exit 1: `protocol: 3 failure(s)`** — same three as prior
  scans: `FAIL note without a heading: 2026-11-30-omp-prompt-loop-and-fleet.txt`; `FAIL
  notes/INDEX.md is missing - run tools/notes-index.ps1`; `FAIL spec check: 18 error(s) not in
  spec-baseline.txt (61 checked)`. `tools/notes-index.ps1` still absent; `notes/` **96** files
  (unchanged). Spec checker 61 checked / 18 errors / 3 warnings; `spec-baseline.txt` 2 stale
  entries announced; known-bad fixture arm green; dashboard generation-time arm ok.
- **Vendored skill pins (read-only):** `agent-skills` `1401c8b` (2026-10-03) vs upstream
  `702dac3b` 0.6.21 (2026-12-22) = **386 commits / 214 files behind**; `anthropic-skills`
  local `867f478` (2026-12-04) vs upstream `719bc4d7` (#2448, 2026-12-22); `superpowers`
  `8ca22db` v6.4.2 (2026-09-25) vs upstream v7.1.0 (2026-12-12).
- **`tools/harness-compare.py` still has the timeout-scoring gap** from 12-22's shortlist:
  `run_argv` sets `rc = -1` on timeout (`:325`) and scoring computes `passed = acc_rc == 0`
  (`:2082`) without checking the timeout flag. Unchanged; not reproduced with a model today.
- **`harness-lab` has no `.gitattributes`**; a Windows checkout with `core.autocrlf` could
  rewrite line endings of hashed evidence exactly as g-harness-evals #153 found.
- **`iimage` (read only, no write, unchanged):** head `55dffa1` (`2026-12-20 04:00:57 -0800`),
  `Cargo.toml` **0.241.2**; `logs/` **262** `plan-*.log`, **65** with `TIMEOUT:`.
- **Google Photos queue:** manifest 201 entries; raw files 201; 109 triaged; no files outside
  this repo modified.

## 5. Ranked shortlist

1. **Fix the timeout rule in `tools/harness-compare.py` and make `--selftest` prove it.**
   `g-harness-evals` **#108** (12-22) fixed timed-out tries counted as passes in five studies,
   and **12-23's corrections** show the same mistake recurred in the **regression canary
   baseline** (rescored 85 -> 83 to 84 -> 81, p 0.11) and the **new-model command**. Ours:
   `passed = acc_rc == 0` at `:2082` ignores `run_argv`'s timeout (`rc = -1` at `:325`), so a
   stub arm that applies a passing edit and sleeps past its budget is recorded `first_run`.
   **Test here:** add that stub to `--selftest` (offline, no model) and assert the outcome is
   timeout/fail; seconds, $0. **Files:** `tools/harness-compare.py`.
2. **Give the repo byte-stable receipts and a Windows-safe ledger.** `g-harness-evals` **#152**
   (Windows `fsync` EPERM stopped every ledger write; 6 of 8 ledger tests failed) and **#153**
   (CRLF checkout changed receipt hashes; per-folder `.gitattributes` `* -text`). Ours:
   `harness-lab` has no `.gitattributes`, and `check-claims.py`/`protocol-check.ps1` hash
   files; our driver and scripts run on Windows. **Test here:** confirm what each instrument
   hashes and whether a CRLF checkout changes it; add `* -text` to any evidence folder and
   re-run `protocol-check.ps1`; minutes, $0. **Files:** `.gitattributes` (new), hashing code in
   `tools/` if it reads text files as bytes.
3. **Record "shown" and "opened" separately before claiming a skill works.** `gstack-evals`
   **#646**: both weekly pilots on Opus 5.6 and Gemini 4 Neon showed all **13** skill
   descriptions and **no session opened a gstack skill** (18 sessions); **#642** notes that
   with built-in skills on, a 200K-window user can lose all 13 descriptions; **#631** blind
   scorer v4 rejected **12 of 22** good messages. Ours: 60 vendored skills + 596-line
   `AGENTS.md`. **Test here:** add an exposure column (description shown? body opened?) to the
   next harness-comparison row and audit whether any existing `docs/HARNESS-COMPARE-*.md`
   records exposure; minutes, $0. **Files:** `tools/harness-compare.py` (report columns),
   `docs/HARNESS-COMPARE-*.md` (next run).
4. **Refresh the vendored pins and audit their licences.** `agent-skills` is **386 commits /
   214 files** behind 0.6.21 (security/correctness fixes in four skills we ship), `anthropic-
   skills` is behind #2448 (Opus/Sonnet 5.6, async tools), `superpowers` is at v6.4.2 against
   v7.1.0; the 12-22 licensing paper (2612.36540) found 85.7% of 942,000 skills state no
   licence and 87.7% of ClawHub authors contradict the platform's MIT-0 label. **Test here:**
   record the pin delta and read each vendored pack's `LICENSE`/`LICENSE.md`; `git -C ... log
   --oneline <pin>..HEAD`; minutes, $0, no model. **Files (read only for this scan):**
   `C:/Users/kevin/.omp/vendor/*`, `AGENTS.md` (pin lines).
5. **Make a fail-closed gate name its missing runtime instead of blocking everything.**
   `gstack` **#5800**: with Bun absent from PATH, the destructive-command check blocked every
   command, even `echo test`, in headless runs, because a check that cannot run blocks when
   nobody can answer. `inspect_ai` **#7487** shows the same shape in the other direction: a
   log record arriving mid-buffer write is in the `.eval` transcript but missing from the
   tamper store, a false mismatch. Ours: `protocol-check.ps1` already resolves the interpreter
   and names where it came from (README). **Test here:** run `protocol-check.ps1 -Python` with
   a nonexistent path and assert the message names it rather than an exception or generic
   failure; seconds, $0. **Files:** `tools/protocol-check.ps1`.
6. **Never drop a finding or an item at a merge/handoff boundary.** `gstack` **#5782** (a
   serious review finding left out of the review log could land), **#5797** (a round-number
   mismatch blocked the PR), `compound-engineering` **#2209** (a reviewer that cannot write its
   artifact sent only the compact return; the merge dropped every finding), and `openai-agents`
   **#6980** (manual compaction silently dropped items appended after the last stored
   response). Ours: the manager/driver merge paths and `tools/manager.py`. **Test here:**
   read-only audit of which fields are required for a finding/row to survive each merge and
   whether an empty/compact reply is distinguishable from a clean one; minutes, $0.
   **Files:** `tools/manager-loop.ps1`, `tools/manager.py`,
   `C:/Users/kevin/iimage/scripts/run-plan.ps1` (read only).
7. **Do not add multi-agent structure on the strength of a relay claim; if a subagent is
   added, test the relay path for injection and ownership.** *FinMAS* (2612.35728): relaying
   an instruction raises obedience from **36% to 85–96%** and attack success from **36% to
   73%** (chain), while an authorizing check halves chain success to 49.4% at 100% utility.
   SMAT (2612.34628) reports +8.36 pp over Union@16 at 35% lower cost, and All Purpose
   (12-22) reports 512 orchestrated agents **67.3%** vs one Opus **61.7%** (single cost 1.5x),
   but with unreplicated/vendor-run single points, and *Winner Effect* (2612.36104) shows a
   displayed record shifts answers as much as an extra agent. Ours: `run-plan.ps1` is a
   one-task-per-session relay. **Test here:** none to run now; if a swarm is ever considered,
   require a shared work queue, explicit ownership, and an injection test on any relayed
   message before shipping. **Files:** none today (design note only).

Also in the window, not ranked: arXiv 2612.36100 (Multi-Level Fault Diagnosis for LLM-based
Multi-Agent Systems — title read, abstract not fetched), 2612.37271 (ContextProv), 2612.37485
(Threshold-Based Leader Selection), 2612.37611 (DeepSWE-Pro: 227 tasks, 49.78% best pass@1,
interacting constraints); `g-harness-evals` #154/#155 (Docker grading default; `.env` no longer
loaded by snippet runner), #156/#157 open; `gstack` #5798/#5800/#5797/#5782; `gstack-evals`
#640 (temporary blind-answers exception removed), #642–#646; `anthropics/skills` #2448;
`vercel-labs/skills` #3301; `addyosmani/agent-skills` 0.6.21 + #886/#887/#889/#890/#891/#895/
#896; `inspect_ai` #7487; `openai-agents` #6980; `compound-engineering` #2209/#2199; `gh-aw`
v1.5.5; `anthropics/claude-code` v2.1.356/357; `mattpocock/skills` #1642/#1643;
`cursor/plugins` #1593/#1594; `langgraph` 1.3.6; `amd/gaia` #11399/#11400/#11401/#11406/#11408.

## 6. Checked and nothing moved

| source | state in this window |
|---|---|
| `garrytan/g-harness-evals` | moved — **4 merged PRs** (#152 Windows ledger fsync; #153 per-folder `.gitattributes`; #154 Docker quick-eval grading; #155 stage0 Docker default) + 2 open (#156 canary on Opus 5.6/GPT-6.3 Astra; #157 answer-key audit flags hidden downloads) + **3 corrections dated 12-23** (canary timeout scoring rescored; nine GPT-6.2 Sol studies ran Codex 0.165.0 without model settings; GPT-6.3 Astra scoreboard withdrew advice) |
| `garrytan/gstack-evals` | moved — **7 PRs**: #642 weekly on Opus 5.6 + Neon 1,048,576 window; #643 judges Opus 5.6/GPT-6.3 Astra ($0.80 -> $3.20 worst case), no review-round cap; #644 Stable-vs-Stable compare; #645 active evals on Claude Code 2.1.354; #646 pilots passed (no skill opened in 18 sessions, $27.27); #631 delegation UX scorer v4 blind (advisory, 33/45); #640 blind-answers exception removed |
| `garrytan/gstack` | moved — ~10 PRs incl. **#5800** headless commands blocked when Bun not on PATH; **#5797** outside-voice round mismatch + lift-stop; **#5782** serious finding left out of log; **#5798** no round caps in doc audits/fix loops; open #5781/#5804/#5790/#5713/#5807/#5805/#5806 |
| `amd/gaia` | moved — UI/desktop/npm fixes (#11408 zoom preserved on backend restart; #11401 CI checks self-granted trust in PR reviews; #11406 "always allow" wording; #11400 keep old answer until retry; #11399 npx) |
| `UKGovernmentBEIS/inspect_ai` | moved — **#7487** false tamper-check mismatch from mid-buffer log record; plus test hardening (#7488, #7515, #7551, #7570 eval.yaml loader typing); no release |
| `openai/openai-agents-python` | moved — **#6980** stale compaction response IDs dropped appended items; dependency bumps; no release in window |
| `anthropics/claude-code` | moved — **v2.1.356** (12-22T18:45Z), **v2.1.357** (12-23T03:05Z), both "Bug fixes and reliability improvements" |
| `addyosmani/agent-skills` | moved — **0.6.21** (12-22T22:03Z), 386 commits / 214 files past our pin; #886/#887/#889/#890/#891/#895/#896 |
| `anthropics/skills` | moved — **#2448** claude-api skill to Opus 5.6/Sonnet 5.6, async tools require hand-written loop, new SDK guides |
| `vercel-labs/skills` | moved — **#3301** `git.minimumAge` + `git.verifiedOnly` supply-chain settings; 4 commits |
| `EveryInc/compound-engineering-plugin` | moved — **#2209** reviewer artifact-write failure no longer drops findings; #2199 Opus 5.6/Sonnet 5.6 defaults; #2204/#2205 open |
| `kunchenguid/no-mistakes` | moved — 4 commits (#1932 skip Review with Push scheduled fails at once; #1931 fail-closed GetChecks on partly unreadable rollup; #1832 surface review-bot comments before all CI checks finish; #1933 Windows drive-letter gate dirs) |
| `github/gh-aw` | moved — **v1.5.5** (12-23T05:22Z): breaking compiler restructure, undecodable settings fail compile, native Jira/Linear/Azure DevOps replaced by connectors, renamed/removed fields; many commits |
| `mattpocock/skills` | moved — #1642 domain-modeling wording, #1643 internal links; minor |
| `cursor/plugins` | moved — duplicate removals only (#1593 lemlist, #1594 wonder) |
| `langchain-ai/langgraph` | moved — 1.3.6 / checkpoint 4.4.2 and TranscriptChannel search text (#10282) |
| `microsoft/agent-framework` | checked — last commit 12-21 (outside window); python 1.29.0 (12-18) |
| `obra/superpowers`, `NVIDIA/SkillEvaluator`, `openai/symphony`, `microsoft/agensh`, `dsifry/harnesseval`, `asmartbear/asb-skills`, `ai-evals-course/evals-skills`, `agenthooksprotocol/agent-hooks-protocol`, `paradigmxyz/nanoclimb`, `huggingface/smol-swarm`, `huggingface/pi-swarm` | **zero commits** in window; superpowers v7.1.0 (12-12) still newest; Symphony dormant 2026-09-15 |
| `agentswatch.dev` 12-23 | **read** — FinMAS (2612.35728), SwarmZoo (2612.36191), Self-Managing Agent Teams (2612.34628), Winner Effect (2612.36104), InsightLeak (2612.36803), with assessments and caveats |
| `arxiv.org/list/cs.MA/new` + arXiv API `cat:cs.MA`, `cat:cs.SE` | **read** — surfaced the above plus Rewriting Their Own Rules (2612.36177), Who Is Watching Now (2612.36092), How Are Agent Skills Licensed (2612.36540), DeepSWE-Pro (2612.37611), ContextProv (2612.37271), Threshold-Based Leader Selection (2612.37485), Multi-Level Fault Diagnosis (2612.36100, title only) |
| `allpurpose.com/research/collective-intelligence-at-scale` | **read, new (2026-12-22)** — 2,048 self-organized 62.5% vs 512 orchestrated 67.3% vs single Opus 61.7% (1.5x cost); mixed team 85%/$1,499; wake-up 35.7% -> 57.3%; 52 crews; worker effort cut costs more at orchestrator; vendor research, paper "coming soon" |
| `labs.scale.com/leaderboard/cooperation-bench` | **read, new (2026-12-23)** — 75 tasks, 22 models, pass^3 GPT-6.3 Astra 48.0% / Fable 5.2 36.0% / Neon 22.7%; 9/22 models 0%; collaboration 7.4% vs coordination 13.7%; harness confound disclosed; judge Opus 5.5 on board |
| `www.vals.ai/benchmarks/swarm_speed` | **checked, unchanged** — `dateModified` 2026-11-23; no update in window |
| `SWE-Team-Bench`, `AsynCodeBench`, `OpenCollab` | **checked, unchanged** — published 2026-11-28 / 2026-09-26 / v3 updated 2026-10-18 |
| `simonwillison.net` (Willison row, people) | **read, moved, no instrument** — Boris Cherny quote (2026-12-23 10:29 am; 80% -> nearly 100% of merged code, gave up long-term roadmaps); OpenTelemetry Datasette post; export-database security fix spotted by Opus 5.6; `llm-anthropic 0.32`; safehttpx evaluation (Codex + GPT-6.3 Astra) |
| `lucumr.pocoo.org` (Ronacher row) | **checked, nothing moved** — newest still "A Language For Nobody" (2026-12-13) |
| `martinfowler.com` (Böckeler outlet) | **checked, nothing moved** — feed `updated` still 2026-12-21T15:38-05:00 ("Fragments: December 21", read 12-22) |
| `www.latent.space`, `newsletter.kentbeck.com`, `newsletter.pragmaticengineer.com`, `www.lennysnewsletter.com`, `www.producttalk.org`, `www.svpg.com`, `itamargilad.com`, `ampcode.com`, `shreyasdoshi.substack.com`, `thorstenball.com` | **checked, nothing in window** — no new in-window items surfaced (Kent Beck/Orosz feed parse unavailable today; no in-window change noted) |
| Google Photos album Screenshots & recordings (via relay) + `photos-posts/` queue | **reached, no new captures** — album tab open; newest tile Dec 21 6:17:11 AM = `raw/188.jpg`; triaged `130`–`141` (0 keep, 12 skip); totals 109 of 201 = 29 sidecars + 80 skipped; 92 remain |

## 7. Queue updates

`SOURCES.md` gains the 2026-12-23 scan-log block and rows for the items read today (arXiv
2612.34628 SMAT, 2612.35728 FinMAS, 2612.36191 SwarmZoo, 2612.36104 Winner Effect, 2612.36803
InsightLeak, 2612.36177 Rewriting Their Own Rules, 2612.36092 Who Is Watching Now, 2612.36540
Agent Skills Licensed, 2612.37611 DeepSWE-Pro, 2612.37271 ContextProv, 2612.37485 Threshold
Leader Selection; All Purpose Collective Intelligence at Scale; Scale Cooperation Bench;
g-harness-evals #152-#157 + 12-23 corrections; gstack-evals #631/#640/#642-#646; gstack
#5782/#5797/#5798/#5800/#5781/#5804; anthropics/skills #2448; vercel-labs/skills #3301;
addyosmani/agent-skills 0.6.21; inspect_ai #7487; openai-agents #6980; compound-engineering
#2209; gh-aw v1.5.5; claude-code v2.1.356/357; mattpocock #1642/#1643; Google Photos check and
triage 130-141). `PEOPLE.md` records Simon Willison (moved, no instrument) and Armin Ronacher
(checked, nothing moved). `README.md`'s report list gains the 2026-12-23 row. `photos-posts/`
gains `SKIPPED.md` rows 130-141, and updated `TLDR.md` / `README.md` totals (109 of 201
triaged: 29 sidecars + 80 skipped; 92 remain).

Rule 4 keeps this commit to: `HARNESS-NEWS-2026-12-23.md`, `SOURCES.md`, `PEOPLE.md`,
`README.md`, and `photos-posts/SKIPPED.md`, `photos-posts/TLDR.md`, `photos-posts/README.md`.
