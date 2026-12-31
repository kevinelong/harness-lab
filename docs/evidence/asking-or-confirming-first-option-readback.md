# Evidence - arXiv 2612.49042 "Asking or Confirming?" readback (2026-12-31)

## Change

Read-only readback. **Files changed: none today** beyond this evidence file and the row's seeded
gate `tools/gate-asking-or-confirming-first-option-readback.py` (`kind: none`). No ask form, brief
template, tool or config in the harness lab was changed.

Gate at base: `python tools/gate-asking-or-confirming-first-option-readback.py` exited 1
(`docs/evidence/asking-or-confirming-first-option-readback.md is missing`). After this file:
exit 0 (`gate: OK - 2612.49042 recorded with its option-order consequence`).

## Source finding - arXiv 2612.49042 "Asking or Confirming? How People and Simulated Users Answer AI Agents' Clarifying Questions"

- Authors: Zihan Chen, Di Zhu, Zixuan Li, Lei Nico Zheng. Categories cs.CL, cs.AI, cs.HC, cs.SE.
- Submitted 2026-12-30T18:24Z; announced 12-31 (scan row: `HARNESS-NEWS-2026-12-31.md` section 1.7;
  `SOURCES.md:2011`).
- Read primary abstract 2026-12-31 at https://arxiv.org/abs/2612.49042. Every figure below matches
  the scan; **no correction needed**.

Abstract's counts: **21,289** clarifying multiple-choice questions that agents put to more than
**3,000** people in two public logs, **SWE-chat** and **Agent Arena**.

| population (log) | take the agent's first option | answer something else | leave the question open |
|---|---|---|---|
| developers working with coding agents (SWE-chat) | **59%** | **31%** | **10%** |
| general users (Agent Arena) | **33%** | **46%** | **21%** |

The agent writes the options itself, "usually puts its favourite first, and may mark it as
recommended" - so the abstract frames the question as "is the agent asking or confirming?". A menu
the agent writes with its favourite first is **confirmed more than asked**: option order is not
neutral.

## LLM user simulators differ from people

On a sample of the same questions given to LLM-based user simulators:

- People leave the menu (type their own answer or give none) in **17%** of sampled questions for
  developers and **34%** for general users.
- Three Claude models acting as the user leave the menu in **at most 4%**, even when told how often
  people do.
- Once on the menu, Claude Opus 5.6 takes the first option about as often as people do, so most of
  the simulators' surplus of first options is a user who never walks away from the menu.
- The paper recommends evaluations with simulated users report two model-free baselines: the
  **first-option rule** and **fixed answer rates**. Asked for probabilities instead of an answer,
  Opus predicts which option a person will take better than those fixed rates do.

## Caveats

- **Public chat logs, not a controlled experiment**: SWE-chat and Agent Arena are observational
  logs (self-selected users); "developers" and "general users" are the logs' two populations.
- **Multiple-choice menus only**: the 59% / 33% shares are for agent-authored menus; open-ended
  questions, free-text prompts and non-menu ask forms are outside the measurement.
- 59% is the share of items where the first option was taken, not a per-question causal order
  effect measured by randomising order; the recommended-first framing comes from the abstract's
  own reading (agents usually put their favourite first and may mark it recommended).
- Simulator findings cover sampled questions and three Claude models.

## Consequence for our ask forms and brief menus

- Our `ask` tool forms (omp HTML forms in the terminal) are **agent-authored radio groups,
  checkbox groups and booldeck cards**, with an automatic "Other" free-text answer; options can be
  preselected and marked as recommended. Agent-written briefs and question notes
  (e.g. `docs/QUESTIONS-2026-12-31.md`, manager briefs) likewise present a recommended option
  first.
- Consequence: **a recommended option placed first is confirmed more than asked; order is not
  neutral.** A first-option count on our own ask forms is an upper bound on genuine agreement.
- Working rule for our forms and brief menus: do not present the agent's favourite first and read
  the answer as an open ask - say when an option is a recommendation and treat acceptance as a
  confirmation; where the choice matters, put the neutral or least-biased order first or vary the
  order.
- For any harness comparison that uses an LLM user simulator, report the first-option rule and
  fixed answer rates alongside simulator agreement; a simulator that never leaves the menu inflates
  agent agreement with its own recommendation.
- **Files none today**: no form template, brief, simulator harness or config was edited by this
  row; this is the recorded consequence only.

## Verification

- `python tools/gate-asking-or-confirming-first-option-readback.py` - exit 1 before this file
  (missing evidence), exit 0 after (`gate: OK - 2612.49042 recorded with its option-order
  consequence`), run 2026-12-31.
- Repository suite gate (2026-12-31): `python tools/check-docs.py --root .` and
  `python tools/check-claims.py --root .` exit 0 on this worktree.
