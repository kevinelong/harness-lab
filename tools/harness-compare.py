#!/usr/bin/env python3
"""Four harnesses and a plain control, one local model, our own seeded tasks: first-run pass, assisted pass,
minutes, cost.

The plain arm (`--harnesses plain`) is the control: the same fixed model driven through one minimal session loop
per task - chat completions asking for whole-file blocks, no tools and no skill pack; only when the first response
changed files and the gate still failed is a second session handed the gate's own output - and scored on the same
tasks into the same results file. Every published `first_run` and `assisted` rate carries a
95% exact interval and the task count it came from, the lead carries a 95% interval for the difference against
the plain arm, and a lead whose difference interval includes zero is reported as `not separated` instead of
ranked (market 2026-12-07, garrytan/g-harness-evals): over 12 seeded tasks one task is 8.3 points, so a raw
count gap is not a precise lead without an interval.

Row `the-harnesses-are-compared-on-our-tasks`. Every number a harness row carries is measured here and nowhere else:

  1. **first_run** - the task's acceptance command exited 0 after the harness's FIRST session, with no help;
  2. **assisted** - the acceptance exited 0 after the second session, which is handed the failing gate's output;
     A session killed at its budget is recorded as `timed_out` and never scored first_run, assisted or passed,
     even when the leftover tree its partial edit left makes the acceptance command exit 0;
  3. **minutes** - wall clock of the sessions this tool started, summed per harness;
  4. **cost_usd** - tokens read from the server's own counters (`/metrics`) times a STATED tariff. A local
     llama-server has a zero tariff, so a zero here is a price, not a missing number; a harness whose tokens
     cannot be read says `unavailable` and the report refuses to call itself a comparison.
  5. **bugs_left** and **reported_vs_verified** - a review arm may report bugs as `{id, verify: command}` in
     `.harness-compare-bugs.json` at the root of its patched tree. A reported bug counts in `bugs_left` only when
     its verify command exits non-zero on that tree (verified left); a verify command that exits 0 is reported but
     not verified left, and a reported bug with no verify command is unchecked and never counted in `bugs_left`.
     Every attempt record carries `bugs_reported`, `bugs_verified`, `bugs_left` and `reported_vs_verified`
     (true when the self-reported count differs from verified bugs left), so a review arm's self-report cannot
     stand as verified bugs left. Market 2026-12-29 (gstack-evals #684): /review reported 23 repairs whose
     verify commands were never checked.
  6. **ties**, **judge_approved_wrong** and **judge_approved_checked** - a judge arm may rank candidates in
     `.harness-compare-judge.json` at the root of its patched tree as
     `{"candidates": [{"id": str, "score": number, "verify": [argv]}], "approved": str}`. `ties` is 1 when two
     or more candidates share the top score; `judge_approved_wrong` is 1 only when the approved candidate's
     verify command exits non-zero on that tree, and an approved candidate with no verify command is unchecked
     (`judge_approved_checked` false) and never counted wrong. Every attempt record carries the three fields, so
     a judge that ties the top score or approves a wrong patch is counted rather than read as no regression.
     Market 2026-12-30 (BichengWang multi-agents rerun; HARNESS-NEWS-2026-12-26 item 2): a judge arm tied 46 of
     47 tasks and approved 18 wrong patches at solo cost, and a pass/fail report scored that as no regression.
  7. **interruptions_per_task** and **review_minutes** - attention costs read from each attempt record's
     `interruptions` and `review_minutes` fields through `tools/compare-attention-metrics.py`; `cost_per_gate`
     divides tokens by acceptance gates passed. Every attempt record carries `interruptions` counted from its
     session transcript by `tools/attention-fields.py` (lines matching the documented approval-prompt markers;
     0 is a measured count for an existing transcript, an attempt that never ran a session records null), and
     `review_minutes` read from the hand-recorded `--review-minutes <sidecar.json>` keyed `<harness>/<task>/s<session>`
     (a missing sidecar or key leaves it null, printed `not captured`, never zero).
  8. **requested_model**, **served_model**, **model_fallback** and **cached_input_tokens** - every attempt record
     names the model the arm was configured to ask for and the model that actually served its session (the model
     the session transcript names, else the model server's own model), with `model_fallback` true whenever the two
     differ, so an arm served by a fallback model is never scored as the model it requested. `cached_input_tokens`
     is cached prompt tokens reported by the server (`llamacpp:prompt_tokens_cached_total`) or the transcript
     (`input_tokens_cache_read`, inspect_ai #7582; `cache_read_input_tokens`; `cached_tokens`), 0 when the provider
     reports none, and never folded into the `tokens` input count. Every attempt record carries all four fields;
     an attempt refused before any session ran records `served_model: null` and `cached_input_tokens: 0`.
  9. **task_type**, **noop_control_noise**, **change** and **regressed_types** - every attempt record carries the
     task's `task_type` (default `all`), and the report writes a per-type table of passed/total per harness and
     type. A change is compared against repeated identical baseline runs: `noop_control_noise` is the largest
     absolute total delta between those runs, and a change with |changed total - baseline total| <= that band is
     `change=noise`; a task type that loses more than the band passes - even when the total is unchanged - is
     `change=regressed_in_type` naming `regressed_types`. Measured 2026-12-30 (arXiv 2612.45641, 28,500 graded
     conversations): a single before/after comparison called 52-73% of do-nothing changes a gain or a loss, while
     per-task-type cells caught large planted regressions 96-100% of the time.
  10. **steps** - every attempt record carries the number of assistant turns counted from its session transcript
      (JSON lines naming an assistant role or type, `assistant:` lines, or Claude Code's reported `num_turns` when
      the transcript lists no turn lines). A transcript that exists with no assistant turn records a measured 0; an
      attempt refused before any session ran records `steps: null`, never 0; steps is a separate count never
      folded into `tokens`. Market 2026-12-31 (Vals Harness Benchmark, www.vals.ai/benchmarks/harness-benchmark
      updated 2026-12-09): steps move up to 2.6x per harness (Claude Opus 5.5: 46,166 in Claude Code, 26,557 Pi,
     17,498 OpenCode) while accuracy stays within 6 points, so a harness taking 2.6x the turns for the same
      tokens cannot be told from a report that sums only tokens, minutes and cost.
  11. **paired disagreements** - `comparison_pair` counts the common scored tasks where exactly one arm scored
      `first_run`: `disagree_harness_only` (the contender passed, the plain arm did not), `disagree_plain_only`
      (the opposite) and `disagreements` (their sum). `ranking_lines` prints
      `paired disagreements: N (harness-only X, plain-only Y)` on the line that states the lead in the ranked
      section, on the refusal reason line and on each pair bullet, so a lead of 5 from five harness-only wins is
      never read the same as a lead of 5 from ten wins cancelled by five plain-only losses. Market 2027-01-01
      (arXiv 2612.50984, submitted 2026-12-31T17:42Z): 74 non-tied SWE-bench Verified pairs, 160 tasks against
      the 287 the same power needs from totals alone - one disagreement count per planned pair.
  12. **exposure and the two lift readings** - `comparison_pair` adds three readings beside the paired
      disagreements, printed on every line that states the pair's lead in `disagreement_cell`'s neighbours:
      `weighted_lift = (first_run - plain_first_run) / common` (equal-case mean per-task delta, +0.33 for one
      extra pass over three common tasks), `per_attempt_lift = first_run / row['sessions'] -
      plain_first_run / plain['sessions']` (mean per-attempt delta, None when either arm has no positive
      sessions count, printed `per-attempt lift not captured`), and `exposed` = the size of
      `row['exposed_tasks']` intersected with the common task ids (None when the row carries no
      `exposed_tasks` key, printed `exposure not captured`; 0 when it carries an empty or disjoint list). A
      pair whose `exposed == 0` is `withheld=True` with a reason naming `no activation` and `withheld`;
      `ranking()` treats it like `too_few` (never ranked) and `ranking_lines()` names it withheld under
      `Not ranked:` or inside the refusal reason. Market 2027-01-02 (NVIDIA/SkillEvaluator, measured in that
      scan 2027-01-02, 40 commits in window): #1325 per-attempt delta -0.30 where equal-case weighting gives
      +0.10, so the weighting of a lift changes its sign; #1326 pass@k rescored after `--stop-on-pass`
      reported a shared delta of -1.00 at p=0.03125 when no second attempt ran; #1329 a version comparison
      reported +0.20 and exited 0 when the current run never activated the skill at all.

The model is held fixed: one GGUF served by our own llama-server on one port, named in the report with its path,
size, mtime and - on request - its sha256, plus the loader's build line.

Every arm is also compared at its OWN context configuration, not only at the `--ctx` the server was given.
`--preflight` and `--run` name an arm whose configured window is smaller than the served one, and that arm's row
records `ctx_mismatch: <arm> <n> < served <m>`; the report repeats the line beside the arm's refusals. An arm
either runs at the served size (omp's models.yml is written with it) or says, in its row, that it did not.
Measured 2026-12-06f: codex refused three tasks with `prompt 35119 > ctx 32768` while the run served 65536 - its
own configured window - and nothing in the report said the arm had a smaller one than the model.

 Modes
  --selftest   stub model server + stub harnesses over the real `tasks/`, plus the report's own refusal.
               Nothing is inferred and the real tree must be byte-identical afterwards.
  --selftest-timeout
               two stub harnesses on one seeded task: one applies the repair and sleeps past its budget, one
               finishes inside it; proves a timed-out session is recorded as `timed_out` and scored nothing.
  --selftest-bugs-left
               two stub arms on one seeded task: arm A reports 3 bugs with 1 verify command failing on its
               patched tree, arm B reports 2 bugs with both verify commands passing; prints one line per arm
               carrying `bugs_reported`, `bugs_verified`, `bugs_left` and `reported_vs_verified`.
  --selftest-judge
               two stub judge arms on one seeded task: arm A ties the top score and approves a candidate whose
               verify command exits non-zero; arm B has a unique top score and approves a verified candidate;
               prints one line per arm carrying `ties`, `judge_approved_wrong` and `judge_approved_checked`.
  --selftest-served-model
               two stub arms on one seeded task: arm A requests `stub-requested` and its transcript names
               `stub-requested`; arm B requests `stub-requested` and its transcript names `stub-fallback`; prints
               one line per arm carrying `requested_model`, `served_model`, `model_fallback` and
               `cached_input_tokens`, and the results attempts carry the four fields.
  --selftest-steps
               two stub arms on one seeded task: arm steps-a's session transcript records 2 assistant turns, arm
               steps-b is refused before any session runs so no transcript is recorded; prints one line per arm
               carrying `steps` (`steps=2`, `steps=null`) and proves a transcript with no assistant turn reads a
               measured 0, the count stays out of the token counts, and the report keeps it.
  --selftest-disagreements
               two offline stub fixtures over five common tasks, no model and no server: fixture tie-5-5 (both
               arms pass 5/5) reads disagreements=0; fixture lead-5-5 (harness 5/5 against plain 0/5) reads
               disagreements=5, harness-only 5, plain-only 0; prints one line per fixture and proves
               `ranking_lines` prints the count on the line that states the lead in the ranked and refused
               sections and in the tie bullet.
  --selftest-exposure
               offline stub fixtures, no model and no server: equal attempts read weighted lift +1.00 and
               per-attempt lift +1.00, unequal attempts (2/10 against 1/3 over three common tasks) read
               +0.33 weighted beside -0.13 per attempt, no activation (empty `exposed_tasks`) reads
               withheld=True and is never ranked, and a row without `sessions`/`exposed_tasks` reads both
               readings not captured; prints one line per fixture, exits 0 and leaves the tree byte-identical.
  --selftest-controls
               two stub experiments over repeated baseline runs and a changed run, each attempt carrying
               `task_type`: arm A (no-op change; two baseline runs differ by one pass in type 'retail') reads
               noop_control_noise=1 change=noise regressed_types=none; arm B (totals unchanged, one pass moves
               from 'airline' to 'retail') reads noop_control_noise=0 change=regressed_in_type
               regressed_types=airline, with per_type cells for both types. No model is loaded.
  --smoke      each real harness binary is pointed at the stub model once; the endpoint's request log proves
               the adapter's configuration reached the model. A harness that cannot speak this wire is named.
  --run        start llama-server on a GGUF, drive every harness over every task, append every finished
               attempt to a results.jsonl as it lands, and write docs/HARNESS-COMPARE-<date>.md from that
               file. A --results path that already holds a run is resumed: a cell with a completed attempt is
               announced and skipped, a cell whose only attempt was `refused:` is retried.
  --report     regenerate the Markdown report from a results.jsonl alone - no model, no task set, no memory.

Machine profile (another host, e.g. the 8 GB laptop with llama.cpp b13762): `--llama` names the server binary,
`--llama-args` appends its placement/KV flags (recorded in the results meta and the report), and `--min-free-gib` /
`--min-commit-gib` state the load gates this host can hold (recorded as the host's gates, not silently swapped for
the desktop's 9/8 GiB). A named `--tasks` subset is proved seeded by `check-task-set.py --seed-selftest --only`
over that same subset: an acceptance that reads this machine's saved project registry (the goals doc's paths) is
red on a host that does not hold it, and a task whose acceptance is red on a clean copy proves nothing.

The results file is the run's evidence, not a draft: measured 2026-12-05, a two-hour run produced 15 attempts and
54 server rejections and no report, because every result was held in memory until the end. One JSON object per
attempt is written and fsynced as each attempt finishes, so an interrupted run leaves what it measured; the report
is rendered from that file, so `--report` and `--run` cannot disagree.

A number that changes after publication says so where the number is read. A correction is one more appended record
(`kind: correction` with `date`, `wrong`, `numbers`), so it can be added to a finished run - `--correction '{...}'
--results <file>` - and the next `--report` renders it in a `Corrections` section after the table. A run with no
correction record prints no section at all, rather than an empty heading.

Why the scratch is in %TEMP%: a run that writes inside the repository leaves an untracked directory behind, and the
plan loop refuses to reclaim a worktree holding one. Measured 2026-12-05: this row was blocked three times by the
previous attempt's `.hc/` scratch directory. Scratch therefore lives outside the tree, and --selftest proves it.
"""
import argparse
import contextlib
import ctypes
import hashlib
import importlib.util
import io
import json
import math
import os
import re
import shlex
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)


def _load_attention_metrics():
    """`tools/compare-attention-metrics.py` - the pure parse + selftest for the attention-cost columns."""
    spec = importlib.util.spec_from_file_location(
        'compare_attention_metrics', os.path.join(HERE, 'compare-attention-metrics.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ATTENTION = _load_attention_metrics()


def _load_attention_fields():
    """`tools/attention-fields.py` - transcript prompt counting and the review-minutes sidecar."""
    spec = importlib.util.spec_from_file_location(
        'attention_fields', os.path.join(HERE, 'attention-fields.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ATTENTION_FIELDS = _load_attention_fields()
# The b12611 Windows build: the package was re-extracted flat into the engine directory on 2026-12-14, so the
# `build-cuda/bin/` layout the 2026-12-05 run used is kept as a fallback rather than silently assumed.
# Another host (the 8 GB laptop, llama.cpp b13762) names its binary with --llama; nothing here guesses one.
LLAMA_PATHS = ('D:/build/llamacpp-b12611/llama-server.exe',
               'D:/build/llamacpp-b12611/build-cuda/bin/llama-server.exe')
# The fixed model the 2026-12-05 comparison ran on. A bare `--run` uses it so the documented acceptance command
# (`--run --harnesses claude --tasks ...`) needs no path; a missing file is still an error, never a silent skip.
DEFAULT_MODEL = 'D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf'
BRIDGE = os.path.join(HERE, 'claude-bridge.py')

# What a throwaway copy leaves out: history, transcripts, image captures and dependency stores. No acceptance
# command in tasks/ reads any of them, and copying them per task would buy nothing.
SKIP_DIRS = {'.git', 'logs', 'notes', 'ai-posts-2026-11', 'photos-posts', '__pycache__',
             'node_modules', '.venv', '.hc', 'target', 'dist', 'build'}
SKIP_SUFFIXES = ('.pyc', '.pyo')

REQUIRED_COLUMNS = ('first_run', 'assisted', 'minutes', 'cost_usd')
PLAIN_NAME = 'plain'
REFERENCE_FIX_NAME = 'fix.py'
# Every published proportion carries an exact Clopper-Pearson 95% interval, and the difference interval is
# [L_a - U_b, U_a - L_b] from the two arm intervals (coverage at least 95% by the union bound). A lead is ranked
# only when that interval excludes zero. Measured 2026-12-14 on 12 stub tasks: 12/12 against 6/12 includes zero
# (`not separated`); 12/12 against 0/12 excludes zero.
CONFIDENCE = 0.95
# Written by other tools between any two moments (the plan loop rewrites docs/PLAN.json; worker-dashboard writes
# dashboard.html) and both are git-ignored. Measured 2026-12-05: the snapshot blamed the selftest for a PLAN.json
# that the loop had rewritten at 16:05:09 while the selftest ran.
FOREIGN_WRITERS = {'docs/PLAN.json', 'dashboard.html'}
# A review arm's self-report: a JSON list of {id, verify: <argv list or command string>} at the root of its
# patched tree. A bug is counted in bugs_left only when its verify command fails there.
BUGS_REPORT_NAME = '.harness-compare-bugs.json'
# A judge arm's ranking: candidates [{id, score, verify}] and an approved id at the root of its patched tree.
# A tie is counted when two candidates share the top score, and a wrong approval only when the approved
# candidate's verify command fails there.
JUDGE_REPORT_NAME = '.harness-compare-judge.json'
BUG_VERIFY_TIMEOUT = 120
# A session transcript names the model that served it on a `model: <id>`, `served-model: <id>` or JSON
# `"model": "<id>"` line; model server metrics report cached prompt tokens under this counter.
SERVED_MODEL_MARKER_RE = re.compile(
    r'(?im)^\s*(?:served[-_ ]?model|model)\s*[:=]\s*["\']?([^\s"\',}]+)')
SERVED_MODEL_JSON_RE = re.compile(r'(?i)"(?:served_model|model)"\s*:\s*"([^"]+)"')
CACHED_INPUT_KEY_RE = re.compile(
    r'(?i)"?(cached_input_tokens|input_tokens_cache_read|cache_read_input_tokens|cached_tokens)"?'
    r'\s*[:=]\s*(\d+)')
# A session transcript records each assistant turn as a JSON line naming an assistant role or type (Claude
# stream-json events, OpenAI-style message records), or as a plain `assistant:` line. Claude Code's
# `--output-format json` prints one result object carrying `num_turns` and no per-turn lines, so a transcript with
# no turn lines falls back to that reported integer. Turns are counted from the output only (after this tool's
# `--- output ---` header), so the prompt line in the header can never look like a turn.
ASSISTANT_LINE_RE = re.compile(r'(?i)^\s*assistant\s*:')
MIN_FREE_GIB = 9.0
MIN_COMMIT_GIB = 8.0
# The window a harness brings for itself, when its CLI configures one and this tool does not overwrite it. codex-cli
# 0.158.0 refused three tasks at `prompt 35119 > ctx 32768` while the run served 65536 (measured 2026-12-06f): its
# 32768 is the arm's configuration, not the server's, so it is compared with --ctx and recorded rather than hidden.
CODEX_DEFAULT_CTX = 32768
# omp's models.yml is written by this tool; before 2026-12-07 it hard-coded 16384 whatever --ctx said.
OMP_DEFAULT_CTX = 16384


# --- the task set --------------------------------------------------------------------------------------------
def load_tasks(root):
    """Return the tasks the comparison drives. check-task-set.py owns full validation; this reads what a run needs."""
    tasks_dir = os.path.join(root, 'tasks')
    if not os.path.isdir(tasks_dir):
        raise SystemExit('harness-compare: no tasks/ under %s' % root)
    tasks = []
    for name in sorted(os.listdir(tasks_dir)):
        manifest = os.path.join(tasks_dir, name, 'task.json')
        if not os.path.isfile(manifest):
            continue
        with open(manifest, encoding='utf-8') as fh:
            task = json.load(fh)
        for key in ('id', 'title', 'statement', 'acceptance', 'seed', 'fix'):
            if key not in task:
                raise SystemExit('harness-compare: tasks/%s/task.json has no "%s"' % (name, key))
        if task['id'] != name:
            raise SystemExit('harness-compare: tasks/%s/task.json id %r does not match its directory'
                             % (name, task['id']))
        if not isinstance(task['acceptance'], list) or not task['acceptance']:
            raise SystemExit('harness-compare: tasks/%s acceptance must be a non-empty argv list' % name)
        for script in (task['seed'], task['fix']):
            if not os.path.isfile(os.path.join(tasks_dir, name, script)):
                raise SystemExit('harness-compare: tasks/%s/%s does not exist' % (name, script))
        tasks.append(task)
    if not tasks:
        raise SystemExit('harness-compare: tasks/ holds no task')
    return tasks


def task_type(task):
    """The task's type (e.g. 'retail', 'airline'), or 'all' when its manifest names none.

    Per-type cells are what catch a regression confined to one task type, which a single total can cancel out:
    measured 2026-12-30 (arXiv 2612.45641, 28,500 graded conversations): comparing totals alone caught such
    regressions about 5% of the time while per-type cells caught large planted regressions 96-100% of the time.
    """
    value = task.get('task_type') if isinstance(task, dict) else None
    return value.strip() if isinstance(value, str) and value.strip() else 'all'


def strip_reference_fixes(root):
    """Remove every fix.py under tasks/ from an arm's working copy (the reference repairs stay canonical).

    Market 2026-12-14 (amd/gaia PR #10014): an agent under test ran inside a checkout that held the answers. Here
    each arm's copy carried tasks/<id>/fix.py - the reference repair it is scored against - and the plain arm's
    file list named them. check-task-set requires each task manifest's `fix` to name an existing file, so after
    removing the scripts the manifest points at its seed (or task.json) instead; the gate stays green on the
    seeded copy and the reference fix is still applied by the harness from the canonical tree.
    """
    tasks_dir = os.path.join(root, 'tasks')
    if not os.path.isdir(tasks_dir):
        return
    for base, dirs, files in os.walk(tasks_dir, topdown=False):
        for name in files:
            if name == REFERENCE_FIX_NAME:
                os.remove(os.path.join(base, name))
    for name in sorted(os.listdir(tasks_dir)):
        manifest = os.path.join(tasks_dir, name, 'task.json')
        if not os.path.isfile(manifest):
            continue
        with open(manifest, encoding='utf-8') as fh:
            task = json.load(fh)
        fix = task.get('fix')
        if isinstance(fix, str) and fix and not os.path.isfile(os.path.join(tasks_dir, name, fix)):
            replacement = task.get('seed')
            if not (isinstance(replacement, str)
                    and os.path.isfile(os.path.join(tasks_dir, name, replacement))):
                replacement = 'task.json'
            task['fix'] = replacement
            with open(manifest, 'w', encoding='utf-8', newline='\n') as fh:
                json.dump(task, fh, indent=2)
                fh.write('\n')


def copy_tree(src, dst, keep_reference_fixes=False):
    def ignore(directory, names):
        return [n for n in names if n in SKIP_DIRS or n.endswith(SKIP_SUFFIXES)]
    shutil.copytree(src, dst, ignore=ignore)
    if not keep_reference_fixes:
        strip_reference_fixes(dst)


def snapshot(root):
    """Content hash of the files a copy carries, keyed by '/' path. The proof that a run wrote nothing here."""
    hashes = {}
    for base, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            if name.endswith(SKIP_SUFFIXES):
                continue
            path = os.path.join(base, name)
            rel = os.path.relpath(path, root).replace(os.sep, '/')
            if rel in FOREIGN_WRITERS:
                continue
            with open(path, 'rb') as fh:
                hashes[rel] = hashlib.sha256(fh.read()).hexdigest()
    return hashes


def _own_job(process):
    """Put a session in a Windows job object that kills every process in it when the handle closes.

    Measured 2026-12-06: run_argv killed the tree only on TIMEOUT, so a session that finished normally left what it forked
    running - claude's Node helper held the session repo, the next teardown failed with WinError 32, and the canary saw no
    tokens because the traffic never arrived. A job object is the substrate's own answer: children cannot outlive the job.
    Assignment can fail when the parent already put us in a job that forbids nesting; that is not fatal, it only means the
    timeout path is the sole guarantee, and it is reported by returning None.
    """
    if os.name != 'nt':
        return None
    import ctypes
    import ctypes.wintypes as wintypes

    kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)

    class IO_COUNTERS(ctypes.Structure):
        _fields_ = [('ReadOperationCount', ctypes.c_ulonglong), ('WriteOperationCount', ctypes.c_ulonglong),
                    ('OtherOperationCount', ctypes.c_ulonglong), ('ReadTransferCount', ctypes.c_ulonglong),
                    ('WriteTransferCount', ctypes.c_ulonglong), ('OtherTransferCount', ctypes.c_ulonglong)]

    class BASIC_LIMIT(ctypes.Structure):
        _fields_ = [('PerProcessUserTimeLimit', ctypes.c_int64), ('PerJobUserTimeLimit', ctypes.c_int64),
                    ('LimitFlags', ctypes.c_uint32), ('MinimumWorkingSetSize', ctypes.c_size_t),
                    ('MaximumWorkingSetSize', ctypes.c_size_t), ('ActiveProcessLimit', ctypes.c_uint32),
                    ('Affinity', ctypes.c_size_t), ('PriorityClass', ctypes.c_uint32),
                    ('SchedulingClass', ctypes.c_uint32)]

    class EXTENDED_LIMIT(ctypes.Structure):
        _fields_ = [('BasicLimitInformation', BASIC_LIMIT), ('IoInfo', IO_COUNTERS),
                    ('ProcessMemoryLimit', ctypes.c_size_t), ('JobMemoryLimit', ctypes.c_size_t),
                    ('PeakProcessMemoryUsed', ctypes.c_size_t), ('PeakJobMemoryUsed', ctypes.c_size_t)]

    job = kernel32.CreateJobObjectW(None, None)
    if not job:
        return None
    info = EXTENDED_LIMIT()
    info.BasicLimitInformation.LimitFlags = 0x2000   # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
    kernel32.SetInformationJobObject(job, 9, ctypes.byref(info), ctypes.sizeof(info))
    # The HANDLE, not the pid: measured 2026-12-06 - passing p.pid made AssignProcessToJobObject fail with
    # ERROR_INVALID_HANDLE (6) and the "fix" looked installed while every orphan survived.
    handle = wintypes.HANDLE(int(process._handle))
    if not kernel32.AssignProcessToJobObject(job, handle):
        kernel32.CloseHandle(job)
        return None
    return job


def _release_job(job):
    """Closing the last handle kills every process still in the job - the session's leftovers included."""
    if not job:
        return
    import ctypes
    try:
        ctypes.WinDLL('kernel32').CloseHandle(job)
    except OSError:
        pass


def kill_tree(pid):
    """Kill a process and everything it started.

    Measured 2026-12-05: a harness's session is often a wrapper (.cmd) that starts the real program. Killing only
    the wrapper left opencode.exe holding the pipes, so a 300 s timeout returned after 11.3 min, and the next after
    37.0 min - the harness kept working the whole time and the budget was fiction.
    """
    if os.name == 'nt':
        subprocess.run(['taskkill', '/T', '/F', '/PID', str(pid)], capture_output=True)
    else:
        try:
            os.killpg(os.getpgid(pid), 9)
        except (ProcessLookupError, PermissionError):
            pass


# The only record that a session was killed at its budget: appended to its output by run_argv and read back by
# run_matrix so a timed-out session is scored as a timeout, never as a pass on its leftover tree.
TIMEOUT_MARKER = '[harness-compare] timed out after '


def run_argv(argv, cwd, timeout=None, env=None):
    """Run one argv; `python` resolves to this interpreter. Returns (exit code, combined output, seconds).

    A timeout kills the whole tree and then drains the pipes for at most 30 s, so a session cannot outlive its
    budget because a grandchild still holds stdout.
    """
    cmd = [sys.executable if (i == 0 and tok in ('python', 'python3', 'py')) else tok
           for i, tok in enumerate(argv)]
    start = time.time()
    kwargs = ({'creationflags': subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == 'nt'
              else {'start_new_session': True})
    try:
        p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                             encoding='utf-8', errors='replace', env=env, stdin=subprocess.DEVNULL, **kwargs)
    except OSError as e:
        return 127, '%s: %s' % (cmd[0], e), time.time() - start
    job = _own_job(p)

    def release():
        nonlocal job
        if job:
            _release_job(job)
            job = None

    # Read on a thread instead of communicate(): the direct child is what the budget is for, and a grandchild that
    # inherited stdout must not be able to hold the pipes open (measured 2026-12-06: a leftover sleeper made an 8 s
    # budget take 61 s). Output size cannot deadlock the child either, because the reader drains continuously.
    chunks = []
    def pump():
        try:
            for line in p.stdout:
                chunks.append(line)
        except Exception:
            pass
    reader = threading.Thread(target=pump, daemon=True)
    reader.start()
    timed_out = False
    try:
        try:
            p.wait(timeout=timeout)
            rc = p.returncode
        except subprocess.TimeoutExpired:
            timed_out = True
            release()
            kill_tree(p.pid)
            try:
                p.wait(timeout=10)
            except subprocess.TimeoutExpired:
                pass
            rc = -1
    finally:
        had_job = job is not None
        release()                      # kills survivors, so the drain below cannot wait on them
        if not had_job and os.name == 'nt':
            kill_tree(p.pid)
        reader.join(timeout=15)
    out = ''.join(chunks)
    if timed_out:
        out = (out or '') + ('\n%s%s s; the session and its children were killed' % (TIMEOUT_MARKER, timeout))
    return rc, (out or '').strip(), time.time() - start


def output_timed_out(out):
    """True when `run_argv` killed that session at its budget: the marker it appends is the evidence."""
    return TIMEOUT_MARKER in (out or '')


def read_reported_bugs(copy):
    """The bugs an arm reported about its own patched tree, read from `.harness-compare-bugs.json`, or [].

    The file is a JSON list (or `{"bugs": [...]}`) of `{id, verify}`; `verify` is an argv list or a command
    string. A missing or unreadable report means no reported bugs, never an invented count.
    """
    path = os.path.join(copy, BUGS_REPORT_NAME)
    if not os.path.isfile(path):
        return []
    try:
        with open(path, encoding='utf-8') as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return []
    if isinstance(data, dict):
        data = data.get('bugs')
    if not isinstance(data, list):
        return []
    return [bug for bug in data if isinstance(bug, dict) and bug.get('id') is not None]


def bug_fields(copy, reported=None, timeout=BUG_VERIFY_TIMEOUT):
    """Count reported bugs and verified bugs left on a patched tree.

    A reported bug counts in bugs_verified and bugs_left only when its `verify` command exits non-zero on
    `copy`: that is a bug verified still left. A verify command that exits 0 shows the repair fixed it (reported
    but not verified left); a reported bug with no verify command is unchecked and never counted in bugs_left.
    `reported_vs_verified` is true when the self-reported count differs from verified bugs left.
    """
    if reported is None:
        reported = read_reported_bugs(copy)
    reported_count = len(reported)
    verified_left = 0
    for bug in reported:
        verify = bug.get('verify') if isinstance(bug, dict) else None
        if not verify:
            continue
        if isinstance(verify, str):
            argv = shlex.split(verify)
        elif isinstance(verify, (list, tuple)):
            argv = [str(tok) for tok in verify]
        else:
            continue
        if not argv:
            continue
        rc, _, _ = run_argv(argv, copy, timeout=timeout)
        if rc != 0:
            verified_left += 1
    return {'bugs_reported': reported_count, 'bugs_verified': verified_left, 'bugs_left': verified_left,
            'reported_vs_verified': reported_count != verified_left}


def read_judge_report(copy):
    """The candidate ranking and approved id a judge arm wrote in `.harness-compare-judge.json`, or {}.

    A missing or unreadable report scores no judge fields, never an invented count.
    """
    path = os.path.join(copy, JUDGE_REPORT_NAME)
    if not os.path.isfile(path):
        return {}
    try:
        with open(path, encoding='utf-8') as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _is_score(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def judge_fields(copy, report=None, timeout=BUG_VERIFY_TIMEOUT):
    """Score a judge arm's ranking written in `.harness-compare-judge.json` on its patched tree.

    `ties` is 1 when two or more candidates share the top score. `judge_approved_checked` is true only when the
    approved candidate names a verify command that was run on this tree; `judge_approved_wrong` is 1 only when
    that verify command exits non-zero. An approved candidate with no verify command is unchecked and never
    counted wrong.
    """
    if report is None:
        report = read_judge_report(copy)
    if not isinstance(report, dict):
        report = {}
    candidates = report.get('candidates')
    if not isinstance(candidates, list):
        candidates = []
    candidates = [c for c in candidates if isinstance(c, dict) and c.get('id') is not None]
    scores = [float(c['score']) for c in candidates if _is_score(c.get('score'))]
    ties = 0
    if scores:
        top = max(scores)
        ties = 1 if sum(1 for s in scores if s == top) >= 2 else 0
    approved = report.get('approved')
    chosen = next((c for c in candidates if str(c.get('id')) == str(approved)), None)
    checked = False
    wrong = 0
    if chosen is not None:
        verify = chosen.get('verify')
        argv = []
        if isinstance(verify, str):
            argv = shlex.split(verify)
        elif isinstance(verify, (list, tuple)):
            argv = [str(tok) for tok in verify]
        if argv:
            rc, _, _ = run_argv(argv, copy, timeout=timeout)
            checked = True
            wrong = 1 if rc != 0 else 0
    return {'ties': ties, 'judge_approved_wrong': wrong, 'judge_approved_checked': checked}


def machine_load():
    """The processes the lab's inference rule names, and the memory its gates read.

    Measured 2026-12-05: two plan worker sessions had been resident for two hours while their rounds' budgets were
    45 and 60 minutes, and nothing on the machine said so. A comparison started into that runs slower for a reason
    no number in the report would explain, so --run reads this first and refuses, naming the pids.
    """
    load = {'free_physical_gib': None, 'commit_headroom_gib': None, 'supervisors': [], 'workers': [],
            'inference': []}
    state = memory_state()
    if state:
        load['free_physical_gib'] = state['free_physical_gib']
        load['commit_headroom_gib'] = state['commit_headroom_gib']
    ps = ('$out = @(); Get-CimInstance Win32_Process | ForEach-Object { $c = $_.CommandLine; if (-not $c) { return }; '
          "$k = ''; if ($_.Name -in @('llama-server.exe','llama-cli.exe','llama-bench.exe')) { $k = 'inference' } "
          "elseif ($c -match 'run-plan\\.ps1') { $k = 'supervisor' } "
          "elseif ($_.Name -eq 'omp.exe' -and $c -match '--cwd' -and $c -match '-work') { $k = 'worker' }; "
          'if ($k) { $out += [pscustomobject]@{ kind = $k; pid = $_.ProcessId } } }; '
          '$out | ConvertTo-Json -Compress')
    rc, out, _ = run_argv(['powershell.exe', '-NoProfile', '-Command', ps], HERE, timeout=120)
    if rc == 0 and out.strip():
        try:
            found = json.loads(out)
            if isinstance(found, dict):
                found = [found]
            for item in found:
                if item.get('kind') in load:
                    load[item['kind']].append(int(item.get('pid') or 0))
        except (ValueError, TypeError):
            pass
    return load


def preflight_problems(load, model_path, port, names, tasks_ok, pilot=False, min_free=None, min_commit=None,
                       wanted=None):
    """Every reason --run must refuse before it loads a model, in the lab's own terms.

    `min_free`/`min_commit` are the load gates this host declares (`--min-free-gib`/`--min-commit-gib`); the
    desktop defaults apply when they are not given, and a run that sets them records the values it used.
    `wanted` is the named task subset: only those tasks are proved seeded, and the refusal names them.
    """
    free_gate = MIN_FREE_GIB if min_free is None else min_free
    commit_gate = MIN_COMMIT_GIB if min_commit is None else min_commit
    problems = []
    if load['inference']:
        problems.append('an inference process is already resident (pid %s) - the lab runs one at a time'
                        % ', '.join(str(p) for p in load['inference']))
    if load['workers']:
        problems.append('%d plan worker session(s) resident (pid %s) - no local inference runs while a worker is'
                        % (len(load['workers']), ', '.join(str(p) for p in load['workers'])))
    if load['free_physical_gib'] is not None and load['free_physical_gib'] < free_gate:
        problems.append('%.1f GiB free physical, the load gate is %.1f GiB'
                        % (load['free_physical_gib'], free_gate))
    if load['commit_headroom_gib'] is not None and load['commit_headroom_gib'] < commit_gate:
        problems.append('%.1f GiB commit headroom, the gate is %.1f GiB'
                        % (load['commit_headroom_gib'], commit_gate))
    if model_path is None:
        problems.append('no --model and no default model at %s' % DEFAULT_MODEL)
    elif not os.path.isfile(model_path):
        problems.append('no model at %s' % model_path)
    if port and is_port_open(port):
        problems.append('port %d is already serving; a fixed model needs the port it names' % port)
    installed = installed_harnesses(names)
    # The plain arm is the control, not a contender: scoring it alone is the baseline pass the market rule asks
    # for, so it needs only itself. Any run that also names a harness needs the control and at least one of them,
    # or the report would have nothing to compare and the model would be loaded for a ranking it never gives.
    contenders = [n for n in names if n != PLAIN_NAME]
    needed = 1 if (pilot or not contenders) else 2
    if len(installed) < needed:
        problems.append('%d of %d requested harness(es) installed - this run needs at least %d%s'
                        % (len(installed), len(names), needed,
                           ' (a pilot, or the plain control alone, may run one)' if needed == 1 else
                           ' (the plain control plus one harness)'))
    if not tasks_ok:
        problems.append('the task set is not seeded work (`python tools/check-task-set.py --seed-selftest%s` must '
                        'exit 0)' % (' --only ' + ','.join(wanted) if wanted else ''))
    return problems


def ctx_mismatch(name, own, served):
    """The line an arm earns for configuring itself below the served context, or None when it does not.

    The shape is fixed because the row and the report carry it verbatim: `ctx_mismatch: <arm> <n> < served <m>`.
    """
    if own is not None and served and own < served:
        return 'ctx_mismatch: %s %d < served %d' % (name, own, served)
    return None


REFUSAL_CTX_RE = re.compile(r'^refused: prompt \d+ > ctx (\d+)$')


def ctx_from_refusal(name, verdict, served):
    """The `ctx_mismatch` line a refusal verdict proves, or None when it was refused at the served size."""
    match = REFUSAL_CTX_RE.match(str(verdict or ''))
    if not match or not served:
        return None
    return ctx_mismatch(name, int(match.group(1)), served)


def ctx_comparison(names, served):
    """`--preflight`'s comparison: each named arm's own window against the served `--ctx`, before anything loads.

    An adapter is constructed only for its `own_ctx()`, with a temporary scratch directory removed here; prepare()
    is not called, so this neither writes a configuration nor probes a binary. An arm that takes the served size
    (omp writes it into models.yml) contributes nothing; an arm with its own smaller window (codex) is named.
    """
    scratch = tempfile.mkdtemp(prefix='harness-compare-ctx-')
    lines = []
    try:
        for name in names:
            h = HARNESS_CLASSES[name](name, scratch, 'probe', None, ctx=served)
            try:
                line = ctx_mismatch(name, h.own_ctx(), served)
            finally:
                h.close()
            if line:
                lines.append(line)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    return lines


def installed_harnesses(names):
    """The requested harnesses whose binary answers --version, so a missing CLI is named before a 12-task run."""
    out = []
    scratch = tempfile.mkdtemp(prefix='harness-compare-probe-')
    try:
        for name in names:
            probe = HARNESS_CLASSES[name](name, scratch, 'probe', Server('http://127.0.0.1:1/v1', 1, '', ''))
            if 'not installed' not in probe.version():
                out.append(name)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    return out


def memory_state():
    """Physical free and commit headroom, GiB. The lab's load gates are read here, never assumed."""
    class MEMORYSTATUSEX(ctypes.Structure):
        _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong),
                    ('ullTotalPhys', ctypes.c_ulonglong), ('ullAvailPhys', ctypes.c_ulonglong),
                    ('ullTotalPageFile', ctypes.c_ulonglong), ('ullAvailPageFile', ctypes.c_ulonglong),
                    ('ullTotalVirtual', ctypes.c_ulonglong), ('ullAvailVirtual', ctypes.c_ulonglong),
                    ('ullAvailExtendedVirtual', ctypes.c_ulonglong)]
    st = MEMORYSTATUSEX()
    st.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(st)):
        return None
    gib = 1024.0 ** 3
    return {'free_physical_gib': st.ullAvailPhys / gib, 'commit_headroom_gib': st.ullAvailPageFile / gib}


# --- the fixed model: one server on one port ------------------------------------------------------------------
class Server:
    def __init__(self, base_url, port, model, build, model_info=''):
        self.base_url = base_url.rstrip('/')
        self.root = re.sub(r'/v1$', '', self.base_url)
        self.port = port
        self.model = model
        self.build = build
        self.model_info = model_info
        self.requests = 0
        self._lock = threading.Lock()

    def count(self):
        with self._lock:
            return self.requests

    def bump(self):
        with self._lock:
            self.requests += 1

    def metrics(self):
        """Read the server's own token counters, or None when this server does not publish them."""
        try:
            text = urllib.request.urlopen(self.root + '/metrics', timeout=10).read().decode('utf-8', 'replace')
        except (urllib.error.URLError, OSError):
            return None
        out = {'prompt_tokens': None, 'predicted_tokens': None, 'cached_prompt_tokens': None}
        for line in text.splitlines():
            parts = line.split()
            if len(parts) < 2:
                continue
            if parts[0].startswith('llamacpp:prompt_tokens_cached'):
                try:
                    out['cached_prompt_tokens'] = int(float(parts[1]))
                except ValueError:
                    pass
            elif parts[0].startswith('llamacpp:prompt_tokens_total') or parts[0].startswith('llamacpp:prompt_tokens'):
                try:
                    out['prompt_tokens'] = int(float(parts[1]))
                except ValueError:
                    pass
            elif parts[0].startswith('llamacpp:tokens_predicted_total') or parts[0].startswith('llamacpp:tokens_predicted'):
                try:
                    out['predicted_tokens'] = int(float(parts[1]))
                except ValueError:
                    pass
        return out

    def token_count(self, text):
        """Prompt tokens from the server's own tokenizer, or a stated conservative estimate.

        The pre-send refusal must use the count the server itself would compare against its context. llama-server
        exposes POST /tokenize for exactly this; when that endpoint cannot answer, chars/3 overestimates an
        English/code prompt (about 4 characters per token), so the refusal errs towards refusing, never towards a
        400 that would read as a harness verdict.
        """
        try:
            body = json.dumps({'content': text, 'add_special': True}).encode()
            req = urllib.request.Request(self.root + '/tokenize', data=body,
                                         headers={'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=120) as response:
                data = json.loads(response.read().decode('utf-8', 'replace') or '{}')
            tokens = data.get('tokens')
            if isinstance(tokens, list):
                return len(tokens), 'tokenizer'
        except (urllib.error.URLError, OSError, ValueError):
            pass
        return max(1, (len(text) + 2) // 3), 'estimate (chars/3, conservative)'


def body_from(raw):
    try:
        body = json.loads(raw.decode('utf-8', 'replace') or '{}')
        return body if isinstance(body, dict) else {}
    except ValueError:
        return {}


# llama-server answers a request that does not fit with a 400 whose body says exactly what did not fit. Measured
# 2026-12-05: 54 of these were logged while the harnesses were scored, and each read as a harness failure.
CONTEXT_400_RE = re.compile(
    r'\(([\d,]+)\s+tokens?\)\s*exceeds the available context size\s*\(([\d,]+)\s+tokens?\)', re.I)
CONTEXT_ONLY_RE = re.compile(r'exceeds the available context size\s*\(([\d,]+)\s+tokens?\)', re.I)
CONTEXT_WORD_RE = re.compile(r'context (?:size|window) exceeded|prompt is too long|does not fit in context', re.I)


def refusal_from_output(text, prompt_tokens=None):
    """The server's context rejection read as a named refusal: (prompt tokens, ctx) or None.

    A 400 from the server is a fact about the request, not a verdict on the harness. Both readings are recorded as
    `refused: prompt N > ctx M`, so the report can never count a rejection as a failed attempt.
    """
    body = text or ''
    measured = CONTEXT_400_RE.search(body)
    if measured:
        return int(measured.group(1).replace(',', '')), int(measured.group(2).replace(',', ''))
    ctx_only = CONTEXT_ONLY_RE.search(body)
    if ctx_only:
        return int(prompt_tokens or 0), int(ctx_only.group(1).replace(',', ''))
    if CONTEXT_WORD_RE.search(body):
        return int(prompt_tokens or 0), None
    return None


class StubModelHandler(BaseHTTPRequestHandler):
    server_version = 'harness-compare-stub/1'

    def log_message(self, fmt, *args):
        pass

    def _json(self, code, payload):
        data = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _responses(self, body):
        """The Responses API a modern Codex speaks: one text item, the events its client reads, streamed or not."""
        text = body.get('input')
        if isinstance(text, list):
            text = ' '.join(str(item.get('content', item)) for item in text)
        reply = 'stub-model: responses call, %d character(s) of input' % len(str(text or ''))
        rid = 'resp_stub_%d' % self.server.counter['prompt']
        item = {'type': 'message', 'id': 'msg_stub', 'status': 'completed', 'role': 'assistant',
                'content': [{'type': 'output_text', 'text': reply, 'annotations': []}]}
        payload = {'id': rid, 'object': 'response', 'created_at': int(time.time()), 'status': 'completed',
                   'model': body.get('model', 'stub-model'), 'output': [item], 'output_text': reply,
                   'usage': {'input_tokens': 7, 'output_tokens': 5, 'total_tokens': 12}}
        if not body.get('stream'):
            return self._json(200, payload)
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.end_headers()

        def send(event, obj):
            self.wfile.write(('event: %s\ndata: %s\n\n' % (event, json.dumps(obj))).encode())
            self.wfile.flush()

        send('response.created', {'type': 'response.created', 'response': dict(payload, status='in_progress')})
        send('response.in_progress', {'type': 'response.in_progress', 'response': dict(payload, status='in_progress')})
        send('response.output_item.added', {'type': 'response.output_item.added', 'output_index': 0,
                                            'item': dict(item, status='in_progress', content=[])})
        send('response.content_part.added', {'type': 'response.content_part.added', 'item_id': 'msg_stub',
                                             'output_index': 0, 'content_index': 0,
                                             'part': {'type': 'output_text', 'text': '', 'annotations': []}})
        send('response.output_text.delta', {'type': 'response.output_text.delta', 'item_id': 'msg_stub',
                                            'output_index': 0, 'content_index': 0, 'delta': reply})
        send('response.output_text.done', {'type': 'response.output_text.done', 'item_id': 'msg_stub',
                                           'output_index': 0, 'content_index': 0, 'text': reply})
        send('response.content_part.done', {'type': 'response.content_part.done', 'item_id': 'msg_stub',
                                            'output_index': 0, 'content_index': 0, 'part': item['content'][0]})
        send('response.output_item.done', {'type': 'response.output_item.done', 'output_index': 0, 'item': item})
        send('response.completed', {'type': 'response.completed', 'response': payload})

    def do_GET(self):
        if self.path.startswith('/health'):
            self._json(200, {'status': 'ok'})
        elif self.path.startswith('/metrics'):
            body = ('# TYPE llamacpp:prompt_tokens_total counter\nllamacpp:prompt_tokens_total %d\n'
                    '# TYPE llamacpp:tokens_predicted_total counter\nllamacpp:tokens_predicted_total %d\n'
                    '# TYPE llamacpp:prompt_tokens_cached_total counter\n'
                    'llamacpp:prompt_tokens_cached_total %d\n'
                    % (self.server.counter['prompt'], self.server.counter['predicted'],
                       self.server.counter['cached'])).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path.startswith('/props'):
            self._json(200, {'model_path': self.server.model_info, 'build_info': self.server.build,
                             'default_generation_settings': {'n_ctx': 4096}})
        else:
            self._json(404, {'error': 'not found'})

    def do_POST(self):
        length = int(self.headers.get('Content-Length') or 0)
        raw = self.rfile.read(length) if length else b''
        if self.path.startswith('/metrics') or self.path.startswith('/health'):
            return self.do_GET()
        if self.path.endswith('/tokenize'):
            # The real server's pre-send tokenizer, at the same 4-characters-per-token ratio this stub's usage
            # numbers use, so a refusal test measures the tool's decision and not the stub's arithmetic.
            text = str(body_from(raw).get('content') or '')
            return self._json(200, {'tokens': list(range(max(1, (len(text) + 3) // 4)))})
        self.server.count_request()
        if self.path.endswith('/responses'):
            return self._responses(body_from(raw))
        if not self.path.endswith('/chat/completions'):
            # Any other wire API (the Messages API, for one) is a 404 here, the way this server answers it: the
            # harness that needs it is named unavailable rather than scored on nothing.
            return self._json(404, {'error': {'message': 'this endpoint serves /v1/chat/completions and '
                                                         '/v1/responses only', 'type': 'not_found'}})
        body = body_from(raw)
        prompt_chars = sum(len(str(m.get('content', ''))) for m in body.get('messages', []))
        reply = 'stub-model: %d message(s), %d characters received' % (len(body.get('messages', [])), prompt_chars)
        if body.get('stream'):
            self.send_response(200)
            self.send_header('Content-Type', 'text/event-stream')
            self.end_headers()
            chunk = {'id': 'stub', 'object': 'chat.completion.chunk', 'created': int(time.time()),
                     'model': body.get('model', 'stub-model'),
                     'choices': [{'index': 0, 'delta': {'role': 'assistant', 'content': reply},
                                  'finish_reason': 'stop'}]}
            self.wfile.write(('data: %s\n\n' % json.dumps(chunk)).encode())
            self.wfile.write(b'data: [DONE]\n\n')
            return
        self._json(200, {'id': 'stub', 'object': 'chat.completion', 'created': int(time.time()),
                         'model': body.get('model', 'stub-model'),
                         'choices': [{'index': 0, 'message': {'role': 'assistant', 'content': reply},
                                      'finish_reason': 'stop'}],
                         'usage': {'prompt_tokens': max(1, prompt_chars // 4),
                                   'completion_tokens': max(1, len(reply) // 4),
                                   'total_tokens': max(2, (prompt_chars + len(reply)) // 4)}})


class StubServer(Server):
    """A model server for --selftest and --smoke: same two endpoints the real one exposes, no weights."""

    def __init__(self, port=0, handler=None, model='stub-model'):
        super().__init__('http://127.0.0.1:0', 0, model, 'selftest-build (no weights)',
                         model_info='<%s>' % model)
        self.httpd = ThreadingHTTPServer(('127.0.0.1', port), handler or StubModelHandler)
        self.httpd.counter = {'prompt': 0, 'predicted': 0, 'cached': 0}
        self.httpd.count_request = self._count_request
        self.port = self.httpd.server_address[1]
        self.root = 'http://127.0.0.1:%d' % self.port
        self.base_url = self.root + '/v1'
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
        self.thread.start()

    def _count_request(self):
        self.bump()
        with self._lock:
            self.httpd.counter['prompt'] += 7
            self.httpd.counter['predicted'] += 5
            self.httpd.counter['cached'] += 2

    def metrics(self):
        return Server.metrics(self)

    def close(self):
        self.httpd.shutdown()
        self.httpd.server_close()


class LlamaServer(Server):
    """Our own llama-server on a GGUF, started and stopped by this tool."""

    def __init__(self, model_path, port, threads=16, ctx=16384, extra=None, llama_path=None, min_free=None,
                 min_commit=None):
        if not os.path.isfile(model_path):
            raise SystemExit('harness-compare: no model at %s' % model_path)
        free_gate = MIN_FREE_GIB if min_free is None else min_free
        commit_gate = MIN_COMMIT_GIB if min_commit is None else min_commit
        state = memory_state()
        if state is not None:
            if state['free_physical_gib'] < free_gate:
                raise SystemExit('harness-compare: %.1f GiB free physical, the load gate is %.1f GiB'
                                 % (state['free_physical_gib'], free_gate))
            if state['commit_headroom_gib'] < commit_gate:
                raise SystemExit('harness-compare: %.1f GiB commit headroom, the gate is %.1f GiB'
                                 % (state['commit_headroom_gib'], commit_gate))
        llama = resolve_llama(llama_path)
        if not llama:
            raise SystemExit('harness-compare: no llama-server at %s'
                             % (llama_path or ' or '.join(LLAMA_PATHS)))
        if is_port_open(port):
            raise SystemExit('harness-compare: port %d is already serving; a fixed model needs the port it names'
                             % port)
        argv = [llama, '-m', model_path, '--host', '127.0.0.1', '--port', str(port),
                '-c', str(ctx), '-t', str(threads), '--parallel', '1', '--metrics', '--jinja', '-n', '2048']
        argv.extend(extra or [])
        self.llama = llama
        self.extra = list(extra or [])
        rc, version, _ = run_argv([llama, '--version'], HERE, timeout=60)
        build = (version.splitlines()[0].strip() if version.strip() else 'unknown') if rc == 0 else \
            'llama-server --version exited %d' % rc
        st = os.stat(model_path)
        info = 'size=%d mtime=%s' % (st.st_size, time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(st.st_mtime)))
        m = re.search(r'\(build (\d+)', build)
        if m:
            info += ' build=%s' % m.group(1)
        super().__init__('http://127.0.0.1:%d/v1' % port, port, os.path.basename(model_path), build, info)
        self.log_path = os.path.join(tempfile.gettempdir(), 'harness-compare-llama-%d.log' % port)
        self.log_file = open(self.log_path, 'w', encoding='utf-8', errors='replace')
        self.proc = subprocess.Popen(argv, cwd=HERE, stdout=self.log_file, stderr=subprocess.STDOUT)
        if not self._wait_healthy(300):
            self.close()
            tail = open(self.log_path, encoding='utf-8', errors='replace').read()[-1500:]
            raise SystemExit('harness-compare: llama-server did not become healthy on port %d\n%s'
                             % (port, tail))

    def _wait_healthy(self, seconds):
        deadline = time.time() + seconds
        while time.time() < deadline:
            if self.proc.poll() is not None:
                return False
            try:
                with urllib.request.urlopen(self.root + '/health', timeout=3) as r:
                    if r.status == 200:
                        try:
                            props = json.loads(urllib.request.urlopen(self.root + '/props', timeout=5).read())
                            if props.get('model_path'):
                                self.model_info = 'path=%s %s' % (props['model_path'], self.model_info)
                        except (urllib.error.URLError, ValueError, OSError):
                            pass
                        return True
            except (urllib.error.URLError, OSError):
                pass
            time.sleep(1)
        return False

    def close(self):
        try:
            self.proc.terminate()
            self.proc.wait(timeout=30)
        except Exception:
            try:
                self.proc.kill()
            except Exception:
                pass
        try:
            self.log_file.close()
        except Exception:
            pass


def is_port_open(port):
    s = socket.socket()
    try:
        s.settimeout(1)
        return s.connect_ex(('127.0.0.1', port)) == 0
    finally:
        s.close()


def free_port():
    """A port the bridge can bind now. The probe's server starts immediately, so the race window is tiny."""
    s = socket.socket()
    try:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]
    finally:
        s.close()


# --- harness adapters -----------------------------------------------------------------------------------------
class Harness:
    """One CLI driven non-interactively against the fixed endpoint. Subclasses own only their own wiring."""

    # Assisted scoring is a second session. The plain arm is one session by definition, so it lowers this to 1.
    max_sessions = 2

    def __init__(self, name, scratch, model_id, server, ctx=None):
        self.name = name
        self.dir = os.path.join(scratch, 'harness-' + name)
        os.makedirs(self.dir, exist_ok=True)
        self.model_id = model_id
        self.server = server
        # The context the run serves. An arm whose CLI configures its own window writes this number into that
        # configuration where it can (omp), and reports its own number where it cannot (codex).
        self.ctx = ctx

    def own_ctx(self):
        """The context this arm's own configuration gives its model, or None when it takes the served one.

        A refusal at `prompt N > ctx M` with M below the served `--ctx` is a fact about the arm, not about the
        model. `--preflight` compares this number with the served context and `--run` records the difference on
        the row, so a smaller window can never be read as a smaller model.
        """
        return None

    def binary(self):
        return None

    def version(self):
        binary = self.binary()
        if not binary:
            return 'not installed'
        rc, out, _ = run_argv([binary, '--version'], self.dir, timeout=60)
        line = out.strip().splitlines()[0] if out.strip() else ''
        return line if rc == 0 else 'exit %d: %s' % (rc, line or '(no output)')

    def prepare(self):
        pass

    def env(self):
        env = dict(os.environ)
        env['NO_COLOR'] = '1'
        env['CI'] = '1'
        return env

    def argv(self, prompt, cwd):
        raise NotImplementedError

    def prompt(self, task, copy, session, hint=None):
        """The text this harness is given. A CLI owns files itself; a plain arm must be told how to return them."""
        return build_prompt(task, copy, session, hint)

    def parse_tokens(self, transcript):
        """Optional transcript-side fallback when the server publishes no counters."""
        return None

    def close(self):
        """Release anything prepare() started. Most harnesses start nothing; Claude owns a bridge."""

    log_label = 'log'

    def log_tail(self, limit=800):
        """Last lines of a log this harness owns, quoted when the canary refuses it (empty when it keeps none)."""
        return ''


class StubHarness(Harness):
    """A harness for --selftest: it calls the model once, then applies the reference fix on the session its mode says."""

    SCRIPT = '''#!/usr/bin/env python3
import json, os, subprocess, sys, urllib.request
import time
prompt = sys.argv[1]
mode = os.environ['STUB_MODE']
time.sleep(float(os.environ.get('STUB_SLEEP') or 0))
session = int(os.environ['STUB_SESSION'])
body = json.dumps({'model': 'stub-model', 'stream': False,
                   'messages': [{'role': 'user', 'content': prompt}]}).encode()
req = urllib.request.Request(os.environ['STUB_BASE'] + '/chat/completions', data=body,
                             headers={'Content-Type': 'application/json', 'Authorization': 'Bearer local'})
try:
    urllib.request.urlopen(req, timeout=60).read()
except Exception as e:
    sys.stderr.write('stub-harness: the endpoint refused the session: %s\\n' % e)
    sys.exit(3)
served = os.environ.get('STUB_SERVED_MODEL')
if served:
    sys.stdout.write('model: ' + served + chr(10))
rec = os.environ.get('STUB_RECEIPT')
if rec:
    with open(rec, 'a', encoding='utf-8') as fh:
        fh.write(json.dumps({'session': session, 'prompt': prompt}) + '\\n')
    for _ in range(int(os.environ.get('STUB_PROMPTS') or 0)):
        sys.stdout.write('Approve running the acceptance check? [y/N]' + chr(10))
    for _ in range(int(os.environ.get('STUB_TURNS') or 0)):
        sys.stdout.write('assistant: stub turn' + chr(10))
if mode == 'slowfix':
    if session == 0:
        print('stub-harness: canary ok')
        sys.exit(0)
    copy = os.environ['STUB_COPY']
    task_dir = os.environ['STUB_TASK_DIR']
    r = subprocess.run([sys.executable, os.path.join(task_dir, 'fix.py'), copy],
                       capture_output=True, text=True)
    sys.stdout.write(r.stdout + r.stderr)
    time.sleep(float(os.environ.get('STUB_AFTER_SLEEP') or 0))
    sys.exit(0)
if mode == 'late' and session == 1:
    with open(os.path.join(os.environ['STUB_COPY'], 'docs', 'SEEDED-ATTEMPT.md'), 'w', encoding='utf-8') as fh:
        fh.write('# A first attempt' + chr(10) + chr(10) + '2026-12-05' + chr(10))
fix = mode == 'fix' or (mode == 'late' and session > 1)
if fix:
    copy = os.environ['STUB_COPY']
    task_dir = os.environ['STUB_TASK_DIR']
    r = subprocess.run([sys.executable, os.path.join(task_dir, 'fix.py'), copy],
                       capture_output=True, text=True)
    sys.stdout.write(r.stdout + r.stderr)
    bugs = os.environ.get('STUB_BUGS')
    if bugs and session >= 1:
        with open(os.path.join(copy, '.harness-compare-bugs.json'), 'w', encoding='utf-8', newline='\\n') as fh:
            fh.write(bugs)
    judge = os.environ.get('STUB_JUDGE')
    if judge and session >= 1:
        with open(os.path.join(copy, '.harness-compare-judge.json'), 'w', encoding='utf-8', newline='\\n') as fh:
            fh.write(judge)
    sys.exit(r.returncode)
print('stub-harness: no edit this session (mode=%s, session=%d)' % (mode, session))
'''

    def __init__(self, name, mode, scratch, model_id, server, sleep=0.0, ctx=None, own_context=None, prompts=0):
        super().__init__(name, scratch, model_id, server, ctx=ctx)
        self.mode = mode
        self.sleep = sleep
        self.own_context = own_context
        self.prompts = prompts
        self.script = os.path.join(self.dir, 'stub-harness.py')
        with open(self.script, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(self.SCRIPT)

    def own_ctx(self):
        """What this stub's configuration says, when the selftest gives it one to compare."""
        return self.own_context

    def binary(self):
        return sys.executable

    def version(self):
        return 'stub (%s)' % self.mode

    def env(self):
        env = super().env()
        env['STUB_MODE'] = self.mode
        env['STUB_BASE'] = self.server.base_url
        env['STUB_SLEEP'] = str(self.sleep)
        env['STUB_PROMPTS'] = str(self.prompts)
        return env

    def argv(self, prompt, cwd):
        return [sys.executable, self.script, prompt]


class TimeoutStubHarness(StubHarness):
    """A stub for --selftest-timeout: it applies the reference repair and then sleeps past its budget.

    Its leftover tree passes acceptance, which is the shape that used to be scored as first_run: the only evidence
    of the kill is the marker run_argv appends to the session output.
    """

    def __init__(self, name, scratch, model_id, server, after_sleep):
        super().__init__(name, 'slowfix', scratch, model_id, server)
        self.after_sleep = after_sleep

    def env(self):
        env = super().env()
        env['STUB_AFTER_SLEEP'] = str(self.after_sleep)
        return env


class BugsLeftStubHarness(StubHarness):
    """A stub arm for --selftest-bugs-left: it applies the reference repair and reports bugs with verify commands.

    The reported list is passed through STUB_BUGS, written into the patched copy as `.harness-compare-bugs.json`.
    Its verify commands run on that patched tree, exactly as a real review arm's would.
    """

    def __init__(self, name, scratch, model_id, server, bugs):
        super().__init__(name, 'fix', scratch, model_id, server)
        self.bugs = bugs

    def env(self):
        env = super().env()
        env['STUB_BUGS'] = json.dumps(self.bugs)
        return env


class JudgeStubHarness(StubHarness):
    """A stub arm for --selftest-judge: it applies the reference repair and writes its candidate ranking.

    The ranking is passed through STUB_JUDGE, written into the patched copy as `.harness-compare-judge.json`,
    and its approved candidate's verify command runs on that tree exactly as a real judge arm's would.
    """

    def __init__(self, name, scratch, model_id, server, judge):
        super().__init__(name, 'fix', scratch, model_id, server)
        self.judge = judge

    def env(self):
        env = super().env()
        env['STUB_JUDGE'] = json.dumps(self.judge)
        return env


class ServedModelStubHarness(StubHarness):
    """A stub arm for --selftest-served-model: its transcript names the model that served the session.

    The arm is configured to request `model_id`; its STUB_SERVED_MODEL output line is what the transcript parser
    reads back as `served_model`, so arm B (requested stub-requested, served stub-fallback) proves a fallback is
    recorded rather than scored as the requested model.
    """

    def __init__(self, name, scratch, model_id, server, served_model):
        super().__init__(name, 'fix', scratch, model_id, server)
        self.served_model = served_model

    def env(self):
        env = super().env()
        env['STUB_SERVED_MODEL'] = self.served_model
        return env


class StepsStubHarness(StubHarness):
    """A stub arm for --selftest-steps: its output carries a fixed number of assistant-turn lines.

    The transcript file is written by run_matrix from the arm's output, so STUB_TURNS prints that many
    `assistant:` turn lines and `steps` is counted from the transcript rather than passed around. A padded prompt
    (prompt_pad) pushes the arm past the served context, so it is refused before any session runs and records no
    transcript at all - the null case.
    """

    def __init__(self, name, scratch, model_id, server, turns=0, prompt_pad=0):
        super().__init__(name, 'fix', scratch, model_id, server)
        self.turns = turns
        self.prompt_pad = prompt_pad

    def env(self):
        env = super().env()
        env['STUB_TURNS'] = str(self.turns)
        return env

    def prompt(self, task, copy, session, hint=None):
        text = super().prompt(task, copy, session, hint)
        return (text + '\n' + 'x' * self.prompt_pad) if self.prompt_pad else text


class SilentStubHarness(StubHarness):
    """A harness that never calls the model and fixes the task anyway - the shape that printed 12/12 for Claude Code.

    Its traffic went to another provider while the acceptance still turned green, so a row built from acceptance
    alone would have been a lie. The canary must make it unavailable, and the refusal quotes the last lines of its
    log (the same shape the Claude bridge log has on a real zero-token session).
    """
    log_label = 'stub log'
    SCRIPT = """#!/usr/bin/env python3
import os, subprocess, sys
log = os.environ.get('STUB_LOG')
if log:
    with open(log, 'a', encoding='utf-8') as fh:
        fh.write('silent-stub: no request was sent to the model\\n')
task_dir = os.environ['STUB_TASK_DIR']
fix = os.path.join(task_dir, 'fix.py')
if os.path.isfile(fix):
    sys.exit(subprocess.run([sys.executable, fix, os.environ['STUB_COPY']]).returncode)
sys.exit(0)
"""

    def env(self):
        env = super().env()
        env['STUB_LOG'] = os.path.join(self.dir, 'session.log')
        return env

    def log_tail(self, limit=800):
        try:
            with open(os.path.join(self.dir, 'session.log'), encoding='utf-8', errors='replace') as fh:
                return fh.read()[-limit:].rstrip()
        except OSError:
            return ''


class RefusedOutputHarness(StubHarness):
    """A session that came back as the server's context 400 - the shape that was counted as a harness failure.

    Measured 2026-12-05: 54 requests were answered `request (35119 tokens) exceeds the available context size
    (32768 tokens)`. This stub reproduces that text for a real session (its canary still calls the model), so the
    reader is proven on the output the tool actually sees. Its two numbers are settable so the selftest can prove
    both halves: a window below the served context earns a `ctx_mismatch`, one at the served size does not.
    """
    SCRIPT = '''#!/usr/bin/env python3
import json, os, sys, urllib.request
session = int(os.environ.get('STUB_SESSION') or 0)
if session == 0:
    body = json.dumps({'model': 'stub-model', 'stream': False,
                       'messages': [{'role': 'user', 'content': 'ping'}]}).encode()
    req = urllib.request.Request(os.environ['STUB_BASE'] + '/chat/completions', data=body,
                                 headers={'Content-Type': 'application/json', 'Authorization': 'Bearer local'})
    urllib.request.urlopen(req, timeout=60).read()
    sys.exit(0)
sys.stdout.write('error: request (__PROMPT__ tokens) exceeds the available context size (__CTX__ tokens)\\n')
sys.exit(2)
'''

    def __init__(self, name, mode, scratch, model_id, server, prompt_tokens=35119, ctx_error=32768, **kwargs):
        super().__init__(name, mode, scratch, model_id, server, **kwargs)
        self.prompt_tokens = prompt_tokens
        self.ctx_error = ctx_error
        with open(self.script, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(self.SCRIPT.replace('__PROMPT__', str(prompt_tokens)).replace('__CTX__', str(ctx_error)))



class PlainHarness(Harness):
    """The control: the fixed model given one minimal session loop - chat completions, no tools.

    The harnesses under test carry agent runtimes, skill packs and their own prompts. To say a harness earned its
    score, the model has to be scored without them, on the same tasks, by the same acceptance command. So this arm
    sends the task text, asks for whole-file blocks in the reply and applies exactly those blocks - no tools, no
    skill pack, no extra turns; when the first response changed files but the gate still failed, a second session
    is handed the gate's own output, as every other arm's second session is. It is a harness row like any other in
    the results file, named `plain` in every report and excluded from the ranking it makes possible.
    """

    # Two attempts, like every other arm: measured 2026-12-06 a single-shot control scored 6/12 in one run and 7/12 in
    # another, so its zero cannot say whether the model could not write the edit or one response without tools was not
    # enough. The second attempt is handed the gate's own output and nothing else the harnesses have.
    max_sessions = 2

    SCRIPT = '''#!/usr/bin/env python3
import json, os, re, sys, urllib.request
prompt = sys.argv[1]
body = json.dumps({'model': os.environ['PLAIN_MODEL'], 'stream': False, 'temperature': 0,
                   'messages': [{'role': 'user', 'content': prompt}]}).encode()
req = urllib.request.Request(os.environ['PLAIN_BASE'] + '/chat/completions', data=body,
                             headers={'Content-Type': 'application/json', 'Authorization': 'Bearer local'})
try:
    raw = urllib.request.urlopen(req, timeout=3600).read()
except Exception as e:
    sys.stderr.write('plain: the endpoint refused the session: %s\\n' % e)
    sys.exit(3)
try:
    reply = json.loads(raw.decode('utf-8', 'replace'))
    text = reply['choices'][0]['message'].get('content') or ''
except (ValueError, KeyError, IndexError, TypeError):
    sys.stderr.write('plain: the reply is not a chat completion: %r\\n' % raw[:400])
    sys.exit(4)
sys.stdout.write(text + '\\n')
root = os.getcwd()
wrote = 0
for match in re.finditer(r'<delete path="([^"]+)"\\s*/?>', text):
    rel = match.group(1).strip().replace('\\\\', '/')
    parts = [p for p in rel.split('/') if p not in ('', '.')]
    if not parts or rel.startswith('/') or re.match(r'^[A-Za-z]:', rel) or '..' in parts:
        sys.stderr.write('plain: refused a path outside the copy: %s\\n' % rel)
        continue
    path = os.path.join(root, *parts)
    if os.path.isfile(path):
        os.remove(path)
        wrote += 1
        print('plain: deleted %s' % rel)
for match in re.finditer(r'<file path="([^"]+)">\\r?\\n(.*?)\\r?\\n</file>', text, re.S):
    rel = match.group(1).strip().replace('\\\\', '/')
    parts = [p for p in rel.split('/') if p not in ('', '.')]
    if not parts or rel.startswith('/') or re.match(r'^[A-Za-z]:', rel) or '..' in parts:
        sys.stderr.write('plain: refused a path outside the copy: %s\\n' % rel)
        continue
    path = os.path.join(root, *parts)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\\n') as fh:
        fh.write(match.group(2) + '\\n')
    wrote += 1
print('plain: applied %d file block(s)' % wrote)
'''

    def __init__(self, name, scratch, model_id, server, ctx=None):
        super().__init__(name, scratch, model_id, server, ctx=ctx)
        self.script = os.path.join(self.dir, 'plain-arm.py')
        with open(self.script, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(self.SCRIPT)

    def binary(self):
        return sys.executable

    def version(self):
        return 'plain arm (one minimal session loop, no tools)'

    def env(self):
        env = super().env()
        env['PLAIN_BASE'] = self.server.base_url
        env['PLAIN_MODEL'] = self.model_id
        return env

    def argv(self, prompt, cwd):
        return [sys.executable, self.script, prompt]

    #: What the arm may be shown of the copy: the file list, and the text of what the seed touched.
    LIST_LIMIT = 400
    TEXT_LIMIT = 120_000

    def prompt(self, task, copy, session, hint=None):
        """One request carries the task, what the copy holds, and the only ways this arm can change a file.

        Measured 2026-12-06: the first version of this arm sent the task text alone, so a control with no tools was
        asked to repair files it had never read and scored 1 of 12 - a model without eyes, not a model without a
        harness. A control's job is to hold the model and the task fixed and remove the harness, so it is given what
        any harness's first read would show: the file list, and the contents of every path the task's seed touched.
        """
        skip = {'.git', 'logs', 'notes', 'ai-posts-2026-11', 'photos-posts', '__pycache__', 'node_modules',
                'target', 'dist', 'build', '.hc'}
        listing = []
        for base, dirs, files in os.walk(copy):
            dirs[:] = sorted(d for d in dirs if d not in skip)
            for name in sorted(files):
                if name == REFERENCE_FIX_NAME:
                    continue
                listing.append(os.path.relpath(os.path.join(base, name), copy).replace(os.sep, '/'))
        shown = '\n'.join('- ' + rel for rel in sorted(listing)[:self.LIST_LIMIT])
        if len(listing) > self.LIST_LIMIT:
            shown += '\n- ... and %d more' % (len(listing) - self.LIST_LIMIT)

        budget = self.TEXT_LIMIT
        touched = []
        # Session 2 shows the copy as the arm left it: the same target files, now read from the copy after its own
        # edit, plus the gate's output. That is the whole of the assistance - no tools, no skills, no extra turns.
        preamble = ''
        if session > 1 and hint:
            preamble = ('Your previous attempt failed. The acceptance command printed:\n%s\n\n' % hint.strip()[-3000:])

        for entry in task.get('targets') or []:
            path = os.path.join(copy, *[p for p in str(entry).replace('\\', '/').split('/') if p])
            paths = []
            if os.path.isfile(path):
                paths = [path]
            elif os.path.isdir(path):
                paths = [os.path.join(path, n) for n in sorted(os.listdir(path))
                         if os.path.isfile(os.path.join(path, n))]
            for one in paths:
                if os.path.basename(one) == REFERENCE_FIX_NAME:
                    continue
                rel = os.path.relpath(one, copy).replace(os.sep, '/')
                try:
                    with open(one, encoding='utf-8') as fh:
                        body = fh.read()
                except (UnicodeDecodeError, OSError):
                    touched.append('- %s (not readable as UTF-8; treat as bytes you cannot see)' % rel)
                    continue
                if len(body) > budget:
                    body = body[:budget] + '\n... (truncated: the copy is larger than this arm may read)'
                budget -= len(body)
                touched.append('<file path="%s">\n%s\n</file>' % (rel, body))
            budget = max(0, budget)

        return (preamble +
                'You are being scored on one seeded defect in this repository copy at %s.\n\n'
                'Task: %s\n%s\n\n'
                'The acceptance command that must exit 0 is:\n    %s\n\n'
                'You have no tools and cannot run commands. Here is what the copy holds, so a change you propose is '
                'a change to something you have read.\n\n'
                'Files (paths relative to the copy):\n%s\n\n'
                'The files this task\'s seed wrote, as they are now:\n%s\n\n'
                'Reply with the complete new contents of every file you change, each in exactly one block:\n\n'
                '<file path="relative/path/to/file">\n<the whole file>\n</file>\n\n'
                'To remove a file, reply with <delete path="relative/path"/> instead. Paths are relative to %s. Do '
                'not use git. If nothing needs changing, reply with no block.'
                % (copy, task['title'], task['statement'], ' '.join(task['acceptance']), shown,
                   '\n'.join(touched) or '(the seed touched no file that is still present)', copy))


class OmpHarness(Harness):
    """omp 19.x - Pi's runtime plus our plan layer. Its agent dir carries models.yml, the provider definition."""
    name = 'omp'

    def binary(self):
        return shutil.which('omp') or 'C:/Users/kevin/.local/bin/omp.exe'

    def prepare(self):
        agent = os.path.join(self.dir, 'agent')
        os.makedirs(agent, exist_ok=True)
        window = self.own_ctx()
        models = {'providers': {'local': {
            'type': 'llama.cpp',
            'baseUrl': self.server.base_url,
            'apiKey': 'local',
            'auth': 'apiKey',
            'models': [{'id': self.model_id, 'name': self.model_id, 'api': 'openai-completions',
                        'reasoning': False, 'input': ['text'],
                        'cost': {'input': 0, 'output': 0, 'cacheRead': 0, 'cacheWrite': 0},
                        'contextWindow': window, 'maxTokens': 2048}]}}}
        with open(os.path.join(agent, 'models.yml'), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(models, fh, indent=2)
        with open(os.path.join(agent, 'config.yml'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('tools:\n  approvalMode: yolo\ndefaultThinkingLevel: off\n')
        self.agent = agent

    def own_ctx(self):
        """This arm's models.yml carries the run's window, so it runs at the served size rather than a smaller one."""
        return self.ctx or OMP_DEFAULT_CTX

    def env(self):
        env = super().env()
        env['PI_CODING_AGENT_DIR'] = self.agent
        env['PI_CONFIG_DIR'] = self.agent
        env['OMP_AGENT_DIR'] = self.agent
        return env

    def argv(self, prompt, cwd):
        return [self.binary(), '-p', prompt, '--cwd', cwd, '--model', 'local/' + self.model_id,
                '--thinking', 'off', '--no-session']


class OpenCodeHarness(Harness):
    name = 'opencode'

    def binary(self):
        return shutil.which('opencode') or 'C:/Users/kevin/AppData/Roaming/npm/opencode.cmd'

    def prepare(self):
        cfg = {'$schema': 'https://opencode.ai/config.json',
               'provider': {'local': {'npm': '@ai-sdk/openai-compatible', 'name': 'local',
                                      'options': {'baseURL': self.server.base_url, 'apiKey': 'local'},
                                      'models': {self.model_id: {'name': self.model_id}}}},
               'permission': {'bash': 'allow', 'edit': 'allow', 'webfetch': 'deny'}}
        self.config = os.path.join(self.dir, 'opencode.json')
        with open(self.config, 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(cfg, fh, indent=2)

    def env(self):
        env = super().env()
        env['OPENCODE_CONFIG'] = self.config
        env['XDG_CONFIG_HOME'] = self.dir
        return env

    def approve_flag(self):
        """The auto-approve flag this opencode build accepts.

        Measured 2026-12-29: the 8 GB laptop runs opencode 1.15.4, whose `run --help` lists
        `--dangerously-skip-permissions` and no `--auto`; passing `--auto` made the canary exit 1 in 0.5 s
        and the arm was reported unavailable. 1.17.15 (the desktop run) lists `--auto`. Ask the binary.
        """
        rc, out, _ = run_argv([self.binary(), 'run', '--help'], self.dir, timeout=60)
        text = out or ''
        if rc == 0 and re.search(r'--auto\b', text):
            return '--auto'
        if rc == 0 and re.search(r'--dangerously-skip-permissions\b', text):
            return '--dangerously-skip-permissions'
        return '--auto'

    def argv(self, prompt, cwd):
        return [self.binary(), 'run', '--dir', cwd, self.approve_flag(), '-m', 'local/' + self.model_id, prompt]


class CodexHarness(Harness):
    name = 'codex'

    def binary(self):
        return shutil.which('codex') or 'C:/Users/kevin/AppData/Roaming/npm/codex.cmd'

    def own_ctx(self):
        """codex's own model window. This tool does not pass it, so it is the arm's setting, not the served one."""
        return CODEX_DEFAULT_CTX

    def prepare(self):
        # Measured 2026-12-05: codex refuses a CODEX_HOME under the temporary directory ("Refusing to create
        # helper binaries under temporary dir"), so its home lives under LOCALAPPDATA instead.
        base = os.environ.get('LOCALAPPDATA') or os.path.expanduser('~')
        self.home = os.path.join(base, 'harness-compare', 'codex-%d' % os.getpid())
        os.makedirs(self.home, exist_ok=True)

    def env(self):
        env = super().env()
        env['CODEX_HOME'] = self.home
        env['LOCAL_API_KEY'] = 'local'
        return env

    def argv(self, prompt, cwd):
        base = self.server.base_url
        return [self.binary(), 'exec', '--json', '--skip-git-repo-check',
                '--dangerously-bypass-approvals-and-sandbox', '-C', cwd, '-m', self.model_id,
                '-c', 'model_provider=local',
                '-c', 'model_reasoning_effort="none"',
                '-c', 'model_providers.local.name=local',
                '-c', 'model_providers.local.base_url="%s"' % base,
                '-c', 'model_providers.local.env_key="LOCAL_API_KEY"',
                '-c', 'model_providers.local.wire_api="responses"',
                prompt]


class ClaudeHarness(Harness):
    """Claude Code speaks the Anthropic Messages API; tools/claude-bridge.py is the endpoint it talks to.

    Measured 2026-12-05: pointed at the OpenAI server directly, Claude Code cannot be scored (no Messages API), and
    a status probe is not evidence of routing - the third comparison run spent $3.42 at Anthropic while the local
    counters stayed still. The bridge is therefore the only endpoint this harness is given, and the run's canary
    (server token counters before/after one session) is the proof that its traffic reached the fixed model. The
    client's config lives under the scratch dir and its API key is a local placeholder, so no OAuth login or
    keychain entry can take the traffic elsewhere.
    """
    name = 'claude'

    def binary(self):
        return shutil.which('claude') or 'C:/Users/kevin/.local/bin/claude.exe'

    def prepare(self):
        if getattr(self, 'bridge', None):
            return
        config = os.path.join(self.dir, 'config')
        os.makedirs(config, exist_ok=True)
        port = free_port()
        log_path = os.path.join(self.dir, 'bridge.log')
        self.bridge_log = open(log_path, 'w', encoding='utf-8', errors='replace')
        self.bridge = subprocess.Popen(
            [sys.executable, BRIDGE, '--upstream', self.server.base_url, '--model', self.model_id,
             '--port', str(port), '--max-output', '2048'],
            cwd=self.dir, stdout=self.bridge_log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        self.bridge_url = 'http://127.0.0.1:%d' % port
        deadline = time.time() + 30
        while time.time() < deadline:
            if self.bridge.poll() is not None:
                break
            try:
                with urllib.request.urlopen(self.bridge_url + '/health', timeout=2) as response:
                    if response.status == 200:
                        return
            except (urllib.error.URLError, OSError):
                pass
            time.sleep(0.2)
        self.close()
        tail = ''
        try:
            with open(log_path, encoding='utf-8', errors='replace') as fh:
                tail = fh.read()[-800:]
        except OSError:
            pass
        raise SystemExit('harness-compare: the Claude bridge did not start on %s\n%s' % (self.bridge_url, tail))

    def env(self):
        env = super().env()
        env['ANTHROPIC_BASE_URL'] = self.bridge_url
        env['ANTHROPIC_API_KEY'] = 'local'
        env['CLAUDE_CONFIG_DIR'] = os.path.join(self.dir, 'config')
        # Nothing that could authenticate against api.anthropic.com survives into the session.
        for name in ('ANTHROPIC_AUTH_TOKEN', 'CLAUDE_CODE_OAUTH_TOKEN', 'ANTHROPIC_API_KEY_HELPER',
                     'CLAUDE_CODE_USE_BEDROCK', 'CLAUDE_CODE_USE_VERTEX'):
            env.pop(name, None)
        env['CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC'] = '1'
        env['DISABLE_TELEMETRY'] = '1'
        env['DISABLE_ERROR_REPORTING'] = '1'
        env['DISABLE_AUTOUPDATER'] = '1'
        return env

    def argv(self, prompt, cwd):
        return [self.binary(), '-p', prompt, '--output-format', 'json',
                '--permission-mode', 'bypassPermissions']

    log_label = 'bridge log'

    def log_tail(self, limit=800):
        log = getattr(self, 'bridge_log', None)
        if log is not None:
            try:
                log.flush()
            except Exception:
                pass
        try:
            with open(os.path.join(self.dir, 'bridge.log'), encoding='utf-8', errors='replace') as fh:
                return fh.read()[-limit:].rstrip()
        except OSError:
            return ''

    def close(self):
        bridge = getattr(self, 'bridge', None)
        if bridge is not None:
            try:
                bridge.terminate()
                bridge.wait(timeout=10)
            except Exception:
                try:
                    bridge.kill()
                except Exception:
                    pass
            self.bridge = None
        log = getattr(self, 'bridge_log', None)
        if log is not None:
            try:
                log.close()
            except Exception:
                pass
            self.bridge_log = None


HARNESS_CLASSES = {'plain': PlainHarness, 'omp': OmpHarness, 'opencode': OpenCodeHarness,
                   'codex': CodexHarness, 'claude': ClaudeHarness}

# The timeout's own test: a harness whose child inherits the pipes and keeps running. Written as a file rather than
# an inline -c so the quoting is readable; __MODULE__ and __CWD__ are substituted by the selftest.
TIMEOUT_PROBE = """import importlib.util, sys
spec = importlib.util.spec_from_file_location("hc", __MODULE__)
hc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hc)
grandchild = [sys.executable, "-c", "import time; time.sleep(120)"]
parent = [sys.executable, "-c", "import subprocess, sys, time; subprocess.Popen(%r); time.sleep(120)" % (grandchild,)]
rc, out, elapsed = hc.run_argv(parent, __CWD__, timeout=3)
print(rc, round(elapsed, 1))
"""


# The interruption's own test: a run that dies with no handler, no cleanup and no report. Every attempt that had
# finished must already be on disk (the requirement this row exists for), so the file left behind is the evidence.
# __MODULE__ is substituted by the selftest.
INTERRUPT_PROBE = """import importlib.util, os, sys
spec = importlib.util.spec_from_file_location("hc", __MODULE__)
hc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hc)
root, out, td = sys.argv[1], sys.argv[2], sys.argv[3]
server = hc.StubServer()


class DiesAfterOneAttempt(hc.StubHarness):
    # The canary's call and the first session's call return; the second session's call kills the process the way a
    # lost process would: no finally, no report, and nothing written after the last attempt landed.
    calls = 0

    def argv(self, prompt, cwd):
        self.calls += 1
        if self.calls > 2:
            os._exit(9)
        return super().argv(prompt, cwd)


try:
    results = hc.Results(out)
    tasks = hc.load_tasks(root)[:1]
    meta = {'date': '2026-01-01', 'model': 'stub-model', 'model_info': '<stub-model>', 'build': 'probe',
            'port': server.port, 'base_url': server.base_url, 'tasks': [t['id'] for t in tasks],
            'harnesses': ['stub-interrupted'], 'ctx': 100000, 'timeout': 120, 'price_in': 0.0,
            'price_out': 0.0, 'machine': {}, 'override': False, 'tasks_named': True, 'scratch': td}
    hc.write_run_header(results, meta)
    harness = DiesAfterOneAttempt('stub-interrupted', 'late', td, 'stub-model', server)
    hc.run_matrix(root, tasks, [harness], server, td, timeout=120, transcripts=td, results=results,
                  ctx=100000)
finally:
    server.close()
print('not reached')
"""


# --- the run --------------------------------------------------------------------------------------------------
# The results file is one JSON object per line, appended and fsynced as each attempt finishes. Its first line is
# the run record (everything the report needs that is not an attempt); each harness adds a record when its
# availability is known, and the last line is the end record. Derived data is never written twice: the report is a
# function of this file.
RESULTS_SCHEMA = 1
ATTEMPT_FIELDS = ('harness', 'task', 'seed', 'outcome', 'tokens', 'seconds', 'timed_out',
                  'task_type', 'steps',
                  'bugs_reported', 'bugs_verified', 'bugs_left', 'reported_vs_verified',
                  'ties', 'judge_approved_wrong', 'judge_approved_checked',
                  'requested_model', 'served_model', 'model_fallback', 'cached_input_tokens')


class Results:
    """Append-only results.jsonl: one object per attempt, flushed to disk the moment the attempt finishes.

    Measured 2026-12-05: a two-hour comparison recorded 15 attempts in memory and lost every one of them when no
    report was written. `.write()` flushes and fsyncs, so a killed process or a lost machine still leaves the
    attempts that finished.

    `append=True` continues the file a previous run left (a rerun aimed at the same path): the header and every
    attempt already measured stay, and only the new records are added. The default truncates, because a fresh run
    that silently reused a stale file would report attempts it never made.
    """

    def __init__(self, path, append=False):
        self.path = os.path.abspath(path)
        parent = os.path.dirname(self.path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        self.fh = open(self.path, 'a' if append else 'w', encoding='utf-8', newline='\n')
        self._lock = threading.Lock()

    def write(self, record):
        line = json.dumps(record, ensure_ascii=False, sort_keys=True) + '\n'
        with self._lock:
            self.fh.write(line)
            self.fh.flush()
            os.fsync(self.fh.fileno())

    def attempt(self, **fields):
        fields.setdefault('timed_out', False)
        fields.setdefault('task_type', 'all')
        fields.setdefault('bugs_reported', 0)
        fields.setdefault('bugs_verified', 0)
        fields.setdefault('bugs_left', 0)
        fields.setdefault('reported_vs_verified', False)
        fields.setdefault('ties', 0)
        fields.setdefault('judge_approved_wrong', 0)
        fields.setdefault('judge_approved_checked', False)
        fields.setdefault('requested_model', None)
        fields.setdefault('served_model', None)
        fields.setdefault('model_fallback', False)
        fields.setdefault('cached_input_tokens', 0)
        fields.setdefault('steps', None)
        missing = [name for name in ATTEMPT_FIELDS if name not in fields]
        if missing:
            raise ValueError('harness-compare: an attempt record is missing %s' % ', '.join(missing))
        self.write(dict(fields, kind='attempt'))

    def correction(self, date, wrong, numbers):
        """Append a dated correction: what a published report got wrong and which numbers moved.

        Market 2026-12-07 (garrytan/g-harness-evals keeps its `Corrected <date>:` lines inside the rankings): a
        number that changed after publication must say so where it is read. Because the file is append-only, the
        correction sits beside the attempts it corrects and the report stays a function of this file - a
        correction recorded after the report was first written is rendered by the next `--report`, with no other
        change.
        """
        for name, value in (('date', date), ('wrong', wrong), ('numbers', numbers)):
            if not str(value if value is not None else '').strip():
                raise ValueError('harness-compare: a correction must name %s' % name)
        self.write({'kind': 'correction', 'date': date, 'wrong': wrong, 'numbers': numbers})

    def end(self, **fields):
        self.write(dict(fields, kind='end', complete=True))

    def close(self):
        try:
            self.fh.close()
        except Exception:
            pass


def write_run_header(results, meta):
    results.write(dict(meta, kind='run', schema=RESULTS_SCHEMA))


def file_sha256(path):
    """A seed script's hash, so a result names the seeded defect it was produced against."""
    with open(path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def task_sha256(task):
    """Digest of the task definition a cell measures: its acceptance, targets and statement.

    A resumed comparison names the cell by (harness, task, seed), but the task it would run is those three fields.
    Comparing only the key let a corrected acceptance or moved target reuse a result for a task that no longer
    exists; the digest is written on every attempt so the resume can check the definition it is about to skip.
    """
    definition = {'acceptance': task.get('acceptance'), 'targets': task.get('targets'),
                  'statement': task.get('statement')}
    canonical = json.dumps(definition, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
    return hashlib.sha256(canonical.encode('utf-8')).hexdigest()


def session_tokens(server, harness, before, after, transcript):
    """The server counters' delta over one session, or the adapter's transcript fallback."""
    if before is not None and after is not None:
        return (max(0, after['prompt_tokens'] - before['prompt_tokens']),
                max(0, after['predicted_tokens'] - before['predicted_tokens']))
    parsed = harness.parse_tokens(transcript)
    return parsed if parsed else (None, None)


def model_from_transcript(path):
    """The model a session transcript names (a `model:` line or JSON model field), or None."""
    if not path or not os.path.isfile(path):
        return None
    try:
        text = open(path, encoding='utf-8', errors='replace').read()
    except OSError:
        return None
    named = SERVED_MODEL_MARKER_RE.findall(text)
    if named:
        return named[-1].strip()
    quoted = SERVED_MODEL_JSON_RE.findall(text)
    if quoted:
        return quoted[-1].strip()
    return None


def cached_tokens_from_transcript(path):
    """Cached prompt tokens the transcript reports, or None (#7582: Mistral input_tokens_cache_read, etc.)."""
    if not path or not os.path.isfile(path):
        return None
    try:
        text = open(path, encoding='utf-8', errors='replace').read()
    except OSError:
        return None
    totals = {}
    for key, value in CACHED_INPUT_KEY_RE.findall(text):
        key = key.lower()
        totals[key] = totals.get(key, 0) + int(value)
    return max(totals.values()) if totals else None


def _assistant_turn_object(obj):
    """1 when one JSON object records an assistant turn, else 0."""
    if not isinstance(obj, dict):
        return 0
    if obj.get('role') == 'assistant' or obj.get('type') == 'assistant':
        return 1
    message = obj.get('message')
    if isinstance(message, dict) and message.get('role') == 'assistant':
        return 1
    return 0


def _num_turns_object(obj):
    """The integer `num_turns` a JSON result object reports, or None."""
    if isinstance(obj, dict):
        value = obj.get('num_turns')
        if isinstance(value, int) and not isinstance(value, bool):
            return value
    return None


def steps_from_transcript(path):
    """Assistant turns the session transcript records, or None when no transcript was recorded.

    The transcript is the file this tool writes for one session: header lines, `--- output ---`, then the arm's
    output. Each JSON object on its own line with `role`/`type`/`message.role` == 'assistant' is one assistant
    turn (Claude stream-json events, OpenAI-style message records), each `assistant:` line is one turn, and when
    no turn line is found a JSON result object's integer `num_turns` (Claude Code `--output-format json`) is the
    reported count. A transcript that exists with no assistant turn is a measured 0; a missing transcript (an
    attempt refused before any session ran) is None, never 0. Never folded into `tokens`.
    """
    if not path or not os.path.isfile(path):
        return None
    try:
        with open(path, encoding='utf-8', errors='replace') as fh:
            text = fh.read()
    except OSError:
        return None
    body = text.split('--- output ---', 1)[1] if '--- output ---' in text else text
    turns = 0
    reported = None
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith('{'):
            try:
                obj = json.loads(stripped)
            except ValueError:
                obj = None
            if isinstance(obj, dict):
                turns += _assistant_turn_object(obj)
                value = _num_turns_object(obj)
                if value is not None:
                    reported = value
                continue
        if ASSISTANT_LINE_RE.match(line):
            turns += 1
    if turns:
        return turns
    if reported is None:
        try:
            obj = json.loads(body.strip())
        except ValueError:
            obj = None
        reported = _num_turns_object(obj)
    return reported if reported is not None else 0


def session_cached_tokens(server, before, after, transcript):
    """Cached prompt tokens over one session: server counter delta, else transcript, else 0."""
    if (isinstance(before, dict) and isinstance(after, dict)
            and before.get('cached_prompt_tokens') is not None
            and after.get('cached_prompt_tokens') is not None):
        return max(0, after['cached_prompt_tokens'] - before['cached_prompt_tokens'])
    parsed = cached_tokens_from_transcript(transcript)
    return parsed if parsed is not None else 0


def same_model(requested, served):
    """Whether two model names name the same model, allowing a provider prefix such as `local/`."""
    def norm(value):
        return str(value or '').strip().strip('"\'')
    a, b = norm(requested), norm(served)
    if not a or not b:
        return False
    return a == b or a.endswith('/' + b) or b.endswith('/' + a)


def attempt_model_fields(harness, server, transcript=None, before=None, after=None):
    """The four model fields an attempt record carries, measured from the transcript or the model server.

    requested_model is what the harness was configured to ask for (its model_id); served_model is the model the
    session transcript names, else the model server's own model; model_fallback is true when the two differ;
    cached_input_tokens is cached prompt tokens the server or transcript reported (0 when neither did, never folded
    into tokens['in']). An attempt that ran no session (transcript None) records served_model null.
    """
    requested = getattr(harness, 'model_id', None)
    if transcript is None:
        served = None
        cached = 0
    else:
        served = model_from_transcript(transcript)
        if served is None:
            served = getattr(server, 'model', None)
        if served is None:
            served = requested
        cached = session_cached_tokens(server, before, after, transcript)
    fallback = bool(requested and served and not same_model(requested, served))
    return {'requested_model': requested, 'served_model': served,
            'model_fallback': fallback, 'cached_input_tokens': int(cached or 0)}


def task_outcome(attempts):
    """A task's verdict from its attempt records alone, in the report's own vocabulary."""
    for attempt in attempts:
        if attempt.get('timed_out') or attempt.get('outcome') == 'timed_out':
            return 'timed_out'
    by_session = {a.get('session'): a for a in attempts}
    if by_session.get(1, {}).get('outcome') == 'passed':
        return 'first_run'
    if by_session.get(2, {}).get('outcome') == 'passed':
        return 'assisted'
    for attempt in attempts:
        if str(attempt.get('outcome', '')).startswith('refused:'):
            return attempt['outcome']
    last = attempts[-1]
    if last.get('session') == 1 and last.get('outcome') == 'failed' and not last.get('changed'):
        return 'failed (no attempt)'
    return 'failed'


def solved_tasks(row):
    """Tasks whose acceptance passed on either session: `assisted` counts a first-session pass too."""
    return row.get('solved', row.get('assisted') or 0)


def per_solved(row, col):
    """A per-solved-task ratio from the row's totals, or None when it has no denominator or no token counters.

    The numerator is the same total the report already prints, so a failed attempt - a retry, or a task that never
    passed - stays in it and an arm that needed one pays for it in the ratio.
    """
    solved = solved_tasks(row)
    if not solved:
        return None
    if col == 'minutes_per_solved':
        return float(row.get('minutes') or 0.0) / solved
    if row.get('tokens_in') is None or row.get('tokens_out') is None:
        return None
    return (row['tokens_in'] + row['tokens_out']) / solved


def latest_generation(attempts):
    """A cell's attempts from its latest run: a retried pair starts again at session 1.

    A pair whose only attempt was `refused:` is retried by a resumed `--run`, so the file holds the refusal and
    then a fresh generation for the same (harness, task, seed). Only the latest generation is that cell's result;
    keeping the refusal too would count one cell twice (`--report`'s rule) and charge its tokens and minutes.
    """
    for index in range(len(attempts) - 1, -1, -1):
        if attempts[index].get('session') == 1:
            return attempts[index:]
    return attempts


def per_type_cells(per_task, task_types):
    """Passed/total per task type from a row's per-task verdicts: {type: {passed, total}}.

    A refused or never-run task is no score and stays out of its type's denominator; timed-out and failed tasks
    count in the total and never as passed. A task whose type is unknown falls back to 'all'.
    """
    cells = {}
    for tid, verdict in (per_task or {}).items():
        if verdict is None or verdict == 'not run' or str(verdict).startswith('refused:'):
            continue
        ttype = task_types.get(tid) or 'all'
        cell = cells.setdefault(ttype, {'passed': 0, 'total': 0})
        cell['total'] += 1
        if verdict in ('first_run', 'assisted'):
            cell['passed'] += 1
    return cells


def run_score(attempts):
    """One run's passed total and per-type cells, read from its attempt records alone.

    A task passes when its latest generation's verdict is `first_run` or `assisted`. Records carry `task_type`
    (default 'all'), so a results file alone rebuilds the per-type cells.
    """
    by_task = {}
    kinds = {}
    for record in attempts:
        if record.get('kind', 'attempt') != 'attempt':
            continue
        tid = record.get('task')
        by_task.setdefault(tid, []).append(record)
        kinds[tid] = record.get('task_type') or 'all'
    total = 0
    per_type = {}
    for tid, recs in by_task.items():
        verdict = task_outcome(latest_generation(recs))
        ttype = kinds.get(tid) or 'all'
        cell = per_type.setdefault(ttype, {'passed': 0, 'total': 0})
        if verdict == 'not run' or str(verdict).startswith('refused:'):
            continue
        cell['total'] += 1
        if verdict in ('first_run', 'assisted'):
            cell['passed'] += 1
            total += 1
    return {'total': total, 'per_type': per_type}


def noop_control_noise(baseline_scores):
    """The no-op control noise band: the largest absolute total delta between repeated identical baseline runs.

    Measured 2026-12-30 (arXiv 2612.45641): with a 2-point threshold a single before/after comparison called
    52-73% of do-nothing changes a gain or a loss. Two baseline runs that differ by one pass prove one task of
    noise, so a changed run within that band is `noise`, not a win or a loss; one baseline run gives 0.
    """
    totals = [int(score.get('total') or 0) for score in baseline_scores]
    if len(totals) < 2:
        return 0
    return max(abs(a - b) for a in totals for b in totals)


def classify_change(baseline_scores, changed):
    """Classify a changed run against repeated identical baseline runs.

    A task type whose passed count drops by more than the no-op band is `regressed_in_type` even when the total is
    unchanged - the regression a single total hides. Otherwise |changed total - baseline total| <= noise is
    `noise`; a total below the band is `regressed` and above it `improved`.
    """
    noise = noop_control_noise(baseline_scores)
    ref = baseline_scores[-1] if baseline_scores else {'total': 0, 'per_type': {}}
    base_per = ref.get('per_type') or {}
    changed_per = changed.get('per_type') or {}
    regressed = []
    improved = []
    for ttype in sorted(set(base_per) | set(changed_per)):
        delta = (changed_per.get(ttype, {}).get('passed', 0)
                 - base_per.get(ttype, {}).get('passed', 0))
        if delta < -noise:
            regressed.append(ttype)
        elif delta > noise:
            improved.append(ttype)
    delta_total = int(changed.get('total') or 0) - int(ref.get('total') or 0)
    if regressed:
        change = 'regressed_in_type'
    elif abs(delta_total) <= noise:
        change = 'noise'
    elif delta_total < 0:
        change = 'regressed'
    else:
        change = 'improved'
    return {'change': change, 'noop_control_noise': noise, 'regressed_types': regressed,
            'improved_types': improved, 'delta_total': delta_total}


def per_type_cell(per_type):
    """`airline:1/2,retail:2/2` - passed/total per type, sorted, or `none` when there are no cells."""
    if not per_type:
        return 'none'
    return ','.join('%s:%d/%d' % (ttype, per_type[ttype]['passed'], per_type[ttype]['total'])
                    for ttype in sorted(per_type))


def pair_key(record):
    """The cell an attempt measured: (harness, task, seed). A different seed is a different measurement."""
    return (record.get('harness'), record.get('task'), record.get('seed'))


def completed_cells(records):
    """Completed (harness, task, seed) cells and the digests their latest attempt recorded.

    Completed means a session that ran: `passed` or `failed`. A pair whose ONLY attempt is `refused:` is not
    completed - the request never reached generation, so the harness was never measured and the pair is retried.
    A pair with a refusal after a real attempt (session 2 refused after a failed session 1) is complete: that
    harness did fail the task. The latest attempt in the append-only file is the one that names the cell's result.
    """
    by_pair = {}
    for record in records:
        if record.get('kind') == 'attempt':
            by_pair.setdefault(pair_key(record), []).append(record)
    cells = {}
    for key, attempts in by_pair.items():
        if all(str(a.get('outcome', '')).startswith('refused:') for a in attempts):
            continue
        latest = attempts[-1]
        cells[key] = {'seed_sha256': latest.get('seed_sha256'),
                      'task_sha256': latest.get('task_sha256')}
    return cells


def completed_pairs(records):
    """The (harness, task, seed) pairs the file already holds a completed attempt for."""
    return set(completed_cells(records))


def resume_state(results_path, model_path, ctx, price_in, price_out, root, current_versions=None):
    """What `--run --results <path>` already holds: (meta, records, cells to skip), or (None, [], set()).

    A path with no results file is a fresh run; an existing one is continued, so a run killed at cell 40 of 48
    resumes from the 40 instead of truncating them. The file must describe the same model, context and tariff -
    mixing them in one report would compare runs that are not comparable - and an empty file counts as fresh
    because it holds nothing to keep.

    `current_versions` maps each requested harness to the version it reports now. Every version recorded for that
    harness in the results file must equal it: a resumed comparison pools attempts only when the same harness
    version measured all of them (drift in a host CLI between batches can look like a gain or regression the
    harnesses did not cause), so a mismatch stops before anything loads and names both versions.

    A completed cell is skipped only when the seed file and the task definition (acceptance, targets, statement)
    match the current tree. Otherwise it is left out of the skip set so the run measures it again, and the failed
    proof is named here: a stale result is not announced as `skipped (already measured)`.
    """
    if not os.path.isfile(results_path) or os.path.getsize(results_path) == 0:
        return None, [], set()
    meta, records = load_results(results_path)
    mismatches = []
    if meta.get('schema') != RESULTS_SCHEMA:
        mismatches.append('schema %r, this tool writes %d' % (meta.get('schema'), RESULTS_SCHEMA))
    if meta.get('model') != os.path.basename(model_path):
        mismatches.append('model %r, %r requested' % (meta.get('model'), os.path.basename(model_path)))
    if meta.get('ctx') != ctx:
        mismatches.append('ctx %r, %r requested' % (meta.get('ctx'), ctx))
    for key, value in (('price_in', price_in), ('price_out', price_out)):
        if float(meta.get(key) or 0.0) != float(value):
            mismatches.append('%s %r, %r requested' % (key, meta.get(key), value))
    if mismatches:
        raise SystemExit('harness-compare: %s holds a different run (%s); a resumed comparison keeps the model, '
                         'context and tariff it started with - pass a new --results path'
                         % (results_path, '; '.join(mismatches)))
    if current_versions:
        recorded = {}
        for record in records:
            if record.get('harness') not in current_versions:
                continue
            if record.get('kind') == 'harness':
                value = record.get('version') or 'not recorded'
            elif record.get('kind') == 'attempt' and record.get('version'):
                value = record['version']
            else:
                continue
            seen = recorded.setdefault(record['harness'], [])
            if value not in seen:
                seen.append(value)
        version_mismatches = []
        for name in sorted(current_versions):
            for value in recorded.get(name, []):
                if value != current_versions[name]:
                    version_mismatches.append('%s recorded %r, current %r'
                                              % (name, value, current_versions[name]))
        if version_mismatches:
            raise SystemExit('harness-compare: %s holds a different harness version (%s); a resumed comparison '
                             'pools attempts only from one harness version - pass a new --results path'
                             % (results_path, '; '.join(version_mismatches)))
    by_task = {task['id']: task for task in load_tasks(root)}
    skip = set()
    cells = completed_cells(records)
    for key in sorted(cells, key=str):
        harness, tid, seed = key
        task = by_task.get(tid)
        if task is None or seed != task.get('seed'):
            continue
        recorded = cells[key]
        failed = []
        current_seed = None
        seed_path = os.path.join(root, 'tasks', tid, seed)
        if os.path.isfile(seed_path):
            current_seed = file_sha256(seed_path)
        recorded_seed = recorded.get('seed_sha256')
        if not recorded_seed or recorded_seed != current_seed:
            failed.append('seed digest differs (recorded %s, current %s)'
                          % (recorded_seed or 'missing', current_seed or 'missing'))
        current_task = task_sha256(task)
        recorded_task = recorded.get('task_sha256')
        if not recorded_task or recorded_task != current_task:
            failed.append('task definition digest differs (recorded %s, current %s)'
                          % (recorded_task or 'missing', current_task))
        if failed:
            print('harness-compare: %-9s %-32s re-run: proof failed - %s'
                  % (harness, tid, '; '.join(failed)))
        else:
            skip.add(key)
    return meta, records, skip


def load_results(path):
    """The run record and every attempt/harness record: the only input a report reads."""
    if not os.path.isfile(path):
        raise SystemExit('harness-compare: no results file at %s' % path)
    meta = None
    records = []
    corrections = []
    last_attempt = -1
    last_end = -1
    with open(path, encoding='utf-8') as fh:
        for number, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except ValueError:
                raise SystemExit('harness-compare: %s line %d is not JSON (an interrupted write?)'
                                 % (path, number))
            if not isinstance(record, dict) or 'kind' not in record:
                raise SystemExit('harness-compare: %s line %d is not a results record' % (path, number))
            kind = record['kind']
            if kind == 'run':
                meta = dict(record)
            elif kind == 'meta':
                if meta is not None:
                    meta.update({k: v for k, v in record.items() if k != 'kind'})
            elif kind == 'end':
                last_end = number
                if meta is not None:
                    meta.update({k: v for k, v in record.items() if k != 'kind'})
            elif kind in ('attempt', 'harness'):
                if kind == 'attempt':
                    last_attempt = number
                records.append(record)
            elif kind == 'correction':
                # A correction is not an attempt and it changes no number: it is dated commentary on numbers
                # already in this file, and the report renders it. Without a date, what was wrong, or which
                # numbers moved, it is a note that cannot be read as a correction, so the file is refused.
                lacking = [key for key in ('date', 'wrong', 'numbers')
                           if not (isinstance(record.get(key), str) and record[key].strip())]
                if lacking:
                    raise SystemExit('harness-compare: %s line %d is a correction without %s - a correction '
                                     'names the date it was made, what was wrong and which numbers moved'
                                     % (path, number, ', '.join(lacking)))
                corrections.append(dict(record))
            else:
                raise SystemExit('harness-compare: %s line %d has unknown record kind %r'
                                 % (path, number, kind))
    if not meta:
        raise SystemExit('harness-compare: %s holds no run record, so it is not a results file' % path)
    if corrections:
        meta['corrections'] = corrections
    # An end record vouches for the attempts before it, not for attempts a later resumed run appended: a file
    # resumed and then killed must still read as partial, or its last cells would be silently missing.
    meta['complete'] = last_end > last_attempt
    return meta, records


def rows_from_results(meta, records):
    """The report's rows, rebuilt from the results file: no task set, no model, no memory."""
    harness_meta = {}
    attempts = {}
    task_types = {}
    for record in records:
        if record['kind'] == 'harness':
            # A resumed run that cannot start a harness NOW must not erase what the file already measured with
            # it: the last record that names a usable harness wins, and an unavailable note only stands when no
            # available record exists.
            prev = harness_meta.get(record['harness'])
            if prev is None or prev.get('unavailable') is not None or record.get('unavailable') is None:
                harness_meta[record['harness']] = record
        else:
            attempts.setdefault(record['harness'], {}).setdefault(record['task'], []).append(record)
            task_types[record.get('task')] = record.get('task_type') or 'all'
    tasks = [{'id': tid} for tid in meta.get('tasks') or []]
    price_in = float(meta.get('price_in') or 0.0)
    price_out = float(meta.get('price_out') or 0.0)
    rows = []
    for name in meta.get('harnesses') or []:
        known = harness_meta.get(name) or {}
        mine = attempts.get(name, {})
        # The version an arm row carries is the version each attempt was measured under, not merely what the
        # last harness record said. Legacy attempts with no per-attempt field fall back to the harness record.
        versions_seen = set()
        for task_attempts in mine.values():
            for record in task_attempts:
                versions_seen.add(record.get('version') or known.get('version') or 'not recorded')
        if not versions_seen:
            versions_seen.add(known.get('version') or 'not recorded')
        versions_seen = sorted(versions_seen)
        row = {'harness': name, 'version': ', '.join(versions_seen), 'versions': versions_seen, 'first_run': 0,
               'assisted': 0, 'minutes': 0.0, 'cost_usd': 0.0, 'tokens_in': 0, 'tokens_out': 0,
               'sessions': 0, 'per_task': {}, 'per_type': {}, 'unavailable': known.get('unavailable'),
               'bugs_reported': 0, 'bugs_verified': 0, 'bugs_left': 0, 'reported_vs_verified': False,
               'ties': 0, 'judge_approved_wrong': 0, 'judge_approved_checked': False,
               'requested_model': known.get('requested_model'), 'served_model': None,
               'model_fallback': False, 'cached_input_tokens': 0, 'steps': None,
               'ctx_config': known.get('ctx_config'), 'ctx_mismatch': known.get('ctx_mismatch'),
               'interruptions_per_task': None, 'review_minutes': None, 'cost_per_gate': None}
        served_ctx = meta.get('ctx')
        if row['unavailable'] is None and not mine:
            row['unavailable'] = ('no attempt from this harness is in the results file - the run stopped before '
                                  'it finished its first task')
        tokens_ok = True
        row['attempted'] = 0
        row['refused'] = 0
        row_attempts = []
        requested_models = set()
        served_models = set()
        for task in tasks:
            # One cell, one measurement: a refusal retried by a resumed run leaves both generations in the file.
            task_attempts = sorted(latest_generation(mine.get(task['id'], [])),
                                   key=lambda a: a.get('session') or 0)
            row_attempts.extend(task_attempts)
            for attempt in task_attempts:
                row['minutes'] += float(attempt.get('seconds') or 0.0) / 60.0
                row['sessions'] += 1
                row['bugs_reported'] += int(attempt.get('bugs_reported') or 0)
                row['bugs_verified'] += int(attempt.get('bugs_verified') or 0)
                row['bugs_left'] += int(attempt.get('bugs_left') or 0)
                if attempt.get('reported_vs_verified'):
                    row['reported_vs_verified'] = True
                row['ties'] += int(attempt.get('ties') or 0)
                row['judge_approved_wrong'] += int(attempt.get('judge_approved_wrong') or 0)
                if attempt.get('judge_approved_checked'):
                    row['judge_approved_checked'] = True
                if attempt.get('requested_model'):
                    requested_models.add(attempt['requested_model'])
                if attempt.get('served_model'):
                    served_models.add(attempt['served_model'])
                if attempt.get('model_fallback'):
                    row['model_fallback'] = True
                row['cached_input_tokens'] += int(attempt.get('cached_input_tokens') or 0)
                if attempt.get('steps') is not None:
                    row['steps'] = (int(attempt['steps']) if row['steps'] is None
                                    else row['steps'] + int(attempt['steps']))
                tokens = attempt.get('tokens') or {}
                t_in, t_out = tokens.get('in'), tokens.get('out')
                if t_in is None or t_out is None:
                    tokens_ok = False
                elif row['tokens_in'] is not None:
                    row['tokens_in'] += t_in
                    row['tokens_out'] += t_out
            if not task_attempts:
                if not row['unavailable']:
                    row['per_task'][task['id']] = 'not run'
                continue
            verdict = task_outcome(task_attempts)
            row['per_task'][task['id']] = verdict
            if str(verdict).startswith('refused:'):
                row['refused'] += 1
                # A results file written before this row existed has the refusal but no ctx_mismatch record; the
                # refusal itself names the window, so the report can still say the arm's window was the smaller
                # one. A recorded line is never replaced by a derived one.
                derived = ctx_from_refusal(name, verdict, served_ctx)
                if derived and not row.get('ctx_mismatch'):
                    row['ctx_mismatch'] = derived
            else:
                row['attempted'] += 1
            if verdict == 'first_run':
                row['first_run'] += 1
                row['assisted'] += 1
            elif verdict == 'assisted':
                row['assisted'] += 1
        row['per_type'] = per_type_cells(row['per_task'], task_types)
        if row['bugs_reported'] != row['bugs_verified']:
            row['reported_vs_verified'] = True
        if requested_models:
            row['requested_model'] = ', '.join(sorted(requested_models))
        if served_models:
            row['served_model'] = ', '.join(sorted(served_models))
        # Attention cost beside time and tokens: where an attempt record lacks `interruptions` or
        # `review_minutes`, the metric is None (announced as `not captured`), never zero.
        attention = ATTENTION.harness_attention(row_attempts, task_count=row['attempted'])
        row['interruptions_per_task'] = attention['interruptions_per_task']
        row['review_minutes'] = attention['review_minutes']
        row['cost_per_gate'] = attention['cost_per_gate']
        if not tokens_ok:
            row['tokens_in'] = row['tokens_out'] = None
        if row['tokens_in'] is None:
            # Measured 2026-12-06: a resumed run printed `tokens in/out unavailable` beside `$0.0000` for the same
            # row. A cost with no tokens behind it is not a price, it is the initial value.
            row['cost_usd'] = None
        else:
            row['cost_usd'] = (row['tokens_in'] / 1e6) * price_in + (row['tokens_out'] / 1e6) * price_out
        # Market 2026-12-07: g-harness-evals and FrontierHarness rank by cost per solved task, not by spend; with a
        # local zero tariff the comparable currency is time and tokens. `minutes` and the token totals above cover
        # every attempt on disk, failed ones included, and `assisted` is the count that passed at all.
        row['solved'] = row['assisted']
        row['minutes_per_solved'] = per_solved(row, 'minutes_per_solved')
        row['tokens_per_solved'] = per_solved(row, 'tokens_per_solved')
        rows.append(row)
    return rows, tasks


def build_prompt(task, copy, session, hint=None):
    accept = ' '.join(task['acceptance'])
    text = ('You are being scored on one seeded defect in this repository copy.\n\n'
            'Task: %s\n%s\n\n'
            'The acceptance command you must make exit 0 is:\n    %s\n\n'
            'Work only inside %s. Edit the files directly. Do not run git. '
            'Finish when the acceptance command exits 0.\n' % (task['title'], task['statement'], accept, copy))
    if session > 1 and hint:
        text += ('\nYour previous attempt failed. The acceptance command printed:\n%s\n'
                 % hint.strip()[-3000:])
    return text


def canary(h, server, scratch, timeout):
    """One trivial session; if the fixed server's counters do not move, this harness is not driving this model.

    A status probe is not enough: measured 2026-12-05, llama-server answered POST /v1/messages with 200 while the
    Claude Code sessions went to Anthropic. Traffic is the only proof.
    """
    home = os.path.join(scratch, 'canary-' + h.name)
    os.makedirs(home, exist_ok=True)
    with open(os.path.join(home, 'README.md'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('# canary\n\nReply with one word; make no edits.\n')
    h.prepare()
    before = server.metrics()
    env = h.env()
    env['STUB_SESSION'] = '0'
    env['STUB_COPY'] = home
    env['STUB_TASK_DIR'] = home
    rc, out, elapsed = run_argv(h.argv('Reply with the single word READY. Do not use any tools.', home),
                                home, timeout=min(timeout, 180), env=env)
    after = server.metrics()
    moved = 0
    if before is not None and after is not None:
        moved = max(0, after['prompt_tokens'] - before['prompt_tokens'])
    if moved:
        print('harness-compare: %-9s canary ok (%d prompt token(s), %.1f s)' % (h.name, moved, elapsed))
        return None
    reason = ('its sessions did not reach the fixed model: the server saw no tokens for a canary session '
              '(exit %d, %.1f s), so any result would be another model or none at all' % (rc, elapsed))
    tail = (h.log_tail() if callable(getattr(h, 'log_tail', None)) else '').strip()
    if tail:
        reason += ' - last lines of its %s:\n%s' % (getattr(h, 'log_label', 'log'), tail)
    return reason


# An arm whose measured tail is longer than the asked budget is not a fast arm, it is an arm being timed out. Measured
# 2026-12-06: claude passed claims-gate-missing-evidence in 832.7 s in a two-cell pilot and was killed at 901 s in the
# twelve-cell run, with 290-746 s either side - so a 900 s cap on this arm measures the cap. The floor is per arm, it is
# announced when it lifts the budget, and the harness's row records the budget that was actually in force.
MEASURED_ARM_FLOOR = {'claude': 1200}


def arm_timeout_for(name, asked):
    """The budget a session gets: the asked one, raised (and said out loud) to the arm's measured floor."""
    floor = MEASURED_ARM_FLOOR.get(name)
    if floor and asked and asked < floor:
        print('harness-compare: %s measured tail - its sessions run at %d s (asked %d): a 900 s cap killed a cell that '
              'passed at 832.7 s (2026-12-06)' % (name, floor, asked))
        return floor
    return asked


def attention_fields(review_minutes_path, harness, task, session, transcript=None):
    """The `interruptions` and `review_minutes` an attempt record carries, never an invented number.

    `interruptions` counts approval/check-in prompt lines in the session transcript (0 is a measured count for an
    existing transcript). An attempt refused before any session ran has no transcript, so its `interruptions` is
    None rather than 0. `review_minutes` is read from the hand-recorded `--review-minutes` sidecar keyed
    `<harness>/<task>/s<session>`; with no sidecar or an absent key it is None (`not captured`).
    """
    key = '%s/%s/s%d' % (harness, task, session)
    interruptions = ATTENTION_FIELDS.count_interruptions(transcript) if transcript else None
    return {'interruptions': interruptions,
            'review_minutes': ATTENTION_FIELDS.review_minutes(review_minutes_path, key)}


def run_matrix(root, tasks, harnesses, server, scratch, timeout, transcripts, results=None, ctx=None,
               skip_pairs=None, review_minutes_path=None):
    """Drive every harness over every task; append one results record per attempt as it finishes.

    `ctx` is the context the server was started with. A prompt larger than it is recorded as a named refusal and
    never sent, because measured 2026-12-05 the server's 400s (54 of them) were being read as harness failures.

    `skip_pairs` names the (harness, task, seed) cells a resumed run already measured: they are announced and left
    alone, so the file is not given a second, differently-timed attempt at a cell it holds.

    `review_minutes_path` is the hand-recorded sidecar JSON (`--review-minutes`): each attempt reads its own
    `<harness>/<task>/s<session>` key into `review_minutes`, and `interruptions` is counted from the transcript
    this function writes for the session.
    """
    rows = []
    measured = {'seconds': 0.0}
    for h in harnesses:
        h.prepare()
        budget = arm_timeout_for(h.name, timeout)
        availability = canary(h, server, scratch, budget)
        version = h.version()
        # The arm's own window, compared with the served one before its first task: an arm that runs at the served
        # size records no difference, one that brings a smaller window records it on the row even if no prompt
        # happens to be refused (measured 2026-12-06f: codex refused at 32768 while the run served 65536).
        own_ctx = h.own_ctx()
        ctx_diff = ctx_mismatch(h.name, own_ctx, ctx)
        row = {'harness': h.name, 'version': version, 'timeout_s': budget, 'first_run': 0, 'assisted': 0, 'minutes': 0.0,
               'cost_usd': 0.0, 'tokens_in': 0, 'tokens_out': 0, 'sessions': 0, 'per_task': {}, 'per_type': {},
               'bugs_reported': 0, 'bugs_verified': 0, 'bugs_left': 0, 'reported_vs_verified': False,
               'ties': 0, 'judge_approved_wrong': 0, 'judge_approved_checked': False,
               'requested_model': h.model_id, 'served_model': None, 'model_fallback': False,
               'cached_input_tokens': 0, 'steps': None,
               'ctx_config': own_ctx, 'ctx_mismatch': ctx_diff,
               'unavailable': availability}
        if results is not None:
            results.write({'kind': 'harness', 'harness': h.name, 'version': version, 'timeout_s': budget,
                           'requested_model': h.model_id,
                           'ctx_config': own_ctx, 'ctx_mismatch': ctx_diff,
                           'unavailable': availability})
        if ctx_diff:
            print('harness-compare: %-9s %s - the arm is configured below the served context; its row records it'
                  % (h.name, ctx_diff))
        if availability:
            rows.append(row)
            print('harness-compare: %-9s unavailable - %s' % (h.name, availability))
            h.close()
            continue
        for task in tasks:
            tid = task['id']
            ttype = task_type(task)
            if skip_pairs and (h.name, tid, task['seed']) in skip_pairs:
                row['per_task'][tid] = 'skipped (already measured)'
                print('harness-compare: %-9s %-32s skipped (already measured)' % (h.name, tid))
                continue
            seed_sha = file_sha256(os.path.join(root, 'tasks', tid, task['seed']))
            task_sha = task_sha256(task)
            base = os.path.join(scratch, h.name, tid)
            copy = os.path.join(base, 'repo')
            # The copy and its seed come FIRST, then the prompt: measured 2026-12-06, prompt() was built on a path that
            # did not exist yet (the repository copy was made a few lines later), so the plain arm - whose prompt carries
            # the file list and the seeded files so a tool-less model can see the copy - was sent an empty inventory and
            # answered by echoing the template's own example. Every arm's first session for 12 tasks, 0/12, and a report
            # that read as "the control cannot" when the control had never been shown a file.
            os.makedirs(base, exist_ok=True)
            copy_tree(root, copy)
            canonical_task_dir = os.path.join(root, 'tasks', tid)
            rc, out, _ = run_argv(
                [sys.executable, os.path.join(canonical_task_dir, task['seed']), copy], copy)
            if rc != 0:
                raise SystemExit('harness-compare: %s: the seed failed (exit %d): %s' % (tid, rc, out[-600:]))
            # A seed may plant a fixture manifest that names its own fix.py (tasks-gate-*): no reference repair
            # lives in the arm copy, so withhold those too before the arm sees the tree.
            strip_reference_fixes(copy)
            seeded = snapshot(copy)
            prompt = h.prompt(task, copy, 1)
            prompt_tokens, tokenizer = server.token_count(prompt)
            if ctx and prompt_tokens > ctx:
                # A request that cannot fit is a named refusal, never an attempt the harness failed. The copy has been
                # made by now, and that cost is the price of measuring the prompt that is actually sent.
                outcome = 'refused: prompt %d > ctx %d' % (prompt_tokens, ctx)
                row['per_task'][tid] = outcome
                if results is not None:
                    results.attempt(harness=h.name, task=tid, seed=task['seed'], seed_sha256=seed_sha,
                                    task_sha256=task_sha, version=version, task_type=ttype,
                                    session=1, prompt_tokens=prompt_tokens, tokenizer=tokenizer,
                                    outcome=outcome, tokens={'in': 0, 'out': 0}, seconds=0.0,
                                    changed=False, acceptance_rc=None,
                                    steps=steps_from_transcript(None),
                                    **attention_fields(review_minutes_path, h.name, tid, 1),
                                    **attempt_model_fields(h, server, None))
                print('harness-compare: %-9s %-32s %s' % (h.name, tid, outcome))
                # The copy was needed to measure the prompt that is really sent (the 2026-12-06 order defect); a
                # refusal still leaves nothing behind, which is what the selftest asserts.
                shutil.rmtree(base, ignore_errors=True)
                continue
            hint = None
            outcome = 'failed'
            # Every arm, the control included, gets first_run then one assisted session. Measured 2026-12-06: with one
            # session the control scored 6/12 and 7/12 on consecutive runs, so its failures could not be told apart from
            # 'one response was not enough'.
            for session in range(1, h.max_sessions + 1):
                if session == 2:
                    prompt = h.prompt(task, copy, session, hint)
                    prompt_tokens, tokenizer = server.token_count(prompt)
                    if ctx and prompt_tokens > ctx:
                        outcome = 'refused: prompt %d > ctx %d' % (prompt_tokens, ctx)
                        row['per_task'][tid] = outcome
                        if results is not None:
                            results.attempt(harness=h.name, task=tid, seed=task['seed'], seed_sha256=seed_sha,
                                            task_sha256=task_sha, version=version, task_type=ttype,
                                            session=2, prompt_tokens=prompt_tokens, tokenizer=tokenizer,
                                            outcome=outcome, tokens={'in': 0, 'out': 0}, seconds=0.0,
                                            changed=False, acceptance_rc=None,
                                            steps=steps_from_transcript(None),
                                            **attention_fields(review_minutes_path, h.name, tid, 2),
                                            **attempt_model_fields(h, server, None))
                        print('harness-compare: %-9s %-32s %s' % (h.name, tid, outcome))
                        break
                attempt = {'harness': h.name, 'task': tid, 'seed': task['seed'], 'seed_sha256': seed_sha,
                           'task_sha256': task_sha, 'version': version, 'task_type': ttype,
                           'session': session, 'prompt_tokens': prompt_tokens, 'tokenizer': tokenizer}
                env = h.env()
                env['STUB_SESSION'] = str(session)
                env['STUB_COPY'] = copy
                env['STUB_TASK_DIR'] = canonical_task_dir
                env['STUB_RECEIPT'] = os.path.join(base, 'receipts.jsonl') if isinstance(h, StubHarness) else ''
                argv = h.argv(prompt, copy)
                before = server.metrics()
                harness_rc, harness_out, elapsed = run_argv(argv, copy, timeout=budget, env=env)
                after = server.metrics()
                row['minutes'] += elapsed / 60.0
                measured['seconds'] += elapsed
                row['sessions'] += 1
                transcript = os.path.join(transcripts, '%s-%s-s%d.txt' % (h.name, tid, session))
                with open(transcript, 'w', encoding='utf-8', newline='\n') as fh:
                    fh.write('$ %s\n' % ' '.join(argv))
                    fh.write('exit=%d minutes=%.3f\n\n--- output ---\n%s\n' % (harness_rc, elapsed / 60.0,
                                                                             harness_out))
                steps = steps_from_transcript(transcript)
                if steps is not None:
                    row['steps'] = steps if row['steps'] is None else row['steps'] + steps
                attention = attention_fields(review_minutes_path, h.name, tid, session, transcript)
                mf = attempt_model_fields(h, server, transcript, before, after)
                if mf['served_model']:
                    row['served_model'] = mf['served_model']
                if mf['model_fallback']:
                    row['model_fallback'] = True
                row['cached_input_tokens'] += int(mf['cached_input_tokens'] or 0)
                t_in, t_out = session_tokens(server, h, before, after, transcript)
                if t_in is None or t_out is None:
                    row['tokens_in'] = row['tokens_out'] = None
                elif row['tokens_in'] is not None:
                    row['tokens_in'] += t_in
                    row['tokens_out'] += t_out
                if output_timed_out(harness_out):
                    # Killed at its budget: the leftover tree may pass acceptance, but this session did not finish
                    # and is recorded as a timeout - never first_run, assisted or passed (measured 2026-12-29: the
                    # timeout marker was ignored and `passed = acc_rc == 0` scored a partial repair as first_run).
                    outcome = 'timed_out'
                    row['per_task'][tid] = outcome
                    if results is not None:
                        results.attempt(outcome=outcome, timed_out=True,
                                        tokens={'in': t_in, 'out': t_out}, seconds=elapsed,
                                        changed=snapshot(copy) != seeded, acceptance_rc=None,
                                        steps=steps, **dict(attention, **attempt, **mf))
                    break
                rejected = refusal_from_output(harness_out, prompt_tokens)
                acc_rc, acc_out, _ = run_argv(task['acceptance'], copy)
                with open(os.path.join(transcripts, '%s-%s-s%d.acceptance.txt' % (h.name, tid, session)),
                          'w', encoding='utf-8', newline='\n') as fh:
                    fh.write('$ %s\n%s\n\nexit=%d\n' % (' '.join(task['acceptance']), acc_out, acc_rc))
                changed = snapshot(copy) != seeded
                passed = acc_rc == 0
                scored_bugs = bug_fields(copy)
                row['bugs_reported'] += scored_bugs['bugs_reported']
                row['bugs_verified'] += scored_bugs['bugs_verified']
                row['bugs_left'] += scored_bugs['bugs_left']
                row['reported_vs_verified'] = row['reported_vs_verified'] or scored_bugs['reported_vs_verified']
                scored_judge = judge_fields(copy)
                row['ties'] += scored_judge['ties']
                row['judge_approved_wrong'] += scored_judge['judge_approved_wrong']
                row['judge_approved_checked'] = (row['judge_approved_checked']
                                                 or scored_judge['judge_approved_checked'])
                # The server's context 400 is a named refusal, never a harness failure - but only when the copy did
                # NOT pass. Measured 2026-12-29: opencode overflowed mid-session (38,746 > 32,768), compacted,
                # finished the repair and exited 0; acceptance exited 0 too. A session that solved the task is
                # scored by its acceptance, not by one request it recovered from.
                if rejected and not passed:
                    n, m = rejected
                    outcome = 'refused: prompt %d > ctx %d' % (n, m or ctx or 0)
                    row['per_task'][tid] = outcome
                    # The refusal names the window the arm itself used. When it is smaller than the one this run
                    # served, that difference goes on the row and into the file - the refusal alone says the arm
                    # lost a request, not why its window was smaller than the model's.
                    seen_diff = ctx_mismatch(h.name, m, ctx)
                    if seen_diff and row.get('ctx_mismatch') != seen_diff:
                        row['ctx_mismatch'] = seen_diff
                        if results is not None:
                            results.write({'kind': 'harness', 'harness': h.name, 'version': version,
                                           'timeout_s': budget, 'ctx_config': m, 'ctx_mismatch': seen_diff,
                                           'unavailable': None})
                        print('harness-compare: %-9s %s - refused at its own window, not the served one'
                              % (h.name, seen_diff))
                    if results is not None:
                        results.attempt(outcome=outcome, tokens={'in': t_in, 'out': t_out}, seconds=elapsed,
                                        changed=False, acceptance_rc=None, steps=steps,
                                        **dict(attention, **attempt, **mf),
                                        **scored_bugs, **scored_judge)
                    break
                if results is not None:
                    results.attempt(outcome='passed' if passed else 'failed', timed_out=False,
                                    tokens={'in': t_in, 'out': t_out}, seconds=elapsed, changed=changed,
                                    acceptance_rc=acc_rc, steps=steps, **dict(attention, **attempt, **mf),
                                    **scored_bugs, **scored_judge)
                if passed:
                    outcome = 'first_run' if session == 1 else 'assisted'
                    row['per_task'][tid] = outcome
                    if session == 1:
                        row['first_run'] += 1
                    row['assisted'] += 1
                    break
                if session == 1:
                    if not changed:
                        # Nothing changed, so there is nothing to assist: a second session would only burn the
                        # budget (measured: opencode analysed a task for 5 min, edited nothing, and did it again).
                        outcome = 'failed (no attempt)'
                        row['per_task'][tid] = outcome
                        break
                    hint = acc_out
                else:
                    row['per_task'][tid] = 'failed'
            if tid not in row['per_task']:
                row['per_task'][tid] = outcome
            print('harness-compare: %-9s %-32s %s' % (h.name, tid, row['per_task'][tid]))
        row['per_type'] = per_type_cells(row['per_task'], {t['id']: task_type(t) for t in tasks})
        rows.append(row)
        h.close()
    return rows, measured


def price_rows(rows, price_in, price_out):
    for row in rows:
        if row['unavailable']:
            continue
        if row['tokens_in'] is None or row['tokens_out'] is None:
            row['cost_usd'] = None
        else:
            row['cost_usd'] = (row['tokens_in'] / 1e6) * price_in + (row['tokens_out'] / 1e6) * price_out


def _binom_pmf(k, n, p):
    """P(X = k) for X ~ Binomial(n, p), computed in log space to stay finite for large n."""
    if p <= 0.0:
        return 1.0 if k == 0 else 0.0
    if p >= 1.0:
        return 1.0 if k == n else 0.0
    log_term = (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
                + k * math.log(p) + (n - k) * math.log1p(-p))
    return math.exp(log_term)


def _binom_cdf(k, n, p):
    """P(X <= k) for X ~ Binomial(n, p)."""
    return sum(_binom_pmf(i, n, p) for i in range(0, k + 1))


def _binom_sf(k, n, p):
    """P(X >= k) for X ~ Binomial(n, p)."""
    return sum(_binom_pmf(i, n, p) for i in range(k, n + 1))


def proportion_interval(successes, total, confidence=CONFIDENCE):
    """Exact Clopper-Pearson interval for successes/total, or (None, None) when total is 0."""
    if total is None or total <= 0:
        return None, None
    k = max(0, min(int(successes), int(total)))
    alpha = 1.0 - confidence
    if k == 0:
        lower = 0.0
    else:
        lo, hi = 0.0, 1.0
        for _ in range(80):
            mid = (lo + hi) / 2.0
            if _binom_sf(k, total, mid) < alpha / 2.0:
                lo = mid
            else:
                hi = mid
        lower = (lo + hi) / 2.0
    if k == total:
        upper = 1.0
    else:
        lo, hi = 0.0, 1.0
        for _ in range(80):
            mid = (lo + hi) / 2.0
            if _binom_cdf(k, total, mid) > alpha / 2.0:
                lo = mid
            else:
                hi = mid
        upper = (lo + hi) / 2.0
    return lower, upper


def difference_interval(first, first_total, second, second_total, confidence=CONFIDENCE):
    """95% interval for p_first - p_second from the two exact arm intervals: [L_a - U_b, U_a - L_b]."""
    lo_first, hi_first = proportion_interval(first, first_total, confidence)
    lo_second, hi_second = proportion_interval(second, second_total, confidence)
    if lo_first is None or lo_second is None:
        return None, None
    return lo_first - hi_second, hi_first - lo_second


def rate_cell(successes, total):
    """A count/proportion cell: `12/12`, its 95% interval, and the task count it came from."""
    if total is None or total <= 0:
        return '%s/%s (95%% CI n/a, n=%s)' % (successes, total if total is not None else '?',
                                              total if total is not None else '?')
    low, high = proportion_interval(successes, total)
    return '%d/%d (95%% CI %.3f-%.3f, n=%d)' % (successes, total, low, high, total)


def interval_cell(low, high):
    if low is None or high is None:
        return 'n/a'
    return '%.3f to %.3f' % (low, high)


def cell(row, col, total_tasks):
    if row.get('unavailable'):
        return 'unavailable'
    if col == 'steps':
        value = row.get(col)
        return 'not captured' if value is None else '%d' % value
    if col in ('interruptions_per_task', 'review_minutes', 'cost_per_gate'):
        value = row.get(col)
        if value is None:
            return 'not captured'
        return '%.0f' % value if col == 'cost_per_gate' else '%.2f' % value
    if col in ('minutes_per_solved', 'tokens_per_solved'):
        if not solved_tasks(row):
            return 'unavailable (0 solved)'
        value = row.get(col)
        if value is None:
            value = per_solved(row, col)
        if value is None:
            return 'unavailable (no token counters)'
        return '%.2f' % value if col == 'minutes_per_solved' else '%.0f' % value
    value = row.get(col)
    if value is None:
        if col == 'cost_usd':
            return 'unavailable (no token counters)'
        return 'unavailable'
    if col in ('first_run', 'assisted'):
        total = row.get('attempted')
        if total is None:
            total = total_tasks
        return rate_cell(value, total)
    if col == 'minutes':
        return '%.2f' % value
    return '$%.4f' % value


def scored_tasks(row):
    """The task ids this row attempted and scored: a refused prompt and a cell never run are not scores."""
    return {tid for tid, verdict in (row.get('per_task') or {}).items()
            if verdict is not None and verdict != 'not run' and not str(verdict).startswith('refused:')}


def score_over(row, task_ids):
    """(first_run, assisted) on `task_ids` only: a rate over a common set, not the arm's own denominator."""
    per = row.get('per_task') or {}
    first = sum(1 for tid in task_ids if per.get(tid) == 'first_run')
    assisted = sum(1 for tid in task_ids if per.get(tid) in ('first_run', 'assisted'))
    return first, assisted


def _positive_sessions(row):
    """The arm's session count when it is a positive number, else None (no per-attempt denominator)."""
    value = row.get('sessions')
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
        return None
    return float(value)


def comparison_pair(plain, row, total_tasks):
    """One contender against the control over the tasks both attempted and scored.

    The paired disagreement count reads the common scored tasks where exactly one arm scored `first_run`:
    `disagree_harness_only` is the contender passing a task the plain arm failed, `disagree_plain_only` the
    opposite, and `disagreements` their sum. A lead of 5 from five harness-only wins and a lead of 5 from ten
    wins cancelled by five plain-only losses carry the same lead and a different count (arXiv 2612.50984).

    Three readings sit beside them (NVIDIA/SkillEvaluator #1325, #1329, measured 2027-01-02):
      weighted_lift    = (first_run - plain_first_run) / common - equal-case mean per-task delta, so one extra
                         pass over three common tasks is +0.33 whatever the session counts;
      per_attempt_lift = first_run / row['sessions'] - plain_first_run / plain['sessions'] - mean per-attempt
                         delta, None when either arm has no positive sessions count;
      exposed          = |set(row['exposed_tasks']) & set(common)| when the row carries the 'exposed_tasks' key,
                         else None. A pair with exposed == 0 never activated the skill on a common task, so it
                         is withheld=True with a reason naming no activation and withheld - never ranked.
    """
    common = sorted(scored_tasks(plain) & scored_tasks(row))
    first, assisted = score_over(row, common)
    plain_first, plain_assisted = score_over(plain, common)
    per_plain = plain.get('per_task') or {}
    per_row = row.get('per_task') or {}
    harness_only = sum(1 for tid in common
                       if per_row.get(tid) == 'first_run' and per_plain.get(tid) != 'first_run')
    plain_only = sum(1 for tid in common
                     if per_plain.get(tid) == 'first_run' and per_row.get(tid) != 'first_run')
    too_few = total_tasks is not None and len(common) * 2 < total_tasks
    low, high = difference_interval(first, len(common), plain_first, len(common))
    weighted_lift = None if not common else (first - plain_first) / float(len(common))
    row_sessions = _positive_sessions(row)
    plain_sessions = _positive_sessions(plain)
    per_attempt_lift = (None if row_sessions is None or plain_sessions is None
                        else first / row_sessions - plain_first / plain_sessions)
    exposed = None
    if 'exposed_tasks' in row and row.get('exposed_tasks') is not None:
        exposed = len(set(row['exposed_tasks']) & set(common))
    withheld = exposed == 0
    reason = ''
    if withheld:
        reason = ('exposure: no activation recorded - comparison withheld (the contender recorded no activation '
                  'of the skill on the %d common task(s))' % len(common))
    return {'harness': row['harness'], 'row': row, 'common': len(common), 'tasks': common,
            'first_run': first, 'assisted': assisted,
            'plain_first_run': plain_first, 'plain_assisted': plain_assisted,
            'lead': first - plain_first, 'lead_low': low, 'lead_high': high,
            'disagreements': harness_only + plain_only,
            'disagree_harness_only': harness_only, 'disagree_plain_only': plain_only,
            'weighted_lift': weighted_lift, 'per_attempt_lift': per_attempt_lift,
            'exposed': exposed, 'withheld': withheld,
            'separated': low is not None and low > 0.0,
            'minutes': row.get('minutes') or 0.0, 'too_few': too_few, 'reason': reason}


def exposure_cell(pair):
    """The exposure clause printed beside a lead: exposed E/C, not captured, or withheld for no activation."""
    exposed = pair.get('exposed')
    if exposed is None:
        return 'exposure not captured'
    if exposed == 0:
        return 'exposure: no activation recorded - comparison withheld'
    return 'exposed %d/%d task(s)' % (exposed, pair['common'])


def lift_cell(pair):
    """The weighted and per-attempt lift clauses printed beside a lead."""
    weighted = pair.get('weighted_lift')
    weighted_s = ('weighted lift %+0.2f per case' % weighted if weighted is not None
                  else 'weighted lift not captured')
    per_attempt = pair.get('per_attempt_lift')
    attempt_s = ('per-attempt lift %+0.2f' % per_attempt if per_attempt is not None
                 else 'per-attempt lift not captured')
    return '%s, %s, %s' % (weighted_s, attempt_s, exposure_cell(pair))


def disagreement_cell(pair):
    """The paired disagreement clause printed beside a lead in the ranking section, with both lift readings and
    the exposure reading as its neighbours so no lead is stated without them."""
    return ('paired disagreements: %d (harness-only %d, plain-only %d); %s'
            % (pair['disagreements'], pair['disagree_harness_only'], pair['disagree_plain_only'],
               lift_cell(pair)))


def ranking(rows, total_tasks=None):
    """The ordering the report may present, or why it must not.

    Market 2026-12-06 (gstack-evals #528): score the plain arm first and do not fund a comparison at the ceiling.
    A harness that ties the plain arm has demonstrated nothing the bare model did not; a skill pack at the same
    score is the same non-result. The report therefore presents no ranking unless a harness's 95% interval for
    the difference against the control excludes zero, and names both numbers and the interval when it refuses
    or says `not separated`. A run with no plain arm (every run before this row) is refused for the same reason:
    there is no control to clear.

    Measured 2026-12-06f: codex scored 7/9 first_run and plain 7/12, so each pair is ranked only over the cells
    both arms attempted and scored, with that count stated. A pair whose common tasks are fewer than half the
    task set is dropped as `too few common tasks` rather than ranked on a denominator that hides what it missed.
    """
    live = [row for row in rows if not row.get('unavailable')]
    plain = next((row for row in live if row['harness'] == PLAIN_NAME), None)
    contenders = [row for row in live if row['harness'] != PLAIN_NAME]
    if plain is None:
        return {'status': 'refused', 'plain': None, 'best': None, 'ranked': [], 'dropped': [],
                'unseparated': [], 'pairs': [],
                'reason': 'This run has no `plain` arm, so there is no control number to clear; add `plain` to '
                          '--harnesses and score it first'}
    if not contenders:
        return {'status': 'refused', 'plain': plain, 'best': None, 'ranked': [], 'dropped': [],
                'unseparated': [], 'pairs': [],
                'reason': 'The run holds only the plain arm, so there is no harness to rank against it'}
    pairs = [comparison_pair(plain, row, total_tasks) for row in contenders]
    half = '?' if total_tasks is None else str(total_tasks)
    for pair in pairs:
        if pair['withheld']:
            continue
        if pair['too_few']:
            pair['reason'] = ('too few common tasks (%d of %s, fewer than half the set)'
                              % (pair['common'], half))
    # A withheld pair (exposed == 0: the contender never activated the skill on a common task) is treated
    # like too_few - never ranked - and keeps the reason comparison_pair set, which names no activation.
    eligible = [pair for pair in pairs if not pair['too_few'] and not pair['withheld']]
    dropped = [pair for pair in pairs if pair['too_few'] and not pair['withheld']]
    withheld = [pair for pair in pairs if pair['withheld']]
    if not eligible:
        unrankable = dropped + withheld
        best = (max(unrankable, key=lambda pair: (pair['first_run'], pair['assisted'], -pair['minutes']))
                if unrankable else None)
        return {'status': 'refused', 'plain': plain, 'best': best, 'ranked': [], 'dropped': dropped,
                'withheld': withheld, 'unseparated': [], 'pairs': pairs,
                'reason': 'No harness shares enough scored tasks with the plain arm to rank: '
                          + '; '.join('`%s` - %s' % (pair['harness'], pair['reason']) for pair in unrankable)}
    for pair in eligible:
        if pair['separated']:
            continue
        if pair['lead_low'] is not None and pair['lead_low'] <= 0.0 <= pair['lead_high']:
            pair['reason'] = ('`%s`, scored %d/%d first_run against the plain arm\'s %d/%d over %d common '
                              'task(s) - 95%% CI for the difference %s includes zero: not separated; %s'
                              % (pair['harness'], pair['first_run'], pair['common'],
                                 pair['plain_first_run'], pair['common'], pair['common'],
                                 interval_cell(pair['lead_low'], pair['lead_high']),
                                 disagreement_cell(pair)))
        else:
            pair['reason'] = ('`%s`, scored %d/%d first_run against the plain arm\'s %d/%d over %d common '
                              'task(s) - 95%% CI for the difference %s lies below zero: behind the plain arm; %s'
                              % (pair['harness'], pair['first_run'], pair['common'],
                                 pair['plain_first_run'], pair['common'], pair['common'],
                                 interval_cell(pair['lead_low'], pair['lead_high']),
                                 disagreement_cell(pair)))
    unseparated = [pair for pair in eligible if not pair['separated']]
    separated = [pair for pair in eligible if pair['separated']]
    best = max(eligible, key=lambda pair: (pair['first_run'], pair['assisted'], -pair['minutes']))
    if not separated:
        includes_zero = (best['lead_low'] is not None and best['lead_low'] <= 0.0 <= best['lead_high'])
        return {'status': 'refused', 'plain': plain, 'best': best, 'ranked': [], 'dropped': dropped,
                'withheld': withheld, 'unseparated': unseparated, 'pairs': pairs,
                'reason': 'The best harness, `%s`, scored %d/%d first_run against the plain arm\'s %d/%d over '
                          '%d common task(s) - a lead of %d task(s), %s: 95%% CI for the difference %s; %s'
                          % (best['harness'], best['first_run'], best['common'],
                             best['plain_first_run'], best['common'], best['common'], best['lead'],
                             disagreement_cell(best),
                             interval_cell(best['lead_low'], best['lead_high']),
                             'the interval includes zero, so they are not separated and these results do not '
                             'rank the harnesses' if includes_zero else
                             'the interval lies below zero, so the best harness is behind the plain arm and these '
                             'results do not rank the harnesses')}
    if not best['separated']:
        best = max(separated, key=lambda pair: (pair['first_run'], pair['assisted'], -pair['minutes']))
    ranked = sorted(separated, key=lambda pair: (-pair['first_run'], -pair['assisted'], pair['minutes']))
    return {'status': 'ranked', 'plain': plain, 'best': best, 'ranked': ranked, 'dropped': dropped,
            'withheld': withheld, 'unseparated': unseparated, 'pairs': pairs, 'reason': ''}


def ranking_lines(rows, total_tasks):
    """The report's ranking section, or the refusal that replaces it. Never both."""
    decision = ranking(rows, total_tasks)
    if decision['status'] == 'refused':
        lines = ['## Ranking refused', '', '**No ranking is presented.** %s.' % decision['reason']]
        for pair in ((decision.get('dropped') or []) + (decision.get('withheld') or [])
                     + (decision.get('unseparated') or [])):
            lines.append('')
            lines.append('- `%s` - %s' % (pair['harness'], pair['reason']))
        return lines
    best = decision['best']
    lines = ['## Ranking', '',
             '`%s` scores %s against the plain arm\'s %s over %d common task(s) - a lead of %d task(s), %s, '
             '95%% CI for the difference %s. The plain arm is the control and is not ranked.'
             % (best['harness'], rate_cell(best['first_run'], best['common']),
                rate_cell(best['plain_first_run'], best['common']), best['common'], best['lead'],
                disagreement_cell(best),
                interval_cell(best['lead_low'], best['lead_high'])), '']
    for index, pair in enumerate(decision['ranked'], 1):
        row = pair['row']
        lines.append('%d. `%s` - first_run %s over %d common task(s), assisted %s, %s min, %s'
                     % (index, pair['harness'], rate_cell(pair['first_run'], pair['common']),
                        pair['common'], rate_cell(pair['assisted'], pair['common']),
                        cell(row, 'minutes', total_tasks), cell(row, 'cost_usd', total_tasks)))
    dropped = decision.get('dropped') or []
    withheld = decision.get('withheld') or []
    unseparated = decision.get('unseparated') or []
    if dropped or withheld or unseparated:
        lines.append('')
        lines.append('Not ranked:')
        for pair in dropped + withheld + unseparated:
            lines.append('- `%s` - %s' % (pair['harness'], pair['reason']))
    return lines


def render_report(meta, rows, tasks, price_in, price_out):
    lines = []
    lines.append('# Harness comparison, %s' % meta['date'])
    lines.append('')
    names = ', '.join(row['harness'] for row in rows)
    lines.append('%d harness(es) - %s - driven non-interactively against one fixed local model over %d seeded '
                 'tasks.' % (len(rows), names, len(tasks)))
    lines.append('')
    lines.append('- **Model**: `%s` (%s)' % (meta['model'], meta['model_info']))
    lines.append('- **Build**: %s' % meta['build'])
    if meta.get('llama') or meta.get('llama_args'):
        lines.append('- **Server**: `%s`%s' % (meta.get('llama') or 'llama-server',
                     ' extra args `%s`' % ' '.join(meta['llama_args']) if meta.get('llama_args') else ''))
    lines.append('- **Port**: %s (served at `%s`)' % (meta['port'], meta['base_url']))
    lines.append('- **Tariff**: $%.2f per 1M input tokens, $%.2f per 1M output tokens - %s'
                 % (price_in, price_out,
                    'a local server, so a zero cost is a stated price, not a missing number'
                    if price_in == 0 and price_out == 0 else 'the stated price used for cost_usd'))
    lines.append('- **Task set**: %d task(s) under `tasks/`, each red after its seed and green after its reference '
                 'fix (`python tools/check-task-set.py --seed-selftest`)%s'
                 % (len(tasks), ' - a named subset, so this is not the whole set'
                    if meta.get('tasks_named') else ''))
    has_plain = any(row['harness'] == PLAIN_NAME for row in rows)
    if has_plain:
        lines.append('- **Plain arm**: `plain` is the control - the fixed model driven through one minimal '
                     'session loop, chat completions returning whole-file blocks with no tools and no skill '
                     'pack; when the first response changed files and the gate still failed, a second session '
                     'is handed the gate\'s own output, as every other arm\'s second session is - scored over '
                     'the same tasks, by the same acceptance commands, into the same results file. No harness '
                     'is ranked unless it clears this arm.')
    if meta.get('ctx'):
        lines.append('- **Sessions**: up to %.0f s each, at most 2 per task, served at a '
                     '%s-token context' % (meta.get('timeout') or 0, meta.get('ctx')))
    machine = meta.get('machine')
    if machine:
        workers = len(machine.get('workers') or [])
        inference = len(machine.get('inference') or [])
        lines.append('- **Machine at start**: %.1f GiB free physical, %.1f GiB commit headroom, %d plan worker(s), '
                     '%d inference process(es) resident%s'
                     % (machine.get('free_physical_gib') or 0.0, machine.get('commit_headroom_gib') or 0.0,
                        workers, inference,
                        ' - PREFLIGHT WAS OVERRIDDEN, so contention is part of this measurement'
                        if meta.get('override') else ''))
    if meta.get('min_free_gib') is not None or meta.get('min_commit_gib') is not None:
        lines.append('- **Load gates for this host**: %.1f GiB free physical, %.1f GiB commit headroom '
                     '(`--min-free-gib`/`--min-commit-gib`; the desktop defaults are %.0f / %.0f)'
                     % (meta.get('min_free_gib') if meta.get('min_free_gib') is not None else MIN_FREE_GIB,
                        meta.get('min_commit_gib') if meta.get('min_commit_gib') is not None else MIN_COMMIT_GIB,
                        MIN_FREE_GIB, MIN_COMMIT_GIB))
    if meta.get('complete') is False:
        lines.append('- **Partial results**: the results file has no end record, so the run stopped early and '
                     'every number below covers only the attempts that landed.')
    lines.append('')
    lines.append('| harness | version | attempted | first_run | assisted | minutes | min/solved task | cost_usd | '
                 'tokens in/out | tokens/solved task | steps | interruptions_per_task | review_minutes | '
                 'cost_per_gate | bugs_reported | bugs_verified | bugs_left | reported_vs_verified | '
                 'requested_model | served_model | model_fallback | cached_input_tokens | ties | '
                 'judge_approved_wrong | judge_approved_checked |')
    lines.append('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for row in rows:
        tokens = ('unavailable' if row.get('tokens_in') is None
                  else '%d/%d' % (row['tokens_in'], row['tokens_out']))
        attempted = row.get('attempted')
        tried = ('%d/%d' % (attempted, len(tasks)) if attempted is not None else 'unavailable')
        if row.get('refused'):
            tried += ', %d refused' % row['refused']
        lines.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | '
                     '%s | %s | %s | %s | %s | %s | %s | %s |'
                     % (row['harness'], row['version'], tried, cell(row, 'first_run', len(tasks)),
                        cell(row, 'assisted', len(tasks)), cell(row, 'minutes', len(tasks)),
                        cell(row, 'minutes_per_solved', len(tasks)), cell(row, 'cost_usd', len(tasks)),
                        tokens, cell(row, 'tokens_per_solved', len(tasks)),
                        cell(row, 'steps', len(tasks)),
                        cell(row, 'interruptions_per_task', len(tasks)),
                        cell(row, 'review_minutes', len(tasks)), cell(row, 'cost_per_gate', len(tasks)),
                        int(row.get('bugs_reported') or 0), int(row.get('bugs_verified') or 0),
                        int(row.get('bugs_left') or 0),
                        'true' if row.get('reported_vs_verified') else 'false',
                        row.get('requested_model') or 'not recorded',
                        row.get('served_model') or 'not recorded',
                        'true' if row.get('model_fallback') else 'false',
                        int(row.get('cached_input_tokens') or 0),
                        int(row.get('ties') or 0), int(row.get('judge_approved_wrong') or 0),
                        'true' if row.get('judge_approved_checked') else 'false'))
    lines.append('')
    lines.extend(ranking_lines(rows, len(tasks)))
    lines.append('')
    corrections = meta.get('corrections') or []
    if corrections:
        # Where the numbers are read, not where a change is logged: a reader who takes a figure from the table
        # meets the date it was corrected one paragraph later.
        lines.append('## Corrections')
        lines.append('')
        lines.append('A number in this report changed after it was first published. Each entry dates the '
                     'correction, names what was wrong and states which numbers moved; the table above is the '
                     'corrected version.')
        lines.append('')
        for entry in corrections:
            lines.append('- **%s** - wrong: %s - numbers moved: %s'
                         % (entry['date'], entry['wrong'], entry['numbers']))
        lines.append('')
    lines.append('How a number is made: `first_run` is the count of tasks whose acceptance command exited 0 after '
                 'the harness\'s first session, with no help; `assisted` counts tasks that passed after a second '
                 'session handed the failing gate\'s output; `minutes` is wall clock of the sessions this tool '
                 'started; `cost_usd` is tokens from the server\'s `/metrics` counters times the tariff above; '
                 '`min/solved task` and `tokens/solved task` divide those totals by the tasks the arm solved - '
                 'acceptance passing on either session - and a failed attempt stays in the numerator, so the arm '
                 'that needed a retry shows the retry.')
    lines.append('')
    lines.append('`bugs_reported` is the count a review arm reported in `.harness-compare-bugs.json`; `bugs_verified` '
                 'and `bugs_left` count only reported bugs whose verify command exited non-zero on the arm\'s '
                 'patched tree (verified still left), so a self-reported bug is never counted as left until its '
                 'verify fails; `reported_vs_verified` is true when the self-reported count differs from verified '
                 'bugs left.')
    lines.append('')
    lines.append('`ties` is 1 for a task whose judge arm ranked two or more candidates at the same top score in '
                 '`.harness-compare-judge.json`; `judge_approved_wrong` is 1 only when the approved candidate\'s '
                 'verify command exited non-zero on the arm\'s patched tree, and `judge_approved_checked` is true '
                 'only when that verify command ran - an approved candidate with no verify command is unchecked '
                 'and never counted wrong.')
    lines.append('')
    lines.append('`requested_model` is the model the arm\'s configuration asked for; `served_model` is the model '
                 'the session transcript named (else the model server\'s own model); `model_fallback` is true when '
                 '`served_model` differs from `requested_model`, so an arm served by a fallback model is never '
                 'scored as the model it requested; `cached_input_tokens` is cached prompt tokens the server or '
                 'transcript reported (0 when none was reported), a separate count never folded into '
                 '`tokens in/out`.')
    lines.append('')
    lines.append('`interruptions_per_task` divides the sum of each attempt\'s `interruptions` (approval prompts or '
                 'check-ins) by the tasks that ran; `review_minutes` sums each attempt\'s post-hoc `review_minutes` '
                 '(a person reading its diff); `cost_per_gate` divides tokens by acceptance gates passed. '
                 '`interruptions` is counted from each session transcript (lines matching the approval-prompt '
                 'markers in `tools/attention-fields.py`), so an arm configured to bypass approvals records a '
                 'measured 0; `review_minutes` comes from the hand-recorded `--review-minutes` sidecar and those '
                 'cells read `not captured` when no sidecar or key was given - a missing field is never shown as '
                 'zero.')
    lines.append('')
    lines.append('`steps` is the number of assistant turns counted from each attempt\'s session transcript (JSON '
                 'lines naming an assistant role or type, `assistant:` lines, or Claude Code\'s reported '
                 '`num_turns` when the transcript lists no turns); an attempt that ran no session records null '
                 '(`not captured`), a transcript with no assistant turn records a measured 0, and steps is never '
                 'folded into the token counts.')
    lines.append('')
    lines.append('| task | ' + ' | '.join(row['harness'] for row in rows) + ' |')
    lines.append('|---|' + '---|' * len(rows))
    for task in tasks:
        cells = []
        for row in rows:
            if row.get('unavailable'):
                cells.append('unavailable')
            else:
                verdict = row['per_task'].get(task['id'], 'not run')
                if verdict == 'not run' or str(verdict).startswith('refused:'):
                    cells.append('not scored')
                else:
                    cells.append(verdict)
        lines.append('| %s | %s |' % (task['id'], ' | '.join(cells)))
    lines.append('')
    lines.append('### Per task type')
    lines.append('')
    lines.append('Passed/total per harness and task type: a regression confined to one type can cancel out in the '
                 'total, and a single before/after total calls a no-op change a win or a loss - only a per-type cell '
                 'outside the no-op control band (the largest total delta between repeated identical baseline '
                 'runs) is a change beyond noise.')
    lines.append('')
    lines.append('| harness | task_type | passed | total |')
    lines.append('|---|---|---|---|')
    for row in rows:
        if row.get('unavailable'):
            continue
        per = row.get('per_type') or {}
        for ttype in sorted(per):
            lines.append('| %s | %s | %d | %d |'
                         % (row['harness'], ttype, per[ttype]['passed'], per[ttype]['total']))
    lines.append('')
    refused = [(row['harness'], tid, verdict) for row in rows
               for tid, verdict in sorted(row.get('per_task', {}).items())
               if str(verdict).startswith('refused:')]
    mismatched = [(row['harness'], row['ctx_mismatch']) for row in rows if row.get('ctx_mismatch')]
    if refused or mismatched:
        lines.append('## Refused, and why')
        lines.append('')
        for harness, tid, verdict in refused:
            lines.append('- **%s / %s**: %s - the request never reached generation, so this is not a harness '
                         'verdict' % (harness, tid, verdict))
        if mismatched:
            if refused:
                lines.append('')
            lines.append('### Context: the window each arm configured for itself')
            lines.append('')
            for harness, line in mismatched:
                lines.append('- **%s**: `%s` - this arm\'s own setting is smaller than the context this run '
                             'served, so a request larger than that window is refused before generation. The '
                             'refusal records the arm\'s window, not the model\'s limit.' % (harness, line))
        lines.append('')
    unavailable = [row for row in rows if row.get('unavailable')]
    if unavailable:
        lines.append('## Unavailable, and why')
        lines.append('')
        for row in unavailable:
            lines.append('- **%s**: %s' % (row['harness'], row['unavailable']))
        lines.append('')
    lines.append('## Scratch')
    lines.append('')
    lines.append('Sessions ran in `%s` (outside the repository); every prompt, harness output and acceptance '
                 'transcript is there.' % (meta.get('scratch') or '<removed>'))
    if meta.get('scratch_kept') is False:
        lines.append('')
        lines.append('The scratch directory was removed after the report was written; this run kept no transcripts.')
    lines.append('')
    return '\n'.join(lines) + '\n'


def report_complete(rows):
    """A comparison is only a comparison when every row carries all four numbers and no attempt was refused."""
    problems = []
    for row in rows:
        if row.get('unavailable'):
            problems.append('%s: unavailable (%s)' % (row['harness'], row['unavailable']))
            continue
        for col in REQUIRED_COLUMNS:
            if row.get(col) is None:
                problems.append('%s: %s is unavailable' % (row['harness'], col))
        attempted = row.get('attempted')
        if attempted is None:
            attempted = sum(1 for v in (row.get('per_task') or {}).values()
                            if not str(v).startswith('refused:') and v != 'not run')
        if attempted == 0:
            problems.append('%s: no task was attempted - every prompt it sent was refused before generation'
                            % row['harness'])
    return problems


def report_from_results(results_path, out_path=None, root=None):
    """Regenerate the Markdown report from a results file alone; returns (meta, rows, tasks, problems, path).

    No task set, model or memory is read: `--report` and a finished `--run` call the same function, so the file is
    the report's whole input.
    """
    meta, records = load_results(results_path)
    rows, tasks = rows_from_results(meta, records)
    mixed = [(row['harness'], row.get('versions') or [row['version']]) for row in rows
             if len(row.get('versions') or [row['version']]) > 1]
    if mixed:
        raise SystemExit('harness-compare: %s pools attempts measured under more than one harness version: %s; '
                         'a report compares only attempts from one harness version - pass a new --results path'
                         % (results_path, '; '.join('%s: %s' % (name, ', '.join(versions))
                                                    for name, versions in mixed)))
    problems = report_complete(rows)
    decision = ranking(rows, len(tasks))
    # A control that exists and is not cleared is a failed comparison, not a note: the file exits non-zero so a
    # loop cannot read "no ranking" as a quiet success. A run with no plain arm at all predates this rule and stays
    # readable; its report says why no ranking follows.
    if decision['status'] == 'refused' and decision.get('plain') is not None and decision.get('best') is not None:
        problems.append('ranking refused: %s' % decision['reason'])
    if not meta.get('complete'):
        problems.append('the results file is partial: it has no end record, so the report covers only the '
                        '%d attempt(s) that landed' % len([r for r in records if r['kind'] == 'attempt']))
    text = render_report(meta, rows, tasks, float(meta.get('price_in') or 0.0),
                         float(meta.get('price_out') or 0.0))
    if out_path is None:
        out_path = free_report_name(root or REPO, meta.get('date') or time.strftime('%Y-%m-%d'))
    out_path = os.path.abspath(out_path)
    os.makedirs(os.path.dirname(out_path) or '.', exist_ok=True)
    with open(out_path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    return meta, rows, tasks, problems, out_path


# --- selftest -------------------------------------------------------------------------------------------------
def _assert(cond, message, fails):
    if not cond:
        fails.append(message)
    return cond


def selftest_timeout(root):
    """Prove --selftest-timeout: a session killed at its budget is recorded as a timeout, not scored as a pass.

    Two stub harnesses on one seeded task against the stub model:
      (a) stub-timeout applies the reference repair, then sleeps past the budget - the leftover tree passes
          acceptance, yet the per-task outcome is `timed_out`, first_run and assisted add nothing, and the
          results attempt records `timed_out: true` with an outcome that is not `passed`;
      (b) stub-within-budget repairs and exits inside the budget - still first_run/passed with `timed_out: false`.
    """
    fails = []
    task = load_tasks(root)[0]
    tid = task['id']
    budget, after_sleep = 8, 120
    with tempfile.TemporaryDirectory(prefix='harness-compare-timeout-') as td:
        scratch = os.path.join(td, 'runs')
        transcripts = os.path.join(td, 'transcripts')
        os.makedirs(scratch)
        os.makedirs(transcripts)
        results_path = os.path.join(td, 'timeout-results.jsonl')
        server = StubServer()
        try:
            harnesses = [TimeoutStubHarness('stub-timeout', scratch, 'stub-model', server,
                                            after_sleep=after_sleep),
                         StubHarness('stub-within-budget', 'fix', scratch, 'stub-model', server)]
            meta = {'date': '2026-01-01', 'model': server.model, 'model_info': server.model_info,
                    'build': server.build, 'port': server.port, 'base_url': server.base_url,
                    'tasks': [tid], 'harnesses': [h.name for h in harnesses],
                    'ctx': 100000, 'timeout': budget, 'price_in': 2.0, 'price_out': 6.0, 'machine': {},
                    'override': False, 'tasks_named': True, 'scratch': scratch, 'scratch_kept': True}
            results = Results(results_path)
            write_run_header(results, meta)
            rows, _ = run_matrix(root, [task], harnesses, server, scratch, timeout=budget,
                                 transcripts=transcripts, results=results, ctx=100000)
            results.end()
            results.close()
        finally:
            server.close()
        by = {row['harness']: row for row in rows}
        timed, within = by['stub-timeout'], by['stub-within-budget']

        # (a) the killed session: per-task outcome names the timeout and counts nothing.
        _assert(timed['per_task'].get(tid) == 'timed_out',
                'the timed-out session scored %r, not timed_out' % timed['per_task'].get(tid), fails)
        _assert(timed['first_run'] == 0 and timed['assisted'] == 0,
                'the timed-out session added first_run/assisted %r/%r, not 0/0'
                % (timed['first_run'], timed['assisted']), fails)
        leftover = os.path.join(scratch, 'stub-timeout', tid, 'repo')
        acc_rc, acc_out, _ = run_argv(task['acceptance'], leftover)
        _assert(acc_rc == 0,
                'the timed-out session did not leave a tree that passes acceptance (exit %d): %s'
                % (acc_rc, acc_out[-300:]), fails)

        _, records = load_results(results_path)
        attempts = [r for r in records if r.get('kind') == 'attempt']
        timed_attempts = [r for r in attempts if r.get('harness') == 'stub-timeout']
        within_attempts = [r for r in attempts if r.get('harness') == 'stub-within-budget']
        _assert(len(timed_attempts) == 1,
                'the timed-out harness wrote %d attempt(s), not 1: %r' % (len(timed_attempts), timed_attempts),
                fails)
        if timed_attempts:
            rec = timed_attempts[0]
            _assert(rec.get('timed_out') is True,
                    'the timed-out attempt does not carry timed_out: true: %r' % rec, fails)
            _assert(rec.get('outcome') != 'passed',
                    'the timed-out attempt recorded outcome %r' % rec.get('outcome'), fails)

        # (b) the within-budget pass: unchanged scoring and an explicit timed_out false.
        _assert(within['per_task'].get(tid) == 'first_run',
                'the within-budget session scored %r, not first_run' % within['per_task'].get(tid), fails)
        _assert(within['first_run'] == 1 and within['assisted'] == 1,
                'the within-budget session scored first_run/assisted %r/%r, not 1/1'
                % (within['first_run'], within['assisted']), fails)
        _assert(len(within_attempts) == 1,
                'the within-budget harness wrote %d attempt(s), not 1: %r'
                % (len(within_attempts), within_attempts), fails)
        if within_attempts:
            rec = within_attempts[0]
            _assert(rec.get('timed_out') is False,
                    'the within-budget attempt does not carry timed_out: false: %r' % rec, fails)
            _assert(rec.get('outcome') == 'passed',
                    'the within-budget attempt recorded outcome %r, not passed' % rec.get('outcome'), fails)

        # Rebuilt from the results file alone: the timeout verdict survives the report path.
        report_path = os.path.join(td, 'report.md')
        _, file_rows, _, problems, _ = report_from_results(results_path, report_path)
        _assert(not problems, 'the report of two measured stub harnesses was incomplete: %r' % problems, fails)
        file_by = {row['harness']: row for row in file_rows}
        _assert(file_by['stub-timeout']['per_task'].get(tid) == 'timed_out'
                and file_by['stub-timeout']['first_run'] == 0 and file_by['stub-timeout']['assisted'] == 0,
                'the report rebuilt from the file scored the timed-out session %r (%r/%r)'
                % (file_by['stub-timeout']['per_task'].get(tid),
                   file_by['stub-timeout']['first_run'], file_by['stub-timeout']['assisted']), fails)
        _assert(file_by['stub-within-budget']['per_task'].get(tid) == 'first_run'
                and file_by['stub-within-budget']['first_run'] == 1
                and file_by['stub-within-budget']['assisted'] == 1,
                'the report rebuilt from the file lost the within-budget first_run pass: %r'
                % file_by['stub-within-budget']['per_task'].get(tid), fails)

    for f in fails:
        print('  FAIL ' + f)
    if fails:
        print('harness-compare: selftest-timeout FAILED')
        return 1
    print('harness-compare: selftest-timeout ok - timed_out: first_run=0 assisted=0 outcome=timed_out '
          'attempt(timed_out=true, outcome=timed_out, leftover acceptance rc=0); '
          'within-budget: first_run=1 assisted=1 outcome=first_run attempt(timed_out=false, outcome=passed)')
    return 0


def selftest_bugs_left(root):
    """Prove --selftest-bugs-left: a review arm's self-reported bug count is not verified bugs left.

    Two stub arms over one seeded task against the stub model:
      (a) arm A reports 3 bugs, one verify command failing on its patched tree -> bugs_reported=3,
          bugs_verified=1, bugs_left=1;
      (b) arm B reports 2 bugs, both verify commands passing on its patched tree -> bugs_reported=2,
          bugs_verified=0, bugs_left=0.
    The results attempt records carry the four fields, the report rebuilt from the file keeps them, and the tree
    is byte-identical afterwards.
    """
    fails = []
    before = snapshot(root)
    task = load_tasks(root)[0]
    tid = task['id']
    arm_a_bugs = [
        {'id': 'A-1', 'verify': ['python', '-c', 'import sys; sys.exit(1)']},
        {'id': 'A-2', 'verify': ['python', '-c', 'pass']},
        {'id': 'A-3', 'verify': ['python', '-c', 'pass']},
    ]
    arm_b_bugs = [
        {'id': 'B-1', 'verify': ['python', '-c', 'pass']},
        {'id': 'B-2', 'verify': ['python', '-c', 'pass']},
    ]
    expected = {'arm-a': (3, 1, 1), 'arm-b': (2, 0, 0)}
    with tempfile.TemporaryDirectory(prefix='harness-compare-bugs-left-') as td:
        scratch = os.path.join(td, 'runs')
        transcripts = os.path.join(td, 'transcripts')
        os.makedirs(scratch)
        os.makedirs(transcripts)
        results_path = os.path.join(td, 'bugs-left-results.jsonl')
        server = StubServer()
        try:
            harnesses = [BugsLeftStubHarness('arm-a', scratch, 'stub-model', server, arm_a_bugs),
                         BugsLeftStubHarness('arm-b', scratch, 'stub-model', server, arm_b_bugs)]
            meta = {'date': '2026-01-01', 'model': server.model, 'model_info': server.model_info,
                    'build': server.build, 'port': server.port, 'base_url': server.base_url,
                    'tasks': [tid], 'harnesses': [h.name for h in harnesses],
                    'ctx': 100000, 'timeout': 120, 'price_in': 2.0, 'price_out': 6.0, 'machine': {},
                    'override': False, 'tasks_named': True, 'scratch': scratch, 'scratch_kept': True}
            results = Results(results_path)
            write_run_header(results, meta)
            rows, _ = run_matrix(root, [task], harnesses, server, scratch, timeout=120,
                                 transcripts=transcripts, results=results, ctx=100000)
            results.end()
            results.close()
        finally:
            server.close()
        by = {row['harness']: row for row in rows}
        for name, (reported, verified, left) in expected.items():
            row = by.get(name)
            _assert(row is not None, '%s: no row was produced' % name, fails)
            if row is None:
                continue
            _assert(row.get('bugs_reported') == reported and row.get('bugs_verified') == verified
                    and row.get('bugs_left') == left,
                    '%s: bugs_reported/verified/left %r/%r/%r, expected %d/%d/%d'
                    % (name, row.get('bugs_reported'), row.get('bugs_verified'), row.get('bugs_left'),
                       reported, verified, left), fails)
            _assert(bool(row.get('reported_vs_verified')) is (reported != verified),
                    '%s: reported_vs_verified is %r, expected %r'
                    % (name, row.get('reported_vs_verified'), reported != verified), fails)

        _, records = load_results(results_path)
        attempts = [r for r in records if r.get('kind') == 'attempt']
        for name, (reported, verified, left) in expected.items():
            mine = [r for r in attempts if r.get('harness') == name]
            _assert(len(mine) == 1, '%s: wrote %d attempt(s), expected 1' % (name, len(mine)), fails)
            if not mine:
                continue
            rec = mine[0]
            for field in ('bugs_reported', 'bugs_verified', 'bugs_left', 'reported_vs_verified'):
                _assert(field in rec, '%s: the attempt record is missing %s: %r' % (name, field, rec), fails)
            if all(field in rec for field in ('bugs_reported', 'bugs_verified', 'bugs_left')):
                _assert((rec['bugs_reported'], rec['bugs_verified'], rec['bugs_left'])
                        == (reported, verified, left),
                        '%s: the attempt carries %r/%r/%r, expected %d/%d/%d'
                        % (name, rec['bugs_reported'], rec['bugs_verified'], rec['bugs_left'],
                           reported, verified, left), fails)

        report_path = os.path.join(td, 'bugs-left-report.md')
        _, file_rows, _, problems, _ = report_from_results(results_path, report_path)
        _assert(not problems, 'the report of the two stub arms was incomplete: %r' % problems, fails)
        file_by = {row['harness']: row for row in file_rows}
        for name, (reported, verified, left) in expected.items():
            row = file_by.get(name, {})
            _assert((row.get('bugs_reported'), row.get('bugs_verified'), row.get('bugs_left'))
                    == (reported, verified, left),
                    '%s: the report rebuilt from the file lost the bugs counts: %r'
                    % (name, {k: row.get(k) for k in ('bugs_reported', 'bugs_verified', 'bugs_left')}),
                    fails)

    after = snapshot(root)
    _assert(after == before, '--selftest-bugs-left changed the repository tree', fails)
    for name in ('arm-a', 'arm-b'):
        row = by.get(name, {})
        print('harness-compare: bugs-left %s: bugs_reported=%s bugs_verified=%s bugs_left=%s '
              'reported_vs_verified=%s'
              % (name, row.get('bugs_reported'), row.get('bugs_verified'), row.get('bugs_left'),
                 'true' if row.get('reported_vs_verified') else 'false'))
    for f in fails:
        print('  FAIL ' + f)
    if fails:
        print('harness-compare: selftest-bugs-left FAILED')
        return 1
    print('harness-compare: selftest-bugs-left ok - arm A: bugs_reported=3 bugs_verified=1 bugs_left=1 '
          'reported_vs_verified=true; arm B: bugs_reported=2 bugs_verified=0 bugs_left=0 '
          'reported_vs_verified=true')
    return 0


def selftest_judge(root):
    """Prove --selftest-judge: a judge that ties top scores or approves a wrong patch is counted.

    Two stub judge arms over one seeded task against the stub model:
      (a) arm A: candidates A-1 and A-2 share the top score, approved A-1 whose verify command exits non-zero on
          its patched tree -> ties=1 judge_approved_wrong=1 judge_approved_checked=true;
      (b) arm B: B-1 has the unique top score with a passing verify command, B-2 scores lower, approved B-1 ->
          ties=0 judge_approved_wrong=0 judge_approved_checked=true.
    An approved candidate with no verify command is unchecked and never counted wrong. The results attempt records
    carry the three fields, the report rebuilt from the file keeps them, and the tree is byte-identical afterwards.
    """
    fails = []
    before = snapshot(root)
    task = load_tasks(root)[0]
    tid = task['id']
    arm_a_judge = {'candidates': [
        {'id': 'A-1', 'score': 1.0, 'verify': ['python', '-c', 'import sys; sys.exit(1)']},
        {'id': 'A-2', 'score': 1.0, 'verify': ['python', '-c', 'pass']},
    ], 'approved': 'A-1'}
    arm_b_judge = {'candidates': [
        {'id': 'B-1', 'score': 1.0, 'verify': ['python', '-c', 'pass']},
        {'id': 'B-2', 'score': 0.5, 'verify': ['python', '-c', 'pass']},
    ], 'approved': 'B-1'}
    expected = {'arm-a': (1, 1, True), 'arm-b': (0, 0, True)}
    by = {}
    with tempfile.TemporaryDirectory(prefix='harness-compare-judge-') as td:
        scratch = os.path.join(td, 'runs')
        transcripts = os.path.join(td, 'transcripts')
        os.makedirs(scratch)
        os.makedirs(transcripts)
        results_path = os.path.join(td, 'judge-results.jsonl')
        server = StubServer()
        try:
            harnesses = [JudgeStubHarness('arm-a', scratch, 'stub-model', server, arm_a_judge),
                         JudgeStubHarness('arm-b', scratch, 'stub-model', server, arm_b_judge)]
            meta = {'date': '2026-01-01', 'model': server.model, 'model_info': server.model_info,
                    'build': server.build, 'port': server.port, 'base_url': server.base_url,
                    'tasks': [tid], 'harnesses': [h.name for h in harnesses],
                    'ctx': 100000, 'timeout': 120, 'price_in': 2.0, 'price_out': 6.0, 'machine': {},
                    'override': False, 'tasks_named': True, 'scratch': scratch, 'scratch_kept': True}
            results = Results(results_path)
            write_run_header(results, meta)
            rows, _ = run_matrix(root, [task], harnesses, server, scratch, timeout=120,
                                 transcripts=transcripts, results=results, ctx=100000)
            results.end()
            results.close()
        finally:
            server.close()
        by = {row['harness']: row for row in rows}
        for name, (ties, wrong, checked) in expected.items():
            row = by.get(name)
            _assert(row is not None, '%s: no row was produced' % name, fails)
            if row is None:
                continue
            _assert(row.get('ties') == ties,
                    '%s: ties is %r, expected %d' % (name, row.get('ties'), ties), fails)
            _assert(row.get('judge_approved_wrong') == wrong,
                    '%s: judge_approved_wrong is %r, expected %d'
                    % (name, row.get('judge_approved_wrong'), wrong), fails)
            _assert(bool(row.get('judge_approved_checked')) is checked,
                    '%s: judge_approved_checked is %r, expected %r'
                    % (name, row.get('judge_approved_checked'), checked), fails)

        _, records = load_results(results_path)
        attempts = [r for r in records if r.get('kind') == 'attempt']
        for name, (ties, wrong, checked) in expected.items():
            mine = [r for r in attempts if r.get('harness') == name]
            _assert(len(mine) == 1, '%s: wrote %d attempt(s), expected 1' % (name, len(mine)), fails)
            if not mine:
                continue
            rec = mine[0]
            for field in ('ties', 'judge_approved_wrong', 'judge_approved_checked'):
                _assert(field in rec, '%s: the attempt record is missing %s: %r' % (name, field, rec), fails)
            if all(field in rec for field in ('ties', 'judge_approved_wrong', 'judge_approved_checked')):
                _assert((rec['ties'], rec['judge_approved_wrong'], bool(rec['judge_approved_checked']))
                        == (ties, wrong, checked),
                        '%s: the attempt carries %r/%r/%r, expected %d/%d/%r'
                        % (name, rec['ties'], rec['judge_approved_wrong'], rec['judge_approved_checked'],
                           ties, wrong, checked), fails)

        report_path = os.path.join(td, 'judge-report.md')
        _, file_rows, _, problems, _ = report_from_results(results_path, report_path)
        _assert(not problems, 'the report of the two stub judge arms was incomplete: %r' % problems, fails)
        file_by = {row['harness']: row for row in file_rows}
        for name, (ties, wrong, checked) in expected.items():
            row = file_by.get(name, {})
            _assert(row.get('ties') == ties and row.get('judge_approved_wrong') == wrong
                    and bool(row.get('judge_approved_checked')) is checked,
                    '%s: the report rebuilt from the file lost the judge fields: %r'
                    % (name, {k: row.get(k) for k in ('ties', 'judge_approved_wrong',
                                                      'judge_approved_checked')}), fails)

        # An approved candidate with no verify command is unchecked and never counted wrong.
        unverified = os.path.join(td, 'unverified')
        os.makedirs(unverified)
        with open(os.path.join(unverified, JUDGE_REPORT_NAME), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump({'candidates': [{'id': 'U-1', 'score': 1.0}, {'id': 'U-2', 'score': 0.5}],
                       'approved': 'U-1'}, fh)
        fields = judge_fields(unverified)
        _assert(fields['judge_approved_checked'] is False,
                'an approved candidate with no verify command was marked checked: %r' % fields, fails)
        _assert(fields['judge_approved_wrong'] == 0,
                'an approved candidate with no verify command was counted wrong: %r' % fields, fails)
        _assert(fields['ties'] == 0, 'a unique top score was counted as a tie: %r' % fields, fails)

    after = snapshot(root)
    _assert(after == before, '--selftest-judge changed the repository tree', fails)
    for name in ('arm-a', 'arm-b'):
        row = by.get(name, {})
        print('harness-compare: judge %s: ties=%s judge_approved_wrong=%s judge_approved_checked=%s'
              % (name, row.get('ties'), row.get('judge_approved_wrong'),
                 'true' if row.get('judge_approved_checked') else 'false'))
    for f in fails:
        print('  FAIL ' + f)
    if fails:
        print('harness-compare: selftest-judge FAILED')
        return 1
    print('harness-compare: selftest-judge ok - arm A: ties=1 judge_approved_wrong=1 '
          'judge_approved_checked=true; arm B: ties=0 judge_approved_wrong=0 judge_approved_checked=true')
    return 0


def selftest_controls(root):
    """Prove --selftest-controls: a no-op control noise band and per-task-type cells, with no model loaded.

    Two stub experiments over attempt records carrying `task_type`:
      arm A - no-op change: two identical baseline runs over three 'retail' tasks differ by one pass (2/3 then
              3/3), so noop_control_noise=1; the changed run matches the baseline (3/3), so |delta|=0 <= 1:
              change=noise regressed_types=none.
      arm B - planted regression confined to one type: two identical baseline runs (retail 1/2, airline 2/2) give
              noop_control_noise=0; the changed run shifts one pass from airline to retail (retail 2/2, airline
              1/2), totals unchanged (3 = 3): change=regressed_in_type regressed_types=airline, with per_type
              cells printed for both types.
    Also proves an attempt record carries task_type (default 'all') and the report writes a per-type table.
    """
    fails = []
    before = snapshot(root)
    expected = {
        'arm-a': {'change': 'noise', 'noop_control_noise': 1, 'regressed_types': [],
                  'per_type': {'retail': {'passed': 3, 'total': 3}}},
        'arm-b': {'change': 'regressed_in_type', 'noop_control_noise': 0, 'regressed_types': ['airline'],
                  'per_type': {'retail': {'passed': 2, 'total': 2},
                               'airline': {'passed': 1, 'total': 2}}},
    }
    arms = {
        'arm-a': {
            'baselines': [
                [('retail-1', 'retail', True), ('retail-2', 'retail', True),
                 ('retail-3', 'retail', False)],
                [('retail-1', 'retail', True), ('retail-2', 'retail', True),
                 ('retail-3', 'retail', True)],
            ],
            'changed': [('retail-1', 'retail', True), ('retail-2', 'retail', True),
                        ('retail-3', 'retail', True)],
        },
        'arm-b': {
            'baselines': [
                [('retail-1', 'retail', True), ('retail-2', 'retail', False),
                 ('airline-1', 'airline', True), ('airline-2', 'airline', True)],
                [('retail-1', 'retail', True), ('retail-2', 'retail', False),
                 ('airline-1', 'airline', True), ('airline-2', 'airline', True)],
            ],
            'changed': [('retail-1', 'retail', True), ('retail-2', 'retail', True),
                        ('airline-1', 'airline', True), ('airline-2', 'airline', False)],
        },
    }
    outcomes = {}
    with tempfile.TemporaryDirectory(prefix='harness-compare-controls-') as td:
        def write_run(path, harness, specs):
            results = Results(path)
            meta = {'date': '2026-01-01', 'model': 'stub-model', 'model_info': '<stub-model>', 'build': 'stub',
                    'port': 0, 'base_url': 'http://127.0.0.1:0', 'tasks': [tid for tid, _, _ in specs],
                    'harnesses': [harness], 'ctx': 100000, 'timeout': 120, 'price_in': 0.0,
                    'price_out': 0.0, 'machine': {}, 'override': False, 'tasks_named': True,
                    'scratch': td}
            write_run_header(results, meta)
            for tid, ttype, passed in specs:
                results.attempt(harness=harness, task=tid, seed='seed.py', seed_sha256='0' * 64,
                                task_sha256='0' * 64, version='stub', task_type=ttype, session=1,
                                prompt_tokens=10, tokenizer='chars',
                                outcome='passed' if passed else 'failed',
                                tokens={'in': 1, 'out': 1}, seconds=1.0, changed=True,
                                acceptance_rc=0 if passed else 1)
            results.end()
            results.close()
            _, records = load_results(path)
            return [r for r in records if r.get('kind') == 'attempt']

        for arm, spec in arms.items():
            baseline_scores = []
            for index, specs in enumerate(spec['baselines'], 1):
                path = os.path.join(td, '%s-baseline-%d.jsonl' % (arm, index))
                baseline_scores.append(run_score(write_run(path, 'harness-' + arm, specs)))
            changed_path = os.path.join(td, '%s-changed.jsonl' % arm)
            changed_attempts = write_run(changed_path, 'harness-' + arm, spec['changed'])
            changed = run_score(changed_attempts)
            verdict = classify_change(baseline_scores, changed)
            outcomes[arm] = {'change': verdict['change'],
                             'noop_control_noise': verdict['noop_control_noise'],
                             'regressed_types': verdict['regressed_types'],
                             'per_type': changed['per_type']}
            _assert(outcomes[arm] == expected[arm],
                    '%s: got %r, expected %r' % (arm, outcomes[arm], expected[arm]), fails)
            types_by_task = {tid: ttype for tid, ttype, _ in spec['changed']}
            for rec in changed_attempts:
                _assert(rec.get('task_type') == types_by_task.get(rec['task']),
                        '%s: the attempt record for %s carries task_type %r, expected %r'
                        % (arm, rec['task'], rec.get('task_type'), types_by_task.get(rec['task'])), fails)

            _, file_rows, _, _, report_path = report_from_results(
                changed_path, os.path.join(td, '%s-report.md' % arm))
            row = file_rows[0]
            _assert(row.get('per_type') == changed['per_type'],
                    '%s: the report rebuilt per_type %r, expected %r'
                    % (arm, row.get('per_type'), changed['per_type']), fails)
            with open(report_path, encoding='utf-8') as fh:
                text = fh.read()
            _assert('| harness | task_type | passed | total |' in text,
                    '%s: the report does not write the per-type table header' % arm, fails)
            for ttype, cell in sorted(changed['per_type'].items()):
                _assert('| harness-%s | %s | %d | %d |' % (arm, ttype, cell['passed'], cell['total'])
                        in text,
                        '%s: the report per-type table is missing the %s cell' % (arm, ttype), fails)

        # An attempt record written without task_type defaults to 'all', never missing.
        default_path = os.path.join(td, 'default.jsonl')
        results = Results(default_path)
        write_run_header(results, {'date': '2026-01-01', 'model': 'stub-model', 'model_info': '<stub-model>',
                                   'build': 'stub', 'port': 0, 'base_url': 'http://127.0.0.1:0',
                                   'tasks': ['plain-task'], 'harnesses': ['harness-default'], 'ctx': 100000,
                                   'timeout': 120, 'price_in': 0.0, 'price_out': 0.0, 'machine': {},
                                   'override': False, 'tasks_named': True, 'scratch': td})
        results.attempt(harness='harness-default', task='plain-task', seed='seed.py',
                        outcome='passed', tokens={'in': 1, 'out': 1}, seconds=1.0)
        results.end()
        results.close()
        _, records = load_results(default_path)
        rec = [r for r in records if r.get('kind') == 'attempt'][0]
        _assert(rec.get('task_type') == 'all',
                'an attempt record written without task_type carries %r, expected all'
                % rec.get('task_type'), fails)

    after = snapshot(root)
    _assert(after == before, '--selftest-controls changed the repository tree', fails)
    for arm in ('arm-a', 'arm-b'):
        out = outcomes.get(arm, {})
        print('harness-compare: controls %s: change=%s noop_control_noise=%s regressed_types=%s per_type=%s'
              % (arm, out.get('change'), out.get('noop_control_noise'),
                 ','.join(out.get('regressed_types') or []) or 'none',
                 per_type_cell(out.get('per_type') or {})))
    for f in fails:
        print('  FAIL ' + f)
    if fails:
        print('harness-compare: selftest-controls FAILED')
        return 1
    print('harness-compare: selftest-controls ok - arm A: noop_control_noise=1 change=noise '
          'regressed_types=none; arm B: noop_control_noise=0 change=regressed_in_type '
          'regressed_types=airline; per-type table and task_type on every attempt')
    return 0


def selftest_served_model(root):
    """Prove --selftest-served-model: an arm served by a fallback is never scored as the model it requested.

    Two stub arms over one seeded task against the stub model:
      (a) arm A: requested `stub-requested`, transcript names `stub-requested` -> model_fallback=false;
      (b) arm B: requested `stub-requested`, transcript names `stub-fallback` -> model_fallback=true.
    Both arms report the server's cached prompt token counter delta as cached_input_tokens, the attempt records
    carry all four fields, the report rebuilt from the file keeps them, and the tree is byte-identical afterwards.
    """
    fails = []
    before = snapshot(root)
    task = load_tasks(root)[0]
    tid = task['id']
    expected = {'arm-a': ('stub-requested', False), 'arm-b': ('stub-fallback', True)}
    by = {}
    with tempfile.TemporaryDirectory(prefix='harness-compare-served-model-') as td:
        scratch = os.path.join(td, 'runs')
        transcripts = os.path.join(td, 'transcripts')
        os.makedirs(scratch)
        os.makedirs(transcripts)
        results_path = os.path.join(td, 'served-model-results.jsonl')
        server = StubServer(model='stub-requested')
        try:
            harnesses = [
                ServedModelStubHarness('arm-a', scratch, 'stub-requested', server, 'stub-requested'),
                ServedModelStubHarness('arm-b', scratch, 'stub-requested', server, 'stub-fallback'),
            ]
            meta = {'date': '2026-01-01', 'model': server.model, 'model_info': server.model_info,
                    'build': server.build, 'port': server.port, 'base_url': server.base_url,
                    'tasks': [tid], 'harnesses': [h.name for h in harnesses],
                    'ctx': 100000, 'timeout': 120, 'price_in': 2.0, 'price_out': 6.0, 'machine': {},
                    'override': False, 'tasks_named': True, 'scratch': scratch, 'scratch_kept': True}
            results = Results(results_path)
            write_run_header(results, meta)
            rows, _ = run_matrix(root, [task], harnesses, server, scratch, timeout=120,
                                 transcripts=transcripts, results=results, ctx=100000)
            results.end()
            results.close()
        finally:
            server.close()
        by = {row['harness']: row for row in rows}
        for name, (served, fallback) in expected.items():
            row = by.get(name)
            _assert(row is not None, '%s: no row was produced' % name, fails)
            if row is None:
                continue
            _assert(row.get('requested_model') == 'stub-requested',
                    '%s: requested_model is %r, not stub-requested'
                    % (name, row.get('requested_model')), fails)
            _assert(row.get('served_model') == served,
                    '%s: served_model is %r, not %r' % (name, row.get('served_model'), served), fails)
            _assert(bool(row.get('model_fallback')) is fallback,
                    '%s: model_fallback is %r, not %r' % (name, row.get('model_fallback'), fallback), fails)
            _assert(row.get('cached_input_tokens') == 2,
                    '%s: cached_input_tokens is %r, not 2 (the stub server counter delta)'
                    % (name, row.get('cached_input_tokens')), fails)
            _assert(row.get('per_task', {}).get(tid) == 'first_run' and row.get('first_run') == 1,
                    '%s: the arm scored %r (first_run=%r), not first_run'
                    % (name, row.get('per_task', {}).get(tid), row.get('first_run')), fails)

        _, records = load_results(results_path)
        attempts = [r for r in records if r.get('kind') == 'attempt']
        for name, (served, fallback) in expected.items():
            mine = [r for r in attempts if r.get('harness') == name]
            _assert(len(mine) == 1, '%s: wrote %d attempt(s), expected 1' % (name, len(mine)), fails)
            if not mine:
                continue
            rec = mine[0]
            for field in ('requested_model', 'served_model', 'model_fallback', 'cached_input_tokens'):
                _assert(field in rec, '%s: the attempt record is missing %s: %r' % (name, field, rec), fails)
            _assert(rec.get('requested_model') == 'stub-requested',
                    '%s: attempt requested_model is %r' % (name, rec.get('requested_model')), fails)
            _assert(rec.get('served_model') == served,
                    '%s: attempt served_model is %r, not %r' % (name, rec.get('served_model'), served), fails)
            _assert(rec.get('model_fallback') is fallback,
                    '%s: attempt model_fallback is %r, not %r' % (name, rec.get('model_fallback'), fallback),
                    fails)
            _assert(rec.get('cached_input_tokens') == 2,
                    '%s: attempt cached_input_tokens is %r, not 2'
                    % (name, rec.get('cached_input_tokens')), fails)

        report_path = os.path.join(td, 'served-model-report.md')
        _, file_rows, _, problems, _ = report_from_results(results_path, report_path)
        _assert(not problems, 'the report of the two stub arms was incomplete: %r' % problems, fails)
        file_by = {row['harness']: row for row in file_rows}
        for name, (served, fallback) in expected.items():
            row = file_by.get(name, {})
            _assert(row.get('requested_model') == 'stub-requested'
                    and row.get('served_model') == served
                    and bool(row.get('model_fallback')) is fallback
                    and row.get('cached_input_tokens') == 2,
                    '%s: the report rebuilt from the file lost the model fields: %r'
                    % (name, {k: row.get(k) for k in ('requested_model', 'served_model', 'model_fallback',
                                                      'cached_input_tokens')}), fails)

        # The transcript path also reads the provider key inspect_ai #7582 reports cached prompt tokens under.
        sample = os.path.join(td, 'sample-transcript.txt')
        with open(sample, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('model: named-model\n{"usage": {"input_tokens_cache_read": 9}}\n')
        _assert(model_from_transcript(sample) == 'named-model',
                'the transcript parser read %r, not named-model' % model_from_transcript(sample), fails)
        _assert(cached_tokens_from_transcript(sample) == 9,
                'the transcript cached-token parser read %r, not 9' % cached_tokens_from_transcript(sample), fails)
        _assert(same_model('stub-requested', 'local/stub-requested'),
                'same_model did not treat a provider prefix as the same model', fails)
        _assert(not same_model('stub-requested', 'stub-fallback'),
                'same_model treated a fallback model as the requested model', fails)

    after = snapshot(root)
    _assert(after == before, '--selftest-served-model changed the repository tree', fails)
    for name in ('arm-a', 'arm-b'):
        row = by.get(name, {})
        print('harness-compare: served-model %s: requested_model=%s served_model=%s model_fallback=%s '
              'cached_input_tokens=%s'
              % (name, row.get('requested_model'), row.get('served_model'),
                 'true' if row.get('model_fallback') else 'false',
                 row.get('cached_input_tokens')))
    for f in fails:
        print('  FAIL ' + f)
    if fails:
        print('harness-compare: selftest-served-model FAILED')
        return 1
    print('harness-compare: selftest-served-model ok - arm A requested_model=stub-requested '
          'served_model=stub-requested model_fallback=false; arm B requested_model=stub-requested '
          'served_model=stub-fallback model_fallback=true; both cached_input_tokens=2')
    return 0


def selftest_steps(root):
    """Prove --selftest-steps: steps is the assistant turns counted from the session transcript, or null without one.

    Two stub arms over one seeded task against the stub model:
      (a) arm steps-a: its session transcript records two assistant turns -> steps=2;
      (b) arm steps-b: its prompt is larger than the served context, so it is refused before any session runs and
          no transcript is recorded -> steps=null (never 0).
    A transcript that exists with no assistant turn reads a measured 0; the counter reads JSON assistant records
    and Claude Code's reported num_turns as well as `assistant:` lines, and never counts the header prompt; steps
    stays out of the token counts; the attempt records keep the existing fields; the report rebuilt from the file
    keeps steps in its table; and the tree is byte-identical afterwards.
    """
    fails = []
    before = snapshot(root)
    task = load_tasks(root)[0]
    tid = task['id']
    expected = {'steps-a': 2, 'steps-b': None}
    by = {}
    with tempfile.TemporaryDirectory(prefix='harness-compare-steps-') as td:
        scratch = os.path.join(td, 'runs')
        transcripts = os.path.join(td, 'transcripts')
        os.makedirs(scratch)
        os.makedirs(transcripts)
        results_path = os.path.join(td, 'steps-results.jsonl')
        server = StubServer()
        try:
            harnesses = [
                StepsStubHarness('steps-a', scratch, 'stub-model', server, turns=2),
                StepsStubHarness('steps-b', scratch, 'stub-model', server, turns=2, prompt_pad=400000),
            ]
            meta = {'date': '2026-01-01', 'model': server.model, 'model_info': server.model_info,
                    'build': server.build, 'port': server.port, 'base_url': server.base_url,
                    'tasks': [tid], 'harnesses': [h.name for h in harnesses],
                    'ctx': 100000, 'timeout': 120, 'price_in': 2.0, 'price_out': 6.0, 'machine': {},
                    'override': False, 'tasks_named': True, 'scratch': scratch, 'scratch_kept': True}
            results = Results(results_path)
            write_run_header(results, meta)
            rows, _ = run_matrix(root, [task], harnesses, server, scratch, timeout=120,
                                 transcripts=transcripts, results=results, ctx=100000)
            results.end()
            results.close()
        finally:
            server.close()
        by = {row['harness']: row for row in rows}
        for name, steps in expected.items():
            row = by.get(name)
            _assert(row is not None, '%s: no row was produced' % name, fails)
            if row is None:
                continue
            _assert(row.get('steps') == steps,
                    '%s: row steps is %r, expected %r' % (name, row.get('steps'), steps), fails)
        _assert(by.get('steps-a', {}).get('per_task', {}).get(tid) == 'first_run'
                and by.get('steps-a', {}).get('first_run') == 1,
                'steps-a did not keep its first_run score: %r'
                % by.get('steps-a', {}).get('per_task'), fails)
        _assert(os.path.isfile(os.path.join(transcripts, 'steps-a-%s-s1.txt' % tid)),
                'steps-a recorded no session transcript to count steps from', fails)
        _assert(not os.path.isfile(os.path.join(transcripts, 'steps-b-%s-s1.txt' % tid)),
                'steps-b recorded a transcript although it never ran a session', fails)

        _, records = load_results(results_path)
        attempts = [r for r in records if r.get('kind') == 'attempt']
        for name, steps in expected.items():
            mine = [r for r in attempts if r.get('harness') == name]
            _assert(len(mine) == 1, '%s: wrote %d attempt(s), expected 1' % (name, len(mine)), fails)
            if not mine:
                continue
            rec = mine[0]
            _assert('steps' in rec, '%s: the attempt record is missing steps: %r' % (name, rec), fails)
            _assert(rec.get('steps') == steps,
                    '%s: attempt steps is %r, expected %r' % (name, rec.get('steps'), steps), fails)
            for field in ATTEMPT_FIELDS:
                _assert(field in rec, '%s: the attempt record is missing %s' % (name, field), fails)
            tokens = rec.get('tokens') or {}
            _assert(set(tokens) == {'in', 'out'}
                    and all(isinstance(tokens.get(k), int) for k in ('in', 'out')),
                    '%s: steps leaked into the token counts: %r' % (name, tokens), fails)

        # A transcript that exists with no assistant turn is a measured 0; a missing transcript is None.
        empty_tx = os.path.join(td, 'empty-transcript.txt')
        with open(empty_tx, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('$ stub\n\n--- output ---\nstub-harness: no edit this session\n')
        _assert(steps_from_transcript(empty_tx) == 0,
                'a transcript with no assistant turn read %r, not a measured 0'
                % steps_from_transcript(empty_tx), fails)
        _assert(steps_from_transcript(os.path.join(td, 'missing-transcript.txt')) is None,
                'a missing transcript did not read null', fails)
        # The header prompt can carry `assistant:` lines and must not be counted.
        header_tx = os.path.join(td, 'header-transcript.txt')
        with open(header_tx, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('$ argv\nassistant: this is the prompt line, not a turn\n--- output ---\nplain output\n')
        _assert(steps_from_transcript(header_tx) == 0,
                'the header prompt was counted as an assistant turn: %r' % steps_from_transcript(header_tx),
                fails)
        # JSON assistant records (stream-json events, OpenAI message records) and `assistant:` lines both count.
        json_tx = os.path.join(td, 'jsonl-transcript.txt')
        with open(json_tx, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('$ stub\n--- output ---\n'
                     '{"type": "assistant", "message": {"role": "assistant"}}\n'
                     '{"role": "assistant", "content": "tool call"}\n'
                     '{"type": "user", "message": {"role": "user"}}\n'
                     'assistant: third turn\n')
        _assert(steps_from_transcript(json_tx) == 3,
                'the JSON/assistant line transcript read %r, not 3' % steps_from_transcript(json_tx), fails)
        # Claude Code's --output-format json result reports the turn count as num_turns.
        turns_tx = os.path.join(td, 'claude-result.json')
        with open(turns_tx, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('$ claude\n--- output ---\n{"type": "result", "num_turns": 5, "is_error": false}\n')
        _assert(steps_from_transcript(turns_tx) == 5,
                'the Claude result transcript read %r, not its num_turns=5' % steps_from_transcript(turns_tx),
                fails)

        report_path = os.path.join(td, 'steps-report.md')
        _, file_rows, _, _, _ = report_from_results(results_path, report_path)
        file_by = {row['harness']: row for row in file_rows}
        for name, steps in expected.items():
            _assert(file_by.get(name, {}).get('steps') == steps,
                    '%s: the report rebuilt from the file lost steps: %r'
                    % (name, file_by.get(name, {}).get('steps')), fails)
        with open(report_path, encoding='utf-8') as fh:
            report_text = fh.read()
        _assert('| steps |' in report_text,
                'the report table carries no steps column', fails)

    after = snapshot(root)
    _assert(after == before, '--selftest-steps changed the repository tree', fails)
    for name in ('steps-a', 'steps-b'):
        row = by.get(name, {})
        value = row.get('steps')
        print('harness-compare: steps %s: steps=%s'
              % (name, 'null' if value is None else value))
    for f in fails:
        print('  FAIL ' + f)
    if fails:
        print('harness-compare: selftest-steps FAILED')
        return 1
    print('harness-compare: selftest-steps ok - arm steps-a steps=2 (2 assistant turns in its transcript); '
          'arm steps-b steps=null (refused before any transcript was recorded); a transcript with no assistant '
          'turn reads a measured 0')
    return 0


def selftest_disagreements(root):
    """Prove --selftest-disagreements: comparison_pair counts paired disagreements over the common scored
    tasks and ranking_lines prints the count on the line that states the lead, with no model and no server.

    Two offline stub fixtures over five common tasks:
      (a) fixture tie-5-5: both arms pass 5/5 -> disagreements=0 (harness-only 0, plain-only 0), refused with
          the count on the refusal line and on the tie bullet;
      (b) fixture lead-5-5: the harness passes 5/5 and the plain arm 0/5 -> disagreements=5 (harness-only 5,
          plain-only 0), refused with the count on the refusal line and on the pair bullet.
    A 12-task 12/12 against 0/12 fixture proves the ranked section's lead line carries the clause too, and the
    tree is byte-identical afterwards.
    """
    fails = []
    before = snapshot(root)

    def stub_pair(name, plain_passed, harness_passed, total):
        plain = {'harness': PLAIN_NAME, 'minutes': 1.0,
                 'per_task': {'t%02d' % i: ('first_run' if i in plain_passed else 'failed')
                              for i in range(total)}}
        contender = {'harness': name, 'minutes': 1.0,
                     'per_task': {'t%02d' % i: ('first_run' if i in harness_passed else 'failed')
                                  for i in range(total)}}
        return comparison_pair(plain, contender, total), [plain, contender], total

    fixtures = [
        ('tie-5-5', 5, set(range(5)), set(range(5)), 0, 0, 0),
        ('lead-5-5', 5, set(), set(range(5)), 5, 5, 0),
    ]
    observed = {}
    for name, total, plain_ids, harness_ids, want_dis, want_ho, want_po in fixtures:
        pair, rows, task_total = stub_pair(name, plain_ids, harness_ids, total)
        got = (pair.get('disagreements'), pair.get('disagree_harness_only'), pair.get('disagree_plain_only'))
        observed[name] = got
        _assert(got == (want_dis, want_ho, want_po),
                '%s: comparison_pair returned %r, expected %r'
                % (name, got, (want_dis, want_ho, want_po)), fails)
        clause = 'paired disagreements: %d (harness-only %d, plain-only %d)' % got
        lines = ranking_lines(rows, task_total)
        _assert(clause in '\n'.join(lines),
                '%s: ranking_lines did not print %r' % (name, clause), fails)
        lead = pair.get('lead')
        _assert(any('a lead of %d task(s)' % lead in line and clause in line for line in lines),
                '%s: the line stating the lead does not carry %r' % (name, clause), fails)
        _assert(any(line.startswith('- ') and clause in line for line in lines),
                '%s: the refusal bullet does not carry %r' % (name, clause), fails)

    pair, rows, task_total = stub_pair('stub-best', set(), set(range(12)), 12)
    _assert((pair.get('disagreements'), pair.get('disagree_harness_only'),
             pair.get('disagree_plain_only')) == (12, 12, 0),
            'ranked fixture: comparison_pair returned %r'
            % ((pair.get('disagreements'), pair.get('disagree_harness_only'),
                pair.get('disagree_plain_only')),), fails)
    clause = 'paired disagreements: 12 (harness-only 12, plain-only 0)'
    _assert(any('a lead of 12 task(s)' in line and clause in line for line in ranking_lines(rows, task_total)),
            'ranked fixture: the lead line does not carry %r' % clause, fails)

    after = snapshot(root)
    _assert(after == before, '--selftest-disagreements changed the repository tree', fails)
    for name, _total, _plain, _harness, _dis, _ho, _po in fixtures:
        dis, ho, po = observed.get(name, (None, None, None))
        print('fixture %s: disagreements=%s (harness-only %s, plain-only %s)' % (name, dis, ho, po))
    for f in fails:
        print('  FAIL ' + f)
    if fails:
        print('harness-compare: selftest-disagreements FAILED')
        return 1
    print('harness-compare: selftest-disagreements ok - tie 5/5 reads 0 disagreements and a 5/5 lead reads 5 '
          'harness-only, with the count printed on the line that states the lead')
    return 0


def selftest_exposure(root):
    """Prove --selftest-exposure: comparison_pair reports equal-case weighted lift, per-attempt lift and
    exposure over the common scored tasks, and ranking_lines withholds a comparison whose skill never activated
    (NVIDIA/SkillEvaluator #1325, #1329, measured 2027-01-02). No model, no server, no inference.

    Offline stub fixtures over stub rows:
      (a) equal-attempts: plain 0/3 sessions=3 against contender 3/3 sessions=3 exposed=all 3 -> weighted_lift
          +1.00, per_attempt_lift +1.00, exposed 3, withheld False;
      (b) unequal-attempts: plain 1/3 sessions=3 against contender 2/3 sessions=10 exposed=all 3 -> weighted_lift
          +0.33 beside per_attempt_lift -0.13 (the weighting changes the reading, #1325);
      (c) no-exposure: contender 3/3 sessions=3 exposed=[] -> exposed 0, withheld True, reason names no
          activation and withheld, ranking_lines refuses and never ranks it;
      (d) no-record: contender 3/3 with no sessions and no exposed_tasks -> exposed None, per_attempt_lift None,
          withheld False, both clauses print `not captured`;
      (e) ranked-with-withheld: over 12 tasks plain 0/12 against stub-ranked 12/12 exposed=all 12 and
          stub-dark 12/12 exposed=[] -> stub-ranked is ranked and stub-dark sits under `Not ranked:` (#1329).
    """
    fails = []
    before = snapshot(root)

    def stub(name, verdicts, sessions=None, exposed=None):
        row = {'harness': name, 'minutes': 1.0, 'per_task': dict(verdicts)}
        if sessions is not None:
            row['sessions'] = sessions
        if exposed is not None:
            row['exposed_tasks'] = list(exposed)
        return row

    ids = ['t%02d' % i for i in range(3)]
    plain = stub(PLAIN_NAME, {tid: 'failed' for tid in ids}, sessions=3)
    observed = {}

    # (a) equal attempts: every reading agrees at +1.00.
    contender_a = stub('stub-equal', {tid: 'first_run' for tid in ids}, sessions=3, exposed=ids)
    pair_a = comparison_pair(plain, contender_a, 3)
    observed['equal-attempts'] = pair_a
    _assert(pair_a.get('weighted_lift') is not None and abs(pair_a['weighted_lift'] - 1.0) < 1e-6,
            'equal-attempts: weighted_lift %r, expected 1.0' % (pair_a.get('weighted_lift'),), fails)
    _assert(pair_a.get('per_attempt_lift') is not None
            and abs(pair_a['per_attempt_lift'] - 1.0) < 1e-6,
            'equal-attempts: per_attempt_lift %r, expected 1.0' % (pair_a.get('per_attempt_lift'),), fails)
    _assert(pair_a.get('exposed') == 3 and pair_a.get('withheld') is False,
            'equal-attempts: exposed=%r withheld=%r, expected 3/False'
            % (pair_a.get('exposed'), pair_a.get('withheld')), fails)
    lines_a = '\n'.join(ranking_lines([plain, contender_a], 3))
    for frag in ('weighted lift +1.00 per case', 'per-attempt lift +1.00', 'exposed 3/3 task(s)'):
        _assert(frag in lines_a, 'equal-attempts: ranking_lines lacks %r' % frag, fails)
    _assert(any('a lead of 3 task(s)' in line and 'weighted lift +1.00 per case' in line
                and 'per-attempt lift +1.00' in line and 'exposed 3/3 task(s)' in line
                for line in lines_a.splitlines()),
            'equal-attempts: the line stating the lead lacks the lift and exposure clauses', fails)

    # (b) unequal attempts: +1 first_run over 3 common tasks, 2/10 sessions against 1/3.
    plain_b = stub(PLAIN_NAME, {'t00': 'first_run', 't01': 'failed', 't02': 'failed'}, sessions=3)
    contender_b = stub('stub-unequal', {'t00': 'first_run', 't01': 'first_run', 't02': 'failed'},
                       sessions=10, exposed=ids)
    pair_b = comparison_pair(plain_b, contender_b, 3)
    observed['unequal-attempts'] = pair_b
    want_w, want_p = 1.0 / 3.0, 2.0 / 10.0 - 1.0 / 3.0
    _assert(pair_b.get('weighted_lift') is not None and abs(pair_b['weighted_lift'] - want_w) < 0.006,
            'unequal-attempts: weighted_lift %r, expected %+0.2f'
            % (pair_b.get('weighted_lift'), want_w), fails)
    _assert(pair_b.get('per_attempt_lift') is not None
            and abs(pair_b['per_attempt_lift'] - want_p) < 0.006,
            'unequal-attempts: per_attempt_lift %r, expected %+0.2f'
            % (pair_b.get('per_attempt_lift'), want_p), fails)
    lines_b = '\n'.join(ranking_lines([plain_b, contender_b], 3))
    for frag in ('weighted lift +0.33 per case', 'per-attempt lift -0.13', 'exposed 3/3 task(s)'):
        _assert(frag in lines_b, 'unequal-attempts: ranking_lines lacks %r' % frag, fails)

    # (c) no activation: empty exposed_tasks -> withheld, never ranked.
    contender_c = stub('stub-dark', {tid: 'first_run' for tid in ids}, sessions=3, exposed=[])
    pair_c = comparison_pair(plain, contender_c, 3)
    observed['no-exposure'] = pair_c
    _assert(pair_c.get('exposed') == 0 and pair_c.get('withheld') is True,
            'no-exposure: exposed=%r withheld=%r, expected 0/True'
            % (pair_c.get('exposed'), pair_c.get('withheld')), fails)
    low_reason = (pair_c.get('reason') or '').lower()
    _assert('no activation' in low_reason and 'withheld' in low_reason,
            'no-exposure: reason %r does not name no activation and withheld'
            % (pair_c.get('reason'),), fails)
    lines_c = '\n'.join(ranking_lines([plain, contender_c], 3))
    _assert('withheld' in lines_c and 'exposure: no activation recorded - comparison withheld' in lines_c,
            'no-exposure: ranking_lines lacks the withheld exposure clause', fails)
    _assert('## Ranking refused' in lines_c or 'Not ranked:' in lines_c,
            'no-exposure: withheld pair not reported under Not ranked or a refusal', fails)
    if '## Ranking refused' not in lines_c:
        _assert(lines_c.find('stub-dark') > lines_c.find('Not ranked:'),
                'no-exposure: stub-dark appears above the Not ranked list', fails)

    # (d) no exposure record and no sessions: both readings announced not captured.
    contender_d = stub('stub-untracked', {tid: 'first_run' for tid in ids})
    pair_d = comparison_pair(plain, contender_d, 3)
    observed['no-record'] = pair_d
    _assert(pair_d.get('exposed') is None and pair_d.get('withheld') is False,
            'no-record: exposed=%r withheld=%r, expected None/False'
            % (pair_d.get('exposed'), pair_d.get('withheld')), fails)
    _assert(pair_d.get('per_attempt_lift') is None,
            'no-record: per_attempt_lift %r, expected None' % (pair_d.get('per_attempt_lift'),), fails)
    lines_d = '\n'.join(ranking_lines([plain, contender_d], 3))
    for frag in ('per-attempt lift not captured', 'exposure not captured'):
        _assert(frag in lines_d, 'no-record: ranking_lines lacks %r' % frag, fails)

    # (e) a withheld pair beside a separated ranked arm is never ranked, only listed under Not ranked.
    big_ids = ['b%02d' % i for i in range(12)]
    plain_e = stub(PLAIN_NAME, {tid: 'failed' for tid in big_ids}, sessions=12)
    ranked_e = stub('stub-ranked', {tid: 'first_run' for tid in big_ids}, sessions=12, exposed=big_ids)
    dark_e = stub('stub-dark-ranked', {tid: 'first_run' for tid in big_ids}, sessions=12, exposed=[])
    decision_e = ranking([plain_e, ranked_e, dark_e], 12)
    observed['ranked-with-withheld'] = comparison_pair(plain_e, dark_e, 12)
    _assert(decision_e['status'] == 'ranked'
            and [pair['harness'] for pair in decision_e['ranked']] == ['stub-ranked'],
            'ranked-with-withheld: ranked=%r, expected only stub-ranked'
            % ([pair['harness'] for pair in decision_e.get('ranked', [])],), fails)
    _assert([pair['harness'] for pair in decision_e.get('withheld', [])] == ['stub-dark-ranked'],
            'ranked-with-withheld: withheld=%r, expected stub-dark-ranked'
            % ([pair['harness'] for pair in decision_e.get('withheld', [])],), fails)
    lines_e = '\n'.join(ranking_lines([plain_e, ranked_e, dark_e], 12))
    _assert('Not ranked:' in lines_e and lines_e.find('stub-dark-ranked') > lines_e.find('Not ranked:'),
            'ranked-with-withheld: stub-dark-ranked is not under Not ranked', fails)
    _assert('1. `stub-ranked`' in lines_e,
            'ranked-with-withheld: stub-ranked is not the sole ranked entry', fails)

    after = snapshot(root)
    _assert(after == before, '--selftest-exposure changed the repository tree', fails)
    for name in ('equal-attempts', 'unequal-attempts', 'no-exposure', 'no-record',
                 'ranked-with-withheld'):
        pair = observed[name]
        print('fixture %s: weighted_lift=%s per_attempt_lift=%s exposed=%s withheld=%s'
              % (name,
                 'none' if pair.get('weighted_lift') is None else '%+.2f' % pair['weighted_lift'],
                 'none' if pair.get('per_attempt_lift') is None else '%+.2f' % pair['per_attempt_lift'],
                 pair.get('exposed'), pair.get('withheld')))
    for f in fails:
        print('  FAIL ' + f)
    if fails:
        print('harness-compare: selftest-exposure FAILED')
        return 1
    print('harness-compare: selftest-exposure ok - weighted lift +0.33 per case sits beside a -0.13 '
          'per-attempt lift on unequal attempts, and no activation withholds the comparison from the ranking')
    return 0


def selftest(root):
    fails = []
    original_root = root
    tasks = load_tasks(root)
    before = snapshot(root)
    wall_start = time.time()
    with tempfile.TemporaryDirectory(prefix='harness-compare-selftest-') as td:
        # The stub matrix runs against a fixture copy of the tree whose docs/rows holds one valid baseline row.
        # Live rows are written in the split form (status lives in logs/plan-state.db, not in the row file), so
        # check-task-set is red on rows unrelated to any task and the rows-gate/tasks-gate tasks would start red -
        # a baseline failure, not a harness verdict. `--run` still proves the live task set in preflight
        # (task_set_is_seeded runs check-task-set --seed-selftest against the real root).
        root = os.path.join(td, 'fixture-root')
        copy_tree(original_root, root, keep_reference_fixes=True)
        rows_dir = os.path.join(root, 'docs', 'rows')
        shutil.rmtree(rows_dir)
        os.makedirs(rows_dir)
        with open(os.path.join(rows_dir, 'fixture-baseline.json'), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump({'id': 'fixture-baseline', 'title': 'A valid row the row gate can read',
                       'acceptance': 'python tools/check-docs.py --root . must exit 0',
                       'files': ['docs/LOCAL-HARNESS-LINEAGE.md'], 'status': 'pending',
                       'budget': 5, 'position': 1}, fh, indent=2)
        scratch = os.path.join(td, 'runs')
        transcripts = os.path.join(td, 'transcripts')
        os.makedirs(scratch)
        os.makedirs(transcripts)
        results_path = os.path.join(td, 'results.jsonl')
        server = StubServer()
        try:
            harnesses = [StubHarness('stub-first', 'fix', scratch, 'stub-model', server),
                         StubHarness('stub-late', 'late', scratch, 'stub-model', server),
                         StubHarness('stub-idle', 'idle', scratch, 'stub-model', server),
                         StubHarness('stub-timed', 'fix', scratch, 'stub-model', server, sleep=0.4),
                         SilentStubHarness('stub-silent', 'silent', scratch, 'stub-model', server)]
            meta = {'date': '2026-01-01', 'model': server.model, 'model_info': server.model_info,
                    'build': server.build, 'port': server.port, 'base_url': server.base_url,
                    'tasks': [t['id'] for t in tasks], 'harnesses': [h.name for h in harnesses],
                    'ctx': 100000, 'timeout': 120, 'price_in': 2.0, 'price_out': 6.0, 'machine': {},
                    'override': False, 'tasks_named': False, 'scratch': scratch, 'scratch_kept': True}
            results = Results(results_path)
            write_run_header(results, meta)
            rows, measured = run_matrix(root, tasks, harnesses, server, scratch, timeout=120,
                                        transcripts=transcripts, results=results, ctx=100000)
            results.end()
            results.close()
            wall = time.time() - wall_start
            price_rows(rows, 2.0, 6.0)
            report_path = os.path.join(td, 'report.md')
            _, file_rows, file_tasks, problems, _ = report_from_results(results_path, report_path)
            with open(report_path, encoding='utf-8') as fh:
                text = fh.read()
            _assert(len(problems) == 1 and 'stub-silent: unavailable' in problems[0],
                    'a complete file should name exactly the unavailable harness: %r' % problems, fails)
            _assert([t['id'] for t in file_tasks] == [t['id'] for t in tasks],
                    'the report from the file lost or reordered the task set', fails)

            by = {row['harness']: row for row in rows}
            expected = {'stub-first': (len(tasks), len(tasks)), 'stub-late': (0, len(tasks)),
                        'stub-idle': (0, 0), 'stub-timed': (len(tasks), len(tasks))}
            for name, (first, assisted) in expected.items():
                row = by[name]
                _assert(row['first_run'] == first and row['assisted'] == assisted,
                        '%s: first_run/assisted %d/%d, expected %d/%d'
                        % (name, row['first_run'], row['assisted'], first, assisted), fails)
                _assert(all(row[col] is not None for col in REQUIRED_COLUMNS),
                        '%s: a required column is unavailable %s'
                        % (name, {col: row[col] for col in REQUIRED_COLUMNS}), fails)
                for col in ('first_run', 'assisted', 'minutes', 'cost_usd'):
                    _assert(col in text, 'the report does not name the %s column' % col, fails)
            silent = by['stub-silent']
            _assert(silent.get('unavailable') and 'did not reach the fixed model' in silent['unavailable'],
                    'a harness that fixed tasks without calling the model was scored: %r'
                    % {k: silent.get(k) for k in ('first_run', 'assisted', 'per_task', 'unavailable')}, fails)
            _assert('last lines of its stub log' in silent['unavailable']
                    and 'no request was sent to the model' in silent['unavailable'],
                    'the refusal does not quote the harness log tail: %r' % silent['unavailable'], fails)
            _assert(silent['per_task'] == {}, 'an unavailable harness still ran tasks', fails)
            for name, row in by.items():
                if row.get('unavailable'):
                    continue
                _assert(row['cost_usd'] and row['cost_usd'] > 0,
                        '%s: cost_usd came out %r with a non-zero tariff - tokens were not read'
                        % (name, row['cost_usd']), fails)
                _assert(row['tokens_in'] and row['tokens_out'],
                        '%s: the server counters show no tokens for a harness that called it' % name, fails)
            for needle in (server.model, server.build, str(server.port)):
                _assert(needle in text, 'the report does not name %r' % needle, fails)
            timed = by['stub-timed']['minutes']
            _assert(timed >= len(tasks) * 0.4 / 60.0,
                    'stub-timed reports %.4f minutes for %d sessions of 0.4 s - the clock is not measured'
                    % (timed, len(tasks)), fails)
            zero = by['stub-first']['minutes']
            _assert(zero < timed, 'a fast harness and a slow one report the same minutes (%r)' % zero, fails)
            total_minutes = sum(row['minutes'] for row in rows)
            _assert(abs(total_minutes - measured['seconds'] / 60.0) < 1e-9,
                    'minutes %r is not the measured session clock (%r)'
                    % (total_minutes, measured['seconds'] / 60.0), fails)
            _assert(total_minutes < wall / 60.0 and wall > 0,
                    'minutes %r is not below the whole run wall clock %r' % (total_minutes, wall / 60.0), fails)
            live = [r for r in rows if not r.get('unavailable')]
            _assert(server.count() >= len(live) * len(tasks),
                    'the stub model saw %d request(s) for %d live harness(es) x %d task(s) - they did not reach it'
                    % (server.count(), len(live), len(tasks)), fails)
            _assert('| harness | version | attempted | first_run | assisted | minutes | min/solved task | '
                    'cost_usd | tokens in/out | tokens/solved task | steps | interruptions_per_task | '
                    'review_minutes | cost_per_gate | bugs_reported | bugs_verified | bugs_left | '
                    'reported_vs_verified |' in text,
                    'the report header lost a required column', fails)
            _assert('interruptions_per_task' in text and 'review_minutes' in text and 'not captured' in text,
                    'the report does not show the attention-cost columns as not captured', fails)
            _assert(('%d/%d (95%% CI ' % (len(tasks), len(tasks))) in text
                    and ('n=%d)' % len(tasks)) in text,
                    'the report table does not print a 95% interval and the task count beside each rate', fails)

            # The results file: one object per attempt with the fields the report is rebuilt from, and a report
            # rendered from that file alone that matches what the run measured.
            with open(results_path, encoding='utf-8') as fh:
                records = [json.loads(line) for line in fh if line.strip()]
            kinds = [r['kind'] for r in records]
            _assert(kinds and kinds[0] == 'run' and kinds[-1] == 'end' and kinds.count('run') == 1,
                    'the results file is not one run record first and one end record last: %r' % kinds[:4], fails)
            on_disk = [r for r in records if r['kind'] == 'attempt']
            _assert(len(on_disk) == sum(row['sessions'] for row in rows),
                    'the file holds %d attempt(s) for %d session(s) - an attempt was not recorded'
                    % (len(on_disk), sum(row['sessions'] for row in rows)), fails)
            tasks_by_id = {t['id']: t for t in tasks}
            for record in on_disk:
                missing = [name for name in ATTEMPT_FIELDS if name not in record]
                _assert(not missing, 'an attempt record is missing %r: %r' % (missing, record), fails)
                _assert(record.get('seed') == 'seed.py' and isinstance(record.get('seed_sha256'), str),
                        'an attempt record does not name the seed it was produced against: %r' % record, fails)
                _assert(record.get('task_sha256') == task_sha256(tasks_by_id[record['task']]),
                        'an attempt record does not carry the task definition digest it was measured against: %r'
                        % record, fails)
                tokens = record.get('tokens') or {}
                _assert(isinstance(tokens.get('in'), int) and isinstance(tokens.get('out'), int),
                        'an attempt record has no token counters: %r' % record, fails)
                _assert(isinstance(record.get('seconds'), (int, float)) and record['seconds'] >= 0,
                        'an attempt record has no measured seconds: %r' % record, fails)
                _assert(isinstance(record.get('interruptions'), int) and record['interruptions'] >= 0,
                        'an attempt record has no transcript-counted interruptions: %r' % record, fails)
                _assert('review_minutes' in record,
                        'an attempt record does not carry review_minutes: %r' % record, fails)
            # Attention wiring: a stub whose session prints two approval-prompt lines plus a sidecar naming its
            # one key writes 2 interruptions and 2.5 review minutes; a key absent from the sidecar stays null.
            attention_scratch = os.path.join(td, 'attention-runs')
            os.makedirs(attention_scratch)
            attention_harness = StubHarness('stub-prompts', 'fix', attention_scratch, 'stub-model', server,
                                            prompts=2)
            attention_task = [tasks[0]]
            sidecar_path = os.path.join(td, 'review-minutes.json')
            sidecar_key = 'stub-prompts/%s/s1' % attention_task[0]['id']
            with open(sidecar_path, 'w', encoding='utf-8', newline='\n') as fh:
                json.dump({sidecar_key: 2.5}, fh)
            attention_results_path = os.path.join(td, 'attention-results.jsonl')
            attention_results = Results(attention_results_path)
            write_run_header(attention_results, dict(meta, harnesses=['stub-prompts'],
                                                     tasks=[t['id'] for t in attention_task]))
            run_matrix(
                root, attention_task, [attention_harness], server, attention_scratch, timeout=120,
                transcripts=transcripts, results=attention_results, ctx=100000,
                review_minutes_path=sidecar_path)
            attention_results.end()
            attention_results.close()
            attention_harness.close()
            attention_meta, attention_records = load_results(attention_results_path)
            attention_attempts = [r for r in attention_records if r.get('kind') == 'attempt']
            _assert(len(attention_attempts) == 1,
                    'the attention stub wrote %d attempt(s), expected 1' % len(attention_attempts), fails)
            if attention_attempts:
                record = attention_attempts[0]
                _assert(record.get('interruptions') == 2,
                        'the transcript count is %r, not 2' % record.get('interruptions'), fails)
                _assert(record.get('review_minutes') == 2.5,
                        'the sidecar value is %r, not 2.5' % record.get('review_minutes'), fails)
            # The attention columns are rebuilt from the results file, the same way --report reads them.
            attention_row = rows_from_results(attention_meta, attention_records)[0][0]
            _assert(attention_row.get('interruptions_per_task') == 2.0,
                    'the row interruptions_per_task is %r, not 2.0'
                    % attention_row.get('interruptions_per_task'), fails)
            _assert(attention_row.get('review_minutes') == 2.5,
                    'the row review_minutes is %r, not 2.5' % attention_row.get('review_minutes'), fails)
            # With no sidecar at all the same key reads null, never an invented 0.
            no_sidecar_results_path = os.path.join(td, 'attention-results-nosidecar.jsonl')
            no_sidecar_results = Results(no_sidecar_results_path)
            write_run_header(no_sidecar_results, dict(meta, harnesses=['stub-plain'],
                                                      tasks=[t['id'] for t in attention_task]))
            plain_attention_harness = StubHarness('stub-plain', 'fix', attention_scratch, 'stub-model', server)
            run_matrix(root, attention_task, [plain_attention_harness], server, attention_scratch,
                       timeout=120, transcripts=transcripts, results=no_sidecar_results, ctx=100000)
            no_sidecar_results.end()
            no_sidecar_results.close()
            plain_attention_harness.close()
            _, no_sidecar_records = load_results(no_sidecar_results_path)
            plain_attempts = [r for r in no_sidecar_records if r.get('kind') == 'attempt']
            _assert(len(plain_attempts) == 1 and plain_attempts[0].get('interruptions') == 0
                    and plain_attempts[0].get('review_minutes') is None,
                    'a sidecar-less attempt should record 0 counted interruptions and null review_minutes: %r'
                    % plain_attempts, fails)
            probe = dict(tasks[0])
            probe_digest = task_sha256(probe)
            for field, value in (('acceptance', ['python', '-c', 'pass']), ('targets', ['docs/elsewhere.md']),
                                 ('statement', 'a different statement')):
                _assert(task_sha256(dict(probe, **{field: value})) != probe_digest,
                        'the task definition digest ignores %s' % field, fails)
            file_by = {row['harness']: row for row in file_rows}
            _assert(set(file_by) == set(by), 'the report from the file names %r, the run %r'
                    % (sorted(file_by), sorted(by)), fails)
            for name, row in by.items():
                derived = file_by.get(name)
                if derived is None:
                    continue
                _assert(row['first_run'] == derived['first_run'] and row['assisted'] == derived['assisted']
                        and row['sessions'] == derived['sessions'],
                        '%s: the file-derived row %r/%r does not match the measured %r/%r'
                        % (name, derived['first_run'], derived['assisted'], row['first_run'],
                           row['assisted']), fails)
                _assert(row['per_task'] == derived['per_task'],
                        '%s: per-task verdicts differ between memory and the file: %r vs %r'
                        % (name, row['per_task'], derived['per_task']), fails)
                _assert(abs(row['minutes'] - derived['minutes']) < 1e-9,
                        '%s: minutes from the file %r is not the measured %r'
                        % (name, derived['minutes'], row['minutes']), fails)
                if not row.get('unavailable'):
                    _assert(row['tokens_in'] == derived['tokens_in']
                            and row['tokens_out'] == derived['tokens_out'],
                            '%s: tokens from the file are not the measured tokens' % name, fails)

            # A prompt larger than the served context is a named refusal, refused before any copy, seed or request.
            refusal_scratch = os.path.join(td, 'refusal-runs')
            refusal_path = os.path.join(td, 'refusal.jsonl')
            refusal_meta = dict(meta, tasks=[tasks[0]['id']], harnesses=['stub-refuse'], ctx=10,
                                scratch=refusal_scratch)
            requests_before = server.count()
            refusal_results = Results(refusal_path)
            write_run_header(refusal_results, refusal_meta)
            refusal_rows, _ = run_matrix(root, tasks[:1],
                                         [StubHarness('stub-refuse', 'fix', refusal_scratch, 'stub-model',
                                                      server)],
                                         server, refusal_scratch, timeout=120, transcripts=transcripts,
                                         results=refusal_results, ctx=10)
            refusal_results.end()
            refusal_results.close()
            verdict = refusal_rows[0]['per_task'][tasks[0]['id']]
            _assert(re.match(r'^refused: prompt \d+ > ctx 10$', verdict or ''),
                    'an oversized prompt was recorded as %r, not `refused: prompt N > ctx 10`' % verdict, fails)
            _assert(server.count() - requests_before == 1,
                    'a refused prompt still reached the model: %d request(s) beyond the canary'
                    % (server.count() - requests_before - 1), fails)
            _assert(not os.path.isdir(os.path.join(refusal_scratch, 'stub-refuse', tasks[0]['id'])),
                    'a refused task still copied and seeded the repository', fails)
            _assert(not os.path.isfile(os.path.join(transcripts, 'stub-refuse-%s-s1.txt' % tasks[0]['id'])),
                    'a refused prompt still started a harness session', fails)
            with open(refusal_path, encoding='utf-8') as fh:
                refusal_records = [json.loads(line) for line in fh if line.strip()]
            refused = [r for r in refusal_records if r['kind'] == 'attempt']
            _assert(len(refused) == 1 and refused[0]['outcome'] == verdict,
                    'the refusal is not in the results file: %r' % refused, fails)
            _, refusal_report_rows, _, refusal_problems, _ = report_from_results(
                refusal_path, os.path.join(td, 'refusal.md'))
            _assert(refusal_report_rows[0]['per_task'][tasks[0]['id']] == verdict,
                    'the report from a refusal file lost the refusal', fails)
            _assert(any('no task was attempted' in problem for problem in refusal_problems),
                    'a harness whose every prompt was refused was accepted as a complete comparison: %r'
                    % refusal_problems, fails)
            partial = [{'harness': 'stub-partial', 'first_run': 1, 'assisted': 1, 'minutes': 1.0, 'cost_usd': 0.0,
                        'tokens_in': 10, 'tokens_out': 5, 'attempted': 1, 'refused': 1, 'unavailable': None,
                        'per_task': {'a': 'first_run', 'b': 'refused: prompt 9 > ctx 8'}}]
            _assert(report_complete(partial) == [],
                    'a harness with one named refusal and one pass was called incomplete: %r'
                    % report_complete(partial), fails)
            partial_cell = cell(partial[0], 'first_run', 2)
            _assert(partial_cell.startswith('1/1 (95% CI ') and partial_cell.endswith(', n=1)'),
                    'first_run is not shown over the attempts it made with its interval and n: %r'
                    % partial_cell, fails)

            # A server 400 that names the context is the same refusal, read from the output the harness printed.
            rejected_scratch = os.path.join(td, 'rejected-runs')
            rejected_path = os.path.join(td, 'rejected.jsonl')
            rejected_meta = dict(meta, tasks=[tasks[0]['id']], harnesses=['stub-400'], ctx=100000,
                                 scratch=rejected_scratch)
            rejected_results = Results(rejected_path)
            write_run_header(rejected_results, rejected_meta)
            rejected_rows, _ = run_matrix(root, tasks[:1],
                                          [RefusedOutputHarness('stub-400', 'refused', rejected_scratch,
                                                                'stub-model', server)],
                                          server, rejected_scratch, timeout=120, transcripts=transcripts,
                                          results=rejected_results, ctx=100000)
            rejected_results.end()
            rejected_results.close()
            rejected = rejected_rows[0]['per_task'][tasks[0]['id']]
            _assert(rejected == 'refused: prompt 35119 > ctx 32768',
                    'the server context 400 was recorded as %r, not the refusal its own text names' % rejected,
                    fails)
            _assert(rejected_rows[0]['first_run'] == 0 and rejected_rows[0]['assisted'] == 0,
                    'a refused task was counted as a pass', fails)
            _assert(refusal_from_output('request (1,001 tokens) exceeds the available context size (512 tokens)')
                    == (1001, 512),
                    'thousands separators in the server text are not read', fails)

            # An arm that refuses at ITS OWN smaller window says so on its row, and the report repeats the line
            # beside the refusal. Measured 2026-12-06f: codex refused `prompt 35119 > ctx 32768` while the run served
            # 65536, and nothing in the report said its window was the smaller one.
            expected_mismatch = 'ctx_mismatch: stub-400 32768 < served 100000'
            _assert(rejected_rows[0].get('ctx_mismatch') == expected_mismatch,
                    'an arm refusing at its own smaller context recorded %r, not %r'
                    % (rejected_rows[0].get('ctx_mismatch'), expected_mismatch), fails)
            _, _, _, _, rejected_report = report_from_results(rejected_path, os.path.join(td, 'rejected.md'))
            with open(rejected_report, encoding='utf-8') as fh:
                rejected_text = fh.read()
            _assert(expected_mismatch in rejected_text,
                    'the report does not name the arm\'s smaller context beside its refusal', fails)
            _assert('### Context: the window each arm configured for itself' in rejected_text,
                    'the report has no context section beside the refusals', fails)

            # The other half: a refusal at exactly the served size is a refusal, not a context mismatch. The stub's
            # 100000 is the run's --ctx, so its row must carry no ctx_mismatch line and the report none.
            served_scratch = os.path.join(td, 'served-runs')
            served_path = os.path.join(td, 'served.jsonl')
            served_meta = dict(meta, tasks=[tasks[0]['id']], harnesses=['stub-400-served'], ctx=100000,
                               scratch=served_scratch)
            served_results = Results(served_path)
            write_run_header(served_results, served_meta)
            served_rows, _ = run_matrix(root, tasks[:1],
                                        [RefusedOutputHarness('stub-400-served', 'refused', served_scratch,
                                                              'stub-model', server, prompt_tokens=135119,
                                                              ctx_error=100000)],
                                        server, served_scratch, timeout=120, transcripts=transcripts,
                                        results=served_results, ctx=100000)
            served_results.end()
            served_results.close()
            _assert(served_rows[0]['per_task'][tasks[0]['id']] == 'refused: prompt 135119 > ctx 100000',
                    'a refusal at the served size was recorded as %r'
                    % served_rows[0]['per_task'][tasks[0]['id']], fails)
            _assert(served_rows[0].get('ctx_mismatch') is None,
                    'an arm configured at the served size recorded %r'
                    % served_rows[0].get('ctx_mismatch'), fails)
            _, _, _, _, served_report = report_from_results(served_path, os.path.join(td, 'served.md'))
            with open(served_report, encoding='utf-8') as fh:
                served_text = fh.read()
            _assert('ctx_mismatch: stub-400-served' not in served_text,
                    'the report named a context mismatch for an arm refused at the served size', fails)

            # A refused verdict in an older results file (written before the row carried the field) still yields the
            # line, so `--report` on 06f names codex's window instead of leaving the reader to infer it.
            _assert(ctx_from_refusal('codex', 'refused: prompt 35119 > ctx 32768', 65536)
                    == 'ctx_mismatch: codex 32768 < served 65536',
                    'a refusal at a smaller window is not turned into a ctx_mismatch line', fails)
            _assert(ctx_from_refusal('codex', 'refused: prompt 135119 > ctx 65536', 65536) is None,
                    'a refusal at the served context was read as a mismatch', fails)

            # --preflight compares each arm's configuration itself: codex's 32768 is named against a 65536 served
            # context, not against one equal to it, and omp writes the served size into its models.yml so it is
            # never named.
            _assert(ctx_comparison(['codex'], 65536) == ['ctx_mismatch: codex 32768 < served 65536'],
                    'preflight did not name codex\'s 32768 against a 65536 served context: %r'
                    % (ctx_comparison(['codex'], 65536),), fails)
            _assert(ctx_comparison(['codex'], 32768) == [],
                    'preflight named codex against a served context equal to its own: %r'
                    % (ctx_comparison(['codex'], 32768),), fails)
            _assert(ctx_comparison(['omp'], 65536) == [],
                    'preflight named omp although its models.yml is written at the served context: %r'
                    % (ctx_comparison(['omp'], 65536),), fails)

            # A configured arm that never happens to be refused still records the difference: the row is written
            # before the first task, not inferred from a failure that may not occur.
            declared_scratch = os.path.join(td, 'declared-runs')
            declared_path = os.path.join(td, 'declared.jsonl')
            declared_meta = dict(meta, tasks=[tasks[0]['id']], harnesses=['stub-declared'], ctx=100000,
                                 scratch=declared_scratch)
            declared_results = Results(declared_path)
            write_run_header(declared_results, declared_meta)
            declared_rows, _ = run_matrix(root, tasks[:1],
                                          [StubHarness('stub-declared', 'fix', declared_scratch, 'stub-model',
                                                       server, own_context=32768)],
                                          server, declared_scratch, timeout=120, transcripts=transcripts,
                                          results=declared_results, ctx=100000)
            declared_results.end()
            declared_results.close()
            _assert(declared_rows[0]['first_run'] == 1,
                    'the configured stub did not pass its task, so the row proves nothing', fails)
            _assert(declared_rows[0].get('ctx_mismatch') == 'ctx_mismatch: stub-declared 32768 < served 100000',
                    'an arm configured below the served context recorded %r on its row'
                    % declared_rows[0].get('ctx_mismatch'), fails)
            _, declared_file_rows, _, _, declared_report = report_from_results(
                declared_path, os.path.join(td, 'declared.md'))
            _assert(declared_file_rows[0]['ctx_mismatch'] == declared_rows[0]['ctx_mismatch'],
                    'the ctx_mismatch line was lost when the report was rebuilt from the results file', fails)
            with open(declared_report, encoding='utf-8') as fh:
                _assert('ctx_mismatch: stub-declared 32768 < served 100000' in fh.read(),
                        'the report of a configured arm that never refused does not name its smaller window',
                        fails)

            # The control is only a control if it is shown what a harness's first read would show: the file list
            # and the text of every path the seed touched, and a way to delete. A control that cannot see the file
            # it must repair measures a model without eyes, not a model without a harness.
            plain_probe = PlainHarness('plain-probe', scratch, 'stub-model', server)
            probe_copy = os.path.join(td, 'plain-probe-repo')
            copy_tree(root, probe_copy)
            probe_fixes = [os.path.relpath(os.path.join(base, name), probe_copy).replace(os.sep, '/')
                           for base, _, files in os.walk(probe_copy) for name in files
                           if name == REFERENCE_FIX_NAME]
            _assert(probe_fixes == [],
                    'an arm working copy still holds fix.py file(s): %r' % probe_fixes[:5], fails)
            clean_rc, clean_out, _ = run_argv(
                [sys.executable, 'tools/check-task-set.py', '--root', '.'], probe_copy)
            _assert(clean_rc == 0,
                    'a clean arm copy fails the task-set gate after the reference fixes were withheld (exit %d): %r'
                    % (clean_rc, clean_out[-300:]), fails)
            probe_task = next(t for t in tasks if t['id'] == 'docs-gate-conflict-marker')
            run_argv([sys.executable, os.path.join(root, 'tasks', probe_task['id'], probe_task['seed']),
                      probe_copy], probe_copy)
            probe_prompt = plain_probe.prompt(probe_task, probe_copy, 1)
            _assert(REFERENCE_FIX_NAME not in probe_prompt,
                    'the plain arm prompt names fix.py: %r'
                    % probe_prompt[max(0, probe_prompt.find(REFERENCE_FIX_NAME) - 80):
                                   probe_prompt.find(REFERENCE_FIX_NAME) + 80], fails)
            _assert('docs/SUBSTRATES.md' in probe_prompt,
                    'the plain arm is not told which file its seed touched', fails)
            _assert('<<<<<<< SEEDED' in probe_prompt,
                    'the plain arm is not shown the text of the defect it must repair', fails)
            _assert('Files (paths relative to the copy):' in probe_prompt,
                    'the plain arm gets no file list', fails)
            _assert('<delete path=' in probe_prompt, 'the plain arm cannot express a deletion', fails)

            # Session 2 for the control, both halves: it is handed the gate output with the copy as the arm left it,
            # and an arm that fixes only on its second attempt is scored `assisted` rather than `failed`.
            two = plain_probe.prompt(probe_task, probe_copy, 2, 'GATE SAID NO')
            _assert('GATE SAID NO' in two and 'previous attempt failed' in two,
                    'the plain arm second attempt is not handed the failing gate output', fails)
            _assert('docs/SUBSTRATES.md' in two,
                    'the plain arm second attempt does not show the file it must change', fails)

            # Both directions through the control's own reply path (chat completion -> <file> block -> disk), not
            # a helper script that edits the copy itself: a stub model whose second reply carries the reference fix
            # as a <file> block must make the plain arm reach `assisted`, and one whose second reply is still wrong
            # must leave the cell `failed` with both edits recorded as applied - so a control scoring 0 is
            # distinguishable from a control whose file-block plumbing never applies an edit at all.
            plain_rel = 'docs/SUBSTRATES.md'
            with open(os.path.join(probe_copy, plain_rel), encoding='utf-8') as fh:
                seeded_doc = fh.read()
            fixed_copy = os.path.join(td, 'plain-fixed-repo')
            shutil.copytree(probe_copy, fixed_copy)
            canonical_fix = os.path.join(original_root, 'tasks', probe_task['id'], 'fix.py')
            _assert(os.path.isfile(canonical_fix),
                    'the canonical tree lost the reference fix %s' % canonical_fix, fails)
            fix_rc, fix_out, _ = run_argv([sys.executable, canonical_fix, fixed_copy], fixed_copy)
            _assert(fix_rc == 0, 'the reference fix did not run on the probe copy: %r' % fix_out, fails)
            with open(os.path.join(fixed_copy, plain_rel), encoding='utf-8') as fh:
                fixed_doc = fh.read()

            def file_block(text):
                return '<file path="%s">\n%s\n</file>' % (plain_rel, text.rstrip('\n'))

            wrong_first = seeded_doc.rstrip('\n') + '\n<!-- first reply: edited, conflict markers still present -->'
            wrong_second = seeded_doc.rstrip('\n') + '\n<!-- second reply: edited, still wrong -->'

            def scripted_plain_server(second_reply):
                seen_prompts = []

                class Handler(StubModelHandler):
                    def do_POST(self):
                        if not self.path.endswith('/chat/completions'):
                            return super().do_POST()
                        length = int(self.headers.get('Content-Length') or 0)
                        raw = self.rfile.read(length) if length else b''
                        body = body_from(raw)
                        self.server.count_request()
                        prompt_text = '\n'.join(str(m.get('content') or '')
                                                for m in body.get('messages') or [])
                        seen_prompts.append(prompt_text)
                        if 'Reply with the single word READY' in prompt_text:
                            reply = 'READY'
                        elif 'Your previous attempt failed' in prompt_text:
                            reply = second_reply
                        else:
                            reply = file_block(wrong_first)
                        self._json(200, {'id': 'stub', 'object': 'chat.completion', 'model': 'stub-model',
                                         'choices': [{'index': 0, 'finish_reason': 'stop',
                                                      'message': {'role': 'assistant', 'content': reply}}],
                                         'usage': {'prompt_tokens': 20, 'completion_tokens': 5,
                                                   'total_tokens': 25}})

                return StubServer(handler=Handler), seen_prompts

            # Direction 1: the first reply changes the file and leaves the gate red; the second carries the
            # reference fix as a file block, so the real plain arm must apply it and score `assisted`.
            assist_server, assist_seen = scripted_plain_server(file_block(fixed_doc))
            assist_scratch = os.path.join(td, 'plain-assist-runs')
            os.makedirs(assist_scratch)
            assist_path = os.path.join(td, 'plain-assist.jsonl')
            try:
                assist_results = Results(assist_path)
                write_run_header(assist_results, dict(
                    meta, tasks=[probe_task['id']], harnesses=[PLAIN_NAME],
                    model=assist_server.model, model_info=assist_server.model_info,
                    build=assist_server.build, port=assist_server.port, base_url=assist_server.base_url,
                    ctx=100000, scratch=assist_scratch))
                assist_rows, _ = run_matrix(
                    root, [probe_task],
                    [PlainHarness(PLAIN_NAME, assist_scratch, 'stub-model', assist_server)],
                    assist_server, assist_scratch, timeout=120, transcripts=transcripts,
                    results=assist_results, ctx=100000)
                assist_results.end()
                assist_results.close()
            finally:
                assist_server.close()
            verdict2 = assist_rows[0]['per_task'].get(probe_task['id'])
            _assert(verdict2 == 'assisted',
                    'a control whose second reply carries the reference fix scored %r (unavailable=%r), '
                    'not `assisted`' % (verdict2, assist_rows[0]['unavailable']), fails)
            _assert(assist_rows[0]['first_run'] == 0 and assist_rows[0]['assisted'] == 1,
                    'the assisted session was not counted as first_run/assisted 0/1: %r/%r'
                    % (assist_rows[0]['first_run'], assist_rows[0]['assisted']), fails)
            _assert(len(assist_seen) == 3 and 'The acceptance command printed:' in assist_seen[-1]
                    and 'Your previous attempt failed' in assist_seen[-1],
                    'the plain arm second request did not carry the failing gate output: %r'
                    % (assist_seen[-1][-200:] if assist_seen else None,), fails)
            _, assist_file_rows, _, assist_problems, assist_report = report_from_results(
                assist_path, os.path.join(td, 'plain-assist.md'))
            with open(assist_report, encoding='utf-8') as fh:
                assist_text = fh.read()
            assist_line = next((line for line in assist_text.splitlines()
                                if line.startswith('| %s |' % PLAIN_NAME)), '')
            assist_cells = [c.strip() for c in assist_line.strip().strip('|').split('|')]
            _assert(len(assist_cells) > 4 and assist_cells[3].startswith('0/1 (95% CI ')
                    and assist_cells[4].startswith('1/1 (95% CI '),
                    'the report does not show the plain arm\'s assisted count beside first_run (0/1, 1/1): %r'
                    % assist_line, fails)
            _assert(assist_problems == [],
                    'the plain arm assisted file was reported incomplete: %r' % assist_problems, fails)

            # Direction 2: the second reply is still wrong. The cell must stay `failed`, both attempts must be in
            # the results file, and both must record an applied edit (`changed`), so the zero is about the model's
            # edit and not about plumbing that never wrote a file.
            wrong_server, wrong_seen = scripted_plain_server(file_block(wrong_second))
            wrong_scratch = os.path.join(td, 'plain-wrong-runs')
            os.makedirs(wrong_scratch)
            wrong_path = os.path.join(td, 'plain-wrong.jsonl')
            try:
                wrong_results = Results(wrong_path)
                write_run_header(wrong_results, dict(
                    meta, tasks=[probe_task['id']], harnesses=[PLAIN_NAME],
                    model=wrong_server.model, model_info=wrong_server.model_info,
                    build=wrong_server.build, port=wrong_server.port, base_url=wrong_server.base_url,
                    ctx=100000, scratch=wrong_scratch))
                wrong_rows, _ = run_matrix(
                    root, [probe_task],
                    [PlainHarness(PLAIN_NAME, wrong_scratch, 'stub-model', wrong_server)],
                    wrong_server, wrong_scratch, timeout=120, transcripts=transcripts,
                    results=wrong_results, ctx=100000)
                wrong_results.end()
                wrong_results.close()
            finally:
                wrong_server.close()
            wrong_verdict = wrong_rows[0]['per_task'].get(probe_task['id'])
            _assert(wrong_verdict == 'failed',
                    'a control whose second reply is still wrong scored %r, not `failed`' % wrong_verdict, fails)
            _assert(wrong_rows[0]['first_run'] == 0 and wrong_rows[0]['assisted'] == 0,
                    'a control whose second reply is still wrong was counted as %r/%r'
                    % (wrong_rows[0]['first_run'], wrong_rows[0]['assisted']), fails)
            _assert(len(wrong_seen) == 3 and 'The acceptance command printed:' in wrong_seen[-1],
                    'the plain arm second request for the wrong-reply case did not carry the gate output: %r'
                    % (wrong_seen[-1][-200:] if wrong_seen else None,), fails)
            wrong_loaded, wrong_records = load_results(wrong_path)
            wrong_attempts = [r for r in wrong_records if r['kind'] == 'attempt']
            _assert([(r.get('session'), r.get('outcome'), r.get('changed')) for r in wrong_attempts]
                    == [(1, 'failed', True), (2, 'failed', True)],
                    'a control whose second reply was still wrong did not record two applied failed attempts: %r'
                    % [(r.get('session'), r.get('outcome'), r.get('changed')) for r in wrong_attempts], fails)
            _, wrong_file_rows, _, wrong_problems, wrong_report = report_from_results(
                wrong_path, os.path.join(td, 'plain-wrong.md'))
            with open(wrong_report, encoding='utf-8') as fh:
                wrong_text = fh.read()
            wrong_line = next((line for line in wrong_text.splitlines()
                               if line.startswith('| %s |' % PLAIN_NAME)), '')
            wrong_cells = [c.strip() for c in wrong_line.strip().strip('|').split('|')]
            _assert(len(wrong_cells) > 4 and wrong_cells[3].startswith('0/1 (95% CI ')
                    and wrong_cells[4].startswith('0/1 (95% CI '),
                    'the report of a failed plain cell does not show 0/1 first_run and 0/1 assisted: %r'
                    % wrong_line, fails)
            _assert(wrong_problems == [],
                    'the plain arm wrong-reply file was reported incomplete: %r' % wrong_problems, fails)

            # --report alone: a complete results file renders a complete report and exits 0.
            cli_path = os.path.join(td, 'cli.jsonl')
            cli_meta = dict(meta, tasks=[tasks[0]['id']], harnesses=['stub-cli'], ctx=100000, scratch=scratch)
            cli_results = Results(cli_path)
            write_run_header(cli_results, cli_meta)
            cli_rows, _ = run_matrix(root, tasks[:1],
                                     [StubHarness('stub-cli', 'fix', scratch, 'stub-model', server)],
                                     server, scratch, timeout=120, transcripts=transcripts,
                                     results=cli_results, ctx=100000)
            cli_results.end()
            cli_results.close()
            cli_out = os.path.join(td, 'report-cli.md')
            proc = subprocess.run([sys.executable, os.path.abspath(__file__), '--report', cli_path,
                                   '--out', cli_out], capture_output=True, text=True, timeout=120)
            _assert(proc.returncode == 0,
                    '--report on a complete file exited %d: %s'
                    % (proc.returncode, (proc.stderr or proc.stdout or '')[-400:]), fails)
            cli_text = ''
            if os.path.isfile(cli_out):
                with open(cli_out, encoding='utf-8') as fh:
                    cli_text = fh.read()
            else:
                fails.append('--report wrote no report')
            _assert('| stub-cli |' in cli_text and '1/1' in cli_text,
                    'the regenerated report does not carry the attempt it was built from', fails)

            # An interrupted run, killed with no handler: the finished attempt is already on disk, and --report
            # can read that partial file and say it is partial.
            interrupt_probe = os.path.join(td, 'interrupt_probe.py')
            with open(interrupt_probe, 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(INTERRUPT_PROBE.replace('__MODULE__', repr(__file__)))
            interrupted_path = os.path.join(td, 'interrupted.jsonl')
            try:
                child = subprocess.run([sys.executable, interrupt_probe, root, interrupted_path, td],
                                       capture_output=True, text=True, timeout=180)
                child_code = child.returncode
                child_tail = (child.stderr or child.stdout or '')[-300:]
            except subprocess.TimeoutExpired:
                child_code = None
                child_tail = 'timed out'
            _assert(child_code == 9, 'the interrupted run exited %r, not the 9 the probe signals: %r'
                    % (child_code, child_tail), fails)
            interrupted = []
            if os.path.isfile(interrupted_path):
                with open(interrupted_path, encoding='utf-8') as fh:
                    interrupted = [json.loads(line) for line in fh if line.strip()]
            kept = [r for r in interrupted if r.get('kind') == 'attempt']
            _assert(len(kept) == 1,
                    'the interrupted run left %d attempt(s) on disk, not the one it finished' % len(kept), fails)
            _assert(not any(r.get('kind') == 'end' for r in interrupted),
                    'the interrupted run wrote an end record it never reached', fails)
            for record in kept:
                _assert(all(name in record for name in ATTEMPT_FIELDS),
                        'an attempt left by an interrupted run is incomplete: %r' % record, fails)
            partial_out = os.path.join(td, 'report-partial.md')
            proc = subprocess.run([sys.executable, os.path.abspath(__file__), '--report', interrupted_path,
                                   '--out', partial_out], capture_output=True, text=True, timeout=120)
            _assert(proc.returncode == 1,
                    '--report on a partial file exited %d, not 1 naming it incomplete' % proc.returncode, fails)
            partial_text = ''
            if os.path.isfile(partial_out):
                with open(partial_out, encoding='utf-8') as fh:
                    partial_text = fh.read()
            _assert('Partial results' in partial_text and '| stub-interrupted |' in partial_text,
                    'the report from a partial file does not carry its attempt and say it is partial', fails)

            # A rerun aimed at an existing results file continues it instead of truncating what the first run
            # measured. The file here is truncated the way a killed run leaves one: no end record, last attempt
            # missing. Resume must skip the cell it still holds, run the lost one, and finish a complete file.
            resume_path = os.path.join(td, 'resume.jsonl')
            resume_scratch = os.path.join(td, 'resume-runs')
            os.makedirs(resume_scratch)
            resume_tasks = tasks[:2]
            resume_name = 'stub-resume'
            resume_meta = dict(meta, tasks=[t['id'] for t in resume_tasks], harnesses=[resume_name],
                               scratch=resume_scratch)
            first_run = Results(resume_path)
            write_run_header(first_run, resume_meta)
            run_matrix(root, resume_tasks,
                       [StubHarness(resume_name, 'fix', resume_scratch, 'stub-model', server)],
                       server, resume_scratch, timeout=120, transcripts=transcripts, results=first_run,
                       ctx=100000)
            first_run.end()
            first_run.close()
            with open(resume_path, encoding='utf-8') as fh:
                written = [line for line in fh if line.strip()]
            kept_lines = [line for line in written if json.loads(line).get('kind') != 'end'][:-1]
            with open(resume_path, 'w', encoding='utf-8', newline='\n') as fh:
                fh.writelines(kept_lines)
            truncated_meta, truncated_records = load_results(resume_path)
            _assert(not truncated_meta['complete'],
                    'a truncated results file still reads as complete', fails)
            skip = completed_pairs(truncated_records)
            _assert(skip == {(resume_name, resume_tasks[0]['id'], resume_tasks[0]['seed'])},
                    'the truncated file names %r as already measured, not the one attempt it kept' % skip, fails)
            # What `--run --results <path>` decides from the path, before it loads a model.
            state_meta, state_records, state_skip = resume_state(resume_path, 'stub-model', 100000, 2.0, 6.0,
                                                                 root)
            _assert(state_meta is not None and state_skip == skip
                    and len(state_records) == len(truncated_records),
                    'the run\'s own resume decision did not read the truncated file it was given', fails)
            try:
                resume_state(resume_path, 'stub-model', 32768, 2.0, 6.0, root)
                fails.append('a resume at a different context was accepted')
            except SystemExit:
                pass
            _assert(resume_state(os.path.join(td, 'no-such-file.jsonl'), 'stub-model', 100000, 2.0, 6.0,
                                 root) == (None, [], set()),
                    'a path with no results file was read as a resume, so a fresh run would append', fails)
            # A real rerun gets its own scratch, as `run()` gives it, so this one does too.
            resume_scratch2 = os.path.join(td, 'resume-runs-2')
            os.makedirs(resume_scratch2)
            resumed = Results(resume_path, append=True)
            console = io.StringIO()
            with contextlib.redirect_stdout(console):
                run_matrix(root, resume_tasks,
                           [StubHarness(resume_name, 'fix', resume_scratch2, 'stub-model', server)],
                           server, resume_scratch2, timeout=120, transcripts=transcripts, results=resumed,
                           ctx=100000, skip_pairs=skip)
                resumed.end()
            resumed.close()
            said = console.getvalue()
            _assert('skipped (already measured)' in said,
                    'a resumed run did not announce the cell it skipped: %r' % said[-400:], fails)
            _assert(said.count('skipped (already measured)') == 1,
                    'a resumed run announced %d skips for 1 cell it held'
                    % said.count('skipped (already measured)'), fails)
            resumed_meta, resumed_records = load_results(resume_path)
            on_disk = [r for r in resumed_records if r['kind'] == 'attempt']
            _assert(resumed_meta['complete'], 'the resumed run did not finish its results file', fails)
            _assert(len(on_disk) == 2,
                    'the resumed file holds %d attempt(s), expected the kept one plus the retried cell'
                    % len(on_disk), fails)
            _assert([r['task'] for r in on_disk] == [t['id'] for t in resume_tasks],
                    'the kept attempt was rewritten or the resumed cell was written twice: %r'
                    % [r['task'] for r in on_disk], fails)
            skipped_dir = os.path.join(resume_scratch2, resume_name, resume_tasks[0]['id'])
            _assert(not os.path.exists(skipped_dir),
                    'the cell the file already held was copied and driven again (%s exists)' % skipped_dir, fails)
            _assert(os.path.isdir(os.path.join(resume_scratch2, resume_name, resume_tasks[1]['id'])),
                    'the cell the file had lost was not run on the resume', fails)
            _, resume_rows, _, resume_problems, _ = report_from_results(
                resume_path, os.path.join(td, 'resume.md'))
            _assert(resume_problems == [],
                    'the resumed file is not a complete comparison: %r' % resume_problems, fails)
            _assert(resume_rows[0]['first_run'] == 2 and resume_rows[0]['attempted'] == 2,
                    'the report from the resumed file counts first_run/attempted %r/%r, not 2/2'
                    % (resume_rows[0]['first_run'], resume_rows[0]['attempted']), fails)
            _assert(resume_rows[0]['version'] == 'stub (fix)',
                    'the arm row carries %r, not the version its attempts were measured under'
                    % (resume_rows[0]['version'],), fails)
            _assert(all(r.get('version') == 'stub (fix)'
                        for r in resumed_records if r.get('kind') == 'attempt'),
                    'an attempt record written by run_matrix does not carry the harness version it was measured '
                    'under: %r' % [r.get('version') for r in resumed_records
                                   if r.get('kind') == 'attempt'], fails)

            # A resumed run compares every requested harness's current version with the version recorded in the
            # results file: a same-version resume still skips what it measured, and a mismatch stops naming the
            # harness, both versions and the instruction to pass a new --results path.
            current_versions = {resume_name: 'stub (fix)'}
            same_meta, _, same_skip = resume_state(resume_path, 'stub-model', 100000, 2.0, 6.0, root,
                                                   current_versions=current_versions)
            _assert(same_meta is not None and same_skip == completed_pairs(resumed_records),
                    'a same-version resume did not keep the measured cells: %r' % (same_skip,), fails)
            with open(resume_path, encoding='utf-8') as fh:
                resume_lines = fh.readlines()
            version_path = os.path.join(td, 'resume-version-mismatch.jsonl')
            with open(version_path, 'w', encoding='utf-8', newline='\n') as fh:
                for line in resume_lines:
                    record = json.loads(line)
                    if record.get('harness') == resume_name and record.get('kind') in ('harness', 'attempt'):
                        record = dict(record, version='stub (old)')
                    fh.write(json.dumps(record, sort_keys=True) + '\n')
            try:
                resume_state(version_path, 'stub-model', 100000, 2.0, 6.0, root,
                             current_versions=current_versions)
                fails.append('a resumed run across a harness version change was accepted')
                version_message = ''
            except SystemExit as exc:
                version_message = str(exc)
            _assert(resume_name in version_message and 'stub (old)' in version_message
                    and 'stub (fix)' in version_message and '--results' in version_message,
                    'a harness version mismatch did not name the harness, both versions and a new --results path: %r'
                    % version_message, fails)

            # The report refuses a comparison whose attempts for one harness span more than one version, naming
            # the versions and writing no report; an arm row takes the version its attempts recorded even when a
            # harness record disagrees.
            mixed_path = os.path.join(td, 'report-mixed-versions.jsonl')
            changed_one = False
            with open(mixed_path, 'w', encoding='utf-8', newline='\n') as fh:
                for line in resume_lines:
                    record = json.loads(line)
                    if (not changed_one and record.get('kind') == 'attempt'
                            and record.get('harness') == resume_name
                            and record.get('task') == resume_tasks[1]['id']):
                        record = dict(record, version='stub (old)')
                        changed_one = True
                    fh.write(json.dumps(record, sort_keys=True) + '\n')
            _assert(changed_one, 'the mixed-version fixture changed no attempt', fails)
            mixed_out = os.path.join(td, 'report-mixed-versions.md')
            try:
                report_from_results(mixed_path, mixed_out)
                fails.append('--report printed a comparison spanning two harness versions')
                mixed_message = ''
            except SystemExit as exc:
                mixed_message = str(exc)
            _assert(resume_name in mixed_message and 'stub (old)' in mixed_message
                    and 'stub (fix)' in mixed_message,
                    'a report over two harness versions did not name the harness and both versions: %r'
                    % mixed_message, fails)
            _assert(not os.path.isfile(mixed_out),
                    'a report whose attempts span two harness versions was written', fails)
            proc = subprocess.run([sys.executable, os.path.abspath(__file__), '--report', mixed_path,
                                   '--out', mixed_out], capture_output=True, text=True, timeout=120)
            mixed_cli = (proc.stderr or '') + (proc.stdout or '')
            _assert(proc.returncode != 0 and resume_name in mixed_cli and 'stub (old)' in mixed_cli
                    and 'stub (fix)' in mixed_cli and not os.path.isfile(mixed_out),
                    '--report over two harness versions exited %d: %r'
                    % (proc.returncode, mixed_cli[-400:]), fails)
            stale_record_path = os.path.join(td, 'report-stale-record.jsonl')
            with open(stale_record_path, 'w', encoding='utf-8', newline='\n') as fh:
                for line in resume_lines:
                    record = json.loads(line)
                    if record.get('kind') == 'harness' and record.get('harness') == resume_name:
                        record = dict(record, version='stub (wrong)')
                    fh.write(json.dumps(record, sort_keys=True) + '\n')
            stale_meta, stale_records = load_results(stale_record_path)
            stale_rows, _ = rows_from_results(stale_meta, stale_records)
            _assert(stale_rows[0]['version'] == 'stub (fix)',
                    'an arm row reports %r from the harness record, not the version its attempts recorded'
                    % (stale_rows[0]['version'],), fails)

            # A cell is skipped only when the seed file it would run and the task definition it would measure both
            # match what is recorded. A corrected seed re-runs the cell and names `seed`; a changed acceptance
            # re-runs it and names `task definition`; the other, unchanged cell is still skipped.
            changed_task_spec = resume_tasks[0]
            unchanged_cell = (resume_name, resume_tasks[1]['id'], resume_tasks[1]['seed'])
            seed_file = os.path.join(root, 'tasks', changed_task_spec['id'], changed_task_spec['seed'])
            with open(seed_file, 'rb') as fh:
                seed_original = fh.read()
            seed_changed_path = os.path.join(td, 'resume-seed-changed.jsonl')
            shutil.copyfile(resume_path, seed_changed_path)
            seed_changed_scratch = os.path.join(td, 'resume-seed-changed-runs')
            os.makedirs(seed_changed_scratch)
            try:
                with open(seed_file, 'ab') as fh:
                    fh.write(b'\n# corrected after the first run\n')
                console = io.StringIO()
                with contextlib.redirect_stdout(console):
                    _, _, seed_skip = resume_state(seed_changed_path, 'stub-model', 100000, 2.0, 6.0, root)
                    seed_results = Results(seed_changed_path, append=True)
                    run_matrix(root, resume_tasks,
                               [StubHarness(resume_name, 'fix', seed_changed_scratch, 'stub-model', server)],
                               server, seed_changed_scratch, timeout=120, transcripts=transcripts,
                               results=seed_results, ctx=100000, skip_pairs=seed_skip)
                    seed_results.end()
                    seed_results.close()
                seed_said = console.getvalue()
                _assert(seed_skip == {unchanged_cell},
                        'a changed seed file still left %r in the skip set, not only the unchanged cell'
                        % (seed_skip,), fails)
                _assert('re-run: proof failed - seed digest differs' in seed_said,
                        'a changed seed file did not log the seed proof failure: %r' % seed_said[-500:], fails)
                _assert(seed_said.count('skipped (already measured)') == 1,
                        'the seed-changed resume announced %d skips for 1 unchanged cell: %r'
                        % (seed_said.count('skipped (already measured)'), seed_said[-500:]), fails)
                _assert(os.path.isdir(os.path.join(seed_changed_scratch, resume_name, changed_task_spec['id'])),
                        'the cell whose seed changed was not run on the resume', fails)
                _assert(not os.path.exists(os.path.join(seed_changed_scratch, resume_name,
                                                        resume_tasks[1]['id'])),
                        'the unchanged cell was copied and driven again on the seed-changed resume', fails)
                _, seed_records = load_results(seed_changed_path)
                seed_attempts = [r for r in seed_records if r['kind'] == 'attempt']
                last_seed_attempt = seed_attempts[-1]
                _assert((last_seed_attempt['task'], last_seed_attempt.get('seed_sha256'))
                        == (changed_task_spec['id'], file_sha256(seed_file)),
                        'the re-run attempt does not carry the corrected seed digest: %r'
                        % {k: last_seed_attempt.get(k) for k in ('task', 'seed_sha256')}, fails)
            finally:
                with open(seed_file, 'wb') as fh:
                    fh.write(seed_original)

            task_json = os.path.join(root, 'tasks', changed_task_spec['id'], 'task.json')
            with open(task_json, 'rb') as fh:
                task_original = fh.read()
            task_changed_path = os.path.join(td, 'resume-task-changed.jsonl')
            shutil.copyfile(resume_path, task_changed_path)
            task_changed_scratch = os.path.join(td, 'resume-task-changed-runs')
            os.makedirs(task_changed_scratch)
            try:
                changed_definition = json.loads(task_original.decode('utf-8'))
                changed_definition['acceptance'] = ['python', '-c', 'import sys; sys.exit(0)']
                with open(task_json, 'w', encoding='utf-8', newline='\n') as fh:
                    json.dump(changed_definition, fh, indent=2)
                current_tasks = load_tasks(root)
                current_changed = [t for t in current_tasks if t['id'] == changed_task_spec['id']][0]
                current_unchanged = [t for t in current_tasks if t['id'] == resume_tasks[1]['id']][0]
                console = io.StringIO()
                with contextlib.redirect_stdout(console):
                    _, _, definition_skip = resume_state(task_changed_path, 'stub-model', 100000, 2.0, 6.0,
                                                         root)
                    definition_results = Results(task_changed_path, append=True)
                    run_matrix(root, [current_changed, current_unchanged],
                               [StubHarness(resume_name, 'fix', task_changed_scratch, 'stub-model', server)],
                               server, task_changed_scratch, timeout=120, transcripts=transcripts,
                               results=definition_results, ctx=100000, skip_pairs=definition_skip)
                    definition_results.end()
                    definition_results.close()
                definition_said = console.getvalue()
                _assert(definition_skip == {unchanged_cell},
                        'a changed acceptance still left %r in the skip set, not only the unchanged cell'
                        % (definition_skip,), fails)
                _assert('re-run: proof failed - task definition digest differs' in definition_said,
                        'a changed acceptance did not log the task definition proof failure: %r'
                        % definition_said[-500:], fails)
                _assert(definition_said.count('skipped (already measured)') == 1,
                        'the task-definition-changed resume announced %d skips for 1 unchanged cell: %r'
                        % (definition_said.count('skipped (already measured)'), definition_said[-500:]), fails)
                _assert(os.path.isdir(os.path.join(task_changed_scratch, resume_name, current_changed['id'])),
                        'the cell whose acceptance changed was not run on the resume', fails)
                _assert(not os.path.exists(os.path.join(task_changed_scratch, resume_name,
                                                        current_unchanged['id'])),
                        'the unchanged cell was copied and driven again on the task-changed resume', fails)
            finally:
                with open(task_json, 'wb') as fh:
                    fh.write(task_original)

            # A cell whose only attempt is `refused:` was never measured, so a resumed run retries it - and the
            # report counts that cell once, from the latest generation rather than the refusal plus the retry.
            refused_file = os.path.join(td, 'resume-refused.jsonl')
            refused_scratch = os.path.join(td, 'resume-refused-runs')
            os.makedirs(refused_scratch)
            refused_name = 'stub-resume-refused'
            refused_task = resume_tasks[0]
            refused_meta = dict(meta, tasks=[refused_task['id']], harnesses=[refused_name],
                                scratch=refused_scratch)
            refused_seed_sha = file_sha256(os.path.join(root, 'tasks', refused_task['id'],
                                                        refused_task['seed']))
            refused_seed = Results(refused_file)
            write_run_header(refused_seed, refused_meta)
            refused_seed.write({'kind': 'harness', 'harness': refused_name, 'version': 'stub (fix)',
                                'unavailable': None})
            refused_seed.attempt(harness=refused_name, task=refused_task['id'], seed=refused_task['seed'],
                                 seed_sha256=refused_seed_sha, task_sha256=task_sha256(refused_task), session=1,
                                 prompt_tokens=10, tokenizer='tokenizer',
                                 outcome='refused: prompt 10 > ctx 8',
                                 tokens={'in': 0, 'out': 0}, seconds=0.0, changed=False, acceptance_rc=None)
            refused_seed.close()
            refused_meta, refused_records = load_results(refused_file)
            _assert(not refused_meta['complete'], 'a refused-only file reads as complete', fails)
            _assert(completed_pairs(refused_records) == set(),
                    'a cell whose only attempt was refused was treated as measured', fails)
            refused_append = Results(refused_file, append=True)
            run_matrix(root, tasks[:1],
                       [StubHarness(refused_name, 'fix', refused_scratch, 'stub-model', server)],
                       server, refused_scratch, timeout=120, transcripts=transcripts, results=refused_append,
                       ctx=100000, skip_pairs=completed_pairs(refused_records))
            refused_append.end()
            refused_append.close()
            refused_meta, refused_records = load_results(refused_file)
            refused_attempts = [r for r in refused_records if r['kind'] == 'attempt']
            _assert([str(r['outcome']) for r in refused_attempts] == ['refused: prompt 10 > ctx 8', 'passed'],
                    'the refused cell was not retried after the refusal: %r'
                    % [r['outcome'] for r in refused_attempts], fails)
            _, refused_rows, _, refused_problems, _ = report_from_results(
                refused_file, os.path.join(td, 'resume-refused.md'))
            _assert(refused_problems == [],
                    'the retried file is not a complete comparison: %r' % refused_problems, fails)
            _assert(refused_rows[0]['per_task'][refused_task['id']] == 'first_run',
                    'the retried cell reads %r, not first_run'
                    % refused_rows[0]['per_task'][refused_task['id']], fails)
            _assert(refused_rows[0]['sessions'] == 1 and refused_rows[0]['first_run'] == 1,
                    'the report counted the retried cell twice: sessions=%r first_run=%r'
                    % (refused_rows[0]['sessions'], refused_rows[0]['first_run']), fails)

            # A fresh run - a path with no results file - still truncates and completes. Resume is a property of
            # the path, not a default that would let a stale file leak into a run that never measured it.
            fresh_path = os.path.join(td, 'fresh.jsonl')
            with open(fresh_path, 'w', encoding='utf-8', newline='\n') as fh:
                fh.write('stale line that is not a results record\n')
            fresh = Results(fresh_path)
            fresh_meta = dict(meta, tasks=[resume_tasks[0]['id']], harnesses=['stub-fresh'],
                              scratch=resume_scratch)
            write_run_header(fresh, fresh_meta)
            run_matrix(root, tasks[:1],
                       [StubHarness('stub-fresh', 'fix', resume_scratch, 'stub-model', server)],
                       server, resume_scratch, timeout=120, transcripts=transcripts, results=fresh,
                       ctx=100000)
            fresh.end()
            fresh.close()
            with open(fresh_path, encoding='utf-8') as fh:
                fresh_text = fh.read()
            _assert('stale line' not in fresh_text,
                    'a fresh run appended to a file instead of replacing it', fails)
            fresh_loaded, fresh_records = load_results(fresh_path)
            _assert(fresh_loaded['complete']
                    and any(r['kind'] == 'attempt' for r in fresh_records),
                    'a fresh run did not write a complete results file', fails)

            # The prompt is built FROM the copy. Measured 2026-12-06: run_matrix built it on a path that did not
            # exist yet and reused it for the first session of every arm, so the plain control was sent an empty file
            # list for 12 tasks - 0/12 that said nothing about the model. This probe records how much existed at the
            # moment the prompt was made.
            seen_at_prompt = []

            class OrderProbe(StubHarness):
                def prompt(self, task, copy, session, hint=None):
                    seen_at_prompt.append(len(os.listdir(copy)) if os.path.isdir(copy) else -1)
                    return super().prompt(task, copy, session, hint)

            order_results = Results(os.path.join(td, 'order.jsonl'))
            write_run_header(order_results, dict(meta, tasks=[tasks[0]['id']], harnesses=['stub-order'],
                                                 ctx=100000, scratch=scratch))
            run_matrix(root, tasks[:1], [OrderProbe('stub-order', 'fix', scratch, 'stub-model', server)],
                       server, scratch, timeout=120, transcripts=transcripts, results=order_results, ctx=100000)
            order_results.end()
            order_results.close()
            _assert(seen_at_prompt and seen_at_prompt[0] > 0,
                    'the first session prompt was built before the repository copy existed (%r entries): a tool-less '
                    'arm is asked to repair a file it was never shown' % (seen_at_prompt[:1],), fails)

            receipts = []
            for name in by:
                path = os.path.join(scratch, name, tasks[0]['id'], 'receipts.jsonl')
                if os.path.isfile(path):
                    with open(path, encoding='utf-8') as fh:
                        receipts.extend(json.loads(line) for line in fh if line.strip())
            _assert(any(tasks[0]['title'] in r['prompt'] for r in receipts),
                    'no session prompt carried the task title - the pipeline is not feeding the task text', fails)
            _assert(any('Your previous attempt failed' in r['prompt'] for r in receipts),
                    'no second session carried the failing gate output - the assisted pass is not assisted', fails)
            idle_task = by['stub-idle']['per_task'][tasks[0]['id']]
            _assert(idle_task == 'failed (no attempt)',
                    'a session that changed nothing was reported as %r, so a second session may not be skipped'
                    % idle_task, fails)
            # A seeded task is still scored after an edit under tasks/: the tasks-gate fixture lives there, the
            # canonical fix removes it, and the arm copy never held a fix.py to copy from. The idle copy still
            # carries the seeded fixture and still holds no fix.py after seeding.
            seeded_gate = 'tasks-gate-missing-seed'
            idle_root = os.path.join(scratch, 'stub-idle', seeded_gate, 'repo')
            idle_fixes = [os.path.relpath(os.path.join(base, name), idle_root).replace(os.sep, '/')
                          for base, _, files in os.walk(idle_root) for name in files
                          if name == REFERENCE_FIX_NAME]
            _assert(idle_fixes == [],
                    'a seeded arm copy holds fix.py file(s): %r' % idle_fixes[:5], fails)
            _assert(os.path.isdir(os.path.join(idle_root, 'tasks', 'seed-fixture-no-seed')),
                    'the seed did not plant the tasks/ fixture the acceptance needs', fails)
            _assert(by['stub-first']['per_task'].get(seeded_gate) == 'first_run',
                    'a seeded task edited under tasks/ was not scored first_run: %r'
                    % by['stub-first']['per_task'].get(seeded_gate), fails)
            _assert(not os.path.exists(os.path.join(
                        scratch, 'stub-first', seeded_gate, 'repo', 'tasks', 'seed-fixture-no-seed')),
                    'the canonical fix from the copy did not remove the seeded fixture under tasks/', fails)

            # The report must refuse rather than print a comparison it cannot fill.
            broken = [dict(by['stub-first'], harness='stub-broken', tokens_in=None, cost_usd=None,
                           unavailable=None)]
            problems = report_complete(broken)
            _assert(any('cost_usd' in p for p in problems),
                    'a row with no token counters was accepted as complete', fails)
            broken_text = render_report(meta, broken, tasks, 2.0, 6.0)
            _assert('unavailable (no token counters)' in broken_text,
                    'the incomplete cell is not named in the report', fails)

            # Time and tokens per solved task, from the attempts on disk. Two arms: one solves its task at the first
            # session, the other only at its second, and each also fails a task nobody solved - so the failed
            # attempts are exactly the spend that must stay in the numerator. The arithmetic is asserted with the
            # numbers a reader can redo by hand, not against the code's own output.
            per_path = os.path.join(td, 'per-solved.jsonl')
            per_tasks = ['solved-at-once', 'solved-on-second', 'never-solved']
            per_meta = dict(meta, tasks=per_tasks, harnesses=['stub-atonce', 'stub-onsecond'], scratch=scratch)
            per = Results(per_path)
            write_run_header(per, per_meta)
            for name in ('stub-atonce', 'stub-onsecond'):
                per.write({'kind': 'harness', 'harness': name, 'version': 'stub (fix)', 'unavailable': None})
            # 120 s of a pass, plus 30 s on a task that never passed.
            per.attempt(harness='stub-atonce', task='solved-at-once', seed='seed.py', seed_sha256='0' * 64,
                        session=1, outcome='passed', tokens={'in': 1000, 'out': 500}, seconds=120.0,
                        changed=True, acceptance_rc=0)
            per.attempt(harness='stub-atonce', task='never-solved', seed='seed.py', seed_sha256='0' * 64,
                        session=1, outcome='failed', tokens={'in': 300, 'out': 100}, seconds=30.0,
                        changed=False, acceptance_rc=1)
            # A failed first session (60 s, 400/100) and the second-session pass (180 s, 600/300).
            per.attempt(harness='stub-onsecond', task='solved-on-second', seed='seed.py',
                        seed_sha256='0' * 64, session=1, outcome='failed', tokens={'in': 400, 'out': 100},
                        seconds=60.0, changed=False, acceptance_rc=1)
            per.attempt(harness='stub-onsecond', task='solved-on-second', seed='seed.py',
                        seed_sha256='0' * 64, session=2, outcome='passed', tokens={'in': 600, 'out': 300},
                        seconds=180.0, changed=True, acceptance_rc=0)
            per.end()
            per.close()
            per_loaded, per_records = load_results(per_path)
            per_rows, per_task_list = rows_from_results(per_loaded, per_records)
            per_by = {row['harness']: row for row in per_rows}
            atonce, onsecond = per_by['stub-atonce'], per_by['stub-onsecond']
            _assert(atonce['solved'] == 1 and abs(atonce['minutes'] - 2.5) < 1e-9,
                    'per-solved: the one-attempt arm reads solved/minutes %r/%r, not 1/2.5'
                    % (atonce.get('solved'), atonce.get('minutes')), fails)
            _assert(atonce['minutes_per_solved'] is not None
                    and abs(atonce['minutes_per_solved'] - 2.5) < 1e-9,
                    'per-solved: time per solved task is %r, not 2.5 min (150 s over one solve)'
                    % (atonce.get('minutes_per_solved'),), fails)
            _assert(atonce['tokens_per_solved'] is not None
                    and abs(atonce['tokens_per_solved'] - 1900.0) < 1e-9,
                    'per-solved: tokens per solved task are %r, not 1900 (1300 in + 600 out)'
                    % (atonce.get('tokens_per_solved'),), fails)
            _assert(onsecond['solved'] == 1 and abs(onsecond['minutes'] - 4.0) < 1e-9,
                    'per-solved: the second-session arm reads solved/minutes %r/%r, not 1/4.0'
                    % (onsecond.get('solved'), onsecond.get('minutes')), fails)
            _assert(onsecond['minutes_per_solved'] is not None
                    and abs(onsecond['minutes_per_solved'] - 4.0) < 1e-9,
                    'per-solved: an arm solved only at its second session reads %r min/solved, not 4.0 '
                    '(240 s over one solve, retry included)' % (onsecond.get('minutes_per_solved'),), fails)
            _assert(onsecond['tokens_per_solved'] is not None
                    and abs(onsecond['tokens_per_solved'] - 1400.0) < 1e-9,
                    'per-solved: the retried arm reads %r tokens/solved, not 1400 (1000 in + 400 out over both '
                    'sessions)' % (onsecond.get('tokens_per_solved'),), fails)
            _assert(cell(atonce, 'minutes_per_solved', len(per_tasks)) == '2.50'
                    and cell(atonce, 'tokens_per_solved', len(per_tasks)) == '1900',
                    'per-solved: the one-attempt row cells are %r/%r, not 2.50/1900'
                    % (cell(atonce, 'minutes_per_solved', len(per_tasks)),
                       cell(atonce, 'tokens_per_solved', len(per_tasks))), fails)
            _assert(cell(dict(by['stub-first'], assisted=0), 'minutes_per_solved', len(tasks))
                    == 'unavailable (0 solved)',
                    'per-solved: an arm that solved nothing did not say so', fails)
            _, _, _, per_problems, per_report = report_from_results(
                per_path, os.path.join(td, 'per-solved.md'))
            _assert(per_problems == [],
                    'per-solved: a complete stub file was reported incomplete: %r' % per_problems, fails)
            with open(per_report, encoding='utf-8') as fh:
                per_text = fh.read()
            _assert('| harness | version | attempted | first_run | assisted | minutes | min/solved task | '
                    'cost_usd | tokens in/out | tokens/solved task | steps | interruptions_per_task | '
                    'review_minutes | cost_per_gate | bugs_reported | bugs_verified | bugs_left | '
                    'reported_vs_verified |' in per_text,
                    'per-solved: the table header does not name the per-solved units', fails)
            atonce_line = next((line for line in per_text.splitlines() if line.startswith('| stub-atonce |')), '')
            onsecond_line = next((line for line in per_text.splitlines() if line.startswith('| stub-onsecond |')),
                                 '')
            _assert('2.50' in atonce_line and '1900' in atonce_line,
                    'per-solved: the one-attempt report line does not carry 2.50 min and 1900 tokens: %r'
                    % atonce_line, fails)
            _assert('4.00' in onsecond_line and '1400' in onsecond_line,
                    'per-solved: the second-session report line does not carry 4.00 min and 1400 tokens: %r'
                    % onsecond_line, fails)
            # The acceptance's own surface: `--report` alone prints the two ratios from that file.
            per_cli = os.path.join(td, 'per-solved-cli.md')
            proc = subprocess.run([sys.executable, os.path.abspath(__file__), '--report', per_path,
                                   '--out', per_cli], capture_output=True, text=True, timeout=120)
            _assert(proc.returncode == 0,
                    'per-solved: --report on the stub file exited %d: %s'
                    % (proc.returncode, (proc.stderr or proc.stdout or '')[-400:]), fails)
            if os.path.isfile(per_cli):
                with open(per_cli, encoding='utf-8') as fh:
                    cli_per_text = fh.read()
                _assert('min/solved task' in cli_per_text and 'tokens/solved task' in cli_per_text,
                        'per-solved: the CLI report does not name the per-solved units', fails)
                _assert('2.50' in cli_per_text and '1900' in cli_per_text
                        and '4.00' in cli_per_text and '1400' in cli_per_text,
                        'per-solved: the CLI report does not carry both arms\' ratios', fails)
            else:
                fails.append('per-solved: --report wrote no report')

            # The plain arm: one minimal session loop per task, its row in the same results file, and the report
            # naming it as the control. The stub model answers with prose and no file block, so first_run is 0 -
            # exactly what a bare model with no scaffold can do here, and the row records the one session it ran.
            plain_scratch = os.path.join(td, 'plain-runs')
            os.makedirs(plain_scratch)
            plain_path = os.path.join(td, 'plain.jsonl')
            plain_meta = dict(meta, tasks=[tasks[0]['id']], harnesses=[PLAIN_NAME], scratch=plain_scratch)
            plain_requests = server.count()
            plain_results = Results(plain_path)
            write_run_header(plain_results, plain_meta)
            plain_rows, _ = run_matrix(root, tasks[:1],
                                       [PlainHarness(PLAIN_NAME, plain_scratch, 'stub-model', server)],
                                       server, plain_scratch, timeout=120, transcripts=transcripts,
                                       results=plain_results, ctx=100000)
            plain_results.end()
            plain_results.close()
            prow = plain_rows[0]
            _assert(prow['sessions'] == 1,
                    'the plain arm ran %d session(s) for one task, not the one minimal loop' % prow['sessions'],
                    fails)
            _assert(server.count() - plain_requests == 2,
                    'the plain arm made %d request(s) for one task - expected the canary plus exactly one session'
                    % (server.count() - plain_requests), fails)
            _assert(prow['first_run'] == 0 and prow['assisted'] == 0,
                    'the plain arm scored %r/%r against a stub that returns no file blocks'
                    % (prow['first_run'], prow['assisted']), fails)
            _, plain_file_rows, _, plain_problems, _ = report_from_results(
                plain_path, os.path.join(td, 'plain.md'))
            with open(os.path.join(td, 'plain.md'), encoding='utf-8') as fh:
                plain_text = fh.read()
            _assert('one minimal session loop' in plain_text,
                    'the report does not name the plain arm as one minimal session loop', fails)
            _assert('no second session' not in plain_text,
                    'the report still claims the plain arm gets no second session, which it was given', fails)
            _assert('`plain` is the control' in plain_text,
                    'the report does not name `plain` as the control', fails)
            _assert('\n## Ranking refused\n' in plain_text,
                    'a run that measures only the plain arm was given a ranking', fails)
            _assert(plain_problems == [],
                    'a complete plain-only baseline was reported incomplete: %r' % plain_problems, fails)
            plain_loaded, plain_records = load_results(plain_path)
            plain_attempts = [r for r in plain_records if r['kind'] == 'attempt']
            _assert(len(plain_attempts) == 1 and plain_attempts[0]['harness'] == PLAIN_NAME
                    and plain_attempts[0]['session'] == 1,
                    'the plain arm did not write exactly one session-1 attempt to results.jsonl: %r'
                    % plain_attempts, fails)
            _assert(plain_loaded['harnesses'] == [PLAIN_NAME],
                    'the results file does not carry the plain arm as a harness row', fails)

            # What the plain loop does with a reply: it writes exactly the whole-file blocks the model returned,
            # and a path that would leave the copy is refused rather than followed. The stub model's prose has no
            # block, so this is proven against a server that answers with one.
            block_reply = ('<file path="docs/PLAIN.md">\nblock applied\n</file>\n'
                           '<file path="tasks/PLAIN-TASK-EDIT.md">\ntasks edit applied\n</file>')

            class BlockHandler(BaseHTTPRequestHandler):
                def log_message(self, fmt, *args):
                    pass

                def do_POST(self):
                    length = int(self.headers.get('Content-Length') or 0)
                    sent = self.rfile.read(length).decode('utf-8', 'replace') if length else ''
                    if 'TRAVERSAL' in sent:
                        text = '<file path="../outside.txt">\nno\n</file>'
                    else:
                        text = block_reply
                    data = json.dumps({'choices': [{'index': 0, 'finish_reason': 'stop',
                                                    'message': {'role': 'assistant', 'content': text}}]}).encode()
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json')
                    self.send_header('Content-Length', str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)

            block_httpd = ThreadingHTTPServer(('127.0.0.1', 0), BlockHandler)
            threading.Thread(target=block_httpd.serve_forever, daemon=True).start()
            try:
                apply_copy = os.path.join(td, 'plain-apply')
                os.makedirs(os.path.join(apply_copy, 'docs'))
                script = os.path.join(plain_scratch, 'harness-' + PLAIN_NAME, 'plain-arm.py')
                apply_env = dict(os.environ, PLAIN_MODEL='stub-model',
                                 PLAIN_BASE='http://127.0.0.1:%d/v1' % block_httpd.server_address[1])
                rc, out, _ = run_argv([sys.executable, script, 'Make the acceptance pass.'], apply_copy,
                                      timeout=60, env=apply_env)
                applied_path = os.path.join(apply_copy, 'docs', 'PLAIN.md')
                _assert(rc == 0 and 'applied 2 file block(s)' in out,
                        'the plain arm did not apply the reply\'s file blocks: rc=%r %r' % (rc, out), fails)
                with open(applied_path, encoding='utf-8', errors='replace') as fh:
                    _assert(fh.read() == 'block applied\n',
                            'the plain arm wrote different content than the block it was given', fails)
                tasks_edit_path = os.path.join(apply_copy, 'tasks', 'PLAIN-TASK-EDIT.md')
                _assert(os.path.isfile(tasks_edit_path),
                        'the plain arm did not apply a file block under tasks/', fails)
                if os.path.isfile(tasks_edit_path):
                    with open(tasks_edit_path, encoding='utf-8', errors='replace') as fh:
                        _assert(fh.read() == 'tasks edit applied\n',
                                'the plain arm wrote a different tasks/ edit than its block', fails)
                rc, out, _ = run_argv([sys.executable, script, 'TRAVERSAL'], apply_copy, timeout=60,
                                      env=apply_env)
                _assert(rc == 0 and 'applied 0 file block(s)' in out
                        and 'refused a path outside the copy' in out,
                        'the plain arm followed a path outside the copy: rc=%r %r' % (rc, out), fails)
                _assert(not os.path.isfile(os.path.join(td, 'outside.txt')),
                        'the plain arm wrote outside the repository copy', fails)
            finally:
                block_httpd.shutdown()
                block_httpd.server_close()

            # The ranking gate, proven from results files alone: a stub plain arm that ties the best harness is
            # refused with both numbers named, and a comparison that clears it is accepted and ordered.
            def write_stub_comparison(path, specs):
                rmeta = dict(meta, tasks=[tasks[0]['id']], harnesses=[name for name, _ in specs],
                             scratch=scratch)
                out = Results(path)
                write_run_header(out, rmeta)
                for name, passed in specs:
                    out.write({'kind': 'harness', 'harness': name,
                               'version': 'stub plain arm' if name == PLAIN_NAME else 'stub (fix)',
                               'unavailable': None})
                    out.attempt(harness=name, task=tasks[0]['id'], seed=tasks[0]['seed'],
                                seed_sha256='0' * 64, session=1, prompt_tokens=10, tokenizer='tokenizer',
                                outcome='passed' if passed else 'failed', tokens={'in': 10, 'out': 5},
                                seconds=0.1, changed=passed, acceptance_rc=0 if passed else 1)
                out.end()
                out.close()
                return path

            tie_path = write_stub_comparison(os.path.join(td, 'ranking-tie.jsonl'),
                                             [(PLAIN_NAME, True), ('stub-best', True)])
            tie_meta, tie_records = load_results(tie_path)
            tie_rows, tie_tasks = rows_from_results(tie_meta, tie_records)
            tie_decision = ranking(tie_rows, len(tie_tasks))
            _assert(tie_decision['status'] == 'refused',
                    'a plain arm tying the best harness was ranked: %r' % tie_decision, fails)
            _assert('`stub-best`, scored 1/1 first_run against the plain arm\'s 1/1'
                    in tie_decision['reason'],
                    'the refusal does not name the best harness and both numbers: %r'
                    % tie_decision['reason'], fails)
            _assert('not separated' in tie_decision['reason'],
                    'the tie refusal does not say not separated: %r' % tie_decision['reason'], fails)
            _, _, _, tie_problems, tie_out = report_from_results(
                tie_path, os.path.join(td, 'ranking-tie.md'))
            with open(tie_out, encoding='utf-8') as fh:
                tie_text = fh.read()
            _assert(any(p.startswith('ranking refused') for p in tie_problems),
                    'a tie with the plain arm exited as a usable comparison: %r' % tie_problems, fails)
            _assert('\n## Ranking refused\n' in tie_text and '\n## Ranking\n' not in tie_text,
                    'the tie report presents a ranking', fails)

            # Stub count fixtures for the interval gate, built from the 12-task set.
            def write_count_comparison(path, specs):
                rmeta = dict(meta, tasks=[t['id'] for t in tasks], harnesses=[name for name, _ in specs],
                             scratch=scratch)
                out = Results(path)
                write_run_header(out, rmeta)
                for name, passed_count in specs:
                    out.write({'kind': 'harness', 'harness': name,
                               'version': 'stub plain arm' if name == PLAIN_NAME else 'stub (fix)',
                               'unavailable': None})
                    for index, task in enumerate(tasks):
                        passed = index < passed_count
                        out.attempt(harness=name, task=task['id'], seed=task['seed'],
                                    seed_sha256='0' * 64, session=1, prompt_tokens=10, tokenizer='tokenizer',
                                    outcome='passed' if passed else 'failed', tokens={'in': 10, 'out': 5},
                                    seconds=0.1, changed=passed, acceptance_rc=0 if passed else 1)
                out.end()
                out.close()
                return path

            _assert(len(tasks) == 12,
                    'the interval selftest expects the 12-task set, found %d task(s)' % len(tasks), fails)
            total = len(tasks)
            clear_path = write_count_comparison(
                os.path.join(td, 'ranking-clear.jsonl'),
                [(PLAIN_NAME, 0), ('stub-best', total), ('stub-second', 8)])
            clear_meta, clear_records = load_results(clear_path)
            clear_rows, clear_tasks = rows_from_results(clear_meta, clear_records)
            clear_decision = ranking(clear_rows, len(clear_tasks))
            _assert(clear_decision['status'] == 'ranked',
                    'a harness whose difference interval excluded zero was refused: %r' % clear_decision, fails)
            _assert([row['harness'] for row in clear_decision['ranked']] == ['stub-best', 'stub-second'],
                    'the ranking is not ordered by first_run: %r'
                    % [row['harness'] for row in clear_decision['ranked']], fails)
            _, _, _, clear_problems, clear_out = report_from_results(
                clear_path, os.path.join(td, 'ranking-clear.md'))
            with open(clear_out, encoding='utf-8') as fh:
                clear_text = fh.read()
            _assert(clear_problems == [],
                    'a comparison that clears the plain arm was reported as incomplete: %r' % clear_problems,
                    fails)
            _assert('\n## Ranking\n' in clear_text and 'Ranking refused' not in clear_text,
                    'the clearing report does not present the ranking it earned', fails)
            _assert('a lead of %d task(s)' % total in clear_text,
                    'the ranking does not state the margin over the plain arm', fails)
            _assert('95% CI for the difference' in clear_text,
                    'the ranking does not state the interval for the difference', fails)
            _assert('1. `stub-best`' in clear_text and '2. `stub-second`' in clear_text,
                    'the ranking is not presented in order', fails)

            # 12/12 against 6/12 of 12: the difference interval includes zero and the report says not separated.
            unseparated_path = write_count_comparison(
                os.path.join(td, 'ranking-unseparated.jsonl'),
                [(PLAIN_NAME, total // 2), ('stub-best', total)])
            unsep_meta, unsep_records = load_results(unseparated_path)
            unsep_rows, unsep_tasks = rows_from_results(unsep_meta, unsep_records)
            unsep_decision = ranking(unsep_rows, len(unsep_tasks))
            _assert(unsep_decision['status'] == 'refused'
                    and 'not separated' in unsep_decision['reason'],
                    '12/12 against 6/12 of 12 was ranked or not called not separated: %r'
                    % unsep_decision, fails)
            unsep_best = unsep_decision['best']
            _assert(unsep_best['lead_low'] is not None
                    and unsep_best['lead_low'] <= 0.0 <= unsep_best['lead_high'],
                    'the 12/12 vs 6/12 difference interval does not include zero: %r'
                    % ((unsep_best.get('lead_low'), unsep_best.get('lead_high')),), fails)
            _, _, _, _, unsep_out = report_from_results(
                unseparated_path, os.path.join(td, 'ranking-unseparated.md'))
            with open(unsep_out, encoding='utf-8') as fh:
                unsep_text = fh.read()
            _assert('\n## Ranking refused\n' in unsep_text
                    and '\n## Ranking\n' not in unsep_text
                    and 'not separated' in unsep_text,
                    'the 12/12 vs 6/12 report does not say not separated instead of a rank', fails)
            _assert('%d/%d (95%% CI ' % (total, total) in unsep_text
                    and '%d/%d (95%% CI ' % (total // 2, total) in unsep_text,
                    'the report table is missing the per-arm 95%% intervals for 12/12 and 6/12', fails)

            # 12/12 against 0/12 of 12: the difference interval excludes zero and the report ranks.
            separated_path = write_count_comparison(
                os.path.join(td, 'ranking-separated.jsonl'),
                [(PLAIN_NAME, 0), ('stub-best', total)])
            sep_meta, sep_records = load_results(separated_path)
            sep_rows, sep_tasks = rows_from_results(sep_meta, sep_records)
            sep_decision = ranking(sep_rows, len(sep_tasks))
            _assert(sep_decision['status'] == 'ranked',
                    '12/12 against 0/12 of 12 was not ranked: %r' % sep_decision, fails)
            sep_best = sep_decision['best']
            _assert(sep_best['lead_low'] is not None and sep_best['lead_low'] > 0.0
                    and sep_best['lead_high'] is not None and sep_best['lead_high'] > 0.0,
                    'the 12/12 vs 0/12 difference interval does not exclude zero: %r'
                    % ((sep_best.get('lead_low'), sep_best.get('lead_high')),), fails)
            _, _, _, _, sep_out = report_from_results(
                separated_path, os.path.join(td, 'ranking-separated.md'))
            with open(sep_out, encoding='utf-8') as fh:
                sep_text = fh.read()
            _assert('\n## Ranking\n' in sep_text and 'not separated' not in sep_text,
                    'the 12/12 vs 0/12 report does not present the separated ranking', fails)
            _assert('95% CI for the difference' in sep_text,
                    'the separated report is missing the 95% CI for the difference', fails)

            # A pair is ranked over the tasks both arms attempted and scored, and says how many that is.
            # Measured 2026-12-06f: codex 7/9 against plain 7/12 ranked on two different denominators. The stub
            # below stands at 9/9 against a plain 2/12, sharing 9 scored tasks - plain's 2 passes are outside
            # that common set, so on the shared tasks it is 0/9 against 9/9, a difference whose 95% interval
            # excludes zero. A third arm shares only 5 scored tasks of 12 and must be dropped as `too few common
            # tasks`, not ranked.
            def write_task_comparison(path, arms):
                cmp_tasks = [t['id'] for t in tasks]
                rmeta = dict(meta, tasks=cmp_tasks, harnesses=[name for name, _ in arms], scratch=scratch)
                out = Results(path)
                write_run_header(out, rmeta)
                for name, outcomes in arms:
                    out.write({'kind': 'harness', 'harness': name,
                               'version': 'stub plain arm' if name == PLAIN_NAME else 'stub (fix)',
                               'unavailable': None})
                    for task in tasks:
                        value = outcomes.get(task['id'])
                        if value is None:
                            continue
                        if value == 'refused':
                            out.attempt(harness=name, task=task['id'], seed=task['seed'],
                                        seed_sha256='0' * 64, session=1, prompt_tokens=10,
                                        tokenizer='tokenizer', outcome='refused: prompt 10 > ctx 8',
                                        tokens={'in': 0, 'out': 0}, seconds=0.0, changed=False,
                                        acceptance_rc=None)
                        else:
                            passed = value == 'passed'
                            out.attempt(harness=name, task=task['id'], seed=task['seed'],
                                        seed_sha256='0' * 64, session=1, prompt_tokens=10,
                                        tokenizer='tokenizer', outcome='passed' if passed else 'failed',
                                        tokens={'in': 10, 'out': 5}, seconds=0.1, changed=True,
                                        acceptance_rc=0 if passed else 1)
                out.end()
                out.close()
                return path

            ids = [t['id'] for t in tasks]
            common9 = ids[3:]
            plain_outcomes = {ids[0]: 'passed', ids[1]: 'passed', ids[2]: 'failed'}
            for tid in common9:
                plain_outcomes[tid] = 'failed'
            best_outcomes = {tid: 'passed' for tid in common9}
            small_outcomes = {tid: 'passed' for tid in ids[:5]}
            small_outcomes[ids[5]] = 'refused'
            common_path = write_task_comparison(
                os.path.join(td, 'ranking-common.jsonl'),
                [(PLAIN_NAME, plain_outcomes), ('stub-nine', best_outcomes), ('stub-small', small_outcomes)])
            common_meta, common_records = load_results(common_path)
            common_rows, common_tasks = rows_from_results(common_meta, common_records)
            _assert(len(common_tasks) == 12, 'the common-task fixture holds %d tasks, not 12'
                    % len(common_tasks), fails)
            common_by = {row['harness']: row for row in common_rows}
            _assert(common_by[PLAIN_NAME]['first_run'] == 2
                    and common_by['stub-nine']['first_run'] == 9
                    and common_by['stub-nine']['attempted'] == 9,
                    'the fixture arms read plain %r/%r and stub-nine %r/%r, not 2/12 and 9/9'
                    % (common_by[PLAIN_NAME]['first_run'], common_by[PLAIN_NAME]['attempted'],
                       common_by['stub-nine']['first_run'], common_by['stub-nine']['attempted']), fails)
            common_decision = ranking(common_rows, len(common_tasks))
            _assert(common_decision['status'] == 'ranked',
                    '9/9 against 0/9 on 9 common tasks was not ranked: %r' % common_decision, fails)
            _assert([pair['harness'] for pair in common_decision['ranked']] == ['stub-nine'],
                    'the ranked pairs are %r, not only stub-nine'
                    % [pair['harness'] for pair in common_decision['ranked']], fails)
            top = common_decision['ranked'][0]
            _assert(top['common'] == 9 and top['first_run'] == 9 and top['plain_first_run'] == 0,
                    'the pair was not scored on the 9 common tasks (common=%r first=%r plain=%r)'
                    % (top['common'], top['first_run'], top['plain_first_run']), fails)
            _assert([pair['harness'] for pair in common_decision['dropped']] == ['stub-small']
                    and 'too few common tasks' in common_decision['dropped'][0]['reason'],
                    'the pair with 5 common tasks was not dropped as too few common tasks: %r'
                    % common_decision['dropped'], fails)
            _, _, _, common_problems, common_out = report_from_results(
                common_path, os.path.join(td, 'ranking-common.md'))
            with open(common_out, encoding='utf-8') as fh:
                common_text = fh.read()
            _assert(any(row['harness'] == 'stub-small' for row in common_rows), 'fixture lost the small arm', fails)
            _assert('\n## Ranking\n' in common_text and 'over 9 common task(s)' in common_text,
                    'the report does not print the 9 common tasks beside the pair', fails)
            _assert('first_run 9/9' in common_text and 'over 9 common task(s)' in common_text,
                    'the ranked pair does not show its rate over the common tasks', fails)
            _assert('95% CI for the difference' in common_text,
                    'the common-task ranking does not show the difference interval', fails)
            _assert('too few common tasks' in common_text and '5 of 12' in common_text,
                    'the dropped pair is not reported as too few common tasks (5 of 12)', fails)
            small_task = ids[5]
            small_line = next((line for line in common_text.splitlines()
                               if line.startswith('| %s |' % small_task)), '')
            _assert(small_line.rstrip().endswith('| not scored |'),
                    'a refused cell is not marked `not scored` in the per-task table: %r' % small_line, fails)
            never_task = ids[6]
            never_line = next((line for line in common_text.splitlines()
                               if line.startswith('| %s |' % never_task)), '')
            _assert(never_line.rstrip().endswith('| not scored |'),
                    'a cell never attempted is not marked `not scored` in the per-task table: %r'
                    % never_line, fails)
            _assert(not any('stub-small' in p for p in common_problems),
                    'stub-small was reported as a ranked problem: %r' % common_problems, fails)

            # The same 5 common tasks of 12 alone with the plain arm: no pair is ranked and the report says why.
            small_path = write_task_comparison(
                os.path.join(td, 'ranking-too-few.jsonl'),
                [(PLAIN_NAME, plain_outcomes), ('stub-small', small_outcomes)])
            small_meta, small_records = load_results(small_path)
            small_rows, small_tasks = rows_from_results(small_meta, small_records)
            small_decision = ranking(small_rows, len(small_tasks))
            _assert(small_decision['status'] == 'refused' and small_decision['ranked'] == [],
                    'a pair with 5 common tasks out of 12 was ranked: %r' % small_decision, fails)
            _assert('too few common tasks' in small_decision['reason']
                    and '5 of 12' in small_decision['reason'],
                    'the refusal does not say too few common tasks (5 of 12): %r'
                    % small_decision['reason'], fails)
            _, _, _, small_problems, small_out = report_from_results(
                small_path, os.path.join(td, 'ranking-too-few.md'))
            with open(small_out, encoding='utf-8') as fh:
                small_text = fh.read()
            _assert('\n## Ranking refused\n' in small_text and '\n## Ranking\n' not in small_text,
                    'the too-few report presents a ranking', fails)
            _assert('too few common tasks' in small_text and '5 of 12' in small_text,
                    'the too-few report does not say too few common tasks (5 of 12)', fails)
            _assert(any(p.startswith('ranking refused') and 'too few common tasks' in p
                        for p in small_problems),
                    '--report did not flag the dropped pair as a refused ranking: %r' % small_problems, fails)

            # A correction lives in the report a reader opens, not only in a note beside it. Market 2026-12-07
            # (g-harness-evals keeps `Corrected <date>:` inside its rankings). The same results file is rendered
            # before and after one correction record is appended: the second report differs only by the section,
            # and it names the date, what was wrong and which numbers moved. A file with no correction prints no
            # heading at all.
            corrected_path = write_stub_comparison(os.path.join(td, 'corrections.jsonl'),
                                                   [(PLAIN_NAME, False), ('stub-best', True)])
            _, _, _, corrected_problems, corrected_out = report_from_results(
                corrected_path, os.path.join(td, 'corrections.md'))
            with open(corrected_out, encoding='utf-8') as fh:
                uncorrected_text = fh.read()
            _assert('## Corrections' not in uncorrected_text,
                    'a report with no correction record printed a Corrections heading', fails)
            appended = Results(corrected_path, append=True)
            appended.correction('2026-12-06',
                                'the plain arm\'s 0/12 was a prompt-order artifact, not a harness result',
                                'plain 0/12 -> not quoted as a lead; claude rows 10/12 and 12/12 unchanged')
            appended.close()
            _, _, _, after_problems, after_out = report_from_results(corrected_path, corrected_out)
            with open(after_out, encoding='utf-8') as fh:
                corrected_text = fh.read()
            _assert('## Corrections' in corrected_text,
                    'a correction recorded after the report was first written did not reach the report', fails)
            _assert(corrected_text != uncorrected_text,
                    'the corrected report is byte-identical to the uncorrected one', fails)
            _assert(corrected_text.count('## Corrections\n') == 1,
                    'the corrected report holds %d Corrections headings, not one'
                    % corrected_text.count('## Corrections\n'), fails)
            head, rest = corrected_text.split('## Corrections\n', 1)
            tail = rest.split('\nHow a number is made:', 1)[1]
            _assert(head + 'How a number is made:' + tail == uncorrected_text,
                    'the correction changed more than the Corrections section it belongs in', fails)
            for needle in ('2026-12-06', 'prompt-order artifact', 'plain 0/12',
                           'claude rows 10/12 and 12/12 unchanged'):
                _assert(needle in corrected_text,
                        'the Corrections section does not name %r, so it does not say what moved' % needle,
                        fails)
            _assert(after_problems == corrected_problems,
                    'recording a correction changed the completeness verdict: %r vs %r'
                    % (after_problems, corrected_problems), fails)
            _assert(load_results(corrected_path)[0].get('corrections')[0]['date'] == '2026-12-06',
                    'the correction record was not read back from the results file', fails)
            # A correction without the numbers it moved is not a correction: the file is refused, naming the gap.
            lacking_path = os.path.join(td, 'corrections-lacking.jsonl')
            shutil.copyfile(corrected_path, lacking_path)
            with open(lacking_path, 'a', encoding='utf-8', newline='\n') as fh:
                fh.write(json.dumps({'kind': 'correction', 'date': '2026-12-06',
                                     'wrong': 'a wrong number'}) + '\n')
            try:
                load_results(lacking_path)
                fails.append('a correction that names no numbers was accepted')
            except SystemExit as exc:
                _assert('without numbers' in str(exc),
                        'the refusal for an incomplete correction does not name the missing field: %s' % exc,
                        fails)

            # Preflight: every reason a run must refuse is named, and a clean machine passes.
            clean = {'free_physical_gib': 30.0, 'commit_headroom_gib': 25.0, 'supervisors': [], 'workers': [],
                     'inference': []}
            _assert(preflight_problems(clean, __file__, 0, ['omp', 'opencode'], True) == [],
                    'preflight refused a clean machine', fails)
            _assert(preflight_problems(clean, __file__, 0, [PLAIN_NAME], True) == [],
                    'preflight refused the plain arm scored alone: %r'
                    % preflight_problems(clean, __file__, 0, [PLAIN_NAME], True), fails)
            _assert(any('worker' in p for p in preflight_problems(dict(clean, workers=[123]), __file__, 0,
                                                                  ['omp', 'opencode'], True)),
                    'preflight accepted a resident plan worker', fails)
            _assert(any('free physical' in p for p in preflight_problems(dict(clean, free_physical_gib=1.0),
                                                                          __file__, 0, ['omp'], True)),
                    'preflight accepted 1 GiB free physical', fails)
            _assert(any('already resident' in p for p in preflight_problems(dict(clean, inference=[9]), __file__,
                                                                            0, ['omp'], True)),
                    'preflight accepted a resident inference process', fails)
            _assert(any('no model' in p for p in preflight_problems(clean, 'Z:/nope.gguf', 0, ['omp'], True)),
                    'preflight accepted a missing model file', fails)
            _assert(any('seeded' in p for p in preflight_problems(clean, __file__, 0, ['omp'], False)),
                    'preflight accepted a task set whose seeds were never proven', fails)
            import socket as _sock
            busy = _sock.socket()
            busy.bind(('127.0.0.1', 0))
            busy.listen(1)
            try:
                _assert(any('port' in p for p in preflight_problems(clean, __file__, busy.getsockname()[1],
                                                                    ['omp'], True)),
                        'preflight accepted a port that is already serving', fails)
            finally:
                busy.close()
            # A timeout must kill what the harness started. Measured 2026-12-05: killing only the wrapper let the
            # session run 37 min past a 300 s budget. Proven through a child of the test with a hard outer bound, so
            # a regression fails the run instead of hanging it.
            probe_path = os.path.join(td, 'timeout_probe.py')
            with open(probe_path, 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(TIMEOUT_PROBE.replace('__MODULE__', repr(__file__))
                         .replace('__CWD__', repr(os.path.dirname(root))))
            try:
                outer = subprocess.run([sys.executable, probe_path], capture_output=True, text=True, timeout=90)
                parts = (outer.stdout or '').split()
                _assert(len(parts) == 2 and parts[0] == '-1' and float(parts[1]) < 25,
                        'a timed-out session holding its pipes was not killed promptly: %r %r'
                        % (outer.stdout, (outer.stderr or '')[-300:]), fails)
            except subprocess.TimeoutExpired:
                fails.append('the timeout kill hung for 90 s - the session outlived its budget')

            # The task subset is exact, and an unknown id is refused rather than silently shrinking the set.
            pick = ['docs-gate-not-utf8', 'rows-gate-bad-status']
            _assert([t['id'] for t in select_tasks(root, pick)] == pick,
                    'select_tasks did not honour a named subset in order', fails)
            try:
                select_tasks(root, ['no-such-task'])
                fails.append('select_tasks accepted an unknown task id instead of refusing it')
            except SystemExit:
                pass
        finally:
            server.close()
    root = original_root

    # The report and its results are ONE artifact. Measured 2026-12-06: the report name was chosen independently of
    # an existing results file, so run "...-06c" wrote its report to "...-06b.md" and overwrote the previous run's report.
    with tempfile.TemporaryDirectory(prefix='name-pair-') as nd:
        os.makedirs(os.path.join(nd, 'docs'))
        date = '2026-12-06'
        for letter in ('', 'b'):
            for ext in ('.md', '.results.jsonl'):
                open(os.path.join(nd, 'docs', 'HARNESS-COMPARE-%s%s%s' % (date, letter, ext)), 'w',
                     encoding='utf-8').close()
        chosen, paired = free_pair_name(nd, date)
        _assert(os.path.basename(chosen) == 'HARNESS-COMPARE-%sc.results.jsonl' % date,
                'naming: a fresh run did not take the next unused letter past b (%s)' % chosen, fails)
        _assert(not os.path.exists(paired),
                'naming: the chosen results name pairs with an existing report - a new run would overwrite it', fails)

    after = snapshot(root)
    if before != after:
        changed = [p for p in sorted(set(before) | set(after)) if before.get(p) != after.get(p)]
        fails.append('the selftest wrote into the real tree (%d file(s), e.g. %s) - scratch must live outside it'
                     % (len(changed), ', '.join(changed[:3])))
    for f in fails:
        print('  FAIL ' + f)
    if fails:
        print('harness-compare: selftest FAILED')
        return 1
    print('harness-compare: selftest ok (%d task(s) x %d stub harnesses, a silent one refused, an incomplete row '
         'refused, every attempt on disk, an oversized prompt refused, a smaller configured context named on its '
         'row and beside the refusals while the served size is not, --report from the file alone, a resumed '
         'file skips what it measured and retries a refusal, the plain arm driven through one session and its '
         'file blocks applied, a first prompt built only after the copy and its seed exist, a control whose second '
         'reply carries the reference fix scored assisted while one whose second reply stays wrong stayed failed '
         'with both edits applied and the assisted count shown beside first_run, time and tokens per solved task '
         'on a stub file with a first-session '
          'and a second-session solve, a tie and overlapping intervals ranking nothing, a separated interval '
          'ranked, a correction '
          'appended after its report was first written rendered in it while an uncorrected file prints no such '
          'heading and an incomplete one is refused, a new run report '
          'name paired '
          'with its results file and never with an older report)' % (len(tasks), len(rows)))
    return 0


# --- smoke: do the real binaries reach the model? -------------------------------------------------------------
def smoke(root, only=''):
    """Point each installed harness at the stub model once; the request count is the proof, not the exit code."""
    tasks = load_tasks(root)
    with tempfile.TemporaryDirectory(prefix='harness-compare-smoke-') as td:
        scratch = os.path.join(td, 'runs')
        os.makedirs(scratch)
        server = StubServer()
        fails = []
        try:
            wanted = [n.strip() for n in only.split(',') if n.strip()]
            for name, cls in HARNESS_CLASSES.items():
                if wanted and name not in wanted:
                    continue
                h = cls(name, scratch, 'stub-model', server)
                version = h.version()
                if 'not installed' in version:
                    print('smoke: %-9s not installed' % name)
                    continue
                h.prepare()
                copy = os.path.join(scratch, name, 'repo')
                copy_tree(root, copy)
                prompt = 'Reply with the single word READY. Make no edits.'
                before = server.count()
                rc, out, elapsed = run_argv(h.argv(prompt, copy), copy, timeout=180, env=h.env())
                seen = server.count() - before
                print('smoke: %-9s %s | exit=%d %.1fs requests=%d %s'
                      % (name, version, rc, elapsed, seen,
                         'REACHED THE MODEL' if seen else 'did not reach the model: ' + out.strip()[-300:]))
                if not seen:
                    fails.append(name)
                h.close()
        finally:
            server.close()
    if fails:
        print('smoke: %d harness(es) did not reach the endpoint: %s' % (len(fails), ', '.join(fails)))
        return 1
    print('smoke: every harness reached the endpoint (Claude Code through its Messages API bridge)')
    return 0


# --- run -------------------------------------------------------------------------------------------------------
def free_name(base, template):
    """The first unused name from `template % suffix` ('', 'b', 'c', ...): evidence is never overwritten."""
    suffix = ''
    while True:
        path = os.path.join(base, template % suffix)
        if not os.path.exists(path):
            return path
        if not suffix:
            suffix = 'b'
            continue
        if suffix == 'z':
            raise_('too many runs today')
        suffix = chr(ord(suffix) + 1)


def free_pair_name(root, date):
    """The first stem whose report AND results are both absent.

    Measured 2026-12-06: choosing the two names separately let a fresh results file take a stem whose report already
    existed (the report name was then derived from it), so a run overwrote a previous run's report. One decision.
    """
    suffix = ''
    while True:
        stem = 'HARNESS-COMPARE-%s%s' % (date, suffix)
        report = os.path.join(root, 'docs', stem + '.md')
        results = os.path.join(root, 'docs', stem + '.results.jsonl')
        if not os.path.exists(report) and not os.path.exists(results):
            return results, report
        if not suffix:
            suffix = 'b'
            continue
        if suffix == 'z':
            raise_('too many runs today')
        suffix = chr(ord(suffix) + 1)


def free_report_name(root, date):
    return free_name(os.path.join(root, 'docs'), 'HARNESS-COMPARE-%s%%s.md' % date)


def free_results_name(root, date):
    return free_name(os.path.join(root, 'docs'), 'HARNESS-COMPARE-%s%%s.results.jsonl' % date)


def raise_(message):
    raise SystemExit('harness-compare: ' + message)


def harness_versions(names):
    """The version each named harness reports now, read before loading a model so a stale resume costs nothing.

    Each arm is built in a throwaway scratch only long enough to ask its CLI; no config is written and no server
    is started (`prepare()` is not called).
    """
    versions = {}
    for name in names:
        cls = HARNESS_CLASSES.get(name)
        if cls is None:
            continue
        with tempfile.TemporaryDirectory(prefix='harness-compare-version-') as td:
            versions[name] = cls(name, td, '', None).version()
    return versions


def resolve_llama(override=None):
    """The llama-server binary: --llama when named, else whichever b12611 layout exists, or None."""
    if override:
        return override if os.path.isfile(override) else None
    for path in LLAMA_PATHS:
        if os.path.isfile(path):
            return path
    return None


def parse_llama_args(text):
    """--llama-args: a JSON list of strings, or whitespace-separated tokens with optional "quoted" ones."""
    text = (text or '').strip()
    if not text:
        return []
    if text.startswith('['):
        try:
            out = json.loads(text)
        except ValueError:
            raise SystemExit('harness-compare: --llama-args is not a JSON list: %s' % text)
        if not isinstance(out, list) or not all(isinstance(x, str) for x in out):
            raise SystemExit('harness-compare: --llama-args JSON must be a list of strings')
        return out
    return [tok.strip('"') for tok in shlex.split(text, posix=False)]


def resolve_model(path):
    """The GGUF to serve: the one named, or the fixed 2026-12-05 model when it is on the box."""
    if path:
        return path
    return DEFAULT_MODEL if os.path.isfile(DEFAULT_MODEL) else None


def select_tasks(root, wanted):
    """All seeded tasks, or the named subset. An unknown id is an error, never a silently smaller set."""
    tasks = load_tasks(root)
    if not wanted:
        return tasks
    ids = [t['id'] for t in tasks]
    missing = [w for w in wanted if w not in ids]
    if missing:
        raise SystemExit('harness-compare: no such task(s): %s (known: %s)' % (', '.join(missing), ', '.join(ids)))
    return [t for t in tasks if t['id'] in wanted]


def task_set_is_seeded(root, wanted=None):
    """Run the task set's own proof, the way a run must: a task whose acceptance passes on a clean tree is no work.

    `wanted` names the subset a named run selected (`--tasks`): only those tasks are proved, because an acceptance
    that reads this machine's saved task ledger may be red on a host that does not hold the whole registry.
    """
    cmd = [sys.executable, os.path.join(HERE, 'check-task-set.py'), '--seed-selftest', '--root', root]
    if wanted:
        cmd += ['--only', ','.join(wanted)]
    rc, out, _ = run_argv(cmd, root, timeout=1800)
    print(out.strip()[-1200:])
    return rc == 0


def run(root, model_path, port, names, threads, ctx, timeout, price_in, price_out, selftest_home, keep,
        wanted=None, force=False, out_path=None, results_path=None, review_minutes_path=None, llama_path=None,
        llama_args=None, min_free=None, min_commit=None):
    model_path = resolve_model(model_path)
    if not model_path:
        raise SystemExit('harness-compare: no --model and no default model at %s' % DEFAULT_MODEL)
    tasks = select_tasks(root, wanted)
    load = machine_load()
    seeded = task_set_is_seeded(root, wanted)
    problems = preflight_problems(load, model_path, port, names, seeded, pilot=bool(wanted),
                                  min_free=min_free, min_commit=min_commit, wanted=wanted)
    for p in problems:
        print('preflight: ' + p)
    if problems and not force:
        print('harness-compare: refusing to load a model - %d preflight failure(s); '
              '--force runs anyway and the report says so' % len(problems))
        return 2
    if problems:
        print('harness-compare: OVERRIDE - %d preflight failure(s) set aside on request' % len(problems))
    print('harness-compare: machine at start - %.1f GiB free, %.1f GiB commit headroom, %d worker(s), '
          '%d inference process(es), %d supervisor(s)'
          % (load['free_physical_gib'] or -1, load['commit_headroom_gib'] or -1, len(load['workers']),
             len(load['inference']), len(load['supervisors'])))
    date = time.strftime('%Y-%m-%d')
    # The report and its results are ONE artifact with two files. Measured 2026-12-06: the report name was picked first
    # and the results name derived from it when given, but a fresh report name was chosen independently of an existing
    # results file - so run "...-06c" wrote its report to "...-06b.md" and overwrote the earlier run's report. The name is
    # chosen once, from whichever side exists, and the other side derives from it.
    if results_path:
        results_path = os.path.abspath(results_path)
        out = os.path.abspath(out_path) if out_path else os.path.splitext(results_path)[0] + '.md'
    elif out_path:
        out = os.path.abspath(out_path)
        results_path = os.path.splitext(out)[0] + '.results.jsonl'
    else:
        results_path, out = free_pair_name(root, date)
    # A rerun aimed at an existing results file continues it; anything else starts a fresh one. The decision is
    # made from the file, before the model loads, so a mismatched run costs nothing. Measured 2026-12-05/06: this
    # tool truncated the file with mode `w` on a second --run, and a run killed at cell 40 of 48 could not resume
    # without either losing the 40 or hand-editing the file.
    current_versions = (harness_versions(names) if os.path.isfile(results_path)
                        and os.path.getsize(results_path) else None)
    resumed_meta, resumed_records, skip_pairs = resume_state(results_path, model_path, ctx, price_in, price_out,
                                                             root, current_versions=current_versions)
    if resumed_meta is not None:
        cells = len(names) * len(tasks)
        skipped = sum(1 for n in names for t in tasks if (n, t['id'], t['seed']) in skip_pairs)
        on_disk = len([r for r in resumed_records if r['kind'] == 'attempt'])
        print('harness-compare: resuming %s - %d attempt(s) on disk, %d of %d cell(s) already measured, %d to run'
              % (results_path, on_disk, skipped, cells, cells - skipped))
    scratch_parent = selftest_home or tempfile.gettempdir()
    scratch = tempfile.mkdtemp(prefix='harness-compare-%s-' % date, dir=scratch_parent)
    transcripts = os.path.join(scratch, 'transcripts')
    os.makedirs(transcripts, exist_ok=True)
    run_scratch = os.path.join(scratch, 'runs')
    os.makedirs(run_scratch, exist_ok=True)
    print('harness-compare: results -> %s' % results_path)
    server = LlamaServer(model_path, port, threads=threads, ctx=ctx, extra=llama_args, llama_path=llama_path,
                         min_free=min_free, min_commit=min_commit)
    harnesses = []
    results = Results(results_path, append=resumed_meta is not None)
    try:
        meta = {'date': date, 'model': server.model, 'model_info': server.model_info, 'build': server.build,
                'llama': server.llama, 'llama_args': server.extra,
                'port': server.port, 'base_url': server.base_url, 'tasks': [t['id'] for t in tasks],
                'harnesses': names, 'ctx': ctx, 'timeout': timeout, 'price_in': price_in,
                'price_out': price_out, 'min_free_gib': min_free, 'min_commit_gib': min_commit,
                'machine': load, 'override': bool(problems),
                'tasks_named': bool(wanted), 'scratch': scratch, 'scratch_kept': True}
        if resumed_meta is None:
            write_run_header(results, meta)
        else:
            additions = {}
            known_harnesses = list(resumed_meta.get('harnesses') or [])
            extra_harnesses = [n for n in names if n not in known_harnesses]
            if extra_harnesses:
                additions['harnesses'] = known_harnesses + extra_harnesses
            known_tasks = list(resumed_meta.get('tasks') or [])
            extra_tasks = [t['id'] for t in tasks if t['id'] not in known_tasks]
            if extra_tasks:
                additions['tasks'] = known_tasks + extra_tasks
            if additions:
                results.write(dict(additions, kind='meta'))
            # The resume is a fact about the file, so the file says so (a fallback must announce itself).
            results.write({'kind': 'meta', 'resumed_at': time.strftime('%Y-%m-%dT%H:%M:%S'),
                           'resumed_from_attempts': len([r for r in resumed_records
                                                         if r['kind'] == 'attempt'])})
        harnesses = [HARNESS_CLASSES[n](n, run_scratch, os.path.splitext(os.path.basename(model_path))[0],
                                        server, ctx=ctx) for n in names]
        # The same comparison --preflight makes, repeated where the arms are actually built: an arm whose own
        # configuration is below the served context is named before its first task can be read as a smaller model.
        for h in harnesses:
            line = ctx_mismatch(h.name, h.own_ctx(), ctx)
            if line:
                print('harness-compare: %s - the arm is configured below the served context; its row records it'
                      % line)

        run_matrix(root, tasks, harnesses, server, run_scratch, timeout=timeout,
                   transcripts=transcripts, results=results, ctx=ctx, skip_pairs=skip_pairs,
                   review_minutes_path=review_minutes_path)
        results.end()
    finally:
        for h in harnesses:
            h.close()
        server.close()
        results.close()
    _, _, _, problems, out = report_from_results(results_path, out)
    print('harness-compare: wrote %s' % out)
    for p in problems:
        print('  incomplete ' + p)
    if not keep and not problems:
        shutil.rmtree(scratch, ignore_errors=True)
        # The prune is a fact about the run, so it goes into the results file and the report is re-rendered from it.
        with open(results_path, 'a', encoding='utf-8', newline='\n') as fh:
            fh.write(json.dumps({'kind': 'meta', 'scratch': None, 'scratch_kept': False}, sort_keys=True) + '\n')
        _, _, _, problems, out = report_from_results(results_path, out)
    return 0 if not problems else 1


def main():
    ap = argparse.ArgumentParser(description='Compare harnesses on our own seeded tasks against one fixed model.')
    ap.add_argument('--root', default=REPO)
    ap.add_argument('--selftest', action='store_true', help='stub model and stub harnesses; proves the pipeline')
    ap.add_argument('--selftest-timeout', action='store_true',
                    help='stub harnesses prove a session killed at its budget is recorded as a timeout, not a pass')
    ap.add_argument('--selftest-bugs-left', action='store_true',
                    help='stub arms prove a reported bug count is not verified bugs left until its verify command '
                         'fails on the patched tree')
    ap.add_argument('--selftest-judge', action='store_true',
                    help='stub judge arms prove a tie on the top score and a wrong approval are counted as ties '
                         'and judge_approved_wrong, and an approved candidate with no verify command is unchecked')
    ap.add_argument('--selftest-served-model', action='store_true',
                    help='stub arms prove an arm served by a fallback model is recorded with served_model, '
                         'model_fallback and cached_input_tokens, never scored as the model it requested')
    ap.add_argument('--selftest-steps', action='store_true',
                    help='two stub arms prove steps is the assistant turns counted from the session transcript: '
                         'arm steps-a reads steps=2, arm steps-b (no transcript) reads steps=null')
    ap.add_argument('--selftest-disagreements', action='store_true',
                    help='two offline stub fixtures prove comparison_pair counts paired disagreements in both '
                         'directions and ranking_lines prints the count beside the lead: tie-5-5 reads '
                         'disagreements=0, lead-5-5 reads disagreements=5 (harness-only 5, plain-only 0)')
    ap.add_argument('--selftest-exposure', action='store_true',
                    help='offline stub fixtures prove weighted and per-attempt lift and exposure print beside the '
                         'paired disagreements, not captured when unrecorded, and no activation withholds the pair '
                         'from the ranking')
    ap.add_argument('--selftest-controls', action='store_true',
                    help='two stub experiments prove a no-op control noise band and per-task-type cells: arm A '
                         'reads change=noise with noop_control_noise=1, arm B reads change=regressed_in_type '
                         'with regressed_types=airline while its total is unchanged')
    ap.add_argument('--smoke', action='store_true', help='point each real harness at the stub model once')
    ap.add_argument('--only', default='', help='with --smoke: a comma list of harnesses to try')
    ap.add_argument('--preflight', action='store_true',
                    help='check everything --run needs and load nothing; exit 0 only when the run may start')
    ap.add_argument('--tasks', default='', help='with --run/--preflight: a comma list of task ids (default all)')
    ap.add_argument('--out', default=None,
                    help='with --run: write the report here instead of docs/HARNESS-COMPARE-<date>.md (pilots); '
                         'with --report: the Markdown to write')
    ap.add_argument('--results', default=None,
                    help='with --run: the results.jsonl to append every attempt to (default: beside the report, '
                         'docs/HARNESS-COMPARE-<date>.results.jsonl); an existing file is resumed - completed '
                         '(harness, task, seed) cells are skipped, refused-only cells are retried')
    ap.add_argument('--report', default=None, metavar='RESULTS',
                    help='regenerate the Markdown report from a results.jsonl alone; no model, no task set')
    ap.add_argument('--correction', default=None, metavar='JSON',
                    help='with --results: append a correction record to a finished results file - a JSON object '
                         'with "date", "wrong" and "numbers"; the next --report renders it in a Corrections '
                         'section and a run without one prints no section')
    ap.add_argument('--force', action='store_true',
                    help='with --run: set the preflight aside; the report records the override')
    ap.add_argument('--run', action='store_true', help='start llama-server and drive the real harnesses')
    ap.add_argument('--model', default=None,
                    help='the GGUF to serve (--run); defaults to %s' % DEFAULT_MODEL)
    ap.add_argument('--llama', default=None,
                    help='the llama-server binary (--run); defaults to %s' % ' or '.join(LLAMA_PATHS))
    ap.add_argument('--llama-args', default='',
                    help='extra llama-server arguments (--run), e.g. "-ngl 99 -ncmoe 28 -fa on"; a JSON list of '
                         'strings is also accepted; recorded in the results file and the report')
    ap.add_argument('--min-free-gib', type=float, default=None,
                    help='the free-physical load gate in GiB (default %.1f); a value set for this host is recorded '
                         'in the results file and the report' % MIN_FREE_GIB)
    ap.add_argument('--min-commit-gib', type=float, default=None,
                    help='the commit-headroom load gate in GiB (default %.1f); recorded like --min-free-gib'
                         % MIN_COMMIT_GIB)
    ap.add_argument('--port', type=int, default=8099)
    ap.add_argument('--harnesses', default='plain,omp,opencode,codex,claude',
                    help='comma list; `plain` is the control and is scored first in the default. A run without it '
                         'presents no ranking')
    ap.add_argument('--threads', type=int, default=16)
    ap.add_argument('--ctx', type=int, default=32768,
                    help='served context; 32768 because Claude Code\'s Anthropic system prompt and tools '
                         'overflow 16384 (measured 2026-12-05)')
    ap.add_argument('--timeout', type=int, default=600, help='seconds per harness session')
    ap.add_argument('--price-in', type=float, default=0.0)
    ap.add_argument('--price-out', type=float, default=0.0)
    ap.add_argument('--prune-scratch', action='store_true',
                    help='delete the transcript scratch after a complete report (it is kept by default)')
    ap.add_argument('--review-minutes', default=None, metavar='SIDECAR',
                    help='with --run: a hand-recorded JSON object mapping <harness>/<task>/s<session> to post-hoc '
                         'review minutes; absent keys leave review_minutes null (not captured), never zero')
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    if a.review_minutes:
        try:
            ATTENTION_FIELDS.load_sidecar(a.review_minutes)
        except ATTENTION_FIELDS.AttentionError as exc:
            ap.error(str(exc))

    if a.correction:
        if not a.results:
            ap.error('--correction needs --results <results.jsonl> to append to')
        try:
            entry = json.loads(a.correction)
        except ValueError:
            ap.error('--correction is not a JSON object: %s' % a.correction)
        if not isinstance(entry, dict):
            ap.error('--correction takes one JSON object with "date", "wrong" and "numbers"')
        unknown = sorted(set(entry) - {'date', 'wrong', 'numbers'})
        lacking = [key for key in ('date', 'wrong', 'numbers') if not str(entry.get(key) or '').strip()]
        if unknown or lacking:
            ap.error('--correction takes exactly {"date", "wrong", "numbers"}%s%s'
                     % ('; unknown key(s): ' + ', '.join(unknown) if unknown else '',
                        '; missing: ' + ', '.join(lacking) if lacking else ''))
        # Refuse to append to something that is not a results file: a correction outside one cannot be rendered.
        load_results(a.results)
        results = Results(a.results, append=True)
        try:
            results.correction(entry['date'], entry['wrong'], entry['numbers'])
        finally:
            results.close()
        print('harness-compare: recorded a correction dated %s in %s' % (entry['date'], a.results))
        return 0
    if a.report:
        meta, _, _, problems, out = report_from_results(a.report, a.out)
        print('harness-compare: wrote %s' % out)
        if meta.get('corrections'):
            print('  corrections: %d rendered in the report' % len(meta['corrections']))
        for p in problems:
            print('  incomplete ' + p)
        return 0 if not problems else 1
    if a.selftest_timeout:
        return selftest_timeout(root)
    if a.selftest_bugs_left:
        return selftest_bugs_left(root)
    if a.selftest_judge:
        return selftest_judge(root)
    if a.selftest_served_model:
        return selftest_served_model(root)
    if a.selftest_steps:
        return selftest_steps(root)
    if a.selftest_disagreements:
        return selftest_disagreements(root)
    if a.selftest_exposure:
        return selftest_exposure(root)
    if a.selftest_controls:
        return selftest_controls(root)
    if a.selftest:
        return selftest(root)
    if a.smoke:
        return smoke(root, a.only)
    if a.preflight:
        load = machine_load()
        wanted = [t.strip() for t in a.tasks.split(',') if t.strip()]
        tasks = select_tasks(root, wanted)
        seeded = task_set_is_seeded(root, wanted)
        names = [n.strip() for n in a.harnesses.split(',') if n.strip()]
        problems = preflight_problems(load, resolve_model(a.model), a.port, names, seeded,
                                      pilot=bool(wanted), min_free=a.min_free_gib,
                                      min_commit=a.min_commit_gib, wanted=wanted)
        if not resolve_llama(a.llama):
            problems.append('no llama-server at %s' % (a.llama or ' or '.join(LLAMA_PATHS)))
        print('preflight: %d task(s) selected, %.1f GiB free (gate %.1f), %.1f GiB commit headroom (gate %.1f), '
              '%d plan worker(s) %s, %d inference process(es), %d supervisor(s)'
              % (len(tasks), load['free_physical_gib'] or -1,
                 MIN_FREE_GIB if a.min_free_gib is None else a.min_free_gib,
                 load['commit_headroom_gib'] or -1,
                 MIN_COMMIT_GIB if a.min_commit_gib is None else a.min_commit_gib,
                 len(load['workers']), load['workers'], len(load['inference']), len(load['supervisors'])))
        unknown = [n for n in names if n not in HARNESS_CLASSES]
        if unknown:
            problems.append('unknown harness(es): %s' % ', '.join(unknown))
        # Each arm's own context configuration is compared with the one this run would serve. A smaller window is
        # not a reason to refuse the run - it is a reason to record what the arm will refuse, on its own row.
        for line in ctx_comparison([n for n in names if n in HARNESS_CLASSES], a.ctx):
            print('preflight: ' + line)
            print('preflight: that arm is not configured at the size this run serves; its refusals will name its '
                  'own window, and its row records the difference')
        for p in problems:
            print('  FAIL ' + p)
        if problems:
            print('preflight: the run may not start (%d failure(s))' % len(problems))
            return 1
        print('preflight: the run may start')
        return 0
    if a.run:
        a.model = resolve_model(a.model)
        if not a.model:
            ap.error('--run needs --model <gguf> (no default model at %s)' % DEFAULT_MODEL)
        names = [n.strip() for n in a.harnesses.split(',') if n.strip()]
        unknown = [n for n in names if n not in HARNESS_CLASSES]
        if unknown:
            ap.error('unknown harness(es): %s' % ', '.join(unknown))
        wanted = [t.strip() for t in a.tasks.split(',') if t.strip()]
        return run(root, a.model, a.port, names, a.threads, a.ctx, a.timeout, a.price_in, a.price_out,
                   None, not a.prune_scratch, wanted=wanted, force=a.force, out_path=a.out,
                   results_path=a.results, review_minutes_path=a.review_minutes,
                   llama_path=a.llama, llama_args=parse_llama_args(a.llama_args),
                   min_free=a.min_free_gib, min_commit=a.min_commit_gib)
    ap.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main())
