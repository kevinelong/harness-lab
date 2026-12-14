# Evidence - the-resident-size-is-read-from-the-loader (2026-12-04, reproduced 2026-12-14)

## What was claimed, and what this run replaces it with

The sweep's item 1 carries "**~20 GB resident**" for Inkling 2 Mini, quoted from a transcript. This run loads the pack we
actually hold on this disk in `llama-server` and reads the loader's own buffer line, the same way the Bonsai Q2_0 run
(7,307 MiB) and the Qwen3-Coder IQ4_XS run (15,604 MiB) were read.

**Measured: `CPU_Mapped model buffer size = 8081.68 MiB` for `D:/models/inkling-2-mini/Inkling-2-Mini-UD-IQ2_XXS.gguf`.**

## The pack, identified

| field | value |
|---|---|
| path | `D:/models/inkling-2-mini/Inkling-2-Mini-UD-IQ2_XXS.gguf` |
| size | 8,486,237,632 B |
| sha256 | `2f953a44281cf861b19ccfdb2ce65f7648e1e92bda4af3729893604fd907c544` |
| loader's own summary | `print_info: file size = 7.89 GiB (2.60 BPW)` |
| params | `print_info: model params = 26.07 B` |
| arch | `inkling2_loop`, `n_layer 48`, `n_layer_all 48`, `n_expert 128` |

## Engine and the run

`D:/build/llamacpp-b12611/build-cuda/bin/llama-server.exe`, `version: 1.0.0-dev (build 12611, commit 690b87d88)`, MSVC
19.44.35229.0 - path as it was on 2026-12-04; that directory no longer exists and the same exe now sits flattened at
`D:/build/llamacpp-b12611/llama-server.exe` with the DLLs beside it (see the reproduction below). b12611 is the tag that
contains llama.cpp `#32704`; an older loader produces gibberish on this
architecture (`INKLING-2-MINI-2026-11-21.md` §0.5), so the build is part of the measurement, not a detail.

The build directory held no CUDA runtime, and the first attempt died with `STATUS_DLL_NOT_FOUND` (`0xC0000135`). Placed
beside the exe from the redist archives already on disk (`D:/build/cuda-redist`, the same 12.9 set the build used):

- `cudart64_12.dll` from `cuda_cudart-windows-x86_64-12.9.79-archive.zip`
- `cublas64_12.dll`, `cublasLt64_12.dll` from `libcublas-windows-x86_64-12.9.1.4-archive.zip`

Gates at the load (2026-12-04 14:43): **39.50 GiB free physical, 42.66 GiB commit headroom** against the lab's >=9 /
>=8 GiB floor; no model resident (the idle `ollama` service holds 25 MB). One model load at a time, both runs
sequential.

Commands, verbatim (each killed once it listened; no request was sent, so nothing here is a speed or quality number):

```
llama-server.exe -m D:/models/inkling-2-mini/Inkling-2-Mini-UD-IQ2_XXS.gguf \
  -c 4096 -ngl 0  -t 16 -ub 128 -lv 4 --host 127.0.0.1 --port 18100
llama-server.exe -m D:/models/inkling-2-mini/Inkling-2-Mini-UD-IQ2_XXS.gguf \
  -c 4096 -ngl 99 -t 16 -ub 128 -lv 4 --host 127.0.0.1 --port 18101
```

### `-lv 4` is required; at the default verbosity the number is not logged

Same model, same flags, default verbosity: **10 log lines, zero buffer sizes**. `-lv 4`: **238 lines**, including the
`load_tensors` block. The acceptance says the load "must log a CPU_Mapped model buffer size"; at `verbosity = 3` this
build does not, so a reader who repeats this without `-lv 4` will conclude the line does not exist.

## The two loads, verbatim log lines

`-ngl 0` (all weights on the CPU):

```
load_tensors: loading model tensors, this can take a while... (load_mode = mmap)
load_tensors: offloading 0 repeating layers to GPU
load_tensors: offloaded 0/49 layers to GPU
load_tensors:   CPU_Mapped model buffer size =  8081.68 MiB
llama_context: n_ctx                 = 4096
llama_context: n_batch               = 2048
llama_context: n_ubatch              = 128
llama_context:        CPU  output buffer size =     3.05 MiB
llama_kv_cache:        CPU KV buffer size =   128.00 MiB      (non-SWA, 4096 cells, 8 layers, K/V f16)
llama_kv_cache:        CPU KV buffer size =   640.00 MiB      (SWA, 4096 cells, 40 layers, K/V f16)
llama_memory_recurrent:        CPU RS buffer size =    14.62 MiB
sched_reserve:      CUDA0 compute buffer size =  4161.39 MiB
sched_reserve:  CUDA_Host compute buffer size =     8.56 MiB
```

`-ngl 99` (all 49 layer applications on the card):

```
load_tensors: offloading output layer to GPU
load_tensors: offloading 47 repeating layers to GPU
load_tensors: offloaded 49/49 layers to GPU
load_tensors:   CPU_Mapped model buffer size =   234.65 MiB
load_tensors:        CUDA0 model buffer size =  7847.07 MiB
llama_kv_cache:      CUDA0 KV buffer size =   128.00 MiB
llama_kv_cache:      CUDA0 KV buffer size =   640.00 MiB
llama_memory_recurrent:      CUDA0 RS buffer size =    14.62 MiB
sched_reserve:      CUDA0 compute buffer size =   146.59 MiB
sched_reserve:  CUDA_Host compute buffer size =     8.25 MiB
```

The two buffers of the second load sum to 8,081.72 MiB - the same weights, split differently. So `-ngl` decides *where*
the model sits, and `-ngl 0` is the shape in which the loader states the whole model in one number.

## Against the transcript's 20 GB: outside 10%, and the discrepancy is the quant

| comparison | value |
|---|---|
| measured, this pack | 8,081.68 MiB = 7.89 GiB = 8.47 GB |
| as a fraction of 20 GB (decimal) | 42 % |
| as a fraction of 20 GiB | 39 % |
| loader's own bit rate | 2.60 BPW |
| bit rate that 20 GB implies at 26.07 B params | 20e9 x 8 / 26.07e9 = **6.14 bits/weight** |

2.60 BPW is what an IQ2_XXS pack is; 6.14 bpw is a 4-to-8-bit checkpoint. The model card's original is a mixed
**NVFP4 (layers 0-19 experts) + MXFP8 (20-23)** checkpoint of **~20 GB** (`INKLING-2-MINI-2026-11-21.md` §2) - which is
where a "20 GB" number comes from. **The video's figure is not reproducible for this pack and does not need to be: it
describes the publisher's checkpoint, not the 2.60 bpw GGUF we run.** No claim about the video's quant is made here - it
was not stated in the transcript.

Context is the other way a 20 GB residency is reachable with this pack, by arithmetic: the KV pair is 768.00 MiB at 4,096
cells (8 full-attention layers) and scales with `n_ctx`; at the claimed 1,048,576 context the same 128 MiB becomes 32,768
MiB. Weights alone will not get there at 2.60 BPW.

Total across buffers in the 4K `-ngl 0` load: 8,081.68 + 3.05 + 128.00 + 640.00 + 14.62 + 4,161.39 + 8.56 = **13,037.30
MiB (12.73 GiB)**. Note for the substrate rule: a `-ngl 0` load still reserved a **4.16 GiB CUDA0 compute buffer**, i.e.
the compute graph lands on the card even with zero weights there - "CPU-only" describes the weights, not the resident
footprint. With `-ngl 99` that buffer is 146.59 MiB and the total is 9,022.23 MiB.

## Reproduced 2026-12-14 02:18, on the flattened build

The 2026-12-04 binary directory is gone; the same build now sits flat at `D:/build/llamacpp-b12611/llama-server.exe`
(`--version`: `build 12611, commit 690b87d88`, Clang 22.1.8), `ggml-cuda.dll` and the three CUDA runtime DLLs beside it.
Pack hash re-checked: `sha256 2f953a44281cf861b19ccfdb2ce65f7648e1e92bda4af3729893604fd907c544`, 8,486,237,632 B - unchanged.

Gates at the load (02:18:35): **35,808 MiB free physical, 33,079 MiB commit headroom** against the lab's >=9 / >=8 GiB
floor; no model resident (idle `ollama` service, 49 MB working set); WSL not running. One load, killed the moment it
listened, no request sent.

```
llama-server.exe -m D:/models/inkling-2-mini/Inkling-2-Mini-UD-IQ2_XXS.gguf \
  -c 4096 -ngl 0 -t 16 -ub 128 -lv 4 --host 127.0.0.1 --port 18100
```

239 log lines, listening **2.4 s** after start, and the same figures:

```
print_info: file size   = 7.89 GiB (2.60 BPW)
print_info: model params          = 26.07 B
load_tensors:   CPU_Mapped model buffer size =  8081.68 MiB
llama_context:        CPU  output buffer size =     3.05 MiB
llama_kv_cache:        CPU KV buffer size =   128.00 MiB
llama_kv_cache:        CPU KV buffer size =   640.00 MiB
llama_memory_recurrent:        CPU RS buffer size =    14.62 MiB
sched_reserve:      CUDA0 compute buffer size =  4161.39 MiB
sched_reserve:  CUDA_Host compute buffer size =     8.56 MiB
```

Identical to the 2026-12-04 `-ngl 0` load to the hundredth of a MiB, so the figure is a property of the pack and the
loader, not of one afternoon. While the server was resident the machine read **32,501 MiB free physical / 26,917 MiB
commit headroom**; two seconds after the kill, **35,793 / 33,050** - the memory came back.

## Acceptance checks

- `CPU_Mapped model buffer size` logged by `llama-server` loading `D:/models/inkling-2-mini`: **8081.68 MiB**, quoted
  above and in `docs/MARKET-SWEEP-2026-12-04.md`; measured 2026-12-04 and again 2026-12-14 02:18.
- Within 10 % of 20 GB: **no** - 42 %, with the discrepancy named in the sweep (per-quant: 2.60 BPW against the ~6.1 bpw
  original).
- `python tools/check-docs.py --root .`, 2026-12-04:

```
check-docs: 112 markdown file(s) under C:\Users\kevin\harness-lab-work\the-resident-size-is-read-from-the-loader
check-docs: ok
exit=0
```

and 2026-12-14 on this branch (177 files - the repository has grown; the check is the same):

```
check-docs: 177 markdown file(s) under C:\Users\kevin\harness-lab-work\the-resident-size-is-read-from-the-loader
check-docs: ok
exit=0
```

## Not measured here

No token was generated, so nothing about speed or quality; the 1.2 -> 54 tok/s `-ub` finding stands on its own note. The
vision projector (`mmproj-F16.gguf`, 0.60 GiB) was not loaded. Raw logs stayed in
`C:/Users/kevin/AppData/Local/Temp/inklingrun/` (outside the repository) for 2026-12-04 and
`C:/Users/kevin/AppData/Local/Temp/inklingverify/ngl0.log` for 2026-12-14; the excerpts above are the record.
