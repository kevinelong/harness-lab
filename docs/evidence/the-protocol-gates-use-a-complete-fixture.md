# Evidence: protocol gates build a complete fixture

Date: 2026-12-29

## Change

`tools/gate-protocol-json.ps1` and `tools/gate-protocol-python.ps1` now build a complete
temporary repo for their passing runs, matching what `tools/protocol-check.ps1` requires after
`protocol-check-refuses-an-absent-arm` made absent arms a failure:

- `notes/` with a headed note (`2026-01-01-fixture.md`, first line `# Fixture note`) and
  `notes/INDEX.md` listing that note;
- `tools/check-skills-spec.py` stub that prints
  `{"checked": 1, "errors": [], "warnings": []}` for the default run and exits non-zero when
  given `--root` (so the known-bad `tools/fixtures/bad-skills` fixture is rejected);
- `dashboard.html` carrying `<!-- Generated 2026-01-01 -->`.

The JSON gate still overwrites `dashboard.html` with an unstamped file for its failing run and
requires exit 1 with a failure naming `dashboard.html`. The Python gate's supplied `-Python`
wrapper marker, `HARNESS_LAB_PYTHON` fallback, and missing `-Python` path assertions are
unchanged and still enforced.

## Measured at base (before the edit), 2026-12-29 19:02

    powershell -NoProfile -File tools/gate-protocol-json.ps1
    gate: FAIL - passing fixture exited 1: {"ok":false,"checks":3,"failures":[
      "notes/ directory is missing: ...\\notes",
      "spec checker is missing: ...\\tools\\check-skills-spec.py",
      "dashboard.html is missing: ...\\dashboard.html"]}
    exit 1

    powershell -NoProfile -File tools/gate-protocol-python.ps1
    FAIL  notes/ directory is missing: ...\\notes
    ok    spec check: 1 checked, 0 error(s) all accepted, 0 warning(s)
    ok    spec checker rejects the known-bad fixture
    FAIL  dashboard.html is missing: ...\\dashboard.html
    protocol: 2 failure(s)
    exit 1

## Measured after the edit

    powershell -NoProfile -File tools/gate-protocol-json.ps1
    gate: OK - protocol-check -Json emits ok/checks/failures for pass and fail fixtures
    exit 0

    powershell -NoProfile -File tools/gate-protocol-python.ps1
    gate: OK - protocol-check used the supplied python path and passed the fixture
    exit 0

Both gates only print OK after their internal assertions pass: the JSON gate checked the
passing fixture (`ok=true`, positive checks, zero failures), then wrote an unstamped
`dashboard.html` and required exit 1, `ok=false`, and a failure naming `dashboard.html`. The
Python gate checked the wrapper marker (supplied `-Python` used), `spec check: 1 checked`,
`protocol: all checks passed`, a missing `-Python` path failing and naming the path, and the
`HARNESS_LAB_PYTHON` fallback using the wrapper.

Other repo checks after the edit:

    python tools/gate-protocol-absent-arms.py   -> exit 0, 9 check(s), 0 failed
    python tools/check-docs.py --root .         -> exit 0, check-docs: ok (381 files)
    python tools/check-task-set.py --root .     -> exit 0, 95 rows, 12 tasks

## Not done, and why

No version line written: this repository states none.

## What is now fragile

Both gates still depend on a python interpreter being resolvable by `protocol-check.ps1`
(supplied `-Python`/`HARNESS_LAB_PYTHON`/PATH/default venv); the JSON gate does not pin one, so
it relies on PATH or `HARNESS_LAB_PYTHON` as before.
