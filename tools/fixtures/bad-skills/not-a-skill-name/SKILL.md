---
name: Not_A_Skill_Name
description: Deliberate violation of the Agent Skills spec, kept so the checker is proven to catch at least one known-bad case.
---

# not-a-skill-name

This directory exists only to be scanned and rejected by `tools/check-skills-spec.py`.

It violates three rules on purpose: the name is not lowercase/digit/hyphen, it does not match the parent
directory, and the description is far shorter than the spec's "what it does and when to use it".

README rule 7: a checker must catch one known-bad case. An instrument that has never been shown a violation
reads green when it is merely unparsed. `tools/protocol-check.ps1` runs this fixture and fails if the checker
accepts it.
