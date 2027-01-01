#!/usr/bin/env python3
"""Gate for a-pushed-claim-is-checked-against-the-remote.

Red at base (measured 2026-12-30 01:36):
  tools/check-pushed-claims.py does not exist, so --selftest exits 2 and the fixture
  runs below cannot start; docs/evidence/pushed-claim-checker.md does not exist.
  (HARNESS-NEWS-2026-12-29 shortlist #4 and section 7: arXiv 2612.43023 sampled 50
  incidents and found agent journals/retrospectives contradicted by system logs in 8,
  including an "all code pushed" handoff with 2 of 3 repos unpushed; our notes/ state
  notes, manager memos and TIMEOUT lines are agent-written records, and no checker
  verifies a pushed claim against the remote branch.)

The contract read here is the row's contract:
  tools/check-pushed-claims.py [--root <dir>] [--selftest]
      scans every *.md under --root for lines of the form
        PUSHED | branch: <name> | date: YYYY-MM-DD
      (optional blockquote/list markers; fields pipe-separated name: value; lines inside
      fenced code blocks are ignored), compares
        git rev-parse refs/heads/<branch>   with   git ls-remote origin refs/heads/<branch>
      and exits 1 naming the branch and the two shas when they differ or the branch is
      absent on either side; exits 0 when every claim matches and when there are none.
      --selftest runs five fixture repositories and prints 'selftest: 5/5'.
  docs/evidence/pushed-claim-checker.md
      records the base measurement, the claim convention and the fixture outcomes.
"""
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKER = os.path.join(ROOT, "tools", "check-pushed-claims.py")
EV = os.path.join(ROOT, "docs", "evidence", "pushed-claim-checker.md")
DOCS = os.path.join(ROOT, "tools", "check-docs.py")

_GIT_CALLER_ENV = (
    "GIT_AUTHOR_NAME", "GIT_AUTHOR_EMAIL", "GIT_AUTHOR_DATE",
    "GIT_COMMITTER_NAME", "GIT_COMMITTER_EMAIL", "GIT_COMMITTER_DATE",
    "GIT_CONFIG_PARAMETERS", "GIT_CONFIG_COUNT",
    "GIT_CONFIG_GLOBAL", "GIT_CONFIG_SYSTEM",
    "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
)


def clear_git_fixture_env():
    """Drop the caller's git identity and injected config so the fixture's own repo config decides.

    GIT_AUTHOR_*/GIT_COMMITTER_* and GIT_CONFIG_PARAMETERS/GIT_CONFIG_COUNT (GIT_CONFIG_KEY_*/
    GIT_CONFIG_VALUE_*) rank above the repository's user.* config, so a foreign harness could
    overwrite the fixture identity or abort its commit with commit.gpgsign=true.
    """
    for key in list(os.environ):
        if key in _GIT_CALLER_ENV or key.startswith("GIT_CONFIG_KEY_") or key.startswith("GIT_CONFIG_VALUE_"):
            os.environ.pop(key, None)


clear_git_fixture_env()

problems = []


def git(cwd, *args):
    return subprocess.run(["git", "-C", cwd] + list(args), capture_output=True, text=True,
                          timeout=60)


if not os.path.isfile(CHECKER):
    problems.append("tools/check-pushed-claims.py is missing")
else:
    p = subprocess.run([sys.executable, CHECKER, "--selftest"], cwd=ROOT,
                       capture_output=True, text=True, timeout=300)
    out = (p.stdout or "") + "\n" + (p.stderr or "")
    if p.returncode != 0:
        problems.append("check-pushed-claims.py --selftest exited %d: %s"
                        % (p.returncode, out.strip()[-400:]))
    if "selftest: 5/5" not in out:
        problems.append("--selftest output does not print 'selftest: 5/5'")

    tmp = tempfile.mkdtemp(prefix="gate-pushed-claims-")
    try:
        origin = os.path.join(tmp, "origin.git")
        local = os.path.join(tmp, "local")
        subprocess.run(["git", "init", "--bare", origin], capture_output=True, text=True,
                       timeout=60)
        subprocess.run(["git", "init", "-b", "main", local], capture_output=True, text=True,
                       timeout=60)
        git(local, "config", "user.email", "gate@example.invalid")
        git(local, "config", "user.name", "gate")
        git(local, "config", "commit.gpgsign", "false")
        git(local, "remote", "add", "origin", origin)
        with open(os.path.join(local, "a.txt"), "w") as fh:
            fh.write("one\n")
        git(local, "add", "a.txt")
        git(local, "commit", "-m", "one")
        git(local, "push", "-u", "origin", "main")
        with open(os.path.join(local, "NOTES.md"), "w") as fh:
            fh.write("# notes\n\nPUSHED | branch: main | date: 2026-12-30\n")
        git(local, "add", "NOTES.md")
        git(local, "commit", "-m", "note")
        git(local, "push", "origin", "main")
        r = subprocess.run([sys.executable, CHECKER, "--root", local], capture_output=True,
                           text=True, timeout=120)
        if r.returncode != 0:
            problems.append("fixture: pushed clone with a matching claim exited %d: %s"
                            % (r.returncode,
                               ((r.stdout or "") + (r.stderr or "")).strip()[-300:]))
        with open(os.path.join(local, "a.txt"), "w") as fh:
            fh.write("two\n")
        git(local, "commit", "-am", "two")
        r2 = subprocess.run([sys.executable, CHECKER, "--root", local], capture_output=True,
                            text=True, timeout=120)
        out2 = (r2.stdout or "") + "\n" + (r2.stderr or "")
        if r2.returncode == 0:
            problems.append("fixture: an unpushed local commit with a matching claim exited 0")
        elif "main" not in out2:
            problems.append("fixture: the failure does not name the branch 'main': %s"
                            % out2.strip()[-200:])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if not os.path.isfile(EV):
    problems.append("docs/evidence/pushed-claim-checker.md is missing")
else:
    low = open(EV, encoding="utf-8").read().lower()
    for token in ("ls-remote", "selftest: 5/5", "unpushed"):
        if token not in low:
            problems.append("evidence does not record %r" % token)

q = subprocess.run([sys.executable, DOCS, "--root", ROOT], capture_output=True, text=True,
                   timeout=180)
if q.returncode != 0:
    problems.append("check-docs.py --root . exited %d: %s"
                    % (q.returncode, ((q.stdout or "") + (q.stderr or "")).strip()[-300:]))

if problems:
    for pr in problems:
        print("gate: FAIL - " + pr)
    sys.exit(1)
print("gate: OK - a pushed claim is checked against the remote branch tip")
sys.exit(0)
