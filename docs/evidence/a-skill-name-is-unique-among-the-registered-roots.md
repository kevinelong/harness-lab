# The skill spec checker flags duplicate names and scans only the registered roots

Date: 2027-01-02
Row: docs/rows/a-skill-name-is-unique-among-the-registered-roots.json

## Change

`tools/check-skills-spec.py` gained:

- a duplicate-name error across all scanned roots: two or more non-empty frontmatter
  `name` values equal produce one error `duplicate name <name>: <file1>, <file2>` naming
  every file that holds it, and exit 1;
- `--json` carries `duplicates`, a list of `{name, files}` objects;
- `--registered` scans only `skills.customDirectories` from the omp config (default
  `~/.omp/agent/config.yml`) and `--config PATH` overrides that config path. A configured
  root that is absent is an error naming that directory; a config without
  `skills.customDirectories` is an error naming that key;
- error paths are relative to the common ancestor of the scanned roots, so two roots
  cannot produce the same display path (`root-a/same-name/SKILL.md` vs
  `root-b/same-name/SKILL.md`, or `vendor/agent-skills/skills/...` under the default
  roots). Default scan errors therefore carry a `vendor\` prefix and `--registered`
  reports the same strings for the same files.

Fixtures: `tools/fixtures/duplicate-skills/root-a/same-name/SKILL.md` and
`root-b/same-name/SKILL.md` (otherwise valid, sharing the name `same-name`), and
`tools/fixtures/clean-skills/root-a/unique-alpha/SKILL.md`,
`root-b/unique-beta/SKILL.md` (clean must-allow pair). `tools/spec-baseline.txt` was
updated to the new path prefix and accepts the real duplicate-name error.

## Measurements

- `python tools/gate-skill-duplicate-name.py` -> exit 0, `gate: all PASS`:
  - duplicate fixture: exit 1, error `duplicate name same-name: root-a\same-name\SKILL.md, root-b\same-name\SKILL.md`, `duplicates` carries `{name: same-name, files: [...]}`;
  - clean fixture: exit 0, `checked == 2`, `errors == []`, `duplicates == []`;
  - `--registered --config` throwaway configs: duplicate pair exit 1 with roots equal to the configured directories, checked 2; clean pair exit 0 checked 2; absent root exit 1 naming `absent-root`; config without `skills.customDirectories` exit 1 naming the key;
  - `--registered` against the real config: 45 SKILL.md files under its three configured directories (`~/.omp/vendor/agent-skills/skills`, `~/.omp/vendor/anthropic-skills/skills`, `~/.omp/skills`), no duplicate, every error accepted by `spec-baseline.txt`;
  - default scan: 61 SKILL.md files, duplicate `test-driven-development` in `vendor\agent-skills\skills\test-driven-development\SKILL.md` and `vendor\superpowers\skills\test-driven-development\SKILL.md` (superpowers is unregistered by design), every error accepted by `spec-baseline.txt`;
  - `tools/fixtures/bad-skills` is still rejected (exit 1).
- `powershell -NoProfile -File tools/protocol-check.ps1 -Repo <this worktree>` -> exit 0 (spec check: 61 checked, 19 errors all accepted, 3 warnings; bad fixture rejected).
- `python tools/gate-skill-description-240.py` -> exit 0 (the earlier 240-character trigger rule still holds).
- `python tools/check-docs.py --root .` -> exit 0 (`check-docs: ok`, 463 markdown files).

## Not done, and why

Nothing outstanding for this row. The registered tree has no duplicate today; the duplicate
check exists so that registering `superpowers` later fails instead of silently hiding one
of two `test-driven-development` skills.
