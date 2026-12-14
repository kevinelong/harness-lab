# Evidence - the-harvest-readme-names-the-comments-page (2026-12-05)

## Change

The zip has carried `comments/<title> [id].comments.md` since the-comments-feed-the-sweep; two documents disagreed.

- `tools/watch-later-harvest/README.md` still named `comments/<title> [id].top.md` as the reading page (line 32).
  Now: `comments/<title> [id].comments.md` (the 20 most liked, never the record).
- `docs/WATCH-LATER-HARVEST-2026-12-04.md` already named `.comments.md`, but described the fetch as
  "`--comments N` now fetches the top N comments" - the default is `all` (unlimited), `N` only caps. Rewritten to
  name both files the bundle carries (`.jsonl` record, `.comments.md` reading page), `--comments all` default,
  `--comments N` cap, `--comments 0` disabled.

## How it was proved

`harvest.py`'s zip path was run for real with `yt-dlp` stubbed (playlist, metadata, subtitles and comments served
from a fake `run()`); `main()`, the manifest diff, `fetch_comments()`, `safe_name()` and `zipfile` were the real
code. The probe then opened the produced archive and asserted the names. Throwaway script, deleted after the run.

```
$ python C:/Users/kevin/AppData/Local/Temp/harvest-names-probe.py ; echo exit=$?
playlist items 1, known 0, new 1
  NEW   1  aaaaaaaaaaa  Talking : GPUs / VRAM?
  comments: aaaaaaaaaaa 2
zip: ...\zips\watch-later-transcripts-2026-12-05.zip (1 transcripts, 1 with comments)
zip: watch-later-transcripts-2026-12-05.zip
  transcripts/Talking   GPUs   VRAM [aaaaaaaaaaa].txt
  comments/Talking   GPUs   VRAM [aaaaaaaaaaa].jsonl
  comments/Talking   GPUs   VRAM [aaaaaaaaaaa].comments.md
  MANIFEST.md
ASSERT OK: comments page in zip is .comments.md, no .top.md
--- page ---
# Comments: Talking : GPUs / VRAM?

id: aaaaaaaaaaa | comments: 2 (all saved as JSONL; this page is the 20 most liked)

- (680 likes) needs 32 GB VRAM
- (3 likes) same 85%, 60% longer
exit=0
```

The assertions in the probe: `comments/<title> [id].comments.md` and `.jsonl` are in the archive; no entry ends
`.top.md`; the page lists `(680 likes)` and `(3 likes)`.

## Acceptance

CLAIM | gate: both documents name comments/<title> [id].comments.md and neither names .top.md | date: 2026-12-05 | evidence: docs/evidence/the-harvest-readme-names-the-comments-page.md

```
$ grep -n "top\.md\|comments\.md" tools/watch-later-harvest/README.md docs/WATCH-LATER-HARVEST-2026-12-04.md
tools/watch-later-harvest/README.md:32:`comments/<title> [id].comments.md` (a reading aid: the 20 most liked, never the record). `--comments N` caps,
docs/WATCH-LATER-HARVEST-2026-12-04.md:35:writes two files into the bundle: `comments/<title> [id].jsonl` (the record) and `comments/<title> [id].comments.md` (a
```

`grep` printed no line containing `.top.md`.

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-05 | evidence: docs/evidence/the-harvest-readme-names-the-comments-page.md

```
$ python tools/check-docs.py --root .
check-docs: 128 markdown file(s) under C:\Users\kevin\harness-lab-work\the-harvest-readme-names-the-comments-page
check-docs: ok
check-docs exit=0
```

## Not measured here

- A live YouTube fetch: unchanged code, and the file name is fixed by the `z.writestr` line the probe executed.
- The `.top.md` claim in the previous evidence file (the-comments-feed-the-sweep) is left as a dated record; this
  file supersedes it as the current description.

## 2026-12-14: re-verified on the trunk

The row was dispatched again before it was marked done. Its change is already on the trunk: `164c16c` is an
ancestor of `origin/master` (`git merge-base --is-ancestor 164c16c origin/master` returned 0). Neither declared
document needed editing today - both name `comments/<title> [id].comments.md`. What this turn adds is a fresh
measurement against the current `harvest.py`, which gained `--lister browser`, the per-video comment cache and
`--since` after 2026-12-05.

The real zip path (`main()`, manifest diff, `fetch_comments()`, `cache_comments()`, `safe_name()`, `zipfile`) was run
with only `yt-dlp` stubbed; state and zip went to a temporary directory, so no viewing history was touched. Script
deleted after the run.

```
$ python "$TEMP/harvest-names-probe.py" ; echo exit=$?
playlist items 1, known 0, new 1
  NEW   1  aaaaaaaaaaa  Talking : GPUs / VRAM?
  comments: aaaaaaaaaaa 2
zip: ...\zips\watch-later-transcripts-2026-12-14.zip (1 transcripts, 1 with comments)
zip: watch-later-transcripts-2026-12-14.zip
  transcripts/Talking   GPUs   VRAM [aaaaaaaaaaa].txt
  comments/Talking   GPUs   VRAM [aaaaaaaaaaa].jsonl
  comments/Talking   GPUs   VRAM [aaaaaaaaaaa].comments.md
  MANIFEST.md
ASSERT OK: comments page in zip is .comments.md, no .top.md
exit=0
```

The asserted entries are `comments/<title> [id].comments.md` and `.jsonl`; no entry ends `.top.md`. The page's own
header reads `comments: 2 (all saved as JSONL; this page is the 20 most liked)` - the default is `all`, the 20 most
liked is only the reading list.

```
$ grep -n "top\.md\|comments\.md" tools/watch-later-harvest/README.md docs/WATCH-LATER-HARVEST-2026-12-04.md
tools/watch-later-harvest/README.md:32:`comments/<title> [id].comments.md` (a reading aid: the 20 most liked, never the record). `--comments N` caps,
docs/WATCH-LATER-HARVEST-2026-12-04.md:35:writes two files into the bundle: `comments/<title> [id].jsonl` (the record) and `comments/<title> [id].comments.md` (a
```

```
$ python tools/check-docs.py --root .
check-docs: 176 markdown file(s) under C:\Users\kevin\harness-lab-work\the-harvest-readme-names-the-comments-page
check-docs: ok
exit=0
```

CLAIM | gate: both documents name comments/<title> [id].comments.md, neither names .top.md, and check-docs exits 0 | date: 2026-12-14 | evidence: docs/evidence/the-harvest-readme-names-the-comments-page.md

Cache caveat, so it is not mistaken for the bundle: the per-video cache under the state directory is still
`<id>.top.md` (`harvest.py:187` writes it, `harvest.py:194` reads it). It never enters the zip; the archive name is
fixed by `harvest.py:358`. The documents describe the bundle, so they are correct as written.
