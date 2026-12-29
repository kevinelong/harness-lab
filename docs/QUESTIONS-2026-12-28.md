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

## Q76 - a dead round's llama-server holds commit headroom at 1.07 GiB and refuses every fleet round (measured 2026-12-28 15:20)

The local-llm-lab round `nemochonk-nano-95b-a7b-uncensored-iq2-xxs-quality-battery` ran 14:56:54-15:12:04 and was ended
by the 5-quiet-minute watchdog with nothing committed. At 15:07 it had restarted its base server as an omp service:
`llama-server.exe` pid 118896 (child of the shell worker `omp.exe` pid 19824) from
`~/.omp/run/daemon/services/dda0f27e5aefe042/llama-quality-base2/shell.sh`, serving
`D:/models/nemochonk-gguf/NemoChonk-Nano-95B-A7B-Preview-UD-IQ2_XXS.gguf` and answering 200 on
`http://127.0.0.1:8080/health`. Its owning session is gone; the service is still running (7.56 GB working set,
27.34 GB private).

Measured 15:20: `Get-Counter` commit limit 79.16 GiB, committed 78.09 GiB -> **commit headroom 1.07 GiB** (the
manager's stop threshold is 4 GiB; free physical 12.21 GiB is above the 6 GiB threshold). `fleet-round.log` at
15:14:15 and 15:14:44 skipped with "commit headroom 2.01 GiB is under the 8 GiB gate; a model server is resident:
llama-server(118896)" - so every round in every project is refused while this process lives, and the overnight loop
(until 2026-12-29 07:00) only logs skips.

The manager contract lists no action for stopping a process, and the stop-condition clause says report, do not
proceed, so this cycle killed nothing and left it running.

Question for Kevin: may the manager stop a model server whose owning session has exited (here: service
`llama-quality-base2`, the whole tree - shell worker 19824 and child 118896, because a service pid is the wrapper, not
the process tree - 2026-11-18)? If yes, a cycle can restore headroom and let `fleet-round` run; if no, the fleet is
stalled until a person stops it.

**Addendum 2026-12-28 23:05 (manager cycle):** pid 118896 is gone; the resident server is now pid 119900, started
22:58:25 from `ai_bench\staged-llamacpp-b13762\bin\llama-server.exe` (model
`D:/models/nemochonk-uncensored-gguf/NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ2_XXS.gguf`, template
`ai_bench\nemochonk-quality-20261229-b\template-base.jinja`) and it belongs to the **live** local-llm-lab round
`nemochonk-nano-95b-a7b-uncensored-iq2-xxs-quality-battery`, re-claimed 22:48:50 (driver pid 19932, worker pid 42592,
heartbeat alive). Commit headroom 0.94 GiB (limit 80.98 GiB) - still under the manager's 4 GiB stop threshold, but a
round's own resident model is the intended state during a row; the qwen4 row stays pending behind it.
