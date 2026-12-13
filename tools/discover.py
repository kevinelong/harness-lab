#!/usr/bin/env python3
"""Every folder the notes name, in three buckets: trunked, intent-only, output.

    python tools/discover.py                  # the three tables
    python tools/discover.py --json out.json  # the same, machine-readable
    python tools/discover.py --root C:\\Users\\kevin --droot D:\\

Built 2026-12-13 after Kevin's correction: a registry entry needs a trunk and a gate, so a repo-only sweep under-counts
the task-shaped work that sits in ai_bench, D:\\Codex and D:\\backup. A directory with a recent PLAN/QUEUE/NEXT/CONTINUE/
RESUME/STATE/STATUS/HANDOFF/TODO/ROADMAP note and dated files, and no .git, is evidence of intent and therefore a
candidate - not a project yet, and never an output.

Why the three buckets and not two: renders, packs, downloads and the model stores are evidence *for* a project and are
not one; mistaking them for candidates is how a registry fills with things that can never pass a gate.

Measured 2026-12-13: 392 repositories, 70 with a commit since 2026-09-01, 15 registered; 28 trunked unregistered
projects and 11 intent-only folders.
"""
import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

NOTES = ('plan', 'queue', 'next-steps', 'next_steps', 'continue-here', 'resume', 'state',
         'status', 'handoff', 'todo', 'roadmap')
MANIFESTS = ('Cargo.toml', 'package.json', 'pyproject.toml', 'version.py', 'go.mod', 'requirements.txt')
SKIP_DIRS = {'.git', 'node_modules', 'target', '__pycache__', '.venv', 'venv', 'dist', 'build'}
# Folders that are aliases of AppData on Windows (measured: 50,000 false files), plus the driver's own worktrees and
# scratch that are never projects.
SKIP_NAMES = {'application data', 'local settings', 'tmp', 'tmp-relay', 'ssh', 'dsq-runs'}
SKIP_TREES = {'dropbox', 'onedrive', 'appdata', '.git', 'node_modules', 'dist', 'build', 'target',
              'tmp', 'temp', 'scratch', 'dsq-runs'}
OUTPUT_NAMES = {'models', 'packs', 'renders', 'downloads', 'build', 'backup', 'ollama', 'wsl', 'music',
                'ai_bench-models', 'ai_bench-staged', 'android-sdk', 'gradle', 'comfyui-0.42.1', 'dsh-temp'}


def git(args, cwd=None):
    try:
        return subprocess.run(['git'] + args, cwd=cwd, capture_output=True, text=True, timeout=60).stdout.strip()
    except Exception:
        return ''


def repos_under(base, maxdepth):
    base = os.path.abspath(base)
    top = base.rstrip(os.sep).count(os.sep)
    found = []
    stack = [(base, 0)]
    while stack:
        cur, depth = stack.pop()
        try:
            entries = list(os.scandir(cur))
        except OSError:
            continue
        if any(e.name == '.git' for e in entries):
            if '-work' not in os.path.basename(cur).lower() and not any(
                    part.lower().endswith('-work') for part in cur.split(os.sep)):
                found.append(cur)
        if depth >= maxdepth:
            continue
        for e in entries:
            if e.is_dir(follow_symlinks=False) and e.name not in SKIP_DIRS and e.name.lower() not in SKIP_TREES:
                stack.append((e.path, depth + 1))
    return found


def repo_row(path, registered, since):
    row = {
        'path': path,
        'registered': os.path.normcase(os.path.abspath(path)) in registered,
        'date': git(['log', '-1', '--format=%cs'], path) or '-',
        'branch': '-', 'dirty': 0, 'subject': '',
        'manifests': [], 'rows': False,
    }
    # Only an active repository is worth three more git calls: `git status` on a multi-GB checkout is seconds, and
    # running it on all 392 took over eight minutes (measured 2026-12-13).
    if row['date'] >= since:
        row['branch'] = git(['rev-parse', '--abbrev-ref', 'HEAD'], path) or '-'
        row['dirty'] = len([l for l in git(['status', '--porcelain'], path).splitlines() if l])
        row['subject'] = (git(['log', '-1', '--format=%s'], path) or '')[:70]
        row['manifests'] = [m for m in MANIFESTS if os.path.exists(os.path.join(path, m))]
        row['rows'] = os.path.isdir(os.path.join(path, 'docs', 'rows'))
        origin = git(['remote', 'get-url', 'origin'], path)
        # A clone of somebody else's repository is not a candidate: there is nothing here to run rows against. Measured
        # 2026-12-13, the clone farms under ai_bench (harness-research-20260928, staged-*, nimble) were half of what a
        # bare repo sweep called "active projects". Ours are the ones whose origin mentions kevinelong.
        row['foreign'] = bool(origin) and 'kevinelong' not in origin
    else:
        row['foreign'] = False
    return row


def walk_notes(path, maxdepth=2, cap=6000):
    notes, dated, files, newest, newest_name = [], 0, 0, 0.0, ''
    top = path.rstrip(os.sep).count(os.sep)
    for root, dirs, fs in os.walk(path):
        if root.rstrip(os.sep).count(os.sep) - top >= maxdepth:
            dirs[:] = []
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not os.path.islink(os.path.join(root, d))]
        for f in fs:
            files += 1
            if files > cap:
                return notes, dated, files, newest, newest_name
            low = f.lower()
            rel = os.path.relpath(root, path)
            if low.endswith(('.md', '.txt')) and any(k in low for k in NOTES):
                notes.append(f if rel == '.' else os.path.join(rel, f).replace('\\', '/'))
            stem = low.split('.')[0]
            if len(stem) >= 8 and stem[:8].isdigit() or len(f) >= 10 and f[4:5] == '-' and f[7:8] == '-':
                dated += 1
            try:
                t = os.path.getmtime(os.path.join(root, f))
            except OSError:
                continue
            if t > newest:
                newest, newest_name = t, f
    return notes, dated, files, newest, newest_name


def dir_row(path):
    notes, dated, files, newest, newest_name = walk_notes(path)
    return {
        'path': path,
        'notes': notes,
        'dated': dated,
        'files': files,
        'newest': time.strftime('%Y-%m-%d', time.localtime(newest)) if newest else '-',
        'newest_name': newest_name,
        'manifests': [m for m in MANIFESTS if os.path.exists(os.path.join(path, m))],
    }


def registered_set(root):
    reg = set()
    try:
        with open(os.path.join(root, 'harness-lab', 'devloop.json'), encoding='utf-8-sig') as fh:
            for p in json.load(fh)['projects']:
                reg.add(os.path.normcase(os.path.abspath(os.path.join(root, 'harness-lab', p['path']))))
    except (OSError, KeyError, ValueError) as e:
        print('warning: registry unreadable (%s); every repo will read as unregistered' % e, file=sys.stderr)
    return reg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=os.path.expanduser('~'))
    ap.add_argument('--droot', default='D:\\')
    ap.add_argument('--json')
    ap.add_argument('--since', default='2026-09-01', help='a repo whose last commit is older is not a candidate')
    a = ap.parse_args()

    reg = registered_set(a.root)
    paths = repos_under(a.root, 4) + repos_under(a.droot, 3)
    print('walking %s and %s for repositories' % (a.root, a.droot), file=sys.stderr, flush=True)
    with ThreadPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(lambda p: repo_row(p, reg, a.since), paths))
    uniq, seen_common = [], set()
    for r in rows:
        common = os.path.normcase(git(['rev-parse', '--git-common-dir'], r['path']) or r['path'])
        base = os.path.normcase(os.path.abspath(r['path']))
        key = (base, common)
        if key in seen_common:
            continue
        seen_common.add(key)
        uniq.append(r)
    rows = uniq
    rows.sort(key=lambda r: r['date'], reverse=True)
    active = [r for r in rows if r['date'] >= a.since]

    targets = []
    for base in (a.root, a.droot, os.path.join(a.root, 'ai_bench'),
                 os.path.join(a.droot, 'projects'), os.path.join(a.droot, 'Codex')):
        try:
            entries = sorted(os.listdir(base))
        except OSError:
            continue
        for e in entries:
            p = os.path.join(base, e)
            low = e.lower()
            if not os.path.isdir(p) or low in SKIP_NAMES or low.endswith('-work') or low in OUTPUT_NAMES:
                continue
            targets.append(p)
    print('dating %d repositories, then the note lens over %d folders' % (len(paths), len(targets)),
          file=sys.stderr, flush=True)
    seen, dirs = set(), []
    for p in targets:
        key = os.path.normcase(p)
        if key in seen:
            continue
        seen.add(key)
        dirs.append(dir_row(p))
    git_keys = {os.path.normcase(r['path']) for r in rows}

    trunked = [r for r in active if not r['registered'] and not r['foreign']]
    foreign = [r for r in active if not r['registered'] and r['foreign']]
    intent = [d for d in dirs if os.path.normcase(d['path']) not in git_keys and d['notes']]

    def show(p):
        return p.replace(a.root, '~').replace(a.droot, 'D:/')

    print('repositories: %d, active since %s: %d, registered: %d'
          % (len(rows), a.since, len(active), sum(1 for r in rows if r['registered'])))
    print('\n== bucket 1: a trunk and recent work, not registered (%d)' % len(trunked))
    for r in trunked:
        print('%s %-40s %-12s %-6s d=%-3d %s' % (r['date'], show(r['path'])[:40],
                                                 r['branch'][:12], ''.join(m[0] for m in r['manifests']) or '-',
                                                 r['dirty'], r['subject'][:40]))
    print('\n(repositories cloning somebody else\'s code, not candidates: %d - %s)'
          % (len(foreign), ', '.join(os.path.basename(r['path']) for r in foreign[:6])))
    print('\n== bucket 2: intent, no trunk (%d)' % len(intent))
    for d in sorted(intent, key=lambda x: x['newest'], reverse=True):
        print('%s d=%-4d f=%-5d %s' % (d['newest'], d['dated'], d['files'], show(d['path'])))
        for n in d['notes'][:3]:
            print('        %s' % n)
    print('\n== bucket 3: outputs, excluded by name - %s' % ', '.join(sorted(OUTPUT_NAMES)))
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as fh:
            json.dump({'repos': rows, 'dirs': dirs}, fh, indent=1)
    return 0


if __name__ == '__main__':
    sys.exit(main())
