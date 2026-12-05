# The harvest docs name the comments page the zip actually carries - the-harvest-readme-names-the-comments-page

Task: the-harvest-readme-names-the-comments-page
Started: 2026-12-05 05:26

## What this turn changed

- tools/watch-later-harvest/README.md: the reading page is comments/<title> [id].comments.md, not .top.md.
- docs/WATCH-LATER-HARVEST-2026-12-04.md: names both carried files (.jsonl record, .comments.md reading page) and
  states the real default (--comments all; N caps; 0 disables).
- docs/rows/the-harvest-readme-names-the-comments-page.json: note corrected - the doc already named .comments.md,
  only the README carried .top.md.

## What was measured

- Ran harvest.py's real zip path with yt-dlp stubbed: archive holds
  comments/Talking   GPUs   VRAM [aaaaaaaaaaa].comments.md plus .jsonl and MANIFEST.md; no .top.md entry.
- grep over both docs: no .top.md, both name .comments.md.
- python tools/check-docs.py --root . -> check-docs: ok, exit 0.
- Detail: docs/evidence/the-harvest-readme-names-the-comments-page.md

## Not done, and why

- No live YouTube fetch: code unchanged, only documentation and the filename assertion.

## What is now fragile

- The previous evidence (the-comments-feed-the-sweep) still says both docs named .top.md; it is a dated record and
  this evidence supersedes its "known drift" paragraph.
