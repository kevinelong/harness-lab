# Evidence: protocol-check refuses an absent arm

Date: 2026-12-29

## Change

`tools/protocol-check.ps1` now Fails instead of Passes when the instrument it checks is absent:

- `notes/` missing -> `FAIL  notes/ directory is missing: <path>\notes`
- `tools\check-skills-spec.py` missing -> `FAIL  spec checker is missing: <path>\tools\check-skills-spec.py`
- `dashboard.html` missing -> `FAIL  dashboard.html is missing: <path>\dashboard.html`

The three earlier `Pass` lines (`no notes/ directory in this repo`, `no spec checker in this repo`,
`no dashboard in this repo`) are gone, so a wrong `-Repo` path can no longer read as a clean repository.

## Measured at base (before the edit), 2026-12-29 18:44

`python tools/gate-protocol-absent-arms.py` -> exit 1, 4 of 9 checks failed:

    FAIL  empty repo exits non-zero with ok false  rc=0 data={'ok': True, 'checks': 3, 'failures': []}
    FAIL  the absence of notes/ is reported as a failure naming notes  failures=[]
    FAIL  the absence of tools/check-skills-spec.py is a failure naming it  failures=[]
    FAIL  the absence of dashboard.html is a failure naming it  failures=[]

The complete fixture and `check-docs.py --root .` passed at base.

## Measured after the edit

`python tools/gate-protocol-absent-arms.py` -> exit 0, 9 of 9 checks passed:

    PASS  empty repo -Json returns a JSON object
    PASS  empty repo exits non-zero with ok false
    PASS  no Pass-on-absence arm remains
    PASS  the absence of notes/ is reported as a failure naming notes
    PASS  the absence of tools/check-skills-spec.py is a failure naming it
    PASS  the absence of dashboard.html is a failure naming it
    PASS  complete fixture -Json returns a JSON object
    PASS  complete fixture reports no failures and exits 0
    PASS  check-docs.py --root . exits 0
    gate: 9 check(s), 0 failed

Empty fixture (`<temp>/tools` only), `-Json`:

    {"ok":false,"checks":3,"failures":[
      "notes/ directory is missing: <temp>\\notes",
      "spec checker is missing: <temp>\\tools\\check-skills-spec.py",
      "dashboard.html is missing: <temp>\\dashboard.html"]}
    exit=1

`python tools/check-docs.py --root .` -> exit 0, `check-docs: ok` (380 markdown files).

## Known conflict with two older gates (out of this row's declared files)

Two previously landed gates drive `protocol-check.ps1` with incomplete fixtures that relied on the
Pass-on-absence branches. Measured after this change:

- `tools/gate-protocol-json.ps1` -> exit 1: its "passing fixture" is an empty temp directory, now
  correctly reported as `notes/`, `tools\check-skills-spec.py` and `dashboard.html` missing.
- `tools/gate-protocol-python.ps1` -> exit 1: its fixture has `tools\check-skills-spec.py` and the
  bad-skills fixture but no `notes/` and no `dashboard.html`; the spec arm passes, the other two fail.

Neither file is in this row's `files` declaration, so they were not edited here. A discovered pending
row, `docs/rows/the-protocol-gates-use-a-complete-fixture.json`, asks for their passing fixtures to be
completed (headed note + INDEX.md, dashboard.html with a Generated stamp) so they test the JSON and
`-Python` contracts against a complete repo rather than an absent-arm Pass.
