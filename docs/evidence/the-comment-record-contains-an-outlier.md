# Evidence - the-comment-record-contains-an-outlier (2026-12-05)

## Change

`tools/check-comments.py` is new. The harvest (row `the-comments-feed-the-sweep`) now keeps every comment
yt-dlp returns, but nothing inspected the shape of what it kept: yt-dlp's `comment_sort=top` page, or any
later re-rank, returns a record with the right count and plausible rows that holds only the popular head.
The corrections this lab harvests comments for are usually low-liked replies, so the record can lose its
reason for existing while looking complete. Counting rows cannot see that; the distribution can.

The gate asserts one property per record: **the record must hold at least one comment at or below
`LOW_BAND_LIKES = 2` likes.** It prints the distribution that produced the verdict (`rows`,
`unknown_likes`, `min`, `median`, `at_or_below_2`), so a pass or a fail is auditable without re-reading
the file.

The band is measured, not chosen: on 2026-12-05 the two cached records (`IuVytMN-69I.jsonl`, 26 rows;
`ps-VCoIo_FQ.jsonl`, 99 rows) bottom out at **0** likes (medians **0** and **1**; 23 and 67 rows at or
below 2), while the 20 most-liked comments of `ps-VCoIo_FQ` bottom out at **5** (median **9**). A cutoff
of 2 sits strictly between a real full fetch and its top-20 head.

Behaviour:

- a record with fewer than `MIN_ROWS = 3` rows is announced and skipped (`too few to judge a
  distribution`) rather than failed - a one-comment video is not evidence of filtering;
- `null`/missing/text like counts are unknowns, never low values: they cannot satisfy the band, and a
  record with no numeric like counts at all fails;
- an empty record, a malformed JSON line or a non-UTF-8 file fails, naming the line;
- numeric strings (`"0"`, `"7"`) are accepted as like counts;
- directories are searched for `*.jsonl` (non-recursive); a missing path exits 2, distinct from the
  gate's failure 1;
- with no path arguments the tool scans `%LOCALAPPDATA%\omp\watch-later\comments`; a missing cache or an
  empty directory prints `nothing to check` and exits 0 (empty history is not a failure, matching
  `harvest.py --list-only --since`).

## How it was proved

`--selftest` runs **every verdict through the real CLI in a subprocess**, so what it proves is the exit
code contract, not a helper function's return value. Fixtures are written to a temporary directory;
the default-mode case points `LOCALAPPDATA` at an empty temporary state directory.

Run 2026-12-05, after the last edit:

```
$ python tools/check-comments.py --selftest
ok   healthy record                       exit=0
ok   top-20 head only                     exit=1
ok   min exactly at the band              exit=0
ok   min one above the band               exit=1
ok   null likes do not count as low       exit=1
ok   no numeric likes                    exit=1
ok   numeric strings are like counts      exit=0
ok   one row is skipped, announced        exit=0
ok   empty record                        exit=1
ok   malformed line                      exit=1
ok   a directory fails on its bad record  exit=1
ok   missing path                        exit=2
ok   default mode with no cache          exit=0
check-comments: selftest ok (13 cases)
exit=0
```

The bad fixture is the measured head itself (likes `38 28 27 22 17 15 13 10 10 10 8 8 8 7 7 6 6 6 6 5`),
so the failing case is real data, not a synthetic "all 90 likes" cluster. Its verdict:

```
FAIL ...\head.jsonl: rows=20 unknown_likes=0 min=5 median=9 at_or_below_2=0 - every like count is above 2, so the record holds only the popular head
```

The two boundary cases pin the constant from both sides: `min = 2` passes, `min = 3` fails.

### The acceptance's "median-plus-band" phrasing

As literally written, "a JSONL whose likes are all above the median-plus-band" cannot exist for a median
computed on the same set: the minimum of any multiset is at or below its median, so at least half the
rows are never above it. The property the phrase names - a record that never reaches the low band - is
what the check implements, and the selftest's failing record is exactly that shape (`min=5`, `median=9`,
zero rows at or below 2). The stat is also reported, so a reader sees both numbers beside the verdict.
The row's acceptance text was left as written on 2026-12-05; **it was corrected on 2026-12-14** to
name the low band rather than the median-plus-band, because no record can satisfy the latter (the
proof is in the re-verification below).

## Acceptance

CLAIM | gate: python tools/check-comments.py --selftest exits 0 | date: 2026-12-05 | evidence: docs/evidence/the-comment-record-contains-an-outlier.md
CLAIM | gate: python tools/check-comments.py exits 1 on the recorded top-20 head (all likes above the low band) | date: 2026-12-05 | evidence: docs/evidence/the-comment-record-contains-an-outlier.md
CLAIM | gate: a real cached comments/*.jsonl passes | date: 2026-12-05 | evidence: docs/evidence/the-comment-record-contains-an-outlier.md
CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-05 | evidence: docs/evidence/the-comment-record-contains-an-outlier.md

Real cache, default mode, 2026-12-05:

```
$ python tools/check-comments.py
ok   C:\Users\kevin\AppData\Local\omp\watch-later\comments\IuVytMN-69I.jsonl: rows=26 unknown_likes=0 min=0 median=0 at_or_below_2=23
ok   C:\Users\kevin\AppData\Local\omp\watch-later\comments\ps-VCoIo_FQ.jsonl: rows=99 unknown_likes=0 min=0 median=1 at_or_below_2=67
check-comments: 2 record(s) checked under C:\Users\kevin\AppData\Local\omp\watch-later\comments
check-comments: ok
exit=0
```

## Edges, run 2026-12-05

| case | result |
|---|---|
| `min = 2` (at the band) | pass, `at_or_below_2=1` |
| `min = 3` (one above) | exit 1, `min=3` |
| `[null, 40, 41, 42]` | exit 1, `unknown_likes=1 min=40` - a null is not a low tail |
| `[null, null, null]` | exit 1, `no numeric like counts` |
| `["0", "7", "12"]` | pass, `min=0` |
| one row with 500 likes | exit 0, `too few to judge a distribution` - announced, not silent |
| empty file | exit 1, `empty record` |
| `{"likes": 0}` then `{"likes": 5` | exit 1, `line 2: not JSON` |
| directory with one good and one head-only record | exit 1, names `head.jsonl`, `1 record(s) do not hold a low-liked tail` |
| missing path | exit 2, `no such file or directory` |
| no cache directory | exit 0, `nothing to check` |
| no `*.jsonl` in an existing directory | exit 0, `no *.jsonl record under ...` |

## Not measured here / limits

- The top-20 head of `IuVytMN-69I` also passes this gate (min 0, median 0): for that video the head *is*
  the low tail, so no filter there can hide anything. The gate proves a record reaches low; it does not
  prove completeness against an unseen population.
- The gate is not wired into `devloop.json` or a scheduled job. Running it is manual or a later row;
  `tools/check-comments.py` is the only declared file for this row.
- The .jsonl copies inside the harvest zip are not inspected; the cache directory is the record the
  harvest reuses, and it is what the gate reads.

## Repository gate

Command `python tools/check-docs.py --root .`, run 2026-12-05 after the last edit:

```
check-docs: 144 markdown file(s) under C:\Users\kevin\harness-lab-work\the-comment-record-contains-an-outlier
check-docs: ok
exit=0
```

## Re-verified 2026-12-14 (row re-queued pending; tool unchanged from 939044a)

The gate landed on 2026-12-05 in `939044a` and this branch inherited it, but the row was pending again
in the 2026-12-14 plan, so every acceptance item was re-run before anything was touched. No code
changed: it is the same `tools/check-comments.py`, and it behaves as recorded - the selftest, the real
cache, the record it must refuse and the repository gate all hold.

```
$ python tools/check-comments.py --selftest
ok   healthy record                       exit=0
ok   top-20 head only                     exit=1
ok   min exactly at the band              exit=0
ok   min one above the band               exit=1
ok   null likes do not count as low       exit=1
ok   no numeric likes                    exit=1
ok   numeric strings are like counts      exit=0
ok   one row is skipped, announced        exit=0
ok   empty record                        exit=1
ok   malformed line                      exit=1
ok   a directory fails on its bad record  exit=1
ok   missing path                        exit=2
ok   default mode with no cache          exit=0
check-comments: selftest ok (13 cases)
exit=0
```

```
$ python tools/check-comments.py
ok   C:\Users\kevin\AppData\Local\omp\watch-later\comments\IuVytMN-69I.jsonl: rows=26 unknown_likes=0 min=0 median=0 at_or_below_2=23
ok   C:\Users\kevin\AppData\Local\omp\watch-later\comments\ps-VCoIo_FQ.jsonl: rows=99 unknown_likes=0 min=0 median=1 at_or_below_2=67
check-comments: 2 record(s) checked under C:\Users\kevin\AppData\Local\omp\watch-later\comments
check-comments: ok
exit=0
```

The record the gate must refuse, written out as its own JSONL and judged - the 20 most-liked comments
of `ps-VCoIo_FQ` (likes `38 28 27 22 17 15 13 10 10 10 8 8 8 7 7 6 6 6 6 5`; min 5, median 9, every
row above the band of 2):

```
$ python tools/check-comments.py $TMP/above-band.jsonl
FAIL C:\Users\kevin\AppData\Local\Temp\tmp.z9dXMN3veJ\above-band.jsonl: rows=20 unknown_likes=0 min=5 median=9 at_or_below_2=0 - every like count is above 2, so the record holds only the popular head
check-comments: 1 record(s) checked under C:\Users\kevin\AppData\Local\Temp\tmp.z9dXMN3veJ\above-band.jsonl
check-comments: 1 record(s) do not hold a low-liked tail
exit=1
```

```
$ python tools/check-docs.py --root .
check-docs: 176 markdown file(s) under C:\Users\kevin\harness-lab-work\the-comment-record-contains-an-outlier
check-docs: ok
exit=0
```

`python tools/check-claims.py --root .` was also run after the edit below and exits 0.

### Why the acceptance's "median-plus-band" clause was corrected in the row

A record whose likes are all above its own median plus a non-negative band cannot exist. For any
finite multiset, `min <= median <= median + band`, so the row carrying the minimum is never above
`median + band`; the acceptance as written named an input no file can be, and a gate that "exits 1"
on it would be proving nothing. Measured against the only record that comes close - the 20-row head
above - `min = 5`, `median = 9`, `median + band = 11`: not even the head is all above `median + band`,
and the tool already refuses it because every like count is above 2.

The row's acceptance now names what the tool proves and a reader can run: a record whose likes are
all above the low band fails, a real cached record passes, and the repository gate passes. That is
not a weaker claim - the band is the measured separator (real fetches bottom out at 0, the top-20
head bottoms out at 5), and the row's note is unchanged.

CLAIM | gate: python tools/check-comments.py --selftest exits 0 (13 cases) | date: 2026-12-14 | evidence: docs/evidence/the-comment-record-contains-an-outlier.md
CLAIM | gate: python tools/check-comments.py exits 1 on a record whose likes all sit above the low band | date: 2026-12-14 | evidence: docs/evidence/the-comment-record-contains-an-outlier.md
CLAIM | gate: python tools/check-comments.py exits 0 on the real cached comments/*.jsonl | date: 2026-12-14 | evidence: docs/evidence/the-comment-record-contains-an-outlier.md
CLAIM | gate: python tools/check-docs.py --root . exits 0 (176 files) | date: 2026-12-14 | evidence: docs/evidence/the-comment-record-contains-an-outlier.md
