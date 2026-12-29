# Evidence - control-panel-model-state-tile (2026-12-28)

Task: `control-panel-model-state-tile`
Source: `docs/evidence/model-state-tile-dashboard-candidates.md` (landed `e3f4d45`,
`photos-posts/052.md` - a model tile is one more read-model endpoint, not a new page)
and the two landed tile rows that built its consumerless read model:
`docs/evidence/the-model-state-tile-is-a-read-model-with-a-show-rule.md` (11:36) and
`docs/evidence/the-model-state-tile-reports-gpu-queue-and-kv-reuse.md` (13:07).

## What changed

- `tools/control_ui.html` (Fleet Control's room):
  - a new card **Model state** with `id="modelTile"` inside the project room
    (`#room`, beside Now / Blocking edges), filled by `renderModelTile`;
  - `loadModelTile()` fetches **`/api/v1/model-state`** through the existing bearer
    `api()` helper (the same fetch the room uses for `/api/v1/projects*`), called
    from `openRoom`, the header Refresh button and the room's Refresh button;
  - the tile names and renders the GPU, queue, KV-cache and model-identity fields
    from the landed read model: `gpu_name`, `gpu_utilization_pct`,
    `gpu_temperature_c`, `gpu_power_w`, `vram_used_mib` / `vram_total_mib`,
    `requests_processing`, `requests_deferred`, `n_busy_slots_per_decode`,
    `kv_cache_cached_tokens`, `model_path`, `build_info`, `n_ctx`, plus the landed
    `state`, `prefill_tps`, `decode_tps`, `context_fill_pct` and
    `expert_cache_hit_pct`;
  - the show rule is kept in the browser: `tileField` / `tileMissing` / `tileVram`
    read the tile's **`reasons`** object. A **null** field renders its named
    **reason**, or **'not reported'** when no reason is present, and nothing in the
    tile coerces a missing numeric field to 0 (no `field || 0`). A supplied `0`
    (e.g. `requests_deferred: 0`) still prints as `0`. A failed fetch renders
    "Model state unavailable - ..." with the error, never a zero.
- `tools/manager.py`: unchanged. It already serves `GET /api/v1/model-state`
  (bearer-gated, `model_state_tile()` in `tools/manager.py`) and its `--selftest`
  still exits 0; `tools/gate-model-state-tile-ui.py` (added on this branch) checks
  both the UI and the endpoint.
- `tools/gate-model-state-tile-ui.py`: the row's gate (already committed on this
  branch; fails at base with all 15 missing items, passes after these edits).

## Show rule in the room

Every field the sources cannot supply comes from the endpoint as JSON **null** with
a named **reason** in `reasons` (the landed read model's contract). The room tile
prints that reason in place of the value, or `not reported` if the reasons object has
no entry; it never renders a missing value as `0`. This matches the show rule in
`docs/evidence/model-state-tile-dashboard-candidates.md` ("every field the server
cannot supply renders as an em dash with the reason, never as 0") and in the two
landed tile rows.

## Measured (after the last edit)

Gate (checks the room tile, the ten required field names, `reasons`, `not reported`,
the zero-coercion regex, `manager.py --selftest`, this file and `check-docs`):

```
$ python tools/gate-model-state-tile-ui.py
gate: OK - Fleet Control shows the model-state tile in the room with the null-plus-reason show rule
gate_exit=0
```

Manager selftest and the other Fleet Control / model-state gates (unchanged files):

```
$ python tools/manager.py --selftest
... PASS the model-state tile is served with null plus a reason, never 0 ...
mgr_exit=0

gate-control-phase2.py exit=0
gate-control-phase3.py exit=0
gate-control-phase4.py exit=0
gate-control-blocking-edge.py exit=0
gate-model-state-tile.py exit=0
gate-model-state-gpu-queue.py exit=0
```

Headless render proof of the room tile's show rule: the real `<script>` from
`tools/control_ui.html` was run under Node 24 with a stub DOM and a stub `fetch`
that returned the room and two `/api/v1/model-state` payloads (the full fixture and
a bare fixture whose fields are null with reasons), then `#modelTile`'s rendered
HTML was inspected (the open-room path through `location.hash = '#room/selftest-repo'`):

```
FULL_CONTAINS_FIELDS=true      (100 %, 86 °C, 169 W, requests 1 and 0, kv 512,
                                model_path, build_info, n_ctx 8192 all rendered)
BARE_REASONS_SHOWN=true        (every null field printed its reasons entry)
BARE_NOT_REPORTED=true         (fields with no reasons entry printed 'not reported')
BARE_NULLS_ZERO_COERCED=false  (no <dd>0</dd> for any null field)
```

For example the bare tile rendered:

```html
<dt>GPU utilization</dt><dd><span class="missing">nvidia-smi: no utilization.gpu reading</span></dd>
<dt>GPU temperature</dt><dd><span class="missing">not reported</span></dd>
<dt>Model</dt><dd><span class="missing">props: /props reported no model_path</span></dd>
```

```
$ python tools/check-docs.py --root .
check-docs: ok
docs_exit=0
```

## Note on a transient selftest failure

The first `python tools/manager.py --selftest` run of this turn ended with a
`ConnectionAbortedError: [WinError 10053]` from the in-process HTTP server; the
immediate re-run exited 0 with every PASS line above, and the gate run afterwards
also exited 0. `tools/manager.py` was not modified by this row. No model was loaded
and no server was started; the UI proof used the recorded fixtures.
