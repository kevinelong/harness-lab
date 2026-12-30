#!/usr/bin/env python3
"""Gate for the-notes-index-stays-fresh-when-a-note-lands.

Red at base (measured 2026-12-29 19:52):
  notes/INDEX.md omits four notes written by today's landed rounds
  (2026-12-29-harness-compare-records-a-timed-out-session-as-a-timeout-worker.txt,
  protocol-check-refuses-an-absent-arm-worker.txt,
  the-protocol-gates-use-a-complete-fixture-worker.txt,
  the-spec-baseline-accounts-for-its-findings-worker.txt), so
  `powershell -NoProfile -File tools/protocol-check.ps1 -Repo .` exits 1 on the trunk:
  `FAIL notes/INDEX.md is stale - run tools/notes-index.ps1 (4 missing)`.
  `tools/check-docs.py` has no notes-index arm, so a row that adds a worker note without
  regenerating the index lands green and leaves the protocol gate red.

The contract read here is the row's contract:
  notes/INDEX.md lists every file under notes/ (README.md and INDEX.md excepted);
  tools/protocol-check.ps1 -Repo <root> exits 0;
  tools/check-docs.py --root <tmp> exits non-zero, naming the missing note file and
    INDEX, when a note exists that notes/INDEX.md does not list, and exits 0 once the
    index lists it;
  tools/check-docs.py --root . exits 0.
"""
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "tools", "check-docs.py")
PROTO = os.path.join(ROOT, "tools", "protocol-check.ps1")

problems = []

# 1. every note is in notes/INDEX.md
notes_dir = os.path.join(ROOT, "notes")
index_path = os.path.join(notes_dir, "INDEX.md")
note_names = []
if os.path.isdir(notes_dir):
    note_names = sorted(
        n for n in os.listdir(notes_dir)
        if os.path.isfile(os.path.join(notes_dir, n)) and n not in ("README.md", "INDEX.md"))
if not os.path.isfile(index_path):
    problems.append("notes/INDEX.md is missing")
else:
    index_text = open(index_path, encoding="utf-8", errors="replace").read()
    missing = [n for n in note_names if n not in index_text]
    if missing:
        problems.append("notes/INDEX.md lists %d of %d notes - missing: %s"
                        % (len(note_names) - len(missing), len(note_names), ", ".join(missing[:8])))
    elif len(note_names) < 20:
        problems.append("notes/ has only %d note files - the scan is not reading this repository"
                        % len(note_names))

# 2. protocol-check passes on this repository
p = subprocess.run(["powershell", "-NoProfile", "-File", PROTO, "-Repo", ROOT],
                   capture_output=True, text=True, timeout=300)
if p.returncode != 0:
    tail = ((p.stdout or "") + "\n" + (p.stderr or "")).strip().splitlines()[-4:]
    problems.append("protocol-check.ps1 -Repo . exited %d: %s" % (p.returncode, " | ".join(tail)))


def run_docs(root):
    return subprocess.run([sys.executable, DOCS, "--root", root],
                          capture_output=True, text=True, timeout=120)


# 3. check-docs fails on a stale index and passes once regenerated
tmp = tempfile.mkdtemp(prefix="gate-notes-index-")
try:
    nd = os.path.join(tmp, "notes")
    os.makedirs(nd)
    open(os.path.join(nd, "README.md"), "w", encoding="utf-8").write("# Notes\n")
    open(os.path.join(nd, "a.txt"), "w", encoding="utf-8").write("note a\n")
    open(os.path.join(nd, "b.txt"), "w", encoding="utf-8").write("note b\n")
    open(os.path.join(nd, "INDEX.md"), "w", encoding="utf-8").write(
        "# Notes index\n\n- a.txt\n")
    r = run_docs(tmp)
    stale_out = (r.stdout or "") + "\n" + (r.stderr or "")
    if r.returncode == 0:
        problems.append("check-docs.py exited 0 on a notes/INDEX.md that omits b.txt - "
                        "the index arm is not enforced")
    elif "b.txt" not in stale_out or "INDEX" not in stale_out.upper():
        problems.append("check-docs.py failed on the stale index but did not name b.txt and INDEX: %s"
                        % stale_out.strip()[-300:])
    open(os.path.join(nd, "INDEX.md"), "w", encoding="utf-8").write(
        "# Notes index\n\n- a.txt\n- b.txt\n")
    r2 = run_docs(tmp)
    if r2.returncode != 0:
        problems.append("check-docs.py exited %d on a fresh notes/INDEX.md: %s"
                        % (r2.returncode, ((r2.stdout or "") + (r2.stderr or "")).strip()[-300:]))
finally:
    shutil.rmtree(tmp, ignore_errors=True)

# 4. check-docs passes on this repository
r3 = run_docs(ROOT)
if r3.returncode != 0:
    problems.append("check-docs.py --root . exited %d: %s"
                    % (r3.returncode, ((r3.stdout or "") + (r3.stderr or "")).strip()[-300:]))

if problems:
    for pr in problems:
        print("gate: FAIL - " + pr)
    sys.exit(1)
print("gate: OK - notes/INDEX.md lists every note, protocol-check passes, "
      "and check-docs fails a stale index")
sys.exit(0)
