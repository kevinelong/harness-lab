# Evidence - amd/gaia #12200/#12201/#10994 readback: trimming every skill description to its first sentence made large models miss installed skills (2026-12-31)

Task: `skill-description-trim-loses-installed-skill-readback`.

## Change

Read-only readback: this file records the finding and its consequence for our
`tools/check-skills-spec.py` 240-character trigger check and the `gate-*` known-bad-fixture
rule. No tool change; `tools/check-skills-spec.py` is left as it is.

Sources: `HARNESS-NEWS-2026-12-31.md` section 2.7 (scan of `amd/gaia` in the
2026-12-30T16:15Z -> 2026-12-31T16:15Z window, released as prerelease `v0.28.3-rc16`,
2026-12-31T14:34Z), and the same upstream PRs already read in
`docs/evidence/s7-gaia-skill-trimming-readback.md`.

## #12200 - cutting every skill description to its first sentence made large models miss installed skills

- Merged **2026-12-31T14:25Z** (title: `fix(gaiacpp): tell large models when to use each skill again`).
- **Cause:** **#12065** had cut every skill description to its **first sentence** for all
  models. That removed the trigger text - for example **"Use when the user says good morning..."** -
  so a **large model never loaded the check-in skill** even though the skill was installed.
- **Fix:** large models now see the **full description again**, unless the context window is
  very small or `--prompt-size short` is set. **Small models are unchanged** (they keep the
  one-sentence list and their fast start).
- **Cost:** about **5 KB**, roughly **1,200 tokens**, on a large model's first request - giving
  back part of #12065's saving there.
- **Caveat:** the PR says it is **not proven yet** - the text is back, but **no scenario eval
  was run**. The next RC's full eval should watch `gaia_skills_selection`, `select_check_in`
  first. This readback does not count the text change as a routing measurement.

## #12201 - four unit tests could pass even when the behaviour regressed

- Merged **2026-12-31T14:26Z** (title: `fix(tests): make ineffective error, token, and memory tests fail on regressions`).
- Four tests passed on a **regression** because their assertions could not fail on the
  broken path:
  - parse-error recovery checks read a result key (`process_query` returns no such key);
  - memory tests accepted a missing extraction, or used a tautology;
  - gateway/secret-hygiene tests only asserted when a file existed or when an exception was
    raised - so the regression path asserted nothing.
- Now they fail on the regression.

## #10994 - the release-testing skill makes "Check claims where they land" a step of every pass

- Merged **2026-12-30T23:17Z** (title: `docs(skills): release testing hunts for the bugs CI can't see`).
- **"Check claims where they land"** is now a step of every pass: remembered / erased /
  reminder set is proved **on the Memory page, in Scheduled, or on disk** - **not in the reply**
  (a fake memory and fake reminders passed every unit test).
- The same task is repeated **three times** on every model/backend, because a single pass
  hid a fake that showed one try in three; plus real-size inputs and cold starts, TUI and
  `gaia -p` beside the desktop app, and drive the app over DevTools first.

## Consequence for our 240-character trigger check and `gate-*` known-bad fixtures

- **Exact recurrence of the truncation family.** `tools/check-skills-spec.py` enforces that
  the trigger phrase (`Use when ...`) must appear within the **first 240 characters** of
  `description` (`TRIGGER_WINDOW = 240`), with `tools/gate-skill-description-240.py` proving
  the rule starts from a known-bad fixture (trigger at 260 rejected, short valid skill
  accepted). #12200 is the same failure one step downstream: a description can keep its
  trigger inside 240 characters and still be trimmed enough that the model misses the skill.
- **Measured on 2026-12-31** (`python tools/check-skills-spec.py --json`):
  **61 SKILL.md files checked, errors=18** (warnings=3) - **18 of 61 descriptions flagged**
  by the 240-character trigger rule (2 triggers past char 240: `constraint-driven-development`
  at 434, `docx` at 350; 16 descriptions with no `Use when` in the first 240 characters).
  The check is a presence check in the first 240 characters, not a routing guarantee; do not
  cite it as activation or a lift measurement.
- **`gate-*` known-bad-fixture rule.** #12201 is the reason every `gate-*` check starts
  from a known-bad fixture that must fail before the fix: a gate whose assertion only holds
  when a file exists or an error is raised (or that reads a key the producer never returns)
  passes on the regression. Our seeded gate for this row
  (`tools/gate-skill-description-trim-loses-installed-skill-readback.py`) is red before this
  file exists and green after.
- **"Prove where claims land."** #10994 mirrors `skill://lab-evidence-discipline`: prove a
  claim on the artefact (page, disk, test output, gate exit), not in the reply - and repeat a
  task three times when one pass can hide a one-in-three fake.

## What was measured

- Base, before this file existed:
  `python tools/gate-skill-description-trim-loses-installed-skill-readback.py` exit **1**
  (`gate: FAIL - docs/evidence/skill-description-trim-loses-installed-skill-readback.md is missing`).
- `python tools/check-skills-spec.py --json` (2026-12-31): 61 checked, 18 errors, 3 warnings.
- `python tools/gate-skill-description-240.py` exit **0** (known-bad fixture rejected, short
  valid skill accepted).
- After writing this file: `python tools/gate-skill-description-trim-loses-installed-skill-readback.py`
  exit **0** (`gate: OK - gaia #12200/#12201/#10994 recorded with the skill-routing consequence`).

## Not done, and why

- No change to `tools/check-skills-spec.py` (row note: read-only) and no live GAIA run or
  scenario eval - #12200 is **declared unproven by its own page**; the next RC eval watching
  `gaia_skills_selection` is where it is confirmed or contradicted.

## What is now fragile

- #12200's routing fix is text-only and unproven until the next RC's full eval
  (`gaia_skills_selection`, `select_check_in`); re-read that eval before citing it as a lift.
- Our 240-character trigger check remains a string-presence check; it cannot detect a
  description that is trimmed or routed poorly while still keeping `Use when` inside 240 chars.
