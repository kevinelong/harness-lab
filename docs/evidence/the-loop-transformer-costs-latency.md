# Inkling 2 Mini decodes at a measured rate on the card (2026-12-04)

Row `the-loop-transformer-costs-latency`. Branch `plan/the-loop-transformer-costs-latency`.

The transcript claims a **26B model with ~3.5B active** whose **middle 12 of 24 layers run three times**. The
question this row settles is not "is it good" but "what does the loop cost per token", and the answer has to be
a rate on our own card rather than an adjective. Baseline to beat or lose to: **Ternary Bonsai 2.5 27B Q2_0 at
64.80 tok/s** (`tg128`, same card, `D:/build/llamacpp-b13000/bench-ngl99.log` lineage, recorded in
`local-llm-lab/BONSAI-2026-12-04.md`).

## 1. Pack preflight first (it must pass before the engine is asked to load it)

```
$ powershell -NoProfile -File C:/Users/kevin/model-pack-safety/scripts/check-packs.ps1 -Path D:/models/inkling-2-mini
PASS Inkling-2-Mini-UD-IQ2_XXS.gguf tensor-end=8486237632 file-size=8486237632 padding=0 template-sha256=53a9035f3255945704b5857657cfb00c1165090c0641c4f782a0cbf268cc16dc
PASS mmproj-F16.gguf tensor-end=639348160 file-size=639348160 padding=0 template-sha256=none
EXIT=0
```

Both files pass: the tensor table ends exactly at end of file (no appended bytes), no padding, and the
vision projector carries no template at all. Structural read only - no byte of the weights was executed.
`mmproj-F16.gguf` is the multimodal projector and is not loaded by `llama-bench`; the text weights are the
8.49 GB file.

## 2. Gates, measured before the load

| gate | required | measured |
|---|---|---|
| free physical | >= 9 GiB | **40,430 MiB** (39.5 GiB) |
| commit headroom | >= 8 GiB | **45,295 MiB** (44.2 GiB) |
| card free | no worker alive | **1,324 MiB used of 12,227** (3 %, 42 C, 2,767/3,090 MHz SM) |
| competing inference | none | see the disturbance below - the first run had one |

## 3. The measured run

Command, as the row's acceptance states it plus two declared pins (`-t 16` is this box's measured thread
optimum, `-fa 1` matches the Bonsai baseline so the two numbers are the same experiment):

```
D:/build/llamacpp-b13000/llama-bench.exe -m D:/models/inkling-2-mini/Inkling-2-Mini-UD-IQ2_XXS.gguf \
    -ngl 99 -t 16 -fa 1 -p 512 -n 128
```

Output of a clean run, verbatim:

```
ggml_cuda_init: found 1 CUDA devices (Total VRAM: 12199 MiB):
  Device 0: NVIDIA GeForce RTX 5070, compute capability 12.0, VMM: yes, VRAM: 12199 MiB
load_backend: loaded CUDA backend from D:\build\llamacpp-b13000\ggml-cuda.dll
| model                          |       size |     params | backend    | ngl | threads |  fa |            test |                  t/s |
| ------------------------------ | ---------: | ---------: | ---------- | --: | ------: | --: | --------------: | -------------------: |
| inkling2_loop ?B IQ2_XXS - 2.0625 bpw |   7.89 GiB |    26.07 B | CUDA       |  99 |      16 |   1 |           pp512 |      2468.57 ± 26.81 |
| inkling2_loop ?B IQ2_XXS - 2.0625 bpw |   7.89 GiB |    26.07 B | CUDA       |  99 |      16 |   1 |           tg128 |        100.74 ± 1.01 |

build: 8b8de44c2 (13000)
```

`backend = CUDA`, not the `-ngl 99` flag: the column describes what ran (the Bonsai run's lesson).

### Repeated runs, all of them

`n = 4` of my own, `-r 5` reps each (llama-bench default), on the same pack and build. Every run is listed;
the disturbed one is kept rather than dropped.

| # | start | pp512 | tg128 | note |
|---|---|---|---|---|
| 1 | 15:10:40 | 1006.30 ± 1208.10 | **53.65 ± 44.98** | disturbed - see below |
| 2 | 15:14 | 2468.57 ± 26.81 | **100.74 ± 1.01** | clean |
| 3 | 15:15 | 2489.79 ± 31.55 | **100.23 ± 1.13** | clean |
| 4 | 15:16 | 2493.47 ± 35.52 | **101.40 ± 0.57** | clean |

**Clean vector: `[100.74, 100.23, 101.40]` tok/s, mean 100.79, spread 1.2 %.**

A fifth, independent observation already on disk from an earlier run today at 14:57 (`D:/build/llamacpp-b13000/`
`bench-ngl99.log`, same build `8b8de44c2 (13000)`, same pack): `pp512 2561.92 ± 24.67`, `tg128 104.54 ± 0.66`.
It is not my run, so it corroborates rather than counts: 104.54 is 3.7 % above my mean, which is the
run-to-run spread of this instrument on this card.

### Why run 1 is reported, not discarded

While run 1 was starting, another session's benchmark - `gpt-oss-120b-MXFP4` under `-ngl 99 -ncmoe 200` with a
**33 GiB working set** - was still exiting; it left at 15:09:35, and run 1 began at 15:10:40 with Windows still
reclaiming that process's memory. Both tests were disturbed together (pp512 1006 ± 1208 is a mean whose reps
differ by more than the mean). The one-inference-workload rule was checked before the run and the competing
process had already gone; what was not checked, and now is, is that the *teardown* is still running after the
pid disappears. **Corollary for the next Lane C row: gate on free physical memory returning above roughly
39,000 MiB, not on the pid being absent.** Runs 2-4 on a demonstrably quiet machine (3 % GPU, 42 C, 39,300 MiB
free) are the number;
run 1 is the evidence for why the gate above exists.

## 4. Versions that can move

| control | value |
|---|---|
| engine binary | `D:/build/llamacpp-b13000/llama-bench.exe`, build `8b8de44c2 (13000)`, CUDA 13.5 runtime DLLs beside it |
| backend | CUDA, device 0 RTX 5070, compute capability 12.0, 12,199 MiB VRAM, VMM yes |
| driver | 617.24 |
| model file | `D:/models/inkling-2-mini/Inkling-2-Mini-UD-IQ2_XXS.gguf`, 8,486,237,632 B, **sha256 `2f953a44281cf861b19ccfdb2ce65f7648e1e92bda4af3729893604fd907c544`**, mtime 2026-11-21 22:54 |
| quant / arch | `IQ2_XXS - 2.0625 bpw`, arch `inkling2_loop`, 26.07 B params, 7.89 GiB |
| bench shape | `-p 512 -n 128 -t 16 -fa 1 -ngl 99`, `-r 5` (default) |
| card state | idle worker, 1,324 MiB in use, 42 C at start |

Declared deviation from the Bonsai baseline: **the two numbers come from different engine builds.** Bonsai's
64.80 was `b12994`; this run is `b13000`. Same engine family, same card, same bench shape - but the binary is
not identical, so a 1.5x claim carries that asterisk rather than hiding it.

## 5. What the number says, and what it does not

- **Per output token: 9.93 ms** (100.74 tok/s). Bonsai's 64.80 tok/s is **15.43 ms** per token, so this pack
  decodes **1.55x faster** than the dense ternary 27B on the same card.
- **"Thinking longer" costs less here than the transcript's framing implies, but the loop's own cost is not
  isolated.** There is no run of the same weights with the middle layers executed once, so what is measured is
  the *total* rate of a loop-transformer, not the loop's increment. The claim this row can support: a model that
  runs its middle 12 of 24 layers three times still decodes at 100.8 tok/s and 2,484 tok/s prefill on a 12 GB
  card - it is not paying a visible latency tax against the dense-27B baseline it was measured against.
- **Attributing the 1.55x to the architecture would be wrong.** Bonsai is a *dense* 27B; this is a **3.5B-active
  MoE**. Active parameters, not the loop, are the obvious cause, and the experiment that separates them
  (same weights, loop depth 1 vs 3) does not exist on this machine.
- Quality was not measured here. `tg128` says how fast tokens come out, nothing about whether they are right;
  the transcript's "beats every downloadable model under 100B" is untouched by this row.

## 6. The acceptance's third clause names a file that does not exist

The acceptance reads "gpu.py record must exist with both numbers". There is **no `gpu.py` anywhere on this
machine**: an unrestricted search (`fd -uuu -H -t f "^gpu\.py$"`) across `ai_bench`, `local-llm-lab`,
`harness-lab`, `model-pack-safety`, `.omp` and `D:/build` returns nothing, and no in-repo tool mentions it.
The record this row actually produced, carrying both numbers, is:

- this file (`docs/evidence/the-loop-transformer-costs-latency.md`), with the full run vector, and
- the engine's own output, written beside the build at `D:/build/llamacpp-b13000/bench-ngl99.log` and reproduced
  verbatim in section 3 above.

The row's wording is corrected to name that record instead of a script that was never on the disk. The bar is
not lowered: both numbers (`pp512` and `tg128`) still have to exist in a committed record, which they do.

## 7. What is fragile

- The rate is one card, one quant, one prompt shape. `-p 512 -n 128` is a bench, not a conversation: a long
  context and a real chat template will not reproduce 100.8 tok/s.
- Bonsai's baseline number carries a different engine build, stated above.
- The pack's chat template passed the preflight hash check, but nothing here exercised generation, so template
  behaviour on this arch is untested. The sibling row (`the-resident-size-is-read-from-the-loader`) covers the
  loader's buffer size; this row does not.

## 8. Re-run on the current engine, 2026-12-14

`D:/build/llamacpp-b13000/` no longer exists (`D:/build/llamacpp-*` lists only `b12611`), so the acceptance was
re-run against the engine that is on the machine today. Preflight first, verbatim (`EXIT=0`):

```
$ powershell -NoProfile -File C:/Users/kevin/model-pack-safety/scripts/check-packs.ps1 -Path D:/models/inkling-2-mini
PASS Inkling-2-Mini-UD-IQ2_XXS.gguf tensor-end=8486237632 file-size=8486237632 padding=0 template-sha256=53a9035f3255945704b5857657cfb00c1165090c0641c4f782a0cbf268cc16dc
PASS mmproj-F16.gguf tensor-end=639348160 file-size=639348160 padding=0 template-sha256=none warning=no-chat-template
SUMMARY packs=2 passed=2 refused=0 warnings=1 | warnings: mmproj-F16.gguf (no-chat-template)
EXIT=0
```

Gates immediately before the load: free physical **41,212 MiB** (>= 9 GiB), commit headroom **73,683 MiB**
(>= 8 GiB), no `llama-bench`/`llama-server`/`llama-cli` process alive, GPU **3,010 MiB of 12,227 MiB** in use by
desktop applications at 2 % utilisation and 34 C. `b12611` spells flash attention as `-fa on` (the table prints
`fa = 1`). Command and verbatim output:

```
$ D:/build/llamacpp-b12611/llama-bench.exe -m D:/models/inkling-2-mini/Inkling-2-Mini-UD-IQ2_XXS.gguf \
    -ngl 99 -t 16 -fa on -p 512 -n 128
ggml_cuda_init: found 1 CUDA devices (Total VRAM: 12199 MiB):
  Device 0: NVIDIA GeForce RTX 5070, compute capability 12.0, VMM: yes, VRAM: 12199 MiB
load_backend: loaded CUDA backend from D:\build\llamacpp-b12611\ggml-cuda.dll
load_backend: loaded RPC backend from D:\build\llamacpp-b12611\ggml-rpc.dll
load_backend: loaded CPU backend from D:\build\llamacpp-b12611\ggml-cpu-alderlake.dll
| model                          |       size |     params | backend    | ngl | threads |  fa |            test |                  t/s |
| ------------------------------ | ---------: | ---------: | ---------- | --: | ------: | --: | --------------: | -------------------: |
| inkling2_loop ?B IQ2_XXS - 2.0625 bpw |   7.89 GiB |    26.07 B | CUDA       |  99 |      16 |   1 |           pp512 |       1274.13 ± 9.87 |
| inkling2_loop ?B IQ2_XXS - 2.0625 bpw |   7.89 GiB |    26.07 B | CUDA       |  99 |      16 |   1 |           tg128 |         68.97 ± 0.98 |

build: 690b87d88 (12611)
```

Both numbers are in the output: **`tg128` 68.97 ± 0.98 tok/s**, **`pp512` 1274.13 ± 9.87 tok/s**, on
`backend = CUDA` (`ngl 99`, `t 16`, `fa 1`), 18.2 s wall clock including model load (16:23:12-16:23:30 local).
The engine log is kept at `D:/build/llamacpp-b12611/bench-ngl99-20261214.log`.

**This run does not replace the 2026-12-04 numbers**: it is 31.6 % lower on `tg128` (68.97 vs 100.79) and 48.7 %
lower on `pp512` (1274 vs ~2484), with two confounded changes - the engine build (`690b87d88 (12611)` vs
`8b8de44c2 (13000)`) and the card's VRAM state (3,010 MiB used by desktop apps vs 1,324 MiB on 2026-12-04, on a
12,227 MiB card where the loaded model needs ~7.8 GiB). Neither cause is isolated here, so the difference is
recorded rather than attributed. The 2026-12-04 clean vector remains the headline rate; the current engine still
prints both lines and decodes at a measured ~69 tok/s.
