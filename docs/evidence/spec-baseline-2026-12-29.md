# Evidence - spec baseline accounts for every vendored skill-spec error (2026-12-29)

Task: `the-spec-baseline-accounts-for-its-findings`.

## Change

`tools/spec-baseline.txt` now records all **18** errors `tools/check-skills-spec.py` reports over the
default roots (`~/.omp/vendor` and `~/.omp/skills`, 61 SKILL.md files checked). Each line is
`<exact error> | accepted 2026-12-29: <reason>`, naming the vendored pack, its pin, and where the fix
lives. No skill tree was edited: every finding is in a pinned third-party pack this repository does not own.

The 18 errors are all produced by the trigger-prefix rule (landed 2026-12-17):

| pack | pin | errors |
|---|---|---|
| `anthropics/skills` (`anthropic-skills`) | `683bc88e` | 16: 14 descriptions with no `"Use when"` in the first 240 chars (academy-guide, algorithmic-art, brand-guidelines, canvas-design, claude-api, discernment-nudge, frontend-design, internal-comms, pdf, pptx, theme-factory, web-artifacts-builder, webapp-testing, xlsx), plus template (no trigger), plus docx (`Use when` at char 350) |
| `addyosmani/agent-skills` (`agent-skills`) | `1401c8b8` | 1: constraint-driven-development `Use when` at char 434 |
| `obra/superpowers` (`superpowers`) | `8ca22dba` | 1: brainstorming, no `"Use when"` |

The three 500-line body warnings (claude-api 605, subagent-driven-development 568, writing-skills 681)
are warnings, not errors, and are not part of what `spec-baseline.txt` tracks (the gate compares
`report.errors` only).

### Two stale entries deleted

Both entries that stopped reproducing were removed rather than left to be silently accepted:

- `anthropic-skills\skills\claude-api\SKILL.md: description 1068 > 1024` - the vendored description
  now measures **1017** chars (re-pocketed via the checker's own `front_matter()` on the pinned
  tree), under the 1024 limit.
- `anthropic-skills\template\SKILL.md: name 'template-skill' != directory 'template'` - the vendored
  template's `name:` is now `template`, matching its directory.

## Acceptance, measured 2026-12-29

CLAIM | gate: python tools/gate-spec-baseline.py exits 0 | date: 2026-12-29 | evidence: docs/evidence/spec-baseline-2026-12-29.md

At base (before this change), `python tools/gate-spec-baseline.py`:

```
info  spec-baseline.txt: 2 accepted entries
FAIL  every reported error appears in the baseline  18 new: [...]
FAIL  no baseline entry is stale  2 stale: ['anthropic-skills\\skills\\claude-api\\SKILL.md: description 1068 > 1024', "anthropic-skills\\template\\SKILL.md: name 'template-skill' != directory 'template'"]
FAIL  protocol-check reports no 'not in spec-baseline.txt' failure  ['spec check: 18 error(s) not in spec-baseline.txt (61 checked)']
gate: 10 check(s), 3 failed
exit=1
```

After the baseline update, the same gate:

```
info  spec-baseline.txt: 18 accepted entries
PASS  spec-baseline.txt has accepted entries
PASS  every baseline entry is '<error> | <dated reason>'
PASS  check-skills-spec.py --json returns a report
info  check-skills-spec.py: 18 error(s), 61 checked
PASS  every reported error appears in the baseline
PASS  no baseline entry is stale
PASS  protocol-check -Json returns a JSON object
PASS  protocol-check reports no 'not in spec-baseline.txt' failure
PASS  the known-bad fixture still makes check-skills-spec.py exit non-zero
PASS  no baseline entry is a wildcard or empty
PASS  check-docs.py --root . exits 0
gate: 10 check(s), 0 failed
exit=0
```

`powershell -NoProfile -File tools/protocol-check.ps1 -Repo . -Json` no longer contains a failure
matching `not in spec-baseline.txt`. Its remaining failures in this worktree are the two unrelated
arms, absent from the base branch's own protocol gate work: `notes/INDEX.md is stale - run
tools/notes-index.ps1 (4 missing)` and `dashboard.html is missing`.

Unaccepted errors still fail. The known-bad fixture, run 2026-12-29:

```
$ python tools/check-skills-spec.py --root tools/fixtures/bad-skills
checked 1 SKILL.md files in tools\fixtures\bad-skills
errors=3 warnings=0
  not-a-skill-name\SKILL.md: name 'Not_A_Skill_Name' is not lowercase/digit/hyphen
  not-a-skill-name\SKILL.md: name 'Not_A_Skill_Name' != directory 'not-a-skill-name'
  not-a-skill-name\SKILL.md: no trigger phrase ("Use when ...") in the first 240 characters of description
exit=1
```

and `protocol-check.ps1 -Repo . -SpecRoot tools/fixtures/bad-skills -Json` reports
`spec check: 3 error(s) not in spec-baseline.txt (1 checked)` - proving the new-error branch still
rejects strings absent from the baseline.

`python tools/check-docs.py --root .` (2026-12-29, after this evidence file was written):

```
check-docs: 385 markdown file(s) under C:\Users\kevin\harness-lab-work\the-spec-baseline-accounts-for-its-findings
check-docs: ok
exit=0
```

## Not measured here

No vendored pack was edited and no pin was moved; the 18 errors stay until upstream fixes them or a
pin bump does. `spec-baseline.txt` is measured against the live `~/.omp/vendor` and `~/.omp/skills`
trees, so any future upstream change will surface as new errors (or stale entries) at the next run.
