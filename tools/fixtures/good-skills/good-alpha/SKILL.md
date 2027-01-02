---
name: good-alpha
description: A valid must-allow fixture skill good-alpha that every rule of the Agent Skills spec accepts. Use when proving the spec checker accepts a clean fixture instead of rejecting every skill.
---

# good-alpha

Clean must-allow fixture for `tools/check-skills-spec.py`: valid on every rule, so the checker must
accept it (exit 0, checked >= 2, errors empty) beside the known-bad fixture it rejects.
