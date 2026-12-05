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

## 2026-12-05: comments are part of the research surface

`harvest.py --comments all` (the default) now fetches every comment per new video (`--write-comments` + the info json) and
writes two files into the bundle: `comments/<title> [id].jsonl` (the record) and `comments/<title> [id].comments.md` (a
reading page: the 20 most liked, never the record). `--comments N` caps the fetch, `--comments 0` disables it.
**Public comments need no login**, so this half never depends
on the cookie jar - only the playlist membership does.

Why it matters, measured on the first two videos tried: the highest-liked comment on the Inkling video (680 likes) is the VRAM
complaint the narration never makes ("*runs on your laptop* -> needs 32 GB VRAM"), and a commenter on the five-small-AI video
reproduced the ensemble and reported **"manager: same 85 %, 60 % longer"** - the correction the video buries, arrived at
independently. Comments are where a claim gets audited by someone with hardware.

**What access needs (2026-12-05):** one `cookies.txt` at `C:\Users\kevin\AppData\Local\omp\watch-later\cookies.txt`,
refreshed when the playlist call fails with *"The playlist does not exist"* - which is what the expired copy did at 02:40 today.
Live session cookies work exactly as yt-dlp expects; they are never needed for transcripts or comments, and **they must never be
pasted into a chat**, only written to that file (rotating the session afterwards is the safe move).

## 2026-12-05: what the cookies are good for, measured

| | |
|---|---|
**nominal expiry in the file** | `__Secure-3PSID`, `__Secure-*PAPISID`, `__Secure-*PSIDTS` and `__Secure-3PSIDCC` say **2027-12-04**; `__Secure-BUCKET` 2027-03-30; `PREF` 2027-08-05 |
**actual session lifetime observed** | the jar worked at **02:41** (nine transcripts harvested) and was **refused at 09:25** — *"The playlist does not exist"* — so a **static copy lasted about five hours**, not a year |

The gap is the whole lesson: Google continuously rotates the `__Secure-*PSIDTS` timestamp cookies, and a copy on disk stops
participating in that rotation, so the server's expectation drifts out from under it. Chromium's own jar keeps itself alive;
our copy cannot. Expect **hours to days**, treat the file as fragile, and re-export when it refuses.

Because a refusal that only prints looks exactly like a quiet day, the harvest now writes
`%LOCALAPPDATA%\omp\watch-later\COOKIES-EXPIRED.txt` with the timestamp and the one instruction, and the 07:05 morning report
prints it under **Watch Later cookies**.
