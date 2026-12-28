#!/usr/bin/env python3
"""Gate for the-model-state-tile-is-a-read-model-with-a-show-rule.

Fails at base: tools/model_state.py does not exist.

The contract read here is the row's contract (taken from docs/evidence/
model-state-tile-dashboard-candidates.md, landed e3f4d45):

  tools/model_state.py --selftest
      exit 0 and print the tile field names.
  tools/model_state.py --from-fixture <fixture.json>
      read ONE recorded fixture (llama-server's /health, /props, /slots, /metrics bodies, an
      optional nvidia-smi CSV line, optional llama_moe_cache log lines and an optional requests
      list) and print one JSON object with the tile fields:
        state              'generating' when any slot reports is_processing, else 'idle' when
                           /health says ok, else 'error'
        prefill_tps        gauge llamacpp:prompt_tokens_seconds, else null with a reason
        decode_tps         gauge llamacpp:predicted_tokens_seconds, else null with a reason
        vram_used_mib      nvidia-smi memory.used, else null with a reason
        vram_total_mib     nvidia-smi memory.total, else null with a reason
        context_fill_pct   sum(n_prompt_tokens + n_decoded) / sum(n_ctx) * 100 over slots, else
                           null with a reason
        expert_cache_hit_pct  hit rate from the last llama_moe_cache line, else null with a reason
        recent_requests    at most the last 8 request records (older dropped)
        reasons            object naming, per unavailable field, why it is null
      Show rule: a field the server cannot supply is JSON null with a reason, NEVER 0.
  tools/manager.py exposes the /api/v1/model-state read-model endpoint.
  docs/evidence/the-model-state-tile-is-a-read-model-with-a-show-rule.md states the show rule,
  cites source 052 and names the fields.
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
    'the-model-state-tile-is-a-read-model-with-a-show-rule.md')

FIELDS = ('state', 'prefill_tps', 'decode_tps', 'vram_used_mib', 'vram_total_mib',
          'context_fill_pct', 'expert_cache_hit_pct', 'recent_requests', 'reasons')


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
    for key in ('decode_tps', 'prefill_tps', 'vram_used_mib', 'context_fill_pct',
                'expert_cache_hit_pct', 'reasons'):
        if key not in out:
            missing.append('selftest output does not print %s' % key)

    moe_line = ('llama_moe_cache: ubatch <= 8: hits = 31053, misses = 10868 (0 on the CPU), '
                'hit rate = 74.08%, uploaded = 18339.75 MiB')
    full = {
        'health': {'status': 'ok'},
        'props': {'total_slots': 1, 'default_generation_settings': {'n_ctx': 8192}},
        'slots': [{'id': 0, 'is_processing': True, 'n_ctx': 8192,
                   'n_prompt_tokens': 100, 'n_decoded': 20}],
        'metrics': 'llamacpp:prompt_tokens_seconds 933.0\nllamacpp:predicted_tokens_seconds 45.4\n',
        'nvidia_smi': 'NVIDIA GeForce RTX 5070, 11674 MiB, 12227 MiB, 100 %, 86, 169.00 W',
        'moe_cache_log': [moe_line],
        'requests': [{'time': '2026-12-28T11:00:00', 'status': 200, 'prompt_tokens': 30,
                      'output_tokens': 64, 'predicted_per_second': 45.4,
                      'predicted_ms': 1410.0, 'prompt_ms': 100.0,
                      'expert_cache_hit_pct': 74.08}],
    }
    bare = {
        'health': {'status': 'ok'},
        'props': {'total_slots': 1, 'default_generation_settings': {'n_ctx': 8192}},
        'slots': [{'id': 0, 'is_processing': False, 'n_ctx': 8192,
                   'n_prompt_tokens': 0, 'n_decoded': 0}],
        'metrics': None,
        'nvidia_smi': None,
        'moe_cache_log': [],
        'requests': [],
    }
    many = dict(full)
    many['requests'] = [{'time': 't%d' % i, 'status': 200, 'prompt_tokens': 1,
                         'output_tokens': 1, 'prompt_ms': 1.0, 'predicted_ms': 1.0}
                        for i in range(11)]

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
            for f in FIELDS:
                if f not in obj:
                    missing.append('full fixture output has no %s' % f)
            if obj.get('state') != 'generating':
                missing.append('full fixture state %r, expected generating' % obj.get('state'))
            if not _close(obj.get('prefill_tps'), 933.0):
                missing.append('full fixture prefill_tps %r, expected 933.0' % obj.get('prefill_tps'))
            if not _close(obj.get('decode_tps'), 45.4):
                missing.append('full fixture decode_tps %r, expected 45.4' % obj.get('decode_tps'))
            if not _close(obj.get('vram_used_mib'), 11674.0):
                missing.append('full fixture vram_used_mib %r, expected 11674' % obj.get('vram_used_mib'))
            if not _close(obj.get('vram_total_mib'), 12227.0):
                missing.append('full fixture vram_total_mib %r, expected 12227' % obj.get('vram_total_mib'))
            if not _close(obj.get('context_fill_pct'), 120.0 / 8192.0 * 100.0, tol=1e-3):
                missing.append('full fixture context_fill_pct %r, expected %.4f'
                               % (obj.get('context_fill_pct'), 120.0 / 8192.0 * 100.0))
            if not _close(obj.get('expert_cache_hit_pct'), 74.08):
                missing.append('full fixture expert_cache_hit_pct %r, expected 74.08'
                               % obj.get('expert_cache_hit_pct'))
            reqs = obj.get('recent_requests')
            if not isinstance(reqs, list) or len(reqs) != 1:
                missing.append('full fixture recent_requests %r, expected 1 record' % (reqs,))

        q = _run(['--from-fixture', fixture('bare.json', bare)])
        obj = _json_object(q.stdout)
        if q.returncode != 0 or obj is None:
            missing.append('--from-fixture bare exited %d without a JSON object' % q.returncode)
        else:
            if obj.get('state') != 'idle':
                missing.append('bare fixture state %r, expected idle' % obj.get('state'))
            for f in ('prefill_tps', 'decode_tps', 'vram_used_mib', 'vram_total_mib',
                      'expert_cache_hit_pct'):
                if obj.get(f) is not None:
                    missing.append('bare fixture %s is %r, expected null under the show rule (never 0)'
                                   % (f, obj.get(f)))
            reasons = obj.get('reasons')
            if not isinstance(reasons, dict):
                missing.append('bare fixture has no reasons object')
            else:
                for f in ('decode_tps', 'vram_used_mib', 'expert_cache_hit_pct'):
                    if not str(reasons.get(f) or '').strip():
                        missing.append('bare fixture reasons has no entry for %s' % f)
                joined = ' '.join(str(v) for v in reasons.values()).lower()
                for token in ('metric', 'nvidia', 'moe_cache'):
                    if token not in joined:
                        missing.append('bare fixture reasons do not name %r' % token)

        q = _run(['--from-fixture', fixture('many.json', many)])
        obj = _json_object(q.stdout)
        if q.returncode != 0 or obj is None:
            missing.append('--from-fixture many exited %d without a JSON object' % q.returncode)
        else:
            reqs = obj.get('recent_requests')
            if not isinstance(reqs, list) or len(reqs) != 8:
                missing.append('many fixture recent_requests kept %r, expected 8'
                               % (len(reqs) if isinstance(reqs, list) else reqs))
            elif reqs and reqs[-1].get('time') != 't10':
                missing.append('many fixture recent_requests did not keep the newest record last')

    manager = open(os.path.join(ROOT, 'tools', 'manager.py'), encoding='utf-8').read()
    if '/api/v1/model-state' not in manager:
        missing.append('tools/manager.py exposes no /api/v1/model-state read-model endpoint')

    if not os.path.isfile(EVIDENCE):
        missing.append('docs/evidence/the-model-state-tile-is-a-read-model-with-a-show-rule.md is missing')
    else:
        low = open(EVIDENCE, encoding='utf-8').read().lower()
        for token in ('show rule', '052', 'prefill', 'decode', 'vram', 'context fill'):
            if token not in low:
                missing.append('evidence does not state %r' % token)

    if missing:
        for m in missing:
            print('gate: FAIL - ' + m)
        sys.exit(1)
    print('gate: OK - model_state.py is a read model with a show rule and /api/v1/model-state is exposed')
    sys.exit(0)


if __name__ == '__main__':
    main()
