#!/usr/bin/env python3
"""Check every "PUSHED" claim in the *.md under --root against the remote branch tip.

A claim line is:

    PUSHED | branch: <name> | date: YYYY-MM-DD

with optional leading blockquote/list markers (e.g. `> PUSHED | ...`, `- PUSHED | ...`).
Fields are pipe-separated `name: value` pairs.  Lines inside fenced code blocks
(``` or ~~~) are ignored.

For each claim the checker runs, in --root:

    git rev-parse --verify refs/heads/<branch>
    git ls-remote origin refs/heads/<branch>

and passes only when both resolve to the same sha.  It exits 1 naming the branch
when the branch is missing locally, missing on origin, or the local tip differs
from origin (unpushed commits); it exits 0 when every claim matches or there are
none.  `--selftest` builds five throwaway fixture repositories (bare origin +
clone each, no network) and prints `selftest: 5/5`.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

_GIT_CALLER_ENV = (
    'GIT_AUTHOR_NAME', 'GIT_AUTHOR_EMAIL', 'GIT_AUTHOR_DATE',
    'GIT_COMMITTER_NAME', 'GIT_COMMITTER_EMAIL', 'GIT_COMMITTER_DATE',
    'GIT_CONFIG_PARAMETERS', 'GIT_CONFIG_COUNT',
    'GIT_CONFIG_GLOBAL', 'GIT_CONFIG_SYSTEM',
    'GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE',
)


def clear_git_fixture_env():
    """Drop the caller's git identity and injected config so the fixture's own repo config decides.

    GIT_AUTHOR_*/GIT_COMMITTER_* and GIT_CONFIG_PARAMETERS/GIT_CONFIG_COUNT (GIT_CONFIG_KEY_*/
    GIT_CONFIG_VALUE_*) rank above the repository's user.* config, so a foreign harness could
    overwrite the fixture identity or abort its commit with commit.gpgsign=true.
    """
    for key in list(os.environ):
        if key in _GIT_CALLER_ENV or key.startswith('GIT_CONFIG_KEY_') or key.startswith('GIT_CONFIG_VALUE_'):
            os.environ.pop(key, None)


FENCE_RE = re.compile(r'^\s*(`{3,}|~{3,})')
CLAIM_RE = re.compile(r'^(?:[>\-*+]\s*)*PUSHED\s*\|\s*(.+?)\s*$')
DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')


def run_git(args, cwd):
    proc = subprocess.run(['git'] + args, cwd=cwd, capture_output=True, text=True)
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def parse_claim(line):
    """Return dict of fields for a claim line, or None."""
    m = CLAIM_RE.match(line.rstrip('\r\n'))
    if not m:
        return None
    fields = {}
    for part in m.group(1).split('|'):
        if ':' not in part:
            continue
        name, value = part.split(':', 1)
        fields[name.strip().lower()] = value.strip()
    branch = fields.get('branch', '')
    date = fields.get('date', '')
    if not branch or not DATE_RE.match(date):
        return None
    return {'branch': branch, 'date': date}


def find_claims(root):
    """Yield (relpath, lineno, branch, date) for every claim outside fenced code blocks."""
    for base, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in ('.git', 'node_modules', '.venv'))
        for fname in sorted(files):
            if not fname.lower().endswith('.md'):
                continue
            path = os.path.join(base, fname)
            rel = os.path.relpath(path, root)
            try:
                with open(path, encoding='utf-8') as fh:
                    lines = fh.readlines()
            except (UnicodeDecodeError, OSError):
                continue
            fence = None
            for lineno, line in enumerate(lines, 1):
                fm = FENCE_RE.match(line)
                if fm:
                    marker = fm.group(1)
                    if fence is None:
                        fence = marker
                    elif marker[0] == fence[0] and len(marker) >= len(fence):
                        fence = None
                    continue
                if fence is not None:
                    continue
                claim = parse_claim(line)
                if claim:
                    yield rel, lineno, claim['branch'], claim['date']


def check_claim(root, branch, remote='origin'):
    """Return (ok, message)."""
    rc, out, err = run_git(['rev-parse', '--verify', 'refs/heads/' + branch], root)
    if rc != 0 or not out:
        return False, 'FAIL branch %s: local refs/heads/%s does not resolve in %s' % (
            branch, branch, root)
    local = out
    rc, out, err = run_git(['ls-remote', remote, 'refs/heads/' + branch], root)
    if rc != 0:
        return False, 'FAIL branch %s: %s ls-remote failed: %s' % (
            branch, remote, err or out)
    parts = out.split()
    remote_sha = parts[0] if parts else ''
    if not remote_sha:
        return False, 'FAIL branch %s is not on %s (local %s, %s has no refs/heads/%s)' % (
            branch, remote, local[:12], remote, branch)
    if remote_sha != local:
        return False, ('FAIL branch %s has unpushed commits: local %s, %s %s'
                       % (branch, local[:12], remote, remote_sha[:12]))
    return True, 'OK branch %s is on %s at %s' % (branch, remote, local[:12])


def run_checker(root, remote='origin'):
    root = os.path.abspath(root)
    claims = list(find_claims(root))
    if not claims:
        print('OK no PUSHED claims under %s' % root)
        return 0
    failures = 0
    cache = {}
    for rel, lineno, branch, date in claims:
        if branch not in cache:
            cache[branch] = check_claim(root, branch, remote)
        ok, msg = cache[branch]
        if not ok:
            failures += 1
        print('%s (%s:%d date %s)' % (msg, rel, lineno, date))
    return 1 if failures else 0


def git(args, cwd, check=True):
    proc = subprocess.run(['git'] + args, cwd=cwd, capture_output=True, text=True)
    if check and proc.returncode != 0:
        raise RuntimeError('git %s failed: %s' % (' '.join(args), proc.stderr.strip()))
    return proc.stdout.strip()


def make_fixture(work, name, branch='main'):
    origin = os.path.join(work, name + '-origin.git')
    repo = os.path.join(work, name)
    git(['init', '--bare', '-q', origin], work)
    git(['init', '-q', repo], work)
    git(['checkout', '-q', '-b', branch], repo)
    git(['config', 'user.email', 'selftest@example.invalid'], repo)
    git(['config', 'user.name', 'selftest'], repo)
    git(['config', 'commit.gpgsign', 'false'], repo)
    with open(os.path.join(repo, 'a.txt'), 'w', encoding='utf-8') as fh:
        fh.write('one\n')
    git(['add', 'a.txt'], repo)
    git(['commit', '-q', '-m', 'one'], repo)
    git(['remote', 'add', 'origin', origin], repo)
    git(['push', '-q', '-u', 'origin', branch], repo)
    return repo


def unpushed_commit(repo, filename, text):
    with open(os.path.join(repo, filename), 'w', encoding='utf-8') as fh:
        fh.write(text)
    git(['add', filename], repo)
    git(['commit', '-q', '-m', 'unpushed ' + filename], repo)


def write_note(repo, body):
    docs = os.path.join(repo, 'docs')
    os.makedirs(docs, exist_ok=True)
    with open(os.path.join(docs, 'note.md'), 'w', encoding='utf-8') as fh:
        fh.write(body)


def run_fixture_checker(repo):
    proc = subprocess.run([sys.executable, os.path.abspath(__file__), '--root', repo],
                          capture_output=True, text=True)
    return proc.returncode, (proc.stdout + proc.stderr).strip()


def selftest():
    clear_git_fixture_env()
    work = tempfile.mkdtemp(prefix='check-pushed-claims-selftest-')
    passed = 0

    def case(name, repo, want_code, want_substr):
        nonlocal passed
        code, out = run_fixture_checker(repo)
        good = code == want_code and (not want_substr or want_substr in out)
        if good:
            passed += 1
        print('%s  %s  (exit %d: %s)' % ('PASS' if good else 'FAIL', name, code,
                                         out.replace('\n', ' | ')))

    try:
        # 1. local == remote with a claim passes.
        repo = make_fixture(work, 'matching')
        write_note(repo, 'PUSHED | branch: main | date: 2026-12-30\n')
        case('local==remote with a claim passes', repo, 0, 'OK branch main')

        # 2. local ahead of remote with a claim exits 1 naming the branch.
        repo = make_fixture(work, 'ahead')
        unpushed_commit(repo, 'b.txt', 'two\n')
        write_note(repo, '> - PUSHED | branch: main | date: 2026-12-30\n')
        case('local ahead of remote exits 1 naming the branch', repo, 1, 'branch main')

        # 3. no claim exits 0.
        repo = make_fixture(work, 'noclaim')
        write_note(repo, '# handoff\n\nAll code pushed, no claim marker here.\n')
        case('no claim exits 0', repo, 0, 'no PUSHED claims')

        # 4. a claim inside a fenced code block is ignored even when local is ahead.
        repo = make_fixture(work, 'fenced')
        unpushed_commit(repo, 'b.txt', 'two\n')
        write_note(repo, 'Example:\n\n```\nPUSHED | branch: main | date: 2026-12-30\n```\n')
        case('claim inside a fenced code block is ignored', repo, 0, 'no PUSHED claims')

        # 5. a claim for a branch absent on the remote exits 1.
        repo = make_fixture(work, 'absent')
        git(['checkout', '-q', '-b', 'feature'], repo)
        with open(os.path.join(repo, 'f.txt'), 'w', encoding='utf-8') as fh:
            fh.write('feature\n')
        git(['add', 'f.txt'], repo)
        git(['commit', '-q', '-m', 'feature'], repo)
        write_note(repo, 'PUSHED | branch: feature | date: 2026-12-30\n')
        case('claim for a branch absent on the remote exits 1', repo, 1, 'branch feature')
    finally:
        shutil.rmtree(work, ignore_errors=True)

    print('selftest: %d/5' % passed)
    return 0 if passed == 5 else 1


def main():
    ap = argparse.ArgumentParser(description='Check PUSHED claims against the remote branch tip.')
    ap.add_argument('--root', default='.', help='repository root to scan and query')
    ap.add_argument('--remote', default='origin')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
    sys.exit(run_checker(a.root, a.remote))


if __name__ == '__main__':
    main()
