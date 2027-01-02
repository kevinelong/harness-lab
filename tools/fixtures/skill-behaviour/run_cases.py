#!/usr/bin/env python3
"""Offline self-test of the skill-behaviour task fixtures.

Each case under this directory is a small made-up project, the command a skill
answers, a page describing the skill, an assertion, a reference result, and the
state a purpose-broken page leaves behind. This runner never starts a model.

For every case it copies project/ to a throwaway directory and requires:
  * the assertion to FAIL on the seeded copy (the defect is real);
  * fix.py to exit 0 and the assertion to PASS afterwards (the case is achievable);
  * every broken_page*.py to exit 0 and the assertion to FAIL afterwards (a page
    that stops doing its job is caught).

Usage: python tools/fixtures/skill-behaviour/run_cases.py
Exit 0 when every case holds; 1 otherwise, naming each failure.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.abspath(__file__))


def load_cases():
    cases = []
    for name in sorted(os.listdir(ROOT)):
        d = os.path.join(ROOT, name)
        if not os.path.isdir(d) or not os.path.isfile(os.path.join(d, "task.json")):
            continue
        task = json.load(open(os.path.join(d, "task.json"), encoding="utf-8"))
        if task.get("id") != name:
            raise SystemExit("run_cases: %s/task.json id %r does not match its directory" % (name, task.get("id")))
        for f in (task.get("page"), task.get("fix"), "assert.py"):
            if not f or not os.path.isfile(os.path.join(d, f)):
                raise SystemExit("run_cases: %s is missing %s" % (name, f))
        for f in task.get("broken_pages", []):
            if not os.path.isfile(os.path.join(d, f)):
                raise SystemExit("run_cases: %s is missing %s" % (name, f))
        if not os.path.isdir(os.path.join(d, "project")):
            raise SystemExit("run_cases: %s is missing project/" % name)
        effects = sorted(n for n in os.listdir(d) if n.startswith("broken_page") and n.endswith(".py"))
        if not effects:
            raise SystemExit("run_cases: %s has no broken_page*.py effect" % name)
        cases.append((name, d, task, effects))
    if not cases:
        raise SystemExit("run_cases: no cases under %s" % ROOT)
    return cases


def run(script, workdir, label, failures):
    proc = subprocess.run([sys.executable, script, workdir], capture_output=True, text=True)
    if proc.returncode not in (0, 1):
        failures.append("%s: %s exited %d: %s" % (label, os.path.basename(script),
                                                  proc.returncode, proc.stderr.strip()))
        return proc
    return proc


def main():
    started = time.perf_counter()
    failures = []
    tmp = tempfile.mkdtemp(prefix="skill-behaviour-")
    try:
        cases = load_cases()
        checks = 0
        for name, d, task, effects in cases:
            project = os.path.join(d, "project")
            assertion = os.path.join(d, "assert.py")
            fix = os.path.join(d, task["fix"])

            # 1. Seeded copy fails the assertion.
            seeded = os.path.join(tmp, name + "-seeded")
            shutil.copytree(project, seeded)
            proc = run(assertion, seeded, name, failures)
            checks += 1
            if proc.returncode != 1:
                failures.append("%s: assertion PASSED on the seeded copy (expected FAIL)" % name)

            # 2. Reference fix passes the assertion.
            fixed = os.path.join(tmp, name + "-fixed")
            shutil.copytree(project, fixed)
            proc = run(fix, fixed, name, failures)
            checks += 1
            if proc.returncode != 0:
                failures.append("%s: fix.py exited %d" % (name, proc.returncode))
            proc = run(assertion, fixed, name, failures)
            checks += 1
            if proc.returncode != 0:
                failures.append("%s: assertion FAILED after the reference fix: %s"
                                % (name, proc.stdout.strip()))

            # 3. Each purpose-broken page's effect fails the assertion.
            for effect in effects:
                broken = os.path.join(tmp, "%s-%s" % (name, effect[:-3]))
                shutil.copytree(project, broken)
                proc = run(os.path.join(d, effect), broken, name, failures)
                checks += 1
                if proc.returncode != 0:
                    failures.append("%s: %s exited %d" % (name, effect, proc.returncode))
                proc = run(assertion, broken, name, failures)
                checks += 1
                if proc.returncode != 1:
                    failures.append("%s: %s left a state the assertion PASSED (expected FAIL)"
                                    % (name, effect))
                else:
                    first = proc.stdout.strip().splitlines()[0] if proc.stdout.strip() else ""
                    print("%s: %s -> caught: %s" % (name, effect[:-3], first))

            print("%s: seeded FAIL, fix PASS, %d broken page(s) FAIL" % (name, len(effects)))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    elapsed = time.perf_counter() - started
    for f in failures:
        print("FAIL: " + f)
    if failures:
        print("run_cases: %d check(s) failed in %.2fs" % (len(failures), elapsed))
        return 1
    print("run_cases: OK - %d case(s), %d check(s), %.2fs, no model started"
          % (len(cases), checks, elapsed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
