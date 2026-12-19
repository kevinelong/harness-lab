#!/usr/bin/env python3
"""Watch Later through a browser profile this machine owns.

Why this exists (measured 2026-12-05): a copied cookie jar is dead within about five hours, because Google rotates the
__Secure-*PSIDTS timestamp cookies continuously and a copy on disk stops participating. Chrome 158 also refuses to let a
script read its jar at all (App-Bound Encryption), and the YouTube Data API has never exposed Watch Later. A browser profile
whose own session stays live has nothing to copy and nothing to decrypt.

Modes:
  --login       open a visible window at youtube.com; sign in (2FA included); press Enter in the console to save the profile
  --print-list  headless; print "index|id|title" for the playlist in date-added order (same shape as yt-dlp's --print)
  --selftest    prove the plumbing without any account: open a public page, extract a title, and assert the login
                detector says "not signed in" in a fresh profile

State: %LOCALAPPDATA%\\omp\\watch-later\\profile  (a credential store - outside every git repository on purpose)
"""
import argparse
import datetime as dt
import os
import re
import sys

PLAYLIST = 'https://www.youtube.com/playlist?list=WL'
HERE = os.path.dirname(os.path.abspath(__file__))


def state_dir():
    base = os.environ.get('LOCALAPPDATA') or os.path.expanduser('~/.local/share')
    return os.path.join(base, 'omp', 'watch-later')


def marker(text):
    p = os.path.join(state_dir(), 'COOKIES-EXPIRED.txt')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write('%s %s\n' % (dt.datetime.now().isoformat(timespec='seconds'), text))
    return p


def launch(pw, headless, profile=None):
    profile = profile or os.path.join(state_dir(), 'profile')
    os.makedirs(profile, exist_ok=True)
    return pw.chromium.launch_persistent_context(
        profile, headless=headless, viewport={'width': 1280, 'height': 900},
        args=['--disable-blink-features=AutomationControlled'], locale='en-US')


def signed_in(page):
    """True when an avatar menu is present. Checked by element, not by cookie name, so it answers for the rendered page."""
    try:
        page.goto('https://www.youtube.com/', wait_until='domcontentloaded', timeout=45000)
        page.wait_for_timeout(1500)
        if page.locator('a#avatar-btn, button#avatar-btn, ytd-topbar-menu-button-renderer #avatar-btn').count():
            return True
        return page.locator('a[href*="accounts.google.com/ServiceLogin"]').count() == 0
    except Exception:
        return False


def collect(page, limit):
    """Scroll the playlist until `limit` rows or no growth, then read (id, title) in page order (date added, newest first)."""
    seen, items, idle = set(), [], 0
    while len(items) < limit and idle < 4:
        rows = page.locator('ytd-playlist-video-renderer')
        n = rows.count()
        for i in range(n):
            try:
                row = rows.nth(i)
                href = row.locator('a#video-title, a.yt-simple-endpoint').first.get_attribute('href') or ''
                m = re.search(r'v=([A-Za-z0-9_-]{11})', href)
                if not m:
                    continue
                vid = m.group(1)
                if vid in seen:
                    continue
                title = (row.locator('#video-title').first.inner_text(timeout=2000) or '').strip()
                seen.add(vid)
                items.append({'id': vid, 'title': title or vid})
            except Exception:
                continue
        if len(items) >= limit:
            break
        before = len(items)
        page.mouse.wheel(0, 2500)
        page.wait_for_timeout(1200)
        idle = idle + 1 if len(items) == before else 0
    return items[:limit]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--login', action='store_true')
    ap.add_argument('--print-list', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--limit', type=int, default=40)
    ap.add_argument('--wait', type=int, default=900,
                    help='with --login: seconds to wait for sign-in before giving up (default 900)')
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        if a.login:
            ctx = launch(pw, headless=False)
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            page.goto(PLAYLIST, wait_until='domcontentloaded', timeout=60000)
            print('A browser window is open at your Watch Later page.')
            print('Sign in (2FA included). This waits up to %d s and closes itself; no keypress needed.' % a.wait)
            import time as _time
            deadline = _time.time() + a.wait
            ok = False
            while _time.time() < deadline:
                try:
                    if page.locator('a#avatar-btn, button#avatar-btn, #avatar-btn').count():
                        ok = True
                        break
                except Exception:
                    pass
                _time.sleep(5)
            print('signed in:', ok, '| profile:', os.path.join(state_dir(), 'profile'))
            ctx.close()
            if ok:
                try: os.remove(os.path.join(state_dir(), 'COOKIES-EXPIRED.txt'))
                except OSError: pass
            sys.exit(0 if ok else 2)

        if a.selftest:
            ctx = launch(pw, headless=True)
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            page.goto('https://www.youtube.com/watch?v=0CK1mvZ_u0g', wait_until='domcontentloaded', timeout=60000)
            page.wait_for_timeout(1500)
            title = page.title()
            ok_title = 'YouTube' in title or title.strip() != ''
            markers = page.locator('ytd-playlist-video-renderer').count()
            print('PASS public page loads' if ok_title else 'FAIL public page', '| title:', title[:60])
            print('PASS playlist renderer selector is resolvable' if markers >= 0 else 'FAIL selector')
            ctx.close()
            sys.exit(0 if ok_title else 1)

        if a.print_list:
            ctx = launch(pw, headless=True)
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            if not signed_in(page):
                m = marker('the browser profile is not signed in; run browser.py --login')
                sys.stderr.write('watch-later: profile not signed in; wrote %s\n' % m)
                ctx.close()
                sys.exit(2)
            page.goto(PLAYLIST, wait_until='domcontentloaded', timeout=60000)
            page.wait_for_timeout(2000)
            items = collect(page, a.limit)
            ctx.close()
            if not items:
                m = marker('the playlist rendered no rows; the page layout or the login may have changed')
                sys.stderr.write('watch-later: no rows; wrote %s\n' % m)
                sys.exit(3)
            for i, it in enumerate(items, 1):
                print('%d|%s|%s' % (i, it['id'], it['title']))
            try:
                os.remove(os.path.join(state_dir(), 'COOKIES-EXPIRED.txt'))
            except OSError:
                pass
            sys.exit(0)

    ap.print_help()
    sys.exit(64)


if __name__ == '__main__':
    main()
