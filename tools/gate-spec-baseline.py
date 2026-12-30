#!/usr/bin/env python3
"""Gate for the-spec-baseline-accounts-for-its-findings.

Red at base (measured 2026-12-29 18:06): protocol-check.ps1 -Json reports
  FAIL spec check: 18 error(s) not in spec-baseline.txt (61 checked)
  note spec-baseline.txt has 2 entries that no longer reproduce
and the 18 are all in vendored, pinned third-party packs (16 anthropic-skills, 1 agent-skills,
1 superpowers) that this repository does not edit.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROTOCOL_CHECK = os.path.join(ROOT, "tools", "protocol-check.ps1")
SPEC = os.path.join(ROOT, "tools", "check-skills-spec.py")
BASELINE = os.path.join(ROOT, "tools", "spec-baseline.txt")
FIXTURE = os.path.join(ROOT, "tools", "fixtures", "bad-skills")


def baseline_entries():
    rows = []
    with open(BASELINE, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            rows.append(line)
    return rows


def main():
    checks = 0
    failed = 0

    def check(name, ok, detail=""):
        nonlocal checks, failed
        checks += 1
        if ok:
            print("PASS  %s" % name)
        else:
            failed += 1
            print("FAIL  %s  %s" % (name, detail))

    rows = baseline_entries()
    print("info  spec-baseline.txt: %d accepted entries" % len(rows))
    check("spec-baseline.txt has accepted entries", len(rows) > 0)

    bad_format = []
    for r in rows:
        if " | " not in r:
            bad_format.append(r[:80])
            continue
        err, reason = r.split(" | ", 1)
        if not err.strip() or len(reason.strip()) < 20 or not re.search(r"2026-\d\d-\d\d", reason):
            bad_format.append(r[:80])
    check("every baseline entry is '<error> | <dated reason>'", not bad_format,
          "%d malformed: %s" % (len(bad_format), bad_format[:3]))

    accepted = [r.split(" | ", 1)[0].strip() for r in rows if " | " in r]

    p = subprocess.run([sys.executable, SPEC, "--json"], capture_output=True, text=True, timeout=120)
    out = (p.stdout or "").strip()
    try:
        report = json.loads(out) if out else None
    except Exception:
        report = None
    check("check-skills-spec.py --json returns a report", isinstance(report, dict), out[:300])
    if isinstance(report, dict):
        errors = report.get("errors", [])
        print("info  check-skills-spec.py: %d error(s), %d checked" % (len(errors), report.get("checked", 0)))
        new = [e for e in errors if e not in accepted]
        stale = [a for a in accepted if a not in errors]
        check("every reported error appears in the baseline", not new, "%d new: %s" % (len(new), new[:3]))
        check("no baseline entry is stale", not stale, "%d stale: %s" % (len(stale), stale[:3]))

    p = subprocess.run(
        ["powershell", "-NoProfile", "-File", PROTOCOL_CHECK, "-Repo", ROOT, "-Json"],
        capture_output=True, text=True, timeout=300)
    try:
        pdata = json.loads((p.stdout or "").strip() or "null")
    except Exception:
        pdata = None
    check("protocol-check -Json returns a JSON object", isinstance(pdata, dict), ((p.stdout or "") + (p.stderr or ""))[:300])
    if isinstance(pdata, dict):
        spec_fail = [f for f in pdata.get("failures", []) if "not in spec-baseline.txt" in f]
        check("protocol-check reports no 'not in spec-baseline.txt' failure", not spec_fail, str(spec_fail))

    # the known-bad arm: the checker must still reject an unbaselined finding
    p = subprocess.run([sys.executable, SPEC, "--root", FIXTURE], capture_output=True, text=True, timeout=120)
    check("the known-bad fixture still makes check-skills-spec.py exit non-zero", p.returncode != 0,
          ((p.stdout or "") + (p.stderr or ""))[:300])
    check("no baseline entry is a wildcard or empty",
          all(a and "*" not in a and a.strip() != "" for a in accepted), "")

    p = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check-docs.py"), "--root", ROOT],
                       capture_output=True, text=True, timeout=180)
    check("check-docs.py --root . exits 0", p.returncode == 0, (p.stdout or p.stderr or "")[:300])

    print("gate: %d check(s), %d failed" % (checks, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
