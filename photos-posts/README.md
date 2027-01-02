# Phone screenshots from Google Photos — 2026-10 → 12

Source: Google Photos → Collections → **Screenshots & recordings** (automatic album, archives
after 30 days). First pull 2026-11-12 via the OMP browser relay from the signed-in session; second
pull 2026-12-20 and third pull 2026-12-21 the same way.

- **Pull 1 (2026-11-12):** album total 462 (438 portrait), window Oct 4 – Nov 11, **85 items**
  → `raw/001.jpg` … `raw/085.jpg`, downloaded at `=w1600`, manifest in `raw/manifest.json`
  (`raw/manifest-part1..3.json` are the per-batch originals). `NNN` runs **newest first** in this
  window, so `001` = 2026-11-11 19:03 and `085` = 2026-10-04 15:47.
- **Pull 2 (2026-12-20):** album showed **541 photo anchors** (520–541 across scrolls; automatic
  album retained older items despite the 30-day note). Window Nov 12 – Dec 19: **102 items** pulled
  → `raw/086.jpg` … `raw/187.jpg`, same `=w1600` size, entries appended to `raw/manifest.json`
  and kept in `raw/manifest-part4.json`. Numbered **newest first within the new window** (so `086` =
  2026-12-19 13:48 and `187` = 2026-11-30 15:17), appended rather than inserted so sidecars
  `001`-`012` keep their references. Two stacks in the new window (Nov 22 "9:20:57 PM - 3
  photos", Nov 15 "2:27:47 PM - 2 photos") hold extra frames not individually listed; they were not
  pulled.
- Pull 2 needed a Chrome window: the relay was attached with **no open window** (targets empty,
  "No current window"), so a Chrome window was opened on photos.google.com with Start-Process, after
  which the relay opened a tab in the same profile.
- **Pull 3 (2026-12-21):** the album showed 14 newer items (Dec 20–21), downloaded to
  `raw/188.jpg` … `raw/201.jpg` at `=w1600` via the relay tab's `fetchFile`; entries appended to
  `raw/manifest.json` and kept in `raw/manifest-part5.json`. Numbered **newest first** within the
  new window (`188` = 2026-12-21 6:17 AM, `201` = 2026-12-20 4:31 PM). The same Chrome-window
  setup was needed.
- **Pull 4 (2026-12-28):** the album showed **91 newer items** (Dec 21 07:40 → Dec 28 06:53),
  downloaded to `raw/202.jpg` … `raw/292.jpg` at `=w1600` through the relay tab (photo page,
  first `photos.fife.usercontent.google.com/pw/...` image at `=w1600`, in-page `fetch` with
  credentials; each file checked for the JPEG magic `FF D8`). Entries appended to
  `raw/manifest.json` and kept in `raw/manifest-part6.json`. Numbered **newest first** within the
  new window (`202` = 2026-12-28 6:53 AM, `292` = 2026-12-21 7:40 AM). Needed a Chrome window
  opened on `photos.google.com` because the attached relay profile had no window.

Originals were not modified or deleted; nothing was uploaded.

## Status

**2026-12-20:** the daily lab and harness scans now check this source every run (Google Photos
Collections -> Screenshots & recordings, plus this queue's `TLDR.md` and untriaged `raw/NNN.jpg`);
new AI/LLM captures get sidecars here and `[GP]` tags in the NEWS files.

**2026-12-21:** third pull took the 14 newer Dec 20–21 items; triage continued through
`106`-`117` (4 kept, 8 skipped) and all 14 new items (5 kept, 9 skipped).

**2026-12-22:** album checked through the relay (tab already open); newest tile is still Dec 21
6:17:11 AM = `raw/188.jpg` — **no new captures**. Triage continued through `118`-`129` (12 local
items, all skipped non-AI).

**2026-12-23:** album checked through the relay (tab already open); newest tile is still Dec 21
6:17:11 AM = `raw/188.jpg` — **no new captures**. Triage continued through `130`-`141` (12 local
items, all skipped non-AI).

**2026-12-24:** album checked through the relay (tab already open); newest tile is still Dec 21
6:17:11 AM = `raw/188.jpg` — **no new captures**. Triage continued through `142`-`153` (12 local
items: 4 kept — 142, 144, 148, 153 — and 8 skipped).

**2026-12-25:** album checked through the relay (tab already open); newest tile is still Dec 21
6:17:11 AM = `raw/188.jpg` — **no new captures**. Triage continued through `154`-`165` (12 local
items: 3 kept — 154, 155, 160 — and 9 skipped).

**2026-12-26:** album checked through the relay (tab already open); newest anchor aria-label is
still **Dec 21 2026, 6:17:11 AM** = `raw/188.jpg` — **no new captures** (Dec 22-26 empty). Triage
continued through `166`-`177` (12 local items: 2 kept — 167, 170 — and 10 skipped).

**2026-12-27:** album checked through the relay (tab already open); newest anchor aria-label is
still **Dec 21 2026, 6:17:11 AM** = `raw/188.jpg` — **no new captures** (Dec 22-27 empty). Triage
continued through `178`-`187` and `040`-`041` (12 local items: 4 kept — 181, 187, 040, 041 —
and 8 skipped).

**2026-12-28:** album checked through the relay — newest anchor still Dec 21 6:17:11 AM
(`raw/188.jpg`), no new captures. **Backlog cleared:** triaged `042`-`085` (44 captures:
6 kept — 043, 044, 051, 052, 053, 057 — and 38 skipped).

**2026-12-28 (later run) — CORRECTION of the Dec 22-27 "no new captures" entries.** The album
was re-read after opening a Chrome window on the relay (the attached profile had no window) and
the newest tile is **Dec 28, 2026, 6:53:14 AM**; the anchor scan collected **91 captures** dated
**Dec 21 07:40 → Dec 28 06:53**, i.e. everything after `raw/188.jpg` (Dec 21 6:17:11 AM). The
Dec 22-27 checks reported no captures newer than Dec 21 6:17:11 AM; those captures are in the
album. **Pull 4** downloaded all 91 to `raw/202.jpg` … `raw/292.jpg` at `=w1600` via the relay
tab's in-page fetch (entries appended to `raw/manifest.json`, kept in `raw/manifest-part6.json`;
numbered newest-first within the new window). Nothing in Google Photos was modified.
Triage today covered `202`-`217` (16 captures: 2 kept — 204, 212 — and 14 skipped).

**2026-12-29:** album checked through the relay (tab opened via `browser.open`); an earlier check
recorded a newest tile at Dec 28 4:04:32 PM and left Pull 5 pending. Triage continued through
`218`-`229` (12 local items: 7 kept — 220, 221, 224, 225, 226, 228, 229 — and 5 skipped).

**2026-12-29 (end-of-window pass) — Pull 5:** the album's top labels read **Dec 28, 2026,
7:13:38 AM** down to 6:53:14 AM (the last equals `raw/202.jpg`), so **6 newer items**
(Dec 28 06:59:34 → 07:13:38) were downloaded to `raw/293.jpg` … `raw/298.jpg` at `=w1600` via
the relay tab's in-page fetch (entries appended to `raw/manifest.json`, kept in
`raw/manifest-part7.json`; numbered newest-first within the new window: 293 = 7:13:38, 298 =
6:59:34). Triage continued through `230`-`241` (12 local items: 7 kept — 230, 232, 233, 234,
235, 238, 241 — and 5 skipped). The 4:04:32 PM label recorded earlier was not among the labels
found in this pass.

**2026-12-30:** album checked through the relay (tab opened via `browser.open` with `app: relay`);
triage covered the local `242`-`253` (12 captures, all Android Termux llama.cpp logs/chat,
Dec 25 12:51-1:25 AM): **5 kept** (243, 245, 248, 252, 253) and **7 skipped** (242, 244, 246,
247, 249, 250, 251).

**2026-12-30 (end-of-window pass) — Pull 6:** the album's top labels read **Dec 29, 2026,
8:40:16 PM** and **7:58:28 PM** (the next label is Dec 28 7:13:38 AM = `raw/293.jpg`), so
**2 newer items** were downloaded to `raw/299.jpg` and `raw/300.jpg` at `=w1600` via the relay
tab's in-page fetch (entries appended to `raw/manifest.json`, kept in `raw/manifest-part8.json`;
numbered newest-first within the new window: 299 = 8:40:16 PM, 300 = 7:58:28 PM). The
"Photo Stack - Dec 29, 2026, 9:05:03 PM - 4 photos in sequence" recorded by the earlier check
was **not listed** among the album's labels in this pass and was not pulled. Triage covered
`254`-`276` and `299`-`300` (25 captures): **7 kept** (255, 259, 262, 264, 268, 270, 300) and
**18 skipped** (254, 256, 257, 258, 260, 261, 263, 265, 266, 267, 269, 271, 272, 273, 274, 275,
276, 299).

Pull 7 (2026-12-31): newest album label **Dec 30, 2026, 11:26:56 PM** - **1 new capture**
(`raw/301.jpg`, 301,300 B, EXIF 2026-12-30 23:26:56; `manifest-part9.json`) plus the 22 waiting
from Pulls 4-5 triaged in the same pass: `277`-`298` **6 kept** (282, 285, 287, 292, 295, 296)
and **16 skipped**, `301` skipped (pool cue A-joint diagram). **301 of 301 pulled; 301 triaged**:
**82** AI/LLM sidecars and **219** skipped non-AI captures (see `SKIPPED.md`); **0 remain
untriaged**. `TLDR.md` carries the synthesis and the table.

Pull 8 (2027-01-01): newest album label **Dec 31, 2026, 2:37:19 PM** - **1 new capture**
(`raw/302.jpg`, 318,782 B; `manifest-part10.json`), kept: LinkedIn post by Akshay Pachra
(DailyDoseOfDS) on **LastKV**, 1-layer shared KV for older history (256K-token Qwen4-35B-A3B
session ~5 GB -> 0.5 GB; 6 -> 32 coding agents on one H100 at ~95% of baseline). **302 of 302
pulled; 302 triaged**: **83** AI/LLM sidecars and **219** skipped non-AI captures (see
`SKIPPED.md`); **0 remain untriaged**. An early DOM read of the album briefly listed ~11 extra
tiles (Dec 31 10:32 PM landscape, Dec 30 11:32 PM burst/stacks, Dec 29 9:05 PM stack, etc.) that
vanished on reload - Google's automatic album had temporarily included non-screenshot uploads
(the one sampled was a dark animal photo); none was pulled. `TLDR.md` carries the synthesis and
the table.

Pull 9 (2027-01-02): album reachable through the relay; two captures newer than `raw/302.jpg` -
**Jan 1, 2027, 12:00:35 PM** and **Jan 1, 2027, 11:08:42 AM** - pulled as `raw/303.jpg` (408,725 B)
and `raw/304.jpg` (318,130 B) (`manifest-part11.json`), both triaged as **skipped non-AI** (303:
Google image-search result, stone-wall "The Village Inn" sign; 304: Google search result on OLCC
minor postings for pool halls & bars). **304 of 304 pulled; 304 triaged**: **83** AI/LLM sidecars
and **221** skipped non-AI captures (see `SKIPPED.md`); **0 remain untriaged**. `TLDR.md` carries
the synthesis and the table.

Each kept item gets `<NNN>.md` alongside with transcription, notes, links and branches; non-AI
items go to `SKIPPED.md` by number and category so coverage stays auditable.
