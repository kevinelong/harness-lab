#!/usr/bin/env python3
"""Gate for key-shape-scan-of-notes-and-photos-posts.

Fails at base because docs/evidence/key-shape-scan-2026-12-29.md does not exist.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ev = os.path.join(ROOT, "docs", "evidence", "key-shape-scan-2026-12-29.md")
if not os.path.isfile(ev):
    print("gate: FAIL - docs/evidence/key-shape-scan-2026-12-29.md is missing")
    sys.exit(1)
text = open(ev, encoding="utf-8").read()
low = text.lower()
for word in ("notes/", "photos-posts/", "git log", "count", "pattern", "destructive_guard",
             "yolo", "#5995", "#5952"):
    if word not in low:
        print("gate: FAIL - evidence must name %r" % word)
        sys.exit(1)
if "password" not in low and "key" not in low:
    print("gate: FAIL - evidence must name the key/password shapes scanned for")
    sys.exit(1)
if "printed" not in low and "redacted" not in low:
    print("gate: FAIL - evidence must state that no secret value was printed (counts and paths only)")
    sys.exit(1)
print("gate: OK - key-shape scan recorded")
sys.exit(0)
