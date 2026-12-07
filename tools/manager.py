#!/usr/bin/env python3
"""The manager: one narrow HTTP surface over the per-repository loop ledgers.

Why it exists. Everything this week showed that the dangerous part of remote access is not the transport, it is the
capability behind it: a shell over a phone is a shell; a cookie jar in an APK is a session. So the phone gets FIVE
verbs and nothing else - list repositories, list rows, read the last round, read the 07:05 report, and unblock a row
(the one mechanical write a person actually does at 3 am). There is no endpoint that runs a command, reads a file by
path, or touches a browser profile. Transport is expected to be a tailnet or a tunnel; this process binds loopback by
default and refuses every request without a bearer token.

    python tools/manager.py --selftest                    # proves auth, the verbs, idempotent unblock, no shell path
    python tools/manager.py --serve --host 127.0.0.1 --port 8765
    MANAGER_TOKEN=... curl -H "Authorization: Bearer $MANAGER_TOKEN" http://127.0.0.1:8765/repos

Ledgers are opened read-only where possible; the single write is an UPDATE of one row's status to 'pending'.
"""
import argparse
import base64
import datetime
import hashlib
import hmac
import json
import os
import secrets
import sqlite3
import subprocess
import sys
import threading
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOTS = {
    'local-llm-lab': r'C:\Users\kevin\local-llm-lab',
    'harness-lab': r'C:\Users\kevin\harness-lab',
    'model-pack-safety': r'C:\Users\kevin\model-pack-safety',
    'iimage': r'C:\Users\kevin\iimage',
}
SAFE_VERBS = ('repos', 'rows', 'last', 'report', 'unblock')

# --- per-device tokens -----------------------------------------------------------------------
#
# Measured 2026-12-06: one MANAGER_TOKEN read once at start made "revoke this phone" mean restarting the service, so
# every device shared one secret and a lost phone could not be cut off on its own. The registry fixes exactly that
# and nothing else: each device gets a named token whose SHA-256 is stored (never the token), with a created date, an
# optional expiry and a revocation stamp. The five verbs do not change; only who is allowed to call them.
#
# The file is written 0600-equivalent (icacls: inheritance off, the account reads) and holds hashes only - a copy of
# it grants nothing.

TOKENS_ENV = 'MANAGER_TOKENS'
PER_DEVICE_PER_MINUTE = 60

# Request lines are written from the serving thread. The selftest runs 60 requests while its own PASS lines come from the
# main thread, and on 2026-12-07 that interleaving split lines in the pipe: three runs of the same suite reported 17, 17
# and 16 checks. A suite whose output cannot be counted is not evidence, so the suite silences the request log.
_REQUEST_LOG = True


def tokens_path():
    return os.environ.get(TOKENS_ENV) or os.path.join(
        os.environ.get('LOCALAPPDATA') or os.path.expanduser('~'), 'omp', 'manager-tokens.json')


def note_refusal(presented):
    """What a refusal records: how long the presented value was, and its fingerprint.

    Measured 2026-12-06: an app reported "43 characters were sent" and was still refused, and nothing distinguished a
    wrong value of the right length from a right value the service mishandled. Eight hex of a 256-bit token's SHA-256
    answers that from the log without being the token.
    """
    if not presented:
        return 'chars=0 sha256=-'
    return 'chars=%d sha256=%s' % (len(presented), hashlib.sha256(presented.encode('utf-8', 'replace')).hexdigest()[:8])


def status_report(roots=None, as_json=False):
    """The same five verbs' read half, on the desk, with no HTTP and no token.

    Measured 2026-12-07: the phone client needs a token, a tailnet address and a server; a person at the desk needs a
    sentence. Reading the ledgers directly is strictly less surface than any client - no secret to hold, no port to
    reach, no TLS question - and it is the same `counts`/`last_round` the HTTP surface answers with, so the two cannot
    disagree about what a repository contains.
    """
    report = []
    for name, root in sorted((roots or ROOTS).items()):
        counts_ = counts(root) or {}
        last = last_round(root)
        report.append({
            'repo': name,
            'rows': counts_,
            'last_round': last,
            'ledger': os.path.exists(ledger(root)),
        })
    if as_json:
        print(json.dumps({'repos': report}, indent=1))
        return report
    width = max([len(r['repo']) for r in report] + [4])
    print('%-*s  %7s %7s %7s %6s  %s' % (width, 'repo', 'blocked', 'running', 'pending', 'done', 'last round'))
    for r in report:
        c = r['rows']
        last = (r['last_round'] or ('no ledger' if not r['ledger'] else 'no round yet'))
        print('%-*s  %7d %7d %7d %6d  %s' % (width, r['repo'], c.get('blocked', 0), c.get('running', 0),
                                             c.get('pending', 0), c.get('done', 0), last))
    return report


def request_note(method, path, code, device=None, ua=None, at=None):
    """One line per request: what arrived, from which device, and what it got.

    Measured 2026-12-06: a phone reported a refusal, then nothing appeared in the log for twenty minutes and there was
    no way to tell "the app was never opened" from "the request never left the phone" from "it succeeded" - only 401s
    were recorded. A surface whose log cannot say whether a request happened is a surface you diagnose by guessing.
    """
    where = (' device=' + device) if device else ''
    # The client is named because a device token identifies *who*, not *what*: this box's own curl probes authenticate
    # as the same device the phone uses, so without this a probe and the app are indistinguishable in the log.
    client = (' ua=' + ua) if ua else ''
    clock = (at + ' ') if at else ''
    return '%srequest %s %s -> %d%s%s' % (clock, method, path.split('?')[0], code, where, client)


def hash_token(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def harden(path):
    """Best effort, Windows only: the account may read it and nobody else inherits a right to it."""
    if os.name != 'nt':
        return
    user = os.environ.get('USERNAME')
    if not user:
        return
    try:
        subprocess.run(['icacls', path, '/inheritance:r', '/grant:r', user + ':R'],
                       capture_output=True, timeout=20)
    except (OSError, subprocess.SubprocessError):
        pass


def load_registry(path=None):
    path = path or tokens_path()
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as fh:
        data = json.load(fh)
    tokens = data.get('tokens')
    return tokens if isinstance(tokens, list) else []


def save_registry(records, path=None):
    path = path or tokens_path()
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump({'tokens': records}, fh, indent=2)
        fh.write('\n')
    os.replace(tmp, path)
    harden(path)


def expires_at(days):
    if not days:
        return None
    return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=days)).isoformat()


def is_live(record, now=None):
    if record.get('revoked'):
        return False
    expires = record.get('expires')
    if not expires:
        return True
    now = now or datetime.datetime.now(datetime.timezone.utc)
    try:
        return datetime.datetime.fromisoformat(expires) > now
    except ValueError:
        return False


def issue_token(device, label=None, days=None, rotate=False):
    """Mint a token for one device; the token itself is returned once and only its hash is stored."""
    device = (device or '').strip()
    if not device or not all(c.isalnum() or c in '-_.' for c in device):
        raise SystemExit('a device id is letters, digits, dot, dash or underscore: %r' % device)
    records = load_registry()
    existing = [r for r in records if r.get('id') == device]
    if existing and not rotate:
        raise SystemExit('%s already has a token; --rotate replaces it and revokes the old value' % device)
    token = secrets.token_urlsafe(32)
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    record = {'id': device, 'label': (label or device).strip(), 'hash': hash_token(token),
              'created': now, 'expires': expires_at(days), 'revoked': None}
    if existing:
        record['created'] = now
        records = [r for r in records if r.get('id') != device] + [record]
    else:
        records.append(record)
    save_registry(records)
    return token, record


def revoke_token(device):
    records = load_registry()
    hit = False
    for r in records:
        if r.get('id') == device and not r.get('revoked'):
            r['revoked'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
            hit = True
    if hit:
        save_registry(records)
    return hit


class Tokens:
    """Who may call this surface: the live device tokens in the registry file, re-read when it changes.

    The re-read is the point. Measured 2026-12-06: the old single token was read once at start, so revoking meant
    restarting the service. A registry re-read when its mtime moves makes "revoke this phone" one command that takes
    effect on the next request, while the process keeps serving every other device.
    """

    def __init__(self, path=None, legacy=None):
        self.path = path or tokens_path()
        self.legacy = (legacy or '').strip() or None
        self.lock = threading.Lock()
        self.hits = {}
        self._mtime = None
        self._active = []
        self._refresh()

    def _refresh(self):
        try:
            mtime = os.path.getmtime(self.path)
        except OSError:
            mtime = None
        if mtime == self._mtime:
            return
        self._mtime = mtime
        try:
            self._active = [r for r in load_registry(self.path) if is_live(r)]
        except (ValueError, OSError):
            self._active = []

    @property
    def active(self):
        self._refresh()
        return self._active

    def describe(self):
        self._refresh()
        if not self._active and self.legacy:
            return 'legacy MANAGER_TOKEN (one shared secret)'
        ids = ', '.join(r.get('id', '?') for r in self._active)
        return '%d device token(s): %s' % (len(self._active), ids or 'none')

    def device_for(self, header):
        self._refresh()
        header = header or ''
        if not header.startswith('Bearer '):
            return None
        presented = header[7:].strip()
        if not presented:
            return None
        digest = hash_token(presented)
        for record in self._active:
            if hmac.compare_digest(digest, record.get('hash') or ''):
                return record.get('id')
        if self.legacy and hmac.compare_digest(presented, self.legacy):
            return 'legacy'
        return None

    def allow(self, device, per_minute=PER_DEVICE_PER_MINUTE):
        with self.lock:
            now = time.time()
            start, count = self.hits.get(device, (now, 0))
            if now - start >= 60.0:
                start, count = now, 0
            count += 1
            self.hits[device] = (start, count)
            return count <= per_minute


def ledger(root):
    return os.path.join(root, 'logs', 'plan-state.db')


def counts(root):
    p = ledger(root)
    if not os.path.exists(p):
        return None
    try:
        c = sqlite3.connect('file:%s?mode=ro' % p.replace('\\', '/'), uri=True)
        try:
            return dict(c.execute('select status, count(*) from plan_rows group by status'))
        finally:
            c.close()
    except sqlite3.Error:
        return None


def rows(root, status=None):
    p = ledger(root)
    if not os.path.exists(p):
        return []
    c = sqlite3.connect('file:%s?mode=ro' % p.replace('\\', '/'), uri=True)
    try:
        q = 'select id, status, owner from plan_rows'
        args = ()
        if status:
            q += ' where status = ?'
            args = (status,)
        q += ' order by id'
        return [{'id': r[0], 'status': r[1], 'owner': r[2]} for r in c.execute(q, args)]
    finally:
        c.close()


def last_round(root):
    p = os.path.join(root, 'logs', 'runs.log')
    if not os.path.exists(p):
        return None
    with open(p, encoding='utf-8', errors='replace') as f:
        lines = [l.rstrip('\n') for l in f if l.strip()]
    return lines[-1] if lines else None


def unblock(root, row_id, note, who):
    """The only write. Idempotent: a second call reports that the row was already pending, and writes nothing."""
    p = ledger(root)
    if not os.path.exists(p):
        return {'ok': False, 'error': 'no ledger at this repository'}
    c = sqlite3.connect(p)
    try:
        cur = c.execute('select status from plan_rows where id = ?', (row_id,))
        got = cur.fetchone()
        if not got:
            return {'ok': False, 'error': 'no such row'}
        if got[0] == 'pending':
            return {'ok': True, 'changed': False, 'status': 'pending', 'note': 'already pending'}
        c.execute("update plan_rows set status='pending', owner=NULL, claimed=NULL, finished=NULL where id = ?", (row_id,))
        c.execute('create table if not exists manager_audit (at text, who text, verb text, repo text, row text, note text)')
        c.execute('insert into manager_audit values (datetime(\'now\'),?,?,?,?,?)', (who, 'unblock', root, row_id, note or ''))
        c.commit()
        return {'ok': True, 'changed': True, 'status': 'pending'}
    finally:
        c.close()


def api_get(path, token, base):
    req = urllib.request.Request(base + path, headers={'Authorization': 'Bearer ' + token})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status, json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        return e.code, None


def make_handler(tokens):
    class H(BaseHTTPRequestHandler):
        server_version = 'manager/0.2'
        def log_message(self, fmt, *a):
            pass
        def _send(self, code, payload):
            body = json.dumps(payload, indent=1).encode('utf-8')
            self.send_response(code)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            if _REQUEST_LOG:
                ua = (self.headers.get('User-Agent') or '-')[:40]
                print(request_note(self.command, self.path, code, getattr(self, 'device', None), ua,
                                   time.strftime('%H:%M:%S')), flush=True)
        def _auth(self):
            header = self.headers.get('Authorization') or ''
            device = tokens.device_for(header)
            if device is None:
                presented = header[7:].strip() if header.startswith('Bearer ') else ''
                print('auth refused: presented %s' % note_refusal(presented), flush=True)
                self._send(401, {'error': 'unauthorised'})
                return None
            self.device = device
            if not tokens.allow(device):
                self._send(429, {'error': 'too many requests for this device', 'per_minute': PER_DEVICE_PER_MINUTE})
                return None
            return device
        def do_GET(self):
            if not self._auth():
                return
            parts = [p for p in self.path.split('?')[0].split('/') if p]
            qs = dict(x.split('=', 1) for x in self.path.split('?', 1)[1].split('&')) if '?' in self.path else {}
            if not parts or parts[0] not in SAFE_VERBS:
                self._send(404, {'error': 'not a verb this surface has', 'verbs': list(SAFE_VERBS)})
                return
            if parts[0] == 'repos':
                out = []
                for name, root in ROOTS.items():
                    c = counts(root)
                    if c is None:
                        continue
                    out.append({'repo': name, 'rows': c, 'last_round': last_round(root)})
                self._send(200, {'repos': out})
            elif parts[0] == 'rows' and len(parts) >= 2:
                root = ROOTS.get(parts[1])
                self._send(200 if root else 404, {'rows': rows(root, qs.get('status'))} if root else {'error': 'unknown repo'})
            elif parts[0] == 'last' and len(parts) >= 2:
                root = ROOTS.get(parts[1])
                self._send(200 if root else 404, {'last_round': last_round(root)} if root else {'error': 'unknown repo'})
            elif parts[0] == 'report':
                self._send(200, {'repos': [{'repo': n, 'last_round': last_round(r)} for n, r in ROOTS.items()]})
            else:
                self._send(400, {'error': 'unblock is a POST'})
        def do_POST(self):
            if not self._auth():
                return
            parts = [p for p in self.path.split('?')[0].split('/') if p]
            n = int(self.headers.get('Content-Length') or 0)
            body = {}
            if n:
                try:
                    body = json.loads(self.rfile.read(n).decode('utf-8'))
                except Exception:
                    body = {}
            if len(parts) == 3 and parts[0] == 'repos' and parts[2] == 'unblock':
                root = ROOTS.get(parts[1])
                if not root:
                    self._send(404, {'error': 'unknown repo'})
                    return
                self._send(200, unblock(root, body.get('row') or '', body.get('note'),
                                        'manager/' + str(self.device)))
            else:
                self._send(404, {'error': 'not a verb this surface has'})
    return H


def selftest():
    global _REQUEST_LOG
    _REQUEST_LOG = False
    import tempfile
    d = tempfile.mkdtemp(prefix='manager-selftest-')
    os.makedirs(os.path.join(d, 'logs'), exist_ok=True)
    db = os.path.join(d, 'logs', 'plan-state.db')
    c = sqlite3.connect(db)
    c.execute('create table plan_rows (id text primary key, status text, owner text, claimed text, finished text)')
    c.execute("insert into plan_rows (id,status) values ('a-blocked-row','blocked')")
    c.commit()
    c.close()
    ROOTS['selftest-repo'] = d
    os.environ[TOKENS_ENV] = os.path.join(d, 'manager-tokens.json')
    ok = True

    def check(name, cond, extra=''):
        nonlocal ok
        ok = ok and cond
        print(('PASS ' if cond else 'FAIL ') + name + ((' ' + extra) if extra else ''))

    phone, _ = issue_token('selftest-phone', label='selftest phone', days=7)
    legacy = 'selftest-legacy'
    tokens = Tokens(legacy=legacy)
    srv = ThreadingHTTPServer(('127.0.0.1', 0), make_handler(tokens))
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()

    def get(path, token, method='GET', body=None):
        req = urllib.request.Request(base + path, headers={'Authorization': 'Bearer ' + token}, method=method)
        if body is not None:
            req.data = json.dumps(body).encode()
            req.add_header('Content-Type', 'application/json')
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            return e.code, None

    try:
        urllib.request.urlopen(base + '/repos', timeout=10)
        check('an unauthenticated request is refused', False)
    except urllib.error.HTTPError as e:
        check('an unauthenticated request is refused', e.code == 401, 'code=%d' % e.code)
    s, j = get('/repos', phone)
    check('a device token lists the self-test ledger', s == 200 and any(r['repo'] == 'selftest-repo' for r in j['repos']))
    s, j = get('/rows/selftest-repo?status=blocked', phone)
    check('rows filters by status', s == 200 and j['rows'] and j['rows'][0]['id'] == 'a-blocked-row')
    s, j = get('/repos', legacy)
    check('the legacy MANAGER_TOKEN still works while the registry serves', s == 200)
    s, _ = get('/repos', 'not-a-token')
    check('an unknown token is refused', s == 401)

    s, first = get('/repos/selftest-repo/unblock', phone, 'POST', {'row': 'a-blocked-row', 'note': 'selftest'})
    check('unblock flips a blocked row to pending', s == 200 and first.get('changed') is True)
    s, second = get('/repos/selftest-repo/unblock', phone, 'POST', {'row': 'a-blocked-row', 'note': 'selftest'})
    check('unblock is idempotent', s == 200 and second.get('changed') is False)
    c = sqlite3.connect(db)
    who, n = c.execute('select who, count(*) from manager_audit group by who').fetchone()
    c.close()
    check('the write is audited once, under the device that made it', n == 1 and who == 'manager/selftest-phone',
          'who=%r rows=%d' % (who, n))

    # revocation takes effect on the next request, without restarting the process
    revoke_token('selftest-phone')
    s, _ = get('/repos', phone)
    check('a revoked token is refused on the next request, no restart', s == 401, 'code=%d' % s)

    # rotation: the new value works, the old one does not
    rotated, _ = issue_token('selftest-phone', rotate=True)
    s, _ = get('/repos', rotated)
    ok_new = s == 200
    s, _ = get('/repos', phone)
    check('rotation mints a new value and kills the old one', ok_new and s == 401)

    # an expired record is not live
    records = load_registry()
    records.append({'id': 'expired', 'label': 'expired', 'hash': hash_token('expired-token'),
                    'created': '2000-01-01T00:00:00+00:00', 'expires': '2000-01-02T00:00:00+00:00', 'revoked': None})
    save_registry(records)
    s, _ = get('/repos', 'expired-token')
    check('an expired token is refused', s == 401, 'code=%d' % s)

    with open(tokens_path(), encoding='utf-8') as fh:
        registry_text = fh.read()
    check('the registry stores hashes only, never a token', rotated not in registry_text and phone not in registry_text)

    # a per-device rate limit, on its own device so the others' quota is untouched
    burst, _ = issue_token('burst')
    codes = [get('/repos', burst)[0] for _ in range(PER_DEVICE_PER_MINUTE + 1)]
    check('the per-device rate limit refuses past its window', codes[0] == 200 and codes[-1] == 429,
          'first=%d last=%d' % (codes[0], codes[-1]))

    s, _ = get('/exec', rotated)
    check('there is no shell verb even for an authorised caller', s == 404, 'code=%d' % s)
    check('a request line names method, path, code and device',
          request_note('GET', '/repos?status=blocked', 200, 'phone', 'Dalvik/2.1.0 Test', '10:09:12')
          == '10:09:12 request GET /repos -> 200 device=phone ua=Dalvik/2.1.0 Test')
    check('a refused request line carries no device',
          request_note('GET', '/repos', 401) == 'request GET /repos -> 401')
    desk = status_report(roots={'selftest-repo': d})
    # the row was blocked when the fixture was built and unblocked earlier in this suite, so the assertion is that
    # the desk view read the ledger, not that the row is still blocked - a check that pinned the status would be
    # testing the fixture's order, not the reader
    check('the desk view reads the ledger without HTTP or a token',
          desk[0]['repo'] == 'selftest-repo' and sum(desk[0]['rows'].values()) == 1 and desk[0]['ledger'] is True)

    srv.shutdown()
    print('capability: %s' % ', '.join(SAFE_VERBS))
    print('auth: %s' % tokens.describe())
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description='The manager: five verbs over the loop ledgers, per-device tokens.')
    ap.add_argument('--serve', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--host', default='127.0.0.1')
    ap.add_argument('--port', type=int, default=8765)
    ap.add_argument('--issue', metavar='DEVICE', help='mint a token for one device; the value is printed once')
    ap.add_argument('--label', default=None)
    ap.add_argument('--days', type=int, default=None, help='expiry in days (default: none)')
    ap.add_argument('--rotate', action='store_true', help='replace an existing device token')
    ap.add_argument('--revoke', metavar='DEVICE', help='stop accepting this device on its next request')
    ap.add_argument('--list', action='store_true', dest='list_tokens')
    ap.add_argument('--fingerprints', action='store_true', help='with --list: the SHA-256 prefix a device token has')
    ap.add_argument('--status', action='store_true', help='the desk view: the same read-only report, no HTTP and no token')
    ap.add_argument('--json', action='store_true', help='with --status: the structure, for a script or a notifier')
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
    if a.status:
        status_report(as_json=a.json)
        return
    if a.issue:
        token, record = issue_token(a.issue, a.label, a.days, a.rotate)
        print('device %s issued - shown once, stored as a hash:' % record['id'])
        print(token)
        print('registry: %s' % tokens_path())
        return
    if a.revoke:
        print('revoked %s' % a.revoke if revoke_token(a.revoke) else 'no live token for %s' % a.revoke)
        return
    if a.list_tokens:
        records = load_registry()
        if not records:
            print('no device tokens; issue one with --issue <device>')
        for r in records:
            state = 'REVOKED' if r.get('revoked') else ('live' if is_live(r) else 'expired')
            extra = ('  sha256=' + (r.get('hash') or '')[:8]) if a.fingerprints else ''
            print('%-20s %-24s created %s  expires %s  %s%s' % (
                r.get('id'), r.get('label'), (r.get('created') or '')[:19], (r.get('expires') or '-')[:19], state, extra))
        return
    if not a.serve:
        ap.print_help()
        sys.exit(2)
    legacy = os.environ.get('MANAGER_TOKEN')
    tokens = Tokens(legacy=legacy)
    if not tokens.active and not tokens.legacy:
        sys.exit('no device token and no MANAGER_TOKEN: issue one with --issue <device>, then --serve')
    if a.host not in ('127.0.0.1', '::1') and not os.environ.get('MANAGER_ALLOW_NONLOOPBACK'):
        sys.exit('refusing to bind %s without MANAGER_ALLOW_NONLOOPBACK=1 (tailnet address recommended)' % a.host)
    print('manager on http://%s:%d verbs=%s' % (a.host, a.port, ','.join(SAFE_VERBS)))
    print('auth: %s' % tokens.describe())
    ThreadingHTTPServer((a.host, a.port), make_handler(tokens)).serve_forever()


if __name__ == '__main__':
    main()
