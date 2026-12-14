#!/usr/bin/env python3
"""Gate on the generated worker dashboard: every file link it renders points at a file that exists.

Why the page needs a gate: tools/worker-dashboard.ps1 decides at generation time which links it emits, but the page is
a snapshot. A project file renamed or deleted after the page was written leaves a link that looks exactly like a live
one until it is clicked, and nothing else in the repository reads dashboard.html (docs/DASHBOARD.md).

What is checked: every href/src attribute, quoted or not (a browser follows both). A file:/// URL is resolved as a
Windows or POSIX path (percent-decoded, fragment and query dropped); a relative link is resolved against the
dashboard's own directory. http(s), mailto, javascript, data, tel and scheme-relative (//host/path) links are
reported as not file claims and skipped - the gate only promises local files exist.

The seeded self-test runs in the same process, on a temporary copy beside the real page (so relative links resolve
identically), from which that copy's own directory holds the target: it must be reported dead. A check that cannot
catch a link it planted itself cannot be trusted to catch one that rotted. --seed runs only that half and exits 1,
which is what proves the failure path without editing the real page.

Exit 0 when the page has no dead file link and the seeded copy was rejected; 1 otherwise, naming each dead link.
"""
import argparse, os, re, sys, tempfile, urllib.parse

LINK_RE = re.compile(r'''(?<![\w-])(?:href|src)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+))''', re.I)


def resolve(raw, base_dir):
    """Return (resolved_path, display) for a local link, or None when it is not a file claim."""
    raw = raw.strip()
    if not raw or raw.startswith('#') or raw.startswith('//'):
        return None              # fragment only, or scheme-relative (//host/path: http/https, not a file)
    scheme = re.match(r'^([a-zA-Z][a-zA-Z0-9+.-]*):', raw)
    if scheme:
        if scheme.group(1).lower() != 'file':
            return None
        parts = urllib.parse.urlsplit(raw)
        path = urllib.parse.unquote(parts.path)
        if parts.netloc and parts.netloc.lower() not in ('', 'localhost'):
            path = '//' + parts.netloc + path
        elif re.match(r'^/[A-Za-z]:', path):
            path = path[1:]          # /C:/Users/... -> C:/Users/...
        if not path:
            return None
        return path
    path = urllib.parse.unquote(raw.split('#', 1)[0].split('?', 1)[0])
    if not path:
        return None
    return os.path.normpath(os.path.join(base_dir, path))


def check(path):
    """Return (total_local_links, [(href, resolved)] dead)."""
    text = open(path, encoding='utf-8', errors='replace').read()
    base = os.path.dirname(os.path.abspath(path))
    total = 0
    dead = []
    for m in LINK_RE.finditer(text):
        href = m.group(1) or m.group(2) or m.group(3) or ''
        target = resolve(href, base)
        if target is None:
            continue
        total += 1
        if not os.path.exists(target):
            dead.append((href, target))
    return total, dead


def report(path, total, dead):
    print('dashboard-links: %d local link(s) in %s' % (total, path))
    for href, target in dead:
        print('  DEAD %s -> %s' % (href, target))
    if not dead and total:
        print('dashboard-links: ok')


def seeded_copy(path):
    """Write a copy of the page beside it with one link to a path that does not exist. Returns (tmp, href)."""
    text = open(path, encoding='utf-8', errors='replace').read()
    base = os.path.dirname(os.path.abspath(path))
    dead_path = os.path.join(base, '__seeded-dead-link__.md')
    assert not os.path.exists(dead_path), dead_path
    href = 'file:///' + urllib.parse.quote(dead_path.replace('\\', '/'), safe='/:')
    anchor = '<a href="%s">seeded dead link</a>' % href
    text = text.replace('</body>', anchor + '</body>') if '</body>' in text else text + anchor
    fd, tmp = tempfile.mkstemp(prefix='.check-dashboard-links.', suffix='.html', dir=base)
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        f.write(text)
    return tmp, href


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dashboard', default=os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dashboard.html'))
    ap.add_argument('--seed', action='store_true',
                    help='check only a copy carrying one planted dead link; exits 1, which proves detection')
    a = ap.parse_args()
    page = os.path.abspath(a.dashboard)
    if not os.path.isfile(page):
        print('dashboard-links: FAIL no dashboard at %s (generate it with tools/worker-dashboard.ps1)' % page)
        return 1

    if a.seed:
        tmp, href = seeded_copy(page)
        try:
            total, dead = check(tmp)
            report(tmp, total, dead)
            hit = any(h == href for h, _ in dead)
            print('dashboard-links: seeded dead link %s' % ('detected' if hit else 'NOT detected - the gate is broken'))
        finally:
            os.unlink(tmp)
        return 1

    total, dead = check(page)
    report(page, total, dead)
    if dead:
        return 1

    tmp, href = seeded_copy(page)
    try:
        stotal, sdead = check(tmp)
        hit = any(h == href for h, _ in sdead)
        print('dashboard-links: self-test planted %s among %d local link(s): %s'
              % (href, stotal, 'rejected' if hit else 'MISSED - the gate is broken'))
    finally:
        os.unlink(tmp)
    return 0 if hit else 1


if __name__ == '__main__':
    sys.exit(main())
