#!/usr/bin/env python3
"""Watch Later harvest: list, diff against a manifest, fetch the new transcripts, zip them.

Built 2026-12-04 after two hand-run harvests (12-02, 12-03) whose "what is new" question had to be answered by
reverse-engineering filenames. The manifest is the missing piece: every run records (id -> title, upload date, first
seen), so the next run's diff is a set difference rather than archaeology.

Usage:
  python harvest.py --list-only            # show the playlist order and what would be new
  python harvest.py --list-only --since 2026-12-01
                                           # NDJSON of manifest rows first seen on/after the date (no network)
  python harvest.py --limit 40             # harvest items 1..40 (default 25)
  python harvest.py --browser chrome       # cookie source (Chrome/Edge must be fully closed, see README)
  python harvest.py --cookies-copy DIR     # or a copied profile dir (Local State + Default/Network/Cookies)

State (NOT committed - it is the user's viewing history):
  %LOCALAPPDATA%\\omp\\watch-later\\manifest.json
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys
import zipfile

PLAYLIST = 'https://www.youtube.com/playlist?list=WL'


def state_dir():
    base = os.environ.get('LOCALAPPDATA') or os.path.expanduser('~/.local/share')
    return os.path.join(base, 'omp', 'watch-later')


def load_manifest(path):
    if not os.path.exists(path):
        return {'videos': {}}
    with open(path, encoding='utf-8') as f:
        manifest = json.load(f)
    manifest.setdefault('videos', {})
    return manifest


def print_new_ndjson(manifest, since):
    """One NDJSON object per video first seen on/after `since`, in playlist order.

    Reads only the manifest: classification must not need the network, a cookie jar, or a
    re-reading of transcript filenames. `index` is null for rows recorded before the
    manifest carried playlist position.
    """
    rows, undated = [], 0
    for vid, rec in manifest['videos'].items():
        first = rec.get('first_seen') or ''
        if not first:
            undated += 1
            continue
        if first < since:
            continue
        rows.append({'id': vid, 'title': rec.get('title', ''),
                     'index': rec.get('index'), 'first_seen': first})
    # Playlist order (1 = newest added); unknown positions last, then date, then id.
    rows.sort(key=lambda r: (r['index'] is None, r['index'] or 0, r['first_seen'], r['id']))
    for r in rows:
        print(json.dumps(r, ensure_ascii=False))
    if undated:
        sys.stderr.write('harvest: %d manifest row(s) with no first_seen skipped\n' % undated)
    return len(rows)


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def yt(args, cookies):
    # Pacing: YouTube answered HTTP 429 on the second video of a run (2026-12-05). One request per 1.5 s with a
    # retry backoff is slower and finishes, which is the trade a nightly job wants.
    cmd = ['yt-dlp', '--no-warnings', '--sleep-requests', '1.5', '--retry-sleep', '5'] + cookies + args
    p = run(cmd)
    if p.returncode != 0:
        sys.stderr.write(p.stderr[-800:] + '\n')
        raise SystemExit('yt-dlp failed: %s' % ' '.join(args[:2]))
    return p.stdout


def cookie_args(a):
    if a.cookies_copy:
        return ['--cookies-from-browser', 'chrome:' + a.cookies_copy]
    if a.cookies_file:
        return ['--cookies', a.cookies_file]
    return ['--cookies-from-browser', a.browser]


def list_items(cookies, limit):
    try:
        out = yt(['--flat-playlist', '--playlist-items', '1-%d' % limit,
                  '--print', '%(playlist_index)s|%(id)s|%(title)s', PLAYLIST], cookies)
    except SystemExit:
        # Measured 2026-12-05: nominal expiry 2027-12-04, real session dead in ~5 hours (02:41 worked, 09:25 refused).
        # A refusal that only prints is a quiet day; this writes the failure where the morning report reads it.
        import datetime as _dt
        state = os.environ.get('LOCALAPPDATA') or os.path.expanduser('~/.local/share')
        marker = os.path.join(state, 'omp', 'watch-later', 'COOKIES-EXPIRED.txt')
        os.makedirs(os.path.dirname(marker), exist_ok=True)
        open(marker, 'w', encoding='utf-8').write(
            _dt.datetime.now().isoformat(timespec='seconds') + ': the playlist refused these cookies; re-export to the same path')
        sys.stderr.write('watch-later: cookies refused; wrote ' + marker)
        raise
    items = []
    for line in out.splitlines():
        parts = line.split('|', 2)
        if len(parts) == 3 and re.fullmatch(r'[A-Za-z0-9_-]{11}', parts[1].strip()):
            items.append({'index': int(parts[0]), 'id': parts[1].strip(), 'title': parts[2].strip()})
    return items


def meta(cookies, vid):
    out = yt(['--skip-download', '--ignore-no-formats-error', '--print', '%(upload_date)s|%(duration)s', 'https://www.youtube.com/watch?v=' + vid], cookies)
    up, dur = (out.strip().split('|') + ['', ''])[:2]
    return {'upload_date': up, 'duration': dur}


def vtt_to_text(path):
    keep = []
    for line in open(path, encoding='utf-8', errors='replace'):
        line = line.strip()
        if not line or line == 'WEBVTT' or line.startswith(('Kind:', 'Language:', 'NOTE')) or '-->' in line:
            continue
        if re.match(r'^\d{2}:\d{2}', line):
            continue
        line = re.sub(r'<[^>]+>', '', line)
        if not keep or keep[-1] != line:
            keep.append(line)
    return '\n'.join(keep)


def fetch_comments(cookies, vid, workdir, limit):
    """Every comment for one video unless a number is given: --write-comments plus the info json.

    Measured 2026-12-05: a like-sorted head is a popularity filter, and the comment that mattered on the Inkling video was
    the 680-like top one (so the head is useful) while the correction on the five-AI video came from a single commenter with
    few likes. Truncating by popularity discards the second kind, so the default is unlimited and the whole set is written as
    JSONL; the .md beside it is only a reading aid, sorted by likes and capped, and it is never the record.
    """
    path = os.path.join(workdir, vid + '.info.json')
    limit_arg = 'all' if str(limit).lower() == 'all' else str(limit)
    args = ['--skip-download', '--write-info-json', '--write-comments',
            '--extractor-args', 'youtube:comment_sort=top;max_comments=%s' % limit_arg,
            '-o', os.path.join(workdir, vid + '.%(ext)s'),
            'https://www.youtube.com/watch?v=' + vid]
    try:
        yt(args, cookies)
    except SystemExit:
        return None
    if not os.path.exists(path):
        return None
    import json as _json
    info = _json.load(open(path, encoding='utf-8'))
    rows = info.get('comments') or []
    if not rows:
        return None
    jsonl = [ _json.dumps({'id': c.get('id'), 'parent': c.get('parent'), 'author': c.get('author'),
                           'likes': c.get('like_count'), 'when': c.get('timestamp'),
                           'text': c.get('text')}, ensure_ascii=False) for c in rows ]
    head = sorted(rows, key=lambda c: -(c.get('like_count') or 0))[:20]
    md = ['# Comments: %s' % info.get('title', vid), '',
          'id: %s | comments: %d (all saved as JSONL; this page is the 20 most liked)' % (vid, len(rows)), '']
    md += ['- (%s likes) %s' % (c.get('like_count', 0), ' '.join((c.get('text') or '').split())[:400]) for c in head]
    return chr(10).join(jsonl), chr(10).join(md)


def safe_name(title):
    """One title, one filename: the transcript and its comments must land under the same name."""
    return re.sub(r'[\\/:*?"<>|]', ' ', title)[:80].strip()


def cache_comments(vid, jsonl, md, state=None):
    """Comments are cached per video, not per run: a run that finds nothing new must still be able to bundle them.

    Measured 2026-12-05: a partial run fetched 99 comments for one video, was interrupted, and the next run counted that
    video as known and produced a bundle without them. The cache is the record; the run is just a fetch.
    """
    d = os.path.join(state or state_dir(), 'comments')
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, vid + '.jsonl'), 'w', encoding='utf-8', newline='').write(jsonl)
    open(os.path.join(d, vid + '.top.md'), 'w', encoding='utf-8', newline='').write(md)


def load_cached_comments(vid, state=None):
    """The cached (jsonl, top.md) pair for one video, or None when either file is absent."""
    d = os.path.join(state or state_dir(), 'comments')
    jpath = os.path.join(d, vid + '.jsonl')
    mpath = os.path.join(d, vid + '.top.md')
    if not (os.path.exists(jpath) and os.path.exists(mpath)):
        return None
    return (open(jpath, encoding='utf-8').read(), open(mpath, encoding='utf-8').read())


def fetch(cookies, vid, title, workdir):
    safe = safe_name(title)
    # No --convert-subs: that needs ffmpeg, which this Windows yt-dlp cannot find (measured 2026-12-04), and the
    # VTT parse below is already what the lab's transcripts use.
    try:
        yt(['--skip-download', '--ignore-no-formats-error', '--write-subs', '--write-auto-subs', '--sub-langs', 'en.*',
            '-o', os.path.join(workdir, '%(id)s.%(ext)s'),
            'https://www.youtube.com/watch?v=' + vid], cookies)
    except SystemExit:
        return None
    vtt = sorted(glob.glob(os.path.join(workdir, vid + '*.vtt')))
    if not vtt:
        return None
    return safe, vtt_to_text(vtt[0])


def comments_arg(v):
    """--comments as yt-dlp will see it: 'all' or a non-negative integer, refused early rather than by yt-dlp."""
    s = str(v).strip().lower()
    if s in ('', 'all'):
        return 'all'
    if s in ('off', 'none'):
        return '0'
    if s.isdigit():
        return s
    raise argparse.ArgumentTypeError("--comments takes 'all' or a non-negative integer, got %r" % v)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--limit', type=int, default=25, help='playlist items 1..N (Watch Later is ordered by date added)')
    ap.add_argument('--browser', default='chrome')
    ap.add_argument('--cookies-copy', default='', help='a copied profile dir with Local State + Default/Network/Cookies')
    ap.add_argument('--cookies-file', default='', help='Netscape cookies.txt, exported once')
    ap.add_argument('--lister', default='ytdlp', choices=['ytdlp', 'browser'],
                    help="'browser' reads the list from the agent-owned Playwright profile (no cookie file), 'ytdlp' uses cookies")
    ap.add_argument('--list-only', action='store_true')
    ap.add_argument('--since', default='', help='ISO date; requires --list-only, prints NDJSON of rows first seen on/after it')
    ap.add_argument('--comments', default='all', type=comments_arg,
                    help="'all' (default) fetches every comment, N fetches up to N, '0' disables. No popularity cap: a "
                         "useful outlier is exactly what a like-sorted head throws away")
    ap.add_argument('--zip-dir', default=os.path.join(os.path.expanduser('~'), 'Downloads'))
    ap.add_argument('--state', default='', help='state directory (default %%LOCALAPPDATA%%\\omp\\watch-later)')
    a = ap.parse_args()

    if a.since:
        if not a.list_only:
            ap.error('--since is only valid with --list-only: it reads the manifest, it does not harvest')
        try:
            since = dt.date.fromisoformat(a.since).isoformat()
        except ValueError:
            ap.error('--since must be an ISO date (YYYY-MM-DD): %r' % a.since)
        sd = a.state or state_dir()
        man_path = os.path.join(sd, 'manifest.json')
        n = print_new_ndjson(load_manifest(man_path), since)
        sys.stderr.write('harvest: %d new video(s) first seen on/after %s (manifest %s)\n'
                         % (n, since, man_path))
        return

    sd = a.state or state_dir()
    os.makedirs(sd, exist_ok=True)
    man_path = os.path.join(sd, 'manifest.json')
    manifest = load_manifest(man_path)
    videos = manifest['videos']

    # With --lister browser the playlist comes from the profile, and captions/comments on public videos need no
    # cookies at all. Passing the Chrome jar here made yt-dlp fail on a locked database (measured 2026-12-05).
    cookies = [] if a.lister == 'browser' else cookie_args(a)
    if a.lister == 'browser':
        import subprocess as _sp
        bp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'browser.py')
        _p = _sp.run([sys.executable, bp, '--print-list', '--limit', str(a.limit)], capture_output=True, text=True)
        if _p.returncode != 0:
            sys.stderr.write(_p.stderr[-400:])
            raise SystemExit('browser lister failed (run browser.py --login if the profile is signed out)')
        items = []
        for line in _p.stdout.splitlines():
            parts = line.split('|', 2)
            if len(parts) == 3:
                items.append({'index': int(parts[0]), 'id': parts[1], 'title': parts[2]})
    else:
        items = list_items(cookies, a.limit)
    today = dt.date.today().isoformat()
    new = [it for it in items if it['id'] not in videos]

    print('playlist items %d, known %d, new %d' % (len(items), len(items) - len(new), len(new)))
    for it in new:
        print('  NEW  %2d  %s  %s' % (it['index'], it['id'], it['title'][:80]))
    if a.list_only:
        return

    work = os.path.join(sd, 'work-' + today)
    os.makedirs(work, exist_ok=True)
    got = []
    got_comments = []
    comments_on = str(a.comments).strip().lower() not in ('', '0', 'off', 'none')
    for it in new:
        m = meta(cookies, it['id'])
        res = fetch(cookies, it['id'], it['title'], work)
        if not res:
            print('  no captions: %s %s' % (it['id'], it['title'][:60]))
        else:
            safe, text = res
            got.append({'id': it['id'], 'title': it['title'], 'safe': safe, 'text': text, **m})
        if comments_on:
            c = fetch_comments(cookies, it['id'], work, a.comments)
            if c:
                jsonl, md = c
                cache_comments(it['id'], jsonl, md, sd)
                got_comments.append({'id': it['id'], 'title': safe_name(it['title']),
                                     'jsonl': jsonl, 'md': md})
                print('  comments: %s %d' % (it['id'], len(jsonl.splitlines())))
            else:
                cached = load_cached_comments(it['id'], sd)
                if cached:
                    jsonl, md = cached
                    got_comments.append({'id': it['id'], 'title': safe_name(it['title']),
                                         'jsonl': jsonl, 'md': md})
                    print('  comments (cached): %s %d' % (it['id'], len(jsonl.splitlines())))
                else:
                    print('  comments unavailable: %s %s' % (it['id'], it['title'][:60]))
        videos[it['id']] = {'title': it['title'], 'first_seen': today, 'index': it['index'], **m}
        json.dump(manifest, open(man_path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

    if comments_on:
        # A run interrupted after the manifest recorded a video left its cached comments unbundled; a later run with
        # nothing new must still carry them into a zip (measured 2026-12-05: 99 comments lost that way). Bundled
        # videos are marked in the manifest after the zip is written, so each cached record is added once.
        bundled = {c['id'] for c in got_comments}
        for vid in sorted(videos):
            rec = videos[vid]
            if vid in bundled or rec.get('comments_bundled'):
                continue
            cached = load_cached_comments(vid, sd)
            if cached:
                jsonl, md = cached
                got_comments.append({'id': vid, 'title': safe_name(rec.get('title', vid)),
                                     'jsonl': jsonl, 'md': md})
                print('  comments (cached): %s %d' % (vid, len(jsonl.splitlines())))

    json.dump(manifest, open(man_path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    if not got and not got_comments:
        print('nothing to zip')
        return

    zpath = os.path.join(a.zip_dir, 'watch-later-transcripts-%s.zip' % today)
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        rows = ['| id | title | uploaded | words |', '|---|---|---|---|']
        for g in got:
            name = '%s [%s].txt' % (g['safe'], g['id'])
            z.writestr('transcripts/' + name, g['text'])
            rows.append('| %s | %s | %s | %d |' % (g['id'], g['title'], g.get('upload_date', ''), len(g['text'].split())))
        mani = ['# Watch Later transcripts - %s' % today, '',
                'Read from the playlist in **date-added order** (`--playlist-items 1-%d`), diffed against the manifest at' % a.limit,
                '`%s`.' % man_path, '', *rows, '',
                'Manifest records every video ever harvested, with the date it was first seen.']
        for c in got_comments:
            z.writestr('comments/%s [%s].jsonl' % (c['title'], c['id']), c['jsonl'])
            z.writestr('comments/%s [%s].comments.md' % (c['title'], c['id']), c['md'])
        z.writestr('MANIFEST.md', '\n'.join(mani) + '\n')
    for c in got_comments:
        videos[c['id']]['comments_bundled'] = True
    json.dump(manifest, open(man_path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('zip: %s (%d transcripts, %d with comments)' % (zpath, len(got), len(got_comments)))


if __name__ == '__main__':
    main()
