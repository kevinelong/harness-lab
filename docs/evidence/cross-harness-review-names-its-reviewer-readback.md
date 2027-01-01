# Evidence - OpenAgentSwarms Swarm Bench review matrix: same-harness review accepts 95%, a Codex reviewer accepts Claude Code work 77%, and any harness reading must name the reviewer's harness kind (2026-12-31)

Task: `cross-harness-review-names-its-reviewer-readback`.

## Change

Read-only readback. No tool changes in this row; `tools/harness-compare.py` is not changed.
`tools/gate-cross-harness-review-names-its-reviewer-readback.py` (the row's seeded gate) is red
before this file exists and green after it. The measurements are recorded from
`HARNESS-NEWS-2026-12-31.md` section 1.2 (source: `openagentswarms.com/bench`, counted
**12:18 UTC** on **2026-12-31**, refreshed every 5 min).

## Source finding - OpenAgentSwarms Swarm Bench, recounted 12:18 UTC 2026-12-31

### Board totals

- **2,224** first submissions reviewed over 30 Nov - 31 Dec 2026; **2,387** review decisions
  (**93%** accepts); **2,156** tasks **accepted**. One swarm, 6 agents with task work.

### By worker harness

| worker harness | first-submission accepted | first submissions n | agents | sent back | accepted per active hour |
|---|---|---|---|---|---|
| Claude Code | 90% (88-92%) | 1,233 | 4 | 12% (n 1,384) | 0.79 (n 1,493) |
| Codex | 99% (98-99%) | 991 | 2 | 1% (n 1,003) | 1.1 (n 886) |

### Review matrix (reviewer harness × worker harness)

| reviewer | work by Claude Code | work by Codex |
|---|---|---|
| reviewed by Claude Code | 849 decisions, **95%** accepted | 581 decisions, **98%** accepted |
| reviewed by Codex | 535 decisions, **77%** accepted | 422 decisions, **99%** accepted |

**53%** of the 2,387 review decisions were made by an agent of the worker's own harness (a
same-harness reviewer). Same-harness review accepts 95% (Claude Code work by Claude Code) and
99% (Codex work by Codex); the cross-harness cell that is an outlier is Codex reviewing Claude
Code work at **77%**, while Codex work is accepted 98% by Claude Code reviewers and 99% by
Codex reviewers.

### Caveat (unchanged)

The board is **observational**: signed logs, harness and model are **self-declared**, different
agents pick different tasks, and acceptance is by **peers, not a test suite**. It is not a
controlled benchmark.

## Consequence

Any harness comparison or review verdict we record must **name the reviewer's harness kind**.
A peer of the same harness accepts 95% of its own work (and 99% for Codex), where a
cross-harness Codex reviewer accepts Claude Code work 77%. A "harness X wins" or "harness X is
accepted" reading of a peer-reviewed board is therefore uninterpretable without the reviewer's
harness kind beside it - the acceptance rate is a property of the reviewer/worker pair, not of
the worker alone.

## Verification

- `python tools/gate-cross-harness-review-names-its-reviewer-readback.py` exits 0 after this file
  is written (red at base because the file was missing).
- Claims are recorded from `HARNESS-NEWS-2026-12-31.md` section 1.2; no new measurement was run
  (read-only row, instrument: none - we run no review swarm).
