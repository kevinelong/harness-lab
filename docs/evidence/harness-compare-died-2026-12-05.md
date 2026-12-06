# The first harness comparison died without a report

Measured 2026-12-05, run started 13:59 and ended 16:03 without writing `docs/HARNESS-COMPARE-2026-12-05.md`.

| what | measured |
|---|---|
process | `harness-compare.py --run --harnesses omp,opencode,codex,claude`, model qwen3-coder-30b on port 8099, `--ctx 32768` |
generation | 78,889 → 79,899 tokens in 20 s (~50 tok/s) at 15:0x, so it was working, not hung |
attempts recorded | **30 transcript files = 15 attempts, all `omp-*`**; no opencode, codex or claude transcript was written |
server rejections | **54** × `request (35119 tokens) exceeds the available context size (32768 tokens)` — HTTP-level, before any generation |
report | absent; the tool writes its report only after every harness has run |
leaked server | none left behind (checked after exit) |

## What this proves, and what it does not

- **Proves** the run was misconfigured for its own task set: prompts reach 35k tokens and the server was given 32k, so at
  least 54 attempts could never have produced a harness answer. A rejection is not a harness result.
- **Proves** the tool is not interruptible in a useful way: 15 attempts' worth of work exists, none of it in a report,
  because results are held in memory until the end.
- **Does not prove** anything about omp vs opencode vs codex vs claude. Those cells are **unmeasured**, not zero.

## The two fixes this names

1. **Append every attempt as it lands** (`results.jsonl`), so an abort leaves evidence and a report can be regenerated from
   the file rather than from memory.
2. **Size the context from the prompts, or refuse before sending**: a prompt larger than the server's context must be a
   named, recorded outcome ("prompt 35,119 > ctx 32,768"), not a 400 that looks like a harness failure.

## The fix, 2026-12-05

Both fixes above are implemented in `tools/harness-compare.py`: every attempt is appended to a `results.jsonl`
(flushed and fsynced) as it finishes, so an interrupted run keeps what it measured, and a prompt larger than the
served context is recorded as `refused: prompt N > ctx M` before it is sent (a server 400 that still happens is
read from the harness output in the same form). The report is now rendered from that file, and
`--report <results.jsonl> --out <file.md>` regenerates it without a model or the task set. Evidence and
measurements: `docs/evidence/the-comparison-records-each-attempt-and-refuses-an-oversized-prompt.md`.

