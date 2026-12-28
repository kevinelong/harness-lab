#!/usr/bin/env python3
"""Gate for the-model-state-tile-reports-gpu-queue-and-kv-reuse.

Fails at base: tools/model_state.py's tile does not carry gpu_utilization_pct,
gpu_temperature_c, gpu_power_w, requests_processing, requests_deferred,
n_busy_slots_per_decode, kv_cache_cached_tokens, model_path or build_info.

The contract read here is the row's contract, grounded in
docs/evidence/model-state-tile-dashboard-candidates.md (fields 1, 6, 8, 10) and the landed
tile row's "Limit and what is next" (tools/model_state.py, landed in ee833a0):

  tools/model_state.py --from-fixture <fixture.json>
      prints one JSON object extending the landed tile fields with:
        gpu_name, gpu_utilization_pct, gpu_temperature_c, gpu_power_w
            from the nvidia-smi CSV (name, memory.used, memory.total,
            utilization.gpu, temperature.gpu, power.draw)
        requests_processing, requests_deferred, n_busy_slots_per_decode
            from the llamacpp: Prometheus gauges of the same names
        kv_cache_cached_tokens
            from the llamacpp:prompt_tokens_cached_total counter
        model_path, build_info, n_ctx
            from /props (n_ctx falls back to default_generation_settings.n_ctx)
      Show rule: a source the server cannot supply is JSON null with a reason, NEVER 0;
      a supplied 0 (e.g. requests_processing 0) is printed as 0.
  tools/model_state.py --selftest still exits 0 and prints the field names.
  python tools/check-docs.py --root . exits 0.
  docs/evidence/the-model-state-tile-reports-gpu-queue-and-kv-reuse.md exists and states the
  show rule, the fields, their sources and cites the candidates evidence.

Metric names were read from the local llama.cpp b13385 source (tools/server/server-task.cpp
to_metrics: prompt_tokens_cached_total, requests_processing, requests_deferred,
n_busy_slots_per_decode; tools/server/server-context.cpp /props: model_path, build_info).
"""
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(ROOT, 'tools', 'model_state.py')
EVIDENCE = os.path.join(
    ROOT, 'docs', 'evidence',
    'the-model-state-tile-reports-gpu-queue-and-kv-reuse.md')

NEW_FIELDS = ('gpu_name', 'gpu_utilization_pct', 'gpu_temperature_c', 'gpu_power_w',
              'requests_processing', 'requests_deferred', 'n_busy_slots_per_decode',
              'kv_cache_cached_tokens', 'model_path', 'build_info', 'n_ctx')

FULL_METRICS = (
    'llamacpp:prompt_tokens_seconds 933.0\n'
    'llamacpp:predicted_tokens_seconds 45.4\n'
    'llamacpp:requests_processing 1\n'
    'llamacpp:requests_deferred 2\n'
    'llamacpp:n_busy_slots_per_decode 1\n'
    'llamacpp:prompt_tokens_cached_total 512\n'
)

ZERO_METRICS = (
    'llamacpp:prompt_tokens_seconds 933.0\n'
    'llamacpp:predicted_tokens_seconds 45.4\n'
    'llamacpp:requests_processing 0\n'
)


def _run(args):
    return subprocess.run([sys.executable, TOOL] + args, cwd=ROOT,
                          capture_output=True, text=True, timeout=60)


def _json_object(text):
    for line in reversed((text or '').splitlines()):
        line = line.strip()
        if not line.startswith('{'):
            continue
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if isinstance(obj, dict):
            return obj
    return None


def _close(a, b, tol=1e-6):
    return isinstance(a, (int, float)) and not isinstance(a, bool) and abs(float(a) - float(b)) <= tol


def main():
    missing = []
    if not os.path.isfile(TOOL):
        print('gate: FAIL - tools/model_state.py is missing')
        sys.exit(1)

    p = _run(['--selftest'])
    out = (p.stdout or '') + '\n' + (p.stderr or '')
    if p.returncode != 0:
        missing.append('model_state.py --selftest exit %d' % p.returncode)
    for key in NEW_FIELDS:
        if key not in out:
            missing.append('selftest output does not print %s' % key)

    moe_line = ('llama_moe_cache: ubatch <= 8: hits = 31053, misses = 10868 (0 on the CPU), '
                'hit rate = 74.08%, uploaded = 18339.75 MiB')
    full = {
        'health': {'status': 'ok'},
        'props': {'total_slots': 1,
                  'default_generation_settings': {'n_ctx': 8192},
                  'model_path': 'C:/models/qwen/qwen3-30b-a3b-q4_k_m.gguf',
                  'build_info': 'b13385-451ada1'},
        'slots': [{'id': 0, 'is_processing': True, 'n_ctx': 8192,
                   'n_prompt_tokens': 100, 'n_decoded': 20}],
        'metrics': FULL_METRICS,
        'nvidia_smi': 'NVIDIA GeForce RTX 5070, 11674 MiB, 12227 MiB, 100 %, 86, 169.00 W',
        'moe_cache_log': [moe_line],
        'requests': [{'time': '2026-12-28T11:00:00', 'status': 200}],
    }
    bare = {
        'health': {'status': 'ok'},
        'props': {'total_slots': 1},
        'slots': [],
        'metrics': None,
        'nvidia_smi': None,
        'moe_cache_log': [],
        'requests': [],
    }
    zero = {
        'health': {'status': 'ok'},
        'props': {'total_slots': 1, 'default_generation_settings': {'n_ctx': 8192}},
        'slots': [{'id': 0, 'is_processing': False, 'n_ctx': 8192,
                   'n_prompt_tokens': 0, 'n_decoded': 0}],
        'metrics': ZERO_METRICS,
        'nvidia_smi': None,
        'moe_cache_log': [],
        'requests': [],
    }

    with tempfile.TemporaryDirectory(prefix='model-state-gate-') as td:
        def fixture(name, payload):
            path = os.path.join(td, name)
            with open(path, 'w', encoding='utf-8', newline='\n') as fh:
                json.dump(payload, fh)
            return path

        q = _run(['--from-fixture', fixture('full.json', full)])
        obj = _json_object(q.stdout)
        if q.returncode != 0 or obj is None:
            missing.append('--from-fixture full exited %d without a JSON object' % q.returncode)
        else:
            for f in NEW_FIELDS:
                if f not in obj:
                    missing.append('full fixture output has no %s' % f)
            if obj.get('gpu_name') != 'NVIDIA GeForce RTX 5070':
                missing.append('full fixture gpu_name %r, expected NVIDIA GeForce RTX 5070'
                               % (obj.get('gpu_name'),))
            if not _close(obj.get('gpu_utilization_pct'), 100.0):
                missing.append('full fixture gpu_utilization_pct %r, expected 100.0'
                               % (obj.get('gpu_utilization_pct'),))
            if not _close(obj.get('gpu_temperature_c'), 86.0):
                missing.append('full fixture gpu_temperature_c %r, expected 86.0'
                               % (obj.get('gpu_temperature_c'),))
            if not _close(obj.get('gpu_power_w'), 169.0):
                missing.append('full fixture gpu_power_w %r, expected 169.0'
                               % (obj.get('gpu_power_w'),))
            if not _close(obj.get('requests_processing'), 1.0):
                missing.append('full fixture requests_processing %r, expected 1'
                               % (obj.get('requests_processing'),))
            if not _close(obj.get('requests_deferred'), 2.0):
                missing.append('full fixture requests_deferred %r, expected 2'
                               % (obj.get('requests_deferred'),))
            if not _close(obj.get('n_busy_slots_per_decode'), 1.0):
                missing.append('full fixture n_busy_slots_per_decode %r, expected 1'
                               % (obj.get('n_busy_slots_per_decode'),))
            if not _close(obj.get('kv_cache_cached_tokens'), 512.0):
                missing.append('full fixture kv_cache_cached_tokens %r, expected 512'
                               % (obj.get('kv_cache_cached_tokens'),))
            if obj.get('model_path') != 'C:/models/qwen/qwen3-30b-a3b-q4_k_m.gguf':
                missing.append('full fixture model_path %r' % (obj.get('model_path'),))
            if obj.get('build_info') != 'b13385-451ada1':
                missing.append('full fixture build_info %r' % (obj.get('build_info'),))
            if not _close(obj.get('n_ctx'), 8192.0):
                missing.append('full fixture n_ctx %r, expected 8192' % (obj.get('n_ctx'),))
            if not _close(obj.get('decode_tps'), 45.4):
                missing.append('full fixture decode_tps regressed to %r'
                               % (obj.get('decode_tps'),))

        q = _run(['--from-fixture', fixture('bare.json', bare)])
        obj = _json_object(q.stdout)
        if q.returncode != 0 or obj is None:
            missing.append('--from-fixture bare exited %d without a JSON object' % q.returncode)
        else:
            for f in ('gpu_utilization_pct', 'gpu_temperature_c', 'gpu_power_w',
                      'requests_processing', 'requests_deferred', 'n_busy_slots_per_decode',
                      'kv_cache_cached_tokens', 'model_path', 'build_info', 'n_ctx'):
                if obj.get(f) is not None:
                    missing.append('bare fixture %s is %r, expected null under the show rule (never 0)'
                                   % (f, obj.get(f)))
            reasons = obj.get('reasons')
            if not isinstance(reasons, dict):
                missing.append('bare fixture has no reasons object')
            else:
                for f in ('gpu_utilization_pct', 'requests_processing',
                          'kv_cache_cached_tokens', 'model_path', 'build_info', 'n_ctx'):
                    if not str(reasons.get(f) or '').strip():
                        missing.append('bare fixture reasons has no entry for %s' % f)
                joined = ' '.join(str(v) for v in reasons.values()).lower()
                for token in ('nvidia', 'metric', 'props'):
                    if token not in joined:
                        missing.append('bare fixture reasons do not name %r' % token)

        q = _run(['--from-fixture', fixture('zero.json', zero)])
        obj = _json_object(q.stdout)
        if q.returncode != 0 or obj is None:
            missing.append('--from-fixture zero exited %d without a JSON object' % q.returncode)
        else:
            if not _close(obj.get('requests_processing'), 0.0):
                missing.append('zero fixture requests_processing %r, expected a supplied 0'
                               % (obj.get('requests_processing'),))
            if obj.get('requests_deferred') is not None:
                missing.append('zero fixture requests_deferred is %r, expected null (no gauge)'
                               % (obj.get('requests_deferred'),))
            reasons = obj.get('reasons') if isinstance(obj.get('reasons'), dict) else {}
            if not str(reasons.get('requests_deferred') or '').strip():
                missing.append('zero fixture reasons has no entry for the absent requests_deferred gauge')
            if obj.get('gpu_utilization_pct') is not None:
                missing.append('zero fixture gpu_utilization_pct is %r, expected null (no nvidia-smi)'
                               % (obj.get('gpu_utilization_pct'),))

    if not os.path.isfile(EVIDENCE):
        missing.append('docs/evidence/the-model-state-tile-reports-gpu-queue-and-kv-reuse.md is missing')
    else:
        low = open(EVIDENCE, encoding='utf-8').read().lower()
        for token in ('show rule', 'nvidia-smi', 'requests_processing', 'prompt_tokens_cached',
                      'model_path', 'build_info', 'model-state-tile-dashboard-candidates'):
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
    print('gate: OK - the model-state tile carries GPU, queue, KV-cache reuse and model identity with the show rule')
    sys.exit(0)


if __name__ == '__main__':
    main()
