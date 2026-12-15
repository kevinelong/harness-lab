# Sweep: five transcripts, four testable claims (2026-12-04)

From the Watch Later harvest (manifest diff: 34 known, 6 new; one had no captions; one is music and is ignored).

| # | source | claim, as stated |
|---|---|---|
| 1 | *Why Everyone's Running Inkling 2 Mini* (`0CK1mvZ_u0g`, 2026-11-2x) | 26B parameters, ~3.5B active, 128 experts with 8 routed; **24 layers, the middle 12 run three times** (loop transformer); **~20 GB resident**; "beats every downloadable model under 100B on some coding tests", while Qwen wins on others |
| 2 | *Researchers Claim 5 Small AIs Can Match Claude* (`a-h8IioS_pE`) | five 27B models together **92.4 %** vs Claude Fable 5 **90.4 %**; *under the official protocol* the ensemble with a manager scored **84.4** against **87.4**, so the correction is the story; cost **$47.82 vs $61.11** (~78 %) |
| 3 | *Caveling 2 Mini tested* (`rMKN2_ZuH7U`) | a token-saving fine-tune: **token use down to 43 %** at "**100.5 %** accuracy retained"; decode **27.5 tok/s** uncached and **164 tok/s** in another configuration; needle test at 0/25/50/75/100 % depth with 100 % on easy and medium |
| 4 | *Why the Ghostty Creator Stopped Using Ghostty* (`rF50NzSIpik`) | not about models; no row. Read for the "tools you leave" argument, nothing testable here |

## What each turns into, and what we already hold

1. **The loop-transformer cost is measurable here.** `D:/models/inkling-2-mini` is on this disk. A loop that runs 12 layers three times must cost latency per output token; measuring tok/s at the same prompt against a model of similar active size (Ternary Bonsai 27B is 64.80 tok/s on the card) separates "thinks longer" from "thinks better". Row filed; runs in Lane C.
   **Measured 2026-12-04** (row `the-loop-transformer-costs-latency`, evidence `docs/evidence/the-loop-transformer-costs-latency.md`): pack preflight PASS, then `llama-bench -ngl 99 -p 512 -n 128 -t 16 -fa 1` on build `b13000`, `backend CUDA` - **`tg128` 100.23 / 100.74 / 101.40 tok/s** (n=3 clean runs, mean **100.79**, spread 1.2 %), **`pp512` ≈ 2,484 tok/s**, **9.93 ms per output token** against Bonsai's 15.43 ms - so **1.55x the dense-27B baseline**, with the caveat that Bonsai was measured on `b12994` and this on `b13000`, and that a 3.5B-active MoE is the obvious cause of the gap, not the loop. The loop's own increment stays unmeasured: no run of these weights with the middle layers executed once exists here.
2. **The ensemble correction is scoring-only, and that is tonight's work.** The 92.4 → 84.4 drop is what a correction does, and our task set (12 gates, `tools/check-task-set.py`) has no rule for it: nothing in our scoring says whether a manager model's arbitration counts. Row filed, no GPU needed.
3. **Token-saving fine-tunes need two numbers, not one.** "43 % tokens at 100.5 % accuracy" is measurable on the existing instrument: `knowledge_deep.py --forms facts,paper` plus token counts per reply. Our own gpt-oss run already showed the failure mode this claim hides — 15 of 25 facts at 60 % of the asked count. Row filed; Lane C.
4. **The 20 GB figure is checkable without trusting the video.** Load `inkling-2-mini` in `llama-server` and read the loader's model-buffer size, the way today's Bonsai and Coder runs did (7,307 MiB and 15,604 MiB). Row filed; Lane C, cheap.

## Measured: item 4's "~20 GB" against the loader, 2026-12-04

`llama-server` b12611, `D:/models/inkling-2-mini/Inkling-2-Mini-UD-IQ2_XXS.gguf` (8,486,237,632 B, sha256 `2f953a44…`,
`file size = 7.89 GiB (2.60 BPW)`, `model params = 26.07 B`), `-c 4096 -ub 128 -t 16`, killed once it listened:

| load | `CPU_Mapped model buffer size` | model buffer elsewhere | total across buffers |
|---|---|---|---|
| `-ngl 0` | **8,081.68 MiB** | - | 13,037.30 MiB (incl. 768.00 KV, 4,161.39 CUDA0 compute) |
| `-ngl 99` | 234.65 MiB | CUDA0 7,847.07 MiB | 9,022.23 MiB (incl. 768.00 KV, 146.59 CUDA0 compute) |

**The claim is not reproduced for our quant, and the difference is the quant, not the model.** 8,081.68 MiB is 42 % of
20 GB; at 26.07 B params, 20 GB implies **6.14 bits/weight**, where this pack is **2.60 BPW**. The publisher's original
is a mixed NVFP4 + MXFP8 checkpoint of **~20 GB** (`local-llm-lab/INKLING-2-MINI-2026-11-21.md` §2) - which is the
quantity a "20 GB resident" sentence describes. Context is the only route to 20 GB with this pack, by arithmetic: the KV
pair is 768.00 MiB at 4,096 cells and scales with `n_ctx`, so the claimed 1,048,576 context implies ~32 GiB of KV.

Two method notes, both measured today: a load at the default verbosity **logs no buffer size at all** (10 lines, zero
`CPU_Mapped`), so `-lv 4` is part of the method; and a `-ngl 0` load still reserved a 4.16 GiB CUDA0 compute buffer - the
weights are on the CPU, the compute graph is not. Full log excerpts: `docs/evidence/the-resident-size-is-read-from-the-loader.md`.

**Reproduced 2026-12-14 02:18**, same build (`b12611`, commit `690b87d88`) now flattened to `D:/build/llamacpp-b12611/`
(the old `build-cuda/bin/` is gone), same pack hash `2f953a44…`, `-lv 4 -c 4096 -ngl 0 -t 16 -ub 128`: **`CPU_Mapped
model buffer size = 8081.68 MiB`**, byte for byte the 2026-12-04 figure, on 239 log lines, listening 2.4 s after start.
The build tree moved; the loader's number did not.

## Discipline

Every number above is `UNVERIFIED` until one of our own runs reproduces it. Two of the four rows are scoring-only and can run tonight; the other two are Lane C because they load a model on the card, and the machine's rule keeps them out of the workers' way.

Reproduced since: item 1 (decode rate, `tg128` 100.79 tok/s n=3, 2026-12-04; re-run 2026-12-14 on the current engine `b12611` with desktop apps holding 3,010 MiB VRAM gave `tg128` 68.97 ± 0.98 tok/s and `pp512` 1274.13 ± 9.87 tok/s - build and VRAM confounded, so not a replacement) and item 4 (loader buffer 8,081.68 MiB, 2026-12-04 and
again 2026-12-14). Items 2-3 still stand as `UNVERIFIED`.
