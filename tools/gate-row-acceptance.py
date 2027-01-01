#!/usr/bin/env python3
"""Gate: the manager's web-page row filing refuses an acceptance that names no runnable command.

Measured 2026-12-23 22:13-22:14: the web page filed row
find-the-score-apk-github-repo-and-create-new-project-and-ag into iimage (commit 4ac4131) with acceptance
"New apk publicly visible on github" and files []. manager.py's add_row only checked the acceptance was non-empty,
and the 22:14:14 fleet-round tick rotated to iimage and claimed the row at 22:14:24 (driver pid 5816, 40-minute
budget), starting an iimage photo-manager worker on a request to create a new project and publish an APK. A prose
acceptance leaves the driver nothing to verify; MANAGER-CYCLE.md already says a queued row carries "an acceptance
a machine can run", so the filing door is the place that let it through.

The gate imports tools/manager.py and drives add_row against a throwaway git repository:
- a prose acceptance returns 400 whose error names 'runnable command', and writes no docs/rows/<id>.json;
- a powershell and a python acceptance still file (200, ok true, the spec exists);
- tools/manager.py --selftest exits 0 and prints a PASS line for the refused prose acceptance.

Usage: python tools/gate-row-acceptance.py
Exit 0 only when every assertion holds; each failure prints `FAIL`.
"""
import importlib.util
import os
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


def load_manager():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, 'manager.py')
    spec = importlib.util.spec_from_file_location('manager_under_test', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    clear_git_fixture_env()
    checks = 0
    failed = 0

    def check(name, ok, detail=''):
        nonlocal checks, failed
        checks += 1
        if ok:
            print('PASS  %s' % name)
        else:
            failed += 1
            print('FAIL  %s  %s' % (name, detail))

    here = os.path.dirname(os.path.abspath(__file__))
    work = tempfile.mkdtemp(prefix='gate-row-acceptance-')
    try:
        os.environ['MANAGER_TOKENS'] = os.path.join(work, 'manager-tokens.json')
        repo = os.path.join(work, 'repo')
        os.makedirs(os.path.join(repo, 'docs', 'rows'))
        os.makedirs(os.path.join(repo, 'logs'))
        subprocess.run(['git', 'init', '-q', repo], check=True)
        subprocess.run(['git', '-C', repo, 'config', 'user.email', 'gate@example.invalid'], check=True)
        subprocess.run(['git', '-C', repo, 'config', 'user.name', 'gate'], check=True)
        subprocess.run(['git', '-C', repo, 'config', 'commit.gpgsign', 'false'], check=True)
        with open(os.path.join(repo, 'README.md'), 'w', encoding='utf-8') as fh:
            fh.write('fixture\n')
        subprocess.run(['git', '-C', repo, 'add', 'README.md'], check=True)
        subprocess.run(['git', '-C', repo, 'commit', '-qm', 'base'], check=True)

        mgr = load_manager()
        code, ans = mgr.add_row(repo, {
            'id': 'prose-row', 'title': 'A prose row',
            'acceptance': 'New apk publicly visible on github',
            'note': 'filed from the web page'}, 'gate')
        err = str((ans or {}).get('error') or '')
        check('a prose acceptance is refused 400 naming runnable command',
              code == 400 and 'runnable command' in err, 'code=%s ans=%r' % (code, ans))
        check('a refused prose row leaves no spec file',
              not os.path.exists(os.path.join(repo, 'docs', 'rows', 'prose-row.json')), 'spec exists')

        code, ans = mgr.add_row(repo, {
            'id': 'powershell-row', 'title': 'A powershell row',
            'acceptance': 'powershell -NoProfile -File scripts/gate-x.ps1 must exit 0',
            'note': 'fixture', 'files': ['scripts/gate-x.ps1']}, 'gate')
        check('a powershell acceptance still files',
              code == 200 and (ans or {}).get('ok') is True and
              os.path.exists(os.path.join(repo, 'docs', 'rows', 'powershell-row.json')),
              'code=%s ans=%r' % (code, ans))

        code, ans = mgr.add_row(repo, {
            'id': 'python-row', 'title': 'A python row',
            'acceptance': 'python tools/check-docs.py --root . must exit 0',
            'note': 'fixture', 'files': ['tools/check-docs.py']}, 'gate')
        check('a python acceptance still files',
              code == 200 and (ans or {}).get('ok') is True and
              os.path.exists(os.path.join(repo, 'docs', 'rows', 'python-row.json')),
              'code=%s ans=%r' % (code, ans))

        proc = subprocess.run([sys.executable, os.path.join(here, 'manager.py'), '--selftest'],
                              capture_output=True, text=True, timeout=240)
        out = (proc.stdout or '') + (proc.stderr or '')
        hits = [line for line in out.splitlines()
                if 'no runnable command' in line and line.strip().startswith('PASS')]
        check('manager selftest exits 0 and proves the prose refusal', proc.returncode == 0 and bool(hits),
              'exit=%s matches=%d' % (proc.returncode, len(hits)))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print('gate: %d check(s), %d failed' % (checks, failed))
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
