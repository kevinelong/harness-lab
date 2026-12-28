#!/usr/bin/env python3
"""Fleet Control's model-state tile: a read model with a show rule.

Reads llama-server's /health, /props, /slots, /metrics, the host's nvidia-smi CSV, the
llama_moe_cache log lines and a bounded request ring. The show rule (source 052,
photos-posts/052.md, chosen in docs/evidence/model-state-tile-dashboard-candidates.md):
every field the sources cannot supply is JSON null with a named reason, NEVER 0 - so a
missing --metrics flag or nvidia-smi is visible instead of a silently wrong dashboard.

    python tools/model_state.py --selftest
    python tools/model_state.py --from-fixture <fixture.json>
    python tools/model_state.py --url http://127.0.0.1:8080 [--moe-log <file>]

Fields: state, prefill_tps, decode_tps, vram_used_mib, vram_total_mib,
context_fill_pct, expert_cache_hit_pct, recent_requests, reasons.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request

FIELDS = ('state', 'prefill_tps', 'decode_tps', 'vram_used_mib', 'vram_total_mib',
          'context_fill_pct', 'expert_cache_hit_pct', 'recent_requests', 'reasons')

RECENT_REQUESTS_MAX = 8

METRIC_PREFILL = 'llamacpp:prompt_tokens_seconds'
METRIC_DECODE = 'llamacpp:predicted_tokens_seconds'

_RE_METRIC_LINE = re.compile(r'^\s*([A-Za-z_:][A-Za-z0-9_:]*)(?:\{[^}]*\})?\s+'
                             r'([-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)\s*$')
_RE_MOE_HIT = re.compile(r'hit rate\s*=\s*([0-9]+(?:\.[0-9]+)?)\s*%')
_RE_NUMBER = re.compile(r'[-+]?(?:\d+\.?\d*|\.\d+)')


def parse_metrics(text):
    """Gauge name -> float from a Prometheus text body (comments and labels tolerated)."""
    out = {}
    if not text:
        return out
    if isinstance(text, dict):
        for k, v in text.items():
            try:
                out[str(k)] = float(v)
            except (TypeError, ValueError):
                continue
        return out
    for line in str(text).splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        m = _RE_METRIC_LINE.match(line)
        if not m:
            continue
        name = m.group(1)
        # Prometheus family suffixes occasionally appear as _sum/_count; keep the exact name only
        if name not in out:
            out[name] = float(m.group(2))
    return out


def _mib_from_field(field):
    """'11674 MiB' -> 11674.0; '12 GiB' -> 12288.0; '11674' -> 11674.0."""
    if field is None:
        return None
    m = _RE_NUMBER.search(str(field))
    if not m:
        return None
    value = float(m.group(0))
    unit = str(field).lower()
    if 'gib' in unit or re.search(r'\bgb\b', unit):
        value *= 1024.0
    return value


def parse_nvidia_smi(text):
    """Parse the noheader nvidia-smi CSV: name, memory.used, memory.total,
    utilization.gpu, temperature.gpu, power.draw. Returns a dict of the first GPU."""
    if text is None:
        return None
    lines = [ln.strip() for ln in str(text).splitlines() if ln.strip()]
    # nvidia-smi prints 'Not Supported' or error messages; only a comma-separated line counts
    for line in lines:
        parts = [p.strip() for p in line.split(',')]
        if len(parts) < 3:
            continue
        used = _mib_from_field(parts[1])
        total = _mib_from_field(parts[2])
        if used is None and total is None:
            continue
        out = {'gpu_name': parts[0],
               'vram_used_mib': used,
               'vram_total_mib': total}
        if len(parts) >= 4:
            m = _RE_NUMBER.search(parts[3])
            out['utilization_pct'] = float(m.group(0)) if m else None
        if len(parts) >= 5:
            m = _RE_NUMBER.search(parts[4])
            out['temperature_c'] = float(m.group(0)) if m else None
        if len(parts) >= 6:
            m = _RE_NUMBER.search(parts[5])
            out['power_w'] = float(m.group(0)) if m else None
        return out
    return None


def parse_moe_cache_hit(lines):
    """Last `llama_moe_cache: ... hit rate = N%` value, or None."""
    if not lines:
        return None
    if isinstance(lines, str):
        lines = lines.splitlines()
    hit = None
    for line in lines:
        m = _RE_MOE_HIT.search(str(line))
        if m:
            hit = float(m.group(1))
    return hit


def _slot_n_ctx(slot, props):
    for key in ('n_ctx',):
        v = slot.get(key)
        if isinstance(v, (int, float)) and v > 0:
            return float(v)
    props = props if isinstance(props, dict) else {}
    dgs = props.get('default_generation_settings') or {}
    for v in (dgs.get('n_ctx'), props.get('n_ctx'), props.get('n_ctx_per_seq')):
        if isinstance(v, (int, float)) and v > 0:
            return float(v)
    return None


def _round(value, ndigits=4):
    if value is None:
        return None
    return round(float(value), ndigits)


def build_tile(health=None, props=None, slots=None, metrics=None,
               nvidia_smi=None, moe_cache_log=None, requests=None):
    """Build the tile JSON object from already-collected source bodies."""
    reasons = {}
    slots = slots if isinstance(slots, list) else []
    requests = requests if isinstance(requests, list) else []

    # -- state: generating when any slot is processing, idle when /health ok, else error
    status = None
    if isinstance(health, dict):
        status = health.get('status')
    processing = any(isinstance(s, dict) and bool(s.get('is_processing')) for s in slots)
    if processing:
        state = 'generating'
    elif str(status or '').strip().lower() == 'ok':
        state = 'idle'
    else:
        state = 'error'
        reasons['state'] = ('health: /health did not report status ok'
                            + ('' if health is not None else ' (no /health body)'))

    # -- speed gauges from /metrics
    gauges = parse_metrics(metrics)
    prefill = gauges.get(METRIC_PREFILL)
    decode = gauges.get(METRIC_DECODE)
    if prefill is None:
        reasons['prefill_tps'] = ('metrics: gauge %s absent (start llama-server with --metrics; '
                                  '/metrics not reachable or the gauge is missing)' % METRIC_PREFILL)
    if decode is None:
        reasons['decode_tps'] = ('metrics: gauge %s absent (start llama-server with --metrics; '
                                 '/metrics not reachable or the gauge is missing)' % METRIC_DECODE)

    # -- VRAM from nvidia-smi
    gpu = parse_nvidia_smi(nvidia_smi)
    vram_used = gpu.get('vram_used_mib') if gpu else None
    vram_total = gpu.get('vram_total_mib') if gpu else None
    if vram_used is None:
        reasons['vram_used_mib'] = ('nvidia-smi: no memory.used reading (no GPU CSV line or '
                                    'nvidia-smi unavailable)')
    if vram_total is None:
        reasons['vram_total_mib'] = ('nvidia-smi: no memory.total reading (no GPU CSV line or '
                                     'nvidia-smi unavailable)')

    # -- context fill from /slots (+ /props n_ctx fallback)
    ctx_fill = None
    used_tokens = 0.0
    total_ctx = 0.0
    have_ctx = False
    for slot in slots:
        if not isinstance(slot, dict):
            continue
        n_ctx = _slot_n_ctx(slot, props)
        if n_ctx is None:
            continue
        have_ctx = True
        total_ctx += n_ctx
        p = slot.get('n_prompt_tokens')
        d = slot.get('n_decoded')
        used_tokens += float(p) if isinstance(p, (int, float)) else 0.0
        used_tokens += float(d) if isinstance(d, (int, float)) else 0.0
    if have_ctx and total_ctx > 0:
        ctx_fill = used_tokens / total_ctx * 100.0
    else:
        reasons['context_fill_pct'] = ('slots: no slot reported a context size '
                                       '(/slots missing or n_ctx absent, /props fallback absent)')

    # -- expert cache hit rate from the log-only llama_moe_cache line
    moe_hit = parse_moe_cache_hit(moe_cache_log)
    if moe_hit is None:
        reasons['expert_cache_hit_pct'] = ('llama_moe_cache: no "hit rate = N%" line in the log '
                                           '(only emitted at a clean context free with --moe-cache-mib)')

    # -- bounded request ring: newest last, older dropped
    recent = []
    for r in requests[-RECENT_REQUESTS_MAX:]:
        recent.append(dict(r) if isinstance(r, dict) else r)

    return {
        'state': state,
        'prefill_tps': _round(prefill, 4) if prefill is not None else None,
        'decode_tps': _round(decode, 4) if decode is not None else None,
        'vram_used_mib': vram_used,
        'vram_total_mib': vram_total,
        'context_fill_pct': _round(ctx_fill, 4) if ctx_fill is not None else None,
        'expert_cache_hit_pct': _round(moe_hit, 4) if moe_hit is not None else None,
        'recent_requests': recent,
        'reasons': reasons,
    }


def tile_from_fixture(payload):
    """Build the tile from one recorded fixture object (the gate's input)."""
    if not isinstance(payload, dict):
        return empty_tile('fixture: payload is not a JSON object')
    return build_tile(
        health=payload.get('health'),
        props=payload.get('props'),
        slots=payload.get('slots'),
        metrics=payload.get('metrics'),
        nvidia_smi=payload.get('nvidia_smi'),
        moe_cache_log=payload.get('moe_cache_log'),
        requests=payload.get('requests'),
    )


def empty_tile(reason):
    """A tile whose every source is absent, with the blocking reason named."""
    tile = build_tile()
    tile['reasons']['source'] = reason
    return tile


def _fetch(url, path, timeout=2.0):
    try:
        with urllib.request.urlopen(url.rstrip('/') + path, timeout=timeout) as r:
            return r.read().decode('utf-8', errors='replace')
    except (urllib.error.URLError, OSError, ValueError):
        return None


def _load_json(text):
    if text is None:
        return None
    try:
        return json.loads(text)
    except ValueError:
        return None


def _run_nvidia_smi(timeout=5):
    cmd = ['nvidia-smi',
           '--query-gpu=name,memory.used,memory.total,utilization.gpu,temperature.gpu,power.draw',
           '--format=csv,noheader']
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.SubprocessError):
        return None
    if p.returncode != 0:
        return None
    return p.stdout


def _tail_lines(path, limit=200):
    try:
        with open(path, 'r', encoding='utf-8', errors='replace') as fh:
            lines = fh.readlines()
        return lines[-limit:]
    except OSError:
        return None


def collect_live(url, moe_log=None, nvidia_smi=True, requests=None):
    """Read the live llama-server endpoints plus nvidia-smi and an optional moe log."""
    health = _load_json(_fetch(url, '/health'))
    props = _load_json(_fetch(url, '/props'))
    slots_raw = _load_json(_fetch(url, '/slots'))
    slots = slots_raw.get('slots') if isinstance(slots_raw, dict) else slots_raw
    metrics = _fetch(url, '/metrics')
    gpu_csv = _run_nvidia_smi() if nvidia_smi else None
    moe_lines = _tail_lines(moe_log) if moe_log else None
    return build_tile(health=health, props=props, slots=slots, metrics=metrics,
                      nvidia_smi=gpu_csv, moe_cache_log=moe_lines, requests=requests)


def collect(fixture=None, url=None, moe_log=None, requests=None):
    """Entry used by tools/manager.py: fixture path, or live URL, or an empty named tile."""
    if fixture:
        try:
            with open(fixture, 'r', encoding='utf-8') as fh:
                payload = json.load(fh)
        except (OSError, ValueError) as e:
            return empty_tile('fixture %s unreadable: %s' % (fixture, e))
        return tile_from_fixture(payload)
    if url:
        return collect_live(url, moe_log=moe_log, requests=requests)
    return empty_tile('no llama-server URL configured (set MODEL_STATE_URL or MODEL_STATE_FIXTURE)')


def selftest():
    """Prove the pure parser above and print the tile field names."""
    moe = ('llama_moe_cache: ubatch <= 8: hits = 31053, misses = 10868 (0 on the CPU), '
           'hit rate = 74.08%, uploaded = 18339.75 MiB')
    full = build_tile(
        health={'status': 'ok'},
        props={'total_slots': 1, 'default_generation_settings': {'n_ctx': 8192}},
        slots=[{'id': 0, 'is_processing': True, 'n_ctx': 8192,
                'n_prompt_tokens': 100, 'n_decoded': 20}],
        metrics='llamacpp:prompt_tokens_seconds 933.0\nllamacpp:predicted_tokens_seconds 45.4\n',
        nvidia_smi='NVIDIA GeForce RTX 5070, 11674 MiB, 12227 MiB, 100 %, 86, 169.00 W',
        moe_cache_log=[moe],
        requests=[{'time': 't0'}],
    )
    bare = build_tile(
        health={'status': 'ok'},
        props={'total_slots': 1, 'default_generation_settings': {'n_ctx': 8192}},
        slots=[{'id': 0, 'is_processing': False, 'n_ctx': 8192,
                'n_prompt_tokens': 0, 'n_decoded': 0}],
        metrics=None, nvidia_smi=None, moe_cache_log=[], requests=[],
    )
    many = build_tile(
        health={'status': 'ok'}, props={}, slots=[],
        metrics=None, nvidia_smi=None, moe_cache_log=[],
        requests=[{'time': 't%d' % i} for i in range(11)],
    )
    failures = []

    def check(name, cond):
        if not cond:
            failures.append(name)

    check('full state generating', full['state'] == 'generating')
    check('full prefill 933.0', full['prefill_tps'] == 933.0)
    check('full decode 45.4', full['decode_tps'] == 45.4)
    check('full vram used 11674', full['vram_used_mib'] == 11674.0)
    check('full vram total 12227', full['vram_total_mib'] == 12227.0)
    check('full context fill', abs(full['context_fill_pct'] - 120.0 / 8192.0 * 100.0) < 1e-3)
    check('full expert cache hit 74.08', full['expert_cache_hit_pct'] == 74.08)
    check('full keeps one request', len(full['recent_requests']) == 1)
    check('full has no reasons', full['reasons'] == {})
    check('bare state idle', bare['state'] == 'idle')
    for f in ('prefill_tps', 'decode_tps', 'vram_used_mib', 'vram_total_mib',
              'expert_cache_hit_pct'):
        check('bare %s is null (never 0)' % f, bare[f] is None)
        check('bare names a reason for %s' % f, bool(str(bare['reasons'].get(f) or '').strip()))
    joined = ' '.join(bare['reasons'].values()).lower()
    for token in ('metric', 'nvidia', 'moe_cache'):
        check('bare reasons name %r' % token, token in joined)
    check('many keeps last 8', len(many['recent_requests']) == 8)
    check('many newest last', many['recent_requests'][-1].get('time') == 't10')

    print('selftest fields: ' + ' '.join(FIELDS))
    if failures:
        for f in failures:
            print('selftest: FAIL - ' + f)
        return 1
    print('selftest: OK - show rule holds (null with a reason, never 0)')
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='Fleet Control model-state tile read model')
    ap.add_argument('--selftest', action='store_true', help='run internal checks and print field names')
    ap.add_argument('--from-fixture', metavar='PATH',
                    help='build the tile from one recorded fixture JSON')
    ap.add_argument('--url', help='live llama-server base URL')
    ap.add_argument('--moe-log', help='server log file carrying llama_moe_cache lines')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.from_fixture:
        try:
            with open(a.from_fixture, 'r', encoding='utf-8') as fh:
                payload = json.load(fh)
        except (OSError, ValueError) as e:
            print(json.dumps(empty_tile('fixture unreadable: %s' % e)))
            return 0
        print(json.dumps(tile_from_fixture(payload)))
        return 0
    if a.url:
        print(json.dumps(collect_live(a.url, moe_log=a.moe_log)))
        return 0
    ap.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main())
