# Evidence - the-harvest-emits-what-is-new-for-the-classifier (2026-12-04)

## Change

`tools/watch-later-harvest/harvest.py` gains `--since <ISO date>`, valid only with `--list-only`.
It reads the manifest (`%LOCALAPPDATA%\omp\watch-later\manifest.json`, or `--state`) and prints
one NDJSON object per video whose `first_seen` is on or after the date:

```json
{"id": "ccccccccccc", "title": "Newest", "index": 1, "first_seen": "2026-12-03"}
```

Key presence is unconditional: `index` is `null` for rows recorded before the manifest carried
playlist position. Rows are emitted in playlist order (index 1 = newest added, unknown positions
last); ties break on `first_seen` then `id`, so the output is deterministic. No yt-dlp call, no
cookie jar, no network: the branch returns before `cookie_args`/`list_items`.

The harvest path now also records `index` in each manifest row (`videos[id]['index']`), which is
what makes the emitted `index` meaningful for future harvests.

Exit codes: 0 with zero or more NDJSON lines; 2 for a non-ISO date or `--since` without
`--list-only` (both named on stderr by argparse).

## Acceptance

CLAIM | gate: python tools/watch-later-harvest/harvest.py --list-only --since 2026-12-02 --state <fixture> exits 0 | date: 2026-12-04 | evidence: docs/evidence/the-harvest-emits-what-is-new-for-the-classifier.md

Fixture manifest (three rows plus one with no `index`), run 2026-12-04:

```
$ python tools/watch-later-harvest/harvest.py --list-only --since 2026-12-02 --state <fixture>
{"id": "ccccccccccc", "title": "Newest", "index": 1, "first_seen": "2026-12-03"}
{"id": "bbbbbbbbb", "title": "Boundary", "index": 2, "first_seen": "2026-12-02"}
{"id": "ddddddddddd", "title": "Legacy", "index": null, "first_seen": "2026-12-02"}
harvest: 3 new video(s) first seen on/after 2026-12-02 (manifest <fixture>\manifest.json)
exit=0
```

(`bbbbbbbbb` abbreviated here; the run printed `bbbbbbbbbbb`.) The older `2026-12-01` row is
absent, the boundary date is included, and the `index`-less row sorts last with `null`.

Same command against the real manifest, stdout counted rather than quoted (the rows are private
viewing history):

```
$ python tools/watch-later-harvest/harvest.py --list-only --since 2026-12-03 2>/dev/null | wc -l
40
harvest: 40 new video(s) first seen on/after 2026-12-03 (manifest C:\Users\kevin\AppData\Local\omp\watch-later\manifest.json)
exit=0
```

All 40 pre-existing rows print `index: null`: they were recorded before this change, and the
field is not invented for them.

## Edges, run 2026-12-04

| case | result |
|---|---|
| `--since 2026-12-04` on a fixture whose newest row is `2026-12-03` | no stdout, `harvest: 0 new video(s) ...`, exit 0 |
| `--state` pointing at a directory with no `manifest.json` | no stdout, `harvest: 0 new video(s) ...`, exit 0 (empty history is not an error) |
| `--since 2026-13-40` | `harvest.py: error: --since must be an ISO date (YYYY-MM-DD): '2026-13-40'`, exit 2 |
| `--since 2026-12-02` without `--list-only` | `harvest.py: error: --since is only valid with --list-only: it reads the manifest, it does not harvest`, exit 2 |
| `--since 20261204` (basic ISO form) | normalized to `2026-12-04`, row emitted, exit 0 |
| `PATH` reduced to `/c/Windows` (yt-dlp absent) | 1 row emitted, exit 0 - the branch never shells out |

## Repository gate

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-04 | evidence: docs/evidence/the-harvest-emits-what-is-new-for-the-classifier.md

Command `python tools/check-docs.py --root .`, run 2026-12-04 after the last edit:

```
check-docs: 105 markdown file(s) under C:\Users\kevin\harness-lab-work\the-harvest-emits-what-is-new-for-the-classifier
check-docs: ok
exit=0
```

## Not measured here

- A live harvest writing `index` into the manifest. That code path needs YouTube cookies and
  network, so it is not exercised by this run; the read side is proved above and treats missing
  `index` as `null` rather than failing.
- Whether the scheduled 02:40 job consumes this output. Wiring classification to the NDJSON is a
  later row; this row ends at the machine-readable list.
