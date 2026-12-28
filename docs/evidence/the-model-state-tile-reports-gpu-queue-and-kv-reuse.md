# Evidence - the-model-state-tile-reports-gpu-queue-and-kv-reuse (2026-12-28)

Task: `the-model-state-tile-reports-gpu-queue-and-kv-reuse`
Source: `docs/evidence/model-state-tile-dashboard-candidates.md` (landed `e3f4d45`,
`photos-posts/052.md`) fields 1 (Model), 6 (GPU), 8 (KV cache reuse) and 10 (Queue), plus
the landed tile row's "Limit and what is next".

## What changed

`tools/model_state.py`'s `build_tile` extends the landed tile object with eleven fields,
each read from a source already fetched by the collector and each following the same
**show rule** as the landed fields: a source the server or host cannot supply is JSON
**null with a named reason** in `reasons`, never 0. A supplied zero (e.g.
`llamacpp:requests_processing 0`) is printed as 0.

The existing nvidia-smi CSV query already asks for `name,memory.used,memory.total,
utilization.gpu,temperature.gpu,power.draw`; the parser kept the last three inside its
dict and `build_tile` dropped them. Those are now on the tile, with the metric and `/props`
fields beside them.

## The fields and their sources

| field | source | reason prefix when absent | full fixture |
|---|---|---|---|
| `gpu_name` | `nvidia-smi` CSV column 1 (`name`) | `nvidia-smi:` | `NVIDIA GeForce RTX 5070` |
| `gpu_utilization_pct` | `nvidia-smi` CSV `utilization.gpu` | `nvidia-smi:` | `100.0` |
| `gpu_temperature_c` | `nvidia-smi` CSV `temperature.gpu` | `nvidia-smi:` | `86.0` |
| `gpu_power_w` | `nvidia-smi` CSV `power.draw` | `nvidia-smi:` | `169.0` |
| `requests_processing` | `/metrics` gauge `llamacpp:requests_processing` | `metrics:` | `1` |
| `requests_deferred` | `/metrics` gauge `llamacpp:requests_deferred` | `metrics:` | `2` |
| `n_busy_slots_per_decode` | `/metrics` gauge `llamacpp:n_busy_slots_per_decode` | `metrics:` | `1` |
| `kv_cache_cached_tokens` | `/metrics` counter `llamacpp:prompt_tokens_cached_total` | `metrics:` | `512` |
| `model_path` | `/props` `model_path` | `props:` | `C:/models/qwen/qwen3-30b-a3b-q4_k_m.gguf` |
| `build_info` | `/props` `build_info` | `props:` | `b13385-451ada1` |
| `n_ctx` | `/props` `n_ctx`, falling back to `default_generation_settings.n_ctx` | `props:` | `8192` |

All landed fields (`state`, `prefill_tps`, `decode_tps`, `vram_used_mib`,
`vram_total_mib`, `context_fill_pct`, `expert_cache_hit_pct`, `recent_requests`,
`reasons`) are unchanged; `decode_tps` stays `45.4` on the full fixture.

Metric names were checked in the local llama.cpp b13385 source (`tools/server/server-task.cpp`
`to_metrics`: `prompt_tokens_cached_total`, `requests_processing`, `requests_deferred`,
`n_busy_slots_per_decode`; `tools/server/server-context.cpp` `/props`: `model_path`,
`build_info`, `default_generation_settings.n_ctx`). No model was loaded and no server was
started in this row.

## Measured (after the last edit)

Selftest prints the field names including the new ones and proves the show rule:

```
$ python tools/model_state.py --selftest
selftest fields: state prefill_tps decode_tps vram_used_mib vram_total_mib context_fill_pct expert_cache_hit_pct recent_requests gpu_name gpu_utilization_pct gpu_temperature_c gpu_power_w requests_processing requests_deferred n_busy_slots_per_decode kv_cache_cached_tokens model_path build_info n_ctx reasons
selftest: OK - show rule holds (null with a reason, never 0)
selftest_exit=0
```

Full fixture (`--from-fixture`), one JSON object:

```json
{"state": "generating", "prefill_tps": 933.0, "decode_tps": 45.4, "vram_used_mib": 11674.0, "vram_total_mib": 12227.0, "context_fill_pct": 1.4648, "expert_cache_hit_pct": 74.08, "recent_requests": [{"time": "2026-12-28T11:00:00", "status": 200}], "gpu_name": "NVIDIA GeForce RTX 5070", "gpu_utilization_pct": 100.0, "gpu_temperature_c": 86.0, "gpu_power_w": 169.0, "requests_processing": 1, "requests_deferred": 2, "n_busy_slots_per_decode": 1, "kv_cache_cached_tokens": 512, "model_path": "C:/models/qwen/qwen3-30b-a3b-q4_k_m.gguf", "build_info": "b13385-451ada1", "n_ctx": 8192, "reasons": {}}
```

Bare fixture (no `/metrics`, no `nvidia-smi`, `/props` without `model_path`/`build_info`/
`n_ctx`) - every new field is null and each has a reason, naming `nvidia-smi`, `metrics`
or `props` (abridged on the long reason strings):

```json
{"state": "idle", "prefill_tps": null, "decode_tps": null, "vram_used_mib": null, "vram_total_mib": null, "context_fill_pct": null, "expert_cache_hit_pct": null, "recent_requests": [], "gpu_name": null, "gpu_utilization_pct": null, "gpu_temperature_c": null, "gpu_power_w": null, "requests_processing": null, "requests_deferred": null, "n_busy_slots_per_decode": null, "kv_cache_cached_tokens": null, "model_path": null, "build_info": null, "n_ctx": null, "reasons": {"prefill_tps": "metrics: gauge llamacpp:prompt_tokens_seconds absent (start llama-server with --metrics; ...)", "gpu_utilization_pct": "nvidia-smi: no utilization.gpu reading (no GPU CSV line or nvidia-smi unavailable)", "requests_processing": "metrics: gauge llamacpp:requests_processing absent (...)", "kv_cache_cached_tokens": "metrics: counter llamacpp:prompt_tokens_cached_total absent (...)", "model_path": "props: /props reported no model_path (...)", "build_info": "props: /props reported no build_info (...)", "n_ctx": "props: /props reported no n_ctx (neither props.n_ctx nor default_generation_settings.n_ctx)", "...": "..."}}
```

Zero fixture (`llamacpp:requests_processing 0`, no `requests_deferred` gauge, no
nvidia-smi) - a supplied zero prints as `0`, an absent gauge is null with a reason:

```json
{"state": "idle", "prefill_tps": 933.0, "decode_tps": 45.4, "vram_used_mib": null, "vram_total_mib": null, "context_fill_pct": 0.0, "expert_cache_hit_pct": null, "recent_requests": [], "gpu_name": null, "gpu_utilization_pct": null, "gpu_temperature_c": null, "gpu_power_w": null, "requests_processing": 0, "requests_deferred": null, "n_busy_slots_per_decode": null, "kv_cache_cached_tokens": null, "model_path": null, "build_info": null, "n_ctx": 8192, "reasons": {"gpu_utilization_pct": "nvidia-smi: no utilization.gpu reading (no GPU CSV line or nvidia-smi unavailable)", "requests_deferred": "metrics: gauge llamacpp:requests_deferred absent (start llama-server with --metrics; ...)", "...": "..."}}
```

## Check run after the last edit

```
$ python tools/gate-model-state-gpu-queue.py
gate: OK - the model-state tile carries GPU, queue, KV-cache reuse and model identity with the show rule
gate_exit=0

$ python tools/check-docs.py --root .
check-docs: ok
docs_exit=0
```
