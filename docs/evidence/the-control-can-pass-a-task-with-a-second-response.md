# Evidence: the plain control can pass a task on its second response

Task: `the-control-can-pass-a-task-with-a-second-response`
Date: 2026-12-14
File: `tools/harness-compare.py`

## What changed

The production path already gave `PlainHarness` two sessions (`max_sessions = 2`) and handed session 2
the failing gate's output, wrote one attempt record per session, and printed `first_run` beside `assisted`
in the report. What the selftest lacked was proof of **both** directions through the control's own reply
plumbing (chat completion -> `<file>` block -> disk):

- `StubServer` now takes an optional `handler` (default `StubModelHandler`) so the selftest can script
  replies.
- The old `FixesOnlySecond` stub, whose helper script wrote files directly and bypassed the plain arm's
  file-block parser, is replaced by two runs of the real `PlainHarness` through `run_matrix` against a
  scripted chat-completion server over `docs-gate-conflict-marker`:
  1. **Fix on second response**: reply 1 is a `<file>` block that edits `docs/SUBSTRATES.md` while leaving
     the seeded conflict markers (gate red); reply 2 is a `<file>` block carrying the reference fix. The
     selftest asserts the cell scores `assisted`, `first_run = 0` / `assisted = 1`, exactly three model
     requests (canary + two sessions), session 2's prompt carries `The acceptance command printed:` and
     `Your previous attempt failed`, and the report row prints `0/1` first_run beside `1/1` assisted.
  2. **Still wrong on second response**: reply 2 is another wrong `<file>` block. The selftest asserts the
     cell stays `failed`, `first_run = 0` / `assisted = 0`, the results file holds both attempts with
     `(session, outcome, changed) == [(1, 'failed', True), (2, 'failed', True)]`, and the report row prints
     `0/1` first_run beside `0/1` assisted. `changed = True` on both attempts is the distinction: the file
     blocks were applied, so the zero is about the model's edit, not plumbing that never writes a file.

## Measurement

Command: `python tools/harness-compare.py --selftest` (exit 0, 187.97 s)

Relevant output lines:

```
harness-compare: plain     canary ok (7 prompt token(s), 0.1 s)
harness-compare: plain     docs-gate-conflict-marker        assisted
harness-compare: plain     canary ok (7 prompt token(s), 0.1 s)
harness-compare: plain     docs-gate-conflict-marker        failed
...
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, a silent one refused, an incomplete row refused,
every attempt on disk, an oversized prompt refused, a smaller configured context named on its row and beside
the refusals while the served size is not, --report from the file alone, a resumed file skips what it measured
and retries a refusal, the plain arm driven through one session and its file blocks applied, a first prompt
built only after the copy and its seed exist, a control whose second reply carries the reference fix scored
assisted while one whose second reply stays wrong stayed failed with both edits applied and the assisted count
shown beside first_run, time and tokens per solved task on a stub file with a first-session and a
second-session solve, a tie and overlapping intervals ranking nothing, a separated interval ranked, a
correction appended after its report was first written rendered in it while an uncorrected file prints no
such heading and an incomplete one is refused, a new run report name paired with its results file and never
with an older report)
```

The selftest also verifies the real tree is byte-identical before and after (snapshot comparison).
