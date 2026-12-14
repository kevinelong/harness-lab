# Evidence - the-comments-feed-the-sweep (2026-12-05)

## Change

`tools/watch-later-harvest/harvest.py` had the comment machinery and never ran it: `fetch_comments()` existed,
`got_comments = []` was declared inside `main()`, and the zip loop wrote that list - which nothing ever appended
to. Two commits had landed the scaffolding (94907b0, c3763a3) and no run had written a comment file. This turn
wires it:

- each new video is asked for comments when `--comments` is not `0`/`off`/`none`, **independently of its captions**:
  `fetch_comments()` is called after `fetch()`, so a video whose subtitles vanished still contributes its comments
  (public comments need no cookie, only playlist membership does);
- the zip gains `comments/<title> [id].comments.md` (the reading page, 20 most liked) and
  `comments/<title> [id].jsonl` (the record, every row yt-dlp returned: id, parent, author, likes, when, text);
- the filename uses the same sanitizer as the transcript, now factored out as `safe_name()`, so a title lands under
  one name inside the archive;
- `--comments` values are validated before yt-dlp sees them (`all`, `off`/`none` -> `0`, otherwise a non-negative
  integer; anything else exits 2 naming the value);
- a run whose videos have comments but no captions still writes the zip: the early return is now
  `if not got and not got_comments`.

`--comments N` is a *fetch* cap (passed to yt-dlp as `max_comments=N`); the JSONL and the `.md` write what the fetch
returned, which is why the harness below sees three rows with `--comments 2` - the stub does not honour the cap.
That is the intended division: yt-dlp caps, harvest.py records.

## How it was proved

The network and yt-dlp were stubbed, everything inside `main()` was real: arg parsing, the manifest diff, the zip,
the file names, the skip rules. `harvest.run()` was replaced with a function that serves a three-item playlist and
answers by argument shape:

| call | served |
|---|---|
| `--flat-playlist` | `1\|aaaaaaaaaaa\|Talking : GPUs / VRAM?`, `2\|bbbbbbbbbbb\|No comments here`, `3\|ccccccccccc\|Captions gone` |
| `--print %(upload_date)s\|%(duration)s` | `20261120\|1234` |
| `--write-subs` | a 2-line VTT for a/b; **no file at all for c** |
| `--write-comments` | `work-<today>/<id>.info.json` with 3 comments for a and c (680, 3, 0 likes), `[]` for b |

`aaaaaaaaaaa` has comments and captions, `bbbbbbbbbbb` has captions and no comments, `ccccccccccc` has comments and
no captions - so one run separates "writes a file", "writes nothing", and "does not depend on the caption branch".

## Acceptance

CLAIM | gate: python tools/watch-later-harvest/harvest.py --comments 2 --limit 5 against a served manifest writes comments/<title> [id].comments.md for each new video with comments | date: 2026-12-05 | evidence: docs/evidence/the-comments-feed-the-sweep.md

Harness run, 2026-12-05 (whole run exits 0; `ALL OK` is its final assertion line):

```
== case 1: --comments 2 --limit 5
playlist items 3, known 0, new 3
  NEW   1  aaaaaaaaaaa  Talking : GPUs / VRAM?
  NEW   2  bbbbbbbbbbb  No comments here
  NEW   3  ccccccccccc  Captions gone
  comments: aaaaaaaaaaa 3
  comments unavailable: bbbbbbbbbbb No comments here
  no captions: ccccccccccc Captions gone
  comments: ccccccccccc 3
zip: ...\zips\watch-later-transcripts-2026-12-05.zip (2 transcripts, 2 with comments)
zip: watch-later-transcripts-2026-12-05.zip
   transcripts/Talking   GPUs   VRAM [aaaaaaaaaaa].txt
   transcripts/No comments here [bbbbbbbbbbb].txt
   comments/Talking   GPUs   VRAM [aaaaaaaaaaa].jsonl
   comments/Talking   GPUs   VRAM [aaaaaaaaaaa].comments.md
   comments/Captions gone [ccccccccccc].jsonl
   comments/Captions gone [ccccccccccc].comments.md
   MANIFEST.md
--- md ---
# Comments: Talking : GPUs / VRAM?

id: aaaaaaaaaaa | comments: 3 (all saved as JSONL; this page is the 20 most liked)

- (680 likes) runs on your laptop -> needs 32 GB VRAM
- (3 likes) manager: same 85%, 60% longer
- (0 likes) second-order reply
jsonl rows: 3
max_comments arg carried: [True, True, True]
```

The three assertions this stands on: the `.comments.md` and `.jsonl` exist for `aaaaaaaaaaa`; the same pair exists
for `ccccccccccc` **although it has no transcript**; `bbbbbbbbbbb` has no `comments/` entry. The `.md` body is the
like-sorted page and the JSONL keeps the reply (`second-order reply`) the page's 400-character aid would drop.

## Edges, run the same day

| case | result |
|---|---|
| second run, same manifest | `playlist items 3, known 3, new 0`, `nothing to zip`, and **1** yt-dlp call (the playlist): no comment fetch for known videos |
| `--comments 0` | zip holds `MANIFEST.md` + 2 transcripts, no `comments/` entry, no `--write-comments` call made |
| `--comments all` | `max_comments=all` carried on all 3 comment calls, files written as in case 1 |
| `--comments soon` | `harvest.py: error: argument --comments: --comments takes 'all' or a non-negative integer, got 'soon'`, exit 2 |
| video with no comments | `comments unavailable: bbbbbbbbbbb`, and it is still recorded in the manifest and its transcript is in the zip |
| video with no captions | comments still written; the zip is no longer skipped because `got` is empty |

## Repository gate

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-05 | evidence: docs/evidence/the-comments-feed-the-sweep.md

Run after the last edit:

```
$ python tools/check-docs.py --root .
check-docs: 126 markdown file(s) under C:\Users\kevin\harness-lab-work\the-comments-feed-the-sweep
check-docs: ok
exit=0
```

## Not measured here

- A live fetch against YouTube. It needs the playlist's cookies and the network; the comment half itself needs
  neither, and the previous round measured the real thing (40 comments, 13 KB JSONL, 5 s on the five-AI video).
- The scheduled 02:40 wrapper. It lives outside this repository; it passes `--comments all`, which this run proves
  is carried as `max_comments=all`.

## Known drift this turn may not fix

`tools/watch-later-harvest/README.md` (line 32) and `docs/WATCH-LATER-HARVEST-2026-12-04.md` still name the reading
page `.top.md`; the acceptance fixes the name at `.comments.md`. Both files are outside this row's declared files,
so the correction is filed as a row rather than made here.

## 2026-12-14 - the comment cache is written and an unbundled record is recovered

The comment half was wired on 2026-12-05 (above), but `cache_comments()` - added the same day with the measured
"99 comments lost when a partial run counted the video as known" note - was never called, and nothing read the cache.
This turn wires both ends inside `tools/watch-later-harvest/harvest.py`:

- every successful live comment fetch writes `comments/<id>.jsonl` and `comments/<id>.top.md` into the run's state
  dir (`--state` is honoured; it was previously hardcoded to `state_dir()`);
- a new video whose live fetch fails falls back to its cached pair when present;
- a run with no new videos still bundles cached comments for manifest videos that are not marked
  `comments_bundled`, so an interrupted run's record reaches a zip; after the zip is written every bundled video is
  marked `comments_bundled: true` in the manifest, so a second run adds nothing.

### Acceptance re-run (served manifest, `harvest.run` stubbed; main, manifest diff, cache, zip and names real)

`python tools/watch-later-harvest/harvest.py --comments 2 --limit 5 --state <tmp> --zip-dir <tmp> --cookies-file x`

```
playlist items 3, known 0, new 3
  NEW   1  aaaaaaaaaaa  Talking : GPUs / VRAM?
  NEW   2  bbbbbbbbbbb  No comments here
  NEW   3  ccccccccccc  Captions gone
  comments: aaaaaaaaaaa 3
  comments unavailable: bbbbbbbbbbb No comments here
  no captions: ccccccccccc Captions gone
  comments: ccccccccccc 3
zip: ...\zips\watch-later-transcripts-2026-12-14.zip (2 transcripts, 2 with comments)
comments.md: ['comments/Talking   GPUs   VRAM [aaaaaaaaaaa].comments.md', 'comments/Captions gone [ccccccccccc].comments.md']
max_comments=2 calls: 3 / 3
cache files: ['aaaaaaaaaaa.jsonl', 'aaaaaaaaaaa.top.md', 'ccccccccccc.jsonl', 'ccccccccccc.top.md']
manifest bundled: {'aaaaaaaaaaa': True, 'bbbbbbbbbbb': None, 'ccccccccccc': True}
```

- the `.comments.md` (and `.jsonl`) are written for both commented videos, including the caption-less `ccccccccccc`,
  and not for `bbbbbbbbbbb`;
- the cache holds both commented videos' JSONL and reading page, and only those two are marked bundled.

| case | result |
|---|---|
| second run, same manifest and state | `playlist items 3, known 3, new 0`, `nothing to zip`, **1** yt-dlp call (playlist only) |
| known video with cached comments and no `comments_bundled` mark, no new videos | `comments (cached): aaaaaaaaaaa 1`, zip holds `comments/Talking   GPUs   VRAM [aaaaaaaaaaa].jsonl` and `.comments.md` plus `MANIFEST.md`; manifest marked `comments_bundled: true` |
| same recovery run again | `nothing to zip` (the mark is persisted after the zip) |
| `--comments 0` | zip has no `comments/` entries, state has no `comments/` directory, no `--write-comments` call |

Harness exited 0 with `ALL OK` after the last edit.

CLAIM | gate: python tools/watch-later-harvest/harvest.py --comments 2 --limit 5 against a served manifest writes comments/<title> [id].comments.md into the zip for each new video with comments, caches each record, and recovers an unbundled cached record | date: 2026-12-14 | evidence: docs/evidence/the-comments-feed-the-sweep.md

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-14 | evidence: docs/evidence/the-comments-feed-the-sweep.md
