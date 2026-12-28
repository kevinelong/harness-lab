# Evidence - the-model-state-tile-is-a-read-model-with-a-show-rule (2026-12-28)

Task: `the-model-state-tile-is-a-read-model-with-a-show-rule`
Evidence build: `docs/evidence/model-state-tile-dashboard-candidates.md` (landed `e3f4d45`)
Source: `photos-posts/052.md` (source 052 - RTX 3060 12 GB dashboard: 45.4 t/s decode, 933 t/s
prefill, 11.9 / 12 GB VRAM, 24 % context fill, per-request table)

## What changed

- `tools/model_state.py` (stdlib only): a pure parser and the tile read model.
  `--selftest` runs the show-rule checks and prints the tile field names;
  `--from-fixture <fixture.json>` builds one JSON object from a recorded
  `/health`, `/props`, `/slots`, `/metrics` body, an `nvidia-smi` CSV line,
  `llama_moe_cache` log lines and a requests list; `--url` / collect_live reads a
  live llama-server plus `nvidia-smi`. No server was started and no model was
  loaded in this row.
- `tools/manager.py`: exposes the read model at `GET /api/v1/model-state` (bearer-token
  protected like `/api/v1/projects`), built from `MODEL_STATE_FIXTURE` when set, else
  the live `MODEL_STATE_URL` plus `nvidia-smi` and `MODEL_STATE_MOE_LOG`; the
  manager selftest asserts the endpoint refuses an unauthenticated caller and
  returns null with reasons, never 0.
- `tools/gate-model-state-tile.py`: the gate for this row (already on the branch).

## The show rule (source 052)

Every field the sources cannot supply renders as **JSON null with a named reason**,
never as 0, so a missing `--metrics` flag, a missing `nvidia-smi`, or a log with no
`llama_moe_cache` line is visible rather than a silently wrong dashboard.

| field | source | full fixture |
|---|---|---|
| `state` | `/slots` `is_processing`, `/health` `status` | `generating` (any slot processing), `idle` when `/health` ok, else `error` |
| **prefill** `prefill_tps` | `/metrics` gauge `llamacpp:prompt_tokens_seconds` | `933.0` |
| **decode** `decode_tps` | `/metrics` gauge `llamacpp:predicted_tokens_seconds` | `45.4` |
| **VRAM** `vram_used_mib` / `vram_total_mib` | `nvidia-smi` CSV memory.used / memory.total | `11674.0` / `12227.0` MiB |
| **context fill** `context_fill_pct` | `/slots` `sum(n_prompt_tokens + n_decoded) / sum(n_ctx) * 100` (with `/props` n_ctx fallback) | `120 / 8192 * 100 = 1.4648` |
| `expert_cache_hit_pct` | last `llama_moe_cache: ... hit rate = N%` log line (only emitted at a clean context free) | `74.08` |
| `recent_requests` | caller-recorded ring, bounded to the last 8 (newest last) | 1 request kept; 11 keep 8 |
| `reasons` | per unavailable field, naming `metrics`, `nvidia-smi`, `llama_moe_cache` | `{}` on the full fixture |

For the bare fixture (no `/metrics`, no `nvidia-smi`, no `llama_moe_cache` lines)
every unavailable field is `null` with a reason: `prefill_tps`, `decode_tps`
("metrics: gauge ... absent (start llama-server with --metrics ...)"),
`vram_used_mib`, `vram_total_mib` ("nvidia-smi: no memory.used/total reading ..."),
`expert_cache_hit_pct` ("llama_moe_cache: no \"hit rate = N%\" line ...").
`context_fill_pct` is `0.0` there because `/slots` actually reported 0/8192 tokens -
a supplied zero, not a missing value.

## Measured

```
$ python tools/model_state.py --selftest
selftest fields: state prefill_tps decode_tps vram_used_mib vram_total_mib context_fill_pct expert_cache_hit_pct recent_requests reasons
selftest: OK - show rule holds (null with a reason, never 0)
selftest_exit=0
```

Full fixture (`--from-fixture`):

```json
{"state": "generating", "prefill_tps": 933.0, "decode_tps": 45.4, "vram_used_mib": 11674.0, "vram_total_mib": 12227.0, "context_fill_pct": 1.4648, "expert_cache_hit_pct": 74.08, "recent_requests": [{"time": "2026-12-28T11:00:00", "status": 200, "prompt_tokens": 30, "output_tokens": 64, "predicted_per_second": 45.4, "predicted_ms": 1410.0, "prompt_ms": 100.0, "expert_cache_hit_pct": 74.08}], "reasons": {}}
```

Bare fixture (`--from-fixture`), abridged on the long reason strings:

```json
{"state": "idle", "prefill_tps": null, "decode_tps": null, "vram_used_mib": null, "vram_total_mib": null, "context_fill_pct": 0.0, "expert_cache_hit_pct": null, "recent_requests": [], "reasons": {"prefill_tps": "metrics: gauge llamacpp:prompt_tokens_seconds absent (start llama-server with --metrics; ...)", "decode_tps": "metrics: gauge llamacpp:predicted_tokens_seconds absent (start llama-server with --metrics; ...)", "vram_used_mib": "nvidia-smi: no memory.used reading (no GPU CSV line or nvidia-smi unavailable)", "vram_total_mib": "nvidia-smi: no memory.total reading (no GPU CSV line or nvidia-smi unavailable)", "expert_cache_hit_pct": "llama_moe_cache: no \"hit rate = N%\" line in the log (only emitted at a clean context free with --moe-cache-mib)"}}
```

## Check run after the last edit

```
$ python tools/gate-model-state-tile.py
gate: OK - model_state.py is a read model with a show rule and /api/v1/model-state is exposed
gate_exit=0

$ python tools/manager.py --selftest
PASS the model-state API refuses an unauthenticated caller code=401
PASS the model-state tile is served with null plus a reason, never 0 code=200 tile={'state': 'idle', ...}
[0 lines start with FAIL; exit 0]
mgr_exit=0

$ python tools/check-docs.py --root .
check-docs: ok
docs_exit=0
```

## Limit and what is next

No live llama-server was started and no model was loaded in this row (the fixture is
the gate, as the row says). `--url` live collection and `nvidia-smi` parsing are
written but only the recorded CSV/body path is measured here; `expert_cache_hit_pct`
stays null until a clean context free emits the `llama_moe_cache` line.
