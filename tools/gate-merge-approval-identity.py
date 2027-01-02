#!/usr/bin/env python3
"""Gate for merge-approval-identity (2027-01-02).

Source: HARNESS-NEWS-2027-01-01 ranked shortlist 3, arXiv 2612.50241 "XTwin" (submitted
2026-12-31T11:00Z): duplicate irreversible side effects and TOCTOU target drift across
timeouts, crashes and human approvals, fixed by keying side effects to an approval
identity so a drifted target cannot execute. Our manager's merge of a held PR is
authorised by row state alone; nothing keys it to the PR head the manager actually
reviewed (memo_signature already names held PRs as repo#number@head).

The contract read here is the row's contract:
  tools/manager.py exposes
    approval_identity(repo, number, head) -> '<repo>#<number>@<head>'
    record_merge_approval(root, repo, number, head, who, note='') -> writes
        docs/reviews/merge-approvals.json, commits it (and pushes when a remote exists),
        returns {ok, changed, identity, ...}; a repeat of the same identity is idempotent
        (changed false) and writes nothing.
    approval_check(root, repo, number, current_head) -> {allowed, identity, reason}:
        allowed only for an exact repo + number + head match;
        a drifted head is refused with a reason naming both the approved identity and the
        current identity;
        an unapproved target is refused with a reason naming the target;
        an approval for the same number in another repo or another number never matches.
  python tools/manager.py --selftest-approval exits 0 offline and prints the fixture lines
      'fixture approval-identity:', 'fixture approval-drift-refusal:' and
      'fixture approval-same-target-allowed:'.
  python tools/manager.py --approve-merge REPO --pr N --head SHA --text WHO and
  python tools/manager.py --check-merge-approval REPO --pr N --head SHA: the check exits 1
      on a refusal and prints the reason naming both identities.
  docs/LOOP-MANAGEMENT.md names the approval identity rule; the held-PR paragraph of
      tools/manager-loop.ps1's brief names it too.
  docs/evidence/merge-approval-identity.md exists and names the approval identity.
  python tools/check-docs.py --root . still exits 0.

Fails at base: manager.py has none of the three functions or the two CLI verbs,
--selftest-approval is unrecognised (argparse exit 2), neither doc nor evidence file names
an approval identity. Offline: one throwaway git repository, no network, no inference.
"""
import importlib.util
import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANAGER = os.path.join(REPO, 'tools', 'manager.py')
LOOP = os.path.join(REPO, 'tools', 'manager-loop.ps1')
DOC = os.path.join(REPO, 'docs', 'LOOP-MANAGEMENT.md')
EVIDENCE = os.path.join(REPO, 'docs', 'evidence', 'merge-approval-identity.md')
DOCS_CHECK = os.path.join(REPO, 'tools', 'check-docs.py')

FAILS = []


def check(cond, msg):
    print(('PASS  ' if cond else 'FAIL  ') + msg)
    if not cond:
        FAILS.append(msg)


def load_manager():
    spec = importlib.util.spec_from_file_location('manager_approval_gate', MANAGER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def make_repo():
    d = tempfile.mkdtemp(prefix='merge-approval-gate-')
    subprocess.run(['git', 'init', '-q', d], capture_output=True, text=True)
    subprocess.run(['git', '-C', d, 'config', 'user.email', 'gate@example.invalid'],
                   capture_output=True, text=True)
    subprocess.run(['git', '-C', d, 'config', 'user.name', 'gate'], capture_output=True, text=True)
    subprocess.run(['git', '-C', d, 'config', 'commit.gpgsign', 'false'], capture_output=True, text=True)
    os.makedirs(os.path.join(d, 'docs', 'reviews'), exist_ok=True)
    with open(os.path.join(d, 'README.md'), 'w', encoding='utf-8') as fh:
        fh.write('fixture\n')
    subprocess.run(['git', '-C', d, 'add', 'README.md'], capture_output=True, text=True)
    subprocess.run(['git', '-C', d, 'commit', '-q', '-m', 'fixture'], capture_output=True, text=True)
    return d


def main() -> int:
    if not os.path.isfile(MANAGER):
        print('FAIL  tools/manager.py is missing')
        return 1
    sys.path.insert(0, os.path.dirname(MANAGER))
    try:
        mod = load_manager()
    except Exception as e:  # noqa: BLE001 - a manager that will not import is a gate failure
        print('FAIL  tools/manager.py did not import: %s' % e)
        return 1

    # 1. Functions exist and the identity has the repo#number@head shape.
    have_api = all(hasattr(mod, n) for n in ('approval_identity', 'record_merge_approval', 'approval_check'))
    check(have_api, 'manager.py exposes approval_identity, record_merge_approval and approval_check')
    if have_api:
        ident = mod.approval_identity('kevinelong/harness-lab', 12, 'abc1234')
        check(ident == 'kevinelong/harness-lab#12@abc1234', 'approval_identity names repo#number@head (%r)' % ident)

        d = make_repo()
        try:
            rec = mod.record_merge_approval(d, 'kevinelong/harness-lab', 12, 'abc1234',
                                            who='manager', note='gate fixture')
            path = os.path.join(d, 'docs', 'reviews', 'merge-approvals.json')
            check(isinstance(rec, dict) and rec.get('ok') is True and rec.get('changed') is True,
                  'a merge approval is recorded (%r)' % (rec,))
            check(os.path.isfile(path), 'the approval is written to docs/reviews/merge-approvals.json')
            shown = subprocess.run(['git', '-C', d, 'log', '--name-only', '--format=', '-1'],
                                   capture_output=True, text=True).stdout
            check('docs/reviews/merge-approvals.json' in shown, 'the approval file is committed')
            again = mod.record_merge_approval(d, 'kevinelong/harness-lab', 12, 'abc1234',
                                              who='manager', note='gate fixture')
            check(isinstance(again, dict) and again.get('changed') is False,
                  'recording the same identity again writes nothing (%r)' % (again,))

            same = mod.approval_check(d, 'kevinelong/harness-lab', 12, 'abc1234')
            check(isinstance(same, dict) and same.get('allowed') is True,
                  'the approved head is allowed (%r)' % (same,))

            drift = mod.approval_check(d, 'kevinelong/harness-lab', 12, 'def5678')
            reason = str((drift or {}).get('reason') or '')
            check(isinstance(drift, dict) and drift.get('allowed') is False,
                  'a drifted head is refused (%r)' % (drift,))
            check('kevinelong/harness-lab#12@abc1234' in reason and 'kevinelong/harness-lab#12@def5678' in reason,
                  'the drift refusal names both the approved and current identities')

            other_repo = mod.approval_check(d, 'kevinelong/other', 12, 'abc1234')
            check(isinstance(other_repo, dict) and other_repo.get('allowed') is False,
                  'an approval is not reused for the same number in another repository')
            other_num = mod.approval_check(d, 'kevinelong/harness-lab', 13, 'abc1234')
            check(isinstance(other_num, dict) and other_num.get('allowed') is False,
                  'an approval is not reused for another pull request number')

            fresh = make_repo()
            try:
                none = mod.approval_check(fresh, 'kevinelong/harness-lab', 12, 'abc1234')
                nreason = str((none or {}).get('reason') or '')
                check(isinstance(none, dict) and none.get('allowed') is False
                      and 'kevinelong/harness-lab#12@abc1234' in nreason,
                      'an unapproved target is refused by name (%r)' % (none,))
            finally:
                for base, _dirs, files in os.walk(fresh, topdown=False):
                    for name in files:
                        try:
                            os.remove(os.path.join(base, name))
                        except OSError:
                            pass
                    try:
                        os.rmdir(base)
                    except OSError:
                        pass

            # CLI: the check verb exits 1 on drift and prints the reason naming both identities.
            cli = subprocess.run([sys.executable, MANAGER, '--check-merge-approval',
                                  'kevinelong/harness-lab', '--pr', '12', '--head', 'def5678'],
                                 cwd=d, capture_output=True, text=True, timeout=60)
            cout = cli.stdout + cli.stderr
            check(cli.returncode == 1 and 'kevinelong/harness-lab#12@abc1234' in cout
                  and 'kevinelong/harness-lab#12@def5678' in cout,
                  '--check-merge-approval refuses a drifted head with exit 1 and both identities (rc=%d)'
                  % cli.returncode)
            cli_ok = subprocess.run([sys.executable, MANAGER, '--check-merge-approval',
                                     'kevinelong/harness-lab', '--pr', '12', '--head', 'abc1234'],
                                    cwd=d, capture_output=True, text=True, timeout=60)
            check(cli_ok.returncode == 0, '--check-merge-approval exits 0 for the approved head (rc=%d)'
                  % cli_ok.returncode)
        finally:
            for base, _dirs, files in os.walk(d, topdown=False):
                for name in files:
                    try:
                        os.remove(os.path.join(base, name))
                    except OSError:
                        pass
                try:
                    os.rmdir(base)
                except OSError:
                    pass

    # 2. Narrow offline selftest.
    st = subprocess.run([sys.executable, MANAGER, '--selftest-approval'],
                        cwd=REPO, capture_output=True, text=True, timeout=180)
    sout = st.stdout + st.stderr
    check(st.returncode == 0, 'manager.py --selftest-approval exits 0 (rc=%d)' % st.returncode)
    for fixture in ('fixture approval-identity:', 'fixture approval-drift-refusal:',
                    'fixture approval-same-target-allowed:'):
        check(fixture in sout, 'selftest prints %r' % fixture)

    # 3. The rule is written where the session and the next reader look for it.
    doc_text = open(DOC, encoding='utf-8').read().lower() if os.path.isfile(DOC) else ''
    check('approval identity' in doc_text, 'docs/LOOP-MANAGEMENT.md names the approval identity rule')
    loop_text = open(LOOP, encoding='utf-8').read().lower() if os.path.isfile(LOOP) else ''
    check('approval identity' in loop_text, 'tools/manager-loop.ps1 brief names the approval identity rule')
    ev_text = open(EVIDENCE, encoding='utf-8').read().lower() if os.path.isfile(EVIDENCE) else ''
    check('approval identity' in ev_text, 'docs/evidence/merge-approval-identity.md exists and names it')

    # 4. The repository's own doc gate still passes.
    docs = subprocess.run([sys.executable, DOCS_CHECK, '--root', '.'], cwd=REPO,
                          capture_output=True, text=True, timeout=120)
    check(docs.returncode == 0, 'tools/check-docs.py --root . exits 0 (rc=%d)' % docs.returncode)

    if FAILS:
        print('gate: %d check(s) failed' % len(FAILS))
        return 1
    print('gate: all checks passed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
