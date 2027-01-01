#!/usr/bin/env python3
"""Gate for teammate-aside-tone-scan.

Fails at base: tools/note-aside-scan.py, the baseline JSON and the evidence note do not exist.
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCAN = os.path.join(ROOT, "tools", "note-aside-scan.py")
BASELINE = os.path.join(ROOT, "results", "aside-tone-baseline-2027-01-01.json")
EVIDENCE = os.path.join(ROOT, "docs", "evidence", "teammate-aside-tone-scan.md")


def main() -> int:
    if not os.path.isfile(SCAN):
        print("gate: FAIL - tools/note-aside-scan.py is missing")
        return 1
    r = subprocess.run([sys.executable, SCAN, "--selftest"], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print("gate: FAIL - note-aside-scan.py --selftest exited %d: %s" % (r.returncode, (r.stdout + r.stderr).strip()[:300]))
        return 1
    if not os.path.isfile(BASELINE):
        print("gate: FAIL - results/aside-tone-baseline-2027-01-01.json is missing")
        return 1
    if not os.path.isfile(EVIDENCE):
        print("gate: FAIL - docs/evidence/teammate-aside-tone-scan.md is missing")
        return 1
    data = json.load(open(BASELINE, encoding="utf-8"))
    hits = data.get("hits")
    if not isinstance(hits, list):
        print("gate: FAIL - baseline JSON has no hits list")
        return 1
    for hit in hits:
        if not isinstance(hit, dict) or "file" not in hit or "phrase" not in hit:
            print("gate: FAIL - every hit needs file and phrase")
            return 1
    text = open(EVIDENCE, encoding="utf-8").read()
    for needle in ("2612.48035", "neutralis"):
        if needle not in text:
            print(f"gate: FAIL - evidence note does not mention {needle}")
            return 1
    print("gate: OK - aside tone scanner selftest, baseline and evidence recorded (%d hits)" % len(hits))
    return 0


if __name__ == "__main__":
    sys.exit(main())
