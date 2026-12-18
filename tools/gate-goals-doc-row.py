#!/usr/bin/env python3
"""Gate for the repair row the-goals-doc-row-check-fails-at-base.

The head row the-goals-doc-names-every-active-project names `python tools/check-goals-doc.py --root .` as its
acceptance command. The driver's preflight reports a row unclassified unless that command exists on the trunk and
exits nonzero at base, so the script has to be committed with the row, not created by the worker. Queued by the
manager cycle 23:44 after preflight 23:15 measured the head row unclassified at 90c93ca.

Checked: the head row file still names tools/check-goals-doc.py; tools/check-goals-doc.py exists; running it with
--root on this tree exits nonzero (the strategy doc does not name every active devloop project yet); its --selftest
exits 0 (it can prove both failure directions on a fixture). Fails at base because tools/check-goals-doc.py is
missing.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROW = os.path.join(ROOT, 'docs', 'rows', 'the-goals-doc-names-every-active-project.json')
CHECK = os.path.join(ROOT, 'tools', 'check-goals-doc.py')


def main():
    import json
    if not os.path.exists(ROW):
        print('gate-goals-doc-row: FAIL - docs/rows/the-goals-doc-names-every-active-project.json is missing')
        return 1
    row = json.load(open(ROW, encoding='utf-8'))
    if 'tools/check-goals-doc.py' not in (row.get('acceptance') or ''):
        print('gate-goals-doc-row: FAIL - the head row acceptance does not name tools/check-goals-doc.py')
        return 1
    if not os.path.exists(CHECK):
        print('gate-goals-doc-row: FAIL - tools/check-goals-doc.py is not on trunk - the head row preflights'
              ' unclassified')
        return 1
    live = subprocess.run([sys.executable, CHECK, '--root', ROOT], cwd=ROOT,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if live.returncode == 0:
        print('gate-goals-doc-row: FAIL - tools/check-goals-doc.py exits 0 at base; the check must fail before the'
              ' doc names every project')
        return 1
    selftest = subprocess.run([sys.executable, CHECK, '--selftest'], cwd=ROOT,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if selftest.returncode != 0:
        print('gate-goals-doc-row: FAIL - tools/check-goals-doc.py --selftest exited %d' % selftest.returncode)
        print(selftest.stdout.strip()[:600])
        return 1
    print('gate-goals-doc-row: OK - tools/check-goals-doc.py exists, exits %d at base, and --selftest exits 0'
          % live.returncode)
    return 0


if __name__ == '__main__':
    sys.exit(main())
