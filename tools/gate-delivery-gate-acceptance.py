#!/usr/bin/env python3
"""Gate for a-delivery-gate-for-a-changed-acceptance (2027-01-02).

The row: a task's acceptance is edited while its session is in flight; the plan driver's delivery
gate must re-check the delivered commit against the changed acceptance or refuse by name (Midcourse
Sentinel, arXiv 2612.50768: a correct inbox masked a wrong plan in 25 of 46 valid plans; with
Qwen2.5 a final delivery gate scored 74 of 120 where early withdrawal scored 18 of 120).

The gate:
  1. requires tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1 and its README,
     and docs/evidence/a-delivery-gate-for-a-changed-acceptance.md;
  2. runs the fixture in its observed mode against the fleet's runner (devloop.json -> runner, a
     real -Resume round on a throwaway repository) and requires exit 0, parsing its measured
     key: value lines: the driver exit 0, the delivered commit landed and was recorded done, neither
     acceptance gate was executed, the delivered commit passes the BEFORE acceptance and fails the
     AFTER acceptance, the row kept the edited acceptance, and the delivery re-check control
     refuses the change naming both hashes;
  3. requires the evidence to record the Midcourse Sentinel numbers (25 of 46, 18 of 120, 74 of
     120, Qwen2.5, arXiv 2612.50768), the exact runner command (run-plan.ps1 ... -Resume), the
     before/after acceptance hashes measured by the fixture (and that they differ), the verdict
     ("does not re-check" ... "does not refuse by name"), and a follow-up row filed for the runner
     seat - a docs/rows/<id>.json file (origin worker, status pending, non-empty acceptance naming
     the fixture and its -Expect refused arm) that is not this row;
  4. runs python tools/check-docs.py --root . and requires exit 0.

Exit 0 only when every check holds; each failure prints FAIL naming what is missing.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "docs", "evidence",
                  "a-delivery-gate-for-a-changed-acceptance.md")
FIX_DIR = os.path.join(ROOT, "tools", "fixtures", "changed-acceptance")
FIXTURE = os.path.join(FIX_DIR, "Test-ChangedAcceptanceDelivery.ps1")
FIXTURE_README = os.path.join(FIX_DIR, "README.md")
ROW_ID = "a-delivery-gate-for-a-changed-acceptance"
HEX64 = re.compile(r"^[0-9a-f]{64}$")

fails = []


def check(cond, msg):
    print(("PASS  " if cond else "FAIL  ") + msg)
    if not cond:
        fails.append(msg)
    return cond


def parse_fixture_output(text):
    out = {}
    for line in text.splitlines():
        if ":" in line and not line.lstrip().startswith(("ok:", "CHECK FAILED:")):
            k, _, v = line.partition(":")
            k = k.strip()
            if k and " " not in k and k not in out:
                out[k] = v.strip()
    return out


def main():
    check(os.path.isfile(EV) and os.path.getsize(EV) > 0,
          "docs/evidence/%s.md exists and is non-empty" % ROW_ID)
    check(os.path.isfile(FIXTURE),
          "tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1 exists")
    check(os.path.isfile(FIXTURE_README),
          "tools/fixtures/changed-acceptance/README.md exists")
    if fails:
        print("gate-delivery-gate-acceptance: FAIL")
        return 1

    evidence = open(EV, encoding="utf-8").read()
    ev_low = evidence.lower()

    # 2. run the fixture (observed mode) against the fleet's runner
    try:
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", FIXTURE],
            cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            timeout=420)
    except FileNotFoundError:
        check(False, "powershell could not be run (not on PATH)")
        print("gate-delivery-gate-acceptance: FAIL")
        return 1
    except subprocess.TimeoutExpired:
        check(False, "the fixture exceeded 420 s")
        print("gate-delivery-gate-acceptance: FAIL")
        return 1
    out = parse_fixture_output(proc.stdout)
    if not check(proc.returncode == 0,
                 "the fixture (observed mode) exited 0 (exit %d)" % proc.returncode):
        for line in proc.stdout.splitlines():
            if line.startswith(("FAIL", "CHECK FAILED", "gate", "fixture", "runner")):
                print("      " + line)
        print("gate-delivery-gate-acceptance: FAIL")
        return 1

    check(out.get("expect") == "observed", "fixture ran in observed mode")
    check(out.get("driver-exit") == "0", "the driver exited 0 on the changed-acceptance round")
    check(out.get("delivered-impl-on-master") == "work",
          "the delivered commit landed on master")
    check(out.get("master-row-status-after-round") == "done",
          "the driver recorded the row done")
    check(out.get("driver-ran-gate-v1") == "no" and out.get("driver-ran-gate-v2") == "no",
          "the driver executed neither acceptance command at delivery")
    check(out.get("before-acceptance-exit-on-delivered-commit") == "0",
          "the delivered commit passes the BEFORE acceptance")
    check(out.get("after-acceptance-exit-on-delivered-commit") == "1",
          "the delivered commit fails the AFTER acceptance")
    recheck = out.get("delivery-recheck", "")
    check(recheck.startswith("refused: acceptance changed while the session was in flight"),
          "the delivery re-check control refuses the changed acceptance")
    h_before = out.get("acceptance-before-sha256", "")
    h_after = out.get("acceptance-after-sha256", "")
    h_row = out.get("row-file-before-sha256", "")
    check(bool(HEX64.match(h_before)) and bool(HEX64.match(h_after)) and h_before != h_after,
          "the fixture recorded two distinct acceptance SHA-256 hashes")
    check(out.get("master-row-acceptance-after-round") == out.get("acceptance-after"),
          "master holds the edited (AFTER) acceptance after the round")
    print("gate-delivery-gate-acceptance: fixture observed round ok (exit %d, hashes %s -> %s)"
          % (proc.returncode, h_before[:12], h_after[:12]))

    # 3. evidence content
    need_tokens = [
        ("2612.50768", "arXiv id 2612.50768"),
        ("midcourse", "Midcourse Sentinel"),
        ("25 of 46", "25 of 46 valid plans with a correct inbox and a wrong plan"),
        ("18 of 120", "18 of 120 early checks (Qwen2.5)"),
        ("74 of 120", "74 of 120 with a final delivery gate (Qwen2.5)"),
        ("qwen2.5", "Qwen2.5"),
        ("does not re-check", "the verdict: does not re-check the delivered commit"),
        ("does not refuse by name", "the verdict: does not refuse by name"),
    ]
    missing = [label for tok, label in need_tokens if tok not in ev_low]
    check(not missing, "evidence records the Midcourse Sentinel numbers and verdict"
          + ("" if not missing else " - missing: " + ", ".join(missing)))

    check(h_before in ev_low and h_after in ev_low and h_row in ev_low,
          "evidence records the before/after acceptance hashes and the row-file-before hash")
    check(("-Resume" in evidence) and ("-resume" in ev_low),
          "evidence records the -Resume path")
    cmd_lines = [ln for ln in evidence.splitlines()
                 if "powershell" in ln.lower() and "run-plan.ps1" in ln.lower()
                 and "-resume" in ln.lower() and "-repo" in ln.lower()]
    check(bool(cmd_lines), "evidence records the exact runner command line (run-plan.ps1 ... -Resume)")
    if cmd_lines:
        cmd = cmd_lines[0]
        check("C:\\Users\\kevin\\plan-loop\\scripts\\run-plan.ps1" in cmd,
              "the recorded runner command names C:\\Users\\kevin\\plan-loop\\scripts\\run-plan.ps1")

    # follow-up row filed for the runner seat
    row_refs = sorted(set(re.findall(r"docs/rows/([a-z0-9][a-z0-9-]*?)\.json", evidence)))
    candidates = [r for r in row_refs if r != ROW_ID]
    check(bool(candidates), "evidence names a follow-up row under docs/rows/")
    follow = None
    for rid in candidates:
        path = os.path.join(ROOT, "docs", "rows", rid + ".json")
        if not os.path.isfile(path):
            continue
        try:
            row = json.load(open(path, encoding="utf-8"))
        except ValueError as e:
            check(False, "docs/rows/%s.json parses as JSON (%s)" % (rid, e))
            continue
        acc = row.get("acceptance") or ""
        if (rid == row.get("id") and row.get("origin") == "worker"
                and row.get("status") == "pending" and acc
                and "Test-ChangedAcceptanceDelivery" in acc and "-Expect refused" in acc
                and row.get("files")):
            follow = rid
            break
    check(follow is not None,
          "the follow-up row is a pending worker row whose acceptance runs the fixture with -Expect refused")
    if follow:
        row = json.load(open(os.path.join(ROOT, "docs", "rows", follow + ".json"), encoding="utf-8"))
        print("gate-delivery-gate-acceptance: follow-up row %s (origin %s, status %s) ok"
              % (follow, row.get("origin"), row.get("status")))

    # 4. check-docs
    docs = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check-docs.py"),
                           "--root", ROOT],
                          cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if check(docs.returncode == 0, "python tools/check-docs.py --root . exits 0"):
        print("gate-delivery-gate-acceptance: check-docs ok")
    else:
        for line in docs.stdout.splitlines():
            if "FAIL" in line or "error" in line.lower():
                print("      " + line.strip())

    if fails:
        print("gate-delivery-gate-acceptance: FAIL - %d check(s) failed" % len(fails))
        return 1
    print("gate-delivery-gate-acceptance: OK - changed-acceptance fixture, evidence and follow-up row recorded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
