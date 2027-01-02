#!/usr/bin/env python3
"""Gate for the-spec-checker-accepts-a-clean-fixture (2027-01-02).

Source: HARNESS-NEWS-2027-01-02 ranked shortlist 1 (ranked 1; measured in that scan
2027-01-02): TrustContrast, arXiv 2612.50113 (submitted 2026-12-31T09:20:17Z, read via
Agents Watch 2027-01-02) - a guard tuned to block attacks on multi-agent channels blocks
32.4% of safe handoffs on Llama-3.1-8B, and reasoning-first prompting raises attack escape
up to 3.75x; a bag-of-words shortcut scores 51.0% contrast-pair accuracy undebiased (21.6%
after debiasing), naive keyword filters 0.0%. Our tools/protocol-check.ps1 runs
tools/check-skills-spec.py against tools/fixtures/bad-skills every scan and requires a
non-zero exit, and has no clean tree it must accept: a checker that rejected every skill
passes that arm.

The contract read here is the row's contract:
  tools/fixtures/good-skills/good-alpha/SKILL.md and good-beta/SKILL.md: two valid skills
    (lowercase-hyphen name equal to its directory, description carrying 'Use when ...'
    inside the first 240 characters, body under 500 lines) that
    `python tools/check-skills-spec.py --root tools/fixtures/good-skills --json` accepts:
    exit 0, checked >= 2, errors empty.
  tools/protocol-check.ps1 gains a must-allow arm beside the bad-fixture arm: it runs the
    checker on tools/fixtures/good-skills (relative to -Repo) and prints
      Pass 'spec checker accepts the clean fixture (<n> skills, 0 errors)'
        when the checker exits 0 with errors empty and checked >= 2,
      Fail 'spec checker REJECTED the clean fixture: ...' otherwise, and
      Fail 'no must-allow fixture: a checker that rejects everything reads green on the
        known-bad fixture alone' when tools/fixtures/good-skills is missing.
    The known-bad fixture arm stays and still requires a non-zero exit on bad-skills.
  A throwaway repo built from tools/protocol-check.ps1, tools/check-skills-spec.py,
    tools/spec-baseline.txt and tools/fixtures/{good-skills,bad-skills} plus an empty
    notes/ directory and a dashboard.html carrying a 'Generated 2027-01-02' stamp:
      - exits 0 with ok true when -SpecRoot is a clean copy and the repo's own good-skills
        is clean;
      - exits 1 with a failure naming 'clean fixture' when only the repo's own
        tools/fixtures/good-skills is corrupted (good-alpha's name changed to a value that
        does not match its directory) while -SpecRoot stays clean;
      - exits 1 with a failure naming 'must-allow fixture' when good-skills is removed.
  docs/evidence/the-spec-checker-accepts-a-clean-fixture.md names the must-allow fixture.
  python tools/check-docs.py --root . still exits 0.

Fails at base: tools/fixtures/good-skills is absent and protocol-check.ps1 has no
clean-fixture arm. Offline: one throwaway tree, the local interpreter and powershell; no
network, no inference.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROTOCOL = os.path.join(REPO, 'tools', 'protocol-check.ps1')
SPEC = os.path.join(REPO, 'tools', 'check-skills-spec.py')
BASELINE = os.path.join(REPO, 'tools', 'spec-baseline.txt')
DOCS_CHECK = os.path.join(REPO, 'tools', 'check-docs.py')
EVIDENCE = os.path.join(REPO, 'docs', 'evidence',
                        'the-spec-checker-accepts-a-clean-fixture.md')
GOOD = os.path.join(REPO, 'tools', 'fixtures', 'good-skills')
BAD = os.path.join(REPO, 'tools', 'fixtures', 'bad-skills')
GOOD_ALPHA = os.path.join(GOOD, 'good-alpha', 'SKILL.md')
GOOD_BETA = os.path.join(GOOD, 'good-beta', 'SKILL.md')
STAMP = '2027-01-02'

CORRUPT_ALPHA = (
    '---\n'
    'name: good-alpha-bad\n'
    'description: Use when a gate needs a deliberately broken skill whose name does '
    'not match its directory.\n'
    '---\n\n'
    '# Corrupted gate fixture\n'
)

FAILS = []


def check(cond, msg):
    print(('PASS  ' if cond else 'FAIL  ') + msg)
    if not cond:
        FAILS.append(msg)


def run_spec(args):
    """Run the real checker and return (exit, parsed json or None, raw text)."""
    p = subprocess.run([sys.executable, SPEC] + args, capture_output=True, text=True)
    try:
        report = json.loads(p.stdout)
    except ValueError:
        report = None
    return p.returncode, report, (p.stdout + p.stderr)


def run_protocol(repo, spec_root):
    argv = ['powershell', '-NoProfile', '-File', PROTOCOL, '-Repo', repo, '-Json']
    if spec_root:
        argv += ['-SpecRoot', spec_root]
    p = subprocess.run(argv, capture_output=True, text=True, timeout=300)
    out = (p.stdout or '').strip()
    try:
        data = json.loads(out) if out else None
    except ValueError:
        data = None
    return p.returncode, data, out + '\n' + (p.stderr or '')


def build_repo(base):
    """A throwaway repo the protocol check can read: tools, fixtures, notes, dashboard."""
    repo = os.path.join(base, 'repo')
    os.makedirs(os.path.join(repo, 'tools', 'fixtures'))
    os.makedirs(os.path.join(repo, 'notes'))
    shutil.copy2(PROTOCOL, os.path.join(repo, 'tools', 'protocol-check.ps1'))
    shutil.copy2(SPEC, os.path.join(repo, 'tools', 'check-skills-spec.py'))
    shutil.copy2(BASELINE, os.path.join(repo, 'tools', 'spec-baseline.txt'))
    shutil.copytree(GOOD, os.path.join(repo, 'tools', 'fixtures', 'good-skills'))
    shutil.copytree(BAD, os.path.join(repo, 'tools', 'fixtures', 'bad-skills'))
    with open(os.path.join(repo, 'dashboard.html'), 'w', encoding='utf-8') as fh:
        fh.write('<html><!-- Generated %s --></html>\n' % STAMP)
    return repo


def failures_of(data):
    return list((data or {}).get('failures') or [])


def main():
    # 1. the must-allow fixture exists
    have_fixture = os.path.isfile(GOOD_ALPHA) and os.path.isfile(GOOD_BETA)
    check(have_fixture,
          'fixture tools/fixtures/good-skills holds good-alpha and good-beta')
    if not have_fixture:
        if os.path.isfile(SPEC):
            code, report, raw = run_spec(['--json', '--root', GOOD])
            check(report is not None and code == 0,
                  'clean fixture: checker exits 0 (got %s, %s)' % (code, raw.strip()[:160]))
        text = open(PROTOCOL, encoding='utf-8').read() if os.path.isfile(PROTOCOL) else ''
        check('good-skills' in text,
              'protocol-check.ps1 names tools/fixtures/good-skills')
        check('spec checker accepts the clean fixture' in text
              and 'spec checker REJECTED the clean fixture' in text
              and 'must-allow fixture' in text,
              'protocol-check.ps1 carries the clean-fixture Pass/Fail messages')
        check(os.path.isfile(EVIDENCE),
              'docs/evidence/the-spec-checker-accepts-a-clean-fixture.md exists')
        print('\ngate: %d FAIL' % len(FAILS))
        return 1

    # 2. the real checker accepts the clean fixture and reports what it checked
    code, report, raw = run_spec(['--json', '--root', GOOD])
    check(report is not None, 'clean fixture: checker prints parsable JSON (exit %s)' % code)
    check(code == 0, 'clean fixture: checker exits 0 (got %s: %s)' % (code, raw.strip()[:160]))
    if report is not None:
        check((report.get('checked') or 0) >= 2,
              'clean fixture: checked >= 2 (got %s)' % report.get('checked'))
        check((report.get('errors') or []) == [],
              'clean fixture: errors is empty (%s)' % (report.get('errors') or [])[:2])

    # 3. the known-bad fixture is still rejected
    code, report, raw = run_spec(['--json', '--root', BAD])
    check(code != 0 and bool((report or {}).get('errors')),
          'the spec checker still rejects tools/fixtures/bad-skills (exit %s)' % code)

    # 4. protocol-check.ps1 carries the arm and its three messages
    text = open(PROTOCOL, encoding='utf-8').read()
    check('good-skills' in text, 'protocol-check.ps1 names tools/fixtures/good-skills')
    check('spec checker accepts the clean fixture' in text,
          "protocol-check.ps1 has the Pass message 'spec checker accepts the clean fixture'")
    check('spec checker REJECTED the clean fixture' in text,
          "protocol-check.ps1 has the Fail message 'spec checker REJECTED the clean fixture'")
    check('must-allow fixture' in text,
          "protocol-check.ps1 has the Fail message 'must-allow fixture' for the absent fixture")

    # 5-7. behaviour in a throwaway repo: green on clean, red on a corrupted clean
    #      fixture while -SpecRoot stays clean, red on a missing fixture
    base = tempfile.mkdtemp(prefix='gate-spec-clean-')
    try:
        clean_root = os.path.join(base, 'specroot')
        shutil.copytree(GOOD, clean_root)
        repo = build_repo(base)
        rc, data, raw = run_protocol(repo, clean_root)
        check(isinstance(data, dict), 'throwaway repo: protocol-check prints parsable JSON (%s)' % raw.strip()[:160])
        check(rc == 0 and (data or {}).get('ok') is True and not failures_of(data),
              'throwaway repo: clean fixture passes with ok true (rc=%s failures=%s)' % (
                  rc, failures_of(data)))

        alpha = os.path.join(repo, 'tools', 'fixtures', 'good-skills', 'good-alpha', 'SKILL.md')
        with open(alpha, 'w', encoding='utf-8') as fh:
            fh.write(CORRUPT_ALPHA)
        rc, data, raw = run_protocol(repo, clean_root)
        fails = failures_of(data)
        check(rc != 0 and (data or {}).get('ok') is False,
              'corrupted clean fixture: protocol-check exits non-zero with ok false (rc=%s)' % rc)
        check(any('clean fixture' in f for f in fails),
              'corrupted clean fixture: a failure names the clean fixture (failures=%s)' % fails[:3])

        shutil.rmtree(os.path.join(repo, 'tools', 'fixtures', 'good-skills'))
        rc, data, raw = run_protocol(repo, clean_root)
        fails = failures_of(data)
        check(rc != 0 and any('must-allow fixture' in f for f in fails),
              'missing fixture: a failure names the must-allow fixture (rc=%s failures=%s)' % (
                  rc, fails[:3]))
    finally:
        shutil.rmtree(base, ignore_errors=True)

    # 8. the evidence note and the docs gate
    check(os.path.isfile(EVIDENCE),
          'docs/evidence/the-spec-checker-accepts-a-clean-fixture.md exists')
    if os.path.isfile(EVIDENCE):
        ev = open(EVIDENCE, encoding='utf-8').read().lower()
        check('must-allow' in ev, 'the evidence note names the must-allow fixture')
    p = subprocess.run([sys.executable, DOCS_CHECK, '--root', REPO],
                       capture_output=True, text=True, timeout=180)
    check(p.returncode == 0, 'check-docs.py --root . exits 0 (got %s: %s)' % (
        p.returncode, (p.stdout + p.stderr).strip()[:160]))

    print('\ngate: %d FAIL' % len(FAILS) if FAILS else '\ngate: all PASS')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
