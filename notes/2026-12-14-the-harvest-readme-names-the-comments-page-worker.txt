# The harvest docs name the comments page the zip actually carries - the-harvest-readme-names-the-comments-page

Task: the-harvest-readme-names-the-comments-page
Started: 2026-12-14 01:51

## What this turn changed

- Nothing in the two declared documents: the change they carry is already on the trunk at `164c16c`
  (`git merge-base --is-ancestor 164c16c origin/master` -> 0). Both already name
  `comments/<title> [id].comments.md`.
- docs/evidence/the-harvest-readme-names-the-comments-page.md: appended a 2026-12-14 re-verification section
  (probe output, grep lines, check-docs run) because `harvest.py` grew `--lister browser`, the cache and
  `--since` after 2026-12-05.

## What was measured

- Real zip path with only `yt-dlp` stubbed, state/zip in a temp dir: archive holds
  `comments/Talking   GPUs   VRAM [aaaaaaaaaaa].comments.md` plus `.jsonl` and `MANIFEST.md`; no `.top.md` entry;
  exit 0.
- grep over both declared docs: no `.top.md`, both name `.comments.md` (README:32, WATCH-LATER doc:35).
- `python tools/check-docs.py --root .` -> `check-docs: ok`, 176 markdown files, exit 0.
- Detail: docs/evidence/the-harvest-readme-names-the-comments-page.md

## Not done, and why

- No edit to the two declared docs: rewriting an already-correct sentence would be noise, and the acceptance is
  a statement about their content, which holds.
- No live YouTube fetch: code unchanged; the archive name is the `z.writestr` line the probe executed.

## What is now fragile

- `harvest.py` still names its per-video cache `<id>.top.md` (lines 187/194) while the zip entry is
  `.comments.md`. Internally consistent, never bundled, but a reader grepping the state dir for `.top.md`
  may think the docs are stale. Said in the evidence so the next sweep does not re-file it.
- Row status in plan-state.db: the 2026-12-05 session left it pending, so this row was dispatched again.
