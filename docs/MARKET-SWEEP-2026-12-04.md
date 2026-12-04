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

## Discipline

Every number above is `UNVERIFIED` until one of our own runs reproduces it. Two of the four rows are scoring-only and can run tonight; the other two are Lane C because they load a model on the card, and the machine's rule keeps them out of the workers' way.

Reproduced since: item 1 (decode rate, `tg128` 100.79 tok/s n=3). Items 2-4 still stand as `UNVERIFIED`.
