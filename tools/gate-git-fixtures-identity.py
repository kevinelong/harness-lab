#!/usr/bin/env python3
"""Gate for git-fixtures-clear-inherited-git-config (2026-12-31).

Git ranks GIT_AUTHOR_*, GIT_COMMITTER_* and injected GIT_CONFIG_* (command-line scope) above the user.*
config a test fixture writes into its throwaway repository. A harness environment that supplies its own
identity or commit.gpgsign=true therefore changes the fixture commit's author or aborts it. The fix made
each fixture in tools/claim-vs-git.py, check-pushed-claims.py, gate-nightly-stale-trunk.py,
gate-pushed-claim-checker.py, gate-row-acceptance.py, manager.py, rounds.ps1 and test-rounds-views.ps1
drop those variables before git init/commit and set commit.gpgsign=false in its own repository.

This gate runs the fixture selftests named by the row with a foreign identity and
GIT_CONFIG_PARAMETERS="'commit.gpgsign=true'" set in their environment and requires exit 0 from each.
A control `git var GIT_AUTHOR_IDENT` proves the environment is actually hostile in this process.

Usage: python tools/gate-git-fixtures-identity.py
Exit 0 only when every selftest exits 0; each failure prints `FAIL`.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(REPO, 'tools')

HOSTILE_ENV = {
    'GIT_AUTHOR_NAME': 'foreign-actor',
    'GIT_AUTHOR_EMAIL': 'foreign@example.com',
    'GIT_COMMITTER_NAME': 'foreign-committer',
    'GIT_COMMITTER_EMAIL': 'foreign-committer@example.com',
    'GIT_CONFIG_PARAMETERS': "'commit.gpgsign=true'",
}

COMMANDS = [
    ('claim-vs-git.py --selftest', [sys.executable, os.path.join(TOOLS, 'claim-vs-git.py'), '--selftest']),
    ('check-pushed-claims.py --selftest', [sys.executable, os.path.join(TOOLS, 'check-pushed-claims.py'), '--selftest']),
    ('gate-nightly-stale-trunk.py', [sys.executable, os.path.join(TOOLS, 'gate-nightly-stale-trunk.py')]),
    ('gate-pushed-claim-checker.py', [sys.executable, os.path.join(TOOLS, 'gate-pushed-claim-checker.py')]),
    ('gate-row-acceptance.py', [sys.executable, os.path.join(TOOLS, 'gate-row-acceptance.py')]),
    ('manager.py --selftest', [sys.executable, os.path.join(TOOLS, 'manager.py'), '--selftest']),
    ('rounds.ps1 -StopSelfTest', ['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass',
                                  '-File', os.path.join(TOOLS, 'rounds.ps1'), '-StopSelfTest']),
    ('test-rounds-views.ps1', ['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass',
                               '-File', os.path.join(TOOLS, 'test-rounds-views.ps1')]),
]

fails = []


def check(cond, msg):
    print(('PASS  ' if cond else 'FAIL  ') + msg)
    if not cond:
        fails.append(msg)


env = dict(os.environ)
env.update(HOSTILE_ENV)

# Control: the hostile identity reaches git in this process environment.
tmp = tempfile.mkdtemp(prefix='gate-git-fixtures-identity-')
try:
    subprocess.run(['git', 'init', '-q', tmp], check=True)
    subprocess.run(['git', '-C', tmp, 'config', 'user.name', 'fixture'], check=True)
    subprocess.run(['git', '-C', tmp, 'config', 'user.email', 'fixture@example.invalid'], check=True)
    ident = subprocess.run(['git', '-C', tmp, 'var', 'GIT_AUTHOR_IDENT'],
                           capture_output=True, text=True, env=env, timeout=60)
    check(ident.returncode == 0 and 'foreign-actor' in (ident.stdout or ''),
          'control: GIT_AUTHOR_NAME=foreign-actor reaches git (got %r)' % ((ident.stdout or '').strip()[:120],))
finally:
    shutil.rmtree(tmp, ignore_errors=True)

for label, cmd in COMMANDS:
    start = time.time()
    try:
        proc = subprocess.run(cmd, cwd=REPO, env=env, capture_output=True, text=True,
                              encoding='utf-8', errors='replace', timeout=240)
        code = proc.returncode
        out = (proc.stdout or '') + (proc.stderr or '')
    except subprocess.TimeoutExpired:
        code = -1
        out = 'timed out after 240 s'
    took = time.time() - start
    tail = out.strip().splitlines()[-1:] or ['']
    check(code == 0, '%s exits 0 under the hostile git environment (exit %d, %.1fs: %s)'
          % (label, code, took, tail[0][:160]))

if fails:
    print('gate: FAILED - %d check(s) failed' % len(fails))
    sys.exit(1)
print('gate: OK - all eight fixture selftests exit 0 under a foreign identity and commit.gpgsign=true')
sys.exit(0)
