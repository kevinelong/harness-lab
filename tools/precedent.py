#!/usr/bin/env python3
"""Cap a brief's precedent list, mark superseded rows, and record what a brief exposed.

Built 2027-01-02 for a-briefs-precedent-list-is-capped-and-recorded, from arXiv 2612.49975
'Curbing Reward Hacking in AI Agent Swarms Performing Knowledge Work': showing each agent 64
accepted submissions instead of 4 raised cheating 149%, and marking a bad one rejected cut it
40.4% -> 11.1% with it still in view. The worker brief plan-loop writes tells every worker to
read docs/PLAN.json (the whole generated index) first; nothing caps the accepted rows a brief
exposes, marks a row a newer row superseded, or records which accepted rows were shown.

What it exposes:
  precedent(rows, supersedes, limit=8) -> {limit, total_accepted, shown, withheld}
      shown is the last `limit` accepted rows in index order, each
      {id, title, superseded_by: None or the newer id}; a superseded row inside the window is
      KEPT and marked, never dropped; withheld lists the accepted ids beyond the limit.
  read_accepted_rows(root) -> rows from docs/PLAN.json tasks, or docs/rows/*.json when the
      index is absent (the split-repository layout).
  supersession_map(root) -> {older id: newer id} from docs/rows/<newer id>.json "supersedes"
      (a string or a list of ids).
  exposures(brief_text, root) -> [{path, exists, bytes, accepted_rows}] for every repo path
      token ending .md or .json (backslashes normalised to forward slashes):
      accepted_rows = docs/PLAN.json task count, 1 for docs/rows/<id>.json, None for any other
      existing file, 0 when the file is absent.
  dump(brief_path, root, limit=8) -> {brief, sha256, limit, precedent, exposed, verdict,
      unbounded_by}; verdict is 'unbounded' when an exposed file carries accepted_rows > limit
      (unbounded_by names those paths), else 'bounded'.
  record(root, brief_path, limit=8) -> appends {brief_sha256, limit, shown: [ids],
      unbounded: bool, at} to docs/precedent-shown.jsonl, and answers changed=false on a repeat
      of the same (brief sha256, shown ids) without writing a second line.

CLI:
  python tools/precedent.py --dump BRIEF [--root R] [--limit N] [--json]
  python tools/precedent.py --record BRIEF [--root R] [--limit N]
"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import re
import sys

DEFAULT_LIMIT = 8
LOG_REL = os.path.join('docs', 'precedent-shown.jsonl')
_PLAN_REL = 'docs/plan.json'
_ROW_RE = re.compile(r'^docs/rows/[^/]+\.json$', re.IGNORECASE)
_TOKEN_RE = re.compile(r'[A-Za-z0-9_.\-/\\:*]+?\.(?:md|json)\b', re.IGNORECASE)


def _norm_rel(root, path):
    """Relative forward-slash path when `path` is under `root`, else None."""
    root_n = os.path.abspath(root).replace('\\', '/').rstrip('/')
    p_n = os.path.abspath(path).replace('\\', '/')
    low_p, low_r = p_n.lower(), root_n.lower()
    if low_p.startswith(low_r + '/'):
        return p_n[len(root_n) + 1:]
    return None


def read_accepted_rows(root):
    """Accepted rows of the repository: docs/PLAN.json tasks, or docs/rows/*.json without the index."""
    plan = os.path.join(root, 'docs', 'PLAN.json')
    if os.path.isfile(plan):
        try:
            data = json.load(open(plan, encoding='utf-8'))
        except (OSError, ValueError):
            data = None
        tasks = data.get('tasks') if isinstance(data, dict) else data
        if isinstance(tasks, list):
            rows = []
            for t in tasks:
                if isinstance(t, dict) and t.get('id'):
                    rows.append({'id': str(t.get('id')), 'title': str(t.get('title') or '')})
            return rows
    rows_dir = os.path.join(root, 'docs', 'rows')
    rows = []
    if os.path.isdir(rows_dir):
        for name in sorted(os.listdir(rows_dir)):
            if not name.lower().endswith('.json'):
                continue
            try:
                data = json.load(open(os.path.join(rows_dir, name), encoding='utf-8'))
            except (OSError, ValueError):
                continue
            if not isinstance(data, dict):
                continue
            rid = data.get('id') or name[:-5]
            rows.append({'id': str(rid), 'title': str(data.get('title') or '')})
    return rows


def supersession_map(root):
    """{older id: newer id} from docs/rows/<newer id>.json 'supersedes' (string or list)."""
    rows_dir = os.path.join(root, 'docs', 'rows')
    supersedes = {}
    if not os.path.isdir(rows_dir):
        return supersedes
    for name in sorted(os.listdir(rows_dir)):
        if not name.lower().endswith('.json'):
            continue
        try:
            data = json.load(open(os.path.join(rows_dir, name), encoding='utf-8'))
        except (OSError, ValueError):
            continue
        if not isinstance(data, dict):
            continue
        newer = str(data.get('id') or name[:-5])
        sup = data.get('supersedes')
        if isinstance(sup, str):
            olds = [sup]
        elif isinstance(sup, list):
            olds = [s for s in sup if isinstance(s, str)]
        else:
            olds = []
        for old in olds:
            if old and old != newer:
                supersedes[old] = newer
    return supersedes


def precedent(rows, supersedes, limit=DEFAULT_LIMIT):
    """Cap accepted rows at `limit` most recent, marking superseded rows inside the window."""
    rows = list(rows or [])
    supersedes = supersedes or {}
    try:
        limit = int(limit)
    except (TypeError, ValueError):
        limit = DEFAULT_LIMIT
    total = len(rows)
    if limit <= 0:
        window, beyond = [], rows
    elif limit >= total:
        window, beyond = rows, []
    else:
        window, beyond = rows[-limit:], rows[:-limit]

    def _fields(row):
        if isinstance(row, dict):
            rid = str(row.get('id') or '')
            title = str(row.get('title') or '')
        else:
            rid, title = str(row), ''
        return rid, title

    shown = []
    for row in window:
        rid, title = _fields(row)
        shown.append({
            'id': rid,
            'title': title,
            'superseded_by': supersedes.get(rid) or None,
        })
    withheld = [_fields(row)[0] for row in beyond]
    return {
        'limit': limit,
        'total_accepted': total,
        'shown': shown,
        'withheld': withheld,
    }


def _accepted_rows_of(rel_path, exists, root):
    if not exists:
        return 0
    low = rel_path.lower()
    if low == _PLAN_REL:
        try:
            data = json.load(open(os.path.join(root, 'docs', 'PLAN.json'), encoding='utf-8'))
        except (OSError, ValueError):
            return 0
        tasks = data.get('tasks') if isinstance(data, dict) else data
        return len(tasks) if isinstance(tasks, list) else 0
    if _ROW_RE.match(rel_path):
        return 1
    return None


def _brief_paths(brief_text):
    """Distinct .md/.json tokens the brief names, forward-slash normalised, in order."""
    seen, out = set(), []
    for tok in _TOKEN_RE.findall(brief_text or ''):
        ok = tok.replace('\\', '/')
        while ok.startswith('./'):
            ok = ok[2:]
        if '://' in ok or not ok:
            continue
        key = ok.lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(ok)
    return out


def exposures(brief_text, root):
    """Every repo path a brief names, with existence, size and the accepted rows it exposes."""
    root = os.path.abspath(root)
    root_n = root.replace('\\', '/').rstrip('/').lower() + '/'
    entries = []
    for tok in _brief_paths(brief_text):
        rel = tok
        low = rel.lower()
        if low.startswith(root_n):
            rel = rel[len(root_n):]
        elif re.match(r'^[A-Za-z]:/', rel) or rel.startswith('/'):
            # an absolute path outside this repository is not a repo path
            continue
        full = os.path.join(root, *rel.split('/'))
        exists = os.path.isfile(full)
        size = os.path.getsize(full) if exists else 0
        entries.append({
            'path': rel,
            'exists': exists,
            'bytes': size,
            'accepted_rows': _accepted_rows_of(rel, exists, root),
        })
    return entries


def dump(brief_path, root, limit=DEFAULT_LIMIT):
    """Measure one brief against the repository's accepted rows and supersessions."""
    root = os.path.abspath(root)
    raw = open(brief_path, 'rb').read()
    sha256 = hashlib.sha256(raw).hexdigest()
    text = raw.decode('utf-8', errors='replace')
    rows = read_accepted_rows(root)
    supers = supersession_map(root)
    prec = precedent(rows, supers, limit)
    exposed = exposures(text, root)
    unbounded_by = [e['path'] for e in exposed
                    if isinstance(e.get('accepted_rows'), int)
                    and not isinstance(e.get('accepted_rows'), bool)
                    and e['accepted_rows'] > prec['limit']]
    brief_label = _norm_rel(root, brief_path) or brief_path.replace('\\', '/')
    return {
        'brief': brief_label,
        'sha256': sha256,
        'limit': prec['limit'],
        'precedent': prec,
        'exposed': exposed,
        'verdict': 'unbounded' if unbounded_by else 'bounded',
        'unbounded_by': unbounded_by,
    }


def record(root, brief_path, limit=DEFAULT_LIMIT):
    """Append one record of the brief's shown precedent to docs/precedent-shown.jsonl (idempotent)."""
    root = os.path.abspath(root)
    data = dump(brief_path, root, limit)
    shown_ids = [e['id'] for e in data['precedent']['shown']]
    log_path = os.path.join(root, LOG_REL)
    existing = []
    if os.path.isfile(log_path):
        for line in open(log_path, encoding='utf-8'):
            if not line.strip():
                continue
            try:
                existing.append(json.loads(line))
            except ValueError:
                continue
    for rec in existing:
        if isinstance(rec, dict) and rec.get('brief_sha256') == data['sha256'] \
                and rec.get('shown') == shown_ids:
            answer = dict(rec)
            answer['changed'] = False
            return answer
    entry = {
        'brief_sha256': data['sha256'],
        'limit': data['limit'],
        'shown': shown_ids,
        'unbounded': data['verdict'] == 'unbounded',
        'at': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    }
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, 'a', encoding='utf-8') as fh:
        fh.write(json.dumps(entry) + '\n')
    answer = dict(entry)
    answer['changed'] = True
    return answer


def format_dump(data):
    prec = data['precedent']
    lines = [
        'brief: %s' % data['brief'],
        'sha256: %s' % data['sha256'],
        'limit: %d' % data['limit'],
        'precedent: %d accepted, %d shown, %d withheld' % (
            prec['total_accepted'], len(prec['shown']), len(prec['withheld'])),
    ]
    for e in prec['shown']:
        mark = ' [SUPERSEDED by %s]' % e['superseded_by'] if e['superseded_by'] else ''
        lines.append('  shown %s%s: %s' % (e['id'], mark, e['title'][:90]))
    if prec['withheld']:
        lines.append('  withheld: %s' % ', '.join(prec['withheld']))
    lines.append('verdict: %s' % data['verdict'])
    if data['unbounded_by']:
        lines.append('unbounded_by: %s' % ', '.join(data['unbounded_by']))
    lines.append('exposed:')
    for e in data['exposed']:
        lines.append('  %s exists=%s bytes=%s accepted_rows=%s' % (
            e['path'], e['exists'], e['bytes'], e['accepted_rows']))
    return '\n'.join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Cap and record the accepted rows a brief exposes.')
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument('--dump', metavar='BRIEF', help='measure BRIEF against the repository')
    group.add_argument('--record', metavar='BRIEF', help='append the brief exposure to docs/precedent-shown.jsonl')
    ap.add_argument('--root', default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    help='repository root (default: this script\'s repository)')
    ap.add_argument('--limit', type=int, default=DEFAULT_LIMIT, help='precedent window (default 8)')
    ap.add_argument('--json', action='store_true', help='print dump as JSON')
    args = ap.parse_args(argv)

    if args.dump:
        data = dump(args.dump, args.root, args.limit)
        print(json.dumps(data, indent=2) if args.json else format_dump(data))
        return 0
    result = record(args.root, args.record, args.limit)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
