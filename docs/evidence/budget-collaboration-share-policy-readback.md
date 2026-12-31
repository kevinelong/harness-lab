# Evidence - arXiv 2612.48433 "Can LLM agents collaborate rationally under a budget?" readback (2026-12-31)

## Change

Read-only readback. **Files changed: none today** beyond this evidence file and the row's seeded
gate `tools/gate-budget-collaboration-readback.py` (`kind: none`). No harness-lab tool, config,
brief template or worker script was changed. `plan-loop/scripts/run-plan.ps1` was read, not edited.

Gate at base, before this file existed (2026-12-31):

```
$ python tools/gate-budget-collaboration-readback.py
gate: FAIL - docs/evidence/budget-collaboration-share-policy-readback.md is missing
exit=1
```

After this file: exit 0 (`gate: OK - 2612.48433 recorded with its brief-disclosure consequence`).

## Source finding - arXiv 2612.48433 "Can LLM agents collaborate rationally under a budget?"

- Authors: Christian Poelitz, Siân Lindley. Categories cs.AI, cs.HC.
- **Submitted 2026-12-30T13:21Z; announced 12-31** (scan: `HARNESS-NEWS-2026-12-31.md`
  section 1.6; `SOURCES.md:2008`).
- Primary abstract read 2026-12-31 at https://arxiv.org/abs/2612.48433. The abstract states the
  design and the directional findings; the scan, reading the primary plus Agents Watch 12-31,
  carries the exact percentages and counts reproduced below.

### Design

Two `gpt-6-luna` instances share a **budget for moves and messages** in **2,160 self-play mazes**
over **two studies**. An **exact Bayesian benchmark** separates two failure sources: **unshared
evidence** (a clue one agent holds and the other never receives) versus **imperfect evidence
integration** (evidence shared but not used correctly). That split is the paper's method: a team
score alone cannot say which gap a budget presses on.

### Measured (Agents Watch 12-31)

| measurement | result |
|---|---|
| task success at budget factor 3.0 vs 1.0 | **100%** of mazes at 3.0, **15%** at 1.0 |
| raising the budget mid-game, 1.0 -> 1.5 | won **20 of 20** mazes |
| which gap tighter budgets widened | the gap from **unshared evidence**, with **no detectable increase in the integration gap** |
| disclosure at the tightest budget | agents stated **70%** of decisive clues, only **19%** of confirming ones |
| persistent conversation history | teams with persistent history **reported more** than the same content given as instructions |

Reading: tighter budgets made the agents **plan better and execute worse** (the abstract: "Tighter
budgets improved the agents' initial plans but not their execution"). Agents also communicated
more selectively - prioritising clues that could change a teammate's choice over clues that
merely confirm it. The fix is therefore a **disclosure policy**, not more reasoning: what changes
is what an agent chooses to put on the wire when messages cost budget. Persistent history moved
teams to report more (and, per the abstract, to "develop more consistent reporting conventions
and show smaller sharing and integration gaps").

## Caveats

- **Two instances of one model** (`gpt-6-luna`) in a **narrow maze** task; no cross-model or
  open-domain replication is claimed.
- **Absolute rates depend on the full-information construction** of the exact Bayesian benchmark,
  so 100% and 15% are properties of that benchmark, not universal success rates.
- **Style effects come from brief manipulation**: the persistent-history-vs-instructions contrast
  and the reporting-style findings were produced by changing the brief, not by an autonomous
  style change.
- The "reported more than the same content as instructions" wording is the scan's (Agents
  Watch 12-31); the abstract itself says teams with access to earlier conversations "developed
  more consistent reporting conventions and showed smaller sharing and integration gaps". The
  contrast with instructions is not restated in the abstract.

## Consequence for `plan-loop/scripts/run-plan.ps1` worker briefs

`plan-loop/scripts/run-plan.ps1` writes each worker a **one-shot brief** (`run-plan.ps1:2109`, a
PowerShell here-string) containing the task id, title, acceptance and the standing rules, saved
under `logs/` and passed as `@file` to a fresh session (`run-plan.ps1:2145-2148`). There is no
persistent conversation between turns or between workers; what a worker knows is only what the
brief and the task tree disclose.

The paper's findings map onto that honestly as a **disclosure question, not a reasoning limit**:

- One-shot instructions mean **what gets shared (disclosed) in the brief is a policy decision**,
  the same way message disclosure was in the mazes: a brief that withholds context, an earlier
  turn's finding, or the state note is measuring a disclosure policy, not the model's reasoning.
- The paper's tighter-budget result says a constrained channel makes agents plan better and
  execute worse and share decisive clues at 70% vs confirming at 19%. If our briefs are treated as
  a constrained channel, the analogue is that a brief which omits a *decisive* clue (a declared
  file, an acceptance gate, a failed prior attempt) costs execution, not reasoning.
- The persistent-history result is a warning in the other direction: history moved teams to
  **report more** and to be more consistent, so a brief that carries persistent context is not
  automatically better calibrated - it changes reporting behaviour too.
- **Not measured here**: this readback does not measure our briefs; no budget or disclosure
  experiment was run on `run-plan.ps1` and **no change was made today**. The row records the
  consequence only. A future row that wanted to test it would vary the disclosed context in a
  brief and score the same task (two-arm brief test), not assert a change from this paper alone.

## Verification, run 2026-12-31

Before this file existed: `python tools/gate-budget-collaboration-readback.py` -> exit 1
(`evidence ... is missing`).

CLAIM | gate: python tools/gate-budget-collaboration-readback.py exits 0 | date: 2026-12-31 | evidence: docs/evidence/budget-collaboration-share-policy-readback.md

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-31 | evidence: docs/evidence/budget-collaboration-share-policy-readback.md

CLAIM | gate: python tools/check-claims.py --root . exits 0 | date: 2026-12-31 | evidence: docs/evidence/budget-collaboration-share-policy-readback.md

After this file, on this worktree (2026-12-31):

```
$ python tools/gate-budget-collaboration-readback.py
gate: OK - 2612.48433 recorded with its brief-disclosure consequence
exit=0

$ python tools/check-docs.py --root .
check-docs: ok
exit=0

$ python tools/check-claims.py --root .
check-claims: ok
exit=0
```

## Not measured here

- The paper's full text was not read; the exact percentages (100%, 15%, 20 of 20, 70%, 19%),
  the 2,160 mazes and the "two studies" split are quoted from `HARNESS-NEWS-2026-12-31.md`
  section 1.6 and `SOURCES.md:2008`, which record the scan reading the primary plus Agents Watch
  on 2026-12-31. The abstract at https://arxiv.org/abs/2612.48433 was read directly and agrees on
  design and direction.
- No experiment on `run-plan.ps1` worker briefs was run; the consequence is a stated mapping, not
  a replication.
- `notes/INDEX.md` was regenerated with `tools/notes-index.ps1` after this turn's note landed, so
  `check-docs.py` passes; that is the generated index, not a hand edit.
