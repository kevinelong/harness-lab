# Phone screenshots — TL;DR (work in progress)

**292 phone captures** (2026-10-04 → 2026-12-28): the original 85-item window (Oct 4–Nov 11) was
pulled 2026-11-12, 102 more (Nov 12–Dec 19) were pulled 2026-12-20, 14 more (Dec 20–21)
were pulled 2026-12-21, and **91 more (Dec 21 07:40 → Dec 28 06:53)** were pulled 2026-12-28 as
Pull 4. **217 of 292 triaged** (`001`-`217`): **50** AI/LLM sidecars and **167** skipped non-AI
captures (see `SKIPPED.md`); **75 remain untriaged** (`218`-`292`). `042`-`085` cleared 2026-12-28
(6 kept, 38 skipped); `202`-`217` cleared 2026-12-28 (2 kept — 204, 212 — 14 skipped).

Numbering: `001`-`085` are newest-first within the Oct 4–Nov 11 pull; `086`-`187` are newest-first
within the Nov 12–Dec 19 pull; `188`-`201` are newest-first within the Dec 20–21 pull; `202`-`292`
are newest-first within the Pull 4 window (Dec 21 07:40 → Dec 28 06:53), appended so existing
sidecars keep their numbers.

Full index, provenance and per-item sidecars: one `<NNN>.md` per kept capture, transcription
included. `SKIPPED.md` records what was rejected and why.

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

`001`-`217` done (**292 captures pulled: 50 sidecars, 167 skipped, 75 untriaged**; `142`-`153`
triaged 2026-12-24: 4 kept, 8 skipped; `154`-`165` triaged 2026-12-25: 3 kept — 154, 155, 160 —
9 skipped; `166`-`177` triaged 2026-12-26: 2 kept — 167, 170 — 10 skipped; `178`-`187` and
`040`-`041` triaged 2026-12-27: 4 kept — 181, 187, 040, 041 — 8 skipped; `042`-`085` and
`202`-`217` triaged 2026-12-28: 8 kept — 043, 044, 051, 052, 053, 057, 204, 212 — 52 skipped).
**75 remain untriaged** (`218`-`292`). The 2026-12-28 Google Photos check found the album's
newest tile at **Dec 28, 2026, 6:53:14 AM** — 91 captures dated Dec 21 07:40 → Dec 28 06:53,
pulled as Pull 4. The Dec 22-27 checks had reported no captures newer than Dec 21 6:17:11 AM;
those 91 are in the album now (corrected in the README, 2026-12-28).
Nothing in Google Photos was modified; the album auto-archives after 30 days, so `raw/` is the
durable copy.
