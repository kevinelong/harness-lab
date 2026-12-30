#!/usr/bin/env python3
"""Cheap, honest repository gate: docs are readable, dated where they must be, and never left conflicted.

Built 2026-12-04 because local-llm-lab and harness-lab had no gate at all, and the plan loop refuses to drive a repository
whose gate does not pass (docs/PLAN-WORKERS-2026-12-04.md). It checks only what a machine can check:

  1. every *.md under --root parses as UTF-8 and contains no merge-conflict markers;
  2. a state note (CONTINUE-HERE.md or STATE.md, when present) carries at least one YYYY-MM-DD date;
  3. no file under docs/ is empty;
  4. on the harness-lab tree (devloop.json and the goals-and-loop-strategy doc both present),
     tools/check-goals-doc.py exits 0 - the strategy doc names every active project in the rotation
     and every backticked absolute path it names exists;
  5. when notes/ holds note files (README.md and INDEX.md excepted), notes/INDEX.md exists and
     names every one of them - the index is regenerated with tools/notes-index.ps1, never by hand.

Exit 0 when all hold; 1 otherwise, naming each failure.
"""
import argparse, os, re, subprocess, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    problems = []
    md = []
    for base, _, files in os.walk(root):
        if '.git' in base or 'node_modules' in base:
            continue
        for f in files:
            if f.lower().endswith('.md'):
                md.append(os.path.join(base, f))
    for p in md:
        rel = os.path.relpath(p, root)
        try:
            text = open(p, encoding='utf-8').read()
        except UnicodeDecodeError as e:
            problems.append('%s: not UTF-8 (%s)' % (rel, e)); continue
        for marker in ('<<<<<<<', '>>>>>>>'):
            if marker in text:
                problems.append('%s: merge-conflict marker %s' % (rel, marker))
        if rel.startswith('docs' + os.sep) and not text.strip():
            problems.append('%s: empty document' % rel)
    for name in ('CONTINUE-HERE.md', 'STATE.md'):
        p = os.path.join(root, name)
        if os.path.exists(p) and not re.search(r'\b20\d\d-\d\d-\d\d\b', open(p, encoding='utf-8', errors='replace').read()):
            problems.append('%s: no YYYY-MM-DD date' % name)
    goals_doc = os.path.join(root, 'docs', 'GOALS-AND-LOOP-STRATEGY-2026-12-17.md')
    if os.path.exists(os.path.join(root, 'devloop.json')) and os.path.exists(goals_doc):
        goals_check = os.path.join(root, 'tools', 'check-goals-doc.py')
        if not os.path.exists(goals_check):
            problems.append('tools/check-goals-doc.py is missing (check-docs runs it on this tree)')
        else:
            proc = subprocess.run([sys.executable, goals_check, '--root', root],
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            if proc.returncode != 0:
                for line in proc.stdout.splitlines():
                    if line.strip():
                        problems.append(line.strip())
    else:
        print('check-docs: check-goals-doc skipped (no devloop.json or goals-and-loop-strategy doc under %s)' % root)
    notes_dir = os.path.join(root, 'notes')
    if os.path.isdir(notes_dir):
        notes = sorted(n for n in os.listdir(notes_dir)
                       if os.path.isfile(os.path.join(notes_dir, n))
                       and n not in ('README.md', 'INDEX.md'))
        if notes:
            idx = os.path.join(notes_dir, 'INDEX.md')
            if not os.path.exists(idx):
                problems.append('notes/INDEX.md is missing (%d note file(s) unlisted) - '
                                'run tools/notes-index.ps1' % len(notes))
            else:
                idx_text = open(idx, encoding='utf-8', errors='replace').read()
                stale = [n for n in notes if n not in idx_text]
                if stale:
                    problems.append('notes/INDEX.md is stale (%d note file(s) missing: %s) - '
                                    'run tools/notes-index.ps1' % (len(stale), ', '.join(stale[:8])))
    print('check-docs: %d markdown file(s) under %s' % (len(md), root))
    for p in problems:
        print('  FAIL ' + p)
    if problems:
        sys.exit(1)
    print('check-docs: ok')

if __name__ == '__main__':
    main()
