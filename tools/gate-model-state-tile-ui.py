#!/usr/bin/env python3
"""Gate for showing the model-state tile in Fleet Control's room.

Fails at base: tools/control_ui.html never calls /api/v1/model-state, has no
id="modelTile" element, names none of the tile's metric fields and never reads
the tile's `reasons` object for a null field (no 'not reported' placeholder);
docs/evidence/control-panel-model-state-tile.md does not exist.

The contract read here is the record the read model came from:
docs/evidence/model-state-tile-dashboard-candidates.md (2026-12-28) and
docs/evidence/the-model-state-tile-is-a-read-model-with-a-show-rule.md /
the-model-state-tile-reports-gpu-queue-and-kv-reuse.md (both landed, exposing
tools/model_state.py and /api/v1/model-state in tools/manager.py with the show
rule: every field the sources cannot supply is JSON null with a named reason,
never 0). The endpoint has no UI consumer.

  tools/control_ui.html
    - fetches /api/v1/model-state and renders it into an element id="modelTile"
      inside the room
    - names the GPU / queue / KV-cache / model-identity fields:
      gpu_utilization_pct, gpu_temperature_c, gpu_power_w, requests_processing,
      requests_deferred, n_busy_slots_per_decode, kv_cache_cached_tokens,
      model_path, build_info, n_ctx
    - keeps the show rule: reads the tile's `reasons` object, shows a reason or
      'not reported' for a missing field, and never coerces a missing numeric
      field to 0 (no `field || 0` on the tile's numeric fields)
  tools/manager.py
    - still serves /api/v1/model-state and its --selftest exits 0
  python tools/check-docs.py --root . exits 0.
  docs/evidence/control-panel-model-state-tile.md exists and states the room
  tile, the endpoint, the show rule, and the candidates record it follows.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UI = os.path.join(ROOT, 'tools', 'control_ui.html')
MANAGER = os.path.join(ROOT, 'tools', 'manager.py')
EVIDENCE = os.path.join(ROOT, 'docs', 'evidence',
                        'control-panel-model-state-tile.md')

FIELDS = ('gpu_utilization_pct', 'gpu_temperature_c', 'gpu_power_w',
          'requests_processing', 'requests_deferred', 'n_busy_slots_per_decode',
          'kv_cache_cached_tokens', 'model_path', 'build_info', 'n_ctx')

# A tile numeric field coerced to zero would hide a missing source and break the
# show rule (null with a reason, never 0).
ZERO_COERCE_RE = re.compile(
    r'(gpu_utilization_pct|gpu_temperature_c|gpu_power_w|requests_processing|'
    r'requests_deferred|n_busy_slots_per_decode|kv_cache_cached_tokens)\s*'
    r'[\w.()\[\]"\']*\s*\|\|\s*0\b')


def main():
    missing = []
    if not os.path.isfile(UI):
        print('gate: FAIL - tools/control_ui.html is missing')
        sys.exit(1)
    html = open(UI, encoding='utf-8').read()

    if '/api/v1/model-state' not in html:
        missing.append('control_ui.html never fetches /api/v1/model-state')
    if 'id="modelTile"' not in html:
        missing.append('control_ui.html has no model-state tile element id="modelTile"')
    for f in FIELDS:
        if f not in html:
            missing.append('control_ui.html does not name the model-state field %s' % f)
    if 'reasons' not in html:
        missing.append('control_ui.html never reads the tile reasons object (show rule)')
    if 'not reported' not in html.lower():
        missing.append("control_ui.html shows no 'not reported' placeholder for a missing field")
    m = ZERO_COERCE_RE.search(html)
    if m:
        missing.append('control_ui.html coerces %s to 0 instead of showing the reason'
                       % m.group(1))

    if not os.path.isfile(MANAGER):
        missing.append('tools/manager.py is missing')
    else:
        src = open(MANAGER, encoding='utf-8').read()
        if '/api/v1/model-state' not in src:
            missing.append('manager.py serves no /api/v1/model-state endpoint')
        p = subprocess.run([sys.executable, MANAGER, '--selftest'], cwd=ROOT,
                           capture_output=True, text=True, timeout=300)
        if p.returncode != 0:
            missing.append('manager.py --selftest exit %d' % p.returncode)

    if not os.path.isfile(EVIDENCE):
        missing.append('docs/evidence/control-panel-model-state-tile.md is missing')
    else:
        low = open(EVIDENCE, encoding='utf-8').read().lower()
        for token in ('model-state', '/api/v1/model-state', 'show rule',
                      'null', 'reason', 'modelTile'.lower(),
                      'model-state-tile-dashboard-candidates'):
            if token not in low:
                missing.append('evidence does not state %r' % token)

    d = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'check-docs.py'),
                        '--root', ROOT], cwd=ROOT, capture_output=True, text=True, timeout=120)
    if d.returncode != 0:
        missing.append('python tools/check-docs.py --root . exited %d' % d.returncode)

    if missing:
        for m in missing:
            print('gate: FAIL - ' + m)
        sys.exit(1)
    print('gate: OK - Fleet Control shows the model-state tile in the room with the '
          'null-plus-reason show rule')
    sys.exit(0)


if __name__ == '__main__':
    main()
