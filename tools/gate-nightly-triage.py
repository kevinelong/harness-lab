#!/usr/bin/env python3
"""Base-failing gate: a failed nightly sweep is turned into one deduplicated triage record.

Runs `python tools/manager.py --nightly-triage <fixture.log>` on a synthetic two-day nightly log and
requires JSON carrying repo, gate, first_failure, last_failure, revision, evidence_path and dedupe_key.
Re-running on the same fixture yields the same dedupe_key; a changed revision yields a different key.
"""
import json
import pathlib
import subprocess
import sys
import tempfile

root = pathlib.Path(__file__).resolve().parent.parent
manager = root / "tools" / "manager.py"
if not manager.exists():
    print("gate: tools/manager.py missing")
    sys.exit(1)

log = """2026-12-17T02:30:01 iimage: sweep FAIL in 1405.8s exit 1 revision=abc123
    FAIL  gate-bump-subject             1s  exit 1
    evidence: logs/nightly-20261217-iimage.txt
2026-12-18T02:30:01 iimage: sweep FAIL in 1405.8s exit 1 revision=abc123
    FAIL  gate-bump-subject             1s  exit 1
    evidence: logs/nightly-20261218-iimage.txt
"""
log2 = log.replace("revision=abc123", "revision=def456")

with tempfile.TemporaryDirectory() as td:
    p1 = pathlib.Path(td) / "nightly1.log"
    p2 = pathlib.Path(td) / "nightly2.log"
    p1.write_text(log, encoding="utf-8")
    p2.write_text(log2, encoding="utf-8")

    def run(path):
        r = subprocess.run([sys.executable, str(manager), "--nightly-triage", str(path)],
                           capture_output=True, text=True)
        if r.returncode != 0:
            print("gate: --nightly-triage exited", r.returncode, (r.stderr or r.stdout).strip()[:200])
            sys.exit(1)
        try:
            data = json.loads(r.stdout)
        except Exception as exc:
            print("gate: --nightly-triage did not print JSON:", exc)
            sys.exit(1)
        if isinstance(data, list):
            if not data:
                print("gate: --nightly-triage returned no records")
                sys.exit(1)
            data = data[0]
        return data

    a = run(p1)
    b = run(p1)
    c = run(p2)
    need = ["repo", "gate", "first_failure", "last_failure", "revision", "evidence_path", "dedupe_key"]
    for k in need:
        if k not in a:
            print(f"gate: triage record missing {k}")
            sys.exit(1)
    if a["dedupe_key"] != b["dedupe_key"]:
        print("gate: identical logs produced different dedupe_key")
        sys.exit(1)
    if a["dedupe_key"] != c["dedupe_key"]:
        print("gate: a changed revision did not change dedupe_key")
        sys.exit(1)
    if a["first_failure"] > a["last_failure"]:
        print("gate: first_failure is after last_failure")
        sys.exit(1)
print("nightly triage gate: passed")
