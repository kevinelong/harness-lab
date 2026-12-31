#!/usr/bin/env python3
"""Gate for two-live-workers-cannot-share-a-file-by-pattern.

Red at base (measured 2026-12-31 03:45):
  `python tools/pattern-overlap.py --selftest` exits 2 (the tool does not exist);
  `docs/evidence/two-live-workers-cannot-share-a-file-by-pattern.md` does not exist.
HARNESS-NEWS-2026-12-30 section 1.2 / shortlist #4 (gstack #6013, merged 2026-12-30T07:49:42Z):
two planned patterns with a '*' in the same folder always counted as overlapping, so the
second worker was refused until the first finished (measured in 3 of 4 two-worker jobs);
the fix makes two patterns overlap only if some file name can fit both, case-insensitive
on every system, with **/?/[...]/braces understood, a plain folder covering everything
below it, and anything it cannot read with certainty staying an overlap.

The contract read here is the row's contract:
  python tools/pattern-overlap.py --selftest
      exit 0; prints one line per pattern pair, asked both ways round, in the form
      '<left> | <right> -> overlap' or '<left> | <right> -> no overlap':
        add*.py | list*.py              no overlap
        a* | *b                         overlap
        src/Foo*.rs | src/foo1.rs       overlap (case-insensitive)
        src/**/*.py | src/a/b/c.py      overlap
        {a,b}.txt | b.txt               overlap
        docs/ | docs/plan.json          overlap
        src/[ | src/x.py                overlap (unreadable pattern fails closed)
      the tool defines patterns_overlap(left, right).
  docs/evidence/two-live-workers-cannot-share-a-file-by-pattern.md
      records the base measurement (no overlap check exists between two live workers'
      declared file patterns; gstack #6013 ran 4,000 random pairs against ~6,000 made-up
      paths and never missed a shared file) and the selftest pair results.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(ROOT, "tools", "pattern-overlap.py")
EV = os.path.join(ROOT, "docs", "evidence",
                  "two-live-workers-cannot-share-a-file-by-pattern.md")
DOCS = os.path.join(ROOT, "tools", "check-docs.py")

problems = []

if not os.path.isfile(TOOL):
    problems.append("tools/pattern-overlap.py is missing")
    out = ""
else:
    src = open(TOOL, encoding="utf-8").read()
    if "def patterns_overlap(" not in src:
        problems.append("pattern-overlap.py has no patterns_overlap(left, right)")
    if "selftest" not in src:
        problems.append("pattern-overlap.py has no --selftest")
    p = subprocess.run([sys.executable, TOOL, "--selftest"], cwd=ROOT,
                       capture_output=True, text=True, timeout=300)
    out = (p.stdout or "") + "\n" + (p.stderr or "")
    if p.returncode != 0:
        problems.append("pattern-overlap.py --selftest exited %d: %s"
                        % (p.returncode, out.strip()[-400:]))

for token in ("add*.py | list*.py -> no overlap",
              "list*.py | add*.py -> no overlap",
              "a* | *b -> overlap",
              "*b | a* -> overlap",
              "src/Foo*.rs | src/foo1.rs -> overlap",
              "src/foo1.rs | src/Foo*.rs -> overlap",
              "src/**/*.py | src/a/b/c.py -> overlap",
              "src/a/b/c.py | src/**/*.py -> overlap",
              "{a,b}.txt | b.txt -> overlap",
              "b.txt | {a,b}.txt -> overlap",
              "docs/ | docs/plan.json -> overlap",
              "docs/plan.json | docs/ -> overlap",
              "src/[ | src/x.py -> overlap",
              "src/x.py | src/[ -> overlap"):
    if token not in out:
        problems.append("--selftest output does not state %r" % token)

if not os.path.isfile(EV):
    problems.append("docs/evidence/two-live-workers-cannot-share-a-file-by-pattern.md is missing")
else:
    low = open(EV, encoding="utf-8").read().lower()
    for token in ("overlap", "gstack", "6013", "case-insensitive", "selftest"):
        if token not in low:
            problems.append("evidence does not record %r" % token)

q = subprocess.run([sys.executable, DOCS, "--root", ROOT], capture_output=True, text=True,
                   timeout=180)
if q.returncode != 0:
    problems.append("check-docs.py --root . exited %d: %s"
                    % (q.returncode, ((q.stdout or "") + (q.stderr or "")).strip()[-300:]))

if problems:
    for pr in problems:
        print("gate: FAIL - " + pr)
    sys.exit(1)
print("gate: OK - two declared path patterns are refused only when some file name can fit both")
sys.exit(0)
