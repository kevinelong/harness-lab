# Phone screenshots — TL;DR (work in progress)

85 phone screenshots (2026-10-04 → 2026-11-11) pulled from Google Photos. **12 triaged so far**
(`001`–`012`): 3 are non-AI SMS about k-ball tournament signups, **9 are AI/LLM posts**. The ratio
is the inverse of the desktop screenshots folder, where 8 of 56 were AI-related.

Full index, provenance and per-item sidecars: one `<NNN>.md` per kept capture, transcription
included. `SKIPPED.md` records what was rejected and why.

## The nine, by what they're worth to us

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

## What crosses them

1. **Silent configuration failures beat model failures.** 004 (advisor never invoked), 005
   (4k context nobody noticed), 008 (true specs, unusable decode rate). All three look like
   "the model is bad" from the outside.
2. **Measure a rate over a fixed probe, or don't publish.** 008's `100/100 → 3` is the only
   capability claim in the set that is stated as a measured rate. 007's `99,000x` and 010's
   "disappointment" have no denominator.
3. **Bounded autonomy plus an explicit human queue** shows up three times independently — 006's
   "NEEDS YOU 1", 009's "list the rest for me to review", 004's advisor triggers. That is the
   shape this lab should standardise on.
4. **The tool amplifies competence rather than supplying it** — 011's replies, 007's shipped
   artifact, 006's four months of building. Nobody in the set claims an agent did judgement.

## Links

- Ollama context length — https://docs.ollama.com/context-length
- Qwen4 timeline (Max preview 2026-11-11, 27B/Flash pending) — https://felloai.com/qwen-4/
- MCP — https://modelcontextprotocol.io
- Internal: `docs/PARALLEL-WORKERS.md`, `../ai-posts-2026-11/TLDR.md`, `skill://lab-evidence-discipline`

## Status

`001`–`012` done. **`013`–`085` (73 captures) remain.** Nothing in Google Photos was modified;
the album auto-archives after 30 days, so `raw/` is the durable copy.
