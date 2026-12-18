#!/usr/bin/env python3
"""Prove docs/GOALS-AND-LOOP-STRATEGY-2026-12-17.md names every active project in devloop.json.

Built 2026-12-17 for the-goals-doc-names-every-active-project: the strategy doc lists the projects the
fleet loop runs, and devloop.json is the registry the loop actually reads. Nothing kept the two in step.

Checked:

  1. Every active project in devloop.json (a project whose path does not start with a `noRounds` prefix,
     the same rule tools/rounds.ps1 uses) has its path named in the strategy doc.
  2. Every absolute path the strategy doc names in backticks (a placeholder with <, >, * or { } is skipped)
     exists on disk - the doc does not point at a project tree that is gone.

Exit 0 when both hold; 1 otherwise, naming each failure. --selftest builds a temporary fixture and proves
both failure directions and the passing case.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

DOC_REL = os.path.join('docs', 'GOALS-AND-LOOP-STRATEGY-2026-12-17.md')
REG_REL = 'devloop.json'
DOC_PATH_RE = re.compile(r'`((?:[A-Za-z]:[\\/]|/)[^`\n]*)`')
PLACEHOLDER = set('<>*{}')


def canon(path):
    return path.replace('\\', '/').rstrip('/').casefold()


def active_projects(registry):
    names = [canon(str(x)) for x in (registry.get('noRounds') or []) if str(x).strip()]
    active = []
    for entry in registry.get('projects') or []:
        path = (entry.get('path') or '').strip()
        if not path:
            continue
        c = canon(path)
        if any(c.startswith(prefix) for prefix in names):
            continue
        active.append((entry.get('name') or path, path))
    return active


def doc_paths(text):
    out = []
    for match in DOC_PATH_RE.finditer(text):
        raw = match.group(1).strip()
        if not raw or any(ch in PLACEHOLDER for ch in raw):
            continue
        if raw not in out:
            out.append(raw)
    return out


def check(root):
    reg_file = os.path.join(root, REG_REL)
    doc_file = os.path.join(root, DOC_REL)
    problems = []
    if not os.path.exists(reg_file):
        return ['devloop.json is missing']
    if not os.path.exists(doc_file):
        return ['%s is missing' % DOC_REL.replace(os.sep, '/')]
    try:
        registry = json.load(open(reg_file, encoding='utf-8'))
    except ValueError as e:
        return ['devloop.json is not valid JSON: %s' % e]
    text = open(doc_file, encoding='utf-8').read()
    named = [canon(p) for p in doc_paths(text)]
    named_set = set(named)
    active = active_projects(registry)
    for name, path in active:
        if canon(path) not in named_set:
            problems.append('active project %s (%s) is not named in %s' % (name, path, DOC_REL.replace(os.sep, '/')))
    for path in doc_paths(text):
        if not os.path.exists(path):
            problems.append('%s names a path that does not exist: %s' % (DOC_REL.replace(os.sep, '/'), path))
    return problems


def selftest():
    failures = []
    with tempfile.TemporaryDirectory(prefix='check-goals-doc-') as tmp:
        alpha = os.path.join(tmp, 'alpha')
        beta = os.path.join(tmp, 'beta')
        frozen = os.path.join(tmp, 'frozen', 'demo')
        os.makedirs(alpha)
        os.makedirs(beta)
        os.makedirs(frozen)
        os.makedirs(os.path.join(tmp, 'docs'))
        ghost = os.path.join(tmp, 'ghost')
        registry = {
            'noRounds': [os.path.join(tmp, 'frozen')],
            'projects': [
                {'name': 'alpha', 'path': alpha},
                {'name': 'beta', 'path': beta},
                {'name': 'demo', 'path': frozen},
            ],
        }
        json.dump(registry, open(os.path.join(tmp, REG_REL), 'w', encoding='utf-8'))

        def run(doc):
            open(os.path.join(tmp, DOC_REL), 'w', encoding='utf-8').write(doc)
            proc = subprocess.run([sys.executable, os.path.abspath(__file__), '--root', tmp],
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            return proc.returncode, proc.stdout

        # Direction 1: an active project is missing from the document.
        rc, out = run('# doc\n\n- `%s`\n' % alpha)
        if rc == 0 or 'beta' not in out:
            failures.append('missing-project fixture did not fail naming beta (rc=%d, out=%r)' % (rc, out))

        # Direction 2: the document names a project path that does not exist.
        rc, out = run('# doc\n\n- `%s`\n- `%s`\n- `%s`\n' % (alpha, beta, ghost))
        if rc == 0 or ghost not in out:
            failures.append('nonexistent-path fixture did not fail naming ghost (rc=%d, out=%r)' % (rc, out))

        # Passing case: every active project named, the frozen project need not be, and every named path exists.
        rc, out = run('# doc\n\n- `%s`\n- `%s`\n' % (alpha, beta))
        if rc != 0:
            failures.append('clean fixture did not pass (rc=%d, out=%r)' % (rc, out))

    if failures:
        for f in failures:
            print('check-goals-doc: SELFTEST FAIL - ' + f)
        return 1
    print('check-goals-doc: selftest ok (missing-project, nonexistent-path, and clean fixtures)')
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    root = os.path.abspath(args.root)
    problems = check(root)
    for p in problems:
        print('check-goals-doc: FAIL - ' + p)
    if problems:
        return 1
    print('check-goals-doc: ok')
    return 0


if __name__ == '__main__':
    sys.exit(main())
