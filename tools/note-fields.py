#!/usr/bin/env python3
"""Header fields of a worker handoff note, parsed the same under field reordering and alias names.

Source: arXiv 2612.51150 "Can We Catch Silent Handoff Failures in Agent Teams Before Code Exists?
A Metamorphic Testing Approach" (2026-12-31): an equivalent rewrite of a handoff (renamed fields,
reordered columns) should leave its provenance unchanged, and a metamorphic check catches the
handoff that no longer names the same row.

A worker note's preamble carries three facts:

  row      - from a field line `Task:`, `Row:` or `Task id:`, OR from an H1 suffix
             `# <title> - <row-id>` (also em/en dash). When both name a row and they disagree,
             the parser refuses with exit 1 naming both ids.
  started  - from a field line `Started:`, `Started at:` or `Start:`.
  title    - text of the H1 line with the row-id suffix stripped.

Fields may appear in any order before the first `## ` section heading; field names match
case-insensitively. A missing required field is a named refusal, never an empty string.

Usage:
  python tools/note-fields.py --note FILE [--json]
  python tools/note-fields.py --selftest
"""
import argparse
import json
import os
import re
import sys

ROW_FIELDS = ('task', 'row', 'task id')
STARTED_FIELDS = ('started', 'started at', 'start')

# `# <title> - <row-id>` (hyphen, en dash or em dash), row id being one slug token.
H1_SUFFIX_RE = re.compile(
    r'^(?P<title>.*?)\s+[-\u2013\u2014]\s+(?P<row>[A-Za-z0-9][A-Za-z0-9._-]*)\s*$')
FIELD_RE = re.compile(r'^(?P<name>[A-Za-z][A-Za-z ]*?)\s*:\s*(?P<value>.+?)\s*$')
SECTION_RE = re.compile(r'^#{2,}\s')


class NoteFieldsError(Exception):
    """A named refusal: a missing field, a missing file, or two rows that disagree."""


def _preamble_lines(text):
    """Header lines before the first `## ` (or deeper) section heading."""
    for line in text.splitlines():
        if SECTION_RE.match(line):
            return
        yield line


def parse_note_text(text):
    """Parse note text into {'row': str, 'title': str, 'started': str}.

    Raises NoteFieldsError naming the ids when the field line and the H1 suffix disagree, or
    naming the missing field when one of row/title/started is absent.
    """
    title = None
    suffix_row = None
    field_rows = []      # (field name as written, value)
    started = None

    for line in _preamble_lines(text):
        if line.startswith('# ') and title is None:
            rest = line[2:].strip()
            m = H1_SUFFIX_RE.match(rest)
            if m:
                title = m.group('title').strip()
                suffix_row = m.group('row').strip()
            else:
                title = rest
            continue
        m = FIELD_RE.match(line.strip())
        if not m:
            continue
        name = ' '.join(m.group('name').lower().split())
        value = m.group('value').strip()
        if name in ROW_FIELDS:
            field_rows.append((name, value))
        elif name in STARTED_FIELDS:
            if started is None:
                started = value

    field_row = field_rows[0][1] if field_rows else None
    # Disagreeing field lines refuse too, naming both ids.
    for name, value in field_rows[1:]:
        if value != field_row:
            raise NoteFieldsError(
                'row mismatch: field %r names %s but field %r names %s'
                % (field_rows[0][0], field_row, name, value))

    if suffix_row is not None and field_row is not None and suffix_row != field_row:
        raise NoteFieldsError(
            'row mismatch: H1 suffix names %s but field line names %s'
            % (suffix_row, field_row))

    row = field_row if field_row is not None else suffix_row
    if row is None:
        raise NoteFieldsError('missing row: no Task:/Row:/Task id: line and no H1 row-id suffix')
    if title is None:
        raise NoteFieldsError('missing title: no H1 line (# <title> - <row-id>)')
    if not title:
        raise NoteFieldsError('missing title: the H1 carried only a row-id suffix')
    if started is None:
        raise NoteFieldsError('missing started: no Started:/Started at:/Start: line')
    return {'row': row, 'title': title, 'started': started}


def parse_note_file(path):
    """Parse a note file; raises NoteFieldsError naming the path when absent."""
    if not path or not os.path.isfile(path):
        raise NoteFieldsError('note not found: %s' % path)
    with open(path, encoding='utf-8', errors='replace') as fh:
        return parse_note_text(fh.read())


def selftest():
    fails = []
    row = 'a-sample-row-id'
    started = '2027-01-02 05:00'
    title = 'A sample title'
    expect = {'row': row, 'title': title, 'started': started}
    h1 = '# %s - %s' % (title, row)
    variants = {
        'canonical': '%s\n\nTask: %s\nStarted: %s\n' % (h1, row, started),
        'reordered': 'Started: %s\nTask: %s\n\n%s\n' % (started, row, h1),
        'aliases': '%s\n\nRow: %s\nStarted at: %s\n' % (h1, row, started),
        'aliases2': '%s\n\nStart: %s\nTask id: %s\n' % (h1, started, row),
        'em-dash': '# %s \u2014 %s\nTask: %s\nStarted: %s\n' % (title, row, row, started),
        'no-task-line': '%s\n\nStarted: %s\n' % (h1, started),
        'case': '%s\nTASK: %s\nSTARTED: %s\n' % (h1, row, started),
        'body-mention': '%s\nTask: %s\nStarted: %s\n\n## Body\n\nRow: other-row\n' % (
            h1, row, started),
    }
    for name, text in variants.items():
        try:
            got = parse_note_text(text)
        except NoteFieldsError as exc:
            fails.append('%s: refused (%s)' % (name, exc))
            continue
        if got != expect:
            fails.append('%s: %r != %r' % (name, got, expect))

    # The title keeps interior separators and drops only the suffix.
    got = parse_note_text('# A - B - %s\nTask: %s\nStarted: %s\n' % (row, row, started))
    if got['title'] != 'A - B':
        fails.append('interior separator title parsed as %r' % got['title'])

    # Disagreement between field line and H1 suffix refuses, naming both ids.
    try:
        parse_note_text('# some title - row-one\nTask: row-two\nStarted: %s\n' % started)
        fails.append('disagreeing H1 suffix and Task line did not refuse')
    except NoteFieldsError as exc:
        if 'row-one' not in str(exc) or 'row-two' not in str(exc):
            fails.append('disagreement refusal does not name both ids: %s' % exc)

    # Disagreement between two field lines refuses too.
    try:
        parse_note_text('# t - row-one\nTask: row-one\nRow: row-two\nStarted: %s\n' % started)
        fails.append('disagreeing Task and Row lines did not refuse')
    except NoteFieldsError as exc:
        if 'row-one' not in str(exc) or 'row-two' not in str(exc):
            fails.append('field disagreement refusal does not name both ids: %s' % exc)

    # Missing pieces refuse by name.
    for label, text, word in (
        ('missing started', '%s\nTask: %s\n' % (h1, row), 'started'),
        ('missing row', '# %s\nStarted: %s\n' % (title, started), 'row'),
        ('missing title', 'Task: %s\nStarted: %s\n' % (row, started), 'title'),
    ):
        try:
            parse_note_text(text)
            fails.append('%s did not refuse' % label)
        except NoteFieldsError as exc:
            if word not in str(exc).lower():
                fails.append('%s refusal does not name %r: %s' % (label, word, exc))
    try:
        parse_note_file(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'no-such-note.txt'))
        fails.append('missing file did not refuse')
    except NoteFieldsError as exc:
        if 'no-such-note.txt' not in str(exc):
            fails.append('missing-file refusal does not name the file: %s' % exc)

    if fails:
        for f in fails:
            print('selftest FAIL: %s' % f, file=sys.stderr)
        return 1
    print('note-fields: selftest ok (%d variants, refusal and missing-field checks)' % len(variants))
    return 0


def main():
    ap = argparse.ArgumentParser(description='Parse a worker handoff note header.')
    ap.add_argument('--note', metavar='FILE', help='note file to parse')
    ap.add_argument('--json', action='store_true', help='print {row, title, started} as JSON')
    ap.add_argument('--selftest', action='store_true', help='run built-in checks')
    args = ap.parse_args()

    if args.selftest:
        return selftest()
    if not args.note:
        ap.error('one of --note FILE or --selftest is required')
    try:
        fields = parse_note_file(args.note)
    except NoteFieldsError as exc:
        print('note-fields: %s' % exc, file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(fields))
    else:
        print('row: %s' % fields['row'])
        print('title: %s' % fields['title'])
        print('started: %s' % fields['started'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
