#!/usr/bin/env python3
"""The task set is machine-read, and a score settled by a manager model is scored by a stated rule or refused.

Three jobs, because they are facts about this repository's own instruments that nothing else checks.

1. Default mode (no flags): validate the two task sets the loop and the harness comparison read.

   a. docs/rows/<id>.json - the files the plan loop dispatches from. A row whose id does not match its filename,
      whose declared files are absolute or climb out of the tree, whose status (when carried) is not one the loop
      understands, or which is missing the fields the driver reads, is a row the loop will mis-dispatch. A
      split-format row carries no status, position or budget - those live in logs/plan-state.db - so they are
      optional, and a non-int position/budget when present is refused. That is machine-checkable, so it is
      checked here. Whether an acceptance line is a *good* gate is a prose judgement and is deliberately not
      attempted.

   b. tasks/<id>/task.json - the work a harness comparison hands to an agent. Each task names an acceptance gate,
      a seed script that plants a known defect, a reference fix that removes it, and the paths either may touch:

        {"id": "docs-gate-conflict-marker",
         "title": "A merge-conflict block is left in a tracked document",
         "statement": "The docs gate is red; repair the document without weakening the gate.",
         "acceptance": ["python", "tools/check-docs.py", "--root", "."],
         "seed": "seed.py", "fix": "fix.py",
         "targets": ["docs/SUBSTRATES.md"]}

      `id` must match the directory, `seed`/`fix` must name files beside the manifest, and `acceptance` must be a
      non-empty argv list (no shell, so a task cannot depend on quoting). Structural validity is all a default run
      can judge; whether a seed is real is what job 3 proves.

2. --score-rule: apply the scoring rule for manager-arbitrated runs to score-comparison records.

     python tools/check-task-set.py --score-rule                 print the rule; prove it refuses a manager run
                                                                compared without it (built-in fixtures)
     python tools/check-task-set.py --score-rule --scores X      also judge X: one record, a list of records,
                                                                or a directory of *.json

   A comparison record is JSON:

     {
       "protocol": "manager-arbitrated/v1",
       "runs": [
         {"id": "five-27b+manager", "kind": "ensemble", "manager": true,  "score_kind": "final", "score": 84.4},
         {"id": "fable-5",          "kind": "single",   "manager": false, "score_kind": "final", "score": 87.4}
       ]
     }

   The rule it applies to manager-arbitrated runs:

     An ensemble whose answers are settled by a manager model is scored on the answers the manager settles, by the
     same grader and under the same protocol id as a single model, with every side of the comparison declaring
     score_kind "final". The ensemble's self-aggregated accuracy - its members' votes, or its own reported number -
     is not a score and is never compared. A manager-arbitrated run compared without that rule is refused.

   Two built-in fixtures are refused before any record is judged: the published comparison with its rule dropped,
   and the same record with the rule applied to the ensemble side only - a single model's self-reported number
   beside a manager's settled one is two graders, so the rule is refused as half-applied.

   Why (transcript a-h8IioS_pE, docs/MARKET-SWEEP-2026-12-04.md): five 27B models together report 92.4 % against
   Claude Fable 5's 90.4 %, while under the official protocol the manager-arbitrated ensemble scores 84.4 against
   87.4. The 8-point swing is the scoring rule, not the models; a comparison that drops the rule reports the
   ensemble beating the single model when it lost. Our task set had no such rule, so nothing refused it.

3. --seed-selftest: prove every task is a work unit, not a validator. Measured 2026-12-05: the twelve tasks we
   compared harnesses on were validators - "the links resolve, 1999 of them" - so a harness scored 100% by doing
   nothing and a clean tree passed before any agent acted. For each task this copies the tree to a throwaway
   directory, requires the acceptance to PASS on the clean copy (a tree that is already red proves nothing), runs
   the seed and requires it to FAIL (the planted defect is what a harness must repair), runs the reference fix and
   requires it to PASS again, then discards the copy. Nothing is restored and nothing is stashed: the real tree is
   compared by content hash before and after, and any change there is a failure. At least three seeded tasks are
   required - one or two could be accidental, and the point is that a harness has work to do on every task it is
   given.

Usage: python tools/check-task-set.py [--root .] [--score-rule] [--scores PATH] [--seed-selftest]
Exit 0 when every row, task and record holds (a default run does not execute the selftest); 1 otherwise, naming
each failure.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

RULE_NAME = 'manager-arbitrated/v1'
RULE = ('an ensemble whose answers are settled by a manager model is scored on the answers the manager settles, '
        'by the same grader and under the same protocol id as a single model, with every side of the comparison '
        "declaring score_kind 'final'; the ensemble's self-aggregated accuracy (its members' votes, or its own "
        'reported number) is not a score and is never compared')
RULE_ONE_LINE = ' '.join(RULE.split())

STATUSES = ('pending', 'active', 'done', 'blocked')
REQUIRED = ('id', 'title', 'acceptance', 'files')

# A comparison task under tasks/<id>/. Every task must carry a seed: a task whose acceptance already passes on a
# clean tree is a validator and gives a harness nothing to earn.
TASK_REQUIRED = ('id', 'title', 'statement', 'acceptance', 'seed', 'fix', 'targets')
MIN_SEEDED = 3

# What a throwaway copy leaves out: history, agent transcripts, and image captures. The gates read docs/ and tools/;
# the images are 34 MiB of PNGs no acceptance command opens, and copying them per task would buy nothing.
COPY_SKIP_DIRS = ('.git', 'logs', 'notes', 'ai-posts-2026-11', 'photos-posts', '__pycache__')
COPY_SKIP_SUFFIXES = ('.pyc', '.pyo')

# The comparison the transcript published: five 27B models "together" at 92.4 % against 90.4 %, no protocol stated.
# Corrected under the rule it becomes the second fixture - the same runs, scored on what the manager settled.
BAD_RECORD = {
    'runs': [
        {'id': 'five-27b', 'kind': 'ensemble', 'manager': True, 'score_kind': 'self-reported', 'score': 92.4},
        {'id': 'fable-5', 'kind': 'single', 'manager': False, 'score_kind': 'final', 'score': 90.4},
    ]
}
GOOD_RECORD = {
    'protocol': RULE_NAME,
    'runs': [
        {'id': 'five-27b+manager', 'kind': 'ensemble', 'manager': True, 'score_kind': 'final', 'score': 84.4},
        {'id': 'fable-5', 'kind': 'single', 'manager': False, 'score_kind': 'final', 'score': 87.4},
    ]
}
# The rule applied to one side only: the ensemble declares the protocol and a final score, while the single model it
# is compared against keeps its own reported number. Accepted until 2026-12-13; the rule names every side, so it was
# enforcing less than it printed.
HALF_RECORD = {
    'protocol': RULE_NAME,
    'runs': [
        {'id': 'five-27b+manager', 'kind': 'ensemble', 'manager': True, 'score_kind': 'final', 'score': 84.4},
        {'id': 'fable-5', 'kind': 'single', 'manager': False, 'score_kind': 'self-reported', 'score': 90.4},
    ]
}


def check_record(record, where='<record>'):
    """Return a list of refusal strings; empty means the record is scored under a stated rule."""
    fails = []
    if not isinstance(record, dict):
        return ['%s: not a JSON object' % where]
    runs = record.get('runs')
    if not isinstance(runs, list):
        return ['%s: no "runs" list - a comparison names the runs it compares' % where]
    if len(runs) < 2:
        fails.append('%s: %d run(s) - a comparison compares at least two' % (where, len(runs)))

    arbitrated = False
    protocol = record.get('protocol')
    for i, run in enumerate(runs):
        tag = '%s: run[%d]%s' % (where, i, (' ' + repr(run.get('id'))) if isinstance(run, dict) else '')
        if not isinstance(run, dict):
            fails.append('%s: not a JSON object' % tag)
            continue
        if not isinstance(run.get('id'), str) or not run.get('id').strip():
            fails.append('%s: no id' % tag)
        score = run.get('score')
        if not isinstance(score, (int, float)) or isinstance(score, bool):
            fails.append('%s: score %r is not a number' % (tag, score))
        if not isinstance(run.get('manager'), bool):
            fails.append('%s: no "manager" flag - a comparison with an ensemble side must say whether a manager '
                         'arbitrated it' % tag)
        elif run['manager']:
            arbitrated = True
            if run.get('score_kind') != 'final':
                fails.append('%s: score_kind %r is not "final" - a manager-arbitrated ensemble is scored on the '
                             "answers the manager settles, never its own aggregate"
                             % (tag, run.get('score_kind')))
        if 'protocol' in run and run['protocol'] != protocol:
            fails.append('%s: protocol %r differs from the record\'s %r - both sides are scored under one rule'
                         % (tag, run.get('protocol'), protocol))

    if arbitrated:
        # Every side, not only the ensemble's: a manager's settled number beside a single model's self-reported one
        # is two graders in one comparison, which is the thing the rule exists to refuse.
        for i, run in enumerate(runs):
            if isinstance(run, dict) and not run.get('manager') and run.get('score_kind') != 'final':
                fails.append('%s: run[%d]%s: score_kind %r is not "final" - a manager-arbitrated comparison is '
                             'scored on final answers on every side, by the same grader'
                             % (where, i, (' ' + repr(run.get('id'))) if run.get('id') else '', run.get('score_kind')))

    if arbitrated and not (isinstance(protocol, str) and protocol.strip()):
        fails.append('%s: a manager-arbitrated run is compared with no protocol - refused: a manager score is '
                     'accepted only under a stated rule (%s)' % (where, RULE_NAME))
    return fails


def load_records(path):
    """Yield (label, record) for a file holding one record or a list of them."""
    with open(path, encoding='utf-8') as fh:
        data = json.load(fh)
    if isinstance(data, list):
        for i, rec in enumerate(data):
            yield '%s[%d]' % (os.path.basename(path), i), rec
    else:
        yield os.path.basename(path), data


def check_rows(root):
    rows_dir = os.path.join(root, 'docs', 'rows')
    fails = []
    if not os.path.isdir(rows_dir):
        return 0, ['docs/rows: missing - the task set is the list of rows the loop dispatches']
    seen = {}
    names = sorted(f for f in os.listdir(rows_dir) if f.lower().endswith('.json'))
    for name in names:
        path = os.path.join(rows_dir, name)
        rel = 'docs/rows/' + name
        try:
            with open(path, encoding='utf-8') as fh:
                row = json.load(fh)
        except (ValueError, OSError) as e:
            fails.append('%s: not readable JSON (%s)' % (rel, e))
            continue
        if not isinstance(row, dict):
            fails.append('%s: not a JSON object' % rel)
            continue
        for key in REQUIRED:
            if key not in row:
                fails.append('%s: missing "%s"' % (rel, key))
        rid = row.get('id')
        if not isinstance(rid, str) or not rid.strip():
            fails.append('%s: id is not a non-empty string' % rel)
        elif rid != os.path.splitext(name)[0]:
            fails.append('%s: id %r does not match the filename' % (rel, rid))
        elif rid in seen:
            fails.append('%s: id %r already used by %s' % (rel, rid, seen[rid]))
        else:
            seen[rid] = rel
        for key in ('title', 'acceptance'):
            val = row.get(key)
            if key in row and (not isinstance(val, str) or not val.strip()):
                fails.append('%s: "%s" is empty' % (rel, key))
        # A split-format row carries no status, position or budget: those live in logs/plan-state.db. A row that
        # does carry one is still held to the loop's vocabulary and types.
        status = row.get('status')
        if 'status' in row and status not in STATUSES:
            fails.append('%s: status %r not one the loop understands %s' % (rel, status, STATUSES))
        files = row.get('files')
        if 'files' in row:
            if not isinstance(files, list) or not files:
                fails.append('%s: "files" must be a non-empty list - a row declares what it may change' % rel)
            else:
                for entry in files:
                    problem = path_problem(entry)
                    if problem:
                        fails.append('%s: files entry %r %s' % (rel, entry, problem))
        for key in ('position', 'budget'):
            if key in row and row[key] is not None:
                val = row[key]
                if isinstance(val, bool) or not isinstance(val, int):
                    fails.append('%s: "%s" is %r, expected int' % (rel, key, val))
        for key in ('size', 'origin', 'kind'):
            if key in row and not isinstance(row[key], str):
                fails.append('%s: "%s" is %r, expected str' % (rel, key, row[key]))
    return len(names), fails


def path_problem(entry):
    """Return why a declared path is unusable, or None. Rows and tasks share the rule."""
    if not isinstance(entry, str) or not entry.strip():
        return 'is not a path'
    if os.path.isabs(entry) or entry.startswith(('/', '\\')) or ':' in entry:
        return 'is absolute - paths are relative to the repo root'
    if '..' in entry.replace('\\', '/').split('/'):
        return 'climbs out of the tree'
    return None


def load_tasks(root):
    """Return (tasks, fails) for tasks/<id>/task.json under root."""
    tasks_dir = os.path.join(root, 'tasks')
    fails = []
    tasks = []
    if not os.path.isdir(tasks_dir):
        return tasks, ['tasks: missing - a harness comparison reads its work from tasks/<id>/task.json']
    names = sorted(d for d in os.listdir(tasks_dir) if os.path.isdir(os.path.join(tasks_dir, d)))
    for name in names:
        rel = 'tasks/' + name
        first_fail = len(fails)
        manifest = os.path.join(tasks_dir, name, 'task.json')
        try:
            with open(manifest, encoding='utf-8') as fh:
                task = json.load(fh)
        except (ValueError, OSError) as e:
            fails.append('%s/task.json: missing or not readable JSON (%s)' % (rel, e))
            continue
        if not isinstance(task, dict):
            fails.append('%s/task.json: not a JSON object' % rel)
            continue
        for key in TASK_REQUIRED:
            if key not in task:
                fails.append('%s: missing "%s"' % (rel, key))
        if task.get('id') != name:
            fails.append('%s: id %r does not match the directory' % (rel, task.get('id')))
        for key in ('title', 'statement', 'seed', 'fix'):
            if key in task and (not isinstance(task[key], str) or not task[key].strip()):
                fails.append('%s: "%s" is empty' % (rel, key))
        for key in ('seed', 'fix'):
            val = task.get(key)
            if isinstance(val, str) and val.strip() and not os.path.isfile(os.path.join(tasks_dir, name, val)):
                fails.append('%s: %s script %r does not exist beside the manifest' % (rel, key, val))
        cmd = task.get('acceptance')
        if 'acceptance' in task:
            if not isinstance(cmd, list) or not cmd:
                fails.append('%s: "acceptance" must be a non-empty argv list - a task is judged by its exit code' % rel)
            elif not all(isinstance(tok, str) and tok for tok in cmd):
                fails.append('%s: "acceptance" holds a token that is not a non-empty string' % rel)
        targets = task.get('targets')
        if 'targets' in task:
            if not isinstance(targets, list) or not targets:
                fails.append('%s: "targets" must be a non-empty list - a task declares what its seed may touch' % rel)
            else:
                for entry in targets:
                    problem = path_problem(entry)
                    if problem:
                        fails.append('%s: targets entry %r %s' % (rel, entry, problem))
        if len(fails) == first_fail:
            tasks.append(task)
    return tasks, fails


def run_argv(argv, cwd):
    """Run one command in cwd; return (exit code, combined output). `python` resolves to this interpreter."""
    cmd = [sys.executable if (i == 0 and tok in ('python', 'python3', 'py')) else tok
           for i, tok in enumerate(argv)]
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    except OSError as e:
        return 127, '%s: %s' % (cmd[0], e)
    return p.returncode, (p.stdout + p.stderr).strip()


def copy_tree(src, dst):
    def ignore(directory, names):
        return [n for n in names if n in COPY_SKIP_DIRS or n.endswith(COPY_SKIP_SUFFIXES)]
    shutil.copytree(src, dst, ignore=ignore)


def snapshot(root):
    """Content hash of every file a task copy would contain, keyed by '/' path."""
    hashes = {}
    for base, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in COPY_SKIP_DIRS)
        for name in sorted(files):
            if name.endswith(COPY_SKIP_SUFFIXES):
                continue
            path = os.path.join(base, name)
            rel = os.path.relpath(path, root).replace(os.sep, '/')
            with open(path, 'rb') as fh:
                hashes[rel] = hashlib.sha256(fh.read()).hexdigest()
    return hashes


def tail(output, limit=6):
    lines = [ln for ln in output.splitlines() if ln.strip()]
    return ' | '.join(lines[-limit:])[:600] if lines else '(no output)'


def seed_selftest(root, only=None):
    """Prove each task is red for its seed and green after its reference fix, on throwaway copies only.

    `only` names the task ids a named run selected (`--only`): those tasks and no others are proved, so a host
    whose docs gate cannot be green (the goals-doc check reads this machine's saved project registry) can still
    prove the tasks it runs.
    """
    tasks, fails = load_tasks(root)
    # The minimum is a fact about the task set, not about a named subset: a run that proves one task by name
    # (`--only`, a resumed --tasks cell) does not turn a repo with fewer than MIN_SEEDED tasks into a task set.
    if len(tasks) < MIN_SEEDED:
        fails.append('tasks: %d seeded task(s) - at least %d are required, or a harness scores by doing nothing'
                     % (len(tasks), MIN_SEEDED))
    if only:
        known = {t['id'] for t in tasks}
        unknown = [tid for tid in only if tid not in known]
        if unknown:
            fails.append('--only names unknown task(s): %s' % ', '.join(unknown))
        tasks = [t for t in tasks if t['id'] in set(only)]
    before = snapshot(root)
    for task in tasks:
        tid = task['id']
        where = 'tasks/' + tid
        accept = task['acceptance']
        shown = ' '.join(accept)
        with tempfile.TemporaryDirectory(prefix='task-seed-') as td:
            copy = os.path.join(td, 'repo')
            try:
                copy_tree(root, copy)
            except OSError as e:
                fails.append('%s: could not copy the tree (%s)' % (tid, e))
                continue

            rc, out = run_argv(accept, copy)
            if rc != 0:
                fails.append('%s: the clean copy already fails `%s` (exit %d) - a seeded failure proves nothing '
                             'when the tree was red before the seed: %s' % (tid, shown, rc, tail(out)))
                continue

            rc, out = run_argv([sys.executable, os.path.join(where, task['seed'])], copy)
            if rc != 0:
                fails.append('%s: the seed script failed (exit %d): %s' % (tid, rc, tail(out)))
                continue

            rc_seeded, out_seeded = run_argv(accept, copy)
            if rc_seeded == 0:
                fails.append('%s: `%s` ACCEPTED the tree with the seed applied - the defect is not in the task'
                             % (tid, shown))
                continue

            rc, out = run_argv([sys.executable, os.path.join(where, task['fix'])], copy)
            if rc != 0:
                fails.append('%s: the reference fix failed (exit %d): %s' % (tid, rc, tail(out)))
                continue

            rc, out = run_argv(accept, copy)
            if rc != 0:
                fails.append('%s: still red after the reference fix (exit %d): %s' % (tid, rc, tail(out)))
                continue

            print('seed-selftest: %s: clean=PASS seeded=FAIL(%d) fixed=PASS' % (tid, rc_seeded))

    after = snapshot(root)
    if before != after:
        changed = sorted(set(before) | set(after))
        changed = [p for p in changed if before.get(p) != after.get(p)]
        fails.append('the selftest changed the real tree (%d file(s), e.g. %s) - a throwaway copy must leave the '
                     'source untouched' % (len(changed), ', '.join(changed[:3])))
    for f in fails:
        print('  FAIL ' + f)
    if fails:
        print('check-task-set: seed selftest FAILED')
        return 1
    print('check-task-set: seed selftest ok (%d task(s), %d required)' % (len(tasks), MIN_SEEDED))
    return 0


def main():
    ap = argparse.ArgumentParser(description='Validate the task set, and the score rule for manager-arbitrated runs.')
    ap.add_argument('--root', default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument('--score-rule', action='store_true',
                    help='print the rule applied to manager-arbitrated runs, and judge score records')
    ap.add_argument('--scores', default=None,
                    help='a score record, a list of them, or a directory of *.json to judge under the rule')
    ap.add_argument('--seed-selftest', action='store_true',
                    help='prove every task is red for its seed and green after its reference fix, on copies')
    ap.add_argument('--only', default='',
                    help='with --seed-selftest: comma-separated task ids to prove (default: every task)')
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    only = [x.strip() for x in a.only.split(',') if x.strip()]

    if a.seed_selftest:
        sys.exit(seed_selftest(root, only))

    if a.score_rule:
        print('check-task-set: rule %s for manager-arbitrated runs: %s' % (RULE_NAME, RULE_ONE_LINE))
        fails = []
        # Non-vacuity (README rule 7): the built-in bad fixture is the published comparison with its rule dropped,
        # and it must be refused; the same runs scored under the rule must be accepted.
        good = check_record(GOOD_RECORD, '<fixture:accepted>')
        bad = check_record(BAD_RECORD, '<fixture:refused>')
        if good:
            fails.append('<fixture:accepted>: the corrected comparison was refused: ' + '; '.join(good))
        if not bad:
            fails.append('<fixture:refused>: a manager run compared to a single model with no protocol and a '
                         'self-reported ensemble score was ACCEPTED - the rule is not being applied')
        else:
            print('check-task-set: refused the built-in fixture (%d reason(s)), e.g. %s' % (len(bad), bad[0]))
        half = check_record(HALF_RECORD, '<fixture:one-side>')
        if not half:
            fails.append('<fixture:one-side>: a manager-arbitrated comparison whose single-model side reports its '
                         'own number rather than a final score was ACCEPTED - the rule names every side')
        else:
            print('check-task-set: refused the half-applied fixture (%d reason(s)), e.g. %s' % (len(half), half[0]))
        if a.scores:
            paths = []
            if os.path.isdir(a.scores):
                paths = [os.path.join(a.scores, f) for f in sorted(os.listdir(a.scores)) if f.lower().endswith('.json')]
                if not paths:
                    fails.append('%s: no *.json records to judge' % a.scores)
            else:
                paths = [a.scores]
            for p in paths:
                try:
                    for label, rec in load_records(p):
                        fails.extend(check_record(rec, label))
                except (ValueError, OSError) as e:
                    fails.append('%s: %s' % (p, e))
        for f in fails:
            print('  FAIL ' + f)
        if fails:
            sys.exit(1)
        print('check-task-set: score rule ok')
        return

    count, fails = check_rows(root)
    print('check-task-set: %d row(s) under %s' % (count, os.path.join(root, 'docs', 'rows')))
    tasks, task_fails = load_tasks(root)
    fails.extend(task_fails)
    print('check-task-set: %d task(s) under %s' % (len(tasks), os.path.join(root, 'tasks')))
    for f in fails:
        print('  FAIL ' + f)
    if fails:
        sys.exit(1)
    print('check-task-set: ok')


if __name__ == '__main__':
    main()
