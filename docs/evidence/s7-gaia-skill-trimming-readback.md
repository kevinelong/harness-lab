# Evidence - amd/gaia v0.28.3-rc16 readback: first-sentence skill trimming made large models miss skills, an unattended run delivered its final-check line, and four unit tests passed on regressions (2026-12-31)

Task: `s7-gaia-skill-trimming-readback`.

## Change

Read-only readback plus the rule set we adopt; no tool change outside this row's gate.
`docs/PLAN.json` row `s7-gaia-skill-trimming-readback` (seeded files
`tools/gate-gaia-skill-trimming.py` and this file). The row's seeded gate is proved red
before this file and green after it. The finding is read back against the upstream PRs on
`amd/gaia` (fetched **2026-12-31** with `gh api repos/amd/gaia/pulls/<n>` for #12200, #12189,
#12201, #10994, #12065, and `gh api repos/amd/gaia/releases/tags/v0.28.3-rc16`) and against
the scan record (`HARNESS-NEWS-2026-12-31.md` section 2.7, section 4 table and shortlist item
7, and `SOURCES.md`). It states the tie to our 240-character trigger check
(`tools/gate-skill-description-240.py`, `tools/check-skills-spec.py`) and to our gate
fixtures (`tools/gate-*`, starting from a known-bad case).

## Source finding - amd/gaia v0.28.3-rc16, 40 commits in the scan window

Repo: `amd/gaia`, MIT. Latest final release is still **v0.28.2** (published
**2026-12-26T04:12:52Z**); `v0.28.3-rc16` is a prerelease tag published
**2026-12-31T14:34:22Z** (`prerelease=true`). The scan counted **40 commits** in the
2026-12-30T16:15Z -> 2026-12-31T16:15Z window; a re-read on 2026-12-31
(`gh api 'repos/amd/gaia/commits?since=2026-12-30T16:15:00Z&per_page=100'`) returned **43**,
so the count is a day-window count and more commits have landed since the scan's cut. The
release notes name **372 PRs and 172 issues closed since v0.28.2**.

### The four findings (primary read 2026-12-31)

| PR | merged (UTC) | title |
|---|---|---|
| #12200 | 2026-12-31T14:25:35Z | fix(gaiacpp): tell large models when to use each skill again |
| #12189 | 2026-12-31T07:59:38Z | fix(gaiacpp): deliver the answer it checked, and stop silent wrong results |
| #12201 | 2026-12-31T14:26:53Z | fix(tests): make ineffective error, token, and memory tests fail on regressions |
| #10994 | 2026-12-30T23:18:11Z | docs(skills): release testing hunts for the bugs CI can't see |

### #12200 - first-sentence skill trimming made large models miss installed skills

PR body, quoted from the fetched body:

> Large models could miss an installed skill because the skill list no longer said when to
> use it. For example, "good morning" should open the check-in skill, but the words that say
> so ("Use when the user says good morning...") had been cut. Large models now see each
> skill's full description again, unless the window is very small or `--prompt-size short`
> is set.
>
> - **Cause:** #12065 cut every skill to its first sentence for all models. The full prompt
>   still tells the model to load every skill "whose description matches", so it needs the
>   whole description.
> - **Small models are unchanged.** They keep the one-sentence list and their fast start.
> - **Cost:** about 5 KB, roughly 1,200 tokens, on a large model's first request. That gives
>   back part of #12065's saving there, and the new-chat size limits for Qwen4 go up by the
>   same amount.
>
> **Not proven yet:** the text is back, but no scenario eval was run. The next RC's full eval
> should watch `gaia_skills_selection`, `select_check_in` first.

The rule: **a skill's routing trigger is part of the description, and truncating the
description can remove the line that routes the skill**. Restoring full descriptions for
large models costs **~5 KB / ~1,200 tokens** on the first request; #12065 (merged
2026-12-31T01:07:31Z, "perf(gaiacpp): read far less before the first word") had measured
that cut as a saving (e.g. Qwen4 35B 13,083 -> 10,573 tokens on "hi"). The fix is text-only
and **not yet proven by a scenario eval** - the next RC's full eval is told to watch
`gaia_skills_selection` and `select_check_in`.

### #12189 - an unattended run handed back its own final-check line instead of the answer

PR body, quoted from the fetched body:

> An unattended `gaiacpp -p` run could do the work and then hand back "Verified: the file
> exists" instead of the answer. That line was the model's reply to GAIA's own final check.
> The answer is now delivered. Asked to copy a config file with two changes and "show me
> both files" (Qwen4):
>
> | | What the user received |
> |---|---|
> | Before (rc13) | "Checked and confirmed: `config/app_config.local.ini` exists next to the original with `port = 9090`..." and no files |
> | After | Both files in full, then "Only two lines differ: `port = 9090` and `beta = true`" |

The same PR bundles other fixes: long local chats no longer send requests bigger than the
window; **cut output is called cut** (a command that printed 24 MB was described as "saved
whole" with its middle missing, so a search could wrongly say "not there"); an argument a
tool does not have is refused by name (`file_read` with `offset` returned page one every
time); a report that names each failing test is accepted (`test_x fails. All tests pass.`
still is not); document search finds a phrase wrapping across lines or pages; `forget_everything`
with an argument is refused (it takes none, so `{"topic": "work"}` used to wipe everything);
folder names like `large-csv-2400-rows` are no longer hidden as keys; planted instructions
are recognised in more wordings; traces include the model's reasoning. Reported test
evidence: 5,763/5,788 Python tests passed on Mac/Linux with 9/3 skipped; 5,717 native tests
passed on both Windows jobs; 17 no-model corner cases and 13 real-model answer checks
passed on the Windows package at `b9984b33b`. The PR's own caveat: "A model can still
replace a correct draft with an incorrect answer."

The rule: **a claim is answered against state, not against the model's answer about the
check**. When the model answered GAIA's own final check with a confirmation line, that line
was delivered as the answer; the fix retains the checked answer and asks for clarification
once when the check gives only a confirmation.

### #12201 - four unit tests could pass even when the behaviour regressed

PR body, quoted from the fetched body:

> Four unit tests named in #12162 could pass even when the behavior they were meant to guard
> regressed. The parse-error recovery checks read a result key that `process_query` does not
> return, the memory tests accepted missing extraction or used a tautology, and the
> gateway/secret-hygiene tests only asserted when a file existed or an exception was raised.
> The updated tests now fail when those regressions happen.

Details from the PR's test plan: the parse-error recovery checks (`test_parse_error_recovery.py`)
read a result key that production does not return; the memory tests (`test_memory_mixin.py`)
accepted missing extraction or were tautological, and now mock `_extract_via_llm` and wait for
`wait_for_memory_extraction()` because post-query extraction is async; the gateway test
(`token_is_never_written_to_the_state_file`) and secret-hygiene test
(`traceback_does_not_leak_refresh_token`) only asserted inside an `if` - when the file was
absent or no exception was raised, they asserted nothing and passed. Targeted runs passed
(5 + 10 + 1 + 1 tests); full `pytest tests/unit/` and lint were not run locally in the PR.

The rule: **a test that cannot fail on the regression it names is not a test**. The four
shapes to look for are: checking a result key the producer never emits, accepting a missing
value as success, a tautological assertion, and an assertion guarded by `if file exists` /
`except` that is skipped on the exact path it should catch.

### #10994 - release testing now proves claims where they land

PR body: the v0.28.1 release passes found their worst bugs (a picture crashing Qwen4 on Loom;
the NPU model faking memory and reminders) with methods the release-testing skill never asked
for, and **every unit test had passed on all of them**. The skill now makes those methods a
step of every pass:

- **Check claims where they land.** "Remembered", "erased" or "reminder set" are proved on
  the Memory page, in Scheduled or on disk, not in the reply.
- **Same task on every model and backend the release offers**, repeated three times. One
  pass hid a fake that showed one try in three.
- **Real-size inputs and cold starts**, plus the TUI and `gaia -p` beside the desktop app.
- **Drive the app over DevTools first**; computer use stays for the window, tray and native
  dialogs, because it made passes slow.
- **Never block on a long run, and lead every update with what changed.**

## Agreement with the scan

The scan's section 2.7 headings and shortlist item 7 match the fetched PRs on every
attributed claim: #12200 quotes the same trigger loss ("Use when the user says good morning..."),
the same 5 KB / ~1,200-token cost, and the same "Not proven yet" caveat; #12189 quotes
`"Verified: the file exists"` and the `large-csv-2400-rows` and `forget_everything` fixes;
#12201 names the same four ineffective tests; #10994 lists the same new release-testing steps.
No contradiction found. The one moving number, 40 commits in the scan window against 43 on
re-read, is a day-window count, not a discrepancy in the finding.

## Tie to our 240-char trigger check and gate fixtures

- **#12200 is the exact recurrence of the skill-description truncation family** (gstack-evals
  #595's 240-character cut, agent-skills 0.6.22's routing fixes; harvest log entries 16 and
  17). Our `tools/check-skills-spec.py` enforces the trigger rule: the `Use when` phrase must
  appear within the **first 240 characters** of `description` (`TRIGGER_WINDOW = 240`), and
  `tools/gate-skill-description-240.py` proves the rule starts from a known-bad fixture (a
  description whose trigger starts past 240 is rejected; a short valid skill is accepted).
  Run on 2026-12-31 against the vendored trees, the checker reports **18 errors in 61
  SKILL.md files** (2 triggers past char 240: `constraint-driven-development` at 434, `docx`
  at 350; 16 descriptions with no `Use when` at all in the first 240), so the same failure
  mode is visible on our own vendored skills - not a fixable-by-trimming shape.
- **The 240-char check is a presence check, not a routing guarantee.** #12200 shows the
  converse of what our rule enforces: keeping the trigger text is necessary, but #12065's
  one-sentence trim left it short and the *model* still missed the skill (the check passes a
  one-sentence description whose `Use when` is inside 240 chars; the route failed anyway).
  #12200's fix is the un-proven-until-eval return of the full description (+5 KB / ~1,200
  tokens). A skill description check can only say the router text was delivered; it cannot
  claim routing happened without a `gaia_skills_selection`-style eval.
- **#12189** is claim-vs-state at the final check: a gate or check must read the checked
  state, not the model's summary of it.
- **#12201** is the reason `gate-*` checks in this repo start from a known-bad case: the four
  shapes (wrong result key, missing-value accepted, tautology, assertion guarded by an `if`
  that is skipped on the failure path) are exactly what
  `tools/gate-skill-description-240.py`, `tools/gate-gaia-skill-trimming.py` and the other
  seeded gates avoid by asserting the failure on a bad fixture before the fix and the pass on
  a good fixture after.
- **#10994**'s "prove where claims land, not in the reply" is the same rule as
  `skill://lab-evidence-discipline`: a claim is checked against the artefact (page, disk,
  test output), not the agent's report of it.

## What was measured

- Base, before this file existed:
  `python tools/gate-gaia-skill-trimming.py` exit **1** (`gate: FAIL -
  docs/evidence/s7-gaia-skill-trimming-readback.md is missing`);
  `python tools/check-docs.py --root .` exit **1** (only `notes/INDEX.md` stale, missing this
  task's driver-created turn note).
- Primary sources fetched 2026-12-31 without modifying the repo: `gh api
  repos/amd/gaia/pulls/{12200,12189,12201,10994,12065}` (titles, merge timestamps, bodies);
  `gh api repos/amd/gaia/releases/tags/v0.28.3-rc16` -> prerelease, `published_at
  2026-12-31T14:34:22Z`, release notes "372 PRs and 172 issues closed since v0.28.2";
  `gh api repos/amd/gaia/releases?per_page=10` -> latest final `v0.28.2`
  (2026-12-26T04:12:52Z);
  `gh api 'repos/amd/gaia/commits?since=2026-12-30T16:15:00Z&per_page=100'` -> 43 commits.
- `python tools/check-skills-spec.py` on 2026-12-31: 61 SKILL.md files checked, errors=18,
  warnings=3.
- `python tools/gate-skill-description-240.py` exit **0** (240-char trigger gate still
  proves the bad fixture is rejected and the short valid skill passes).
- After writing this file: `python tools/gate-gaia-skill-trimming.py` exit **0**;
  `python tools/check-docs.py --root .` exit **0** (after `tools/notes-index.ps1`).

## Not done, and why

- No port of the rules into a local tool and no live GAIA run: read-only row (`kind: none`),
  no clones, installs or inference; a checker/eval port is 1-2 h and belongs to its own row.
- #12200's routing fix is **not proven by an eval** (the PR says so itself); this readback
  does not count the text change as a routing measurement.
- The upstream repo was not cloned; verification is through the GitHub API (titles, merge
  timestamps, PR bodies, release tags, commit count) and the scan record, not an installed
  build.
- The "40 commits" figure is the scan's count for its 16:15Z -> 16:15Z window; the re-read
  returned 43 for the same window start, so the exact count moves with the cut.

## What is now fragile

- The rules are on `main` and in `v0.28.3-rc16`, a prerelease; the next RC's full eval
  (`gaia_skills_selection`, `select_check_in`, `gaia_code`, `gaia_files`, `rag_quality`) is
  where #12200 and #12189 are confirmed or contradicted. Re-read the eval before citing the
  fix as effective.
- `v0.28.3-rc16` is not the latest final release (`v0.28.2` is); installers do not offer it.
- Our `tools/check-skills-spec.py` 240-character trigger rule is a string-presence check; it
  guarantees neither routing nor activation and should never be cited as a lift measurement.
