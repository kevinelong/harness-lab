#!/usr/bin/env python3
"""Gate for row-id-path-length-guard.

Red at base (2026-12-29 11:35): tools/check-row-id-path.py and docs/evidence/row-id-path-2026-12-29.md
do not exist.

Measured 2026-12-29 11:16-11:31: a 92-char row id made plan-loop's preflight worktree path
(%LOCALAPPDATA%\\plan-loop\\preflight\\plan-preflight-<id>-<8hex>\\docs\\rows\\<id>.json = 273 chars)
exceed Windows' 260-char limit, so `git worktree add` failed with "Filename too long" and preflight
answered unclassified. The id was shortened to 38 chars (path 165) and preflight then answered released.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(ROOT, "tools", "check-row-id-path.py")
EVID = os.path.join(ROOT, "docs", "evidence", "row-id-path-2026-12-29.md")
LONG_ID = "the-independent-check-finding-of-arxiv-2612-44815-is-read-back-against-our-completion-claims"
SHORT_ID = "arxiv-2612-44815-second-check-readback"


def expected_length(n):
    la = os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), "AppData", "Local")
    wid = "x" * n
    p = os.path.join(la, "plan-loop", "preflight",
                     "plan-preflight-%s-%s" % (wid, "0" * 8),
                     "docs", "rows", wid + ".json")
    return len(p)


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

    long_len = expected_length(len(LONG_ID))
    print("info  len(%s)=%d -> preflight docs/rows path %d chars" % ("long id", len(LONG_ID), long_len))
    check("the 92-char id's path exceeds 259 chars on this host", long_len > 259, "len=%d" % long_len)

    check("tools/check-row-id-path.py exists", os.path.isfile(TOOL))
    if not os.path.isfile(TOOL):
        print("gate: %d check(s), %d failed" % (checks, failed))
        return 1

    p = subprocess.run([sys.executable, TOOL, "--id", LONG_ID],
                       capture_output=True, text=True, timeout=120)
    out = (p.stdout or "") + (p.stderr or "")
    check("a 92-char id is refused (exit 1) with the path length printed",
          p.returncode != 0 and str(long_len) in out,
          "exit=%s expected_len=%d out=%r" % (p.returncode, long_len, out[:300]))

    p = subprocess.run([sys.executable, TOOL, "--id", SHORT_ID],
                       capture_output=True, text=True, timeout=120)
    out = (p.stdout or "") + (p.stderr or "")
    check("a 38-char id is accepted (exit 0)",
          p.returncode == 0, "exit=%s out=%r" % (p.returncode, out[:300]))

    check("docs/evidence/row-id-path-2026-12-29.md exists", os.path.isfile(EVID))
    if os.path.isfile(EVID):
        text = open(EVID, encoding="utf-8").read()
        low = text.lower()
        check("evidence records the measured id length and path length",
              "92" in text and str(long_len) in text,
              "need 92 and %d" % long_len)
        check("evidence names preflight and the 260-char limit",
              "preflight" in low and ("260" in text or "259" in text), "")
        check("evidence records the unclassified verdict and the 38-char rename",
              "unclassified" in low and ("38" in text), "")

    p = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check-docs.py"), "--root", ROOT],
                       capture_output=True, text=True, timeout=180)
    check("check-docs.py --root . exits 0", p.returncode == 0,
          (p.stdout or p.stderr or "")[:300])

    print("gate: %d check(s), %d failed" % (checks, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
