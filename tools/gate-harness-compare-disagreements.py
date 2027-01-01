#!/usr/bin/env python3
"""Gate for harness-compare-prints-paired-disagreements (2027-01-01).

Source: HARNESS-NEWS-2027-01-01 ranked shortlist 4, arXiv 2612.50984 (submitted
2026-12-31T17:42Z): 74 non-tied SWE-bench Verified pairs, 160 tasks against the 287 needed
for the same power from totals alone - one disagreement count per planned pair. The report
states the lead and its 95% interval but never how many pairs actually disagreed.

Measured at base 2027-01-01 on tools/harness-compare.py:
  - `comparison_pair` (:3050) returns common, first_run, assisted, plain_first_run,
    plain_assisted, lead, lead_low, lead_high, separated, minutes, too_few and reason -
    no paired disagreement count;
  - `ranking_lines` (:3140) states the lead and the interval only;
  - `python tools/harness-compare.py --selftest-disagreements` exits 2 (unrecognized).

The contract read here is the row's contract:
  `python tools/harness-compare.py --selftest-disagreements`
      exit 0, offline stub fixtures, and prints one line per fixture:
        fixture tie-5-5: disagreements=0 (harness-only 0, plain-only 0)
        fixture lead-5-5: disagreements=5 (harness-only 5, plain-only 0)
      (the fixture passes 5 of 5 in both arms; the second passes 5 of 5 in one arm and
      0 of 5 in the plain arm, so every common task disagrees).
  `comparison_pair` adds `disagreements`, `disagree_harness_only` and
  `disagree_plain_only`, counted over the common scored tasks where exactly one arm scored
  `first_run`.
  `ranking_lines` prints `paired disagreements: N (harness-only X, plain-only Y)` on the
  line that states the lead, in both the ranked and refused sections, and in the tie bullet.
  docs/evidence/harness-compare-prints-paired-disagreements.md records the base
  measurement. `python tools/check-docs.py --root .` still exits 0.

Fails at base: the three keys are absent, the report carries no disagreement clause, the
flag is unrecognized and the evidence file does not exist. Offline, no model, no inference.
"""
import importlib.util
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HC = os.path.join(REPO, 'tools', 'harness-compare.py')
EV = os.path.join(REPO, 'docs', 'evidence', 'harness-compare-prints-paired-disagreements.md')
DOCS = os.path.join(REPO, 'tools', 'check-docs.py')

fails = []


def check(cond, msg):
    print(('PASS  ' if cond else 'FAIL  ') + msg)
    if not cond:
        fails.append(msg)


def load():
    spec = importlib.util.spec_from_file_location('harness_compare_disagreements_gate', HC)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


mod = load()


def task_set(total, first_run_ids):
    return {'t%02d' % i: ('first_run' if i in first_run_ids else 'failed') for i in range(total)}


def pair(plain_verdicts, harness_verdicts):
    plain = {'harness': 'plain', 'per_task': plain_verdicts, 'minutes': 1.0}
    cont = {'harness': 'stub', 'per_task': harness_verdicts, 'minutes': 1.0}
    total = len(plain_verdicts)
    return mod.comparison_pair(plain, cont, total), [plain, cont], total


# 1. comparison_pair counts the disagreements in both directions over the common scored tasks.
p_tie, tie_rows, tie_total = pair(task_set(5, set(range(5))), task_set(5, set(range(5))))
check(p_tie.get('disagreements') == 0,
      'tie 5/5: disagreements is 0 (got %r)' % (p_tie.get('disagreements'),))
check(p_tie.get('disagree_harness_only') == 0 and p_tie.get('disagree_plain_only') == 0,
      'tie 5/5: harness-only 0, plain-only 0 (got %r / %r)'
      % (p_tie.get('disagree_harness_only'), p_tie.get('disagree_plain_only')))

p_lead, lead_rows, lead_total = pair(task_set(5, set()), task_set(5, set(range(5))))
check(p_lead.get('disagreements') == 5,
      '5/5 against 0/5: disagreements is 5 (got %r)' % (p_lead.get('disagreements'),))
check(p_lead.get('disagree_harness_only') == 5 and p_lead.get('disagree_plain_only') == 0,
      '5/5 against 0/5: harness-only 5, plain-only 0 (got %r / %r)'
      % (p_lead.get('disagree_harness_only'), p_lead.get('disagree_plain_only')))

p_split, _, _ = pair(task_set(10, {0, 1}), task_set(10, {2, 3, 4, 9}))
check(p_split.get('disagree_harness_only') == 4 and p_split.get('disagree_plain_only') == 2
      and p_split.get('disagreements') == 6,
      'split pair: harness-only 4, plain-only 2, disagreements 6 (got %r / %r / %r)'
      % (p_split.get('disagree_harness_only'), p_split.get('disagree_plain_only'),
         p_split.get('disagreements')))


def lead_line(text, lead):
    needle = 'a lead of %d task(s)' % lead
    return next((line for line in text.splitlines() if needle in line), '')


# 2. ranking_lines prints the count on the line that states the lead.
_, ranked_rows, ranked_total = pair(task_set(12, set()), task_set(12, set(range(12))))
ranked_text = '\n'.join(mod.ranking_lines(ranked_rows, ranked_total))
ranked_line = lead_line(ranked_text, 12)
check('paired disagreements: 12 (harness-only 12, plain-only 0)' in ranked_line,
      'ranked report: the lead line carries `paired disagreements: 12 (harness-only 12, plain-only 0)`'
      ' (line ends %r)' % (ranked_line[-120:],))

refused_text = '\n'.join(mod.ranking_lines(lead_rows, lead_total))
refused_line = lead_line(refused_text, 5)
check('paired disagreements: 5 (harness-only 5, plain-only 0)' in refused_line,
      'refused report: the lead line carries `paired disagreements: 5 (harness-only 5, plain-only 0)`'
      ' (line ends %r)' % (refused_line[-120:],))

tie_text = '\n'.join(mod.ranking_lines(tie_rows, tie_total))
check('paired disagreements: 0 (harness-only 0, plain-only 0)' in tie_text,
      'tie report: the pair bullet carries `paired disagreements: 0 (harness-only 0, plain-only 0)`')

# 3. The narrow selftest runs the two fixtures through the stub server offline.
try:
    p = subprocess.run([sys.executable, HC, '--selftest-disagreements'], cwd=REPO,
                       capture_output=True, text=True, timeout=180)
    out = ((p.stdout or '') + '\n' + (p.stderr or '')).strip()
    check(p.returncode == 0,
          'tools/harness-compare.py --selftest-disagreements exits 0 (exit %d: %s)'
          % (p.returncode, out[-200:]))
    for token in ('fixture tie-5-5: disagreements=0 (harness-only 0, plain-only 0)',
                  'fixture lead-5-5: disagreements=5 (harness-only 5, plain-only 0)'):
        check(token in out, '--selftest-disagreements output states %r' % token)
except subprocess.TimeoutExpired:
    check(False, '--selftest-disagreements did not finish inside 180 s')
except OSError as exc:
    check(False, '--selftest-disagreements could not run: %s' % exc)

# 4. The evidence file records the base measurement.
if not os.path.isfile(EV):
    check(False, 'docs/evidence/harness-compare-prints-paired-disagreements.md is missing')
else:
    low = open(EV, encoding='utf-8').read().lower()
    for token in ('disagreements', '2612.50984', 'selftest-disagreements', 'lead'):
        check(token in low, 'evidence records %r' % token)

# 5. The repository docs still check clean.
q = subprocess.run([sys.executable, DOCS, '--root', REPO], cwd=REPO,
                   capture_output=True, text=True, timeout=180)
check(q.returncode == 0, 'python tools/check-docs.py --root . exits 0 (exit %d: %s)'
      % (q.returncode, ((q.stdout or '') + (q.stderr or '')).strip()[-200:]))

if fails:
    print('gate: FAILED - %d check(s) failed' % len(fails))
    sys.exit(1)
print('gate: OK - the report states the paired disagreement count beside the lead')
sys.exit(0)
