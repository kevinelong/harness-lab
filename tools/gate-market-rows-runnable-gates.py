#!/usr/bin/env python3
"""Gate for market-sweep-rows-name-runnable-gates (2026-12-31).

Measured 2026-12-31 (Q83): the 18:30 market-sweep round filed three rows with prose acceptance and no gate
script, so run-plan.ps1 -Preflight answered `unclassified - the acceptance names no command` and the 19:00
cycle had to repair the head row by hand. Two rows still carry prose acceptance. This gate proves every row
named in the 'Rows filed' section of docs/market/2026-12-31.md:
- has a spec under docs/rows/<id>.json;
- its acceptance opens with `python tools/gate-<name>.py must exit 0`;
- the named gate exists under tools/ and exits 0 on this tree;
- the two rows rewritten by this change name their new gates (gate-skipped-record-counts.py and
  gate-git-fixtures-identity.py), and claude-bridge-keeps-usage-across-zero-chunks names
  gate-claude-bridge-usage.py.

Usage: python tools/gate-market-rows-runnable-gates.py
Exit 0 only when every row has a runnable, green gate; each failure prints `FAIL`.
"""
import json
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOC = os.path.join(REPO, 'docs', 'market', '2026-12-31.md')
ROWS = os.path.join(REPO, 'docs', 'rows')
TOOLS = os.path.join(REPO, 'tools')

EXPECTED_GATES = {
    'a-skipped-record-is-not-counted-as-checked': 'gate-skipped-record-counts.py',
    'git-fixtures-clear-inherited-git-config': 'gate-git-fixtures-identity.py',
    'claude-bridge-keeps-usage-across-zero-chunks': 'gate-claude-bridge-usage.py',
}

fails = []


def check(cond, msg):
    print(('PASS  ' if cond else 'FAIL  ') + msg)
    if not cond:
        fails.append(msg)


def rows_filed(doc_path):
    """Row ids named in the 'Rows filed' section of the market sweep doc, in order."""
    text = open(doc_path, encoding='utf-8', errors='replace').read().splitlines()
    ids = []
    inside = False
    for line in text:
        if line.startswith('## '):
            inside = line[len('## '):].strip().lower().startswith('rows filed')
            continue
        if not inside:
            continue
        m = re.match(r'^\s*\d+\.\s+`([A-Za-z0-9._-]+)`', line)
        if m:
            ids.append(m.group(1))
    return ids


ids = rows_filed(DOC)
check(3 <= len(ids) <= 5, "the 'Rows filed' section names 3-5 rows (got %r)" % (ids,))

ran = {}
for row_id in ids:
    spec_path = os.path.join(ROWS, row_id + '.json')
    if not os.path.isfile(spec_path):
        check(False, 'row %s has a spec at docs/rows/%s.json' % (row_id, row_id))
        continue
    spec = json.load(open(spec_path, encoding='utf-8'))
    acceptance = str(spec.get('acceptance') or '')
    m = re.match(r'^python tools/(gate-[A-Za-z0-9_.-]+\.py) must exit 0(?=$|[\s:,.;-])', acceptance)
    check(m is not None,
          "row %s acceptance opens with 'python tools/gate-<name>.py must exit 0' (got %r)"
          % (row_id, acceptance[:100]))
    if not m:
        continue
    gate = m.group(1)
    if row_id in EXPECTED_GATES:
        check(gate == EXPECTED_GATES[row_id],
              'row %s names its gate %s (got %s)' % (row_id, EXPECTED_GATES[row_id], gate))
    gate_path = os.path.join(TOOLS, gate)
    check(os.path.isfile(gate_path), 'gate tools/%s exists for row %s' % (gate, row_id))
    if not os.path.isfile(gate_path):
        continue
    if gate not in ran:
        proc = subprocess.run([sys.executable, gate_path], cwd=REPO, capture_output=True,
                              text=True, encoding='utf-8', errors='replace', timeout=280)
        tail = ((proc.stdout or '') + (proc.stderr or '')).strip().splitlines()[-1:] or ['']
        ran[gate] = (proc.returncode, tail[0][:200])
    code, tail = ran[gate]
    check(code == 0, 'gate tools/%s exits 0 on this tree (exit %d: %s)' % (gate, code, tail))

check('gate-market-rows-runnable-gates.py' not in ran,
      'this gate does not call itself through the rows it checks')

if fails:
    print('gate: FAILED - %d check(s) failed' % len(fails))
    sys.exit(1)
print('gate: OK - every row the 2026-12-31 market sweep filed names a gate that exists and exits 0')
sys.exit(0)
