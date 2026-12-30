#!/usr/bin/env python3
"""Gate for protocol-check-refuses-an-absent-arm.

Measured red at base 2026-12-29 18:34: tools/protocol-check.ps1 -Repo <temp dir with only an
empty tools\\ folder> -Json printed {"ok":true,"checks":3,"failures":[]} and exited 0 - three
arms Pass when the thing they check is absent ("no notes/ directory in this repo", "no spec
checker in this repo", "no dashboard in this repo"), so a wrong -Repo path reads as a clean repo.

After the fix the same empty repo must Fail, naming notes/, check-skills-spec.py and
dashboard.html; and a minimal complete fixture must still pass, so the fix did not turn every
arm into a failure.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROTOCOL_CHECK = os.path.join(ROOT, "tools", "protocol-check.ps1")

PASS_ON_ABSENCE = (
    "no notes/ directory",
    "no spec checker in this repo",
    "no dashboard in this repo",
)

SPEC_STUB = '''#!/usr/bin/env python3
import json, os, sys
args = sys.argv[1:]
root = None
if "--root" in args:
    root = args[args.index("--root") + 1]
if root and os.path.isfile(os.path.join(root, "BAD")):
    sys.exit(1)
print(json.dumps({"checked": 1, "errors": [], "warnings": []}))
sys.exit(0)
'''


def run_protocol(repo):
    p = subprocess.run(["powershell", "-NoProfile", "-File", PROTOCOL_CHECK, "-Repo", repo, "-Json"],
                       capture_output=True, text=True, timeout=300)
    out = (p.stdout or "").strip()
    try:
        data = json.loads(out) if out else None
    except Exception:
        data = None
    return p.returncode, data, out + "\n" + (p.stderr or "")


def build_complete(base):
    repo = os.path.join(base, "complete")
    os.makedirs(os.path.join(repo, "notes"))
    os.makedirs(os.path.join(repo, "tools", "fixtures", "bad-skills"))
    with open(os.path.join(repo, "notes", "2026-01-01-fixture.md"), "w", encoding="utf-8") as fh:
        fh.write("# Fixture note\n\nbody\n")
    with open(os.path.join(repo, "notes", "INDEX.md"), "w", encoding="utf-8") as fh:
        fh.write("# Index\n\n- 2026-01-01-fixture.md\n")
    with open(os.path.join(repo, "tools", "check-skills-spec.py"), "w", encoding="utf-8") as fh:
        fh.write(SPEC_STUB)
    with open(os.path.join(repo, "tools", "fixtures", "bad-skills", "BAD"), "w", encoding="utf-8") as fh:
        fh.write("known-bad\n")
    with open(os.path.join(repo, "dashboard.html"), "w", encoding="utf-8") as fh:
        fh.write("<html><!-- Generated 2026-01-01 --></html>\n")
    return repo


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

    base = tempfile.mkdtemp(prefix="gate-protocol-absent-")
    try:
        # --- an empty repo: every arm must fail and name what is missing ---
        empty = os.path.join(base, "empty")
        os.makedirs(os.path.join(empty, "tools"))
        rc, data, raw = run_protocol(empty)
        check("empty repo -Json returns a JSON object", isinstance(data, dict), raw[:300])
        failures = (data or {}).get("failures") or []
        check("empty repo exits non-zero with ok false", rc != 0 and (data or {}).get("ok") is False,
              "rc=%s data=%s" % (rc, data))
        check("no Pass-on-absence arm remains",
              not any(any(m in f for m in PASS_ON_ABSENCE) for f in failures),
              "failures=%s" % (failures,))
        joined = " | ".join(failures)
        check("the absence of notes/ is reported as a failure naming notes",
              "notes" in joined, "failures=%s" % (failures,))
        check("the absence of tools/check-skills-spec.py is a failure naming it",
              "check-skills-spec.py" in joined, "failures=%s" % (failures,))
        check("the absence of dashboard.html is a failure naming it",
              "dashboard.html" in joined, "failures=%s" % (failures,))

        # --- a minimal complete repo: the same arms pass, so Fail is not blanket ---
        complete = build_complete(base)
        rc, data, raw = run_protocol(complete)
        check("complete fixture -Json returns a JSON object", isinstance(data, dict), raw[:300])
        failures = (data or {}).get("failures") or []
        check("complete fixture reports no failures and exits 0",
              rc == 0 and (data or {}).get("ok") is True and not failures,
              "rc=%s failures=%s out=%s" % (rc, failures, raw[:300]))
    finally:
        shutil.rmtree(base, ignore_errors=True)

    p = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check-docs.py"), "--root", ROOT],
                       capture_output=True, text=True, timeout=180)
    check("check-docs.py --root . exits 0", p.returncode == 0, (p.stdout or p.stderr or "")[:300])

    print("gate: %d check(s), %d failed" % (checks, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
