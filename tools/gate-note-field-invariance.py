#!/usr/bin/env python3
"""Gate for a-note-header-parses-the-same-under-field-rewrites (2027-01-02).

Source: HARNESS-NEWS-2027-01-01 ranked shortlist 5, arXiv 2612.51150 "Can We Catch Silent
Handoff Failures in Agent Teams Before Code Exists? A Metamorphic Testing Approach"
(submitted 2026-12-31T18:51Z): rewriting a handoff into an equivalent form (renamed fields,
reordered columns, changed ports) and checking provenance is unchanged predicts 51 of 152
later SQL failures against 8 for repeated runs (precision 54.1%).

Fails at base: tools/note-fields.py does not exist (measured 2027-01-02 05:15).
Offline: temp fixtures only; no network, no model.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(REPO, 'tools', 'note-fields.py')
FIXTURE = os.path.join(REPO, 'tools', 'fixtures', 'notes', 'handoff-note.txt')
EVIDENCE = os.path.join(REPO, 'docs', 'evidence',
                        'a-note-header-parses-the-same-under-field-rewrites.md')
DOCS_CHECK = os.path.join(REPO, 'tools', 'check-docs.py')
ROW_ID = 'a-note-header-parses-the-same-under-field-rewrites'
STARTED = '2027-01-02 05:00'

HEADER_LINES = {
    'title': '# A note header names its row the same under field rewrites - ' + ROW_ID,
    'task': 'Task: ' + ROW_ID,
    'started': 'Started: ' + STARTED,
}
BODY = '\n\n## What this turn changed\n\n- fixture only\n'


def parse_text(text):
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False, encoding='utf-8') as f:
        f.write(text)
        path = f.name
    try:
        p = subprocess.run([sys.executable, TOOL, '--note', path, '--json'],
                           capture_output=True, text=True, timeout=60)
        out = (p.stdout or '').strip()
        data = json.loads(out) if out.startswith('{') else None
        return p.returncode, data, (p.stdout or '') + (p.stderr or '')
    finally:
        os.unlink(path)


def main():
    fails = []

    def check(ok, label):
        if not ok:
            fails.append(label)

    check(os.path.isfile(TOOL), 'tools/note-fields.py is missing')
    check(os.path.isfile(FIXTURE), 'tools/fixtures/notes/handoff-note.txt is missing')
    by_fixture = open(FIXTURE, encoding='utf-8').read() if os.path.isfile(FIXTURE) else ''
    check(ROW_ID in by_fixture and STARTED in by_fixture,
          'fixture must name the row id and the started time')
    if not os.path.isfile(TOOL):
        print('gate: FAIL - %s' % fails[0])
        print('gate: %d check(s) failed' % len(fails))
        return 1

    base = HEADER_LINES['title'] + '\n\n' + HEADER_LINES['task'] + '\n' + HEADER_LINES['started'] + BODY
    variants = {
        'canonical': base,
        'reordered': HEADER_LINES['started'] + '\n' + HEADER_LINES['task'] + '\n\n' + HEADER_LINES['title'] + BODY,
        'aliases': (HEADER_LINES['title'] + '\n\nRow: ' + ROW_ID + '\nStarted at: ' + STARTED + BODY),
        'aliases2': (HEADER_LINES['title'] + '\n\nStart: ' + STARTED + '\nTask id: ' + ROW_ID + BODY),
        'no-task-line': HEADER_LINES['title'] + '\n\n' + HEADER_LINES['started'] + BODY,
    }
    got = {}
    for name, text in variants.items():
        rc, data, raw = parse_text(text)
        check(rc == 0 and isinstance(data, dict), '%s: exit %s / no JSON (%s)' % (name, rc, raw.strip()[:120]))
        if isinstance(data, dict):
            got[name] = (data.get('row'), data.get('title'), data.get('started'))
            check(data.get('row') == ROW_ID, '%s: row %r' % (name, data.get('row')))
            check(data.get('started') == STARTED, '%s: started %r' % (name, data.get('started')))
            check(isinstance(data.get('title'), str) and data.get('title').strip(),
                  '%s: title missing' % name)
            check(ROW_ID not in (data.get('title') or ''),
                  '%s: title must not carry the row-id suffix' % name)
    if 'canonical' in got:
        for name, val in got.items():
            check(val == got['canonical'], '%s: %r != canonical %r' % (name, val, got['canonical']))

    # disagreement between the Task line and the H1 suffix refuses, naming both ids
    clash = ('# another-title - row-one\n\nTask: row-two\nStarted: ' + STARTED + BODY)
    rc, _data, raw = parse_text(clash)
    check(rc != 0, 'disagreeing row ids must refuse (exit was 0)')
    check('row-one' in raw and 'row-two' in raw,
          'refusal must name both ids (got %r)' % raw.strip()[:160])

    # selftest
    p = subprocess.run([sys.executable, TOOL, '--selftest'], capture_output=True, text=True, timeout=60)
    check(p.returncode == 0, '--selftest exited %s: %s' % (p.returncode, (p.stderr or p.stdout or '')[:160]))

    # evidence records the source and the measurement
    if os.path.isfile(EVIDENCE):
        low = open(EVIDENCE, encoding='utf-8').read().lower()
        for word in ('2612.51150', 'rewrites', 'note-fields.py'):
            check(word in low, 'evidence must name %r' % word)
    else:
        check(False, 'docs/evidence/a-note-header-parses-the-same-under-field-rewrites.md is missing')

    # the repo's own checker stays green
    p = subprocess.run([sys.executable, DOCS_CHECK, '--root', REPO],
                       capture_output=True, text=True, timeout=180)
    check(p.returncode == 0, 'tools/check-docs.py --root . exited %s' % p.returncode)

    if fails:
        for f in fails:
            print('gate: FAIL - %s' % f)
        print('gate: %d check(s) failed' % len(fails))
        return 1
    print('gate: OK - note header parses the same under field rewrites')
    return 0


if __name__ == '__main__':
    sys.exit(main())
