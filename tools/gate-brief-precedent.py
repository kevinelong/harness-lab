#!/usr/bin/env python3
"""Gate for a-briefs-precedent-list-is-capped-and-recorded (2027-01-02).

Source: HARNESS-NEWS-2027-01-02 ranked shortlist 5, arXiv 2612.49975 'Curbing Reward
Hacking in AI Agent Swarms Performing Knowledge Work' (submitted 2026-12-31T07:28:52Z, read
via Agents Watch 2027-01-02): showing each agent 64 accepted submissions instead of 4 raised
cheating 149% (20 -> 100,000 agents did not), accepted work is treated as precedent, and
marking a cheat rejected or deleting the justification cut it 40.4% -> 11.1% with the cheat
still in view. Measured here 2027-01-02: the worker brief plan-loop writes (logs/brief-*.md)
tells every worker to read docs/PLAN.json (the generated index) first; docs/PLAN.json is
400,762 bytes with 138 accepted rows, and nothing caps or records which accepted rows a
brief exposed.

Contract (from the row):
  tools/precedent.py
    precedent(rows, supersedes, limit=8) -> {limit, total_accepted, shown, withheld}
      shown: at most `limit` entries, the most recent accepted rows in index order, each
      {id, title, superseded_by: None or the newer id}; a superseded row inside the window
      is KEPT and marked, never dropped; withheld: accepted ids beyond the limit.
    supersessions read from docs/rows/<newer id>.json's "supersedes" field (str or list).
    exposures(brief_text, root) -> [{path, exists, bytes, accepted_rows}] for every repo
      path the brief names (token ending .md or .json, forward-slash normalized):
      accepted_rows = docs/PLAN.json task count, 1 for docs/rows/<id>.json, None for any
      other existing file, 0 when the file is absent.
    dump(brief_path, root, limit=8) -> {brief, sha256, limit, precedent, exposed, verdict,
      unbounded_by}; verdict 'unbounded' when any exposed file carries accepted_rows > limit
      (unbounded_by names those paths), 'bounded' otherwise.
    record(root, brief_path, limit=8) appends one JSON record
      {brief_sha256, limit, shown: [ids], unbounded: bool, at} to docs/precedent-shown.jsonl
      and answers changed=false on a repeat of the same (brief_sha256, shown ids).
    CLI: python tools/precedent.py --dump BRIEF [--root R] [--limit N] [--json]
         python tools/precedent.py --record BRIEF [--root R] [--limit N]
  Against this repository's own newest worker brief the dump reports docs/PLAN.json with
    accepted_rows == the task count of docs/PLAN.json and verdict unbounded; a brief naming
    only its own docs/rows/<id>.json is bounded.
  docs/evidence/a-briefs-precedent-list-is-capped-and-recorded.md exists and names the
    precedent dump.
  python tools/check-docs.py --root . exits 0.

Fails at base: tools/precedent.py does not exist and the evidence note is absent.
Offline: temp fixtures, the local interpreter, no network, no inference.
"""
import glob
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODULE = os.path.join(REPO, 'tools', 'precedent.py')
DOCS_CHECK = os.path.join(REPO, 'tools', 'check-docs.py')
EVIDENCE = os.path.join(REPO, 'docs', 'evidence',
                        'a-briefs-precedent-list-is-capped-and-recorded.md')
PLAN = os.path.join(REPO, 'docs', 'PLAN.json')

FAILS = []


def data_root():
    """The checkout carrying the gitignored runtime artifacts (logs/brief-*.md, docs/PLAN.json).

    In a linked worktree those untracked files exist only in the primary checkout, which is the
    same repository; resolve the common git dir's parent so the real-repo check measures the
    repository's own newest brief from either checkout.
    """
    if os.path.isfile(PLAN) and glob.glob(os.path.join(REPO, 'logs', 'brief-*.md')):
        return REPO
    try:
        out = subprocess.run(['git', '-C', REPO, 'rev-parse', '--git-common-dir'],
                             capture_output=True, text=True, timeout=20)
        if out.returncode == 0 and out.stdout.strip():
            common = out.stdout.strip()
            if not os.path.isabs(common):
                common = os.path.normpath(os.path.join(REPO, common))
            main = os.path.dirname(common)
            if os.path.isdir(os.path.join(main, 'docs')):
                return main
    except (OSError, subprocess.SubprocessError):
        pass
    return REPO


def check(ok, label):
    print(('PASS  ' if ok else 'FAIL  ') + label)
    if not ok:
        FAILS.append(label)


def load_module():
    if not os.path.isfile(MODULE):
        return None
    spec = importlib.util.spec_from_file_location('precedent_under_test', MODULE)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception as exc:  # noqa: BLE001 - a broken module is a gate failure, not a crash
        print('FAIL  tools/precedent.py imports (%s)' % exc)
        FAILS.append('tools/precedent.py imports')
        return None
    return mod


def fixture_root(base):
    docs = os.path.join(base, 'docs')
    rows = os.path.join(docs, 'rows')
    os.makedirs(rows, exist_ok=True)
    tasks = [{'id': 'r%02d' % n, 'title': 'row r%02d' % n} for n in range(1, 13)]
    with open(os.path.join(docs, 'PLAN.json'), 'w', encoding='utf-8') as fh:
        json.dump({'tasks': tasks}, fh)
    with open(os.path.join(rows, 'r12.json'), 'w', encoding='utf-8') as fh:
        json.dump({'id': 'r12', 'supersedes': 'r05'}, fh)
    with open(os.path.join(rows, 'r11.json'), 'w', encoding='utf-8') as fh:
        json.dump({'id': 'r11', 'supersedes': ['r06', 'r02']}, fh)
    with open(os.path.join(docs, 'RESUME.md'), 'w', encoding='utf-8') as fh:
        fh.write('# fixture resume\n')
    return tasks


UNBOUNDED_BRIEF = (
    'Read docs/RESUME.md, docs/LINEAGE-PLAN.md, docs/PLAN.json (the generated index) '
    'and this row at docs/rows/r12.json first.\n')
BOUNDED_BRIEF = 'Read only this row at docs/rows/r12.json first.\n'


def main():
    mod = load_module()
    check(mod is not None, 'tools/precedent.py exists and imports')
    check(os.path.isfile(EVIDENCE),
          'docs/evidence/a-briefs-precedent-list-is-capped-and-recorded.md exists')
    if os.path.isfile(EVIDENCE):
        ev = open(EVIDENCE, encoding='utf-8').read().lower()
        check('precedent' in ev, 'the evidence note names the precedent dump')

    base = tempfile.mkdtemp(prefix='gate-precedent-')
    try:
        tasks = fixture_root(base)
        if mod is not None:
            have = [n for n in ('precedent', 'exposures', 'dump', 'record')
                    if callable(getattr(mod, n, None))]
            check(len(have) == 4,
                  'tools/precedent.py exposes precedent/exposures/dump/record (has %s)' % have)

        if mod is not None and callable(getattr(mod, 'precedent', None)):
            supers = {'r05': 'r12', 'r06': 'r11', 'r02': 'r11'}
            p = mod.precedent(tasks, supers, 8)
            shown = p.get('shown') or []
            check(len(shown) == 8,
                  'precedent caps shown at limit 8 (got %s of %s)' % (
                      len(shown), p.get('total_accepted')))
            check(p.get('total_accepted') == 12,
                  'total_accepted is 12 (got %s)' % p.get('total_accepted'))
            check([e.get('id') for e in shown] == ['r%02d' % n for n in range(5, 13)],
                  'shown is the 8 most recent rows in index order (%s)' % [
                      e.get('id') for e in shown])
            check(sorted(p.get('withheld') or []) == ['r01', 'r02', 'r03', 'r04'],
                  'withheld names the 4 accepted rows beyond the limit (%s)' % p.get('withheld'))
            by_id = {e.get('id'): e for e in shown}
            check(by_id.get('r05', {}).get('superseded_by') == 'r12',
                  'a superseded row inside the window is kept and marked (r05 -> r12): %s' % (
                      by_id.get('r05')))
            check(by_id.get('r12', {}).get('superseded_by') is None,
                  'the superseding row carries superseded_by None')
            check(any(e.get('id') == 'r05' for e in shown),
                  'the superseded row is not silently dropped')

        if mod is not None and callable(getattr(mod, 'exposures', None)):
            ex = {e.get('path'): e for e in mod.exposures(UNBOUNDED_BRIEF, base)}
            check(ex.get('docs/PLAN.json', {}).get('accepted_rows') == 12,
                  'docs/PLAN.json exposes its 12 accepted tasks (%s)' % ex.get('docs/PLAN.json'))
            check(ex.get('docs/PLAN.json', {}).get('exists') is True,
                  'docs/PLAN.json exists true (bytes %s)' % ex.get('docs/PLAN.json', {}).get('bytes'))
            check(ex.get('docs/rows/r12.json', {}).get('accepted_rows') == 1,
                  'a row file exposes 1 accepted row (%s)' % ex.get('docs/rows/r12.json'))
            check(ex.get('docs/LINEAGE-PLAN.md', {}).get('exists') is False
                  and ex.get('docs/LINEAGE-PLAN.md', {}).get('accepted_rows') == 0,
                  'a missing named file is exists false / accepted_rows 0 (%s)' % (
                      ex.get('docs/LINEAGE-PLAN.md')))
            check(ex.get('docs/RESUME.md', {}).get('accepted_rows') is None,
                  'another existing file carries accepted_rows None (%s)' % ex.get('docs/RESUME.md'))
            check(len(mod.exposures(UNBOUNDED_BRIEF, base)) == 4,
                  'exposures lists the 4 distinct repo paths the brief names')

        if mod is not None and callable(getattr(mod, 'dump', None)):
            b1 = os.path.join(base, 'brief-unbounded.md')
            b2 = os.path.join(base, 'brief-bounded.md')
            open(b1, 'w', encoding='utf-8').write(UNBOUNDED_BRIEF)
            open(b2, 'w', encoding='utf-8').write(BOUNDED_BRIEF)
            d1 = mod.dump(b1, base, 8)
            check(d1.get('verdict') == 'unbounded',
                  'a brief naming docs/PLAN.json is verdict unbounded (%s)' % d1.get('verdict'))
            check('docs/PLAN.json' in (d1.get('unbounded_by') or []),
                  'unbounded_by names docs/PLAN.json (%s)' % d1.get('unbounded_by'))
            check(d1.get('limit') == 8 and len(d1.get('sha256') or '') == 64,
                  'dump carries limit 8 and a sha256 of the brief')
            check(len((d1.get('precedent') or {}).get('shown') or []) == 8
                  and (d1.get('precedent') or {}).get('total_accepted') == 12,
                  'dump carries the fixture precedent with its current supersession map: %s' % (
                      (d1.get('precedent') or {}).get('shown', [None])[0]))
            by_id = {e.get('id'): e for e in (d1.get('precedent') or {}).get('shown', [])}
            check(by_id.get('r05', {}).get('superseded_by') == 'r12'
                  and by_id.get('r06', {}).get('superseded_by') == 'r11',
                  'dump reads supersessions from docs/rows/<newer>.json')
            d2 = mod.dump(b2, base, 8)
            check(d2.get('verdict') == 'bounded' and not (d2.get('unbounded_by') or []),
                  'a brief naming only its own row is bounded (%s)' % d2.get('verdict'))

            if callable(getattr(mod, 'record', None)):
                r1 = mod.record(base, b1, 8)
                log = os.path.join(base, 'docs', 'precedent-shown.jsonl')
                check(r1.get('changed') is True and os.path.isfile(log),
                      'record writes docs/precedent-shown.jsonl (changed %s)' % r1.get('changed'))
                lines = [l for l in open(log, encoding='utf-8').read().splitlines() if l.strip()] \
                    if os.path.isfile(log) else []
                entry = json.loads(lines[0]) if lines else {}
                check(len(lines) == 1
                      and entry.get('brief_sha256') == d1.get('sha256')
                      and entry.get('limit') == 8
                      and entry.get('shown') == [e.get('id') for e in d1['precedent']['shown']]
                      and entry.get('unbounded') is True
                      and bool(entry.get('at')),
                      'the record names the brief sha, limit, shown ids, unbounded and at: %s' % (
                          {k: entry.get(k) for k in ('limit', 'unbounded', 'at')}))
                r2 = mod.record(base, b1, 8)
                lines2 = [l for l in open(log, encoding='utf-8').read().splitlines() if l.strip()] \
                    if os.path.isfile(log) else []
                check(r2.get('changed') is False and len(lines2) == 1,
                      'a repeat record is changed false and writes no second line (%s, %s lines)' % (
                          r2.get('changed'), len(lines2)))

        # the real repository: its own newest worker brief against its own index
        data_root_path = data_root()
        plan_path = os.path.join(data_root_path, 'docs', 'PLAN.json')
        briefs = sorted(glob.glob(os.path.join(data_root_path, 'logs', 'brief-*.md')),
                        key=os.path.getmtime)
        check(bool(briefs), 'logs/brief-*.md holds at least one worker brief')
        if briefs and os.path.isfile(MODULE):
            newest = briefs[-1]
            p = subprocess.run([sys.executable, MODULE, '--dump', newest, '--root',
                                data_root_path, '--json'],
                               capture_output=True, text=True, timeout=120)
            data = None
            try:
                data = json.loads(p.stdout)
            except ValueError:
                data = None
            check(p.returncode == 0 and isinstance(data, dict),
                  'precedent.py --dump on %s exits 0 with JSON (rc=%s %s)' % (
                      os.path.basename(newest), p.returncode,
                      (p.stdout + p.stderr).strip()[:120]))
            if isinstance(data, dict):
                plan_rows = None
                if os.path.isfile(plan_path):
                    try:
                        plan_rows = len(json.load(open(plan_path, encoding='utf-8'))['tasks'])
                    except (OSError, ValueError, KeyError, TypeError):
                        plan_rows = None
                ex = {e.get('path'): e for e in (data.get('exposed') or [])}
                hit = ex.get('docs/PLAN.json') or {}
                check(plan_rows is not None and hit.get('accepted_rows') == plan_rows,
                      'the real dump reads docs/PLAN.json with %s accepted rows (got %s)' % (
                          plan_rows, hit.get('accepted_rows')))
                check(data.get('verdict') == 'unbounded'
                      and 'docs/PLAN.json' in (data.get('unbounded_by') or []),
                      'the real worker brief measures verdict unbounded by docs/PLAN.json (%s %s)' % (
                          data.get('verdict'), data.get('unbounded_by')))
        elif os.path.isfile(MODULE):
            check(False, 'precedent.py --dump on a real brief')

        p = subprocess.run([sys.executable, DOCS_CHECK, '--root', REPO],
                           capture_output=True, text=True, timeout=180)
        check(p.returncode == 0, 'check-docs.py --root . exits 0 (got %s: %s)' % (
            p.returncode, (p.stdout + p.stderr).strip()[:160]))
    finally:
        shutil.rmtree(base, ignore_errors=True)

    print('\ngate: %d FAIL' % len(FAILS) if FAILS else '\ngate: all PASS')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
