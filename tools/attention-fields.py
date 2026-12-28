#!/usr/bin/env python3
"""Attention fields for one harness-compare attempt: interruptions counted from its transcript, and post-hoc
review minutes read from a hand-recorded sidecar.

`tools/compare-attention-metrics.py` reads `interruptions` and `review_minutes` from each `kind: attempt` record,
but nothing wrote them. This module is where the two numbers come from, stdlib only:

  interruptions - the number of LINES in an attempt's transcript matching the prompt-marker regex
      (?i)\\b(approve|approval|allow this command|permission request)\\b
      An existing transcript with no matching line measures 0. A missing transcript is a named refusal and
      never 0, because nothing was counted.

  review_minutes - minutes a person spent reviewing that attempt's diff afterwards, read from a hand-recorded
      sidecar JSON object keyed `<harness>/<task>/s<session>` (e.g. {"omp/caps-gate/s1": 4.5}). An absent key
      prints JSON null naming the key, never an invented 0. A missing sidecar file is a named refusal.

`tools/harness-compare.py` loads this module for `--interruptions <transcript>` over each session transcript it
writes and for `--review-minutes <sidecar.json> --key <harness/task/session>`.

Usage:
  python tools/attention-fields.py --selftest
  python tools/attention-fields.py --interruptions <transcript>
  python tools/attention-fields.py --review-minutes <sidecar.json> --key <harness/task/session>
"""
import argparse
import json
import os
import re
import sys
import tempfile

# The documented prompt markers: a line naming an approval / permission prompt or a check-in.
PROMPT_MARKERS = r'(?i)\b(approve|approval|allow this command|permission request)\b'
PROMPT_RE = re.compile(PROMPT_MARKERS)


class AttentionError(Exception):
    """A named refusal: the transcript or sidecar was missing or malformed."""


def count_interruptions(path):
    """Number of lines in the transcript matching PROMPT_RE; raises AttentionError naming the file when absent."""
    if not path or not os.path.isfile(path):
        raise AttentionError('transcript not found: %s' % path)
    count = 0
    with open(path, encoding='utf-8', errors='replace') as fh:
        for line in fh:
            if PROMPT_RE.search(line):
                count += 1
    return count


def load_sidecar(path):
    """The sidecar's key -> minutes mapping; raises AttentionError naming the file when missing or malformed."""
    if not path or not os.path.isfile(path):
        raise AttentionError('review-minutes sidecar not found: %s' % path)
    try:
        with open(path, encoding='utf-8') as fh:
            data = json.load(fh)
    except ValueError as exc:
        raise AttentionError('review-minutes sidecar is not JSON: %s (%s)' % (path, exc))
    if not isinstance(data, dict):
        raise AttentionError('review-minutes sidecar is not a JSON object: %s' % path)
    for key, value in data.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            raise AttentionError('review-minutes sidecar value for %r is not a non-negative number: %s'
                                 % (key, path))
    return data


def review_minutes(path, key):
    """The sidecar's minutes for key, or None when no sidecar was given or the key is absent (never 0)."""
    if not path:
        return None
    data = load_sidecar(path)
    if key not in data:
        return None
    return data[key]


def _fmt(value):
    return 'null' if value is None else json.dumps(value)


def selftest():
    fails = []
    with tempfile.TemporaryDirectory(prefix='attention-fields-selftest-') as td:
        none_path = os.path.join(td, 'none.txt')
        with open(none_path, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('plain model output\nno interaction\n')
        one_path = os.path.join(td, 'one.txt')
        with open(one_path, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('hello\nApprove running `cargo test`? [y/N]\nbuild ok\n')
        three_path = os.path.join(td, 'three.txt')
        with open(three_path, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('Approve x\nAllow this command? (y/n)\napproval required\nno prompt here\n')
        counts = [(none_path, 0), (one_path, 1), (three_path, 3)]
        for path, expect in counts:
            got = count_interruptions(path)
            if got != expect:
                fails.append('count_interruptions(%s) = %r, expected %d'
                             % (os.path.basename(path), got, expect))
        missing = os.path.join(td, 'absent.txt')
        try:
            count_interruptions(missing)
            fails.append('a missing transcript returned a count instead of refusing')
        except AttentionError as exc:
            if 'absent.txt' not in str(exc):
                fails.append('missing-transcript refusal does not name the file: %s' % exc)
        sidecar = os.path.join(td, 'review.json')
        with open(sidecar, 'w', encoding='utf-8', newline='\n') as fh:
            json.dump({'omp/task-a/s1': 4.5, 'codex/task-b/s2': 12}, fh)
        got = review_minutes(sidecar, 'omp/task-a/s1')
        if got != 4.5:
            fails.append('review_minutes for a present key is %r, not 4.5' % got)
        got = review_minutes(sidecar, 'omp/missing/s1')
        if got is not None:
            fails.append('review_minutes for an absent key is %r, not None' % got)
        if review_minutes(None, 'omp/task-a/s1') is not None:
            fails.append('review_minutes with no sidecar gave a number instead of None')
        bad = os.path.join(td, 'bad.json')
        with open(bad, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('not json')
        try:
            load_sidecar(bad)
            fails.append('a malformed sidecar was accepted')
        except AttentionError as exc:
            if 'bad.json' not in str(exc):
                fails.append('malformed-sidecar refusal does not name the file: %s' % exc)
        shown_interruptions = count_interruptions(three_path)
        shown_review = review_minutes(sidecar, 'omp/task-a/s1')
    print('attention-fields: selftest %s' % ('ok' if not fails else 'FAIL'))
    print('interruptions=%s review_minutes=%s' % (_fmt(shown_interruptions), _fmt(shown_review)))
    for fail in fails:
        print('  FAIL ' + fail)
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description='Attention fields from one attempt transcript and a review sidecar.')
    ap.add_argument('--selftest', action='store_true', help='run the synthetic selftest and exit')
    ap.add_argument('--interruptions', metavar='TRANSCRIPT',
                    help='count the lines matching the prompt-marker regex in one transcript')
    ap.add_argument('--review-minutes', metavar='SIDECAR',
                    help='read one key from the hand-recorded review-minutes sidecar JSON')
    ap.add_argument('--key', metavar='HARNESS/TASK/SESSION', help='the sidecar key to look up')
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.interruptions is not None:
        try:
            count = count_interruptions(a.interruptions)
        except AttentionError as exc:
            sys.stderr.write('attention-fields: %s\n' % exc)
            return 2
        print(json.dumps(count))
        return 0
    if a.review_minutes is not None:
        if not a.key:
            ap.error('--review-minutes needs --key <harness/task/session>')
        try:
            data = load_sidecar(a.review_minutes)
        except AttentionError as exc:
            sys.stderr.write('attention-fields: %s\n' % exc)
            return 2
        if a.key not in data:
            sys.stderr.write('attention-fields: key %r not in sidecar %s - not captured\n'
                             % (a.key, a.review_minutes))
            print('null')
            return 0
        print(json.dumps(data[a.key]))
        return 0
    ap.error('give --selftest, --interruptions <transcript>, or --review-minutes <sidecar.json> --key <key>')


if __name__ == '__main__':
    sys.exit(main())
