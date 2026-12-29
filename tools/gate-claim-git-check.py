#!/usr/bin/env python3
"""Gate for claim-vs-git-checker.

Fails at base because tools/claim-vs-git.py does not exist.
Runs the tool's selftest, then checks the evidence note.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tool = os.path.join(ROOT, "tools", "claim-vs-git.py")
ev = os.path.join(ROOT, "docs", "evidence", "claim-vs-git-checker.md")
if not os.path.isfile(tool):
    print("gate: FAIL - tools/claim-vs-git.py is missing")
    sys.exit(1)
proc = subprocess.run([sys.executable, tool, "--selftest"], capture_output=True, text=True)
if proc.returncode != 0:
    print("gate: FAIL - tools/claim-vs-git.py --selftest exited %d: %s" %
          (proc.returncode, (proc.stdout + proc.stderr).strip()[-300:]))
    sys.exit(1)
if not os.path.isfile(ev):
    print("gate: FAIL - docs/evidence/claim-vs-git-checker.md is missing")
    sys.exit(1)
text = open(ev, encoding="utf-8").read()
low = text.lower()
for word in ("2612.43023", "ls-remote", "selftest", "claim"):
    if word not in low:
        print("gate: FAIL - evidence must name %r" % word)
        sys.exit(1)
print("gate: OK - claim-vs-git checker and its selftest recorded")
sys.exit(0)
