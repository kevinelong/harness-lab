#!/usr/bin/env python3
"""Base-failing gate: harvest.py --check-session reports the stale cookie marker without network.

Fails at base: harvest.py has no --check-session flag and argparse exits 2.
"""
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))
HARVEST = os.path.join(ROOT, "watch-later-harvest", "harvest.py")


def run(env, *args):
    return subprocess.run([sys.executable, HARVEST, *args], env=env, capture_output=True, text=True)


def main():
    with tempfile.TemporaryDirectory(prefix="wl-session-") as tmp:
        env = dict(os.environ)
        env["LOCALAPPDATA"] = tmp
        fresh = run(env, "--check-session")
        if fresh.returncode != 0:
            print("gate: --check-session with no marker exited %d (expected 0)" % fresh.returncode)
            print((fresh.stdout + fresh.stderr).strip())
            return 1
        if "fresh" not in fresh.stdout.lower():
            print("gate: fresh session did not say fresh: %r" % fresh.stdout.strip())
            return 1
        fresh_json = run(env, "--check-session", "--json")
        if fresh_json.returncode != 0:
            print("gate: fresh --json exited %d" % fresh_json.returncode)
            return 1
        try:
            obj = json.loads(fresh_json.stdout)
        except Exception as exc:
            print("gate: fresh --json is not JSON: %s" % exc)
            return 1
        if obj.get("session") != "fresh":
            print("gate: fresh --json session=%r" % obj.get("session"))
            return 1
        marker_dir = os.path.join(tmp, "omp", "watch-later")
        os.makedirs(marker_dir, exist_ok=True)
        marker = os.path.join(marker_dir, "COOKIES-EXPIRED.txt")
        with open(marker, "w", encoding="utf-8") as f:
            f.write("2026-12-17T09:00:00: refused\n")
        stale = run(env, "--check-session")
        if stale.returncode != 3:
            print("gate: stale --check-session exited %d (expected 3)" % stale.returncode)
            print((stale.stdout + stale.stderr).strip())
            return 1
        if "COOKIES-EXPIRED.txt" not in (stale.stdout + stale.stderr):
            print("gate: stale output does not name COOKIES-EXPIRED.txt")
            return 1
        stale_json = run(env, "--check-session", "--json")
        if stale_json.returncode != 3:
            print("gate: stale --json exited %d (expected 3)" % stale_json.returncode)
            return 1
        try:
            obj = json.loads(stale_json.stdout)
        except Exception as exc:
            print("gate: stale --json is not JSON: %s" % exc)
            return 1
        if obj.get("session") != "expired" or "COOKIES-EXPIRED.txt" not in str(obj.get("marker", "")):
            print("gate: stale --json fields: %r" % obj)
            return 1
    readme = open(os.path.join(ROOT, "watch-later-harvest", "README.md"), encoding="utf-8").read()
    if "--check-session" not in readme:
        print("gate: README does not document --check-session")
        return 1
    print("gate: watch-later session marker probe OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
