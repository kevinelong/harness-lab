#!/usr/bin/env python3
"""Gate for harness-compare-exposure-and-weighted-lift (2027-01-02).

Source: HARNESS-NEWS-2027-01-02 ranked shortlist 4 (NVIDIA/SkillEvaluator #1325, #1326, #1329):
#1325 per-attempt delta -0.30 where equal-case weighting gives +0.10; #1326 a pass@k rescored after
--stop-on-pass reported -1.00 when no second attempt ran; #1329 a version comparison reported +0.20
and exited 0 when the current run never activated the skill. tools/harness-compare.py prints
first_run/assisted with intervals and paired disagreements, but has no exposure column and no
per-attempt reading beside the equal-case lift.

The contract read here is the row's contract:
  comparison_pair(plain, row, total_tasks) gains over the common scored tasks:
    weighted_lift     = (first_run - plain_first_run) / common
    per_attempt_lift  = first_run / row['sessions'] - plain_first_run / plain['sessions']
                        (None when either sessions value is missing, None, or <= 0)
    exposed           = |set(row.get('exposed_tasks', [])) & set(common)| when the row carries the
                        'exposed_tasks' key, else None
    withheld          = exposed == 0, with pair['reason'] naming 'no activation' and 'withheld';
                        ranking() treats a withheld pair like too_few (not ranked) and ranking_lines()
                        names it withheld (under Not ranked, or inside the refusal reason).
  The clause printed on every line that states the pair's lead carries, beside the paired
  disagreements clause:
    'weighted lift %+0.2f per case'
    'per-attempt lift %+0.2f' or 'per-attempt lift not captured'
    'exposed E/C task(s)' or 'exposure not captured' or
    'exposure: no activation recorded - comparison withheld'
  A new offline --selftest-exposure arm stubs rows, prints one line per fixture and
  'harness-compare: selftest-exposure ok - ...', exits 0 and leaves the tree byte-identical.
  --selftest-disagreements still exits 0.
  docs/evidence/harness-compare-exposure-and-weighted-lift.md names NVIDIA/SkillEvaluator #1325,
  #1326 and #1329 and both lift readings.
  python tools/check-docs.py --root . still exits 0.

Fails at base: comparison_pair has none of the three keys; --selftest-exposure is an unknown
argument (exit 2); the evidence note is absent. Offline: one throwaway tree, the local
interpreter; no network, no inference.
"""
import importlib.util
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMPARE = os.path.join(REPO, 'tools', 'harness-compare.py')
DOCS_CHECK = os.path.join(REPO, 'tools', 'check-docs.py')
EVIDENCE = os.path.join(REPO, 'docs', 'evidence',
                        'harness-compare-exposure-and-weighted-lift.md')

FAILS = []


def check(cond, msg):
    print(('PASS  ' if cond else 'FAIL  ') + msg)
    if not cond:
        FAILS.append(msg)


def load_module():
    spec = importlib.util.spec_from_file_location('harness_compare_gate', COMPARE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def stub(harness, verdicts, sessions, exposed=None):
    row = {'harness': harness, 'minutes': 1.0, 'per_task': dict(verdicts)}
    if sessions is not None:
        row['sessions'] = sessions
    if exposed is not None:
        row['exposed_tasks'] = list(exposed)
    return row


def main():
    module = load_module()
    plain_name = module.PLAIN_NAME
    comparison_pair = module.comparison_pair
    ranking_lines = module.ranking_lines

    ids = ['t%02d' % i for i in range(3)]
    passed = {tid: 'first_run' for tid in ids}
    failed = {tid: 'failed' for tid in ids}

    # (a) equal attempts: 3/3 against 0/3, one session each -> +1.00 weighted, +1.00 per attempt, 3/3 exposed.
    plain = stub(plain_name, failed, 3)
    contender = stub('stub-equal', passed, 3, exposed=ids)
    pair = comparison_pair(plain, contender, 3)
    check(pair.get('weighted_lift') is not None
          and abs(pair['weighted_lift'] - 1.0) < 1e-6,
          'equal-attempts: weighted_lift is %r, expected 1.0' % (pair.get('weighted_lift'),))
    check(pair.get('per_attempt_lift') is not None
          and abs(pair['per_attempt_lift'] - 1.0) < 1e-6,
          'equal-attempts: per_attempt_lift is %r, expected 1.0' % (pair.get('per_attempt_lift'),))
    check(pair.get('exposed') == 3,
          'equal-attempts: exposed is %r, expected 3' % (pair.get('exposed'),))
    check(pair.get('withheld') is False,
          'equal-attempts: withheld is %r, expected False' % (pair.get('withheld'),))
    lines = '\n'.join(ranking_lines([plain, contender], 3))
    for frag in ('weighted lift +1.00 per case', 'per-attempt lift +1.00', 'exposed 3/3 task(s)'):
        check(frag in lines,
              'equal-attempts: ranking_lines lacks %r (got: %s)' % (frag, lines.replace('\n', ' | ')[:400]))

    # (b) unequal attempts: +1 first_run over 3 common tasks, but 2/10 sessions against 1/3 -> weighted positive,
    # per-attempt negative (SkillEvaluator #1325: the sign of a lift depends on the weighting).
    verdicts_b = {'t00': 'first_run', 't01': 'first_run', 't02': 'failed'}
    plain_b = stub(plain_name, {'t00': 'first_run', 't01': 'failed', 't02': 'failed'}, 3)
    contender_b = stub('stub-unequal', verdicts_b, 10, exposed=ids)
    pair_b = comparison_pair(plain_b, contender_b, 3)
    want_w = 1.0 / 3.0
    want_p = 2.0 / 10.0 - 1.0 / 3.0
    check(pair_b.get('weighted_lift') is not None
          and abs(pair_b['weighted_lift'] - want_w) < 0.006,
          'unequal-attempts: weighted_lift is %r, expected %+0.2f' % (pair_b.get('weighted_lift'), want_w))
    check(pair_b.get('per_attempt_lift') is not None
          and abs(pair_b['per_attempt_lift'] - want_p) < 0.006,
          'unequal-attempts: per_attempt_lift is %r, expected %+0.2f' % (pair_b.get('per_attempt_lift'), want_p))
    lines_b = '\n'.join(ranking_lines([plain_b, contender_b], 3))
    for frag in ('weighted lift +0.33 per case', 'per-attempt lift -0.13', 'exposed 3/3 task(s)'):
        check(frag in lines_b,
              'unequal-attempts: ranking_lines lacks %r' % frag)

    # (c) no exposure: the contender's route never loaded -> withheld, never ranked.
    contender_c = stub('stub-dark', passed, 3, exposed=[])
    pair_c = comparison_pair(plain, contender_c, 3)
    check(pair_c.get('exposed') == 0,
          'no-exposure: exposed is %r, expected 0' % (pair_c.get('exposed'),))
    check(pair_c.get('withheld') is True,
          'no-exposure: withheld is %r, expected True' % (pair_c.get('withheld'),))
    reason_c = (pair_c.get('reason') or '').lower()
    check('no activation' in reason_c and 'withheld' in reason_c,
          'no-exposure: pair reason %r does not name no activation and withheld' % (pair_c.get('reason'),))
    lines_c = '\n'.join(ranking_lines([plain, contender_c], 3))
    check('withheld' in lines_c,
          'no-exposure: ranking_lines does not name the withheld comparison: %s'
          % lines_c.replace('\n', ' | ')[:300])
    if '## Ranking refused' not in lines_c:
        check('Not ranked:' in lines_c
              and lines_c.find('stub-dark') > lines_c.find('Not ranked:'),
              'no-exposure: stub-dark appears in the ranked list rather than under Not ranked')
    check('exposure: no activation recorded - comparison withheld' in lines_c,
          'no-exposure: ranking_lines lacks the withheld exposure clause')

    # (d) no exposure record and no sessions: exposed None, per_attempt_lift None, announced not captured.
    contender_d = stub('stub-untracked', passed, None, exposed=None)
    pair_d = comparison_pair(plain, contender_d, 3)
    check(pair_d.get('exposed') is None,
          'no-record: exposed is %r, expected None' % (pair_d.get('exposed'),))
    check(pair_d.get('withheld') is False,
          'no-record: withheld is %r, expected False' % (pair_d.get('withheld'),))
    check(pair_d.get('per_attempt_lift') is None,
          'no-record: per_attempt_lift is %r, expected None' % (pair_d.get('per_attempt_lift'),))
    lines_d = '\n'.join(ranking_lines([plain, contender_d], 3))
    check('per-attempt lift not captured' in lines_d,
          'no-record: ranking_lines lacks per-attempt lift not captured')
    check('exposure not captured' in lines_d,
          'no-record: ranking_lines lacks exposure not captured')

    # (e) --selftest-exposure: offline, exit 0, names its ok line.
    proc = subprocess.run([sys.executable, COMPARE, '--selftest-exposure'],
                          cwd=REPO, capture_output=True, text=True)
    out = (proc.stdout or '') + (proc.stderr or '')
    check(proc.returncode == 0,
          '--selftest-exposure exited %d: %s' % (proc.returncode, out.strip()[:300]))
    check('selftest-exposure ok' in out,
          '--selftest-exposure output lacks its ok line: %s' % out.strip()[:300])

    # (f) the existing disagreement selftest still passes.
    proc = subprocess.run([sys.executable, COMPARE, '--selftest-disagreements'],
                          cwd=REPO, capture_output=True, text=True)
    check(proc.returncode == 0,
          '--selftest-disagreements exited %d: %s'
          % (proc.returncode, ((proc.stdout or '') + (proc.stderr or '')).strip()[:300]))

    # (g) the evidence note names its sources and both readings.
    if not os.path.isfile(EVIDENCE):
        check(False, 'docs/evidence/harness-compare-exposure-and-weighted-lift.md is missing')
    else:
        text = open(EVIDENCE, encoding='utf-8').read()
        low = text.lower()
        for word in ('skillevaluator', 'nvidia', '#1325', '#1326', '#1329', 'exposure',
                     'per-attempt', 'weighted lift'):
            check(word in low, 'evidence note lacks %r' % word)

    # (h) the documentation check still passes.
    proc = subprocess.run([sys.executable, DOCS_CHECK, '--root', REPO],
                          cwd=REPO, capture_output=True, text=True)
    check(proc.returncode == 0,
          'check-docs exited %d: %s'
          % (proc.returncode, ((proc.stdout or '') + (proc.stderr or '')).strip()[:300]))

    if FAILS:
        print('gate: FAIL - %d check(s) failed' % len(FAILS))
        return 1
    print('gate: OK - exposure, weighted and per-attempt lift gated')
    return 0


if __name__ == '__main__':
    sys.exit(main())
