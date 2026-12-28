#!/usr/bin/env python3
"""Attention-cost columns for a harness-compare results file: interruptions per task, post-hoc review minutes,
and cost per acceptance gate.

`tools/harness-compare.py` records wall time, tokens and gate outcomes, but not what a harness costs the person
watching it. Market 2026-12-07 (photos-posts/051.md): proactive output styles trade fewer check-ins for more diff
review; both halves are attention costs, so both belong beside minutes and tokens.

Fields read from each `kind: attempt` record:
  interruptions   - int, approval prompts / check-ins during the attempt; absent means not captured, never 0
  review_minutes  - float, minutes a person spent reviewing that attempt's diff afterwards; absent means not captured
  gates_passed    - int, acceptance gates passed by the attempt; when absent, 1 if `outcome == 'passed'` else 0
  tokens          - {'in': int, 'out': int}
  outcome, task, harness

The compare attempt schema does not yet write `interruptions` or `review_minutes`: the non-interactive arms run
with approvals bypassed (zero prompts by configuration), and post-hoc review is a human measurement that no run
can produce. Those columns therefore read `not captured` in today's reports, and are filled the moment a results
file carries the fields.

Usage:
  python tools/compare-attention-metrics.py --selftest
  python tools/compare-attention-metrics.py --results docs/HARNESS-COMPARE-<date>.results.jsonl [--json]
"""
import argparse
import json
import sys

INTERRUPTIONS_FIELD = 'interruptions'
REVIEW_MINUTES_FIELD = 'review_minutes'
GATES_FIELD = 'gates_passed'


def attempt_attention(record):
    """(interruptions, review_minutes) from one attempt record; None where the field is absent."""
    interruptions = record.get(INTERRUPTIONS_FIELD)
    review = record.get(REVIEW_MINUTES_FIELD)
    return (None if interruptions is None else float(interruptions),
            None if review is None else float(review))


def gates_passed(record):
    """Acceptance gates the attempt passed: the recorded count, else 1 for a passed outcome and 0 otherwise."""
    value = record.get(GATES_FIELD)
    if value is not None:
        return int(value)
    return 1 if str(record.get('outcome') or '') == 'passed' else 0


def attempt_tokens(record):
    """Total tokens (in + out) for one attempt, or None when its counters are missing."""
    tokens = record.get('tokens') or {}
    t_in, t_out = tokens.get('in'), tokens.get('out')
    if t_in is None or t_out is None:
        return None
    return int(t_in) + int(t_out)


def scored_attempts(records):
    """The attempt records that actually ran: a refused prompt never reached the arm, so it is not a task."""
    out = []
    for record in records:
        if record.get('kind') not in (None, 'attempt'):
            continue
        if str(record.get('outcome') or '').startswith('refused:'):
            continue
        out.append(record)
    return out


def latest_generation(attempts):
    """A cell's attempts from its latest run: a retried pair starts again at session 1."""
    for index in range(len(attempts) - 1, -1, -1):
        if attempts[index].get('session') == 1:
            return attempts[index:]
    return attempts


def harness_attention(records, task_count=None):
    """Aggregate attention metrics for one harness's attempt records.

    `interruptions_per_task` divides summed interruptions by the number of tasks that ran (a refused prompt is not
    a task). `review_minutes` is the summed post-hoc review time. `cost_per_gate` is tokens per acceptance gate
    passed. Every metric is None when any counted attempt lacks its source field - an absent field is announced,
    not read as zero.
    """
    attempts = scored_attempts(records)
    tasks = {record.get('task') for record in attempts if record.get('task') is not None}
    n_tasks = len(tasks) if task_count is None else task_count
    out = {'tasks': n_tasks, 'attempts': len(attempts),
           'interruptions_per_task': None, 'review_minutes': None, 'cost_per_gate': None}
    if not attempts or not n_tasks:
        return out
    attention = [attempt_attention(record) for record in attempts]
    if all(pair[0] is not None for pair in attention):
        out['interruptions_per_task'] = sum(pair[0] for pair in attention) / float(n_tasks)
    if all(pair[1] is not None for pair in attention):
        out['review_minutes'] = sum(pair[1] for pair in attention)
    tokens = [attempt_tokens(record) for record in attempts]
    gates = sum(gates_passed(record) for record in attempts)
    if all(value is not None for value in tokens) and gates > 0:
        out['cost_per_gate'] = sum(tokens) / float(gates)
    return out


def summarize(records):
    """Per-harness attention metrics keyed by harness name, from any mixed list of result records.

    A cell retried by a resumed run leaves more than one generation in the append-only file; only the latest
    generation (from its last session-1 record on) is counted, the same rule `harness-compare --report` uses.
    """
    by_harness = {}
    for record in records:
        if record.get('kind') not in (None, 'attempt'):
            continue
        name = record.get('harness') or '(unnamed)'
        by_harness.setdefault(name, []).append(record)
    summary = {}
    for name, attempts in by_harness.items():
        ordered = []
        grouped = {}
        for record in attempts:
            key = record.get('task')
            if key not in grouped:
                grouped[key] = []
                ordered.append(key)
            grouped[key].append(record)
        selected = []
        for key in ordered:
            selected.extend(latest_generation(grouped[key]))
        summary[name] = harness_attention(selected)
    return summary


def _fmt(value):
    return 'not captured' if value is None else '%.2f' % value


def format_summary(summary):
    lines = []
    for name in sorted(summary):
        metrics = summary[name]
        lines.append('%s: interruptions_per_task=%s review_minutes=%s cost_per_gate=%s'
                     % (name, _fmt(metrics['interruptions_per_task']), _fmt(metrics['review_minutes']),
                        _fmt(metrics['cost_per_gate'])))
    return '\n'.join(lines)


def load_records(path):
    records = []
    with open(path, encoding='utf-8') as fh:
        for line in fh:
            if line.strip():
                records.append(json.loads(line))
    return records


def selftest():
    fails = []
    synthetic = [
        {'kind': 'attempt', 'harness': 'synthetic', 'task': 'alpha', 'session': 1, 'outcome': 'passed',
         'interruptions': 3, 'review_minutes': 12.5, 'tokens': {'in': 1000, 'out': 500}},
        {'kind': 'attempt', 'harness': 'synthetic', 'task': 'beta', 'session': 1, 'outcome': 'failed',
         'interruptions': 1, 'review_minutes': 6.5, 'tokens': {'in': 200, 'out': 100}},
    ]
    summary = summarize(synthetic)
    got = summary.get('synthetic') or {}
    if abs((got.get('interruptions_per_task') or 0.0) - 2.0) > 1e-9:
        fails.append('interruptions_per_task is %r, not 2.0 (4 interruptions over 2 tasks)'
                     % got.get('interruptions_per_task'))
    if abs((got.get('review_minutes') or 0.0) - 19.0) > 1e-9:
        fails.append('review_minutes is %r, not 19.0 (12.5 + 6.5)' % got.get('review_minutes'))
    if abs((got.get('cost_per_gate') or 0.0) - 1800.0) > 1e-9:
        fails.append('cost_per_gate is %r, not 1800.0 (1800 tokens over 1 gate passed)' % got.get('cost_per_gate'))
    text = format_summary(summary)
    for key in ('interruptions_per_task', 'review_minutes', 'cost_per_gate'):
        if key not in text:
            fails.append('summary does not print %s: %r' % (key, text))
    # An absent field is None (not captured), never zero; a refused prompt is not a task.
    legacy = harness_attention([{'kind': 'attempt', 'harness': 'legacy', 'task': 'alpha', 'outcome': 'passed',
                                 'tokens': {'in': 10, 'out': 5}}])
    if legacy['interruptions_per_task'] is not None or legacy['review_minutes'] is not None:
        fails.append('an attempt without the fields produced a number instead of None: %r' % legacy)
    if legacy['cost_per_gate'] != 15.0:
        fails.append('cost_per_gate from tokens only is %r, not 15.0' % legacy['cost_per_gate'])
    refused = harness_attention([{'kind': 'attempt', 'harness': 'synthetic', 'task': 'gamma',
                                  'outcome': 'refused: prompt 9 > ctx 8', 'interruptions': 99,
                                  'review_minutes': 99.0, 'tokens': {'in': 0, 'out': 0}}])
    if refused['interruptions_per_task'] is not None or refused['review_minutes'] is not None:
        fails.append('a refused prompt was counted as a task: %r' % refused)
    retried = summarize([
        {'kind': 'attempt', 'harness': 'retried', 'task': 'alpha', 'session': 1,
         'outcome': 'refused: prompt 9 > ctx 8', 'interruptions': 5, 'review_minutes': 50.0,
         'tokens': {'in': 0, 'out': 0}},
        {'kind': 'attempt', 'harness': 'retried', 'task': 'alpha', 'session': 1,
         'outcome': 'passed', 'interruptions': 1, 'review_minutes': 3.0,
         'tokens': {'in': 10, 'out': 5}},
    ])
    got = retried.get('retried') or {}
    if got.get('interruptions_per_task') != 1.0 or got.get('review_minutes') != 3.0:
        fails.append('a retried cell kept the refused generation: %r' % got)
    print('compare-attention-metrics: selftest ok' if not fails else 'compare-attention-metrics: selftest FAIL')
    print(text)
    for fail in fails:
        print('  FAIL ' + fail)
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description='Attention-cost metrics from a harness-compare results file.')
    ap.add_argument('--selftest', action='store_true', help='run the synthetic-record selftest and exit')
    ap.add_argument('--results', help='harness-compare results.jsonl to summarize')
    ap.add_argument('--json', action='store_true', help='print the summary as JSON')
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    if args.results:
        summary = summarize(load_records(args.results))
        if args.json:
            print(json.dumps(summary, indent=2, sort_keys=True))
        else:
            print(format_summary(summary))
        return 0
    ap.error('give --selftest or --results <path>')


if __name__ == '__main__':
    sys.exit(main())
