# Watch Later harvest

Lists the Watch Later playlist in **date-added order**, diffs it against a manifest of everything ever harvested, fetches
captions only for the new videos, and zips them to `Downloads`.

```bash
python harvest.py --list-only            # order + what would be new
python harvest.py --limit 40             # harvest items 1..40
 python harvest.py --cookies-file cookies.txt   # once exported, no browser needed
python harvest.py --check-session        # exit 0 fresh, 3 expired (reads only COOKIES-EXPIRED.txt)
python harvest.py --check-session --json # same as JSON: session fresh|expired, marker path and timestamp
```

`--check-session` reads only the marker `%LOCALAPPDATA%\omp\watch-later\COOKIES-EXPIRED.txt` - no network, no browser and
no credential store - so a scheduled run can tell a stale session from a quiet day before starting a harvest. Exit 0
means fresh, exit 3 means expired and prints the marker path and its timestamp; `--json` prints
`{"session":"expired","marker":"...COOKIES-EXPIRED.txt","timestamp":"..."}` (fresh prints `{"session":"fresh"}`).
A successful playlist read (browser or yt-dlp) removes the marker, so a refreshed session does not stay reported stale.

State lives in `%LOCALAPPDATA%\omp\watch-later\manifest.json` and is **deliberately not in git**: it is a viewing history.

## The one operational trap (measured 2026-12-04)

Watch Later is private, so a logged-in cookie jar is required. **Chrome and Edge lock their cookie database exclusively
while running** - closing the windows is not enough, 11 `chrome.exe` processes remained and `--cookies-from-browser chrome`
failed with *"Could not copy Chrome cookie database"*. The working orders:

1. **Quit Chrome completely** (tray icon -> Exit), then `--cookies-from-browser chrome`.
2. **Export once**: log in, export a Netscape `cookies.txt`, and run with `--cookies-file` - the only form that also works
   under a scheduled task at 02:40.
3. A copied profile (`Local State` + `Default/Network/Cookies`) works **only** when no browser process holds the file;
   `robocopy /B` needs elevation and was refused without it.
4. Firefox's cookie database is readable while running, but had no YouTube session on this machine - checked, not assumed.

## Comments: unlimited by default (2026-12-05)

`--comments all` (the default) fetches **every** comment, because a like-sorted head is a popularity filter and the useful
outlier is what it discards. Measured on the five-small-AI video: 40 comments, 13 KB of JSONL, 5 s. Each video yields
`comments/<title> [id].jsonl` (the record: id, parent, author, likes, timestamp, text) and
`comments/<title> [id].comments.md` (a reading aid: the 20 most liked, never the record). `--comments N` caps,
`--comments 0` disables.

## Long-term access: a browser profile this machine owns (2026-12-05)

A copied cookie jar is dead in about five hours (measured twice), because Google rotates `__Secure-*PSIDTS` continuously and
a copy stops refreshing. Chrome 158 refuses to hand its jar to a script at all, and the YouTube Data API has never exposed
Watch Later. So the harvester prefers a **Playwright profile** whose own session stays live:

```bash
python browser.py --login --wait 900   # opens a window; sign in once (2FA); it closes itself when done
python browser.py --print-list --limit 40
python harvest.py --lister browser --comments all      # the nightly path
```

State: `%LOCALAPPDATA%\omp\watch-later\profile` - a credential store, outside every git repository on purpose. When it
lapses, `browser.py` writes the same `COOKIES-EXPIRED.txt` marker the report prints, so a stale login never looks like a quiet
day. `harvest.py --lister ytdlp --cookies-file ...` remains as the fallback the nightly wrapper uses when the profile fails.
