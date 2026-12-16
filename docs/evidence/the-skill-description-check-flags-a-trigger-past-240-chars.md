# The skill description check flags a trigger clause past 240 characters

Date: 2026-12-16
Row: docs/rows/the-skill-description-check-flags-a-trigger-past-240-chars.json

## Change

tools/check-skills-spec.py now requires a trigger phrase ("Use when ...", case-insensitive)
within the first 240 characters of every non-empty `description`. A trigger starting at
index >= 240, or absent, is an error naming 240 and the trigger prefix; the 1024-character
cap and all existing rules stay unchanged.

## Measurements

- `python tools/gate-skill-description-240.py` -> exit 0:
  `gate-skill-description-240: OK - a trigger past 240 chars is rejected; a short skill passes`
  (fixture with 260-char prefix then "Use when ..." is rejected with
  `trigger phrase ("Use when") starts at character 260, past the 240-character prefix`;
  short valid skill is accepted).
- Boundary probe: trigger starting at index 239 -> exit 0, no errors; at index 240 -> exit 1
  with the 240-character trigger error.
