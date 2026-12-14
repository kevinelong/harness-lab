# Rows the dispatch cannot run, measured 2026-12-14 01:00

The overnight loop exposed this within its first two rounds: `harness-lab` ran twice, the driver reported
`nothing runnable (done=7, pending=37)`, and each round ended by releasing the claim. A worker had run and committed
(`plan-stale/the-resident-size-is-read-from-the-loader-20261214-003118`), and the driver still let the row go, because
its acceptance is a sentence, not a command:

> `llama-server loading D:/models/inkling-2-mini must log a CPU_Mapped model buffer size, that number must be recorded in
> docs/, and it must be within 10% of the transcript's 20 GB or the discrepancy named; python tools/check-docs.py --root
> . must exit 0`

The driver's own rule (`plan-loop/scripts/run-plan.ps1`, PREFLIGHT):

> **unclassified** the acceptance names no runnable command, or names one that is not at the base commit: nothing was
> measured, so the row goes back to its author with the reason. This is not a verdict on the work.

## Counts, by the same rule

First token of `acceptance` is a runner (`powershell`, `pwsh`, `python`, `bun`, `cargo`, `npm`, `node`, `bash`,
`cmd`, `dotnet`, `go`, `make`):

**This is an approximation, and the driver's preflight is the authority.** A sentence whose first word is prose can still
be runnable when a command appears later in it - iimage's four pending rows all begin with prose, and all four came back
**released** from `-Preflight -DryRun` because the extractor found a command inside the sentence and it failed at base.
Read the table as "rows whose acceptance does not open with a command", and take the classification from
`docs/PREFLIGHT-HARNESS-2026-12-14.md`.

| project | row files | runnable | prose acceptance |
|---|---|---|---|
| iimage | 225 | 95 | 130 |
| first-circle | 7 | 7 | 0 |
| lumen | 21 | 3 | 18 |
| fc | 28 | 10 | 18 |
| model-pack-safety | 8 | 8 | 0 |
| local-video-models | 1 | 1 | 0 |
| local-voice-models | 1 | 1 | 0 |
| local-llm-lab | 16 | 15 | 1 |
| harness-lab | 44 | 31 | 13 |
| kevin-long-resume-project | 3 | 3 | 0 |
| freecad-keeper | 3 | 3 | 0 |

Most of iimage's 130 are already `done` (225 files against 224 ledger rows), so the live cost is the pending ones:
**lumen 18, fc 18, harness-lab 13**. Those three queues are exactly the ones the night could not work.

## What the rows look like

- **lumen**: `lumen play <dir> --seconds 8 over three 3 s files logs both boundaries` - a description of a manual check.
  The binary and the subcommand exist; the sentence is not a command line.
- **fc**: `A program that says \`screen size is 320 by 240\` runs with a 320x240 logical screen` - a behavioural claim
  with no test named.
- **harness-lab**: `` `--report` renders a `Corrections` section whenever the results file has one `` - a claim about a
  tool's output; the tool and its tests exist.
- **first-circle, model-pack-safety, freecad-keeper, kevin-long-resume-project, local-*-models: none.** Every row in
  those queues names a command, which is why the loop's rounds there land.

## The repair, and why it is a person's edit

The mechanical part is `harness-lab/tools/gate-note.ps1`: `-AllChecked` (every `- [ ]` closed, at least one box),
`-Count <regex> -Expect <n>`, `-Requires <regex>`, each failure naming its line, 16 selftest cases green. A row whose
evidence document carries a checklist can take

```
powershell -NoProfile -File C:/Users/kevin/harness-lab/tools/gate-note.ps1 -Doc docs/evidence/<row-id>.md -AllChecked
```

as its acceptance, and then the driver has something it can run at the base commit: it fails while the document is
missing or its boxes are open, and it passes only when the evidence exists and is complete.

That is not a mechanical rewrite to make unattended, for one reason worth stating plainly: **the checklist has to be the
right one**. Turning "lumen logs both boundaries" into "an evidence file contains three boxes" changes what the row
proves, and a gate that asserts the wrong thing is worse than no gate - the row would go green on a document about the
work rather than on the work. So each of the 49 rows needs its claim restated as a check: a test name to run, a count to
compare, or a checklist whose items are the acceptance broken up. That is authoring, not bookkeeping.

The cheap, honest half is available tonight and is now queued: rows keep their prose, and the loop skips them **by name**
- the stall rule in `tools/overnight.ps1` already takes a project out of scope after two rounds that close nothing, so the
night's hours go to queues that can land work instead of to a row that cannot.

## What the loop is doing about it

- `harness-lab` left scope at 00:39 after two such rounds; its 37 pending rows wait for acceptances, not for hours.
- The runnable queues (first-circle, iimage, local-llm-lab, model-pack-safety, kevin-long-resume-project,
  freecad-keeper, local-video/voice-models) stay in scope.
