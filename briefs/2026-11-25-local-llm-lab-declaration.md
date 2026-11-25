# Brief: local-llm-lab — the declaration bump and the three readback edits

**Target repo:** `C:/Users/kevin/local-llm-lab` (public)
**Branch / worktree:** none — this one is small enough to do in-place, but it must not run while any benchmark is
using the GPU (it needs no engine at all).
**Worker:** none started yet
**Prepared:** 2026-11-25 by the manager session

## Goal (one sentence)

Bring the lab's declaration and reading notes up to what 2026-11-20 through 11-25 actually established, as
documentation only — no engine, no model, no inference.

## Context

The 11-20 news scan left a shortlist whose first three items are pure edits, and the week since then added findings
that supersede parts of it: the coding ladder (APPS and LiveCodeBench, two models), the Strata correction (0.1.66
*does* support `inkling2_loop`; the standing "no evidence" claim was wrong), and the four-engine comparison on one
file. All of it is already in `README.md` section 0 and `INKLING-2-MINI-2026-11-21.md`; what is missing is the
**declaration** that other documents and the dashboard read.

## Change

1. `MODELS.md`: it carries five Inkling mentions and no measured Strata counterpart. Update the row(s) with the
   measured figure for the code path in use (llama.cpp `b12611` 67.4 tok/s, 30/30 battery, 32K at 27.6 tok/s) and
   add the Strata entries with their measured speeds (28.3 on our GGUF, 17.1 on their SQ-10) and the fabrication
   finding, each pointing at the section that carries the evidence. `RESULTS.md` currently has no Inkling row; add
   a short entry there only if it has a matching section — do not invent a new section for it.
2. Retire the claim wherever it is still stated **as current**. Measured 2026-11-25: it now survives only inside
   the two places that describe the correction itself (`README.md` section 0.4 and
   `INKLING-2-MINI-2026-11-21.md`) - **those stay**, because deleting them would erase the record of the
   correction. What must not remain is any document that still asserts it as true.
3. Record the coding-ladder limits where a reader looks for "what can this box do": 27B 60/70/20 on APPS at n=30,
   9B 53/60/17, LCB easy 100 % / medium ~60 % for the 27B, and the routing rule those imply.
4. Leave the news shortlist items 4-7 (engine probes, downloads) alone — they need the GPU and a gate check.

## Acceptance

- No document states the claim **as current**: the two historical mentions (README 0.4, the INKLING note) remain
  verbatim, and the commit message says which files were checked and that both were left alone on purpose.
- Every number added is traceable to a file in the repo; each row links its evidence file.
- `git status` clean, commit pushed, and no process other than the shell was started:
  `powershell -NoProfile -Command "(Get-Process llama-server,ollama,strata -ErrorAction SilentlyContinue | Measure-Object).Count"` reports what it reports before the work.

## Non-goals

- Start no engine, load no model, run no benchmark, download nothing.
- Do not touch `results/*.json`; they are the evidence and are append-only.
- Do not rewrite `README.md` section 0 — it was written from this week's evidence by the session that produced it.

## Rules

- Commit per item with the measurement it carries; push to `main` (public repo, fine).
- One writer per file: you own `MODELS.md`, `RESULTS.md` and any declaration line; the manager does not touch them
  while this brief is live.
