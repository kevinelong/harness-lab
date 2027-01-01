#!/usr/bin/env python3
"""Gate for market-sweep-rows-name-runnable-gates.

Fails at base (measured 2026-12-31 19:00, Q83): two of the three rows named in
docs/market/2026-12-31.md's "Rows filed" section carry prose acceptance, so
run-plan.ps1 -Preflight classifies them "unclassified - the acceptance names no
command" and a round bounces on the head row (the 19:00 cycle had to author
tools/gate-claude-bridge-usage.py and rewrite that row by hand).

When fixed, every row named there has an acceptance of the form
"python tools/gate-<name>.py must exit 0: ..." - the shape the preflight extractor
matches - that gate exists under tools/, and it exits 0 on this tree.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SWEEP = os.path.join(ROOT, "docs", "market", "2026-12-31.md")
ROWS = os.path.join(ROOT, "docs", "rows")
RID = re.compile(r"`([a-z0-9][a-z0-9-]{5,})`")
CMD = re.compile(r"^python[ \t]+(tools/gate-[A-Za-z0-9._-]+\.py)[ \t]+must exit 0")


def filed_ids():
    text = open(SWEEP, encoding="utf-8").read()
    low = text.lower()
    if "rows filed" not in low:
        return []
    tail = text[low.index("rows filed"):]
    out = []
    for rid in RID.findall(tail):
        if "." in rid:
            continue
        if rid not in out:
            out.append(rid)
    return out


def main():
    if not os.path.isfile(SWEEP):
        print("gate: FAIL - docs/market/2026-12-31.md is missing")
        return 1
    ids = filed_ids()
    if not 3 <= len(ids) <= 5:
        print("gate: FAIL - sweep names %d filed row(s); expected 3-5" % len(ids))
        return 1
    fails = []
    for rid in ids:
        path = os.path.join(ROWS, rid + ".json")
        if not os.path.isfile(path):
            fails.append("%s: docs/rows/%s.json does not exist" % (rid, rid))
            continue
        try:
            row = json.load(open(path, encoding="utf-8"))
        except Exception as exc:
            fails.append("%s: row does not parse: %s" % (rid, exc))
            continue
        acc = (row.get("acceptance") or "").strip()
        m = CMD.match(acc)
        if not m:
            fails.append("%s: acceptance names no runnable gate command - it opens %r"
                         % (rid, acc[:70]))
            continue
        gate = os.path.join(ROOT, m.group(1).replace("/", os.sep))
        if not os.path.isfile(gate):
            fails.append("%s: names %s, which does not exist" % (rid, m.group(1)))
            continue
        rc = subprocess.call([sys.executable, gate], cwd=ROOT,
                             stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
        if rc != 0:
            fails.append("%s: %s exits %d" % (rid, m.group(1), rc))
    if fails:
        for f in fails:
            print("gate: FAIL - %s" % f)
        print("gate: %d problem(s) across %d filed row(s)" % (len(fails), len(ids)))
        return 1
    print("gate: OK - %d filed row(s), each naming a runnable gate that exits 0" % len(ids))
    return 0


if __name__ == "__main__":
    sys.exit(main())
