#!/usr/bin/env python3
"""Gate for a-skill-name-is-unique-among-the-registered-roots (2027-01-02).

Source: HARNESS-NEWS-2027-01-02 ranked shortlist 2, measured here 2027-01-02: the spec
checker scans ~/.omp/vendor and ~/.omp/skills (61 SKILL.md files: agent-skills 25,
anthropic-skills 20, superpowers 15, ~/.omp/skills 1) and reports 18 accepted errors and 3
warnings. config.yml registers only agent-skills, anthropic-skills and ~/.omp/skills (46
files) and NOT superpowers. Among the 61 there is one duplicate `name:`
`test-driven-development` (agent-skills and superpowers), which the checker does not test
for - gstack #6056 (merged 2027-01-02T07:30:32Z) says Codex loads neither of two skills
sharing a name. It is not live today only because superpowers is unregistered.

The contract read here is the row's contract:
  tools/check-skills-spec.py
    - adds a duplicate-name error across all scanned roots: two SKILL.md files whose
      frontmatter `name:` is the same value (and non-empty) produce one error
      `duplicate name '<name>': <file1>, <file2>` naming every file that holds it, and
      exit 1;
    - --json carries `duplicates`: a list of {"name": ..., "files": [...]} objects;
    - gains `--registered` (scan only `skills.customDirectories` from the omp config,
      default ~/.omp/agent/config.yml) and `--config PATH` (override that config path);
      a configured root that is absent is an error naming that directory, and a config
      without a skills.customDirectories list is an error naming that key;
    - the default scan (no --root, no --registered) keeps its two roots.
  tools/fixtures/duplicate-skills/root-a/same-name/SKILL.md and
  tools/fixtures/duplicate-skills/root-b/same-name/SKILL.md: two otherwise valid skills
  sharing the name `same-name`.
  tools/fixtures/clean-skills/root-a/unique-alpha/SKILL.md,
  tools/fixtures/clean-skills/root-b/unique-beta/SKILL.md: two otherwise valid skills with
  unique names (the must-allow arm - a checker that rejected everything would pass the
  known-bad arm alone).
  tools/spec-baseline.txt accepts the real tree's new duplicate-name error so
  protocol-check.ps1 stays green.
  docs/evidence/a-skill-name-is-unique-among-the-registered-roots.md names the duplicate.
  python tools/check-docs.py --root . still exits 0.

Fails at base: no duplicate-name error (the fixture pair exits 0), no `duplicates` key,
--registered/--config unrecognised (argparse exit 2), the fixtures are absent.
Offline: the machine's own ~/.omp trees are read; no network, no inference.
"""
import json
import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = os.path.join(REPO, 'tools', 'check-skills-spec.py')
BASELINE = os.path.join(REPO, 'tools', 'spec-baseline.txt')
EVIDENCE = os.path.join(REPO, 'docs', 'evidence',
                        'a-skill-name-is-unique-among-the-registered-roots.md')
DOCS_CHECK = os.path.join(REPO, 'tools', 'check-docs.py')
FIX_DUP = os.path.join(REPO, 'tools', 'fixtures', 'duplicate-skills')
FIX_CLEAN = os.path.join(REPO, 'tools', 'fixtures', 'clean-skills')
DUP_A = os.path.join(FIX_DUP, 'root-a')
DUP_B = os.path.join(FIX_DUP, 'root-b')
CLEAN_A = os.path.join(FIX_CLEAN, 'root-a')
CLEAN_B = os.path.join(FIX_CLEAN, 'root-b')
REAL_CONFIG = os.path.expanduser('~/.omp/agent/config.yml')
TDD = 'test-driven-development'

FAILS = []


def check(cond, msg):
    print(('PASS  ' if cond else 'FAIL  ') + msg)
    if not cond:
        FAILS.append(msg)


def norm(s):
    return s.replace('\\', '/')


def run_spec(args):
    """Run the checker and return (exit, parsed json or None, raw text)."""
    p = subprocess.run([sys.executable, SPEC] + args, capture_output=True, text=True)
    try:
        report = json.loads(p.stdout)
    except ValueError:
        report = None
    return p.returncode, report, (p.stdout + p.stderr)


def baseline_errors():
    out = []
    if os.path.isfile(BASELINE):
        for line in open(BASELINE, encoding='utf-8'):
            t = line.strip()
            if not t or t.startswith('#'):
                continue
            out.append(t.split(' | ', 1)[0].strip())
    return out


def duplicates_of(report):
    if not isinstance(report, dict):
        return []
    d = report.get('duplicates')
    return d if isinstance(d, list) else []


def dup_error(errors, name):
    for e in errors or []:
        if e.startswith('duplicate name') and name in e:
            return e
    return None


def read_custom_dirs(path):
    """Read skills.customDirectories from the tiny YAML subset config.yml uses."""
    dirs, in_skills, in_list = [], False, False
    for line in open(path, encoding='utf-8'):
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        indent = len(line) - len(line.lstrip())
        if indent == 0:
            in_skills = line.strip() == 'skills:'
            in_list = False
            continue
        if in_skills and indent == 2 and line.strip() == 'customDirectories:':
            in_list = True
            continue
        if in_list:
            s = line.strip()
            if s.startswith('- ') and indent >= 4:
                dirs.append(s[2:].strip().strip('"').strip("'"))
            else:
                in_list = False
    return dirs


def write_config(tmp, name, dirs):
    p = os.path.join(tmp, name)
    with open(p, 'w', encoding='utf-8') as f:
        f.write('skills:\n  customDirectories:\n')
        for d in dirs:
            f.write('    - %s\n' % d)
    return p


def skill_count(roots):
    n = 0
    for r in roots:
        if os.path.isdir(r):
            for _, _, files in os.walk(r):
                if 'SKILL.md' in files:
                    n += 1
    return n


def main():
    # 1. the fixtures exist
    dup_files = [os.path.join(DUP_A, 'same-name', 'SKILL.md'),
                 os.path.join(DUP_B, 'same-name', 'SKILL.md')]
    clean_files = [os.path.join(CLEAN_A, 'unique-alpha', 'SKILL.md'),
                   os.path.join(CLEAN_B, 'unique-beta', 'SKILL.md')]
    check(all(os.path.isfile(f) for f in dup_files),
          'fixture tools/fixtures/duplicate-skills holds root-a/same-name and root-b/same-name')
    check(all(os.path.isfile(f) for f in clean_files),
          'fixture tools/fixtures/clean-skills holds root-a/unique-alpha and root-b/unique-beta')
    if not all(os.path.isfile(f) for f in dup_files + clean_files):
        if os.path.isfile(SPEC):
            for label, args in (
                ('fixture dup', ['--json', '--root', DUP_A, '--root', DUP_B]),
                ('fixture clean', ['--json', '--root', CLEAN_A, '--root', CLEAN_B]),
                ('registered dup', ['--json', '--registered', '--config',
                                    write_config(tempfile.mkdtemp(prefix='skill-dup-cfg-'), 'c.yml', [DUP_A, DUP_B])]),
                ('registered clean', ['--json', '--registered', '--config',
                                      write_config(tempfile.mkdtemp(prefix='skill-dup-cfg-'), 'c.yml', [CLEAN_A, CLEAN_B])]),
            ):
                code, report, raw = run_spec(args)
                check(False, '%s: checker exit %s%s' % (
                    label, code, '' if report is not None else ' (no JSON: %s)' % raw.strip()[:120]))
        check(False, 'docs/evidence/a-skill-name-is-unique-among-the-registered-roots.md exists and names the duplicate')
        print('\ngate: %d FAIL' % len(FAILS))
        return 1

    # 2. the known-bad duplicate fixture is rejected and names the duplicate
    code, report, raw = run_spec(['--json', '--root', DUP_A, '--root', DUP_B])
    errs = (report or {}).get('errors', [])
    e = dup_error(errs, 'same-name')
    check(report is not None, 'duplicate fixture: checker prints parsable JSON (exit %s)' % code)
    check(code == 1, 'duplicate fixture: checker exits 1 (got %s)' % code)
    check(e is not None, 'duplicate fixture: a duplicate-name error names same-name')
    if e:
        ne = norm(e)
        check('root-a/same-name/SKILL.md' in ne and 'root-b/same-name/SKILL.md' in ne,
              'duplicate fixture: the error names both SKILL.md files (%s)' % e[:160])
    dups = duplicates_of(report)
    hit = [d for d in dups if isinstance(d, dict) and d.get('name') == 'same-name']
    check(bool(hit), 'duplicate fixture: --json duplicates carries {name: same-name}')
    if hit:
        files = [norm(str(f)) for f in (hit[0].get('files') or [])]
        check(len(files) == 2 and any(f.endswith('root-a/same-name/SKILL.md') for f in files)
              and any(f.endswith('root-b/same-name/SKILL.md') for f in files),
              'duplicate fixture: duplicates[0].files names both files (%s)' % files)

    # 3. the must-allow arm: a clean pair of roots exits 0
    code, report, raw = run_spec(['--json', '--root', CLEAN_A, '--root', CLEAN_B])
    check(report is not None and code == 0,
          'clean fixture: checker exits 0 (got %s, %s)' % (code, raw.strip()[:120]))
    if report:
        check(report.get('checked') == 2, 'clean fixture: checked == 2 (got %s)' % report.get('checked'))
        check(duplicates_of(report) == [], 'clean fixture: duplicates is empty')
        check((report.get('errors') or []) == [], 'clean fixture: errors is empty')

    # 4-7. --registered / --config, offline against throwaway configs
    tmp = tempfile.mkdtemp(prefix='skill-dup-cfg-')
    cfg_dup = write_config(tmp, 'dup.yml', [DUP_A, DUP_B])
    code, report, raw = run_spec(['--json', '--registered', '--config', cfg_dup])
    check(report is not None, '--registered dup: parsable JSON (exit %s: %s)' % (code, raw.strip()[:120]))
    check(code == 1, '--registered dup: exists 1 (got %s)' % code)
    if report:
        roots = [os.path.normcase(os.path.normpath(str(r))) for r in (report.get('roots') or [])]
        want = [os.path.normcase(os.path.normpath(d)) for d in (DUP_A, DUP_B)]
        check(roots == want, '--registered dup: roots are the configured directories (%s)' % roots)
        check(report.get('checked') == 2, '--registered dup: checked == 2 (got %s)' % report.get('checked'))
        check(bool([d for d in duplicates_of(report)
                    if isinstance(d, dict) and d.get('name') == 'same-name']),
              '--registered dup: duplicates names same-name')
        check(dup_error(report.get('errors'), 'same-name') is not None,
              '--registered dup: an error names same-name')

    cfg_clean = write_config(tmp, 'clean.yml', [CLEAN_A, CLEAN_B])
    code, report, raw = run_spec(['--json', '--registered', '--config', cfg_clean])
    check(report is not None and code == 0,
          '--registered clean: exits 0 (got %s: %s)' % (code, raw.strip()[:120]))
    if report:
        check(report.get('checked') == 2 and duplicates_of(report) == [],
              '--registered clean: checked 2, duplicates empty (got %s / %s)' % (
                  report.get('checked'), len(duplicates_of(report))))

    absent = os.path.join(tmp, 'absent-root')
    cfg_missing = write_config(tmp, 'missing.yml', [CLEAN_A, absent])
    code, report, raw = run_spec(['--json', '--registered', '--config', cfg_missing])
    errs = (report or {}).get('errors', [])
    check(code == 1 and any('absent-root' in e for e in errs),
          '--registered missing root: exits 1 and an error names absent-root (got %s: %s)' % (
              code, (errs[:2] or [raw.strip()[:100]])))

    cfg_nokey = os.path.join(tmp, 'nokey.yml')
    open(cfg_nokey, 'w', encoding='utf-8').write('display:\n  showTokenUsage: true\n')
    code, report, raw = run_spec(['--json', '--registered', '--config', cfg_nokey])
    errs = (report or {}).get('errors', [])
    check(code == 1 and any('customDirectories' in e for e in errs),
          '--registered config without customDirectories: exits 1 naming the key (got %s: %s)' % (
              code, (errs[:2] or [raw.strip()[:100]])))

    # 8. --registered against the real configured roots: no duplicate, all errors accepted
    base = baseline_errors()
    if os.path.isfile(REAL_CONFIG):
        want_dirs = read_custom_dirs(REAL_CONFIG)
        code, report, raw = run_spec(['--json', '--registered'])
        check(report is not None, '--registered (real config): parsable JSON (exit %s: %s)' % (
            code, raw.strip()[:120]))
        if report:
            roots = [os.path.normcase(os.path.normpath(str(r))) for r in (report.get('roots') or [])]
            want = [os.path.normcase(os.path.normpath(d)) for d in want_dirs]
            check(roots == want, '--registered (real config): roots == config customDirectories (%s)' % roots)
            n = skill_count(want_dirs)
            check(report.get('checked') == n,
                  '--registered (real config): checked == %d SKILL.md files (got %s)' % (
                      n, report.get('checked')))
            check(duplicates_of(report) == [],
                  '--registered (real config): no duplicate among registered skills (%s)' % (
                      duplicates_of(report),))
            unaccepted = [e for e in (report.get('errors') or []) if e not in base]
            check(not unaccepted,
                  '--registered (real config): every error is accepted by spec-baseline.txt (%s)' % unaccepted[:2])
    else:
        check(False, 'real config %s is missing' % REAL_CONFIG)

    # 9. the default scan finds the vendored duplicate and the baseline accepts it
    code, report, raw = run_spec(['--json'])
    check(report is not None, 'default scan: parsable JSON (exit %s: %s)' % (code, raw.strip()[:120]))
    if report:
        dups = duplicates_of(report)
        tdd = [d for d in dups if isinstance(d, dict) and d.get('name') == TDD]
        check(bool(tdd), 'default scan: duplicates carries %s (%s)' % (TDD, [d.get('name') for d in dups if isinstance(d, dict)]))
        if tdd:
            files = [norm(str(f)) for f in (tdd[0].get('files') or [])]
            check(len(files) == 2
                  and any(f.endswith('agent-skills/skills/%s/SKILL.md' % TDD) for f in files)
                  and any(f.endswith('superpowers/skills/%s/SKILL.md' % TDD) for f in files),
                  'default scan: %s duplicates names the agent-skills and superpowers files (%s)' % (TDD, files))
        unaccepted = [e for e in (report.get('errors') or []) if e not in base]
        check(not unaccepted, 'default scan: every error is accepted by spec-baseline.txt (%s)' % unaccepted[:2])
        dup_err = dup_error(report.get('errors'), TDD)
        check(dup_err is not None and dup_err in base,
              'default scan: the duplicate-name error is in errors and in spec-baseline.txt')
    check(any(TDD in line and 'duplicate' in line.lower() for line in
              open(BASELINE, encoding='utf-8').read().splitlines()),
          'spec-baseline.txt carries a duplicate-name line for %s with its reason' % TDD)

    # known-bad fixture still rejected
    code, report, raw = run_spec(['--root', os.path.join(REPO, 'tools', 'fixtures', 'bad-skills')])
    check(code != 0, 'the spec checker still rejects tools/fixtures/bad-skills (exit %s)' % code)

    # 10. docs and evidence
    check(os.path.isfile(EVIDENCE), 'docs/evidence/a-skill-name-is-unique-among-the-registered-roots.md exists')
    if os.path.isfile(EVIDENCE):
        text = open(EVIDENCE, encoding='utf-8').read()
        check('duplicate' in text.lower() and 'registered' in text.lower(),
              'the evidence note names the duplicate-name rule and the registered roots')
    p = subprocess.run([sys.executable, DOCS_CHECK, '--root', REPO], capture_output=True, text=True)
    check(p.returncode == 0, 'check-docs.py --root . exits 0 (got %s: %s)' % (
        p.returncode, (p.stdout + p.stderr).strip()[:160]))

    print('\ngate: %d FAIL' % (len(FAILS),) if FAILS else '\ngate: all PASS')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
