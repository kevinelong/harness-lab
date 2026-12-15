# Evidence - a-harvest-that-cannot-fetch-keeps-the-video-for-retry (2026-12-14)

## Change

`tools/watch-later-harvest/harvest.py` now distinguishes a caption fetch that failed from a video that
genuinely has no captions. Before this change `fetch()` returned `None` for both, so an HTTP 429 or
network error marked the video known in `manifest.json` and exited 0.

- `fetch()` returns `('ok', (safe, text))`, `('nocaptions', None)`, or `('failed', reason)`.
  It runs yt-dlp with `--no-simulate --print '%(id)s'` so an existing captionless video still prints
  its id and exits 0 (recorded known) while exit 0 with no output, or a non-zero exit (yt-dlp raises
  `SystemExit`), is a failure. Stale `vid*.vtt` files are removed before each fetch so a same-day retry
  reads only the new attempt's output.
- `main()` on `failed` prints `FAILED captions: <id> <title>: <reason>`, skips comments, and does not
  write the video to `manifest.json` (it is never marked known; the next run lists it as `NEW` again).
  Successful videos in the same run are still recorded and zipped. At the end, if any video failed,
  stderr names them and the process exits 1.
- `--selftest` runs two harvest runs against a stub `yt-dlp` (injected through `HARVEST_YTDLP`, a `.py`
  path runs under `sys.executable`): a non-zero exit, an exit 0 with missing output, a genuinely
  captionless video, and a successful retry.

## Acceptance

CLAIM | gate: python tools/watch-later-harvest/harvest.py --selftest exits 0 and proves failed fetch exits non-zero, is retried, and captionless is recorded known | date: 2026-12-14 | evidence: docs/evidence/a-harvest-that-cannot-fetch-keeps-the-video-for-retry.md

Run 1: four new videos - `aaaaaaaaaaa` (captions), `bbbbbbbbbbb` (stub exits 1), `ccccccccccc`
(stub exits 0 with id printed, no VTT), `ddddddddddd` (stub exits 0, no output). Output:

```
--- run 1 (exit 1) ---
playlist items 4, known 0, new 4
  NEW   1  aaaaaaaaaaa  Good Captions
  NEW   2  bbbbbbbbbbb  Rate Limited
  NEW   3  ccccccccccc  Genuinely Captionless
  NEW   4  ddddddddddd  Silent Success
  FAILED captions: bbbbbbbbbbb Rate Limited: yt-dlp exited non-zero
  no captions: ccccccccccc Genuinely Captionless
  FAILED captions: ddddddddddd Silent Success: yt-dlp exited 0 but wrote no output
zip: <tmp>\downloads\watch-later-transcripts-2026-12-14.zip (1 transcripts, 0 with comments)
```

Manifest after run 1 holds `aaaaaaaaaaa` and `ccccccccccc` only; `bbbbbbbbbbb` and `ddddddddddd` are
absent, and the exit code is 1.

Run 2: stub switched `bbbbbbbbbbb` and `ddddddddddd` to success and added a new captionless video
`eeeeeeeeeee`. The diff lists the two failures and the new video as `NEW`, not the already-known
successful or captionless videos; the run exits 0 and the manifest holds all five ids. The stub call
log shows `bbbbbbbbbbb`'s caption fetch ran exactly once more than in run 1 (the retry).

```
--- run 2 (exit 0) ---
playlist items 5, known 2, new 3
  NEW   2  bbbbbbbbbbb  Rate Limited
  NEW   4  ddddddddddd  Silent Success
  NEW   5  eeeeeeeeeee  Also Captionless
  no captions: eeeeeeeeeee Also Captionless
zip: <tmp>\downloads\watch-later-transcripts-2026-12-14.zip (2 transcripts, 0 with comments)
selftest: ok (failed fetch exits non-zero and retries; captionless recorded known, exit 0)
```

`python tools/watch-later-harvest/harvest.py --selftest` exit code 0; `python -m py_compile
tools/watch-later-harvest/harvest.py` exit code 0.

## Edges covered by the selftest, run 2026-12-14

| case | result |
|---|---|
| yt-dlp exits non-zero on caption fetch | `FAILED captions: bbbbbbbbbbb ...: yt-dlp exited non-zero`, not in manifest, run exits 1 |
| yt-dlp exits 0 but writes no VTT and prints nothing | `FAILED captions: ddddddddddd ...: yt-dlp exited 0 but wrote no output`, not in manifest, run exits 1 |
| yt-dlp exits 0 and prints the video id, no VTT | `no captions: ccccccccccc ...`, recorded in manifest, does not fail the run |
| second run after failures | failed ids listed `NEW` again, retried once each, exited 0 once the stub succeeded |
| new captionless video in a run with no failures | recorded known, run exits 0 |

## Repository gate

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-14 | evidence: docs/evidence/a-harvest-that-cannot-fetch-keeps-the-video-for-retry.md

```
check-docs: 218 markdown file(s) under C:\Users\kevin\harness-lab-work\a-harvest-that-cannot-fetch-keeps-the-video-for-retry
check-docs: ok
exit=0
```

## Not measured here

- A live YouTube caption fetch. The new `--no-simulate --print '%(id)s'` arguments were verified against
  the installed `yt-dlp --help` (`--no-simulate` present); the real run still needs cookies and network.
- Comment fetching on a failed video is skipped (the video is retried whole next run); the selftest runs
  with `--comments 0`.
