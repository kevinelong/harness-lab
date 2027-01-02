#!/usr/bin/env python3
"""Evidence ledger and context bill for the registered omp skills.

Exists because the skills registered through skills.customDirectories in the omp
config have had a spec checker (tools/check-skills-spec.py) but no ledger of which
ones have evidence and no per-skill token estimate (row
a-skill-evidence-ledger-with-a-context-bill, source gstack's bin/gstack-inventory,
2027-01-02).

Model:
  * registered_skills(config_path) reads skills.customDirectories via
    tools/check-skills-spec.py's read_custom_directories (imported by path) and
    returns every SKILL.md under those roots, sorted by name.
  * token_estimate(text) estimates chars / 4 tokens with a 60%-140% band.
  * evidence is a JSON object keyed by skill name:
        {"alpha": {"status": "helps", "source": "notes/....txt"}}
    status is one of helps / mixed / no-effect / hurts / untested (default
    untested); any non-untested status needs a non-empty source.
  * ledger_text(skills, evidence, now) renders the markdown ledger.
  * check_ledger(text, skills, evidence) refuses missing, stray or stale rows and
    a disagreeing total.

CLI:
  python tools/skill-evidence.py --write docs/SKILL-EVIDENCE.md [--config P] [--evidence J]
  python tools/skill-evidence.py --check docs/SKILL-EVIDENCE.md [--config P] [--evidence J]
  --json prints machine-readable output; --check exits 0 only when ok.
"""
import argparse
import datetime
import importlib.util
import json
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
SPEC_CHECKER = HERE / 'check-skills-spec.py'
DEFAULT_CONFIG = pathlib.Path(os.path.expanduser('~/.omp/agent/config.yml'))

STATUSES = ('helps', 'mixed', 'no-effect', 'hurts', 'untested')
HEADER = '| skill | root | status | tokens | band | source |'
SEPARATOR = '| --- | --- | --- | --- | --- | --- |'
TOTAL_RE = re.compile(
    r'total:\s*(\d+)\s+skills,\s*(\d+)\s+tokens(?:\s*\(band\s+(\d+)\s*-\s*(\d+)\))?')


def _load_spec_checker():
    spec = importlib.util.spec_from_file_location('check_skills_spec', str(SPEC_CHECKER))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_CHECKER = _load_spec_checker()


def _frontmatter_name(text, fallback):
    fm = _CHECKER.front_matter(text)
    name = (fm.get('name') or '').strip()
    return name or fallback


def registered_skills(config_path=None):
    """Every SKILL.md under skills.customDirectories, sorted by skill name.

    Each item is {name, path, root, bytes}. Raises ValueError naming
    skills.customDirectories when the config key is absent, and naming the
    configured directory when that root does not exist.
    """
    cfg = pathlib.Path(os.path.expanduser(str(config_path))) if config_path else DEFAULT_CONFIG
    dirs = _CHECKER.read_custom_directories(cfg)
    if dirs is None:
        raise ValueError(
            '%s: skills.customDirectories is absent from the omp config' % cfg)
    skills = []
    for raw in dirs:
        root = pathlib.Path(os.path.expanduser(str(raw)))
        if not root.is_dir():
            raise ValueError('configured skills root does not exist: %s' % root)
        for base, _subdirs, files in os.walk(str(root)):
            if 'SKILL.md' not in files:
                continue
            path = pathlib.Path(base) / 'SKILL.md'
            try:
                text = path.read_text(encoding='utf-8')
            except OSError:
                continue
            name = _frontmatter_name(text, path.parent.name)
            skills.append({
                'name': name,
                'path': str(path),
                'root': str(raw),
                'bytes': path.stat().st_size,
            })
    skills.sort(key=lambda s: (s['name'], s['path']))
    return skills


def _band(tokens):
    return int(round(tokens * 0.6)), int(round(tokens * 1.4))


def token_estimate(text):
    """chars / 4 round estimate, with a band at 60% and 140% of the estimate."""
    chars = len(text)
    tokens = max(1, round(chars / 4))
    low, high = _band(tokens)
    return {'chars': chars, 'tokens': tokens, 'low': low, 'high': high}


def _skill_text(skill):
    return pathlib.Path(skill['path']).read_text(encoding='utf-8')


def _evidence_for(name, evidence):
    rec = (evidence or {}).get(name) or {}
    if isinstance(rec, str):
        rec = {'status': rec}
    status = rec.get('status') or 'untested'
    source = rec.get('source') or ''
    if status not in STATUSES:
        raise ValueError('%s: unknown evidence status %r' % (name, status))
    if status != 'untested' and not str(source).strip():
        raise ValueError(
            '%s: status %s needs a non-empty source' % (name, status))
    return status, str(source).strip()


def _cell(value):
    return str(value).replace('|', '\\|').replace('\n', ' ').strip()


def ledger_text(skills, evidence, now):
    """Render the markdown evidence ledger for the registered skills."""
    rows = []
    total_tokens = 0
    for s in skills:
        est = token_estimate(_skill_text(s))
        total_tokens += est['tokens']
        status, source = _evidence_for(s['name'], evidence)
        rows.append('| %s | %s | %s | %d | %d-%d | %s |' % (
            _cell(s['name']), _cell(s.get('root', '')), status, est['tokens'],
            est['low'], est['high'], _cell(source)))
    band_low, band_high = _band(total_tokens)
    lines = [
        '# Skill evidence ledger',
        '',
        'Generated by `tools/skill-evidence.py` for the skills registered through '
        '`skills.customDirectories` in the omp config.',
        'Token estimates are `chars / 4` with a band at 60%-140% of the estimate.',
        '',
        'Date: %s' % _cell(now),
        '',
        HEADER,
        SEPARATOR,
    ]
    lines.extend(rows)
    lines.extend([
        '',
        'total: %d skills, %d tokens (band %d-%d)' % (
            len(skills), total_tokens, band_low, band_high),
        '',
    ])
    return '\n'.join(lines)


def _split_row(line):
    """Cells of a markdown table row, honouring a backslash-escaped pipe."""
    body = line.strip()
    if body.startswith('|'):
        body = body[1:]
    if body.endswith('|') and not body.endswith('\\|'):
        body = body[:-1]
    cells, cur, i = [], [], 0
    while i < len(body):
        ch = body[i]
        if ch == '\\' and i + 1 < len(body) and body[i + 1] == '|':
            cur.append('|')
            i += 2
            continue
        if ch == '|':
            cells.append(''.join(cur).strip())
            cur = []
            i += 1
            continue
        cur.append(ch)
        i += 1
    cells.append(''.join(cur).strip())
    return cells


def _is_separator(cells):
    return bool(cells) and all(re.fullmatch(r':?-{3,}:?', c or '') for c in cells)


def check_ledger(text, skills, evidence):
    """Compare a ledger against the current skills and evidence.

    Returns {ok, problems}. Problems name every registered skill missing a row,
    every stray row, every row whose status or token estimate disagrees with the
    current files or evidence, and a total line that disagrees.
    """
    problems = []
    registered = {s['name']: s for s in skills}
    rows = {}
    total_line = None
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith('|'):
            if TOTAL_RE.search(stripped):
                total_line = stripped
            continue
        cells = _split_row(stripped)
        if not cells:
            continue
        if cells[0].lower() == 'skill' and len(cells) >= 6:
            continue
        if _is_separator(cells):
            continue
        name = cells[0]
        if not name:
            continue
        if len(cells) < 6:
            problems.append('%s: malformed ledger row' % name)
            continue
        row = {
            'root': cells[1],
            'status': cells[2],
            'tokens': cells[3],
            'band': cells[4],
            'source': cells[5],
        }
        if name in rows:
            problems.append('%s: duplicate ledger row' % name)
            continue
        rows[name] = row

    for name in sorted(registered):
        if name not in rows:
            problems.append('%s: registered skill is missing a row' % name)

    total_tokens = 0
    for s in skills:
        total_tokens += token_estimate(_skill_text(s))['tokens']
    total_low, total_high = _band(total_tokens)

    for name in sorted(rows):
        row = rows[name]
        if name not in registered:
            problems.append('%s: stray row names an unregistered skill' % name)
            continue
        skill = registered[name]
        est = token_estimate(_skill_text(skill))
        if row['tokens'] != str(est['tokens']):
            problems.append(
                '%s: token estimate %s disagrees with current files (%d)' % (
                    name, row['tokens'], est['tokens']))
        want_band = '%d-%d' % (est['low'], est['high'])
        if row['band'] != want_band:
            problems.append(
                '%s: band %s disagrees with current files (%s)' % (
                    name, row['band'], want_band))
        try:
            want_status, want_source = _evidence_for(name, evidence)
        except ValueError as exc:
            problems.append(str(exc))
            continue
        if row['status'] != want_status:
            problems.append(
                '%s: status %s disagrees with current evidence (%s)' % (
                    name, row['status'], want_status))
        if row['source'] != want_source:
            problems.append(
                '%s: source %r disagrees with current evidence (%r)' % (
                    name, row['source'], want_source))

    if total_line is None:
        problems.append('total: line is missing')
    else:
        m = TOTAL_RE.search(total_line)
        if not m:
            problems.append('total: line is malformed (%s)' % total_line)
        else:
            n, t, lo, hi = m.group(1), m.group(2), m.group(3), m.group(4)
            if int(n) != len(skills):
                problems.append(
                    'total: says %s skills, expected %d' % (n, len(skills)))
            if int(t) != total_tokens:
                problems.append(
                    'total: says %s tokens, expected %d' % (t, total_tokens))
            if lo is not None and (int(lo) != total_low or
                                   int(hi) != total_high):
                problems.append(
                    'total: band %s-%s disagrees with current files (%d-%d)' % (
                        lo, hi, total_low, total_high))
    return {'ok': not problems, 'problems': problems}


def _load_evidence(path):
    if not path:
        return {}
    with open(path, encoding='utf-8') as fh:
        data = json.load(fh)
    if not isinstance(data, dict):
        raise ValueError('evidence file must hold a JSON object keyed by skill name')
    return data


def main(argv=None):
    ap = argparse.ArgumentParser(description='Evidence ledger and context bill for registered skills.')
    ap.add_argument('--write', metavar='LEDGER', default=None,
                    help='write the ledger markdown to this path')
    ap.add_argument('--check', metavar='LEDGER', default=None,
                    help='check this ledger against the registered skills')
    ap.add_argument('--config', default=None,
                    help='omp config path (default ~/.omp/agent/config.yml)')
    ap.add_argument('--evidence', default=None,
                    help='JSON evidence file keyed by skill name')
    ap.add_argument('--json', action='store_true',
                    help='machine-readable output')
    args = ap.parse_args(argv)
    if bool(args.write) == bool(args.check):
        ap.error('give exactly one of --write LEDGER or --check LEDGER')

    try:
        skills = registered_skills(args.config)
        evidence = _load_evidence(args.evidence)
        if args.write:
            now = datetime.date.today().isoformat()
            text = ledger_text(skills, evidence, now)
            out = pathlib.Path(args.write)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text, encoding='utf-8')
            total = sum(token_estimate(_skill_text(s))['tokens'] for s in skills)
            result = {'ok': True, 'written': str(out), 'skills': len(skills),
                      'tokens': total}
            if args.json:
                print(json.dumps(result, sort_keys=True))
            else:
                print('wrote %s: %d skills, %d tokens' % (out, len(skills), total))
            return 0
        ledger = pathlib.Path(args.check).read_text(encoding='utf-8')
        result = check_ledger(ledger, skills, evidence)
        if args.json:
            print(json.dumps(result, sort_keys=True))
        else:
            total = sum(token_estimate(_skill_text(s))['tokens'] for s in skills)
            if result['ok']:
                print('skill-evidence: ok (%d skills, %d tokens)' % (len(skills), total))
            else:
                for p in result['problems']:
                    print('FAIL ' + p)
        return 0 if result['ok'] else 1
    except ValueError as exc:
        if args.json:
            print(json.dumps({'ok': False, 'problems': [str(exc)]}, sort_keys=True))
        else:
            print('FAIL ' + str(exc))
        return 1


if __name__ == '__main__':
    sys.exit(main())
