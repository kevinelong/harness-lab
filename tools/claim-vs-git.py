#!/usr/bin/env python3
"""Check a "pushed" claim against git ls-remote instead of trusting the note that makes it.

Built 2026-12-29 from arXiv 2612.43023 ("How Far Can Agents' Journals and Retrospectives Be
Trusted?"): 8 of 50 sampled agent-recorded incidents were contradicted by system logs, and one
handoff said all code was pushed when 2 of 3 repositories had unpushed commits. Our notes/ files
and briefs are agent-written records, so a pushed/committed claim is checked here against the
remote refs git actually publishes.

Modes:
  --repo PATH [--branch NAME] [--commit SHA] [--remote origin]
      Verify one claim. Resolves the local branch head, asks the remote for the branch tip
      (git ls-remote --heads), and requires the two to agree - a branch missing on the remote,
      or a local head ahead of it (unpushed commits), fails. With --commit, the commit must be
      reachable from the branch as well. Exits 0 when the claim holds, 1 when it does not, and
      2 when the claim names no repository (refused rather than guessed).
  --active [--devloop PATH]
      Report, for every active project in devloop.json, its branch, local head, remote head and
      whether the local head is on the remote. Read-only; pushes nothing.
  --selftest
      Builds a throwaway bare origin and a clone in a temp directory and proves the three
      directions: a claim whose branch is not on origin fails, a pushed branch passes, and a
      claim naming no repo is refused. No network beyond ls-remote of the local bare repo.

Usage: python tools/claim-vs-git.py --repo C:/Users/kevin/harness-lab --branch master
       python tools/claim-vs-git.py --active
       python tools/claim-vs-git.py --selftest
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEVLOOP = os.path.join(ROOT, 'devloop.json')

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


def run_git(args, cwd=None):
    proc = subprocess.run(['git'] + args, cwd=cwd, capture_output=True, text=True)
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def git_out(args, cwd=None):
    rc, out, err = run_git(args, cwd=cwd)
    return out if rc == 0 else None


def local_head(repo, branch):
    return git_out(['-C', repo, 'rev-parse', '--verify', 'refs/heads/' + branch])


def remote_head(repo, remote, branch):
    rc, out, err = run_git(['-C', repo, 'ls-remote', '--heads', remote, 'refs/heads/' + branch])
    if rc != 0:
        return None, 'ls-remote failed: ' + (err or out)
    if not out:
        return '', ''
    parts = out.split()
    return (parts[0] if parts else ''), ''


def check_claim(repo, branch=None, commit=None, remote='origin'):
    """Return (ok, message, exit_code)."""
    if not repo or not str(repo).strip():
        return False, 'refused: a claim names no repository', 2
    repo = os.path.abspath(repo)
    if not os.path.isdir(repo):
        return False, 'refused: repository does not exist: ' + repo, 2
    rc, _, err = run_git(['-C', repo, 'rev-parse', '--git-dir'])
    if rc != 0:
        return False, 'refused: not a git repository: ' + repo, 2
    if not branch:
        branch = git_out(['-C', repo, 'symbolic-ref', '--short', 'HEAD']) or ''
    if not branch:
        return False, 'refused: no branch named and HEAD is detached in ' + repo, 2
    head = local_head(repo, branch)
    if not head:
        return False, 'FAIL branch %s has no local head in %s' % (branch, repo), 1
    rhead, rerr = remote_head(repo, remote, branch)
    if rhead is None:
        return False, 'FAIL branch %s in %s: %s' % (branch, repo, rerr), 1
    if not rhead:
        return False, 'FAIL branch %s is not on %s (%s)' % (branch, remote, repo), 1
    if rhead != head:
        return False, ('FAIL branch %s has unpushed commits in %s: local %s, %s %s'
                       % (branch, repo, head[:12], remote, rhead[:12])), 1
    if commit:
        full = git_out(['-C', repo, 'rev-parse', '--verify', commit + '^{commit}'])
        if not full:
            return False, 'FAIL commit %s does not resolve in %s' % (commit, repo), 1
        rc, _, _ = run_git(['-C', repo, 'merge-base', '--is-ancestor', full, branch])
        if rc != 0:
            return False, ('FAIL commit %s is not reachable from branch %s in %s'
                           % (commit, branch, repo)), 1
        return True, 'OK branch %s and commit %s are on %s (%s)' % (
            branch, commit, remote, repo), 0
    return True, 'OK branch %s is on %s at %s (%s)' % (branch, remote, head[:12], repo), 0


def active_projects(devloop_path):
    with open(devloop_path, encoding='utf-8') as fh:
        reg = json.load(fh)
    skip = [str(x).replace('\\', '/').rstrip('/').casefold()
            for x in (reg.get('noRounds') or []) if str(x).strip()]
    out = []
    for entry in reg.get('projects') or []:
        path = (entry.get('path') or '').strip()
        if not path:
            continue
        c = path.replace('\\', '/').rstrip('/').casefold()
        if any(c.startswith(p) for p in skip):
            continue
        out.append((entry.get('name') or path, path))
    return out


def report_active(devloop_path):
    failures = 0
    for name, path in active_projects(devloop_path):
        if not os.path.isdir(path):
            print('%-14s MISSING PATH %s' % (name, path))
            failures += 1
            continue
        rc, _, _ = run_git(['-C', path, 'rev-parse', '--git-dir'])
        if rc != 0:
            print('%-14s not a git repo %s' % (name, path))
            continue
        branch = git_out(['-C', path, 'symbolic-ref', '--short', 'HEAD']) or '(detached)'
        head = git_out(['-C', path, 'rev-parse', '--short=12', 'HEAD']) or '?'
        if branch == '(detached)':
            print('%-14s %-10s local %s (detached; no branch claim to check)' % (name, branch, head))
            continue
        rhead, rerr = remote_head(path, 'origin', branch)
        if rhead is None:
            print('%-14s %-10s local %s REMOTE UNAVAILABLE (%s)' % (name, branch, head, rerr))
            failures += 1
        elif not rhead:
            print('%-14s %-10s local %s NOT-ON-ORIGIN' % (name, branch, head))
            failures += 1
        elif rhead[:12] != head:
            print('%-14s %-10s local %s origin %s UNPUSHED' % (name, branch, head, rhead[:12]))
            failures += 1
        else:
            print('%-14s %-10s local %s origin %s OK' % (name, branch, head, rhead[:12]))
    return 1 if failures else 0


def selftest():
    clear_git_fixture_env()
    failed = 0

    def expect(name, got, want_code, want_substr=''):
        nonlocal failed
        ok, msg, code = got
        good = (code == want_code and (not want_substr or want_substr.lower() in msg.lower()))
        if not good:
            failed += 1
        print('%s  %s  (exit %d: %s)' % ('PASS' if good else 'FAIL', name, code, msg))

    work = tempfile.mkdtemp(prefix='claim-vs-git-selftest-')
    try:
        origin = os.path.join(work, 'origin.git')
        repo = os.path.join(work, 'work')
        subprocess.run(['git', 'init', '--bare', '-q', origin], check=True)
        subprocess.run(['git', 'clone', '-q', origin, repo], check=True)
        for key, val in (('user.email', 'selftest@example.invalid'), ('user.name', 'selftest'),
                         ('commit.gpgsign', 'false')):
            subprocess.run(['git', '-C', repo, 'config', key, val], check=True)
        with open(os.path.join(repo, 'a.txt'), 'w', encoding='utf-8') as fh:
            fh.write('one\n')
        subprocess.run(['git', '-C', repo, 'add', 'a.txt'], check=True)
        subprocess.run(['git', '-C', repo, 'commit', '-q', '-m', 'one'], check=True)
        base = git_out(['-C', repo, 'rev-parse', 'HEAD'])
        subprocess.run(['git', '-C', repo, 'checkout', '-q', '-b', 'feature'], check=True)
        with open(os.path.join(repo, 'b.txt'), 'w', encoding='utf-8') as fh:
            fh.write('two\n')
        subprocess.run(['git', '-C', repo, 'add', 'b.txt'], check=True)
        subprocess.run(['git', '-C', repo, 'commit', '-q', '-m', 'two'], check=True)
        # Planted case 1: branch exists locally but is not on origin.
        expect('claim whose branch is not on origin fails',
               check_claim(repo, 'feature'), 1, 'not on origin')
        # Planted case 2: after pushing, the same claim passes.
        subprocess.run(['git', '-C', repo, 'push', '-q', 'origin', 'feature'], check=True)
        expect('pushed branch passes',
               check_claim(repo, 'feature'), 0, 'is on origin')
        # A pushed branch with a new local commit fails again (unpushed commits).
        with open(os.path.join(repo, 'c.txt'), 'w', encoding='utf-8') as fh:
            fh.write('three\n')
        subprocess.run(['git', '-C', repo, 'add', 'c.txt'], check=True)
        subprocess.run(['git', '-C', repo, 'commit', '-q', '-m', 'three'], check=True)
        expect('local commit ahead of origin fails',
               check_claim(repo, 'feature'), 1, 'unpushed')
        # Planted case 3: a claim naming no repo is refused.
        expect('claim naming no repo is refused',
               check_claim('', 'feature'), 2, 'refused')
        expect('claim naming no repo (None) is refused',
               check_claim(None, 'feature'), 2, 'refused')
        # The earlier commit still is on origin (the branch tip moved past it, so fail is honest):
        # check the pushed branch name at the commit the remote has.
        subprocess.run(['git', '-C', repo, 'reset', '-q', '--hard', 'HEAD~1'], check=True)
        expect('commit descendant claim passes with pushed branch',
               check_claim(repo, 'feature', base), 0, 'on origin')
    finally:
        import shutil
        shutil.rmtree(work, ignore_errors=True)
    if failed:
        print('selftest: FAIL (%d case(s))' % failed)
        return 1
    print('selftest: OK')
    return 0


def main():
    ap = argparse.ArgumentParser(description='Check pushed claims against git ls-remote.')
    ap.add_argument('--repo', default=None)
    ap.add_argument('--branch', default=None)
    ap.add_argument('--commit', default=None)
    ap.add_argument('--remote', default='origin')
    ap.add_argument('--active', action='store_true')
    ap.add_argument('--devloop', default=DEVLOOP)
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
    if a.active:
        sys.exit(report_active(a.devloop))
    ok, msg, code = check_claim(a.repo, a.branch, a.commit, a.remote)
    print(msg)
    sys.exit(code)


if __name__ == '__main__':
    main()
