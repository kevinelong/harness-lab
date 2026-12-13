#!/usr/bin/env python3
"""A gate claim in the docs must name the date and the evidence path it rests on.

A green gate proven six weeks ago renders exactly like one proven this morning, and a prose
claim ("the gate exits 0") cannot be re-run by a reader. This checker makes the claim itself
machine-readable, so the date and the record it cites are part of the claim, not a nearby
paragraph that may have moved.

Convention - one claim per line, in any *.md under --root:

    CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-04 | evidence: docs/evidence/<run>.md

  * the line starts with the word CLAIM (after optional blockquote/list markers);
  * fields are pipe-separated `name: value`; `gate`, `date` and `evidence` are required;
  * `date` is a real calendar date (YYYY-MM-DD);
  * `evidence` is a path relative to the root; it must stay inside the root, exist, be
    non-empty, and itself contain the claim's date - a path that never mentions the date
    it is cited for does not substantiate it.

Anything that merely mentions a gate without the CLAIM marker is prose and is left alone;
so is anything inside a fenced code block, where the marker is a syntax example rather than a
claim. This checker judges claims that were written to be judged, not the whole repository.

Non-vacuity: every run also seeds temporary trees and requires the checker, run as a
subprocess, to exit 1 on each red shape - a claim with no date, a claim whose evidence file is
absent, a dated claim whose evidence never states that date, an impossible calendar date, and a
tree whose only CLAIM sits inside a fenced block (zero marked claims) - and to exit 0 on one
complete claim whose evidence is scanned. A checker that has never been shown a violation is
green over nothing (README rule 7).

Usage: python tools/check-claims.py [--root .] [--no-selftest]
Exit 0 when every marked claim is complete; 1 otherwise, naming each failure.
"""
import argparse
import datetime
import os
import re
import subprocess
import sys
import tempfile

MARKER = re.compile(r'^\s*(?:[>*+-]\s*)*CLAIM\b(.*)$')
FIELD = re.compile(r'^([A-Za-z][A-Za-z-]*)\s*:\s*(.*)$')
REQUIRED = ('gate', 'date', 'evidence')
KNOWN = set(REQUIRED) | {'note'}
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')


def claims_in(root):
    """Yield (relpath, line number, fields, problem) for every CLAIM line under root."""
    for base, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules')]
        for name in sorted(files):
            if not name.lower().endswith('.md'):
                continue
            path = os.path.join(base, name)
            rel = os.path.relpath(path, root)
            try:
                text = open(path, encoding='utf-8').read()
            except (UnicodeDecodeError, OSError):
                continue  # check-docs owns readability; this checker owns claims.
            fenced = False
            for number, line in enumerate(text.splitlines(), 1):
                stripped = line.strip()
                if stripped.startswith('```') or stripped.startswith('~~~'):
                    fenced = not fenced
                    continue
                if fenced:
                    continue  # a syntax example is not a claim
                m = MARKER.match(line)
                if not m:
                    continue
                fields, problem = {}, None
                for part in m.group(1).split('|'):
                    part = part.strip()
                    if not part:
                        continue
                    f = FIELD.match(part)
                    if not f:
                        problem = 'field %r is not "name: value"' % part
                        break
                    key, value = f.group(1).lower(), f.group(2).strip()
                    if key not in KNOWN:
                        problem = 'unknown field %r (known: note, gate, date, evidence)' % key
                        break
                    if key in fields:
                        problem = 'field %r given twice' % key
                        break
                    fields[key] = value
                yield rel, number, fields, problem


def verify(rel, number, fields, problem, root):
    """Return a failure string, or None when the claim is complete and its evidence holds."""
    def fail(why):
        return '%s:%d: %s' % (rel, number, why)

    if problem:
        return fail(problem)
    missing = [k for k in REQUIRED if not fields.get(k)]
    if missing:
        return fail('claim has no %s (needs %s)' % (
            ' or '.join(missing), ', '.join('%s: ...' % k for k in REQUIRED)))
    raw = fields['date']
    if not DATE.match(raw):
        return fail('date %r is not YYYY-MM-DD' % raw)
    try:
        datetime.date.fromisoformat(raw)
    except ValueError:
        return fail('date %r is not a real calendar date' % raw)
    target = os.path.normpath(fields['evidence'].replace('\\', '/'))
    if os.path.isabs(target) or target == '..' or target.startswith('..' + os.sep):
        return fail('evidence %r leaves the root' % fields['evidence'])
    path = os.path.join(root, target)
    if not os.path.isfile(path):
        return fail('evidence %r does not exist' % fields['evidence'])
    try:
        body = open(path, encoding='utf-8', errors='replace').read()
    except OSError as e:
        return fail('evidence %r cannot be read (%s)' % (fields['evidence'], e))
    if not body.strip():
        return fail('evidence %r is empty' % fields['evidence'])
    if raw not in body:
        return fail('evidence %r does not contain the date %s' % (fields['evidence'], raw))
    return None


def scan(root):
    root = os.path.abspath(root)
    checked, failures = 0, []
    for rel, number, fields, problem in claims_in(root):
        checked += 1
        failure = verify(rel, number, fields, problem, root)
        if failure:
            failures.append(failure)
    return checked, failures


def selftest():
    """Seed every red shape and prove the CLI's exit code and message on it; prove one complete claim exits 0."""
    script = os.path.abspath(__file__)
    dated = 'CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-04 | evidence: run.md\n'
    run_ok = '# Run - 2026-12-04\n\npython tools/check-docs.py --root . exited 0.\n'
    run_undated = '# Run\n\npython tools/check-docs.py --root . exited 0.\n'
    # name, claim.md body, run.md body (None omits the file), wanted exit, text the output must name
    cases = (
        ('undated', 'CLAIM | gate: python tools/check-docs.py --root . exits 0 | evidence: run.md\n',
         run_ok, 1, 'no date'),
        ('missing-evidence', 'CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-04 | '
         'evidence: absent.md\n', run_ok, 1, 'does not exist'),
        ('evidence-without-date', dated, run_undated, 1, 'does not contain the date'),
        ('impossible-date', 'CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-02-30 | '
         'evidence: run.md\n', run_ok, 1, 'not a real calendar date'),
        ('fenced-claim', '```\n' + dated + '```\n', run_ok, 1, 'green over nothing'),
        ('complete', dated, run_ok, 0, '1 marked claim'),
    )
    with tempfile.TemporaryDirectory(prefix='check-claims-') as tmp:
        for name, body, run_body, _want, _text in cases:
            seed = os.path.join(tmp, name)
            os.mkdir(seed)
            open(os.path.join(seed, 'claim.md'), 'w', encoding='utf-8').write(body)
            if run_body is not None:
                open(os.path.join(seed, 'run.md'), 'w', encoding='utf-8').write(run_body)

        def run(name):
            return subprocess.run(
                [sys.executable, script, '--root', os.path.join(tmp, name), '--no-selftest'],
                capture_output=True, text=True, timeout=60)

        for name, _body, _run_body, want, text in cases:
            result = run(name)
            got = result.stdout + result.stderr
            if result.returncode != want or text not in got:
                print('check-claims: SELFTEST FAILED - the %s seed exited %s, wanted %s naming %r'
                      % (name, result.returncode, want, text))
                print(got.strip() or '(no output)')
                return False
    print('check-claims: selftest ok (%s)' % ', '.join(
        '%s -> exit %d' % (name, want) for name, _b, _r, want, _t in cases))
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument('--no-selftest', action='store_true', help=argparse.SUPPRESS)
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    if not a.no_selftest and not selftest():
        sys.exit(1)
    checked, failures = scan(root)
    if checked == 0:
        failures.append('no marked CLAIM line under %s - a claims gate over zero claims is green over nothing' % root)
    print('check-claims: %d marked claim(s) under %s' % (checked, root))
    for failure in failures:
        print('  FAIL ' + failure)
    if failures:
        sys.exit(1)
    print('check-claims: ok')


if __name__ == '__main__':
    main()
