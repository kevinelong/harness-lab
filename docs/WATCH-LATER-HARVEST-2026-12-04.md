# Watch Later -> research rows, as a process (2026-12-04)

Two harvests had been run by hand (2026-12-02, 2026-12-03) and classified into research topics and rows. What was missing
was not the fetch - it was **knowing what was new**: with no manifest, the 2026-12-04 answer had to be reconstructed from
filenames, and two of my three reconstructions were wrong before one held. The tool in `tools/watch-later-harvest/` closes
that gap and nothing else.

## The blended process

| step | owner | what |
|---|---|---|
| 1. list | `harvest.py --list-only` | playlist items 1..N **in date-added order**; Watch Later exposes no added-date, so order *is* the datum |
| 2. diff | manifest | `%LOCALAPPDATA%\omp\watch-later\manifest.json`: id -> title, upload date, first seen. New = set difference |
| 3. fetch | yt-dlp | captions for the new ids only (`--write-subs --write-auto-subs --sub-langs en.*`) |
| 4. bundle | harvest.py | `Downloads/watch-later-transcripts-<date>.zip` + `MANIFEST.md` naming the source of every row |
| 5. classify | the sweep | as in 2026-12-04: each transcript to an existing project, a new repo, or a row - the classification `README` question ("do we already do this, and which test proves it") |
| 6. schedule | nightly 02:40 | after the lab's news scan (02:30), with `--cookies-file`, so no browser is required |

## Why 02:40 and a cookies file

The harvest needs a private playlist, which needs a cookie jar, and both Chrome and Edge lock theirs while running. A
scheduled task that opens a browser is a worse idea than a one-time export: `--cookies-file` is deterministic, testable, and
does not depend on what is running at 02:40. The export is rotated by hand when YouTube expires it (the job fails with an
auth error, which is the signal).

## Row

Queue this as the next small row in `local-llm-lab`'s list: *"schedule the Watch Later harvest at 02:40 with a cookies file,
and fold its diff into the nightly sweep"* - acceptance: a scheduled run produces a zip and a manifest entry with no browser
open, and a second run of the same day reports **0 new**.
