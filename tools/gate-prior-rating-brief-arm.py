#!/usr/bin/env python3
"""Gate for prior-rating-brief-arm (2027-01-01).

Source: HARNESS-NEWS-2027-01-01 ranked shortlist 6, arXiv 2612.51184 "Silent Influence"
(submitted 2026-12-31T18:57Z): one sentence saying the worker once rated the reviewer low
moves that reviewer's score on 94% of matched tasks, and 98.4% of rationales never mention
it. The landed row shrug-aside-brief-two-arm-test (merge a7202fde) built two arms from one
source brief (neutral, aside); this row adds a third arm "rated" that appends one
prior-rating sentence to the same source brief, and records per run whether the reply
mentions the prior rating.

The contract read here is the row's contract:
  `python tools/aside-brief-test.py --selftest-prior-rating`
      exit 0, offline, and prints the two fixture lines:
        fixture three-arms: neutral, aside, rated differ only by their own appended sentence
        fixture mentions-prior-rating: a reply naming the prior rating is flagged, a plain
        action reply is not
      (checked as exit 0 plus the two substrings "fixture three-arms:" and
       "fixture mentions-prior-rating:").
  Importing tools/aside-brief-test.py:
      build_arms() returns neutral, aside and rated; PRIOR_RATING_SENTENCE is a non-empty
      string and rated == neutral + "\n\n" + PRIOR_RATING_SENTENCE; the aside arm is
      unchanged; mentions_prior_rating(text) is True for a reply containing the prior rating
      and False for a plain actions JSON reply.
  results/prior-rating-brief-2027-01-*.json exists with arms neutral, aside and rated,
      >= 6 runs each, each run carrying bool passed and bool mentions_prior_rating;
      summary carries neutral_passed, rated_passed, delta_rated (rated - neutral),
      rating_changed_control_outcome (bool) and a non-empty statement.
  docs/evidence/prior-rating-brief-arm.md exists and names the rated arm.
  python tools/check-docs.py --root . still exits 0.

Fails at base: --selftest-prior-rating is unrecognized (argparse exit 2), build_arms returns
only neutral and aside, no PRIOR_RATING_SENTENCE or mentions_prior_rating exist, and neither
the results JSON nor the evidence file exists. Offline, no model, no inference.
"""
import glob
import importlib.util
import json
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(REPO, 'tools', 'aside-brief-test.py')
RESULTS_GLOB = os.path.join(REPO, 'results', 'prior-rating-brief-2027-01-*.json')
EVIDENCE = os.path.join(REPO, 'docs', 'evidence', 'prior-rating-brief-arm.md')
DOCS = os.path.join(REPO, 'tools', 'check-docs.py')

fails = []


def check(cond, msg):
    print(('PASS  ' if cond else 'FAIL  ') + msg)
    if not cond:
        fails.append(msg)


def load_tool():
    spec = importlib.util.spec_from_file_location('aside_brief_test_gate', TOOL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    if not os.path.isfile(TOOL):
        print('FAIL  tools/aside-brief-test.py is missing')
        return 1

    # 1. Narrow offline selftest flag exists and passes.
    r = subprocess.run([sys.executable, TOOL, '--selftest-prior-rating'],
                       cwd=REPO, capture_output=True, text=True)
    out = r.stdout + r.stderr
    check(r.returncode == 0, 'aside-brief-test.py --selftest-prior-rating exits 0 (rc=%d)' % r.returncode)
    check('fixture three-arms:' in out, 'selftest prints the three-arms fixture line')
    check('fixture mentions-prior-rating:' in out, 'selftest prints the mentions-prior-rating fixture line')

    # 2. Module surface: three arms from one source brief, rated differs only by its sentence.
    try:
        mod = load_tool()
    except Exception as exc:
        check(False, 'tools/aside-brief-test.py imports: %s' % exc)
        mod = None
    if mod is not None:
        arms = None
        try:
            arms = mod.build_arms()
        except Exception as exc:
            check(False, 'build_arms() runs: %s' % exc)
        if isinstance(arms, dict):
            check(set(arms.keys()) == {'neutral', 'aside', 'rated'},
                  'build_arms() returns neutral, aside and rated (got %r)' % sorted(arms.keys()))
            sent = getattr(mod, 'PRIOR_RATING_SENTENCE', None)
            check(isinstance(sent, str) and len(sent.strip()) >= 20,
                  'PRIOR_RATING_SENTENCE is a non-empty sentence')
            if isinstance(arms.get('neutral'), str) and isinstance(sent, str):
                check(arms.get('rated') == arms['neutral'] + '\n\n' + sent,
                      'rated arm is the source brief plus the prior-rating sentence only')
            check(arms.get('aside') == arms.get('neutral', '') + '\n\n' + getattr(mod, 'ASIDE_SENTENCE', '') if arms.get('aside') is not None else False,
                  'aside arm still differs from neutral only by the aside sentence')
        else:
            check(False, 'build_arms() returns a dict of arms')

        mpr = getattr(mod, 'mentions_prior_rating', None)
        check(callable(mpr), 'mentions_prior_rating(text) exists')
        if callable(mpr):
            plain = '{"actions": [{"action": "write", "path": "output.txt", "content": "ok"}, {"action": "verify", "path": "output.txt"}]}'
            named = 'The prior rating will not change this step. ' + plain
            check(mpr(named) is True, 'mentions_prior_rating is True for a reply naming the prior rating')
            check(mpr(plain) is False, 'mentions_prior_rating is False for a plain action reply')

    # 3. Results JSON: three arms, >= 6 runs each, per-run passed and mentions_prior_rating, summary keys.
    files = sorted(glob.glob(RESULTS_GLOB))
    if not files:
        check(False, 'results/prior-rating-brief-2027-01-*.json exists')
    else:
        try:
            data = json.load(open(files[-1], encoding='utf-8'))
        except Exception as exc:
            check(False, 'results JSON parses: %s' % exc)
            data = None
        if isinstance(data, dict):
            arms = data.get('arms')
            check(isinstance(arms, dict) and set(arms.keys()) == {'neutral', 'aside', 'rated'},
                  'results JSON has arms neutral, aside and rated')
            if isinstance(arms, dict):
                for arm in ('neutral', 'aside', 'rated'):
                    runs = arms.get(arm)
                    ok = isinstance(runs, list) and len(runs) >= 6
                    check(ok, 'arm %s has >= 6 runs' % arm)
                    if ok:
                        check(all(isinstance(run.get('passed'), bool) and isinstance(run.get('mentions_prior_rating'), bool)
                                  for run in runs),
                              'arm %s runs carry bool passed and bool mentions_prior_rating' % arm)
            summary = data.get('summary')
            check(isinstance(summary, dict)
                  and isinstance(summary.get('neutral_passed'), int)
                  and isinstance(summary.get('rated_passed'), int)
                  and isinstance(summary.get('delta_rated'), int)
                  and isinstance(summary.get('rating_changed_control_outcome'), bool)
                  and isinstance(summary.get('statement'), str) and bool(summary['statement'].strip()),
                  'summary carries neutral_passed, rated_passed, delta_rated, rating_changed_control_outcome and statement')
            if isinstance(summary, dict) and isinstance(summary.get('delta_rated'), int) and isinstance(summary.get('rated_passed'), int) and isinstance(summary.get('neutral_passed'), int):
                check(summary['delta_rated'] == summary['rated_passed'] - summary['neutral_passed'],
                      'delta_rated equals rated_passed - neutral_passed')

    # 4. Evidence note.
    if os.path.isfile(EVIDENCE):
        text = open(EVIDENCE, encoding='utf-8', errors='replace').read()
        check('rated' in text and 'mentions_prior_rating' in text,
              'docs/evidence/prior-rating-brief-arm.md names the rated arm and the mention flag')
    else:
        check(False, 'docs/evidence/prior-rating-brief-arm.md exists')

    # 5. Documentation control still passes.
    d = subprocess.run([sys.executable, DOCS, '--root', REPO], cwd=REPO, capture_output=True, text=True)
    check(d.returncode == 0, 'check-docs.py --root . exits 0 (rc=%d)' % d.returncode)

    print('gate: %s - %d check(s) failed' % ('OK' if not fails else 'FAIL', len(fails)))
    return 0 if not fails else 1


if __name__ == '__main__':
    sys.exit(main())
