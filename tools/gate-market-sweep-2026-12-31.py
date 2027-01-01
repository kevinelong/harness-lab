#!/usr/bin/env python3
"""Gate for market-sweep-2026-12-31.

Fails at base because docs/market/2026-12-31.md does not exist. When it exists, the
sweep must name at least three candidates, each with a product, a version, a date, an
http(s) source link and a verdict, and must name the 3-5 rows it filed under a
"Rows filed" section; each named row must exist in docs/rows with origin "market" and
a note carrying a source link. check-task-set.py must still accept the row set.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SWEEP = os.path.join(ROOT, "docs", "market", "2026-12-31.md")
ROWS = os.path.join(ROOT, "docs", "rows")
URL = re.compile(r"https?://\S+")


def fail(msg):
    print("gate: FAIL - %s" % msg)
    sys.exit(1)


if not os.path.isfile(SWEEP):
    fail("docs/market/2026-12-31.md is missing")

text = open(SWEEP, encoding="utf-8").read()
low = text.lower()

links = sorted(set(URL.findall(text)))
if len(links) < 3:
    fail("sweep names %d http(s) link(s); at least 3 candidates need a source link" % len(links))
for word in ("verdict", "version", "2026-12-31"):
    if word not in low:
        fail("sweep does not state %r" % word)

if "rows filed" not in low:
    fail("sweep has no 'Rows filed' section naming the rows it filed")
tail = text[low.index("rows filed"):]
filed = []
for rid in re.findall(r"`([a-z0-9][a-z0-9-]{5,})`", tail):
    if rid not in filed:
        filed.append(rid)
if not 3 <= len(filed) <= 5:
    fail("sweep files %d row(s); the rule is 3-5 rows filed, smallest first" % len(filed))

for rid in filed:
    path = os.path.join(ROWS, rid + ".json")
    if not os.path.isfile(path):
        fail("named row docs/rows/%s.json does not exist" % rid)
    try:
        row = json.load(open(path, encoding="utf-8"))
    except Exception as exc:
        fail("named row %s does not parse: %s" % (rid, exc))
    if row.get("origin") != "market":
        fail("named row %s does not carry origin market" % rid)
    note = row.get("note") or ""
    if not URL.search(note):
        fail("named row %s carries no source link in its note" % rid)

rc = subprocess.call([sys.executable, os.path.join(ROOT, "tools", "check-task-set.py"),
                      "--root", ROOT])
if rc != 0:
    fail("check-task-set.py exited %d" % rc)

print("gate: OK - market sweep 2026-12-31 names %d links and files %d market row(s)"
      % (len(links), len(filed)))
sys.exit(0)
