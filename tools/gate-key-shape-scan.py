#!/usr/bin/env python3
"""Gate for key-shape-scan-over-notes-and-history.

Red at base (2026-12-29 11:35): tools/key-shape-scan.py and docs/evidence/key-shape-scan-2026-12-29.md
do not exist.

The gate drives the scanner against two throwaway git repositories (one with a planted fake key, one
clean) and reads the evidence note for the real scan's count and redaction rule.
"""
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(ROOT, "tools", "key-shape-scan.py")
EVID = os.path.join(ROOT, "docs", "evidence", "key-shape-scan-2026-12-29.md")


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)


def make_repo(work, name, content):
    repo = os.path.join(work, name)
    os.makedirs(repo)
    git(repo, "init", "-q")
    git(repo, "config", "user.email", "gate@example.invalid")
    git(repo, "config", "user.name", "gate")
    with open(os.path.join(repo, "note.txt"), "w", encoding="utf-8") as fh:
        fh.write(content)
    git(repo, "add", "note.txt")
    git(repo, "commit", "-qm", "fixture")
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

    check("tools/key-shape-scan.py exists", os.path.isfile(TOOL))
    if not os.path.isfile(TOOL):
        print("gate: %d check(s), %d failed" % (checks, failed))
        return 1

    work = tempfile.mkdtemp(prefix="gate-key-shape-")
    try:
        dirty = make_repo(work, "dirty", "token=sk-test-0123456789abcdef0123456789abcdef\n")
        p = subprocess.run([sys.executable, TOOL, "--root", dirty],
                           capture_output=True, text=True, timeout=120)
        out = (p.stdout or "") + (p.stderr or "")
        check("a planted key-shaped string is flagged (exit 1, file named)",
              p.returncode != 0 and "note.txt" in out,
              "exit=%s out=%r" % (p.returncode, out[:300]))

        clean = make_repo(work, "clean", "ordinary prose with no credential shapes\n")
        p = subprocess.run([sys.executable, TOOL, "--root", clean],
                           capture_output=True, text=True, timeout=120)
        out = (p.stdout or "") + (p.stderr or "")
        check("a clean fixture exits 0 and reports matches=0",
              p.returncode == 0 and "matches=0" in out.replace(" ", ""),
              "exit=%s out=%r" % (p.returncode, out[:300]))
    finally:
        shutil.rmtree(work, ignore_errors=True)

    check("docs/evidence/key-shape-scan-2026-12-29.md exists", os.path.isfile(EVID))
    if os.path.isfile(EVID):
        text = open(EVID, encoding="utf-8").read()
        low = text.lower()
        check("evidence names key-shape-scan and a matches= count",
              "key-shape-scan" in low and "matches=" in low.replace(" ", ""), "")
        check("evidence records that hits are redacted to prefix and length",
              "prefix" in low and "length" in low, "")
        check("evidence names notes and git history as scanned",
              "notes" in low and ("history" in low or "git log" in low or "commit" in low), "")

    p = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check-docs.py"), "--root", ROOT],
                       capture_output=True, text=True, timeout=180)
    check("check-docs.py --root . exits 0", p.returncode == 0,
          (p.stdout or p.stderr or "")[:300])

    print("gate: %d check(s), %d failed" % (checks, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
