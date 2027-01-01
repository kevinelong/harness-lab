#!/usr/bin/env python3
"""Gate for harness-compare-prints-paired-disagreements (2027-01-01).

Source: HARNESS-NEWS-2027-01-01 shortlist 4, arXiv 2612.50984 (submitted 2026-12-31T17:42Z):
74 non-tied SWE-bench Verified pairs, 160 tasks against the 287 needed for the same power from
totals alone - one disagreement count per planned pair. The report states the lead and its 95%
interval but never how many pairs actually disagreed: a lead of 5 over 10 common tasks from five
harness-only wins is not the same evidence as one from five plain-only losses cancelling ten wins.

Measured at base 2027-01-01: `comparison_pair` (tools/harness-compare.py:3050) returns common,
first_run, assisted, plain_first_run, plain_assisted, lead, lead_low, lead_high, separated,
minutes, too_few and reason - no paired disagreement count; `ranking_lines` (:3140) states the
lead and the interval only.

The gate pins the contract:
- `comparison_pair` adds `disagreements`, `disagree_harness_only` and `disagree_plain_only`,
  counted over the common scored tasks where exactly one arm scored `first_run`;
- `ranking_lines` prints `paired disagreements: N (harness-only X, plain-only Y)` on the line
  that states the lead, in both the ranked and refused sections, and in the tie bullet.

Fails at base: the three keys are absent and the report carries no disagreement clause.
Runs offline, no model, no inference. The module's own `--selftest` (minutes long) is run last
and only when every check above passed, so a base preflight still answers in a second.
"""
import importlib.util
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HC = os.path.join(REPO, 'tools', 'harness-compare.py')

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


def row(name, passing):
    ids = sorted(passing) if isinstance(passing, (set, list, tuple)) else None
    return {'harness': name, 'per_task': passing, 'minutes': 1.0}


def task_set(total, first_run_ids):
    return {('t%02d' % i): ('first_run' if i in first_run_ids else 'failed') for i in range(total)}


mod = load()


def pair(plain_verdicts, harness_verdicts):
    total = len(plain_verdicts)
    plain = row('plain', plain_verdicts)
    cont = row('stub', harness_verdicts)
    p = mod.comparison_pair(plain, cont, total)
    return p, [plain, cont], total


# 1. Two arms tie 5/5 with zero disagreements.
p, rows, total = pair(task_set(5, set(range(5))), task_set(5, set(range(5))))
check(p.get('disagreements') == 0,
      'tie 5/5: disagreements is 0 (got %r)' % (p.get('disagreements'),))
check(p.get('disagree_harness_only') == 0 and p.get('disagree_plain_only') == 0,
      'tie 5/5: both disagreement directions are 0 (got %r / %r)'
      % (p.get('disagree_harness_only'), p.get('disagree_plain_only')))

# 2. A 5/5 lead over 0/5 is five harness-only disagreements.
p_lead, lead_rows, lead_total = pair(task_set(5, set()), task_set(5, set(range(5))))
check(p_lead.get('disagreements') == 5,
      '5/5 against 0/5: disagreements is 5 (got %r)' % (p_lead.get('disagreements'),))
check(p_lead.get('disagree_harness_only') == 5 and p_lead.get('disagree_plain_only') == 0,
      '5/5 against 0/5: harness-only 5, plain-only 0 (got %r / %r)'
      % (p_lead.get('disagree_harness_only'), p_lead.get('disagree_plain_only')))

# 3. A split pair counts each direction: plain passes t00,t01; harness passes t02,t03,t04,t09.
p_split, _, _ = pair(task_set(10, {0, 1}), task_set(10, {2, 3, 4, 9}))
check(p_split.get('disagree_harness_only') == 4 and p_split.get('disagree_plain_only') == 2
      and p_split.get('disagreements') == 6,
      'split pair: harness-only 4, plain-only 2, disagreements 6 (got %r / %r / %r)'
      % (p_split.get('disagree_harness_only'), p_split.get('disagree_plain_only'),
         p_split.get('disagreements')))


def lead_line(text, lead):
    needle = 'a lead of %d task(s)' % lead
    return next((line for line in text.splitlines() if needle in line), '')


# 4. The ranked lead sentence carries the count beside the lead (12/12 against 0/12 separates).
_, ranked_rows, ranked_total = pair(task_set(12, set()), task_set(12, set(range(12))))
ranked_text = '\n'.join(mod.ranking_lines(ranked_rows, ranked_total))
ranked_line = lead_line(ranked_text, 12)
check('paired disagreements: 12 (harness-only 12, plain-only 0)' in ranked_line,
      'ranked report: the lead line carries `paired disagreements: 12 (harness-only 12, plain-only 0)`'
      ' (line %r)' % (ranked_line[-160:],))

# 5. The refused lead line carries it too (5/5 against 0/5 does not separate with 5 tasks).
refused_text = '\n'.join(mod.ranking_lines(lead_rows, lead_total))
refused_line = lead_line(refused_text, 5)
check('paired disagreements: 5 (harness-only 5, plain-only 0)' in refused_line,
      'refused report: the lead line carries `paired disagreements: 5 (harness-only 5, plain-only 0)`'
      ' (line %r)' % (refused_line[-160:],))

# 6. The tie refusal bullet carries the zero count.
tie_text = '\n'.join(mod.ranking_lines(rows, total))
check('paired disagreements: 0 (harness-only 0, plain-only 0)' in tie_text,
      'tie report: the pair bullet carries `paired disagreements: 0 (harness-only 0, plain-only 0)`')

# 7. The module's own selftest stays green (run last, and only when every check above passed).
if fails:
    print('selftest: not run - %d check(s) failed above' % len(fails))
else:
    rc = subprocess.run([sys.executable, HC, '--selftest'], capture_output=True, text=True)
    tail = ((rc.stdout or '') + (rc.stderr or '')).strip().splitlines()[-3:]
    check(rc.returncode == 0, 'tools/harness-compare.py --selftest exits 0 (exit %d: %s)'
          % (rc.returncode, ' | '.join(tail)))

if fails:
    print('gate: FAILED - %d check(s) failed' % len(fails))
    sys.exit(1)
print('gate: OK - the report states the paired disagreement count beside the lead')
sys.exit(0)
