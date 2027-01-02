# Phone screenshots — TL;DR (work in progress)

**304 phone captures** (2026-10-04 → 2027-01-01): the original 85-item window (Oct 4–Nov 11) was
pulled 2026-11-12, 102 more (Nov 12–Dec 19) were pulled 2026-12-20, 14 more (Dec 20–21)
were pulled 2026-12-21, **91 more (Dec 21 07:40 → Dec 28 06:53)** were pulled 2026-12-28 as
Pull 4, **6 more (Dec 28 06:59:34 → 07:13:38)** were pulled 2026-12-29 as Pull 5,
**2 more (Dec 29 7:58:28 PM and 8:40:16 PM)** were pulled 2026-12-30 as Pull 6, and
**1 more (Dec 30, 11:26:56 PM)** was pulled 2026-12-31 as Pull 7 (`301`), **1 more
(Dec 31, 2:37:19 PM)** was pulled 2027-01-01 as Pull 8 (`302`), and **2 more (Jan 1, 11:08:42 AM
and 12:00:35 PM)** were pulled 2027-01-02 as Pull 9 (`303`, `304`).
**304 of 304 triaged** (`001`-`304`): **83** AI/LLM sidecars and **221** skipped rows listed in
`SKIPPED.md` (304 captures: 83 kept + 221 skipped); **0 remain untriaged**. `303`-`304` cleared
2027-01-02 (0 kept, 2 skipped). `277`-`298` cleared
2026-12-31 (6 kept — 282, 285, 287, 292, 295, 296 — 16 skipped; `301` skipped). `042`-`085` cleared 2026-12-28
(6 kept, 38 skipped); `202`-`217` cleared 2026-12-28 (2 kept — 204, 212 — 14 skipped);
`218`-`229` cleared 2026-12-29 (7 kept — 220, 221, 224, 225, 226, 228, 229 — 5 skipped);
`230`-`241` cleared 2026-12-29 (7 kept — 230, 232, 233, 234, 235, 238, 241 — 5 skipped);
`242`-`253` cleared 2026-12-30 (5 kept — 243, 245, 248, 252, 253 — 7 skipped);
`254`-`276` and `299`-`300` cleared 2026-12-30 (7 kept — 255, 259, 262, 264, 268, 270, 300 — 18 skipped).

Numbering: `001`-`085` are newest-first within the Oct 4–Nov 11 pull; `086`-`187` are newest-first
within the Nov 12–Dec 19 pull; `188`-`201` are newest-first within the Dec 20–21 pull; `202`-`292`
are newest-first within the Pull 4 window (Dec 21 07:40 → Dec 28 06:53), appended so existing
sidecars keep their numbers. `293`-`298` = Pull 5, `299`-`300` = Pull 6, `301` = Pull 7, `302` = Pull 8, `303`-`304` = Pull 9.

## Kept 2026-12-31 (282, 285, 287, 292, 295, 296)

| # | Source | The claim | Why it matters here |
|---|---|---|---|
| 282 | YouTube, Dubibubi, Dec 22 2026, 33K views | "Can an Army of Sonnet 5.6 Subagents Beat Opus 5.6?" — overlay benchmark: Agentic coding (FrontierCode 2.0 Main) Opus 5.6 57.6% vs Sonnet 5.6 52.1% (Xhigh effort), "5.5 points behind" | Swarm/subagent-vs-one-strong-model question (priority topic 15); only the single-model gap is in frame |
| 285 | r/LocalLLM, u/-SunGod- (5d) | Basalt review: Qwen4 35B unquantized `.basalt`, 150K ctx on RTX 5080 16 GB + 32 GB RAM Win10: **4,713 tok/s prefill / 252+ tok/s decode at 107K ctx** (vs LM Studio 0.5–2 t/s) | Basalt NVMe cache tier vs llama.cpp on a 35B-A3B (needs Qwen4 pack); single user, no config |
| 287 | X, @chepurnk, 27.4K views | "ADEs (Agent Development Environments) taking over" — 4 types (Native/Terminal/GUI conductor/Task board), tier list; use bb/Orca/T3 Code **with git worktrees so parallel agents don't overwrite each other**; reply names OpenCode as missing | Harness architecture / parallel-agent coordination; opinion, no numbers |
| 292 | X, @tobias.haas_, chart Dec 19-20 2026 | Muse Glimmer 1.5 vs Qwen4 vs Mistral 5 Nano on one RTX PRO 6000 96 GB, vLLM vs Basalt 0.10: **300/300 tool calls, 0/0 foreign-script leaks** (Muse), Qwen4 26/54 word leaks & 10/37 foreign-script leaks, 240K prefill 10 s (Qwen4) vs 50-56 s (Muse), DFlash-2 single 67→113 tok/s but 64x 2449→649 | Most complete Muse-Glimmer/Qwen4/Mistral-5-Nano table yet; second-hand, one rig |
| 295 | X, @thedelost, 09 Dec, 15.5K views | "Harness, Loops & Graphs: How to build AI agents that actually finish the job" — "most people try to make their agents smarter when they should be making their systems better" | Harness-over-model thesis; no measurement |
| 296 | X, @0xCodez | "Software Factory" setup: 4 bots — lead (splits work, writes no code), builder (opens PRs), verifier (runs the real app, records proof), gardener (turns repeated mistakes into ...); "at Cursor one timer fix turned into 183 timers in 5 weeks — more agents just copy faster" | Role separation + proof-recording verifier; anecdote |

Full index, provenance and per-item sidecars: one `<NNN>.md` per kept capture, transcription
included. `SKIPPED.md` records what was rejected and why.

## Kept 2027-01-01 (302)

| # | Source | The claim | Why it matters here |
|---|---|---|---|
| 302 | LinkedIn, Akshay Pachra (Co-Founder DailyDoseOfDS), posted ~Dec 30 2026 | **LastKV** (100% open-source): keeps one shared older-history KV across layers — Qwen4-35B-A3B's 10 growing-cache layers cut to 1, **256K context ~5 GB -> 0.5 GB**; single H100: **6 -> 32 coding agents at once**, ~95% of original average benchmark score | Third same-week sighting of 1-layer shared KV (with HN 51130214 on 12-31, basalt #5659, arXiv 2612.48556); gated Qwen4 pack, second-hand, no harness/build here |

## The 41, by what they're worth to us

| # | Who | The claim | Why it matters here |
|---|---|---|---|
| 004 | @chandaboyas9 | An advisor-tier model configured for 198 runs was never invoked once; output still looked fine. $563 alone vs $165 as the brain (3.4x) | A role with no forcing function is never scheduled, and no output-only eval can see it |
| 008 | @lemmedecode | 9B distill of DeepSeek V4 Pro reasoning, CPU-only 8 GB, refusals 100/100 → 3 — and a reply reporting **0.3 tok/s** | Our exact envelope; the decode rate disqualifies it before any quality run |
| 005 | @buildandtally | Ollama defaults to 4k context under 24 GB VRAM; its own docs say coding tools need ≥64k | Every "local model is bad in the harness" result has this candidate above it |
| 009 | @neurohelper.ai | Albert's standing prompt: "find everything broken… fix what you're sure about and list the rest for me to review" | Cheapest real benchmark: fixed prompt, new model, human-reviewed diff |
| 010 | @kenshiii_ai | Qwen4-Max preview reads incremental; the hope is the **local** side, Qwen4-27B / Flash | Watch item for the local slot; both still unreleased as of 2026-11-12 |
| 006 | @vadym.petryshyn | Autonomous business: 7 projects, $400 → $850 MRR, 2×$200 Claude + $100 Codex; dashboard shows "NEEDS YOU 1 / PROBLEMS 7" | The contribution is the **attention queue**, not the revenue claim |
| 012 | @olegbrovchenko | "Stop fighting the big labs — build a door so Claude Code, Codex and Grok Bot can use your tool" | MCP-as-distribution; testable as MCP server vs CLI wrapper |
| 007 | @asmxes | C++ UI lib "with some help from AI agents", ~99,000x faster updates at 100k nodes | The ratio has **no named baseline**; 30 ms → 0.8 µs is the honest number |
| 011 | @artem_karayanov | Claude + Blender/Unreal emits "completely terrible" 3D models — is it realistic? | Harnesses amplify existing capability; score on what the next stage needs |
| 016 | @anjumovi | Harvard AI coding agents paper: 655 companies, 720K engineers; PRs opened +35.7%, resolved Jira issues +13.7%, review time +56% | Output/outcome gap in one line; the cost landed in review. Paper not yet read |
| 020 | @lennox_saint | "Conductor" prompt: Fable 5.2 plans, one Opus 5.5 worker per task, main sits idle, "don't do their work for them" | The captain topology the queue's evals measure; duplicate-work rule |
| 023 | (X post) | Claude Code status bar: model, context % (green/yellow/red), prompt cache countdown, plan usage, worktree, scratchpad | Cost-state instrument; cache expiry and context fill are the two levers measured elsewhere |
| 024 | @lemmedecode thread | Local inference: RAM offload is the wall, fit in VRAM; dual 5060 Ti 18-25 tok/s at 200k; V100 45 tok/s; "context injection + thinking off" on 7-10B | Matches our measured envelope and the lab's VRAM rule |
| 015 | @ashleyfoose | Vibe-coded apps lack data-retention rules: hard deletes, log pruning, temp cleanup, GDPR/CCPA masking, cold storage | A candidate deterministic gate for generated apps |
| 087 | u/geminiwave (r/LocalLLM) | "Claude sabotages local LLM": orchestrator sent busy-work tests to local workers, admitted "maximum utilization" inference; Codex used them for real work | Delegation without a task-class metric manufactures busy work |
| 088 | r/LocalLLM | 16 GB card + 65k context struggle; after 64 GB DDR5 6000: 750+ tok/s, 20k+ prefill, Qwen4 35B at 262k context | Context window is the felt bottleneck, not raw tok/s |
| 089 | Google post | Gemini Titanium cybersecurity model, approved partners only via Fairwind Beacon | Watch item: gated access tier, no benchmarks shown |
| 100 | @dev.jimmy.ai | 2-bit Qwen4-35b-a3b on 16 GB M4, 28-30 tok/s; numbers/names extracted deterministically, only sentiment/summary from the model | Tool-for-facts / model-for-judgement split at low quant |
| 101 | @vaibhavsisinty | Hand-written C engine with Gemini Neon: Qwen4-35B on Galaxy Z Fold 8 NPU, 6 GB of 12 GB, ~520 tok/s read, 22 write | Extreme specialization datapoint; local watch list only |
| 105 | @thedizstorder | Claim: Qwen4-35B-A3B compressed to 22.5 GB at 3-bit "performs at 4-bit quality" (Alethia) | Unverified vendor claim; watch for weights + reproducible runner |
| 188 | comment on @repochad video | Hermes orchestrator (deepseek flash API) + abliterated Qwen4 as 256k local coding worker | Delegation split: cloud planner, local worker; failure version is 087 |
| 192 | @emersondowanto | Spec-first (`SPEC.md` + `/grill-with-docs`) + conventional React stack = less hallucination, lower token burn, faster shipping | Claim is untested here; the spec-interrogation step is the cheap half to try |
| 193 | @poxnatarolas | NVIDIA open-sourced NOCA computer-use agent: any model, local models, Apache 2.0, no lock-in | Primary paper arXiv 2612.29645 (12-17): proposal separated from authority |
| 197 | @hasantoxr | Delete the proxy: MLX server speaking Anthropic API directly made Claude Code 7.5x faster (133s -> 17.6s) locally | Our `harness-compare.py` reaches Claude Code through `claude-bridge.py`; bridge latency vs model latency |
| 200 | @nramos10 | Plannotator Inbox: attention queue showing the question each blocked agent waits on | Same pattern as 006's NEEDS YOU and our manager board (116/117) |
| 108 | @vaisov | Qwen4 uncensored local model via Basalt + OpenCode; "might be too slow for multiple agents running on it" | Local single-stream speed does not support parallel agents |
| 113 | @korsar4eg | GLCcede Rust IDE 0.1.x: 440 ms first frame, built-in MCP server, Linux/WSL2 first | MCP as editor/context distribution surface |
| 116 | our manager page | harness-lab rows at 11:41: seven `done · w1`, one `pending · null`, `Unblock` shown on done rows | Our own UI: empty worker and impossible action on done rows |
| 117 | our Fleet page | Per-repo totals (harness-lab 25 done; iimage 3 blocked/1 pending/175 done) with summary counters all zero | Our own UI: summary line may be per-cycle; label it or compute from ledger |
| 142 | swanpil.ricksarkar | Bare-metal x86-64 OS (24,252 bytes) runs Qwen3-0.6B; claims decode 18-36% faster than llama.cpp on the same CPU (81.31 tok/s on 16 EPYC cores) | Local-inference envelope candidate; one prompt, one machine, truncated repo link |
| 144 | Codextron reel (GitMCP) | GitMCP auto-generates a hosted docs MCP server for any GitHub repo; URL `https://gitmcp.io/codextron-dev/weather-backend` and 8 client configs | MCP as distribution and as a supply-chain URL in agent config |
| 148 | its.bk.k (AI Threads) | REA Ghidra MCP discovered 263 tools for a local Muse-Glimmer:30B on 16 GB VRAM; reply "No tools called" | Tool exposure vs loading: 263 described tools on a local 30B; ties to H10 discovery-vs-load and gaia `search_tools` |
| 153 | malinafaoh (X) | llama.cpp b12063 vs b12619 on dual RTX 3060: long-context prefill +19.7% (878.82 -> 1,051.88 tok/s), decode same, +18 MiB | A/B claim on our own engine; prefill is the long-context lever (cf 005/088/024) |
| 154 | velimmotions / Thinking Machines | Inkling 2 Mini: 26B looped transformer, "small enough to run on your laptop", 20.1 on AA Index; reposter says 16 GB RAM "codes like sonnet 4.5" | Local watch item; vendor claim vs reposter framing; companion to 155 |
| 155 | pixelshipper | Inkling 2 Mini: 26.4B, Apache 2.0, 20.2 GB download, 32 GB Mac; 3.4B active per token, middle layers looped 3x; beats Qwen3.8-27B 2 of 3 on vendor coding numbers | Testable local envelope (licence, size, active params); vendor-reported wins |
| 160 | tino_swe | $24 VM + tmux + Claude Code software factory: Linear `factory` backlog, timer claims issues in priority order within a budget, one `claude -p` session per task, draft PR for review; "integrate" re-runs checks after each merge | Same loop shape as run-plan.ps1; draft-PR handoff and per-session cost line we lack |
| 167 | rifaldyelninoru (Threads > AI Threads) | Qwen 3.6 35B-A3B on one RTX 5090: 1 user 542 tok/s, 64 users 4,025 tok/s aggregate; 4-bit MoE, 8K prompt + 4K answer; `kuru` 2.1–3.1x llama.cpp, 1.5–2.7x vLLM, 1.6–2.9x SGLang | Concurrency axis on a consumer GPU: the shape a local worker pool would need; engine-vs-engine table, vendor-adjacent, no scripts |
| 170 | LinkedIn post (rust-anything) | Record the original CLI's outputs on many inputs, shim dispatch, coding agent ports command by command, switch to Rust only when it reproduces every recorded result; repo claims 38,251 cases / 0 mismatches, v1.1.0, MIT | Per-command record-replay equivalence gate with a live fallback, the shape our `acceptance` text lacks; promo numbers unverified |
| 181 | `vlad.apps` (Threads) | Add one line — "you are the owner and long-term maintainer of this codebase and its design is up to you" — and Fable 5.2 cleans up duplicate code ~7x more often instead of piling new code on top | One-sentence persona lever with a rate claim; same family as gstack-evals #672's one-sentence 0/8→12/12; no baseline/test in post |
| 187 | `theultronai` (X) | MiniMax H3 (unquantized) via ncNN Vulkan runs on "4GB RAM + 6GB VRAM" for video + stereo audio; repo card says 14 GiB memory budget at 832x480 / 124 frames | Local-inference watch item (image/video track, not LLM); post and card numbers disagree — settle before any run |
| 040 | r/ClaudeAI post | Unattended brief: pure-JS animation, OpenRouter key in `.env`, "use any tools … resources on the internet", "work autonomously until done", "max OpenRouter spend is $10" | Budget stated in prose + spendable key readable by the agent; same unattended shape as `run-plan.ps1` (no hard spend stop); no output shown |
| 041 | r/ClaudeAI reply | "Claude isn't a text-to-video model; it's a code generator"; secret sauce is an OpenRouter key in `.env` so another model (Gemini) generates assets and "acts as a director critiquing its own work"; ~$3 per video, budget $5-$10 | Cross-model critic/director loop through a spendable key with a per-outcome cost; no control; companion to 040 |
| 043 | edlish (Skool > AI Threads) | Agents control HUD WIP: talking with 5–6 agents at once, building a "whole game HUD like control panel"; workflow tool mounted as navigation map to keep agents "on the leash" | Same architecture as our manager board; concurrency envelope and a navigation-map idea |
| 044 | TikTok comments (try_breakpoint) | Qwen3.8-Flash-Next: Q2 "lobotomized", NVFP4 "solid", **Q3 ~99% of the bench quality of Q4** | Testable quant ladder (Q2→Q3→Q4) on a model we track |
| 051 | X thread (kiggle / boris_cherny) | Claude Code `/config outputStyle=proactive` — "do more and pester less often"; reply: fewer check-ins for more diff review; "takes a couple of days to notice" | Named harness lever with a stated cost shift (check-ins → post-hoc diff review) |
| 052 | X reply (hnh092) | RTX 3060 12 GB + i9 + 64 GB running a local LLM: decode 45.4 t/s, prefill 933 t/s, VRAM 11.9/12 GB, 3,307 experts cached, context 24%; "long context slow, coding okay"; dashboard table with VRAM hit rate | Local envelope + a serving dashboard field list; long-context prefill wall |
| 053 | X post (ponkcoding) | Strata 0.1.44.1, Qwen3.8-Flash-Next-IQ3_S, RTX 5080: decode 124.8–134.6 t/s, prefill 3,324–3,860 t/s at 4K–128K, TTFT 1.27–33.45 s, expert cache hit 0.84–0.89, MTP drafts accepted 73–84%; reply: "it's the time to first token" | Complete engine table (MTP acceptance + expert cache hit + TTFT) we can A/B on our own pack |
| 057 | Instagram reel (rupanayism) | "run an 80B model in 4.3 GB of RAM": expert weights stream off disk, Qwen3-Next-80B 4-bit = 4.3 GB RAM + 42 GB disk, 35B on iPhone 17 ~1 tok/s, ~3B params fire per token | Disk-streamed MoE envelope and the "writes big, recalls small" generation-vs-recall claim |
| 204 | Threads `utkarsh.gen` (AI Threads) + reply `readcertain` | "3 labs dropped looped-layer models in 72 hours": NVIDIA Dory2.0 (4B) SWE-bench 47.1→65.5 by looping 4x, GLM-5.4 (28 layers twice), Neutrino-2 (4.8 GB); reply cites Epoch AI (22 Dec): open model that fits a 48 GB MacBook Pro takes 11.2 months to match the best, lag 6.3→16.2 months | Looped-depth architecture as a third envelope axis beside size and quantisation; same family as 154/155; vendor claims unlinked, reply secondary |
| 212 | Android terminal (`llama.cpp` b0) | Gemma-4 E4B `Q4_K_M` on a phone: `-c 8192`, `-ctk/-ctv q8_0`, `--no-mmap`, `--reasoning off` + `enable_thinking=false`; one prompt at prompt 17.2→44.8 t/s and generation 3.2→4.4 t/s; the "reasoning off" reply still printed a Structure Plan | Phone-class local slot envelope and a flag that did not remove the visible reasoning; one prompt, one device, no grading |
| 220 | `ai.wakasso` (X) | 5 design-reference libraries to prompt AI website builds: herofold.dev (1,000+ designs, each with its prompt), land-book.com, navbar.gallery, cta.gallery, footer.design | Prompt-library approach to AI-built UI (frontend/image track); no measurement |
| 221 | `arif.ardia493` > `aithreads` (X) | `jcode`, Rust coding-agent harness: 24,011 stars, many parallel agents in one shared background process; claimed 62 MiB total for 10 headless sessions, <1 MiB per extra session | Multi-agent/swarm architecture; per-session RAM claim unverified (repo URL truncated) |
| 224 | `mjnelson3d` (X) | Ellumia path-traced renderer "built with Claude since June": 60 fps at 1080×1920 DLSS Quality on RTX 5070 Ti | AI-built game/graphics-dev demo claim; RTX 5070 Ti (not our 12 GB 5070), unverified |
| 225 | `hushed_voice` (X, AI Threads) | Qwen4-35B on a 5-year-old M1 Pro 32 GB: 28 → 105 tok/s writing code, 256K ctx, OpenCode agent, $0/mo; "smarter way to generate tokens", method promised this week | Qwen4 speed/context claim; no method or acceptance rate yet — wait for the build before any test |
| 226 | `adsafayet` (X) | "25 resources" for AI design/dev: scenai.art (listed 3×), 21st.dev, ui.shadcn.com, animejs.com, vibeprompts.dev, minimal.gallery, ... | Companion design-resource list to 220; partly self-promotional |
| 228 | `hushed_voice` (X, AI Threads) | 8 GB MacBook Air M1 local models: MiniCPM5-2B ~39 tok/s, Qwen3:4b ~21, Gemma3:4b ~12; 7B+ full precision and Q4_K_M of larger models "don't work"; reply says skip 8 GB altogether | 8 GB envelope watch item (not our box); numbers unverified |
| 229 | `linroex` (X, translated) | Agent conversation logs + "Harbor" automatic evaluation over 128 GB-class models: Mistral 5 Nano best, Glimmer 1.5 second (slow), Qwen4 35B and Inkling 2 Mini same tier with minor issues; question bank = programming bugs, answers by Opus | Agent-log-derived task eval across our tracked families; no counts, quants or rubric published |
| 230 | `sunkis.tsai` (AI Threads, translated) | Muse-Glimmer-1.5-30B-NVFP4 on 2x RTX 5060 Ti 16 GB: custom prefill (2K interleave + 8K queue) cut short replies 160 s → 4 s (39x), 256K x 4 concurrency, peak 140 t/s; accuracy "unchanged", long docs +8% | Prefill scheduling as the lever on a multi-slot local server; self-reported, no bench named |
| 232 | `edgehake` (Strata, translated) | Qwen4 35B on an 8 GB single card: headline 6-7 tok/s, screenshots 63.8 and 107 tok/s; "a month ago it couldn't handle it with an 8G card" | Local-envelope speed claim whose own screenshots disagree with the headline; no quant/engine |
| 233 | `yyyhertz` (AI Threads) | Tencent Hy4.1-flash: 220B total / 12B active / 1M ctx, open weights, **63.5B Engram hash-table params = 29%**; vendor vLLM recipe INT4 on 8 GPUs; API $0.07/M in, $0.28/M out; SimpleQA 57.2 → 37.5 vs Hy4 base | "12B active" does not mean laptop-class; vendor numbers only |
| 234 | `v3srr` (LocalLLaMA) | Same 220B Hy4.1-flash on single GPUs: RTX 3060 12 GB 13.7 tok/s cold / 14.2 warm; RTX 4090 24 GB 48.0; RTX 5090 32 GB 101.1 cold / 108.3 warm; chonk.cpp v2.4.1 fork; +48 GiB system RAM and 33 GiB disk-mapped table | Engine table with cold/warm split; "one GPU" still needs host RAM and disk |
| 235 | `sahilverma.ai` (AI Threads) | Fermion Research compressed Inkling-2-Mini 10.87x to **4.8 GB**, keeping 98.8% accuracy across 9 benchmarks, 102 tok/s on a fanless MacBook Air | Compression claim on a tracked model (154/155); no method or benchmark names |
| 238 | Android terminal | llama-cli on gemma-4 E4B ultra-uncensored-heretic Q4_K_M (same model as 212): 4.6 tok/s prompt / 1.9 tok/s generation; `-cnv` invalid and `--color` needs an explicit value in this build | Phone-class slot + version-specific flag contract failing loudly |
| 241 | Android llama.cpp log | 794 tokens at **0.06 tok/s** (16,293 ms/token), 12,960,659 ms total (~3.6 h), prompt 3.35 tok/s, 2,901 graphs reused | A slow local worker that never errors — timeout-only budgets read it as slow model, not stalled |
| 243 | Android chat UI (llama-server on phone) | llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic Q4_K_M on 127.0.0.1:8080: "What is your knowledge cutoff date" → "January 2025"; 258 tokens / 1 min 2 s = 4.13 tk/s | Phone-class local chat rate; model self-reports Jan 2025 cutoff |
| 245 | Android Termux llama.cpp log | gemma-4-E4B-it-ultra-uncensored-heretic Q4_K_M: load 3.2 s, n_threads=4, n_ctx 2048; warnings 212 `'</s>'` and 50 `'<|tool_response>'` not control-type, `'</s>'` removed from EOG; 100 tokens at 8.21 tk/s | Tokenizer-package warning on heretic GGUF; phone-class speed |
| 248 | Android Termux llama.cpp log | Huihui-Qwen3.5-9B-abliterated Q4_K_M: KleidiAI "no kernel for tensor type q5_K" (kernels for Q4_0, Q4_K, Q8_0, Q6_K); n_slots=4 / kv_unified=true despite `-np 1`; prompt 0.69 tk/s | KleidiAI quant-type gap + slot flag behavior on phone |
| 252 | Android Termux llama.cpp log | `-hf ...:Q4_K_M` → `gguf_init_from_file: failed to open GGUF file ''` + `exactly one out of metadata, path_model, and file must be defined`; repo file list (Q4_K_M, Q5_K_S, Q6_K, Q8_0, f16, mmproj) | `-hf` shorthand failure in phone llama-server (then loaded) |
| 253 | Android Termux llama.cpp log | igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic Q4_0: control-token warnings 212 `'</s>'`, 50 `'<|tool_response>'`, `'</s>'` removed from EOG; `-c 2048` | Stop-token/EOS caveat on a QAT heretic gemma-4 12B GGUF |
| 255 | Android Termux llama-server log | prithivMLmods/gemma-4-26B-A4B-Heretic-Stable Q2_K on phone: loads in 56 s, then prompt processing **0.23 → 0.42 tok/s** (16 tokens in 38.26 s); KleidiAI **no kernel for q2_K**; `-c 1024` still `n_slots=4 kv_unified=true` | Phone-class prefill wall on a 26B-A4B; q2_K unaccelerated; a slow worker a timeout-only budget reads as a stall (241) |
| 259 | Android Termux `pkg` | `llama-cpp 1.2.0` aarch64 + `libandroid-spawn 0.3`; package note: old/low-end **ARMv8.0** devices should pass `-nr`/`--no-repack` (`LLAMA_ARG_REPACK=0`); `-hf` download of gemma-4-26B-A4B Q2_K to 47% | A flag contract a harness would not know: repack is a speedup on new cores, a slowdown on old |
| 262 | X thread (`simplifyinai`) + HF card | LoyalAI `loyal-6gb`: Qwen3.8-27B compressed to a **6.16 GB ternary GGUF (-1/0/+1)**, 8.7x vs BF16 (53.8 GB), claimed 96% of agent-task performance, full 262K, thinking + tools; first checkpoint, still training | Testable envelope: ternary weights + a 262K claim that the 264 KV table shows is not free |
| 264 | X thread (`rajatpatnaik`) + chart | **262K KV cache swings 20x**: Muse-Glimmer-1.5-30B UD-Q5_K_M **3.6 GB KV / 23.2 GB total (index 74.2, #7)**; Qwen4-35B-A3B Q8_0 5.7 GB / 44.9 GB / 61.7; Qwen3.8-27B Q8_0 **18.4 GB KV (20.4x) / 47.6 GB / 48.3**; DeepSeek-V4.1-Flash Q2_K_XL 0.9 GB / 201.3 GB / 82.1; HF OpenEvals 2026-12-24; macOS defaults to ~75% GPU RAM | Pick a 16 GB slot by KV size, not parameter count; same silent cap family as 005 (4k context) |
| 268 | X post (`delost`, Dec 9) | "Harness, Loops and Graphs: How to Build AI Agents That Actually Finish the Job" — hook only: same model/prompt/documents, one report ships three invented citations, the other checks unsupported claims, retrieves evidence, repairs the draft | A dated pointer to harness/loops/graphs as layers; the same claim as g-harness-evals #84 (deterministic reconciler ties orchestration) |
| 270 | Hugging Face model page | `harness-hub/Qwen4-35B-A3B-opencode-adapted`: PEFT/Safetensors adapter trained with TRL `grpo`/`async-grpo` + LoRA on Qwen4-35B-A3B, apache-2.0, tags **opencode / harness-adapter / harbor / reasoning-effort**; 198 downloads last month | First **harness-adapted model** in the queue: training the model for a harness vs changing the skill text around an unadapted one |
| 300 | X thread (`flhh` > AI Threads) + Basalt console | Qwen4-35B-A3B-NVFP4, **Basalt v0.12.0**, RTX 5070 Ti 16 GB, Ryzen 5 5600X, 64 GB RAM, Debian 13 headless: **302.6 t/s avg / 496.8 t/s peak**; attached console readout **151.4 tok/s** last request | Full local-serving row on one consumer card; headline and screenshot disagree (as in 232); NVFP4 only, no ctx or tool-call rate |

## What crosses them

1. **Silent configuration failures beat model failures.** 004 (advisor never invoked), 005
   (4k context nobody noticed), 008 (true specs, unusable decode rate), 087 (orchestrator
   filling the worker's time). All look like "the model is bad" from the outside.
2. **Measure a rate over a fixed probe, or don't publish.** 008's `100/100 → 3` is measured;
   016's three numbers are secondary until the paper is read; 007's `99,000x` and 088's `750+ tok/s`
   have no runner named.
3. **Bounded autonomy plus an explicit human queue** shows up four times — 006's "NEEDS YOU 1",
   009's "list the rest for me to review", 004's advisor triggers, 087's complaint that the
   orchestrator decided on its own what "maximum utilization" meant.
4. **The tool amplifies competence rather than supplying it.** 011, 007, 006; and 100 is the
   constructive version: put exact facts in code and let the model do the soft call.
5. **Context and cache are the harness's cost surface.** 023 (status bar) and 024/088 (context
   window) point at the same two levers the news queue keeps measuring.
6. **A proof gate beats a review.** 170 records the original's behaviour on many inputs and
   switches one command at a time only when every recorded case matches — the same move as
   our merge-equivalence gate, and the answer to a reviewer that approves wrong work.

## Links

- Ollama context length — https://docs.ollama.com/context-length
- Qwen4 timeline (Max preview 2026-11-11, 27B/Flash pending) — https://felloai.com/qwen-4/
- MCP — https://modelcontextprotocol.io
- Internal: `docs/PARALLEL-WORKERS.md`, `../ai-posts-2026-11/TLDR.md`, `skill://lab-evidence-discipline`

## Status

`001`-`253` done (**298 captures pulled: 69 sidecars, 184 skipped, 45 untriaged**; `142`-`153`
triaged 2026-12-24: 4 kept, 8 skipped; `154`-`165` triaged 2026-12-25: 3 kept — 154, 155, 160 —
9 skipped; `166`-`177` triaged 2026-12-26: 2 kept — 167, 170 — 10 skipped; `178`-`187` and
`040`-`041` triaged 2026-12-27: 4 kept — 181, 187, 040, 041 — 8 skipped; `042`-`085` and
`202`-`217` triaged 2026-12-28: 8 kept — 043, 044, 051, 052, 053, 057, 204, 212 — 52 skipped;
`218`-`229` triaged 2026-12-29: 7 kept — 220, 221, 224, 225, 226, 228, 229 — 5 skipped;
`230`-`241` triaged 2026-12-29: 7 kept — 230, 232, 233, 234, 235, 238, 241 — 5 skipped;
`242`-`253` triaged 2026-12-30: 5 kept — 243, 245, 248, 252, 253 — 7 skipped;
`254`-`276` and `299`-`300` triaged 2026-12-30: 7 kept — 255, 259, 262, 264, 268, 270, 300 — 18 skipped).
**22 remain untriaged** (`277`-`298`). **Pull 6 taken 2026-12-30:** the album's top labels are
Dec 29, 2026, 8:40:16 PM and 7:58:28 PM, downloaded to `raw/299.jpg` and `raw/300.jpg` (entries
appended to `raw/manifest.json`, kept in `raw/manifest-part8.json`); the 4-photo Dec 29 9:05:03 PM
"Photo Stack" recorded earlier was not among the labels the album listed in this pass and was not
pulled. The 2026-12-28 Google Photos check found the album's
newest tile at **Dec 28, 2026, 6:53:14 AM** — 91 captures dated Dec 21 07:40 → Dec 28 06:53,
pulled as Pull 4. The Dec 22-27 checks had reported no captures newer than Dec 21 6:17:11 AM;
those 91 are in the album now (corrected in the README, 2026-12-28). The **2026-12-29** checks:
an earlier check recorded a newest tile at Dec 28 4:04:32 PM and left Pull 5 pending; the
end-of-window pass found the album's top labels at **Dec 28, 2026, 7:13:38 AM** (down to
6:53:14 AM, matching `raw/202.jpg`), pulled the **6 newer Dec 28 captures (6:59:34 → 7:13:38)**
as **Pull 5 = `raw/293.jpg`-`raw/298.jpg`**, and triaged `230`-`241` (7 kept — 230, 232, 233,
234, 235, 238, 241 — 5 skipped). The 4:04:32 PM label was not among the album labels found in
this pass; 293-298 are the six items newer than `raw/202.jpg`.
Nothing in Google Photos was modified; the album auto-archives after 30 days, so `raw/` is the
durable copy. **2027-01-01 check (Pull 8):** the album was reachable through the relay; after a
page reload it listed one capture newer than `raw/301.jpg` — **Dec 31, 2026, 2:37:19 PM** — pulled
as `raw/302.jpg` (`raw/manifest-part10.json`), triaged as kept (`302.md`). Transient note: an
earlier DOM read of the album listed ~11 further tiles (Dec 31 10:32:01 PM landscape; Dec 30
11:32:28-11:33:07 PM burst and stacks; Dec 30 11:21:57/10:48:29 PM; Dec 29 9:05 / 8:32) that were
gone after a reload — the one sampled (Dec 31 10:32:01 PM, 1600x1200) was a dark photo of an
animal, i.e. Google's automatic album had briefly misclassified non-screenshot uploads and then
dropped them. **2027-01-02 check (Pull 9):** the album was reachable through the relay (tab on a photo page, reloaded, then the album grid); it listed two captures newer than `raw/302.jpg` — **Jan 1, 2027, 12:00:35 PM** (`303`) and **Jan 1, 2027, 11:08:42 AM** (`304`) — pulled as `raw/303.jpg` (408,725 B) and `raw/304.jpg` (318,130 B) (`raw/manifest-part11.json`); both skipped as non-AI (303 Google image-search result: stone-wall "The Village Inn" sign; 304 Google search result: "Common OLCC Minor Postings for Pool Halls & Bars"). 304 of 304 triaged, 0 untriaged; 83 sidecars, 221 skipped. Pull 7 and earlier remain unchanged. 2026-12-30 check: album reachable via relay; two Dec 29 captures pulled as Pull 6
(`299`, `300`) and the Dec 29 stack was not listed today; triaged `242`-`253` and `254`-`276` +
`299`-`300` (12 kept, 25 skipped); 22 untriaged remain (`277`-`298`).
