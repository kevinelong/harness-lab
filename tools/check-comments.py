#!/usr/bin/env python3
"""Gate: a cached comment record still holds the low-liked tail, not just the popular head.

Built 2026-12-05. tools/watch-later-harvest/harvest.py now takes every comment yt-dlp returns, but nothing looked
at the shape of what it kept. A popularity filter - yt-dlp's top-sorted page, or any later re-rank - returns a
record with the right count and plausible rows while holding only the comments people already liked. The
correction this lab harvests comments for ("manager: same 85%, 60% longer") is usually a low-liked reply, so a
top-only record loses the reason the comments are kept without saying so.

Counting rows cannot see that; the distribution can. Every record must hold at least one comment at or below
LOW_BAND_LIKES likes. Measured 2026-12-05 on the two cached records: full fetches bottom out at 0 likes (medians
0 and 1; 16 of 26 and 35 of 99 rows at 0), while the 20 most-liked comments of the same video bottom out at 5
(median 9). A band of 2 sits between the two, so a top-20 page fails and a real fetch passes.

Usage:
  python tools/check-comments.py                  # every comments/*.jsonl under %LOCALAPPDATA%\\omp\\watch-later
  python tools/check-comments.py FILE_OR_DIR ...  # explicit JSONL files, or directories searched for *.jsonl
  python tools/check-comments.py --selftest       # built-in cases; exit 0 only when every one behaves

Exit: 0 every judged record holds the tail (or there is nothing to check, or every record was skipped for
too few rows); 1 a judged record is top-only, malformed, empty or carries no numeric like counts; 2 a path
does not exist. A record with fewer than MIN_ROWS rows is reported as skipped and is never counted in the
checked total, and a run that judged no record says so instead of printing ok.
"""
import argparse
import json
import os
import statistics
import subprocess
import sys
import tempfile

# A record must reach at or below this many likes. Measured 2026-12-05: real fetches reach 0, the top-20 head of
# the best-engaged cached video reaches only 5, so 2 separates them. --selftest pins both sides of the boundary.
LOW_BAND_LIKES = 2
# A one- or two-row record cannot show a distribution; it is announced and skipped rather than failed.
MIN_ROWS = 3


def cache_dir():
    base = os.environ.get('LOCALAPPDATA') or os.path.expanduser('~/.local/share')
    return os.path.join(base, 'omp', 'watch-later', 'comments')


def like_number(value):
    """A like count as a number, or None when the row does not carry one (null, missing, text)."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        s = value.strip().replace(',', '')
        try:
            return int(s)
        except ValueError:
            try:
                return float(s)
            except ValueError:
                return None
    return None


def fmt(number):
    return str(int(number)) if float(number).is_integer() else ('%.1f' % number)


def read_record(path):
    """Rows and per-line problems; a malformed line is a problem, never silently skipped."""
    rows, problems = [], []
    try:
        with open(path, encoding='utf-8') as f:
            for n, line in enumerate(f, 1):
                s = line.strip()
                if not s:
                    continue
                try:
                    obj = json.loads(s)
                except json.JSONDecodeError as e:
                    problems.append('line %d: not JSON (%s)' % (n, e.msg))
                    continue
                if not isinstance(obj, dict):
                    problems.append('line %d: not a JSON object' % n)
                    continue
                rows.append(obj)
    except UnicodeDecodeError as e:
        problems.append('not UTF-8 (%s)' % e)
    except OSError as e:
        problems.append(str(e))
    return rows, problems


def judge_record(path):
    """(ok, judged, lines): one verdict per record, with the distribution that produced it.

    judged is False only when the record was skipped for fewer than MIN_ROWS rows: a skip is not a verdict,
    so it is reported apart and never counted as checked.
    """
    name = os.path.abspath(path)
    rows, problems = read_record(path)
    if problems:
        return False, True, ['FAIL %s: %s' % (name, p) for p in problems]
    if not rows:
        return False, True, ['FAIL %s: empty record - it proves nothing about the distribution' % name]
    if len(rows) < MIN_ROWS:
        return True, False, ['skip %s: %d row(s) < %d - too few to judge a distribution' % (name, len(rows), MIN_ROWS)]
    known = [x for x in (like_number(r.get('likes')) for r in rows) if x is not None]
    unknown = len(rows) - len(known)
    if not known:
        return False, True, ['FAIL %s: no numeric like counts in %d row(s) - the tail cannot be shown' % (name, len(rows))]
    low = min(known)
    median = statistics.median(known)
    at_band = sum(1 for x in known if x <= LOW_BAND_LIKES)
    head = 'rows=%d unknown_likes=%d min=%s median=%s at_or_below_%d=%d' % (
        len(rows), unknown, fmt(low), fmt(median), LOW_BAND_LIKES, at_band)
    if low <= LOW_BAND_LIKES:
        return True, True, ['ok   %s: %s' % (name, head)]
    return False, True, ['FAIL %s: %s - every like count is above %d, so the record holds only the popular head'
                         % (name, head, LOW_BAND_LIKES)]


def expand(paths):
    """Files to judge, from explicit files and directories; (files, missing)."""
    files, missing = [], []
    for p in paths:
        if os.path.isdir(p):
            found = sorted(os.path.join(p, f) for f in os.listdir(p) if f.lower().endswith('.jsonl'))
            files.extend(found)
        elif os.path.exists(p):
            files.append(p)
        else:
            missing.append(p)
    return files, missing


def run(paths):
    if not paths:
        d = cache_dir()
        if not os.path.isdir(d):
            print('check-comments: no comment cache at %s - nothing to check' % d)
            return 0
        paths = [d]
    files, missing = expand(paths)
    for p in missing:
        print('check-comments: %s: no such file or directory' % p, file=sys.stderr)
    if missing:
        return 2
    if not files:
        print('check-comments: no *.jsonl record under %s - nothing to check' % ', '.join(
            os.path.abspath(p) for p in paths))
        return 0
    bad = 0
    checked = 0
    skipped = 0
    for p in files:
        ok, judged, lines = judge_record(p)
        for line in lines:
            print(line)
        if judged:
            checked += 1
        else:
            skipped += 1
        if not ok:
            bad += 1
    print('check-comments: %d record(s) checked, %d skipped under %s' % (checked, skipped, ', '.join(
        os.path.abspath(p) for p in paths)))
    if bad:
        print('check-comments: %d record(s) do not hold a low-liked tail' % bad)
        return 1
    if checked == 0:
        print('check-comments: nothing judged - every record was skipped (fewer than %d rows)' % MIN_ROWS)
        return 0
    print('check-comments: ok')
    return 0


def run_cli(args, env_extra=None):
    env = dict(os.environ)
    if env_extra:
        env.update(env_extra)
    proc = subprocess.run([sys.executable, os.path.abspath(__file__)] + args,
                          capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    return proc.returncode, (proc.stdout or '') + (proc.stderr or '')


def write_jsonl(path, rows):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        for r in rows:
            f.write(json.dumps(r) + '\n')


def selftest():
    """Exercise both verdicts through the real CLI, so exit codes are what is proved."""
    cases = []

    def case(name, args, want_code, want=(), reject=()):
        code, out = run_cli(args, env_extra=None)
        problems = []
        if code != want_code:
            problems.append('exit %s, wanted %s' % (code, want_code))
        for s in want:
            if s not in out:
                problems.append('output lacks %r' % s)
        for s in reject:
            if s in out:
                problems.append('output carries %r' % s)
        cases.append((name, code, out, problems))

    with tempfile.TemporaryDirectory(prefix='check-comments-') as tmp:
        good = os.path.join(tmp, 'good.jsonl')
        write_jsonl(good, [
            {'id': 'a', 'parent': 'root', 'likes': 680},
            {'id': 'b', 'parent': 'root', 'likes': 12},
            {'id': 'c', 'parent': 'a', 'likes': 3},
            {'id': 'd', 'parent': 'a', 'likes': 0},
            {'id': 'e', 'parent': 'b', 'likes': 1},
        ])
        case('healthy record', [good], 0, ('ok   ', 'median=3', 'check-comments: ok'))

        # The measured top-20 head of ps-VCoIo_FQ: everything above the low band, so a popularity filter passed off
        # as the record cannot return silently.
        head = os.path.join(tmp, 'head.jsonl')
        write_jsonl(head, [{'id': str(i), 'likes': n} for i, n in enumerate(
            [38, 28, 27, 22, 17, 15, 13, 10, 10, 10, 8, 8, 8, 7, 7, 6, 6, 6, 6, 5])])
        case('top-20 head only', [head], 1, ('popular head', 'min=5', 'median=9'))

        at_band = os.path.join(tmp, 'at-band.jsonl')
        write_jsonl(at_band, [{'likes': 2}, {'likes': 9}, {'likes': 9}])
        case('min exactly at the band', [at_band], 0, ('at_or_below_2=1',))

        above_band = os.path.join(tmp, 'above-band.jsonl')
        write_jsonl(above_band, [{'likes': 3}, {'likes': 9}, {'likes': 9}])
        case('min one above the band', [above_band], 1, ('min=3',))

        nulls = os.path.join(tmp, 'nulls.jsonl')
        write_jsonl(nulls, [{'likes': None}, {'likes': 40}, {'likes': 41}, {'likes': 42}])
        case('null likes do not count as low', [nulls], 1, ('unknown_likes=1', 'min=40'))

        all_null = os.path.join(tmp, 'all-null.jsonl')
        write_jsonl(all_null, [{'likes': None}, {'likes': None}, {'likes': None}])
        case('no numeric likes', [all_null], 1, ('no numeric like counts',))

        text_likes = os.path.join(tmp, 'text-likes.jsonl')
        write_jsonl(text_likes, [{'likes': '0'}, {'likes': '7'}, {'likes': '12'}])
        case('numeric strings are like counts', [text_likes], 0, ('min=0',))

        few = os.path.join(tmp, 'few.jsonl')
        write_jsonl(few, [{'likes': 500}, {'likes': 600}])
        case('two rows are skipped, not checked', [few], 0,
             ('too few to judge', '0 record(s) checked, 1 skipped under', 'nothing judged'),
             ('check-comments: ok',))

        empty = os.path.join(tmp, 'empty.jsonl')
        open(empty, 'w', encoding='utf-8').close()
        case('empty record', [empty], 1, ('empty record',))

        broken = os.path.join(tmp, 'broken.jsonl')
        with open(broken, 'w', encoding='utf-8') as f:
            f.write('{"likes": 0}\n{"likes": 5\n')
        case('malformed line', [broken], 1, ('line 2: not JSON',))

        mixed = os.path.join(tmp, 'mixed')
        os.makedirs(mixed)
        copytree_good = os.path.join(mixed, 'good.jsonl')
        copytree_bad = os.path.join(mixed, 'head.jsonl')
        write_jsonl(copytree_good, [{'likes': 0}, {'likes': 4}, {'likes': 9}])
        write_jsonl(copytree_bad, [{'likes': 30}, {'likes': 40}, {'likes': 50}])
        case('a directory fails on its bad record', [mixed], 1,
             ('head.jsonl: rows=3', 'do not hold a low-liked tail'))

        mixed_skip = os.path.join(tmp, 'mixed-skip')
        os.makedirs(mixed_skip)
        write_jsonl(os.path.join(mixed_skip, 'healthy.jsonl'), [{'likes': 0}, {'likes': 4}, {'likes': 9}])
        write_jsonl(os.path.join(mixed_skip, 'two.jsonl'), [{'likes': 500}, {'likes': 600}])
        case('a healthy record beside a skipped one', [mixed_skip], 0,
             ('1 record(s) checked, 1 skipped under', 'check-comments: ok'),
             ('nothing judged',))

        case('missing path', [os.path.join(tmp, 'nope.jsonl')], 2, ('no such file or directory',))

        empty_state = os.path.join(tmp, 'state')
        os.makedirs(empty_state)
        code, out = run_cli([], env_extra={'LOCALAPPDATA': empty_state})
        problems = []
        if code != 0:
            problems.append('exit %s, wanted 0' % code)
        if 'nothing to check' not in out:
            problems.append('output lacks %r' % 'nothing to check')
        cases.append(('default mode with no cache', code, out, problems))

    failed = [c for c in cases if c[3]]
    for name, code, _out, problems in cases:
        print('%s %-36s exit=%d%s' % ('ok  ' if not problems else 'FAIL', name, code,
                                      '' if not problems else '  ' + '; '.join(problems)))
    if failed:
        for name, _code, out, _problems in failed:
            print('--- %s ---' % name)
            print(out.rstrip())
        print('check-comments: selftest FAILED (%d of %d cases)' % (len(failed), len(cases)))
        return 1
    print('check-comments: selftest ok (%d cases)' % len(cases))
    return 0


def main():
    ap = argparse.ArgumentParser(description='Prove a cached comment record holds low-liked comments, not only the head.')
    ap.add_argument('paths', nargs='*', help='JSONL record(s) or directories to search for *.jsonl')
    ap.add_argument('--selftest', action='store_true', help='run the built-in cases and exit 0 only if all behave')
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
    sys.exit(run(a.paths))


if __name__ == '__main__':
    main()
