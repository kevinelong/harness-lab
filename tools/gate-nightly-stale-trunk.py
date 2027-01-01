#!/usr/bin/env python3
"""Gate for docs/rows/the-nightly-sweep-runs-on-the-trunk-it-names.json

nightly.ps1 runs each project's `sweep` command in its working tree as it finds it. If that tree is
behind its upstream (a pull request merged on GitHub since the last local checkout was updated), the
sweep measures old code: measured 2026-12-24 02:30, iimage's local master was two commits behind
origin/master (be19bda, before PR #39's gate-output fix was merged), so the sweep ran the old
gates.ps1 and gate-press-queue FAILed with no output while the pulled trunk measures PASS in 114 s.

Two fixture repositories are built under a temp directory, each cloned from a bare origin:

1. `behind` is one commit behind origin and fast-forwardable. The nightly sweep must fast-forward it
   before running the project's sweep, so the sweep (which passes only when it sees the upstream
   marker) passes, and the project's logs/nightly.log must carry a line naming the fast-forward.
2. `locked` has a local commit of its own and cannot fast-forward. The nightly sweep must skip it
   with a named line (summary and logs/nightly.log), not sweep the stale tree.

Exit 0 only when both hold; exit 1 with the failing check named otherwise.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NIGHTLY = os.path.join(ROOT, 'tools', 'nightly.ps1')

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


SWEEP_CMD = (
    '@echo off\r\n'
    'if not exist marker.txt ( echo STALE-TRUNK & exit /b 1 )\r\n'
    'findstr /x /c:"fresh" marker.txt >nul || ( echo OLD-MARKER & exit /b 1 )\r\n'
    'echo FRESH-TRUNK\r\n'
    'exit /b 0\r\n'
)


def git(cwd, *args):
    r = subprocess.run(['git', *args], cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError('git %s failed in %s: %s%s' % (' '.join(args), cwd, r.stdout, r.stderr))
    return r.stdout.strip()


def make_repo(base, name, ahead_commit=False):
    origin = os.path.join(base, name + '-origin.git')
    seed = os.path.join(base, name + '-seed')
    work = os.path.join(base, name)
    subprocess.run(['git', 'init', '--bare', '-b', 'main', origin], check=True, capture_output=True)
    os.makedirs(origin, exist_ok=True)
    git(origin, 'symbolic-ref', 'HEAD', 'refs/heads/main')
    subprocess.run(['git', 'clone', '-q', origin, seed], check=True, capture_output=True)
    git(seed, 'config', 'user.email', 'gate@example.invalid')
    git(seed, 'config', 'user.name', 'gate')
    git(seed, 'config', 'commit.gpgsign', 'false')
    os.makedirs(os.path.join(seed, 'docs'), exist_ok=True)
    with open(os.path.join(seed, 'docs', 'PLAN.json'), 'w', encoding='utf-8') as f:
        f.write('{"rows": []}\n')
    with open(os.path.join(seed, 'marker.txt'), 'w', encoding='utf-8') as f:
        f.write('old\n')
    with open(os.path.join(seed, 'sweep.cmd'), 'w', encoding='utf-8', newline='') as f:
        f.write(SWEEP_CMD)
    git(seed, 'add', '-A')
    git(seed, 'commit', '-q', '-m', 'base')
    git(seed, 'push', '-q', 'origin', 'HEAD:main')
    subprocess.run(['git', 'clone', '-q', origin, work], check=True, capture_output=True)
    # upstream moves on after the working clone was taken
    with open(os.path.join(seed, 'marker.txt'), 'w', encoding='utf-8') as f:
        f.write('fresh\n')
    git(seed, 'commit', '-q', '-am', 'upstream moves marker')
    git(seed, 'push', '-q', 'origin', 'HEAD:main')
    if ahead_commit:
        git(work, 'config', 'user.email', 'gate@example.invalid')
        git(work, 'config', 'user.name', 'gate')
        git(work, 'config', 'commit.gpgsign', 'false')
        with open(os.path.join(work, 'local.txt'), 'w', encoding='utf-8') as f:
            f.write('local work\n')
        git(work, 'add', 'local.txt')
        git(work, 'commit', '-q', '-m', 'local commit of its own')
    return work


def main():
    clear_git_fixture_env()
    checks = []

    def check(name, ok, detail=''):
        checks.append((name, bool(ok), detail))

    base = tempfile.mkdtemp(prefix='gate-nightly-stale-')
    try:
        behind = make_repo(base, 'behind')
        locked = make_repo(base, 'locked', ahead_commit=True)
        registry = os.path.join(base, 'devloop.json')
        with open(registry, 'w', encoding='utf-8') as f:
            json.dump({'projects': [
                {'name': 'behind', 'path': behind, 'sweep': 'call sweep.cmd'},
                {'name': 'locked', 'path': locked, 'sweep': 'call sweep.cmd'},
            ]}, f)
        r = subprocess.run(
            ['powershell', '-NoProfile', '-File', NIGHTLY, '-Registry', registry, '-Only', 'behind'],
            cwd=ROOT, capture_output=True, text=True)
        out = (r.stdout or '') + (r.stderr or '')
        log_path = os.path.join(behind, 'logs', 'nightly.log')
        log = open(log_path, encoding='utf-8', errors='replace').read() if os.path.exists(log_path) else ''
        marker = open(os.path.join(behind, 'marker.txt'), encoding='utf-8').read().strip()
        check('behind: nightly exits 0 after fast-forwarding the tree',
              r.returncode == 0, 'exit=%s out=%s' % (r.returncode, out[-400:]))
        check('behind: the tree now carries the upstream marker',
              marker == 'fresh', 'marker=%r' % marker)
        check('behind: nightly log names the fast-forward',
              bool(re.search(r'fast[- ]forward', log, re.I)),
              'log=%r' % log[-400:])

        r2 = subprocess.run(
            ['powershell', '-NoProfile', '-File', NIGHTLY, '-Registry', registry, '-Only', 'locked'],
            cwd=ROOT, capture_output=True, text=True)
        out2 = (r2.stdout or '') + (r2.stderr or '')
        log2_path = os.path.join(locked, 'logs', 'nightly.log')
        log2 = open(log2_path, encoding='utf-8', errors='replace').read() if os.path.exists(log2_path) else ''
        swept = bool(re.search(r'locked: sweep (pass|FAIL)', out2 + log2))
        check('locked: the sweep never runs on the stale tree', not swept,
              'out=%r log=%r' % (out2[-400:], log2[-400:]))
        named = [ln for ln in (out2 + '\n' + log2).splitlines()
                 if 'locked' in ln and re.search(r'skip|cannot|behind|fast[- ]forward', ln, re.I)]
        check('locked: skipped by name in the summary and the log', bool(named) and 'locked' in log2,
              'out=%r log=%r' % (out2[-400:], log2[-400:]))
    except Exception as e:  # a gate that crashes is a gate that fails
        check('gate ran', False, '%s: %s' % (type(e).__name__, e))
    finally:
        shutil.rmtree(base, ignore_errors=True)

    bad = [c for c in checks if not c[1]]
    for name, ok, detail in checks:
        print('%s  %s%s' % ('ok ' if ok else 'FAIL', name, '' if ok else ' :: ' + detail))
    print('%d/%d checks passed' % (len(checks) - len(bad), len(checks)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
