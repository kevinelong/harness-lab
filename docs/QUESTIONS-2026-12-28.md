# Questions - 2026-12-28

## Q75 - D: dropped from 30.6 GiB to 3.68 GiB free at 10:10 with a 26.96 GiB GGUF (measured 2026-12-28 10:31)

`Get-PSDrive` at 10:31: `D:` 3.68 GiB free of 954 GiB (951 GiB used, 100 %). The manager note at 10:00 recorded 30.6
GiB free, so ~27 GiB was consumed in the half hour between. The file that accounts for it is
`D:\models\nemochonk-uncensored-gguf\NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ2_XXS.gguf` (26.96 GiB, written
2026-12-28 10:10:08). `D:\models` is now 454.45 GiB; the other large trees are `D:\ai_bench-models` 156.90 GiB,
`D:\music` 102.98 GiB, `D:\ollama` 102.83 GiB, `D:\build` 57.17 GiB.

The download was not this manager cycle, not the live local-llm-lab round, and not a scheduled task (`omp-watch-later-
harvest` and `omp-nightly-loop` last ran 02:40 and 03:30); a chat session or a person more likely wrote it. Nothing was
deleted: `D:` eviction is Kevin's decision. This cycle only recorded it, and the quant ladder stays blocked on space.

Question for Kevin: is the NemoChonk-Nano-95B IQ2_XXS pack meant to stay on `D:`, and if not which older tree under
`D:` should be evicted (the 143 GiB `D:\Codex\House Rules 2026 v3` archive or the ~14 GiB old `D:\build` engine trees are
the reversible candidates named in the 2026-12-07 disk note)?

**Answered 2026-12-28 (measured 12:01):** Plan 1 disk cleanup moved the archive to `C:/Users/kevin/models-archive`
(116 GiB; local-llm-lab commit `3af0747` "archive moved to C:/Users/kevin/models-archive in Plan 1 disk cleanup (D: 237
GiB free)"). `D:` is now **236.41 GiB free** (Win32_LogicalDisk at 12:01), so the NemoChonk pack and the new 198.85 GiB
DeepSeek V4.1 Flash 1214 Uncensored IQ2_XXS row (queued `c33fe39`, claimed 12:01) both fit. Closed.
