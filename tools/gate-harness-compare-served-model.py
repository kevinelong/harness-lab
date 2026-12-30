#!/usr/bin/env python3
"""Gate for harness-compare-records-the-served-model.

Red at base (measured 2026-12-29 20:25):
  `python tools/harness-compare.py --selftest-served-model` exits 2 (unrecognized argument);
  `docs/evidence/harness-compare-served-model.md` does not exist; and tools/harness-compare.py
  carries no served_model, requested_model, model_fallback or cached_input_tokens concept
  (HARNESS-NEWS-2026-12-29 section 7 measured: no `cached_input_tokens` or `served_model`
  column; config `retry.fallbackChains` degrades slow/default/vision-exp to deepseek-flash,
  so a recorded arm can have been served by a different model than the one it names;
  inspect_ai #7582: Mistral cached prompt tokens reported under input_tokens_cache_read).

The contract read here is the row's contract:
  tools/harness-compare.py --selftest-served-model
      exit 0; runs two stub arms over one seeded task and prints one line per arm carrying
      requested_model, served_model, model_fallback and cached_input_tokens:
        arm A: requested model M served by M
            -> requested_model=stub-requested served_model=stub-requested model_fallback=false
        arm B: requested model M served by a fallback Q (the transcript names Q)
            -> requested_model=stub-requested served_model=stub-fallback model_fallback=true
      so an arm served by a fallback is never scored as the model it requested, and a
      request that carried cached prompt tokens reports them as their own count.
  docs/evidence/harness-compare-served-model.md
      records the base measurement (the columns absent, fallbackChains, #7582) and both
      fixture outcomes.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HC = os.path.join(ROOT, "tools", "harness-compare.py")
EV = os.path.join(ROOT, "docs", "evidence", "harness-compare-served-model.md")
DOCS = os.path.join(ROOT, "tools", "check-docs.py")

problems = []

p = subprocess.run([sys.executable, HC, "--selftest-served-model"], cwd=ROOT,
                   capture_output=True, text=True, timeout=600)
out = (p.stdout or "") + "\n" + (p.stderr or "")
if p.returncode != 0:
    problems.append("harness-compare.py --selftest-served-model exited %d: %s"
                    % (p.returncode, out.strip()[-400:]))
for token in ("requested_model=stub-requested", "served_model=stub-requested",
              "served_model=stub-fallback", "model_fallback=false",
              "model_fallback=true", "cached_input_tokens="):
    if token not in out:
        problems.append("--selftest-served-model output does not state %r" % token)

src = open(HC, encoding="utf-8").read()
for token in ("--selftest-served-model", "served_model", "requested_model",
              "model_fallback", "cached_input_tokens"):
    if token not in src:
        problems.append("harness-compare.py has no %r in its scoring path" % token)
for token in ("first_run", "timed_out", "bugs_left"):
    if token not in src:
        problems.append("harness-compare.py lost %r - the row changed the scoring path too far" % token)

if not os.path.isfile(EV):
    problems.append("docs/evidence/harness-compare-served-model.md is missing")
else:
    low = open(EV, encoding="utf-8").read().lower()
    for token in ("served_model", "cached_input_tokens", "fallback", "#7582"):
        if token not in low:
            problems.append("evidence does not record %r" % token)

q = subprocess.run([sys.executable, DOCS, "--root", ROOT], capture_output=True, text=True, timeout=180)
if q.returncode != 0:
    problems.append("check-docs.py --root . exited %d: %s"
                    % (q.returncode, ((q.stdout or "") + (q.stderr or "")).strip()[-300:]))

if problems:
    for pr in problems:
        print("gate: FAIL - " + pr)
    sys.exit(1)
print("gate: OK - harness-compare records the served model, the fallback flag and cached input tokens")
sys.exit(0)
