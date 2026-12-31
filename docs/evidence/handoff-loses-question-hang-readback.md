# Evidence - inspect_ai #7728/#7725: a handoff that looks fine hangs an unattended eval because the expert loses the user's question (2026-12-31)

Task: `handoff-loses-question-hang-readback`.

## Change

Read-only readback plus the consequence this lab records; no tool change outside this row's
gate (`tools/gate-handoff-loses-question-hang-readback.py`, seeded red at base and green
with this file). It does not change `run-plan.ps1`, `tools/rounds.ps1`, or any loop code
(the row is `kind: none`, read-only; the brief says "State the consequence, do not change
the loop").

Source: `HARNESS-NEWS-2026-12-31.md` section 2.6 (outside the seven-item shortlist), the
row `docs/rows/handoff-loses-question-hang-readback.json`, and a re-read of the two
upstream PRs on **2026-12-31** with `gh api repos/UKGovernmentBEIS/inspect_ai/pulls/{7728,7725}`
and `gh api repos/UKGovernmentBEIS/inspect_ai/releases/latest` (inside WSL).

## Source finding - UKGovernmentBEIS/inspect_ai: 14 commits in the window, release still 0.3.299

The scan counted **14 commits** and found the latest release still **0.3.299**
(`published_at 2026-12-29T21:36:11Z`), so both PRs below are merged to `main`, not shipped
in a tag. Re-read on 2026-12-31:

| PR | merged (UTC) | title (fetched 2026-12-31) |
|---|---|---|
| #7728 | 2026-12-31T14:47:41Z | fix(solver): basic_agent() no longer hangs when it hands off to a react() agent |
| #7725 | 2026-12-30T19:41:39Z | fix(agent): IndexError when a handoff's input filter returns no messages |

### #7728 (2026-12-31T14:47Z) - a `basic_agent()` -> `react()` handoff hangs an unattended eval

`basic_agent()` passed only the last assistant message to `execute_tools()`, so the expert
lost the user's question. In 0.3.224 the eval still finished. Since **0.3.225** (inspect_ai
#3992), a `react()` expert waits for user input and an **unattended eval hangs**: the
author's mock eval **hit the 15 s timeout** on **0.3.225, 0.3.298 and `main`**
(`fe0840083`). With the fix the expert sees the question, answers it and hands back to
`basic_agent()`; the eval finishes.

The fix passes the **full conversation** to `execute_tools()`, matching `react()` and
`generate()`; only the last message's tool calls run. Compatibility consequences the author
names:

- The expert receives the earlier conversation without the parent's system messages, so its
  answers and token use can change.
- **Earlier messages count toward the expert's `message_limit`:** after five tool turns, a
  custom agent with `message_limit(12)` made **4 model calls on `main` and none with the
  fix**.
- Approvers and reviewers receive the full conversation in `history`; in-place edits by an
  approver affect the next model turn.
- If an input filter such as `last_message` removes all user messages, `react()` still
  waits for an operator.

The author validated on asyncio and Trio (new test failed on `main`, passed with the fix;
the live OpenAI handoff tests passed; 30 log pairs over 15 scripted tasks without handoffs
matched; `make test` 33,307 passed with four pre-existing failures on both branches).

### #7725 (2026-12-30T19:41Z) - an empty input filter raised `IndexError`, and a reused briefing duplicated

Since **0.3.126** (inspect_ai #2352), `handoff()` checked the last message returned by the
input filter; when the filter returned `[]`, the sample failed with **`IndexError`** before
the expert ran. The loud failure is fixed with the same fallback used for a filter that
keeps only system messages: the expert receives one user message,
`Successfully transferred to expert.` The message is put in a new list so the filter can
safely reuse its own.

Reuse is the second bug: when the author reused a **one-message briefing across three
samples**, the expert received **1, 2 and then 3 copies** of the transfer message on
`main` (now one each, because the filter's list no longer gains a message). The author also
notes a `react()` parent can still raise `IndexError` if the expert adds no messages and
sets no output, and `output_filter` already handles an empty list.

## Caveat - what was read rather than run

`inspect` is installed in WSL but was **not run** for this row; no inspect_ai code was
cloned or executed, and no mock eval, timeout or `message_limit` experiment was reproduced
locally. Every number above - the **15 s** timeout on 0.3.225 / 0.3.298 / `main`, the
**4** model calls with `message_limit(12)` on `main` vs none with the fix, the 1, 2 and 3
copies on sample reuse, the test counts - is the **PR author's report** (PR bodies for
#7728 and #7725, and the news scan's section 2.6), read on 2026-12-31. What was verified
first-hand is the GitHub metadata: both PRs closed/merged at the timestamps above and the
latest release still 0.3.299. The consequence below is our reading of those reports, not a
measurement of our loop.

## Consequence for `run-plan.ps1`'s unattended rounds and brief handoffs

Read-only: `C:/Users/kevin/iimage/scripts/run-plan.ps1` is unchanged in this row; this is
the consequence the lab carries.

- **A silent hang is indistinguishable from work until the driver's clock ends it.** The
  #7728 failure mode has no error: the expert waits for user input, the session sits alive,
  and an unattended eval hangs. Our driver already carries the two backstops - the per-task
  deadline (`Get-TaskBudget` -> minutes) and the quiet window (`Get-QuietVerdict`, watching
  both tree writes and transcript growth) - and the log records which one ended the round.
  A handoff bug therefore surfaces as a **timeout or quiet end costing the whole round
  budget**, not as a failed gate or a wrong answer. When the round ends that way, the log
  should say the session was waiting/quiet, not that the task failed; the #7728 pattern is
  one cause of "the driver waited and killed a healthy-looking session".
- **A brief handoff must carry the full conversation and must not reuse a mutable list.**
  `run-plan.ps1` hands each task to a session as a single prompt file
  (`logs/brief-<task-id>-<timestamp>.md`, passed as `@"brief"`), and can resume a session
  with `--resume`. That one message is the task's whole question: if a future two-stage
  handoff drops earlier messages, the expert (the session) loses the brief and stalls with
  no error; if a one-message brief is reused across retries/resumes/samples without copying,
  the session can receive 1, 2, 3 copies of the same instruction (#7725's sample reuse).
  Any handoff we add should pass the full conversation to the expert, count earlier
  messages against any `message_limit`, and build the filtered list fresh per handoff.
- **#7725's `IndexError` is the loud sibling, not the hang.** An input filter returning `[]`
  raised `IndexError` loudly before the expert ran (since 0.3.126), and was fixed to one
  `Successfully transferred to expert.` message. For our loop the distinction matters: a
  handoff that fails loudly is visible in the round log; the one that hangs silently
  (#7728) is the one that burns a round with no failure written anywhere. So checking "the
  round exited" is not enough - the driver must see the timeout/quiet verdict, which it
  does.

## What was measured

- Base, before this evidence file existed:
  `python tools/gate-handoff-loses-question-hang-readback.py` exit **1**
  (`gate: FAIL - docs/evidence/handoff-loses-question-hang-readback.md is missing`).
- Primary sources re-read 2026-12-31 without modifying the repo: `gh api
  repos/UKGovernmentBEIS/inspect_ai/pulls/7728` -> merged_at `2026-12-31T14:47:41Z`, state
  `closed`; `.../pulls/7725` -> merged_at `2026-12-30T19:41:39Z`, state `closed`;
  `.../releases/latest` -> `0.3.299` (`2026-12-29T21:36:11Z`); both PR bodies read for the
  figures quoted above.
- After writing this file: `python
  tools/gate-handoff-loses-question-hang-readback.py` exit **0** (`gate: OK - inspect_ai
  #7728/#7725 recorded with the unattended-hang consequence`).
- `inspect` was not run; no inspect_ai test was run (caveat above).

## Not done, and why

- No change to `run-plan.ps1`, `tools/rounds.ps1`, or any loop code: read-only `kind: none`
  row, the brief says to state the consequence and not change the loop.
- No live inspect_ai reproduction (mock eval timeout, `message_limit(12)` call count,
  three-sample briefing reuse): the source reports them; re-running them would need a clone
  and pinned install, which this read-only row does not declare.
- No new plan row filed: the consequence is a pattern to watch, not a measured defect in our
  loop.

## What is now fragile

- Both fixes are on inspect_ai `main` after release 0.3.299; a later release may rename the
  fallback message or change the approver/history behaviour. Re-read the PRs or release
  notes before relying on names.
- The `message_limit` change means an expert handoff that worked before the fix can now hit
  its limit earlier: a cap sized for the last message alone may stop the expert with the
  fix.
- Our driver's timeout/quiet detection only proves the round ended; it cannot by itself
  distinguish a harness handoff hang from a slow session, so "timed out" in the log is
  evidence of silence, not of the cause.
