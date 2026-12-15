# Evidence - the-comparison-copy-holds-no-reference-fix

2026-12-14

## Defect and change

`tools/harness-compare.py` copied the whole repository into each arm's working copy and omitted no `tasks/`, so
every arm held all 12 `tasks/<id>/fix.py` reference repairs and the plain arm's file listing named them (market
2026-12-14, amd/gaia PR #10014).

Changes in `tools/harness-compare.py`:

- `strip_reference_fixes(root)` removes every `fix.py` under `tasks/` from an arm copy. `check-task-set.py`
  requires each manifest's `fix` to name an existing file, so the manifest keeps a non-fix target (its `seed`, or
  `task.json` for a fixture without one) after the script is withheld; the canonical tree keeps the reference fixes.
- `copy_tree(src, dst, keep_reference_fixes=False)` strips them for every arm copy (and for `--selftest` probe
  copies); the selftest fixture root uses `keep_reference_fixes=True` so the stub harnesses can still apply the
  canonical reference repair.
- `run_matrix` seeds from the canonical task directory, strips any `fix.py` a seed planted under `tasks/`
  (`tasks-gate-*` fixtures), and passes `STUB_TASK_DIR` pointing at the canonical task directory so the stub
  harness runs the reference fix from the canonical tree, not from the copy.
- `PlainHarness.prompt` omits any `fix.py` path from the shown file list and from the seeded-target contents.
- The selftest asserts: an arm copy holds zero `fix.py` files and passes the clean `check-task-set` acceptance;
  the plain prompt contains no `fix.py`; a seeded arm copy holds zero `fix.py` files while retaining its seeded
  `tasks/` fixture; an edit under `tasks/` is applied by the plain arm; a seeded task edited under `tasks/` by the
  canonical fix is scored `first_run`.

## Measurements (2026-12-14, this worktree)

Copy and prompt walk over all 12 real tasks:

```
$ python - <<'EOF'  # imports tools/harness-compare.py, copy_tree + seed + strip + PlainHarness.prompt
canonical fix.py: 12
arm copy fix.py: 0
sample seed rc: 0
seeded arm copies with fix.py: 0; plain prompts naming fix.py: 0
EOF
```

Selftest:

```
$ python tools/harness-compare.py --selftest
harness-compare: stub-first ... first_run   (12/12)
harness-compare: stub-late ... assisted     (12/12)
harness-compare: stub-idle ... failed (no attempt)
harness-compare: stub-timed ... first_run
harness-compare: stub-silent unavailable - did not reach the fixed model ...
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, ...)
exit=0
```

Document gate and task-set gate:

```
$ python tools/check-docs.py --root .
check-docs: ... markdown file(s) under ..., ok
exit=0

$ python tools/check-task-set.py --root .
check-task-set: ... task(s) under ..., ok
exit=0
```

## Disclosures

All nine published pre-fix comparison reports (`docs/HARNESS-COMPARE-2026-12-05.md`, `-05b`, `-06`,
`-06-claude900`, `-06b`, `-06c`, `-06d`, `-06e`, `-06f`) now end with one disclosure line:

> **Disclosure (2026-12-14):** this run predates the reference-fix withholding: each arm's copy carried
> `tasks/*/fix.py` and the plain arm's file listing named them, so a session could read the reference repair and
> the scores may be optimistic.
