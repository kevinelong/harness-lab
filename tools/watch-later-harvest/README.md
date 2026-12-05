# Watch Later harvest

Lists the Watch Later playlist in **date-added order**, diffs it against a manifest of everything ever harvested, fetches
captions only for the new videos, and zips them to `Downloads`.

```bash
python harvest.py --list-only            # order + what would be new
python harvest.py --limit 40             # harvest items 1..40
python harvest.py --cookies-file cookies.txt   # once exported, no browser needed
```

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
