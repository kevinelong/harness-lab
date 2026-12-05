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
import hmac
import json
import os
import sqlite3
import sys
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOTS = {
    'local-llm-lab': r'C:\Users\kevin\local-llm-lab',
    'harness-lab': r'C:\Users\kevin\harness-lab',
    'model-pack-safety': r'C:\Users\kevin\model-pack-safety',
    'iimage': r'C:\Users\kevin\iimage',
}
SAFE_VERBS = ('repos', 'rows', 'last', 'report', 'unblock')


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


def make_handler(token):
    class H(BaseHTTPRequestHandler):
        server_version = 'manager/0.1'
        def log_message(self, fmt, *a):
            pass
        def _send(self, code, payload):
            body = json.dumps(payload, indent=1).encode('utf-8')
            self.send_response(code)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def _auth(self):
            got = (self.headers.get('Authorization') or '')
            want = 'Bearer ' + token
            if not hmac.compare_digest(got.encode(), want.encode()):
                self._send(401, {'error': 'unauthorised'})
                return False
            return True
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
                self._send(200, unblock(root, body.get('row') or '', body.get('note'), 'manager'))
            else:
                self._send(404, {'error': 'not a verb this surface has'})
    return H


def selftest():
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
    token = 'selftest-token'
    srv = ThreadingHTTPServer(('127.0.0.1', 0), make_handler(token))
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % port
    ok = True
    def check(name, cond, extra=''):
        nonlocal ok
        ok = ok and cond
        print(('PASS ' if cond else 'FAIL ') + name + ((' ' + extra) if extra else ''))
    # no token
    try:
        urllib.request.urlopen(base + '/repos', timeout=10)
        check('an unauthenticated request is refused', False)
    except urllib.error.HTTPError as e:
        check('an unauthenticated request is refused', e.code == 401, 'code=%d' % e.code)
    s, j = api_get('/repos', token, base)
    check('repos lists the self-test ledger', s == 200 and any(r['repo'] == 'selftest-repo' for r in j['repos']))
    s, j = api_get('/rows/selftest-repo?status=blocked', token, base)
    check('rows filters by status', s == 200 and j['rows'] and j['rows'][0]['id'] == 'a-blocked-row')
    req = urllib.request.Request(base + '/repos/selftest-repo/unblock',
                                 data=json.dumps({'row': 'a-blocked-row', 'note': 'selftest'}).encode(),
                                 headers={'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json'}, method='POST')
    with urllib.request.urlopen(req, timeout=10) as r:
        first = json.loads(r.read().decode())
    check('unblock flips a blocked row to pending', first.get('changed') is True)
    with urllib.request.urlopen(req, timeout=10) as r:
        second = json.loads(r.read().decode())
    check('unblock is idempotent', second.get('changed') is False)
    c = sqlite3.connect(db)
    n = c.execute('select count(*) from manager_audit').fetchone()[0]
    c.close()
    check('the write is audited once', n == 1, 'audit rows=%d' % n)
    # Asked WITH the token on purpose: the point is that the surface has no such verb for an authorised caller either.
    try:
        urllib.request.urlopen(urllib.request.Request(base + '/exec', headers={'Authorization': 'Bearer ' + token}), timeout=10)
        shell_ok = False
    except urllib.error.HTTPError as e:
        shell_ok = e.code == 404
    check('there is no shell verb even for an authorised caller', shell_ok)
    srv.shutdown()
    print('capability: %s' % ', '.join(SAFE_VERBS))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--serve', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--host', default='127.0.0.1')
    ap.add_argument('--port', type=int, default=8765)
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
    if not a.serve:
        ap.print_help()
        sys.exit(2)
    token = os.environ.get('MANAGER_TOKEN')
    if not token:
        sys.exit('MANAGER_TOKEN is required; never run this surface without a token')
    if a.host not in ('127.0.0.1', '::1') and not os.environ.get('MANAGER_ALLOW_NONLOOPBACK'):
        sys.exit('refusing to bind %s without MANAGER_ALLOW_NONLOOPBACK=1 (tailnet address recommended)' % a.host)
    print('manager on http://%s:%d verbs=%s' % (a.host, a.port, ','.join(SAFE_VERBS)))
    ThreadingHTTPServer((a.host, a.port), make_handler(token)).serve_forever()


if __name__ == '__main__':
    main()
