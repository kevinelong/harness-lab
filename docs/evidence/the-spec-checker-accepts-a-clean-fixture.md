# The spec checker accepts a clean fixture beside the known-bad one it rejects

Date: 2027-01-02
Row: docs/rows/the-spec-checker-accepts-a-clean-fixture.json

## Change

`tools/protocol-check.ps1` gained a must-allow arm beside the known-bad fixture arm:

- it runs `tools/check-skills-spec.py --root <Repo>/tools/fixtures/good-skills --json`
  (relative to `-Repo`, independent of `-SpecRoot`) and passes with
  `spec checker accepts the clean fixture (<n> skills, 0 errors)` only when the checker
  exits 0, `errors` is empty and `checked >= 2`;
- otherwise it fails with `spec checker REJECTED the clean fixture: ...` (exit code,
  error count, checked count, first error when present);
- when `tools/fixtures/good-skills` is absent it fails with
  `no must-allow fixture: a checker that rejects everything reads green on the known-bad
  fixture alone`;
- the known-bad arm stays and still requires a non-zero exit on `tools/fixtures/bad-skills`.

The must-allow fixture is
`tools/fixtures/good-skills/good-alpha/SKILL.md` and
`tools/fixtures/good-skills/good-beta/SKILL.md`: two valid skills (lowercase-hyphen
`name` equal to the directory, `description` carrying `Use when ...` inside the first
240 characters, body well under 500 lines).

## Measurements

- `python tools/check-skills-spec.py --root tools/fixtures/good-skills --json` ->
  exit 0, `checked: 2`, `errors: []`, `warnings: []`, `duplicates: []`.
- `python tools/gate-spec-clean-fixture.py` -> exit 0, `gate: all PASS` (18 checks):
  - clean fixture: exit 0, checked >= 2, errors empty;
  - `tools/fixtures/bad-skills` is still rejected (exit 1);
  - throwaway repo built from the protocol check, checker, baseline,
    `fixtures/{good-skills,bad-skills}`, empty `notes/` and a
    `Generated 2027-01-02` dashboard: `-Repo <tmp> -SpecRoot <clean copy> -Json` exits 0
    with `{"ok":true,"checks":4,"failures":[]}`;
  - corrupting only the throwaway repo's `good-skills/good-alpha/SKILL.md` (name changed
    to `good-alpha-bad`) while `-SpecRoot` stays clean -> exit 1 with failure
    `spec checker REJECTED the clean fixture: exit 1, 1 error(s), 2 checked first:
    good-alpha\SKILL.md: name 'good-alpha-bad' != directory 'good-alpha'`;
  - removing the throwaway repo's `good-skills` -> exit 1 with failure
    `no must-allow fixture: a checker that rejects everything reads green on the
    known-bad fixture alone`.
-- `python tools/check-docs.py --root .` -> exit 0 (`check-docs: 468 markdown file(s)`, `check-docs: ok`).

## Not done, and why

Nothing outstanding. The arm covers the fixture the gate builds; it does not scan the
default roots (the existing spec check does that), so `-SpecRoot` and the clean-fixture
arm stay independent by design.
