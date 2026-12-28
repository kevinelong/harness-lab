# Fleet Control's model-state tile: local-serving dashboard candidates compared

Task: `model-state-tile-dashboard-candidates`
Date: 2026-12-28
Origin: market, from `photos-posts/052.md`
Files: this evidence file. Edit-only row: no model was loaded, nothing was installed, and
`tools/control_ui.html` was not changed.

## Source and the fields to match

`photos-posts/052.md` (capture 2026-10-19 07:11, photo of a dark dashboard beside a reply
about one RTX 3060 12 GB, i9, 64 GB) shows these readable fields:

| group | fields |
|---|---|
| Model state | `Thinking / Generating / Cancel / Error`, `Running prompt ... (2,144 / 1M tokens)` |
| Speed | decode **45.4 t/s**, prefill **933 t/s** |
| GPU / memory | GPU load 100 %, GPU temp 86 C, power 169 W, PCIe Gen4 x16, **VRAM 11.9 / 12 GB**, **3,307 experts cached** |
| Context | **context fill 24 %** (24K / 100K) |
| Per-request table | TIME, STATUS, PROMPT, RESULT, OUTPUT, TOK/S, **VRAM HIT RATE** (63.0-73.6 %), DURATION (8 rows) |

The rest of this file checks which of those four headline quantities - **prefill**, **decode**,
**VRAM** and **context fill** - plus the model state and per-request columns, each candidate
local-serving surface actually exposes, reading local help/source and LM Studio's published
docs. The photo's "VRAM hit rate" column is an expert-cache hit rate (its sibling photo 053
and the lab's own `local-llm-lab/docs/evidence/expert-cache-hit-and-ttft.md` identify the
76 %-range figure on this stack as the MoE expert cache hit rate), and it is treated
separately from KV prompt-cache reuse below.

## What was read (measured 2026-12-28, no model load)

- **llama-server built binary**: `D:/build/llamacpp-b12611/llama-server.exe --version` ->
  `version: 1.0.0-dev (build 12611, commit 690b87d88)`. `--help` prints:
  `--metrics  enable prometheus compatible metrics endpoint (default: disabled)`,
  `--slots, --no-slots  expose slots monitoring endpoint (default: enabled)`,
  `--moe-cache-mib N  GPU cache size in MiB for the MoE experts kept in the CPU`,
  `--ui, --webui, --no-ui, --no-webui  whether to enable Llama Chat, the built-in chat app (default: enabled)`.
- **llama.cpp source tree**: `D:/build/llama.cpp-b13385-src`, tag `b13385`, HEAD `451ada1`
  (2026-12-16). Read: `tools/server/README.md` (sections `GET /slots`, `GET /props`,
  `GET /metrics`, router `GET /models` memory measurements, response `timings`),
  `tools/server/server-task.cpp` (`server_task_result_metrics::to_metrics`, metric
  catalogue), `tools/server/server-context.cpp` (slot `to_json`), `src/llama-moe-cache.cpp`
  (`log_stats`), and the Llama Chat UI under `ui/apps/chat/src` (ContextGauge, message
  statistics).
- **Local GPU probe, idle** (no model resident): `nvidia-smi --query-gpu=name,memory.used,memory.total,utilization.gpu,temperature.gpu,power.draw --format=csv,noheader`
  -> `NVIDIA GeForce RTX 5070, 2048 MiB, 12227 MiB, 9 %, 38, 5.82 W`.
- **Local prior measurement** (same machine, read-only reference):
  `C:/Users/kevin/local-llm-lab/docs/evidence/expert-cache-hit-and-ttft.md` (2026-12-28),
  which found `--metrics` exposes no `ttft`, histogram/quantile/percentile or expert-cache
  hit fields, and located the `llama_moe_cache: ... hit rate = 74.08%` line in a clean-exit
  log.
- **LM Studio**: not installed on this machine - checked `C:/Users/kevin/.lmstudio`,
  `C:/Users/kevin/AppData/Local/LM-Studio`, `AppData/Roaming`, `where lms` (all absent). So
  its row is read from its published docs only:
  `https://lmstudio.ai/docs/developer/rest`,
  `.../rest/endpoints` (v0), `.../rest/list` (v1 models), `.../rest/chat`,
  `.../rest/streaming-events`, fetched 2026-12-28.
- **Fleet Control surface read for integration shape only**: `tools/control_ui.html` (tiles
  read `/api/v1/projects*` JSON from `tools/manager.py`; a model tile would be one more
  read-model endpoint, not a new page).

## Field coverage by candidate

Legend: **yes** = a documented/local endpoint returns it directly; **derived** = computed
by the panel from exposed fields; **no** = not exposed; **log-only** = printed to the server
log but absent from every HTTP endpoint.

| field (source 052) | llama-server (`--metrics` + `/slots` + `/props` + Llama Chat) | LM Studio (REST v0/v1 + GUI) | custom Fleet Control panel |
|---|---|---|---|
| model state (Thinking / Generating / Cancel / Error) | **derived**: `/slots` `is_processing`, `/metrics` `requests_processing`/`requests_deferred`; `/health` and router `/models` status (loading/sleeping/loaded) | **yes**: `/api/v1/models` `loaded_instances`, `model_load.*` / `prompt_processing.*` SSE events; Cancel/Error are GUI states, not documented API fields | **yes**: state machine over the two APIs + unreachable = Error |
| **prefill** t/s | **yes**: gauge `llamacpp:prompt_tokens_seconds`; per request `timings.prompt_per_second` (`prompt_n`, `prompt_ms`); log `prompt eval time = ... tokens per second` | **derived only**: v0 `stats.time_to_first_token` + `usage.prompt_tokens`; v1 `prompt_processing.progress` SSE (0..1) without a token/s figure in the docs | **yes** (llama-server gauge + per-request `timings`) |
| **decode** t/s | **yes**: gauge `llamacpp:predicted_tokens_seconds`; per request `timings.predicted_per_second` (`predicted_n`, `predicted_ms`); Llama Chat shows "Average decode speed" | **yes per request**: v0 `stats.tokens_per_second`; v1 chat streaming deltas (rate computed client-side) | **yes** (gauge + per-request) |
| **VRAM** used / total | **no device figure in single-model server endpoints**; router `/models` `memory.{min,max,effective}.devices[]` gives per-device `total`/`free`/`model`/`context`/`compute` bytes (child-reported); load logs print buffer sizes only | **no** in documented REST lists (no VRAM field in v1 models or chat docs) | **yes**: NVML/`nvidia-smi` (measured above: 2048 / 12227 MiB while idle) merged with llama-server router `memory` where present |
| **context fill** % | **derived**: `/metrics` `llamacpp:n_tokens_max` (high-water prompt+generation) or `/slots` `n_prompt_tokens` (+ decoded) over `/props` `total_slots`->slot `n_ctx`; response `timings` give `prompt_n + cache_n + predicted_n` | **derived**: `/api/v1/models` `loaded_instances[].config.context_length` and `max_context_length`; per-request usage gives tokens | **yes** (llama-server `/props` + `/slots` or `n_tokens_max`) |
| GPU load / temp / power / PCIe | **no** (no NVML/driver fields in server code; local search of `tools/server/*.cpp` for nvml/nvidia-smi/gpu util/temp/power found none) | **no** in documented REST endpoints | **yes**: NVML/`nvidia-smi` |
| per-request table (time, status, tokens, tok/s, duration) | **partial**: server keeps no request history; the client must record `timings` per response (or parse slot log lines); response `usage` + `timings` supply tokens, rate, ms | **partial**: `stats` (`tokens_per_second`, `time_to_first_token`, `generation_time`, `stop_reason`) per response in v0; v1 adds event stream, no history endpoint | **yes**: bounded ring buffer of last 8 records collected by the panel |
| "VRAM hit rate" = expert-cache hit rate | **log-only**: `llama_moe_cache: ubatch <= 8: hits = ..., hit rate = 74.08%` printed by `log_stats()` when the context is freed (b13385 `src/llama-moe-cache.cpp`), only with `--moe-cache-mib N`; absent from `/metrics` and every HTTP endpoint | **no** in documented REST/GUI API | **yes, conditional**: parse the server stderr `llama_moe_cache:` line; show "not reported" until a clean context free |
| KV prompt-cache reuse | **yes**: `llamacpp:prompt_tokens_cached_total`, slot `n_prompt_tokens_cache`, `timings.cache_n` | **no** documented field | **yes** (separate from expert-cache hit) |
| requests processing / deferred | **yes**: `/metrics` `requests_processing`, `requests_deferred`, `n_busy_slots_per_decode` | **no** | **yes** |

### What the built-in llama-server webui (Llama Chat) shows

Read from `ui/apps/chat/src` (b13385):

- Context gauge panel: context used (`gauge.contextUsed`), average prefill speed, average
  decode speed, prefill tokens with a "reused from KV cache" subtitle, decode tokens, KV
  cache total (`ContextGaugeDetails.svelte`, `ContextGaugePanel.svelte`).
- Per-message statistics: prefill tokens, prefill time, prefill speed
  (`ChatMessageStatistics.svelte`).
- No VRAM, no GPU temperature/power/load, no expert-cache hit rate, no cross-project history:
  it is a chat surface, not a fleet surface, and reads only the same endpoints any client can.

## Recommendation

**Build the custom panel as a read-only "model" tile in Fleet Control, sourced from
`llama-server` started with `--metrics` (and its default-on `/slots`), plus NVML for GPU
state.** Do not adopt LM Studio as Fleet Control's source and do not embed Llama Chat.

Reasons, in order:

1. **llama-server already exposes the two speed numbers, context fill and request counts as
   machine-readable JSON/Prometheus**, and the lab's own inference runs use llama.cpp builds
   (b13385 source on this machine; b12611 binary). `--metrics` is off by default and none of
   the recorded local runs passed it (prior evidence doc, grep of five run trees returned 0),
   so the collector must start the server with `--metrics` and say so.
2. **LM Studio would change the runtime, not just the dashboard**: it is not installed here,
   its monitoring picture is per-response stats (`stats.tokens_per_second`,
   `time_to_first_token`, `generation_time`) plus loaded-model metadata, with no Prometheus
   series, no VRAM/temperature/power fields in its documented REST APIs, and no expert-cache
   hit field. Its v1 `prompt_processing.progress` is a 0..1 progress event, not a t/s gauge.
3. **VRAM, GPU load, temperature and power never come from the inference server in either
   candidate**; they come from NVML/`nvidia-smi` on the host (measured above). The tile must
   merge two sources either way, so the custom panel is the only place the merge and the
   per-request ring buffer can live.
4. **The expert-cache hit rate (photo's "VRAM hit rate") is log-only in llama.cpp**: it is
   emitted on context free, so the tile can show it after a clean unload and must label it
   "last report" rather than a live column; the live column should be KV-cache reuse until
   that line exists. A custom panel can do both; the other two cannot show either.

### Fields the Fleet Control model tile would show

Read model: one JSON object per configured local server, polled by `tools/manager.py` and
published at `/api/v1/model` (new read-only endpoint beside `/api/v1/projects`):

1. **Model** - name, quantisation, `n_ctx`, server build (`/props` `model_path`,
   `/v1/models` or `/props` `build_info`), loaded/sleeping/absent state.
2. **State** - `Idle / Prefill / Decode / Error` from `/slots` `is_processing` +
   `requests_processing` > 0, server unreachable or `/health` not ok = `Error`; optional
   legacy labels Thinking/Generating kept off the tile.
3. **Decode t/s** - `llamacpp:predicted_tokens_seconds` (average over the metric bucket) and
   the last request's `timings.predicted_per_second`.
4. **Prefill t/s** - `llamacpp:prompt_tokens_seconds` and last request's
   `timings.prompt_per_second`, with `prompt_n` and `cache_n` (reused) beside it.
5. **VRAM** - `{used} / {total} GiB` and device name from NVML (on this box: 2048 / 12227
   MiB idle); when the server runs in router mode also show `/models` `memory.effective`
   (model + KV + compute bytes per device).
6. **GPU** - utilisation %, temperature C, power W from NVML (source 052's GPU load/temp/power
   trio).
7. **Context fill %** - `max(n_tokens_max, prompt + decoded) / n_ctx` from `/metrics`
   `n_tokens_max`, `/slots`, `/props`; show tokens as `24K / 100K` like the photo.
8. **KV cache reuse** - `llamacpp:prompt_tokens_cached_total`, slot `n_prompt_tokens_cache`,
   `timings.cache_n`.
9. **Expert cache** - `3,307 experts cached` / hit rate only when the log has emitted
   `llama_moe_cache: ... hit rate = N%` after a clean context free; otherwise "not reported".
10. **Queue** - `requests_processing`, `requests_deferred`, `n_busy_slots_per_decode`.
11. **Recent requests (last 8)** - TIME, STATUS, PROMPT tokens, RESULT (cached/processed),
    OUTPUT tokens, TOK/S (`predicted_per_second`), EXPERT-CACHE HIT (when reported), DURATION
    (`predicted_ms + prompt_ms`) - filled by the collector from each response's `timings` and
    `usage`, not by any server history endpoint.
12. **Show rule** - every field the server cannot supply renders as an em dash with the
    reason, never as 0, so a missing `--metrics` flag or a build without MoE cache is visible
    rather than a silently wrong dashboard.

Not in this row: no code for the tile, no change to `tools/control_ui.html`, no server
started, no model loaded.

## Check run after the last edit

```
$ python tools/gate-model-state-tile-candidates.py
gate: OK - model-state tile dashboard candidates compared with recommendation
gate_exit=0

$ python tools/check-docs.py --root .
check-docs: 338 markdown file(s) under C:\Users\kevin\harness-lab-work\model-state-tile-dashboard-candidates
check-docs: ok
docs_exit=0
```

At base (before this file) the gate exited 1 with
`gate: FAIL - docs/evidence/model-state-tile-dashboard-candidates.md is missing`.
