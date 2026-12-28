#!/usr/bin/env python3
"""Measure the supervisor envelope: how many plan rows the ledger actually had live at once.

logs/plan-state.db keeps one row per task with status, claimed, finished and updated stamps and no
event history, so concurrency is reconstructed from the stamps: a row with a `claimed` stamp is an
interval from claimed to finished (done/blocked) or to updated / now (still open, status='running').
A sweep over the interval endpoints counts how many intervals overlap at each instant; touching
endpoints are not concurrent (half-open intervals, ends sorted before starts).

`claimed` is written at minute precision in the live ledger while `finished` and `updated` carry
seconds, so the sweep value is an upper bound: a row claimed at HH:MM may have started at any
second of that minute. The report prints both the plain sweep and the sweep with minute-truncated
claims taken at the end of their minute.

The declared policy cap (AGENTS.md): at most two unattended workers. This tool only measures and
prints the cap beside the measurement; it reads the ledger read-only and changes no policy.

Usage:
  tools/supervisor-envelope.py --repo [ROOT]   measure ROOT/logs/plan-state.db
  tools/supervisor-envelope.py --selftest      check the sweep against synthetic ledger fixtures
"""
import argparse
import datetime
import os
import sqlite3
import sys
import tempfile

DECLARED_CAP = 2
STAMP_FORMATS = ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M', '%Y-%m-%dT%H:%M:%S')
MINUTE_PRECISION_TAIL = 59

SCHEMA = """create table plan_rows (
    id             text primary key,
    status         text not null default 'pending',
    owner          text,
    claimed        text,
    finished       text,
    updated        text
)"""


def parse_stamp(text):
    """Return (datetime or None, minute_truncated)."""
    if text is None:
        return None, False
    s = str(text).strip()
    if not s:
        return None, False
    for fmt in STAMP_FORMATS:
        try:
            return datetime.datetime.strptime(s, fmt), len(s) == 16
        except ValueError:
            continue
    return None, False


def intervals(rows, now=None):
    """Build one (start, end, id, minute_truncated) interval per row that carries a claimed stamp.

    Rows without a claimed stamp (pending, or history predating the stamp) are counted as skipped.
    """
    out = []
    skipped = 0
    for rid, status, claimed, finished, updated in rows:
        start, trunc = parse_stamp(claimed)
        if start is None:
            skipped += 1
            continue
        end, _ = parse_stamp(finished)
        if end is None:
            end, _ = parse_stamp(updated)
        if end is None:
            end = now or datetime.datetime.now()
        if end < start:
            skipped += 1
            continue
        out.append((start, end, rid, trunc))
    return out, skipped


def sweep(ivs, shift_minute_claims=0):
    """Return (max concurrent, instant it was first reached) for a list of intervals."""
    events = []
    for start, end, _rid, trunc in ivs:
        if shift_minute_claims and trunc:
            start = start + datetime.timedelta(seconds=shift_minute_claims)
        if end <= start:
            continue
        events.append((start, 1))
        events.append((end, -1))
    # ends (-1) sort before starts (+1) at the same instant: touching intervals do not overlap
    events.sort(key=lambda e: (e[0], e[1]))
    cur = 0
    best = 0
    when = None
    for t, delta in events:
        cur += delta
        if cur > best:
            best = cur
            when = t
    return best, when


def read_rows(db):
    uri = 'file:%s?mode=ro' % db.replace('\\', '/')
    conn = sqlite3.connect(uri, uri=True)
    try:
        return conn.execute(
            'select id, status, claimed, finished, updated from plan_rows').fetchall()
    finally:
        conn.close()


def report(db, now=None):
    lines = []
    if not os.path.isfile(db):
        lines.append('ledger: %s (absent)' % db)
        lines.append('running now: 0 (no ledger to count)')
        lines.append('declared cap: %d' % DECLARED_CAP)
        lines.append('max concurrent seen: 0 (no ledger to measure)')
        return lines
    rows = read_rows(db)
    ivs, skipped = intervals(rows, now=now)
    running = sum(1 for r in rows if (r[1] or '') == 'running')
    mx, when = sweep(ivs)
    strict, _ = sweep(ivs, shift_minute_claims=MINUTE_PRECISION_TAIL)
    truncated = sum(1 for _a, _b, _i, t in ivs if t)
    lines.append('ledger: %s' % db)
    lines.append('rows: %d (%d with a claimed interval, %d without a claimed stamp)'
                 % (len(rows), len(ivs), skipped))
    lines.append('running now: %d' % running)
    lines.append('declared cap: %d' % DECLARED_CAP)
    if mx:
        lines.append('max concurrent seen: %d at %s (upper bound: %d claimed stamps are minute-truncated)'
                     % (mx, when.strftime('%Y-%m-%d %H:%M:%S'), truncated))
        lines.append('max concurrent with minute-truncated claims taken at the end of their minute: %d'
                     % strict)
        verdict = 'within' if mx <= DECLARED_CAP else 'above'
        lines.append('envelope: max %d %s declared cap %d (%s)' % (mx, '<=' if verdict == 'within' else '>', DECLARED_CAP, verdict))
    else:
        lines.append('max concurrent seen: 0 (no row carries a claimed interval)')
    return lines


def selftest():
    checks = []

    def check(name, got, want):
        ok = got == want
        checks.append(ok)
        print('%s %s got=%r want=%r' % ('PASS' if ok else 'FAIL', name, got, want))

    rows = [
        # a runs 10:00-10:30 (claimed minute-truncated, finished with seconds)
        ('a', 'done', '2026-01-01 10:00', '2026-01-01 10:30:00', '2026-01-01 10:30:00'),
        # b ends at the minute c is claimed: touching endpoints, not concurrent
        ('b', 'done', '2026-01-01 10:10', '2026-01-01 10:20:00', '2026-01-01 10:20:00'),
        ('c', 'done', '2026-01-01 10:20', '2026-01-01 10:40:00', '2026-01-01 10:40:00'),
        ('d', 'done', '2026-01-01 10:40', '2026-01-01 11:00:00', '2026-01-01 11:00:00'),
        # two rows still running; their updated stamp is their open end
        ('e', 'running', '2026-01-01 10:50', None, '2026-01-01 11:00:00'),
        ('f', 'running', '2026-01-01 10:55', None, '2026-01-01 11:00:00'),
        # a pending row has no claimed stamp and no interval
        ('g', 'pending', None, None, '2026-01-01 10:55:00'),
        # x finished 20 s past 09:10 and y was claimed at 09:10: they overlap only because the
        # claimed stamp is minute-truncated
        ('x', 'done', '2026-01-01 09:00', '2026-01-01 09:10:20', '2026-01-01 09:10:20'),
        ('y', 'done', '2026-01-01 09:10', '2026-01-01 09:15:00', '2026-01-01 09:15:00'),
    ]
    ivs, skipped = intervals(rows, now=datetime.datetime(2026, 1, 1, 12, 0, 0))
    check('a pending row without a claimed stamp is skipped, the other eight have intervals',
          (len(ivs), skipped), (8, 1))
    check('running rows end at their updated stamp',
          next((b for a, b, rid, _t in ivs if rid == 'f'), None),
          datetime.datetime(2026, 1, 1, 11, 0, 0))
    check('a minute-precision claimed stamp ("2026-01-01 10:20") is marked truncated',
          next(t for a, b, rid, t in ivs if rid == 'c'), True)
    z = ('z', 'done', '2026-01-01 12:00:00', '2026-01-01 12:05:00', '2026-01-01 12:05:00')
    zi, _ = intervals([z])
    check('a second-precision claimed stamp is not minute-truncated', zi[0][3], False)

    full = sweep(ivs)
    check('fixture max concurrency is 3 when d, e and f are live together',
          full, (3, datetime.datetime(2026, 1, 1, 10, 55, 0)))
    touching = sweep([iv for iv in ivs if iv[2] in ('b', 'c')])
    check('rows whose intervals touch at 10:20 are not concurrent', touching[0], 1)
    pair = [iv for iv in ivs if iv[2] in ('x', 'y')]
    check('truncation artifact pair overlaps under the plain sweep',
          sweep(pair), (2, datetime.datetime(2026, 1, 1, 9, 10, 0)))
    check('and stops overlapping once the truncated claim is taken at the minute end',
          sweep(pair, shift_minute_claims=MINUTE_PRECISION_TAIL)[0], 1)

    with tempfile.TemporaryDirectory() as tmp:
        db = os.path.join(tmp, 'logs', 'plan-state.db')
        os.makedirs(os.path.dirname(db), exist_ok=True)
        conn = sqlite3.connect(db)
        try:
            conn.execute(SCHEMA)
            conn.executemany(
                'insert into plan_rows (id, status, claimed, finished, updated) values (?,?,?,?,?)',
                rows)
            conn.commit()
        finally:
            conn.close()
        lines = report(db, now=datetime.datetime(2026, 1, 1, 12, 0, 0))
        text = '\n'.join(lines)
        check('report prints the running count from the fixture', 'running now: 2' in text, True)
        check('report prints the declared cap 2', 'declared cap: 2' in text, True)
        check('report prints the measured max concurrency and the instant',
              'max concurrent seen: 3 at 2026-01-01 10:55:00' in text, True)
        missing = report(os.path.join(tmp, 'no-ledger-here', 'logs', 'plan-state.db'))
        mtext = '\n'.join(missing)
        check('a missing ledger reports absent and still names the declared cap 2',
              ('(absent)' in mtext and 'declared cap: 2' in mtext and 'running now: 0' in mtext),
              True)

    failed = checks.count(False)
    print('selftest: %d checks, %d failed' % (len(checks), failed))
    if failed:
        print('selftest: FAIL')
        return 1
    print('selftest: OK - max_concurrent=3 at 2026-01-01 10:55:00 from a synthetic ledger fixture, declared cap 2')
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='Measure the ledger supervisor envelope (read-only).')
    ap.add_argument('--repo', nargs='?', const='.', default=None,
                    help='repository root holding logs/plan-state.db (default: this tree)')
    ap.add_argument('--selftest', action='store_true', help='check the sweep against a synthetic fixture')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    root = os.path.abspath(a.repo if a.repo is not None else
                           os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    db = os.path.join(root, 'logs', 'plan-state.db')
    for line in report(db):
        print(line)
    return 0


if __name__ == '__main__':
    sys.exit(main())
