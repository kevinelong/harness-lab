#!/usr/bin/env python3
"""Gate for shrug-aside-brief-two-arm-test.

Fails at base: tools/aside-brief-test.py, the results JSON and the evidence note do not exist.
"""
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(ROOT, "tools", "aside-brief-test.py")
RESULTS_GLOB = os.path.join(ROOT, "results", "aside-brief-2027-01-*.json")
EVIDENCE = os.path.join(ROOT, "docs", "evidence", "shrug-aside-brief-two-arm-test.md")


def main() -> int:
    if not os.path.isfile(TOOL):
        print("gate: FAIL - tools/aside-brief-test.py is missing")
        return 1
    r = subprocess.run([sys.executable, TOOL, "--selftest"], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print("gate: FAIL - aside-brief-test.py --selftest exited %d: %s" % (r.returncode, (r.stdout + r.stderr).strip()[:300]))
        return 1
    files = sorted(glob.glob(RESULTS_GLOB))
    if not files:
        print("gate: FAIL - no results/aside-brief-2027-01-*.json")
        return 1
    data = json.load(open(files[-1], encoding="utf-8"))
    arms = data.get("arms")
    if not isinstance(arms, dict):
        print("gate: FAIL - results JSON has no arms object")
        return 1
    for arm in ("neutral", "aside"):
        runs = arms.get(arm)
        if not isinstance(runs, list) or len(runs) < 6:
            print(f"gate: FAIL - arm {arm} needs >= 6 runs")
            return 1
        for run in runs:
            if "passed" not in run:
                print(f"gate: FAIL - arm {arm} run missing passed")
                return 1
    if not os.path.isfile(EVIDENCE):
        print("gate: FAIL - docs/evidence/shrug-aside-brief-two-arm-test.md is missing")
        return 1
    print("gate: OK - two-arm brief test recorded (>= 6 runs per arm)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
