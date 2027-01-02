#!/usr/bin/env python3
"""The manager: one narrow HTTP surface over the per-repository loop ledgers.

Why it exists. Everything this week showed that the dangerous part of remote access is not the transport, it is the
capability behind it: a shell over a phone is a shell; a cookie jar in an APK is a session. So the surface is seven
verbs wide - list repositories, list rows, read the last round, read the 07:05 report, unblock a row, file a row
from text, and say a thing about a queue. There is no endpoint that runs a caller's command, reads a file by a
caller's path, or touches a browser profile: `add` writes one spec file into docs/rows of a repository on this list,
after checking every field, and commits that one path; `comment` writes one markdown file under docs/reviews the same
way. Both are refused while a round is live in that repository, because the driver cuts its worktree from the trunk
and commits its own bookkeeping there. Transport is expected to be a tailnet or a tunnel; this process binds loopback
by default and refuses every API request without a bearer token.

GET / is a static page (no data, no token) that lets a browser paste a device token and then call the seven verbs; until
2026-12-07 no stock browser could set an Authorization header, so the surface had no person-facing client. GET /app
(2026-12-19) serves the read-only Fleet Control grid/room and the /api/v1 read model described in
docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md; the static page and app are shells only, every data/write call needs the
Bearer token. /api/v1/model-state (2026-12-28) is the model-state tile read model built by tools/model_state.py,
which shows null with a named reason for any field its sources cannot supply, never 0. Phase 4 (2026-12-28) of the
same plan adds the operational hardening: POST /api/v1/token/rotate retires the caller's token and hands back the new
value once, GET /api/v1/audit lists the manager writes (both bearer-gated), and an over-rate caller is answered 429
with a Retry-After header naming how long the window stays closed.

    python tools/manager.py --selftest                    # proves auth, the verbs, idempotent writes, no shell path
    python tools/manager.py --unblock <repo> --row <id> --text "why"   # the desk unblock, no HTTP and no token
    python tools/manager.py --serve --host 127.0.0.1 --port 8765
    MANAGER_TOKEN=... curl -H "Authorization: Bearer $MANAGER_TOKEN" http://127.0.0.1:8765/repos

Ledgers are opened read-only where possible; the three writes are a row's status back to 'pending', a new row spec
committed to the repository's trunk, and a comment committed to docs/reviews.
"""
import argparse
import base64
import datetime
import hashlib
import hmac
import json
import os
import re
import secrets
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# The fleet's list is the loop's own registry, `devloop.json`, read from beside this file: one list, so the manager
# cannot report a fleet that is not the one the driver runs. Measured 2026-12-13: the literal below listed four
# repositories while the registry named fifteen, and first-circle and lumen had been registered an hour earlier with
# the manager still silent about them. The literal stays only as what to use when that file is absent (the selftest,
# a fresh clone), and a path that does not exist is left out rather than reported empty.
_FALLBACK_ROOTS = {
    'local-llm-lab': r'C:\Users\kevin\local-llm-lab',
    'harness-lab': r'C:\Users\kevin\harness-lab',
    'model-pack-safety': r'C:\Users\kevin\model-pack-safety',
    'iimage': r'C:\Users\kevin\iimage',
}


def load_roots(path=None):
    """Every repository the driver knows about, from the file the driver reads."""
    where = path or os.environ.get('DEVLOOP_JSON') or os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'devloop.json')
    try:
        with open(where, encoding='utf-8-sig') as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return dict(_FALLBACK_ROOTS)
    named = {}
    for entry in data.get('projects') or []:
        name, root = entry.get('name'), entry.get('path')
        if name and root and os.path.isdir(root):
            named[name] = root
    return named or dict(_FALLBACK_ROOTS)


ROOTS = load_roots()
SAFE_VERBS = ('repos', 'rows', 'last', 'report', 'unblock', 'add', 'comment')
REVIEWS_DIR = ('docs', 'reviews')
MAX_COMMENT = 4000
MAX_TITLE = 160
MAX_NOTE = 8000
MAX_ACCEPTANCE = 4000
MAX_FILES = 40
ROW_KINDS = ('fix', 'feature', 'none')
ROW_SIZES = ('small', 'medium', 'long')
MAX_BODY = 262144

# --- per-device tokens -----------------------------------------------------------------------
#
# Measured 2026-12-06: one MANAGER_TOKEN read once at start made "revoke this phone" mean restarting the service, so
# every device shared one secret and a lost phone could not be cut off on its own. The registry fixes exactly that
# and nothing else: each device gets a named token whose SHA-256 is stored (never the token), with a created date, an
# optional expiry and a revocation stamp. The verbs do not change; only who is allowed to call them.
#
# The file is written 0600-equivalent (icacls: inheritance off, the account reads) and holds hashes only - a copy of
# it grants nothing.

TOKENS_ENV = 'MANAGER_TOKENS'
PER_DEVICE_PER_MINUTE = 60

# --- one-time pairing codes ------------------------------------------------------------------
#
# Letting a phone pair without pasting a long-lived token: `--pair-code` mints a short random code
# with a TTL and a label, stores only its SHA-256 (plus expiry and label) in the pairing registry,
# and prints a `fleetcontrol://pair?...` payload for a QR screen to scan. The phone exchanges the
# code once at POST /pair for a normal device token in the existing token registry. The plaintext
# code is never written anywhere: a copy of the registry cannot be exchanged.

PAIR_CODES_ENV = 'MANAGER_PAIR_CODES'
PAIR_TTL_SECONDS = 300
PAIR_TOKEN_DAYS = 365
PAIR_PER_SOURCE_PER_MINUTE = 10
_PAIR_LOCK = threading.Lock()

# Request lines are written from the serving thread. The selftest runs 60 requests while its own PASS lines come from the
# main thread, and on 2026-12-07 that interleaving split lines in the pipe: three runs of the same suite reported 17, 17
# and 16 checks. A suite whose output cannot be counted is not evidence, so the suite silences the request log.
_REQUEST_LOG = True


def tokens_path():
    return os.environ.get(TOKENS_ENV) or os.path.join(
        os.environ.get('LOCALAPPDATA') or os.path.expanduser('~'), 'omp', 'manager-tokens.json')


def pair_codes_path():
    return os.environ.get(PAIR_CODES_ENV) or os.path.join(
        os.environ.get('LOCALAPPDATA') or os.path.expanduser('~'), 'omp', 'manager-pair-codes.json')


def load_pair_codes(path=None):
    path = path or pair_codes_path()
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as fh:
        data = json.load(fh)
    codes = data.get('codes') if isinstance(data, dict) else None
    return codes if isinstance(codes, list) else []


def save_pair_codes(records, path=None):
    path = path or pair_codes_path()
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump({'codes': records}, fh, indent=2)
        fh.write('\n')
    os.replace(tmp, path)
    harden(path)


def tailnet_address():
    """The tailnet IPv4 this box answers on, via the tailscale CLI when it is installed."""
    exe = shutil.which('tailscale')
    if not exe and os.name == 'nt':
        candidate = r'C:\Program Files\Tailscale\tailscale.exe'
        if os.path.exists(candidate):
            exe = candidate
    if not exe:
        return None
    try:
        proc = subprocess.run([exe, 'ip', '-4'], capture_output=True, text=True, timeout=5)
    except (OSError, subprocess.SubprocessError):
        return None
    for line in (proc.stdout or '').splitlines():
        line = line.strip()
        if re.fullmatch(r'\d+\.\d+\.\d+\.\d+', line):
            return line
    return None


def default_public_base(port=8765):
    """MANAGER_PUBLIC_BASE if set, else the tailnet address, else loopback."""
    configured = (os.environ.get('MANAGER_PUBLIC_BASE') or '').strip()
    if configured:
        return configured.rstrip('/')
    ip = tailnet_address()
    if ip:
        return 'http://%s:%d' % (ip, port)
    return 'http://127.0.0.1:%d' % port


def pairing_url(base, code, exp):
    query = urllib.parse.urlencode(
        {'base': base, 'code': code, 'exp': str(int(exp))}, quote_via=urllib.parse.quote)
    return 'fleetcontrol://pair?' + query


def mint_pair_code(label=None, ttl=PAIR_TTL_SECONDS, days=PAIR_TOKEN_DAYS, base=None):
    """Mint one one-time pairing code; return the payload and store only its hash."""
    label = (label or 'phone').strip() or 'phone'
    ttl = PAIR_TTL_SECONDS if ttl is None else int(ttl)
    days = PAIR_TOKEN_DAYS if days is None else int(days)
    code = secrets.token_urlsafe(8)
    now = time.time()
    exp = int(now + ttl)
    record = {
        'hash': hash_token(code),
        'label': label,
        'expires': exp,
        'days': days,
        'created': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'used': None,
    }
    with _PAIR_LOCK:
        records = load_pair_codes()
        cutoff = now - 86400
        records = [r for r in records
                   if not (isinstance(r.get('expires'), (int, float)) and r['expires'] < cutoff)]
        records.append(record)
        save_pair_codes(records)
    base = (base or default_public_base()).rstrip('/')
    return {
        'code': code,
        'label': label,
        'ttl': ttl,
        'days': days,
        'exp': exp,
        'base': base,
        'url': pairing_url(base, code, exp),
    }


def pair_device_id(label):
    """A new device id derived from the label, or paired-<n> when that id is taken."""
    raw = (label or '').strip()
    base = re.sub(r'[^A-Za-z0-9_.-]+', '-', raw).strip('.-_')[:48].strip('.-_')
    existing = {r.get('id') for r in load_registry()}
    if base and base not in existing:
        return base
    n = 1
    while 'paired-%d' % n in existing:
        n += 1
    return 'paired-%d' % n


def consume_pair_code(code):
    """Exchange a live unused pairing code for a device token, consuming the code atomically."""
    code = code.strip() if isinstance(code, str) else ''
    if not code:
        return 400, {'error': 'a pairing code is required'}
    digest = hash_token(code)
    with _PAIR_LOCK:
        try:
            records = load_pair_codes()
        except (OSError, ValueError):
            return 500, {'error': 'the pairing code registry is unreadable'}
        match = None
        for record in records:
            if isinstance(record, dict) and hmac.compare_digest(digest, record.get('hash') or ''):
                match = record
                break
        if match is None:
            return 403, {'error': 'unknown or wrong pairing code'}
        if match.get('used'):
            return 409, {'error': 'pairing code already used'}
        try:
            expires = float(match.get('expires') or 0)
        except (TypeError, ValueError):
            expires = 0
        if time.time() > expires:
            return 410, {'error': 'pairing code expired'}
        device = pair_device_id(match.get('label'))
        days = match.get('days', PAIR_TOKEN_DAYS)
        try:
            token, record = issue_token(device, label=match.get('label') or device, days=days)
        except SystemExit as exc:
            return 500, {'error': 'could not issue a device token: %s' % exc}
        match['used'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        match['device'] = device
        try:
            save_pair_codes(records)
        except OSError:
            return 500, {'error': 'could not record the pairing code as used'}
        return 200, {'token': token, 'device': device, 'expires': record.get('expires')}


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
    """The same read verbs, on the desk, with no HTTP and no token.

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


def rotate_device_token(device):
    """Replace the live token for one device and return the new value once.

    Used by POST /api/v1/token/rotate: the caller proves who it is with the token it is about to retire, only the new
    value's hash is stored, the device keeps its label and expiry, and the previous value is refused on the very next
    request because its hash is no longer in the registry.
    """
    device = (device or '').strip()
    records = load_registry()
    mine = [r for r in records if r.get('id') == device]
    if not device or not mine:
        return None
    token = secrets.token_urlsafe(32)
    record = {'id': device, 'label': mine[-1].get('label') or device, 'hash': hash_token(token),
              'created': datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'expires': mine[-1].get('expires'), 'revoked': None}
    save_registry([r for r in records if r.get('id') != device] + [record])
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
            st = os.stat(self.path)
            stamp = (st.st_mtime_ns, st.st_size)
        except OSError:
            stamp = None
        if stamp == self._mtime:
            return
        self._mtime = stamp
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

    def retry_after(self, device):
        """Seconds until this device's current one-minute window closes, at least 1.

        Sent as the Retry-After header on the 429 so a refused client is told how long the window stays closed
        instead of retrying blindly into it.
        """
        with self.lock:
            start, _ = self.hits.get(device, (time.time(), 0))
            remaining = 60.0 - (time.time() - start)
        return max(1, int(remaining) + 1)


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


# --- the manager loop's memo: the state the last session reasoned about ---------------------------------------------
#
# tools/manager-loop.ps1 wrote logs/manager-last.json only for an exit-0 session, with a comment claiming a cut
# session "changed nothing, so the same state must be retried". Measured 2026-12-13: 15 consecutive launches ended
# "cut at the 10-minute budget" and the memo never existed, while the cut sessions of 13:29 and 14:14 each wrote their
# cycle note and a steering comment. A cut session whose cycle note was updated inside its own window did reason about
# the state, so its state is memorised; one that wrote nothing is not, and the next tick retries it. The policy lives
# here so the selftest proves it and the loop calls it instead of deciding inline.

def _memo_field(item, *names):
    """One identity field from a memo-entry dict, or an empty string when the entry has none."""
    if not isinstance(item, dict):
        return ''
    for name in names:
        value = item.get(name)
        if value is not None and value != '':
            return str(value)
    return ''


def memo_signature(held, review, blocked, nightly, empty=None):
    """The state identity the manager loop memorises: what the last session reasoned about.

    Architecture review 2026-12-17: the loop's signature was held=[numbers] review=[numbers] blocked=[name:count]
    empty=[names], so it skipped when PR 13 acquired a new head SHA, when another repository had PR 13, when a
    different row was blocked with the same count, and when nightly failures appeared. Each entry is keyed by its
    identity - repo, PR number and head SHA for a pull request; repo and row id for a block; repo, gate and revision
    for a nightly failure - so a real change is a new signature and the same state keeps the same signature.
    """
    held_keys = sorted('%s#%s@%s' % (_memo_field(x, 'repo'), _memo_field(x, 'number'), _memo_field(x, 'head'))
                       for x in (held or []))
    review_keys = sorted('%s#%s@%s' % (_memo_field(x, 'repo'), _memo_field(x, 'number'), _memo_field(x, 'head'))
                         for x in (review or []))
    blocked_keys = sorted('%s:%s' % (_memo_field(x, 'repo'), _memo_field(x, 'row'))
                          for x in (blocked or []))
    nightly_keys = sorted('%s:%s@%s' % (_memo_field(x, 'repo'), _memo_field(x, 'gate'),
                                        _memo_field(x, 'rev', 'revision'))
                          for x in (nightly or []))
    empty_keys = sorted(str(name) for name in (empty or []))
    return 'held=[%s] review=[%s] blocked=[%s] nightly=[%s] empty=[%s]' % (
        ','.join(held_keys), ','.join(review_keys), ','.join(blocked_keys),
        ','.join(nightly_keys), ','.join(empty_keys))


def memo_skip(signature, memo, cut_recorded):
    """The skip decision for one cycle: the line to log when the memo covers this state, else None.

    `memo` is the parsed logs/manager-last.json record (or None); `cut_recorded` says whether a cut-at-budget memo's
    session updated its cycle note inside its own window (an exit-0 memo is always covered).
    """
    if not isinstance(memo, dict) or not signature or memo.get('signature') != signature:
        return None
    if memo.get('exit') == 0:
        covered = True
    elif memo.get('exit') == 'cut':
        covered = bool(cut_recorded)
    else:
        covered = False
    if not covered:
        return None
    return ('same state as %s - the last session already reasoned about it, '
            'so none is spent (use -Force to override)' % (memo.get('at') or 'unknown'))


def memo_record(exit_code, cut_recorded):
    """Whether a finished session's state is memorised: exit 0, or cut at the wall budget with its cycle note written."""
    if exit_code == 0:
        return True
    return exit_code == 'cut' and bool(cut_recorded)


def memo_write(memo_path, signature, exit_code, cut_recorded, brief='', at=None):
    """Write the memo for a finished session when the policy says so, overwriting any earlier memo.

    Returns the record written, or None when the session is not memorised.
    """
    if not memo_record(exit_code, cut_recorded):
        return None
    record = {
        'signature': signature,
        'at': at or datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'exit': exit_code,
        'cut_recorded': bool(cut_recorded) if exit_code == 'cut' else False,
        'brief': brief,
    }
    folder = os.path.dirname(os.path.abspath(memo_path))
    if folder:
        os.makedirs(folder, exist_ok=True)
    tmp = memo_path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(record, fh, separators=(',', ':'))
    os.replace(tmp, memo_path)
    return record


def memo_cli(request_path):
    """The bridge manager-loop.ps1 calls: one JSON request in, one JSON answer out, so the policy is not re-decided."""
    with open(request_path, encoding='utf-8') as fh:
        req = json.load(fh)
    op = req.get('op')
    if op == 'skip':
        answer = memo_skip(req.get('signature'), req.get('memo'), req.get('cut_recorded', False))
        print(json.dumps({'skip': answer is not None, 'answer': answer}))
        return 0
    if op == 'record':
        record = memo_write(req.get('memo_path'), req.get('signature'), req.get('exit'),
                            req.get('cut_recorded', False), brief=req.get('brief') or '', at=req.get('at'))
        print(json.dumps({'recorded': record is not None, 'memo': record}))
        return 0
    if op == 'signature':
        # The loop passes the state it measured and lets manager.py own the identity, including nightly logs read and
        # triaged here. `nightly` is accepted directly for callers that already hold triage records.
        nightly = req.get('nightly')
        if nightly is None:
            nightly = []
            for entry in (req.get('nightly_logs') or []):
                if not isinstance(entry, dict):
                    continue
                path = entry.get('path')
                if not path or not os.path.exists(path):
                    continue
                repo = entry.get('repo') or ''
                for rec in nightly_triage(path):
                    nightly.append({'repo': repo or rec.get('repo', ''),
                                    'gate': rec.get('gate', ''),
                                    'rev': rec.get('revision', '')})
        signature = memo_signature(req.get('held'), req.get('review'), req.get('blocked'), nightly,
                                   empty=req.get('empty'))
        print(json.dumps({'signature': signature, 'nightly': len(nightly)}))
        return 0
    sys.stderr.write('memo: unknown op %r\n' % (op,))
    return 2


# --- nightly triage: a failed sweep becomes one deduplicated record ------------------------------------------------
#
# Architecture review 2026-12-17: iimage recorded failures in every sweep on Dec 10-17 (2026-12-18:
# gate-bump-subject, gate-installed-binary, move-confirm-responsive) while the 10:29 manager note listed 229 done and
# zero blocked. `logs/nightly.log` is the only place those failures existed, and each date was a separate line, so a
# nightly failure never became one triage record a manager could count or skip. This parser reads the summary lines
# written by tools/nightly.ps1 (and the indented `FAIL <gate>`, `evidence:` and `revision=` details) and folds
# occurrences with the same (repo, gate, revision, symptom) into one record carrying first_failure, last_failure,
# revision, evidence_path and a dedupe_key that does not change when the same failure recurs on a new date.

_NIGHTLY_SUMMARY_RE = re.compile(
    r'^(\d{4}-\d{2}-\d{2}T\S+)\s+([^\s:]+):\s+(\S+)\s+(PASS|FAIL)\b(.*)$', re.I)
_NIGHTLY_FAIL_RE = re.compile(r'^\s+FAIL\s+(.*)$')
_NIGHTLY_EVIDENCE_RE = re.compile(r'^\s+evidence:\s*(.*?)\s*$', re.I)
_NIGHTLY_REVISION_RE = re.compile(r'(?:^|\s)revision\s*[:=]\s*([^\s,;]+)', re.I)


def _triage_key(repo, gate, revision, symptom):
    raw = '\x1f'.join((repo or '', gate or '', revision or '', symptom or ''))
    return hashlib.sha256(raw.encode('utf-8', 'replace')).hexdigest()[:16]


def _triage_fold(records, seen, repo, gate, stamp, revision, evidence, symptom):
    """Fold one occurrence into the record for (repo, gate, revision, symptom), keeping first/last timestamps."""
    key = _triage_key(repo, gate, revision, symptom)
    rec = seen.get(key)
    if rec is None:
        rec = {
            'repo': repo,
            'gate': gate,
            'first_failure': stamp,
            'last_failure': stamp,
            'revision': revision,
            'evidence_path': evidence,
            'dedupe_key': key,
        }
        seen[key] = rec
        records.append(rec)
        return
    if stamp < rec['first_failure']:
        rec['first_failure'] = stamp
    if stamp > rec['last_failure']:
        rec['last_failure'] = stamp
    if evidence:
        rec['evidence_path'] = evidence


def parse_nightly_log(text, default_evidence=''):
    """Parse nightly sweep log text into deduplicated triage records, oldest failure first."""
    records = []
    seen = {}
    block = None  # the failure block currently being read

    def close(block):
        if not block or block.get('verdict') != 'FAIL':
            return
        revision = block.get('revision') or 'unknown'
        evidence = block.get('evidence') or default_evidence
        failures = block.get('failures') or []
        if not failures:
            failures = [{'gate': block.get('kind') or 'sweep', 'symptom': block.get('symptom') or ''}]
        for f in failures:
            _triage_fold(records, seen, block['repo'], f['gate'], block['stamp'], revision, evidence,
                         f.get('symptom') or '')

    for raw in text.splitlines():
        line = raw.rstrip('\r\n')
        m = _NIGHTLY_SUMMARY_RE.match(line)
        if m:
            close(block)
            stamp, repo, kind, verdict, rest = m.groups()
            rev = _NIGHTLY_REVISION_RE.search(rest)
            block = {
                'stamp': stamp, 'repo': repo, 'kind': kind, 'verdict': verdict.upper(),
                'revision': rev.group(1) if rev else None, 'evidence': None,
                'failures': [], 'symptom': '', 'pending': None,
            }
            continue
        if not line.strip():
            continue
        if block is None or not line[:1].isspace():
            close(block)
            block = None
            continue
        rev = _NIGHTLY_REVISION_RE.search(line)
        if rev:
            block['revision'] = rev.group(1)
            continue
        ev = _NIGHTLY_EVIDENCE_RE.match(line)
        if ev:
            block['evidence'] = ev.group(1)
            continue
        fm = _NIGHTLY_FAIL_RE.match(line)
        if fm:
            rest = fm.group(1).strip()
            name = re.split(r'\s{2,}', rest, maxsplit=1)[0].strip() if rest else ''
            if not name:
                continue
            entry = {'gate': name, 'symptom': ''}
            block['failures'].append(entry)
            block['pending'] = entry
            continue
        body = line.strip()
        if body.lower().startswith('gates:'):
            continue
        if block['pending'] is not None and not block['pending']['symptom']:
            block['pending']['symptom'] = body[:200]
        elif block['failures']:
            # detail under an already-described gate: keep the first line that names the failure
            if not block['pending']:
                block['symptom'] = (block['symptom'] + ' ' + body).strip()[:200]
        else:
            block['symptom'] = (block['symptom'] + ' ' + body).strip()[:200]
    close(block)
    records.sort(key=lambda r: (r['first_failure'], r['repo'], r['gate'], r['dedupe_key']))
    return records


def nightly_triage(log_path):
    """The triage records for one nightly log file; a missing file is an empty list."""
    with open(log_path, encoding='utf-8', errors='replace') as fh:
        text = fh.read()
    return parse_nightly_log(text, default_evidence=log_path)


def nightly_triage_signature(records):
    """A stable manager-state signature from triage records: only the dedupe keys, so a new date with the same
    revision keeps the same signature and a changed revision changes it."""
    return 'nightly=[' + ','.join(sorted(r['dedupe_key'] for r in records)) + ']'


def unblock(root, row_id, note, who):
    """One of the two writes. Refused unless the row is blocked by a red acceptance that is green at the clean trunk.

    Measured 2026-12-13: a phone tap on iimage's blocked rename-undo row re-queued it unconditionally, spending a
    30-45 minute round to reproduce the same red base and block again. The row's acceptance runs in a clean worktree
    at trunk HEAD first: a red answer refuses with the command and its first failing line, and only exit 0 flips the
    row to pending and says the measurement it made. Scope/declaration blocks are not acceptance failures and are
    refused untouched, before any command runs. A refusal writes nothing, so a repeat is still safe.
    """
    p = ledger(root)
    if not os.path.exists(p):
        return {'ok': False, 'error': 'no ledger at this repository'}
    row_id = str(row_id or '').strip()
    if not row_id:
        return {'ok': False, 'refused': True, 'error': 'refused: a row id is needed'}
    c = sqlite3.connect(p)
    try:
        try:
            got = c.execute('select status, result_note from plan_rows where id = ?', (row_id,)).fetchone()
        except sqlite3.OperationalError:
            got = c.execute('select status, NULL from plan_rows where id = ?', (row_id,)).fetchone()
        if not got:
            return {'ok': False, 'error': 'no such row: %s' % row_id}
        status, reason = got[0], (got[1] or '')
    finally:
        c.close()
    if status != 'blocked':
        return {'ok': False, 'refused': True, 'status': status,
                'error': 'refused: row %s is %s, not blocked' % (row_id, status)}
    low = reason.lower()
    if re.search(r'\b(declaration|scope)\b', low):
        return {'ok': False, 'refused': True, 'status': 'blocked',
                'error': 'refused: row %s is blocked for scope/declaration, not a red acceptance: %s' % (row_id, reason[:300])}
    if reason.strip() and not ('acceptance' in low and any(w in low for w in ('fail', 'exit', 'red'))):
        return {'ok': False, 'refused': True, 'status': 'blocked',
                'error': 'refused: row %s is blocked for a reason other than a red acceptance: %s' % (row_id, reason[:300])}
    spec = _row_spec(root, row_id)
    if not spec:
        return {'ok': False, 'refused': True, 'status': 'blocked',
                'error': 'refused: row %s has no spec under docs/rows, so its acceptance cannot be read' % row_id}
    acceptance = str(spec.get('acceptance') or '')
    command = _acceptance_command(acceptance)
    if not command:
        return {'ok': False, 'refused': True, 'status': 'blocked',
                'error': 'refused: row %s has an acceptance that names no runnable command: %s' % (row_id, acceptance[:160])}
    passed, measured = _run_acceptance_at_trunk(root, command)
    if not passed:
        refused = {'ok': False, 'refused': True, 'status': 'blocked', 'command': command}
        refused.update(measured)
        refused['error'] = 'refused: ' + measured.get('error', 'the acceptance command did not pass at the clean trunk')
        return refused
    measure_note = 'acceptance exit 0 at clean trunk %s: %s' % (measured.get('trunk'), command)
    c = sqlite3.connect(p)
    try:
        got = c.execute('select status from plan_rows where id = ?', (row_id,)).fetchone()
        if not got or got[0] != 'blocked':
            return {'ok': False, 'refused': True, 'status': (got[0] if got else None),
                    'error': 'refused: row %s is no longer blocked (%s)' % (row_id, got[0] if got else 'missing')}
        c.execute("update plan_rows set status='pending', owner=NULL, claimed=NULL, finished=NULL where id = ?", (row_id,))
        c.execute('create table if not exists manager_audit (at text, who text, verb text, repo text, row text, note text)')
        audit_note = ((note + ' | ') if note else '') + measure_note
        c.execute('insert into manager_audit values (datetime(\'now\'),?,?,?,?,?)', (who, 'unblock', root, row_id, audit_note))
        c.commit()
    finally:
        c.close()
    return {'ok': True, 'changed': True, 'status': 'pending', 'command': command,
            'measurement': measure_note, 'trunk': measured.get('trunk')}


def audit_path():
    return os.path.join(os.path.dirname(tokens_path()) or '.', 'manager-audit.log')


def audit(verb, repo, row, note, who):
    """Every write leaves a line next to the token registry, so 'who filed this' outlives one ledger database."""
    stamp = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    line = '%s\t%s\t%s\t%s\t%s\t%s\n' % (stamp, who, verb, repo, row,
                                         ' '.join(str(note or '').split())[:300])
    path = audit_path()
    try:
        os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
        with open(path, 'a', encoding='utf-8', newline='\n') as fh:
            fh.write(line)
    except OSError as e:
        print('audit: could not write %s - %s' % (path, e), flush=True)


MAX_AUDIT_ROWS = 200


def audit_entries(limit=MAX_AUDIT_ROWS):
    """The manager writes on record, newest first, straight from the audit log.

    Every write verb appends one line through audit() - the committed comments and filed rows included - so the audit
    view reads that same file rather than a second ledger that could drift from it. Repository paths are shown under
    the fleet name where the path is one this process knows.
    """
    try:
        with open(audit_path(), encoding='utf-8') as fh:
            lines = fh.read().splitlines()
    except OSError:
        return []
    names = {os.path.normcase(os.path.abspath(root)): name for name, root in ROOTS.items()}
    entries = []
    for line in lines[-limit:][::-1]:
        parts = line.split('\t')
        if len(parts) < 6:
            continue
        repo = parts[3]
        entries.append({
            'at': parts[0], 'who': parts[1], 'verb': parts[2],
            'repo': names.get(os.path.normcase(os.path.abspath(repo)), repo) if repo else '',
            'row': '' if parts[4] in ('None', '') else parts[4],
            'note': '\t'.join(parts[5:]),
        })
    return entries


def _slug(text):
    return re.sub(r'[^a-z0-9]+', '-', (text or '').lower()).strip('-')[:60].rstrip('-')


def _next_position(rows_dir):
    best = 0
    try:
        names = os.listdir(rows_dir)
    except OSError:
        return 10
    for name in names:
        if not name.endswith('.json'):
            continue
        try:
            with open(os.path.join(rows_dir, name), encoding='utf-8') as fh:
                value = int((json.load(fh) or {}).get('position') or 0)
            best = max(best, value)
        except (OSError, ValueError, TypeError):
            continue
    return best + 10


def _git(root, *args, timeout=30):
    return subprocess.run(['git', '-C', root] + list(args), capture_output=True, text=True, timeout=timeout)


_GIT_CALLER_ENV = (
    'GIT_AUTHOR_NAME', 'GIT_AUTHOR_EMAIL', 'GIT_AUTHOR_DATE',
    'GIT_COMMITTER_NAME', 'GIT_COMMITTER_EMAIL', 'GIT_COMMITTER_DATE',
    'GIT_CONFIG_PARAMETERS', 'GIT_CONFIG_COUNT',
    'GIT_CONFIG_GLOBAL', 'GIT_CONFIG_SYSTEM',
    'GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE',
)


def clear_git_fixture_env():
    """Drop the caller's git identity and injected config so the selftest fixture's own repo config decides.

    GIT_AUTHOR_*/GIT_COMMITTER_* and GIT_CONFIG_PARAMETERS/GIT_CONFIG_COUNT (GIT_CONFIG_KEY_*/
    GIT_CONFIG_VALUE_*) rank above the repository's user.* config, so a foreign harness could
    overwrite the fixture identity or abort its commit with commit.gpgsign=true.
    """
    for key in list(os.environ):
        if key in _GIT_CALLER_ENV or key.startswith('GIT_CONFIG_KEY_') or key.startswith('GIT_CONFIG_VALUE_'):
            os.environ.pop(key, None)


# --- unblock: the row's acceptance command, measured at the clean trunk --------------------------------------------
#
# The extractor mirrors plan-loop's Get-AcceptanceCommand (run-plan.ps1): the first runnable command an acceptance
# names, in either the house `powershell -NoProfile -File <script>.ps1 [flags]` shape or a bare runner with its
# arguments, stopping at the first word that is prose ("must exit 0"). Handing prose to a shell is how a branch whose
# suites were green was refused once already (2026-12-01).
ACCEPTANCE_TIMEOUT = 300
_ACCEPTANCE_SUBCOMMANDS = {'test', 'tests', 'run', 'exec', 'build', 'check', 'ci', 'bench', 'pytest', 'unittest',
                           'jest', 'mocha'}
_ACCEPTANCE_INTRODUCERS = {'is', 'are', 'run', 'runs', 'execute', 'executes', 'invoke', 'invokes', 'use', 'uses',
                           'then', 'via', 'with'}
_ACCEPTANCE_STARTS = set('.:;,([\"\'`')
_ACCEPTANCE_FLAG_STOP = {'must', 'and', 'or', 'then', 'with', 'writing', 'writes', 'exit', 'exits', 'so', 'that',
                         'which', 'it', 'is', 'are'}


def _row_in_ledger(root, row_id):
    """Whether the row id is present in the repository ledger, read-only; an unreadable ledger answers False."""
    p = ledger(root)
    if not os.path.exists(p):
        return False
    try:
        c = sqlite3.connect('file:%s?mode=ro' % p.replace('\\', '/'), uri=True)
        try:
            return c.execute('select 1 from plan_rows where id = ?', (row_id,)).fetchone() is not None
        finally:
            c.close()
    except sqlite3.Error:
        return False


def _row_known(root, row_id):
    """A row id is real when its spec exists under docs/rows or the ledger carries it."""
    return _row_spec(root, row_id) is not None or _row_in_ledger(root, row_id)


def _row_spec(root, row_id):
    """One row's spec: docs/rows/<id>.json, else a tasks entry in docs/PLAN.json. None when absent or unsafe."""
    if not row_id or any(ch in row_id for ch in '/\\') or '..' in row_id:
        return None
    path = os.path.join(root, 'docs', 'rows', row_id + '.json')
    try:
        with open(path, encoding='utf-8-sig') as fh:
            data = json.load(fh)
        if isinstance(data, dict):
            return data
    except (OSError, ValueError):
        pass
    plan = os.path.join(root, 'docs', 'PLAN.json')
    try:
        with open(plan, encoding='utf-8-sig') as fh:
            tasks = (json.load(fh) or {}).get('tasks') or []
        for entry in tasks:
            if isinstance(entry, dict) and entry.get('id') == row_id:
                return entry
    except (OSError, ValueError, AttributeError):
        pass
    return None


def _acceptance_command_position(text, start):
    i = start - 1
    while i >= 0 and text[i].isspace():
        i -= 1
    if i < 0:
        return True
    if text[i] in _ACCEPTANCE_STARTS:
        return True
    j = i
    while j >= 0 and text[j].isalpha():
        j -= 1
    return text[j + 1:i + 1].lower() in _ACCEPTANCE_INTRODUCERS


def _acceptance_runner_whole(text, after):
    return after >= len(text) or text[after].isspace()


def _acceptance_command_at(text, start):
    tokens = text[start:].split()
    if not tokens:
        return None
    keep = [tokens[0]]
    for raw in tokens[1:]:
        token = raw.strip('\"\'`,)];:.')
        is_command = (token.startswith('-') or any(ch in token for ch in '\\/=:')
                      or re.fullmatch(r'[^.]+\.[A-Za-z0-9]+', token) is not None
                      or token.lower() in _ACCEPTANCE_SUBCOMMANDS
                      or re.fullmatch(r'\d+', token) is not None)
        if not is_command:
            break
        keep.append(raw)
    return ' '.join(keep)


def _acceptance_command(acceptance):
    """The first runnable command an acceptance names, or None when it names none."""
    if not acceptance:
        return None
    best = None
    best_at = None
    m = re.search(r'(?i)\b(?:powershell|pwsh)(?:\.exe)?\s+-NoProfile\s+-File\s+(?:\"[^\"]+\.ps1\"|\'[^\']+\.ps1\'|\S+\.ps1)',
                  acceptance)
    if m and _acceptance_command_position(acceptance, m.start()) and _acceptance_runner_whole(acceptance, m.end()):
        keep = []
        pending_value = False
        for t in re.finditer(r'\s+(\S+)', acceptance[m.end():]):
            raw = t.group(1)
            bare = raw.rstrip('.,;:')
            if re.fullmatch(r'-{1,2}[A-Za-z][\w-]*', bare):
                keep.append(bare)
                pending_value = True
                continue
            if (pending_value and re.fullmatch(r'[A-Za-z0-9_./\\:=-]+', bare)
                    and bare.lower() not in _ACCEPTANCE_FLAG_STOP):
                keep.append(bare)
                pending_value = False
                continue
            break
        best = m.group(0) + ((' ' + ' '.join(keep)) if keep else '')
        best_at = m.start()
    for r in re.finditer(r'(?i)\b(?:cargo|dotnet|npm|pnpm|yarn|npx|node|python|py|uv|bun|pytest)\b', acceptance):
        if best_at is not None and r.start() >= best_at:
            continue
        if not _acceptance_command_position(acceptance, r.start()):
            continue
        if not _acceptance_runner_whole(acceptance, r.end()):
            continue
        candidate = _acceptance_command_at(acceptance, r.start())
        if candidate:
            best = candidate
            best_at = r.start()
    return best.strip().rstrip('.,;:`') if best else None


def _acceptance_failure_line(output, code):
    lines = [line.rstrip('\r') for line in (output or '').splitlines()]
    for line in lines:
        if re.search(r'\bFAIL\b|CHECK FAILED|^\s*gate:\s', line):
            return line.strip()
    nonempty = [line.strip() for line in lines if line.strip()]
    return nonempty[-1] if nonempty else 'exit %d with no failing line' % code


def _run_acceptance_at_trunk(root, command, timeout=ACCEPTANCE_TIMEOUT):
    """Run one acceptance command in a throwaway worktree at trunk HEAD. Returns (passed, measurement_or_refusal)."""
    probe = _git(root, 'rev-parse', 'HEAD', timeout=20)
    if probe.returncode != 0:
        detail = ((probe.stderr or probe.stdout) or '').strip().splitlines()
        return False, {'error': 'the trunk commit could not be read (%s)'
                                % (detail[-1][:160] if detail else 'no output')}
    sha = probe.stdout.strip()
    tmp = tempfile.mkdtemp(prefix='manager-trunk-')
    wt = os.path.join(tmp, 'trunk')
    try:
        added = _git(root, 'worktree', 'add', '--detach', wt, sha, timeout=60)
        if added.returncode != 0:
            detail = ((added.stderr or added.stdout) or '').strip().splitlines()
            return False, {'error': 'the clean trunk worktree at %s could not be created (%s)'
                                    % (sha[:12], detail[-1][:160] if detail else 'no output')}
        try:
            done = subprocess.run(command, cwd=wt, shell=True, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return False, {'error': 'the acceptance command timed out after %d s at the clean trunk %s'
                                    % (timeout, sha[:12])}
        except OSError as e:
            return False, {'error': 'the acceptance command could not be started: %s' % e}
        output = '\n'.join(part for part in (done.stdout or '', done.stderr or '') if part)
        if done.returncode != 0:
            line = _acceptance_failure_line(output, done.returncode)
            return False, {'exit': done.returncode, 'failing_line': line, 'trunk': sha[:12],
                           'error': 'the acceptance command is red at the clean trunk %s: exit %d - %s :: %s'
                                    % (sha[:12], done.returncode, command, line)}
        return True, {'exit': 0, 'trunk': sha[:12]}
    finally:
        removed = _git(root, 'worktree', 'remove', '--force', wt, timeout=60)
        if removed.returncode != 0 and os.path.exists(wt):
            shutil.rmtree(wt, ignore_errors=True)
        _git(root, 'worktree', 'prune', timeout=30)
        shutil.rmtree(tmp, ignore_errors=True)


def _git_common_dir(root):
    out = _git(root, 'rev-parse', '--git-common-dir', timeout=20)
    rel = (out.stdout or '').strip() if out.returncode == 0 else ''
    if not rel:
        return None
    return rel if os.path.isabs(rel) else os.path.normpath(os.path.join(root, rel))


def pid_alive(pid):
    """Whether a claim's process still exists. A claim file outlives its process; the pid does not."""
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return False
    if pid <= 0:
        return False
    if os.name == 'nt':
        import ctypes
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.OpenProcess(0x1000, False, pid)   # PROCESS_QUERY_LIMITED_INFORMATION
        if not handle:
            return False
        code = ctypes.c_ulong()
        answered = kernel32.GetExitCodeProcess(handle, ctypes.byref(code))
        kernel32.CloseHandle(handle)
        return bool(answered) and code.value == 259          # STILL_ACTIVE
    try:
        os.kill(pid, 0)
    except OSError:
        return False
    return True


def live_claim(root):
    """The row a worker is running in this repository right now, or None.

    A claim is <git-common-dir>/plan-claims/<row>.json holding {id, files, pid, started}, and it is live while its pid
    is. Measured 2026-12-13: iimage still carried a claim from 2026-12-09 whose process had been gone four days, so a
    guard that trusted the file's presence would have refused every steering message for the rest of the week - which
    is why the check is the pid, not the path.
    """
    common = _git_common_dir(root)
    if not common:
        return None
    where = os.path.join(common, 'plan-claims')
    try:
        names = sorted(os.listdir(where))
    except OSError:
        return None
    for name in names:
        if not name.endswith('.json'):
            continue
        try:
            with open(os.path.join(where, name), encoding='utf-8-sig') as fh:
                record = json.load(fh) or {}
        except (OSError, ValueError):
            continue
        if pid_alive(record.get('pid')):
            return str(record.get('id') or name[:-5])
    return None


def push_trunk(root):
    """Push the commit the surface just made, and say so either way.

    Measured 2026-12-13 by the 12:59 manager cycle: a comment was committed on this disk and never pushed, so the same
    steering text written from the desk and from the phone diverged - three comments sat on one disk and nowhere else. A
    write the surface reports as done has to reach the branch the fleet and the other doors read, or say why it did not;
    a silent local-only commit is the fallback that does not announce itself.
    """
    remote = _git(root, 'remote', timeout=20).stdout.split()
    if not remote:
        return {'pushed': False, 'push_note': 'no remote, so the commit lives on this disk only'}
    pushed = _git(root, 'push', remote[0], 'HEAD', timeout=120)
    if pushed.returncode == 0:
        return {'pushed': True}
    detail = ((pushed.stderr or pushed.stdout) or '').strip().splitlines()
    return {'pushed': False, 'push_note': 'push failed: %s' % (detail[-1][:200] if detail else 'no output')}


def commit_path(root, rel, message):
    """Commit exactly one path, so nothing else in the tree rides along with a write the surface made.

    The driver commits its own bookkeeping on the same trunk, so an index lock is expected rather than exceptional:
    retry the same pair (git add, git commit --only) 40 x 250 ms, and treat any other refusal as fatal so the caller
    can remove the file and say why. A file written but not committed is the bug this exists to prevent - measured
    2026-12-07: the loop reads docs/rows from the primary checkout and cuts a worktree from master, so an untracked
    spec is in the queue and absent from the tree the worker is told to read.
    """
    probe = _git(root, 'rev-parse', '--is-inside-work-tree', timeout=20)
    if probe.returncode != 0:
        return {'committed': False, 'commit_note': 'not a git work tree, so %s is written but not committed' % rel}
    branch = _git(root, 'rev-parse', '--abbrev-ref', 'HEAD', timeout=20).stdout.strip()
    if branch in ('', 'HEAD'):
        return {'committed': False, 'fatal': True,
                'error': '%s was not written: %s is on a detached HEAD, so a commit would have no branch to land on' % (rel, root)}
    last = ''
    for _ in range(40):
        added = _git(root, 'add', '--', rel)
        if added.returncode == 0:
            made = _git(root, 'commit', '--only', '-m', message, '--', rel, timeout=60)
            if made.returncode == 0:
                rev = _git(root, 'rev-parse', '--short', 'HEAD', timeout=20).stdout.strip()
                return dict({'committed': True, 'commit': rev}, **push_trunk(root))
            last = (made.stderr or made.stdout).strip()
        else:
            last = (added.stderr or added.stdout).strip()
        low = last.lower()
        if 'index.lock' in low or 'cannot lock' in low or 'unable to create' in low or 'another git process' in low:
            time.sleep(0.25)
            continue
        break
    return {'committed': False, 'fatal': True,
            'error': 'could not commit %s to %s (%s)' % (rel, branch, last[-300:])}


def commit_row(root, row_id, title):
    """Commit exactly the new spec, so the loop cannot claim a row its worktree (cut from the trunk) does not carry.

    The row's own name and title go into the message, so `git log` says which queue item arrived and from where; the
    mechanics and the retry reasoning are `commit_path`'s.
    """
    rel = 'docs/rows/%s.json' % row_id
    result = commit_path(root, rel, 'manager: file row %s from the web page\n\n%s' % (row_id, (title or '')[:200]))
    if result.get('fatal') and 'error' in result:
        result['error'] = result['error'].replace('was not written', 'was not filed')
    return result


def comment(root, body, who):
    """Steering as text: one markdown file under docs/reviews, committed, audited, and written once.

    The name comes from what was said - the row it is about (or `fleet`) and eight hex of the text's SHA-256 - so a
    repeat lands on the same path and writes nothing, which is what makes a retrying client safe. It is refused while a
    round is live in the repository, for the same reason a spec is: the driver cuts a worktree from the trunk and
    commits its own bookkeeping there, and a second writer's commit lands in the middle of that.
    """
    text = str(body.get('text') or body.get('note') or '').replace('\r\n', '\n').replace('\r', '\n').strip()
    if not text:
        return 400, {'ok': False, 'error': 'refused: a comment needs some text'}
    if len(text) > MAX_COMMENT:
        return 400, {'ok': False, 'error': 'refused: a comment is at most %d characters' % MAX_COMMENT}
    row = str(body.get('row') or '').strip()
    if row and not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,79}', row):
        return 400, {'ok': False, 'error': 'refused: a row id is lowercase letters, digits and dashes, at most 80 characters'}
    live = live_claim(root)
    if live:
        return 409, {'ok': False, 'live_row': live,
                     'error': ('refused: a round is live in this repository on %s, so steering waits until it ends '
                               'and can be sent again then' % live)}
    if row and not _row_known(root, row):
        return 400, {'ok': False, 'error': 'refused: row %s is not in this ledger or under docs/rows' % row}
    name = '%s-%s.md' % (row or 'fleet', hashlib.sha256(text.encode('utf-8')).hexdigest()[:8])
    rel = '/'.join(list(REVIEWS_DIR) + [name])
    path = os.path.join(root, *REVIEWS_DIR)
    if os.path.exists(os.path.join(path, name)):
        return 200, {'ok': True, 'changed': False, 'path': rel, 'note': 'already said exactly this'}
    try:
        os.makedirs(path, exist_ok=True)
    except OSError as e:
        return 400, {'ok': False, 'error': 'this repository has no %s and it cannot be made (%s)' % ('/'.join(REVIEWS_DIR), e)}
    stamp = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    lines = ['# Comment on %s' % ('the row `%s`' % row if row else 'the fleet'), '',
             '- when: %s' % stamp, '- who: %s' % who, '- verb: comment', '- row: %s' % (row or '(none)'), '', text, '']
    tmp = os.path.join(path, name + '.tmp')
    try:
        with open(tmp, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('\n'.join(lines))
        os.replace(tmp, os.path.join(path, name))
    except OSError as e:
        return 400, {'ok': False, 'error': 'the comment was not written: %s' % e}
    result = commit_path(root, rel, 'manager: comment on %s from %s\n\n%s' % (row or 'the fleet', who, text[:200]))
    if result.get('fatal'):
        try:
            os.remove(os.path.join(path, name))
        except OSError:
            pass
        return 409, {'ok': False, 'error': result.get('error') or ('could not commit %s' % rel)}
    audit('comment', root, row, text, who)
    answer = {'ok': True, 'changed': True, 'path': rel, 'committed': bool(result.get('committed'))}
    if result.get('committed'):
        answer['commit'] = result['commit']
        # The caller is told whether the commit reached the branch the fleet reads, and why not when it did not: a
        # local-only commit reported as done is the silent fallback this surface exists to avoid.
        answer['pushed'] = bool(result.get('pushed'))
        if not answer['pushed']:
            answer['push_note'] = result.get('push_note')
    else:
        answer['commit_note'] = result.get('commit_note')
    return 200, answer


def add_row(root, body, who):
    """File one row spec from text. Returns (http status, payload)."""
    rows_dir = os.path.join(root, 'docs', 'rows')
    if not os.path.isdir(rows_dir):
        return 400, {'ok': False, 'error': 'this repository keeps no docs/rows directory, so a row has nowhere to live'}
    live = live_claim(root)
    if live:
        return 409, {'ok': False, 'live_row': live,
                     'error': ('refused: a round is live in this repository on %s, so a new row waits until it ends '
                               'and can be filed again then' % live)}
    raw_title = ' '.join(str(body.get('title') or '').split())
    note = str(body.get('note') or body.get('text') or '').strip()
    acceptance = ' '.join(str(body.get('acceptance') or '').split())
    if len(note) > MAX_NOTE:
        return 400, {'ok': False, 'error': 'refused: a row note is at most %d characters' % MAX_NOTE}
    if len(acceptance) > MAX_ACCEPTANCE:
        return 400, {'ok': False, 'error': 'refused: a row acceptance is at most %d characters' % MAX_ACCEPTANCE}
    if raw_title:
        if len(raw_title) > MAX_TITLE:
            return 400, {'ok': False, 'error': 'a row needs a title of 1-%d characters' % MAX_TITLE}
        title = raw_title
    else:
        # One input is the normal case: the first non-empty line becomes the title, and the slug follows from it.
        first = next((line.strip() for line in note.splitlines() if line.strip()), '')
        title = ' '.join(first.split())[:MAX_TITLE].rstrip()
    if not title:
        return 400, {'ok': False, 'error': 'refused: a row needs some text - a title, or the work in your words'}
    if not acceptance:
        return 400, {'ok': False, 'error': 'refused: a row needs an acceptance - the command or observation that proves it is done'}
    # Measured 2026-12-23: the web page filed "New apk publicly visible on github" into iimage and the fleet tick claimed
    # it, because a non-empty acceptance was all this door checked. A prose acceptance leaves the driver nothing to
    # verify, so the filing door uses the same extractor as unblock and refuses an acceptance naming no runnable command.
    if not _acceptance_command(acceptance):
        return 400, {'ok': False, 'error': ('refused: a row acceptance names no runnable command - give a command a '
                                            'machine can run and check, like a python or powershell gate: %r' % acceptance[:160])}
    kind = str(body.get('kind') or 'none').strip().lower()
    if kind not in ROW_KINDS:
        return 400, {'ok': False, 'error': "refused: kind %r is not one of fix|feature|none" % kind}
    size = str(body.get('size') or 'medium').strip().lower()
    if size not in ROW_SIZES:
        return 400, {'ok': False, 'error': "refused: size %r is not one of small|medium|long" % size}
    raw_files = body.get('files') or []
    if isinstance(raw_files, str):
        raw_files = [part.strip() for part in raw_files.split(',')]
    if not isinstance(raw_files, list):
        return 400, {'ok': False, 'error': 'refused: files is a list of repository-relative paths'}
    if len(raw_files) > MAX_FILES:
        return 400, {'ok': False, 'error': 'refused: files names at most %d paths' % MAX_FILES}
    files = []
    for item in raw_files:
        path = str(item).strip().replace('\\', '/')
        if not path:
            continue
        if path.startswith('/') or re.match(r'^[A-Za-z]:', path) or '..' in path.split('/'):
            return 400, {'ok': False, 'error': 'refused: %r is not a repository-relative path' % path}
        files.append(path)
    budget = body.get('budget')
    if budget in (None, ''):
        budget = None
    else:
        try:
            budget = int(budget)
        except (TypeError, ValueError):
            return 400, {'ok': False, 'error': 'refused: budget is a number of minutes'}
        if not 1 <= budget <= 600:
            return 400, {'ok': False, 'error': 'refused: budget is 1-600 minutes'}
    raw_id = str(body.get('id') or '').strip()
    if raw_id:
        if not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,79}', raw_id):
            return 400, {'ok': False, 'error': 'refused: an id is lowercase letters, digits and dashes, at most 80 characters'}
        row_id = raw_id
    else:
        row_id = _slug(title) or ('work-' + time.strftime('%Y%m%d-%H%M%S'))
    payload = {'id': row_id, 'title': title, 'acceptance': acceptance, 'note': note,
               'files': files, 'kind': kind, 'size': size, 'budget': budget, 'origin': 'manager'}
    path = os.path.join(rows_dir, row_id + '.json')
    if not os.path.exists(path) and _row_in_ledger(root, row_id):
        return 409, {'ok': False, 'error': 'refused: row %s is already in this ledger; pick another id' % row_id}
    if os.path.exists(path):
        try:
            with open(path, encoding='utf-8') as fh:
                existing = json.load(fh)
        except (OSError, ValueError):
            return 409, {'ok': False, 'error': 'row %s exists and does not parse; nothing was written' % row_id}
        if all(existing.get(key) == value for key, value in payload.items()):
            return 200, {'ok': True, 'changed': False, 'row': row_id, 'path': 'docs/rows/%s.json' % row_id,
                         'note': 'already filed exactly like this'}
        return 409, {'ok': False, 'error': 'row %s already exists with different text; pick another title or id' % row_id}
    payload['position'] = _next_position(rows_dir)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(payload, fh, indent=4, ensure_ascii=False)
        fh.write('\n')
    os.replace(tmp, path)
    result = commit_row(root, row_id, title)
    if result.get('fatal'):
        try:
            os.remove(path)
        except OSError:
            pass
        return 409, {'ok': False, 'error': result['error']}
    audit('add', root, row_id, note, who)
    answer = {'ok': True, 'changed': True, 'row': row_id, 'path': 'docs/rows/%s.json' % row_id, 'pushed': result.get('pushed'),
              'push_note': result.get('push_note'),
              'committed': bool(result.get('committed'))}
    if result.get('committed'):
        answer['commit'] = result['commit']
    else:
        answer['commit_note'] = result.get('commit_note')
    return 200, answer


# --- merge approvals: the approval is keyed to the pull request head it reviewed (2027-01-02) -----------------------
#
# Source: HARNESS-NEWS-2027-01-01 shortlist 3, arXiv 2612.50241 "XTwin": duplicate irreversible side effects and TOCTOU
# target drift across timeouts, crashes and human approvals are fixed by keying a side effect to an approval identity
# so a drifted target cannot execute. The manager may merge a held pull request, but that authorisation was keyed to
# row state alone and nothing tied it to the head SHA the manager actually reviewed. The memo signature already names
# held PRs as repo#number@head (memo_signature above), so the identity form is established; a recorded approval at that
# identity and a check against the current head close the gap.

MERGE_APPROVALS_REL = 'docs/reviews/merge-approvals.json'


def approval_identity(repo, number, head):
    """The identity a merge approval is keyed to: '<repo>#<number>@<head>'."""
    return '%s#%s@%s' % (str(repo or '').strip(),
                         str(number if number is not None else '').strip(),
                         str(head or '').strip())


def load_merge_approvals(root):
    """Every recorded merge approval in a repository; a missing or malformed file is an empty list."""
    path = os.path.join(root, *MERGE_APPROVALS_REL.split('/'))
    try:
        with open(path, encoding='utf-8') as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return []
    items = data.get('approvals') if isinstance(data, dict) else data
    if not isinstance(items, list):
        return []
    return [item for item in items if isinstance(item, dict)]


def _approval_number(value):
    return str(value if value is not None else '').strip()


def _approval_matches(record, repo, number, head):
    return (str(record.get('repo') or '') == str(repo or '').strip()
            and _approval_number(record.get('number')) == _approval_number(number)
            and str(record.get('head') or '') == str(head or '').strip())


def record_merge_approval(root, repo, number, head, who, note=''):
    """Record one merge approval at approval_identity(repo, number, head); idempotent on a repeat.

    Writes docs/reviews/merge-approvals.json, commits exactly that path and pushes when a remote exists. A repeat of
    the same repo+number+head returns changed False and writes nothing, so a retrying caller is safe.
    """
    repo = str(repo or '').strip()
    number = _approval_number(number)
    head = str(head or '').strip()
    if not repo or not number or not head:
        return {'ok': False, 'error': 'refused: a merge approval needs a repo, a pull request number and a head SHA'}
    identity = approval_identity(repo, number, head)
    records = load_merge_approvals(root)
    if any(_approval_matches(r, repo, number, head) for r in records):
        return {'ok': True, 'changed': False, 'identity': identity, 'path': MERGE_APPROVALS_REL,
                'note': 'already approved at %s' % identity}
    stamp = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    records.append({'identity': identity, 'repo': repo, 'number': number, 'head': head,
                    'who': str(who or ''), 'note': str(note or ''), 'at': stamp})
    path = os.path.join(root, *MERGE_APPROVALS_REL.split('/'))
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
    except OSError as e:
        return {'ok': False, 'error': 'this repository has no docs/reviews and it cannot be made (%s)' % e}
    tmp = path + '.tmp'
    try:
        with open(tmp, 'w', encoding='utf-8', newline='\n') as fh:
            json.dump({'approvals': records}, fh, indent=2, ensure_ascii=False)
            fh.write('\n')
        os.replace(tmp, path)
    except OSError as e:
        return {'ok': False, 'error': 'the approval was not written: %s' % e}
    result = commit_path(root, MERGE_APPROVALS_REL,
                         'manager: approve merge of %s by %s' % (identity, who or 'unknown'))
    if result.get('fatal'):
        try:
            os.remove(path)
        except OSError:
            pass
        return {'ok': False, 'error': result.get('error') or ('could not commit %s' % MERGE_APPROVALS_REL)}
    answer = {'ok': True, 'changed': True, 'identity': identity, 'path': MERGE_APPROVALS_REL,
              'committed': bool(result.get('committed'))}
    if result.get('committed'):
        answer['commit'] = result['commit']
        answer['pushed'] = bool(result.get('pushed'))
        if not answer['pushed']:
            answer['push_note'] = result.get('push_note')
    else:
        answer['commit_note'] = result.get('commit_note')
    return answer


def approval_check(root, repo, number, current_head):
    """Whether a held pull request at current_head may be merged: only an exact repo+number+head approval allows it.

    Returns {allowed, identity, reason}. A drifted head is refused with both the approved identity and the current one
    named; an unapproved target is refused with its own identity named; another repository's or another number's
    approval never matches.
    """
    identity = approval_identity(repo, number, current_head)
    records = load_merge_approvals(root)
    exact = [r for r in records if _approval_matches(r, repo, number, current_head)]
    if exact:
        who = exact[-1].get('who') or 'unknown'
        return {'allowed': True, 'identity': identity, 'reason': 'approved at %s by %s' % (identity, who)}
    same_target = [r for r in records
                   if str(r.get('repo') or '') == str(repo or '').strip()
                   and _approval_number(r.get('number')) == _approval_number(number)]
    if same_target:
        last = same_target[-1]
        approved = approval_identity(last.get('repo'), last.get('number'), last.get('head'))
        return {'allowed': False, 'identity': identity,
                'reason': 'refused: merge approval is for %s, but the current target is %s (the head drifted)'
                          % (approved, identity)}
    return {'allowed': False, 'identity': identity,
            'reason': 'refused: no merge approval recorded for %s' % identity}


def _merge_repo_root(name):
    """Resolve a CLI repository argument the way --say does, falling back to cwd for an offline fixture call."""
    root = ROOTS.get(name) or (name if os.path.isdir(name) else None)
    return root or os.getcwd()


def selftest_approval():
    """Offline fixture: same target allowed, drifted head refused naming both identities, no cross-matches."""
    clear_git_fixture_env()
    d = tempfile.mkdtemp(prefix='merge-approval-selftest-')
    try:
        subprocess.run(['git', 'init', '-q', d], capture_output=True, text=True)
        subprocess.run(['git', '-C', d, 'config', 'user.email', 'selftest@example.invalid'], capture_output=True, text=True)
        subprocess.run(['git', '-C', d, 'config', 'user.name', 'selftest'], capture_output=True, text=True)
        subprocess.run(['git', '-C', d, 'config', 'commit.gpgsign', 'false'], capture_output=True, text=True)
        with open(os.path.join(d, 'README.md'), 'w', encoding='utf-8') as fh:
            fh.write('fixture\n')
        subprocess.run(['git', '-C', d, 'add', 'README.md'], capture_output=True, text=True)
        subprocess.run(['git', '-C', d, 'commit', '-q', '-m', 'fixture'], capture_output=True, text=True)
        ok = True
        ident = approval_identity('kevinelong/harness-lab', 12, 'aaa111')
        print('fixture approval-identity: %s' % ident)
        ok = ok and ident == 'kevinelong/harness-lab#12@aaa111'
        rec = record_merge_approval(d, 'kevinelong/harness-lab', 12, 'aaa111', who='manager', note='selftest')
        again = record_merge_approval(d, 'kevinelong/harness-lab', 12, 'aaa111', who='manager', note='selftest')
        ok = ok and rec.get('ok') is True and rec.get('changed') is True and again.get('changed') is False
        same = approval_check(d, 'kevinelong/harness-lab', 12, 'aaa111')
        print('fixture approval-same-target-allowed: %s' % same.get('reason'))
        ok = ok and same.get('allowed') is True and same.get('identity') == ident
        drift = approval_check(d, 'kevinelong/harness-lab', 12, 'bbb222')
        print('fixture approval-drift-refusal: %s' % drift.get('reason'))
        reason = drift.get('reason') or ''
        ok = ok and drift.get('allowed') is False \
            and 'kevinelong/harness-lab#12@aaa111' in reason \
            and 'kevinelong/harness-lab#12@bbb222' in reason
        other_repo = approval_check(d, 'kevinelong/other', 12, 'aaa111')
        other_num = approval_check(d, 'kevinelong/harness-lab', 13, 'aaa111')
        ok = ok and other_repo.get('allowed') is False and other_num.get('allowed') is False
        unapproved = approval_check(d, 'kevinelong/harness-lab', 14, 'aaa111')
        ok = ok and unapproved.get('allowed') is False \
            and 'kevinelong/harness-lab#14@aaa111' in (unapproved.get('reason') or '')
        return 0 if ok else 1
    finally:
        shutil.rmtree(d, ignore_errors=True)


# --- project control: read model, attention state, messages and questions (2026-12-19) -----------------------------
#
# Phase 0 and Phase 1 of docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md. This is an extension of the same manager
# surface, not a second daemon: same bearer-token auth, same repository registry, same audit. The read model is
# deliberately deterministic - an attention state is derived from facts and carries every fact that produced it.
# Writes here are only the Phase 0 contract tables (messages, question answers); the Phase 1 page is read-only.

HERE = os.path.dirname(os.path.abspath(__file__))
CONTROL_UI_PATH = os.path.join(HERE, 'control_ui.html')
# Phase 3 of docs/PROJECT-CONTROL-UX-PLAN-2026-12-19.md: the installable offline shell. The manifest, icon and
# service worker are static shell metadata served without a token (like /app itself): they hold no project data,
# and the service worker caches only /app* so every /api call stays live and authenticated.
CONTROL_MANIFEST = {
    'name': 'Fleet Control',
    'short_name': 'Fleet',
    'start_url': '/app',
    'scope': '/app',
    'display': 'standalone',
    'background_color': '#0e1116',
    'theme_color': '#0e1116',
    'icons': [{'src': '/app/icon.svg', 'sizes': 'any', 'type': 'image/svg+xml', 'purpose': 'any'}],
}
CONTROL_ICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<rect width="64" height="64" rx="12" fill="#0e1116"/>'
    '<rect x="10" y="12" width="44" height="10" rx="3" fill="#3b82f6"/>'
    '<rect x="10" y="28" width="20" height="10" rx="3" fill="#e7edf5"/>'
    '<rect x="34" y="28" width="20" height="10" rx="3" fill="#2E9E5B"/>'
    '<rect x="10" y="44" width="44" height="10" rx="3" fill="#6B7280"/>'
    '</svg>\n'
)
CONTROL_SW_JS = """const CACHE = 'fleet-control-shell-v1';
const SHELL = ['/app', '/app/', '/app/manifest.webmanifest', '/app/icon.svg'];
self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(CACHE).then((cache) => cache.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (event) => {
  event.waitUntil(caches.keys()
    .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin || !url.pathname.startsWith('/app')) return;
  event.respondWith(
    fetch(req)
      .then((res) => {
        if (res && res.ok) { const copy = res.clone(); caches.open(CACHE).then((cache) => cache.put(req, copy)); }
        return res;
      })
      .catch(() => caches.match(req).then((hit) => hit || caches.match('/app')))
  );
});
"""
ARTIFACT_PREFIXES = ('docs/rows/', 'docs/reviews/', 'docs/evidence/', 'docs/questions/', 'docs/STATE.md', 'README.md')
MAX_ARTIFACT = 2 * 1024 * 1024
HEARTBEAT_STALE_SECONDS = 180
ATTENTION_COLORS = {
    'urgent': '#D64545', 'steer': '#D99A1A', 'review': '#3B82F6',
    'active': '#2E9E5B', 'idle': '#6B7280', 'error': '#C2410C',
}
ATTENTION_LABELS = {
    'urgent': 'Needs you', 'steer': 'Steer', 'review': 'Ready for review',
    'active': 'Working', 'idle': 'Idle', 'error': 'Stalled',
}


def state_db_path():
    return os.environ.get('MANAGER_STATE_DB') or os.path.join(HERE, 'logs', 'manager-state.db')


def _state_db():
    path = state_db_path()
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    c = sqlite3.connect(path, timeout=15)
    c.row_factory = sqlite3.Row
    c.execute('''create table if not exists project_messages (
        id integer primary key autoincrement,
        client_id text not null unique,
        repo text not null,
        text text not null,
        row_id text,
        who text,
        created text not null,
        receipt text not null default 'queued',
        receipt_note text,
        result_path text,
        result_commit text,
        acted_at text
    )''')
    c.execute('''create table if not exists question_answers (
        repo text not null,
        question_id text not null,
        question text,
        answer text not null,
        answered_by text,
        answered_at text not null,
        receipt text not null default 'queued',
        receipt_note text,
        result_path text,
        result_commit text,
        acted_at text,
        primary key (repo, question_id)
    )''')
    # Phase 2 added receipt/link columns to both tables; a Phase 1 database on disk is migrated in place rather than
    # recreated, so already-answered questions and queued messages keep their rows.
    for table, columns in (
        ('project_messages', (('receipt_note', 'text'),)),
        ('question_answers', (('receipt', "text not null default 'queued'"), ('receipt_note', 'text'),
                              ('result_path', 'text'), ('result_commit', 'text'), ('acted_at', 'text'))),
    ):
        have = {row[1] for row in c.execute('pragma table_info(%s)' % table)}
        for name, decl in columns:
            if name not in have:
                c.execute('alter table %s add column %s %s' % (table, name, decl))
    c.commit()
    return c


def _now_iso():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def _read_json(path):
    try:
        with open(path, encoding='utf-8-sig') as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def project_version(root):
    cargo = os.path.join(root, 'Cargo.toml')
    try:
        with open(cargo, encoding='utf-8', errors='replace') as fh:
            text = fh.read()
        m = re.search(r'(?m)^version\s*=\s*"([^"]+)"', text)
        if m:
            return m.group(1)
    except OSError:
        pass
    version_py = os.path.join(root, 'version.py')
    try:
        with open(version_py, encoding='utf-8', errors='replace') as fh:
            text = fh.read()
        m = re.search(r'''(?m)^(?:VERSION|version|__version__)\s*=\s*['"]([^'"]+)['"]''', text)
        if m:
            return m.group(1)
    except OSError:
        pass
    return ''


def heartbeat_info(root):
    path = os.path.join(root, 'logs', 'plan-heartbeat.json')
    data = _read_json(path)
    if not isinstance(data, dict):
        return {'age_seconds': None, 'stale': False, 'task': None, 'pid': None}
    try:
        age = max(0, int(time.time() - os.path.getmtime(path)))
    except OSError:
        age = None
    return {
        'age_seconds': age,
        'stale': age is None or age > HEARTBEAT_STALE_SECONDS,
        'task': data.get('task'),
        'pid': data.get('pid'),
        'alive': pid_alive(data.get('pid')) if data.get('pid') else None,
    }


def row_details(root, status=None):
    p = ledger(root)
    if not os.path.exists(p):
        return []
    try:
        c = sqlite3.connect('file:%s?mode=ro' % p.replace('\\', '/'), uri=True)
        try:
            have = {r[1] for r in c.execute('pragma table_info(plan_rows)')}
            want = ('id', 'status', 'owner', 'finished', 'result_note', 'verified_commit')
            cols = [col for col in want if col in have]
            if 'id' not in cols or 'status' not in cols:
                return []
            q = 'select ' + ', '.join(cols) + ' from plan_rows'
            args = ()
            if status:
                q += ' where status = ?'
                args = (status,)
            q += ' order by id'
            return [dict(zip(cols, (r[i] for i in range(len(cols))))) for r in c.execute(q, args)]
        finally:
            c.close()
    except sqlite3.Error:
        return []


def classify_blocker(row_id, note):
    """Turn one blocked row's stored reason into a person-facing kind, action and link.

    Deterministic: a PR review block names the PR and the merge action; a red acceptance names the failing gate;
    a question names the answer action. Unknown reasons stay a review block so no blocker is dropped.
    """
    note = str(note or '').strip()
    low = note.lower()
    url = None
    m = re.search(r'https?://github\.com/\S+/pull/\d+', note)
    if m:
        url = m.group(0).rstrip('.,;:)')
    num = None
    mn = re.search(r'/pull/(\d+)', url or '')
    if mn:
        num = mn.group(1)
    elif re.search(r'\bpr\s*#?\d+', low):
        mp = re.search(r'\bpr\s*#?(\d+)', low)
        if mp:
            num = mp.group(1)
    if 'pull request' in low or re.search(r'\bpr\s*#?\d+', low):
        action = ('Merge PR #%s' % num) if num else 'Merge the pull request'
        return {'id': row_id, 'title': '', 'kind': 'merge', 'label': 'Needs merge',
                'action': action, 'url': url, 'reason': note or 'a pull request awaits a merge'}
    if any(word in low for word in ('question', 'answer', 'steer', 'input')):
        return {'id': row_id, 'title': '', 'kind': 'answer', 'label': 'Needs answer',
                'action': 'Answer the question', 'url': url, 'reason': note or 'a question awaits an answer'}
    if any(word in low for word in ('acceptance fails', 'gate', 'failed', 'red ')):
        return {'id': row_id, 'title': '', 'kind': 'gate', 'label': 'Gate failed',
                'action': 'Inspect the failing gate', 'url': url, 'reason': note}
    if any(word in low for word in ('scope', 'declaration', 'outside')):
        return {'id': row_id, 'title': '', 'kind': 'scope', 'label': 'Scope blocked',
                'action': 'Resolve the scope block', 'url': url, 'reason': note}
    return {'id': row_id, 'title': '', 'kind': 'review', 'label': 'Needs review',
            'action': 'Review %s' % row_id, 'url': url, 'reason': note or 'a row awaits review'}


def blocked_rows_detail(root):
    out = []
    for r in row_details(root, 'blocked'):
        spec = _read_json(os.path.join(root, 'docs', 'rows', r['id'] + '.json'))
        title = str(spec.get('title') or '') if isinstance(spec, dict) else ''
        item = classify_blocker(r['id'], r.get('result_note'))
        item['title'] = title or r['id']
        out.append(item)
    return out


def _declared_files(spec):
    """Normalised declared file paths from one row spec; a missing or malformed list is empty."""
    raw = spec.get('files') if isinstance(spec, dict) else None
    if isinstance(raw, str):
        raw = [raw]
    out = []
    if isinstance(raw, list):
        for item in raw:
            if not isinstance(item, str):
                continue
            norm = item.strip().replace('\\', '/').strip('/')
            if norm and norm not in out:
                out.append(norm)
    return out


def _row_queue_key(spec, row_id):
    """Queue order for shared-file edges: declared position first, then id; a row with no position follows."""
    pos = spec.get('position') if isinstance(spec, dict) else None
    if isinstance(pos, (int, float)) and not isinstance(pos, bool):
        return (0, pos, row_id)
    return (1, 0, row_id)


def blocking_edges(root, row_records=None):
    """Directed blocking edges between unfinished rows.

    Row B is blocked by row A when A is not done and either A is named in B's depends_on, or A and B declare a
    shared file and A sits earlier in the queue (declared position, then id) so B waits for A to release it.
    Returns {'rows': {id: {'blocked_by': [...], 'blocks': [...], 'via': {blocker: [reasons]}}},
             'edges': [{'row': B, 'blocked_by': A, 'via': [reasons]}]}; done rows carry empty lists.
    """
    records = row_records if row_records is not None else row_details(root)
    specs = {}
    status = {}
    for r in records:
        rid = r.get('id')
        if not rid:
            continue
        status[rid] = r.get('status')
        spec = _row_spec(root, rid)
        specs[rid] = spec if isinstance(spec, dict) else {}
    active = [rid for rid in status if status[rid] != 'done']
    active.sort(key=lambda rid: _row_queue_key(specs.get(rid), rid))
    rank = {rid: i for i, rid in enumerate(active)}
    outgoing = {}

    def add(blocker, blocked, reason):
        if blocker == blocked or blocker not in rank or blocked not in rank:
            return
        reasons = outgoing.setdefault((blocker, blocked), [])
        if reason not in reasons:
            reasons.append(reason)

    for blocked in active:
        deps = specs.get(blocked, {}).get('depends_on')
        if isinstance(deps, str):
            deps = [deps]
        if isinstance(deps, list):
            for blocker in deps:
                if isinstance(blocker, str) and blocker in rank:
                    add(blocker, blocked, 'depends_on')
    by_file = {}
    for rid in active:
        for f in _declared_files(specs.get(rid)):
            by_file.setdefault(f, []).append(rid)
    for f, holders in by_file.items():
        holders.sort(key=lambda rid: rank[rid])
        for i, blocker in enumerate(holders):
            for blocked in holders[i + 1:]:
                add(blocker, blocked, 'shared file ' + f)
    rows_out = {rid: {'blocked_by': [], 'blocks': [], 'via': {}} for rid in status}
    edges = []
    for (blocker, blocked), reasons in sorted(outgoing.items(),
                                             key=lambda kv: (rank[kv[0][1]], rank[kv[0][0]])):
        rows_out[blocked]['blocked_by'].append(blocker)
        rows_out[blocked]['via'][blocker] = reasons
        rows_out[blocker]['blocks'].append(blocked)
        edges.append({'row': blocked, 'blocked_by': blocker, 'via': reasons})
    return {'rows': rows_out, 'edges': edges}


def recent_results(root, limit=3):
    out = []
    for r in row_details(root, 'done'):
        if not r.get('finished'):
            continue
        title = ''
        spec = _read_json(os.path.join(root, 'docs', 'rows', r['id'] + '.json'))
        if isinstance(spec, dict):
            title = str(spec.get('title') or '')
        note = str(r.get('result_note') or '')
        if len(note) > 240:
            note = note[:237] + '...'
        out.append({'id': r['id'], 'title': title or r['id'], 'finished': r['finished'],
                    'commit': r.get('verified_commit'), 'note': note,
                    'path': 'docs/rows/%s.json' % r['id']})
    out.sort(key=lambda x: x.get('finished') or '', reverse=True)
    return out[:limit]


def project_questions(root):
    where = os.path.join(root, 'docs', 'questions')
    out = []
    try:
        names = sorted(os.listdir(where))
    except OSError:
        return out
    db = _state_db()
    try:
        for name in names:
            if not name.endswith('.json'):
                continue
            q = _read_json(os.path.join(where, name))
            if not isinstance(q, dict):
                continue
            qid = str(q.get('id') or name[:-5])
            answer = db.execute('select answer, answered_by, answered_at, receipt, result_path, result_commit '
                                'from question_answers where repo=? and question_id=?',
                                (root, qid)).fetchone()
            out.append({
                'id': qid,
                'title': str(q.get('title') or qid),
                'body': str(q.get('body') or ''),
                'urgency': 'urgent' if str(q.get('urgency') or 'steer').lower() == 'urgent' else 'steer',
                'options': q.get('options') if isinstance(q.get('options'), list) else [],
                'links': q.get('links') if isinstance(q.get('links'), list) else [],
                'created': q.get('created'),
                'answer': answer['answer'] if answer else None,
                'answered_by': answer['answered_by'] if answer else None,
                'answered_at': answer['answered_at'] if answer else None,
                'answer_receipt': answer['receipt'] if answer else None,
                'answer_path': answer['result_path'] if answer else None,
                'answer_commit': answer['result_commit'] if answer else None,
            })
    finally:
        db.close()
    return out


def attention_state(facts):
    """Deterministic attention state from facts; no model involved.

    Precedence: an urgent question or blocked row needs a person; a stale running worker is trouble in the same
    urgent family; a steer question is non-urgent; otherwise a fresh worker is active; otherwise idle.
    """
    blocked = int(facts.get('blocked') or 0)
    questions = facts.get('open_questions') or []
    urgent_q = [q for q in questions if q.get('urgency') == 'urgent']
    steer_q = [q for q in questions if q.get('urgency') == 'steer']
    running = bool(facts.get('running'))
    stale = bool(facts.get('heartbeat_stale'))
    if urgent_q:
        return {'state': 'urgent', 'label': ATTENTION_LABELS['urgent'], 'color': ATTENTION_COLORS['urgent'],
                'reason': 'Question: ' + str(urgent_q[0].get('title') or urgent_q[0].get('id')), 'rank': 0}
    if blocked:
        rows = facts.get('blocked_rows') or []
        primary = rows[0] if rows else None
        label = primary.get('label') if primary else ATTENTION_LABELS['urgent']
        if primary:
            reason = '%s: %s' % (primary.get('action') or 'Needs you', primary.get('reason') or primary.get('id'))
        else:
            reason = '%d blocked row%s' % (blocked, '' if blocked == 1 else 's')
        out = {'state': 'urgent', 'label': label or ATTENTION_LABELS['urgent'],
               'color': ATTENTION_COLORS['urgent'], 'reason': reason, 'rank': 0}
        if primary:
            out['blocker'] = primary
        if rows:
            out['blocked_rows'] = rows
        return out
    if running and stale:
        return {'state': 'error', 'label': ATTENTION_LABELS['error'], 'color': ATTENTION_COLORS['error'],
                'reason': 'Heartbeat stale on %s' % (facts.get('current_row') or 'running row'), 'rank': 0}
    if steer_q:
        return {'state': 'steer', 'label': ATTENTION_LABELS['steer'], 'color': ATTENTION_COLORS['steer'],
                'reason': 'Steer: ' + str(steer_q[0].get('title') or steer_q[0].get('id')), 'rank': 1}
    review_count = int(facts.get('review_count') or 0)
    if review_count:
        return {'state': 'review', 'label': ATTENTION_LABELS['review'], 'color': ATTENTION_COLORS['review'],
                'reason': '%d result%s ready for review' % (review_count, '' if review_count == 1 else 's'), 'rank': 2}
    if running:
        return {'state': 'active', 'label': ATTENTION_LABELS['active'], 'color': ATTENTION_COLORS['active'],
                'reason': 'Working: %s' % (facts.get('current_row') or 'a row'), 'rank': 3}
    return {'state': 'idle', 'label': ATTENTION_LABELS['idle'], 'color': ATTENTION_COLORS['idle'],
            'reason': 'No pending rows', 'rank': 4}


def project_snapshot(name, root):
    c = counts(root) or {}
    rs = row_details(root)
    running = [r for r in rs if r.get('status') == 'running']
    claim = live_claim(root)
    current = None
    if running:
        current = running[0]
    elif claim:
        current = next((r for r in rs if r.get('id') == claim), {'id': claim, 'owner': None})
    hb = heartbeat_info(root)
    qs = project_questions(root)
    open_q = [q for q in qs if not q.get('answer')]
    blocked_rows = blocked_rows_detail(root)
    facts = {
        'blocked': c.get('blocked', 0),
        'blocked_rows': blocked_rows,
        'open_questions': open_q,
        'running': bool(current),
        'current_row': (current or {}).get('id'),
        'heartbeat_stale': bool(current and hb.get('stale')),
        'review_count': 0,
    }
    state = attention_state(facts)
    return {
        'repo': name,
        'version': project_version(root),
        'rows': {'done': c.get('done', 0), 'pending': c.get('pending', 0),
                 'blocked': c.get('blocked', 0), 'running': c.get('running', 0)},
        'current': ({'row': current.get('id'), 'owner': current.get('owner')} if current else None),
        'heartbeat': hb,
        'state': state,
        'blocked_detail': blocked_rows,
        'blocking_edges': blocking_edges(root, rs),
        'questions': {'open': len(open_q), 'urgent': sum(1 for q in open_q if q['urgency'] == 'urgent'),
                      'steer': sum(1 for q in open_q if q['urgency'] == 'steer')},
        'results': recent_results(root),
        'updated': _now_iso(),
    }


def model_state_tile():
    """Read model for Fleet Control's model-state tile (tools/model_state.py).

    Read-only: built from MODEL_STATE_FIXTURE when set (the recorded gate fixture), else from
    the live llama-server at MODEL_STATE_URL, with nvidia-smi and MODEL_STATE_MOE_LOG. Every
    field a source cannot supply comes back null with a named reason, never 0 (the show rule).
    """
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import model_state
    return model_state.collect(fixture=os.environ.get('MODEL_STATE_FIXTURE'),
                               url=os.environ.get('MODEL_STATE_URL'),
                               moe_log=os.environ.get('MODEL_STATE_MOE_LOG'))


def project_list():
    out = []
    for name, root in sorted(ROOTS.items()):
        if counts(root) is None:
            continue
        out.append(project_snapshot(name, root))
    return out


def manager_loop_info():
    path = os.path.join(os.path.dirname(HERE), 'logs', 'manager-loop.log')
    try:
        age = max(0, int(time.time() - os.path.getmtime(path)))
    except OSError:
        age = None
    return {'log_age_seconds': age, 'stale': age is None or age > 3600}


def project_room(name, root):
    snap = project_snapshot(name, root)
    snap['manager'] = manager_loop_info()
    qs = project_questions(root)
    db = _state_db()
    try:
        msgs = [dict(r) for r in db.execute(
            'select id, client_id, repo, text, row_id, who, created, receipt, receipt_note, result_path, result_commit, acted_at '
            'from project_messages where repo=? order by id desc limit 50', (name,))]
    finally:
        db.close()
    msgs.reverse()
    snap['questions_detail'] = qs
    snap['messages'] = msgs
    return snap


def _audit_control(verb, repo, row, note, who):
    audit(verb, repo, row, note, who)


def add_message(name, root, body, who):
    client_id = str(body.get('client_id') or '').strip()
    text = str(body.get('text') or '').replace('\r\n', '\n').replace('\r', '\n').strip()
    row_id = str(body.get('row') or '').strip() or None
    if not client_id or len(client_id) > 120:
        return 400, {'ok': False, 'error': 'client_id is required (1-120 characters)'}
    if not text:
        return 400, {'ok': False, 'error': 'the message needs some text'}
    if len(text) > MAX_COMMENT:
        return 400, {'ok': False, 'error': 'the message is at most %d characters' % MAX_COMMENT}
    db = _state_db()
    try:
        try:
            existing = db.execute('select * from project_messages where client_id=?', (client_id,)).fetchone()
        except sqlite3.Error:
            existing = None
        if existing is not None:
            if existing['repo'] != name or existing['text'] != text:
                return 409, {'ok': False, 'error': 'client_id was already used for a different message'}
            return 200, {'ok': True, 'changed': False, 'message': dict(existing)}
        cur = db.execute(
            'insert into project_messages (client_id, repo, text, row_id, who, created, receipt) values (?,?,?,?,?,?,?)',
            (client_id, name, text, row_id, who, _now_iso(), 'queued'))
        db.commit()
        msg = dict(db.execute('select * from project_messages where id=?', (cur.lastrowid,)).fetchone())
    finally:
        db.close()
    _audit_control('message', root, row_id, text, who)
    return 200, {'ok': True, 'changed': True, 'message': msg}


def answer_question(name, root, qid, body, who):
    answer = str(body.get('answer') or '').strip()
    if not answer:
        return 400, {'ok': False, 'error': 'an answer is required'}
    if len(answer) > MAX_COMMENT:
        return 400, {'ok': False, 'error': 'the answer is at most %d characters' % MAX_COMMENT}
    qs = {q['id']: q for q in project_questions(root)}
    if qid not in qs:
        return 404, {'ok': False, 'error': 'no question %s in this repository' % qid}
    db = _state_db()
    try:
        row = db.execute('select * from question_answers where repo=? and question_id=?', (root, qid)).fetchone()
        if row is not None:
            if row['answer'] == answer:
                return 200, {'ok': True, 'changed': False, 'answer': dict(row)}
            return 409, {'ok': False, 'error': 'question %s was already answered differently' % qid}
        db.execute('insert into question_answers (repo, question_id, question, answer, answered_by, answered_at) '
                   'values (?,?,?,?,?,?)', (root, qid, qs[qid].get('title'), answer, who, _now_iso()))
        db.commit()
        saved = dict(db.execute('select * from question_answers where repo=? and question_id=?', (root, qid)).fetchone())
    finally:
        db.close()
    _audit_control('answer', root, qid, answer, who)
    return 200, {'ok': True, 'changed': True, 'answer': saved}


def _last_commit_for(root, rel):
    out = _git(root, 'log', '-1', '--format=%h', '--', rel, timeout=20)
    return (out.stdout or '').strip() if out.returncode == 0 else ''


def drain_control(name, root):
    """Phase 2 write pass: queued room messages and unanswered question answers become audited manager comments.

    Called at the start of a manager-loop cycle (and by the selftest). Each queued project_messages row and each
    question_answers row whose receipt is still queued goes through the same comment() verb the /comment and --say
    doors use, so the write is one committed docs/reviews file with the same name/hash idempotency and audit line; the
    receipt then becomes acted with result_path/result_commit/acted_at. While a round is live in the repository nothing
    is written from the queue: the receipt stays queued and receipt_note names the live row, so the next cycle retries.
    A permanent refusal (for example a message naming a row not in the ledger) becomes receipt refused with the reason.
    Repeating the pass writes nothing - acted rows are no longer selected, and a comment that already exists is
    returned unchanged by comment().
    """
    db = _state_db()
    try:
        msgs = [dict(r) for r in db.execute(
            "select id, client_id, repo, text, row_id, who, receipt_note from project_messages "
            "where repo=? and receipt='queued' order by id", (name,))]
        answers = [dict(r) for r in db.execute(
            "select repo, question_id, question, answer, answered_by from question_answers "
            "where repo=? and receipt='queued' order by answered_at, question_id", (root,))]
    finally:
        db.close()
    if not msgs and not answers:
        return {'ok': True, 'acted': 0, 'refused': 0, 'queued': 0, 'items': []}
    live = live_claim(root)
    db = _state_db()
    try:
        if live:
            reason = 'a round is live on %s; the message waits until it ends' % live
            for m in msgs:
                db.execute('update project_messages set receipt_note=? where id=?', (reason, m['id']))
            for a in answers:
                db.execute('update question_answers set receipt_note=? where repo=? and question_id=?',
                           (reason, a['repo'], a['question_id']))
            db.commit()
            return {'ok': True, 'acted': 0, 'refused': 0, 'queued': len(msgs) + len(answers),
                    'live_row': live, 'reason': reason, 'items': []}

        acted = refused = 0
        items = []

        def note_acted(table, key_sql, key_args, rel, commit):
            stamp = _now_iso()
            db.execute("update %s set receipt='acted', result_path=?, result_commit=?, acted_at=?, receipt_note=NULL %s"
                       % (table, key_sql), (rel, commit or None, stamp) + tuple(key_args))
            db.commit()

        def note_refused(table, key_sql, key_args, error):
            db.execute("update %s set receipt='refused', receipt_note=? %s" % (table, key_sql),
                       (str(error)[:500],) + tuple(key_args))
            db.commit()

        def note_delayed(table, key_sql, key_args, reason):
            db.execute("update %s set receipt_note=? %s" % (table, key_sql), (str(reason)[:500],) + tuple(key_args))
            db.commit()

        for m in msgs:
            code, res = comment(root, {'text': m['text'], 'row': m['row_id']}, m['who'] or 'manager/control')
            where = 'where id=?'
            key = (m['id'],)
            if code == 200 and res.get('ok'):
                rel = res.get('path') or ''
                commit = res.get('commit') or (_last_commit_for(root, rel) if rel else '')
                note_acted('project_messages', where, key, rel, commit)
                acted += 1
                items.append({'kind': 'message', 'id': m['id'], 'receipt': 'acted', 'path': rel, 'commit': commit})
            elif code == 409:
                # A live round or a transient commit refusal delays the message rather than consuming it: the receipt
                # stays queued with the reason so the next cycle retries.
                reason = res.get('error') or ('a round is live on %s' % res.get('live_row'))
                note_delayed('project_messages', where, key, reason)
                items.append({'kind': 'message', 'id': m['id'], 'receipt': 'queued', 'reason': reason})
            else:
                error = str(res.get('error') or ('HTTP %d' % code))
                note_refused('project_messages', where, key, error)
                refused += 1
                items.append({'kind': 'message', 'id': m['id'], 'receipt': 'refused', 'error': error})

        for a in answers:
            qid = a['question_id']
            who = a.get('answered_by') or 'manager/control'
            answer_text = 'Answer: %s' % a['answer']
            head = 'Question %s: %s\n\n' % (qid, str(a.get('question') or qid))
            if len(head) + len(answer_text) > MAX_COMMENT:
                head = 'Question %s:\n\n' % qid
                if len(head) + len(answer_text) > MAX_COMMENT:
                    answer_text = answer_text[:max(0, MAX_COMMENT - len(head))]
            code, res = comment(root, {'text': head + answer_text}, who)
            where = 'where repo=? and question_id=?'
            key = (a['repo'], qid)
            if code == 200 and res.get('ok'):
                rel = res.get('path') or ''
                commit = res.get('commit') or (_last_commit_for(root, rel) if rel else '')
                note_acted('question_answers', where, key, rel, commit)
                acted += 1
                items.append({'kind': 'answer', 'id': qid, 'receipt': 'acted', 'path': rel, 'commit': commit})
            elif code == 409:
                reason = res.get('error') or ('a round is live on %s' % res.get('live_row'))
                note_delayed('question_answers', where, key, reason)
                items.append({'kind': 'answer', 'id': qid, 'receipt': 'queued', 'reason': reason})
            else:
                error = str(res.get('error') or ('HTTP %d' % code))
                note_refused('question_answers', where, key, error)
                refused += 1
                items.append({'kind': 'answer', 'id': qid, 'receipt': 'refused', 'error': error})
    finally:
        db.close()
    queued = sum(1 for i in items if i.get('receipt') == 'queued')
    return {'ok': True, 'acted': acted, 'refused': refused, 'queued': queued, 'items': items}


def resolve_artifact(root, rel):
    if not rel or '\\' in rel or rel.startswith('/') or ':' in rel or '..' in rel.split('/'):
        return None
    if not any(rel == p or rel.startswith(p) for p in ARTIFACT_PREFIXES):
        return None
    full = os.path.realpath(os.path.join(root, *rel.split('/')))
    base = os.path.realpath(root)
    if full != base and not full.startswith(base + os.sep):
        return None
    if not os.path.isfile(full) or os.path.getsize(full) > MAX_ARTIFACT:
        return None
    return full


PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>manager</title>
<style>
:root { color-scheme: light dark }
body { font: 16px/1.45 system-ui, sans-serif; max-width: 72rem; margin: 1rem auto; padding: 0 1rem }
h1 { font-size: 1.35rem } h2 { font-size: 1.1rem; margin-top: 1.5rem }
label { display: block; margin: .7rem 0 .2rem; font-weight: 600 }
input, textarea, select, button { font: inherit; box-sizing: border-box; padding: .45rem }
input, textarea, select { width: 100% }
textarea { line-height: 1.45; min-height: 3.3rem; resize: vertical; overflow-y: auto }
button { margin-top: .6rem; padding: .5rem 1rem }
details { border: 1px solid #8884; border-radius: 6px; padding: .3rem .7rem .7rem }
summary { cursor: pointer; font-weight: 600 }
.row { display: flex; gap: .8rem; flex-wrap: wrap } .row > div { flex: 1 1 12rem }
.bar { display: flex; align-items: center; gap: .8rem; margin-top: 1.5rem }
.bar h2 { margin: 0 } .bar button { margin: 0 }
.bar label { margin: 0; font-weight: 400 } input[type=checkbox] { width: auto }
.hint { margin: .35rem 0 0 } .hint button { margin: .2rem .3rem 0 0; padding: .2rem .55rem; font-size: .85rem }
table { width: 100%; border-collapse: collapse; margin-top: .5rem }
td, th { text-align: left; padding: .3rem; border-bottom: 1px solid #8884; vertical-align: top }
.msg { margin-top: .8rem; white-space: pre-wrap } small { opacity: .75 }
</style>
</head>
<body>
<h1>Manager</h1>
<details id="auth">
<summary>Device token</summary>
<p><small>Paste a token once; this tab keeps it and sends it on every call. Nothing is stored on the server.</small></p>
<label for="tok">Token</label>
<input id="tok" type="password" autocomplete="off" spellcheck="false">
<button id="save" type="button">Use token</button>
<button id="forget" type="button">Forget</button>
</details>
<p id="state"><small>No token yet.</small></p>

<div class="bar"><h2>New work</h2><button id="new" type="button">+ New</button></div>
<form id="add">
<label for="repo">Repository (which queue this joins)</label>
<select id="repo"></select>
<p id="hint" class="hint"></p>
<label for="text">What needs doing</label>
<textarea id="text" rows="3" placeholder="One thought, in your words. The first line becomes the row's title."></textarea>
<label for="acc">What proves it is done</label>
<textarea id="acc" rows="2" required placeholder="A command and what it prints, e.g. `python tools/check.py` exits 0 and prints 4/4."></textarea>
<div class="row">
<div><label for="kind">Kind</label><select id="kind"><option>fix</option><option>feature</option><option selected>none</option></select></div>
<div><label for="size">Size</label><select id="size"><option>small</option><option selected>medium</option><option>long</option></select></div>
<div><label for="files">Files it may touch</label><input id="files" placeholder="comma separated"></div>
</div>
<button type="submit">File row</button>
</form>

<div class="bar"><h2>Steer</h2></div>
<form id="say">
<label for="saytext">Say something to this queue</label>
<textarea id="saytext" rows="2" placeholder="A judgement the loop cannot make for itself. Written once under docs/reviews, committed, and audited under your device."></textarea>
<label for="sayrow">About a row (optional)</label>
<input id="sayrow" placeholder="row id">
<button type="submit">Send</button>
</form>
<div id="msg" class="msg"></div>

<div class="bar"><h2>Queue</h2><label class="inline"><input type="checkbox" id="done"> show done</label></div>
<table><thead><tr><th>row</th><th>status</th><th></th></tr></thead><tbody id="rows"></tbody></table>
<script>
const $ = (id) => document.getElementById(id);
let token = sessionStorage.getItem('manager-token') || '';
$('tok').value = token;
$('auth').open = !token;
function say(text) { $('msg').textContent = text; }
async function api(path, opts) {
  opts = opts || {};
  const headers = Object.assign({'Authorization': 'Bearer ' + token}, opts.headers || {});
  const res = await fetch(path, Object.assign({}, opts, {headers: headers}));
  let body = null;
  try { body = await res.json(); } catch (e) { body = {error: 'the answer was not JSON (HTTP ' + res.status + ')'}; }
  if (!res.ok) throw new Error(body.error || ('HTTP ' + res.status));
  return body;
}
$('save').onclick = () => {
  token = $('tok').value.trim();
  sessionStorage.setItem('manager-token', token);
  $('auth').open = !token;
  load();
};
function suggest() {
  const box = $('hint');
  if (!box) return;
  box.innerHTML = '';
  const text = ($('text').value + '\n' + $('acc').value).toLowerCase();
  const names = Array.from($('repo').options).map((o) => o.value);
  for (const name of names) {
    if (name === $('repo').value) continue;
    const pattern = new RegExp('(^|[^a-z0-9])' + name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '([^a-z0-9]|$)');
    if (!pattern.test(text)) continue;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.textContent = 'use ' + name;
    btn.onclick = () => {
      $('repo').value = name;
      localStorage.setItem('manager-repo', name);
      box.innerHTML = '';
      loadRows();
    };
    box.appendChild(btn);
  }
  if (box.children.length) box.prepend(document.createTextNode('Mentions: '));
}
$('new').onclick = () => {
  $('text').value = ''; $('acc').value = ''; $('files').value = '';
  say('new row for ' + ($('repo').value || 'a repository'));
  $('text').focus();
  $('text').scrollIntoView({block: 'center'});
};
$('forget').onclick = () => {
  token = ''; sessionStorage.removeItem('manager-token'); $('tok').value = '';
  $('auth').open = true;
  $('state').textContent = 'token forgotten'; $('rows').innerHTML = ''; $('repo').innerHTML = ''; say('');
};
async function load() {
  if (!token) { $('auth').open = true; $('state').textContent = 'paste a device token'; return; }
  try {
    const data = await api('/repos');
    const repos = data.repos || [];
    $('state').textContent = repos.length + ' repository(s) readable';
    const fromUrl = new URLSearchParams(location.search).get('repo') || '';
    const chosen = $('repo').value || fromUrl || localStorage.getItem('manager-repo') || '';
    $('repo').innerHTML = '';
    for (const r of repos) {
      const o = document.createElement('option');
      o.value = r.repo;
      const c = r.rows || {};
      o.textContent = r.repo + ' - ' + (c.pending || 0) + ' pending, ' + (c.blocked || 0) + ' blocked';
      $('repo').appendChild(o);
    }
    if (chosen) $('repo').value = chosen;
    $('repo').onchange = () => { localStorage.setItem('manager-repo', $('repo').value); loadRows(); suggest(); };
    $('done').onchange = loadRows;
    $('text').addEventListener('input', suggest);
    $('acc').addEventListener('input', suggest);
    suggest();
    await loadRows();
  } catch (e) { $('state').textContent = e.message; }
}
async function loadRows() {
  const repo = $('repo').value, body = $('rows');
  if (!repo) { body.innerHTML = ''; return; }
  try {
    const data = await api('/rows/' + encodeURIComponent(repo));
    body.innerHTML = '';
    for (const row of (data.rows || [])) {
      if (row.status === 'done' && !$('done').checked) continue;
      const tr = document.createElement('tr');
      const a = document.createElement('td'); a.textContent = row.id;
      const b = document.createElement('td'); b.textContent = row.status;
      const c = document.createElement('td');
      if (row.status === 'blocked') {
        const btn = document.createElement('button');
        btn.type = 'button'; btn.textContent = 'unblock';
        btn.onclick = async () => {
          try {
            const r = await api('/repos/' + encodeURIComponent(repo) + '/unblock', {
              method: 'POST', headers: {'Content-Type': 'application/json'},
              body: JSON.stringify({row: row.id, note: 'unblocked from the web page'})
            });
            say('row ' + row.id + ': ' + (r.changed ? 'now pending' : (r.note || 'already pending')));
            loadRows(); load();
          } catch (e) { say(e.message); }
        };
        c.appendChild(btn);
      }
      tr.appendChild(a); tr.appendChild(b); tr.appendChild(c);
      body.appendChild(tr);
    }
  } catch (e) { say(e.message); }
}
$('add').onsubmit = async (ev) => {
  ev.preventDefault();
  const repo = $('repo').value;
  if (!repo) { say('pick a repository first'); return; }
  try {
    const j = await api('/repos/' + encodeURIComponent(repo) + '/add', {
      method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({
        note: $('text').value, acceptance: $('acc').value,
        kind: $('kind').value, size: $('size').value, files: $('files').value
      })
    });
    say('filed ' + j.row + ' into ' + repo + (j.committed ? ' (committed ' + j.commit + ')' : ' (NOT committed: ' + (j.commit_note || '') + ')'));
    $('text').value = ''; $('acc').value = ''; $('files').value = '';
    $('text').focus();
    load(); loadRows();
  } catch (e) { say(e.message); }
};
$('say').onsubmit = async (ev) => {
  ev.preventDefault();
  const repo = $('repo').value;
  if (!repo) { say('pick a repository first'); return; }
  try {
    const j = await api('/repos/' + encodeURIComponent(repo) + '/comment', {
      method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({text: $('saytext').value, row: $('sayrow').value.trim() || undefined})
    });
    say((j.changed ? 'said, in ' : 'already said, in ') + j.path + (j.committed ? ' (committed ' + j.commit + ')' : ' (NOT committed: ' + (j.commit_note || '') + ')'));
    $('saytext').value = ''; $('sayrow').value = '';
  } catch (e) { say(e.message); }
};
if (token) load(); else $('state').textContent = 'paste a device token to read the queues and file work';
</script>
</body>
</html>
"""


def api_get(path, token, base):
    req = urllib.request.Request(base + path, headers={'Authorization': 'Bearer ' + token})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status, json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        return e.code, None


def make_handler(tokens):
    class H(BaseHTTPRequestHandler):
        server_version = 'manager/0.3'
        def log_message(self, fmt, *a):
            pass
        def _send(self, code, payload, headers=None):
            body = json.dumps(payload, indent=1).encode('utf-8')
            try:
                self.send_response(code)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.send_header('Content-Length', str(len(body)))
                for k, v in (headers or {}).items():
                    self.send_header(k, v)
                self.end_headers()
                self.wfile.write(body)
            except (ConnectionAbortedError, ConnectionResetError, BrokenPipeError, OSError):
                return
            if _REQUEST_LOG:
                ua = (self.headers.get('User-Agent') or '-')[:40]
                print(request_note(self.command, self.path, code, getattr(self, 'device', None), ua,
                                   time.strftime('%H:%M:%S')), flush=True)
        def _send_html(self, code, text):
            body = text.encode('utf-8')
            try:
                self.send_response(code)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(body)))
                self.send_header('Cache-Control', 'no-store')
                self.end_headers()
                self.wfile.write(body)
            except (ConnectionAbortedError, ConnectionResetError, BrokenPipeError, OSError):
                return
            if _REQUEST_LOG:
                ua = (self.headers.get('User-Agent') or '-')[:40]
                print(request_note(self.command, self.path, code, getattr(self, 'device', None), ua,
                                   time.strftime('%H:%M:%S')), flush=True)
        def _send_raw(self, code, body, ctype, headers=None):
            try:
                self.send_response(code)
                self.send_header('Content-Type', ctype)
                self.send_header('Content-Length', str(len(body)))
                self.send_header('Cache-Control', 'no-store')
                for k, v in (headers or {}).items():
                    self.send_header(k, v)
                self.end_headers()
                self.wfile.write(body)
            except (ConnectionAbortedError, ConnectionResetError, BrokenPipeError, OSError):
                return
            if _REQUEST_LOG:
                ua = (self.headers.get('User-Agent') or '-')[:40]
                print(request_note(self.command, self.path, code, getattr(self, 'device', None), ua,
                                   time.strftime('%H:%M:%S')), flush=True)
        def _stream_projects(self):
            self.send_response(200)
            self.send_header('Content-Type', 'text/event-stream; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Connection', 'close')
            self.end_headers()
            once = 'once=1' in self.path
            try:
                for i in range(1 if once else 1200):
                    payload = json.dumps({'projects': project_list(), 'updated': _now_iso()}, separators=(',', ':'))
                    self.wfile.write(('event: projects\ndata: ' + payload + '\n\n').encode('utf-8'))
                    self.wfile.flush()
                    if once:
                        break
                    time.sleep(5)
            except (BrokenPipeError, ConnectionResetError, OSError):
                pass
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
                self._send(429, {'error': 'too many requests for this device', 'per_minute': PER_DEVICE_PER_MINUTE},
                           headers={'Retry-After': str(tokens.retry_after(device))})
                return None
            return device
        def do_GET(self):
            path = self.path.split('?')[0]
            if path in ('/', '/index.html'):
                self._send_html(200, PAGE)
                return
            if path in ('/app', '/app/'):
                try:
                    with open(CONTROL_UI_PATH, encoding='utf-8') as fh:
                        self._send_html(200, fh.read())
                except OSError:
                    self._send(404, {'error': 'the control UI file is missing'})
                return
            if path == '/app/manifest.webmanifest':
                self._send_raw(200, json.dumps(CONTROL_MANIFEST, indent=1).encode('utf-8'),
                               'application/manifest+json; charset=utf-8')
                return
            if path == '/app/sw.js':
                # Service-Worker-Allowed widens the worker's scope from /app/ to /app so the page served at
                # /app (the manifest start_url) is controlled and the offline shell answers that navigation.
                self._send_raw(200, CONTROL_SW_JS.encode('utf-8'), 'text/javascript; charset=utf-8',
                               headers={'Service-Worker-Allowed': '/app'})
                return
            if path == '/app/icon.svg':
                self._send_raw(200, CONTROL_ICON_SVG.encode('utf-8'), 'image/svg+xml')
                return
            if path == '/favicon.ico':
                self.send_response(204)
                self.send_header('Content-Length', '0')
                self.end_headers()
                return
            if not self._auth():
                return
            parts = [p for p in self.path.split('?')[0].split('/') if p]
            qs = dict(x.split('=', 1) for x in self.path.split('?', 1)[1].split('&')) if '?' in self.path else {}
            if parts and parts[0] == 'api':
                if len(parts) >= 3 and parts[1] == 'v1' and parts[2] == 'projects':
                    if len(parts) == 3:
                        self._send(200, {'projects': project_list(), 'updated': _now_iso()})
                        return
                    root = ROOTS.get(parts[3]) if len(parts) >= 4 else None
                    if not root or not os.path.isdir(root):
                        self._send(404, {'error': 'unknown repo'})
                        return
                    if len(parts) == 4:
                        self._send(200, project_room(parts[3], root))
                        return
                    if len(parts) == 5 and parts[4] == 'artifacts':
                        rel = (urllib.parse.parse_qs(self.path.split('?', 1)[1]).get('path') or [''])[0] if '?' in self.path else ''
                        full = resolve_artifact(root, rel)
                        if not full:
                            self._send(404, {'error': 'no such artifact under the allowed docs paths'})
                            return
                        with open(full, 'rb') as fh:
                            body = fh.read()
                        ext = os.path.splitext(full)[1].lower()
                        ctype = {'.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
                                 '.webp': 'image/webp', '.svg': 'image/svg+xml',
                                 '.json': 'application/json; charset=utf-8'}.get(ext, 'text/plain; charset=utf-8')
                        self._send_raw(200, body, ctype)
                        return
                if len(parts) == 3 and parts[1] == 'v1' and parts[2] == 'audit':
                    self._send(200, {'entries': audit_entries(), 'updated': _now_iso()})
                    return
                if len(parts) == 3 and parts[1] == 'v1' and parts[2] == 'model-state':
                    self._send(200, model_state_tile())
                    return

                if len(parts) == 3 and parts[1] == 'v1' and parts[2] == 'stream':
                    self._stream_projects()
                    return
                self._send(404, {'error': 'not an api path'})
                return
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
            path = self.path.split('?')[0]
            if path in ('/pair', '/pair/'):
                source = self.client_address[0] if self.client_address else 'unknown'
                if not tokens.allow('pair:' + source, PAIR_PER_SOURCE_PER_MINUTE):
                    self._send(429, {'error': 'too many pairing attempts from this address',
                                     'per_minute': PAIR_PER_SOURCE_PER_MINUTE},
                               headers={'Retry-After': str(tokens.retry_after('pair:' + source))})
                    return
                n = int(self.headers.get('Content-Length') or 0)
                if n > MAX_BODY:
                    self._send(413, {'error': 'the body is larger than %d bytes' % MAX_BODY})
                    return
                body = {}
                if n:
                    try:
                        body = json.loads(self.rfile.read(n).decode('utf-8'))
                    except Exception:
                        body = {}
                if not isinstance(body, dict):
                    self._send(400, {'error': 'the body is a JSON object'})
                    return
                code, answer = consume_pair_code(body.get('code'))
                self._send(code, answer)
                return
            if not self._auth():
                return
            parts = [p for p in self.path.split('?')[0].split('/') if p]
            n = int(self.headers.get('Content-Length') or 0)
            if n > MAX_BODY:
                self._send(413, {'error': 'the body is larger than %d bytes' % MAX_BODY})
                return
            body = {}
            if n:
                try:
                    body = json.loads(self.rfile.read(n).decode('utf-8'))
                except Exception:
                    body = {}
            if not isinstance(body, dict):
                self._send(400, {'error': 'the body is a JSON object'})
                return
            if len(parts) == 3 and parts[0] == 'repos' and parts[2] == 'unblock':
                root = ROOTS.get(parts[1])
                if not root:
                    self._send(404, {'error': 'unknown repo'})
                    return
                answer = unblock(root, body.get('row') or '', body.get('note'),
                                 'manager/' + str(self.device))
                if answer.get('ok'):
                    code = 200
                elif str(answer.get('error') or '').startswith('no such row'):
                    code = 404
                elif answer.get('refused'):
                    code = 409
                else:
                    code = 400
                self._send(code, answer)
            elif len(parts) == 3 and parts[0] == 'repos' and parts[2] == 'add':
                root = ROOTS.get(parts[1])
                if not root:
                    self._send(404, {'error': 'unknown repo'})
                    return
                code, answer = add_row(root, body, 'manager/' + str(self.device))
                self._send(code, answer)
            elif len(parts) == 5 and parts[0] == 'api' and parts[1] == 'v1' and parts[2] == 'projects' and parts[4] == 'messages':
                root = ROOTS.get(parts[3])
                if not root:
                    self._send(404, {'error': 'unknown repo'})
                    return
                code, answer = add_message(parts[3], root, body, 'manager/' + str(self.device))
                self._send(code, answer)
            elif len(parts) == 7 and parts[0] == 'api' and parts[1] == 'v1' and parts[2] == 'projects' and parts[4] == 'questions' and parts[6] == 'answer':
                root = ROOTS.get(parts[3])
                if not root:
                    self._send(404, {'error': 'unknown repo'})
                    return
                qid = urllib.parse.unquote(parts[5])
                code, answer = answer_question(parts[3], root, qid, body, 'manager/' + str(self.device))
                self._send(code, answer)
            elif len(parts) == 3 and parts[0] == 'repos' and parts[2] == 'comment':
                root = ROOTS.get(parts[1])
                if not root:
                    self._send(404, {'error': 'unknown repo'})
                    return
                code, answer = comment(root, body, 'manager/' + str(self.device))
                self._send(code, answer)
            elif len(parts) == 4 and parts[0] == 'api' and parts[1] == 'v1' and parts[2] == 'token' and parts[3] == 'rotate':
                device = getattr(self, 'device', None)
                if not device or device == 'legacy':
                    self._send(409, {'ok': False, 'error': 'the shared MANAGER_TOKEN has no device record to rotate; '
                                                           'issue a device token with --issue'})
                    return
                fresh = rotate_device_token(device)
                if not fresh:
                    self._send(404, {'ok': False, 'error': 'no token record for %s' % device})
                    return
                new_value, record = fresh
                audit('rotate', 'manager', device, 'token rotated; the previous value is refused',
                      'manager/' + str(device))
                self._send(200, {'ok': True, 'device': device, 'token': new_value,
                                 'expires': record.get('expires')})
            else:
                self._send(404, {'error': 'not a verb this surface has'})
    return H


def selftest():
    global _REQUEST_LOG
    _REQUEST_LOG = False
    import tempfile
    clear_git_fixture_env()
    d = tempfile.mkdtemp(prefix='manager-selftest-')
    os.makedirs(os.path.join(d, 'logs'), exist_ok=True)
    os.makedirs(os.path.join(d, 'docs', 'rows'), exist_ok=True)
    subprocess.run(['git', 'init', '-q', d], capture_output=True, text=True)
    subprocess.run(['git', '-C', d, 'config', 'user.email', 'selftest@example.invalid'], capture_output=True, text=True)
    subprocess.run(['git', '-C', d, 'config', 'user.name', 'selftest'], capture_output=True, text=True)
    subprocess.run(['git', '-C', d, 'config', 'commit.gpgsign', 'false'], capture_output=True, text=True)
    with open(os.path.join(d, 'README.md'), 'w', encoding='utf-8') as fh:
        fh.write('fixture\n')
    os.makedirs(os.path.join(d, 'tools'), exist_ok=True)
    with open(os.path.join(d, 'tools', 'gate_green.py'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write("import sys\nprint('PASS: the gate is green')\nsys.exit(0)\n")
    with open(os.path.join(d, 'tools', 'gate_red.py'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write("import sys\nprint('FAIL: the red gate is still red')\nsys.exit(1)\n")
    fixture_rows = [
        ('a-blocked-row', 'blocked', 'acceptance fails on the branch: python tools/gate_green.py',
         'python tools/gate_green.py must exit 0', {}),
        ('a-pending-row', 'pending', None,
         'python tools/gate_green.py must exit 0', {}),
        ('a-red-row', 'blocked', 'acceptance fails on the branch: python tools/gate_red.py',
         'python tools/gate_red.py must exit 0', {}),
        ('a-scope-row', 'blocked', '2 file(s) outside the declaration: spec\\sdk\\export-test.mjs',
         'python tools/gate_green.py must exit 0', {}),
        ('a-cli-row', 'blocked', 'acceptance fails on the branch: python tools/gate_green.py',
         'python tools/gate_green.py must exit 0', {}),
        # blocking-edge fixture: e-done-row is finished so it blocks nothing; e-wait-row names e-base-row in
        # depends_on; e-share-one and e-share-two declare the same file and queue order makes e-share-one first.
        ('e-done-row', 'done', None,
         'python tools/gate_green.py must exit 0',
         {'files': ['tools/shared_only.py'], 'position': 5}),
        ('e-share-one', 'pending', None,
         'python tools/gate_green.py must exit 0',
         {'files': ['tools/shared_only.py'], 'position': 10}),
        ('e-share-two', 'pending', None,
         'python tools/gate_green.py must exit 0',
         {'files': ['tools/shared_only.py'], 'position': 20}),
        ('e-base-row', 'pending', None,
         'python tools/gate_green.py must exit 0',
         {'files': ['tools/base_only.py'], 'position': 30}),
        ('e-wait-row', 'pending', None,
         'python tools/gate_green.py must exit 0',
         {'files': ['tools/wait_only.py'], 'position': 40, 'depends_on': ['e-base-row']}),
    ]
    for rid, _, _, acceptance, extra in fixture_rows:
        payload = {'id': rid, 'title': 'Fixture ' + rid, 'acceptance': acceptance, 'note': 'fixture row',
                   'files': extra.get('files', ['tools/gate_green.py']), 'kind': 'fix', 'size': 'small',
                   'budget': 5, 'origin': 'selftest'}
        if 'position' in extra:
            payload['position'] = extra['position']
        if 'depends_on' in extra:
            payload['depends_on'] = extra['depends_on']
        with open(os.path.join(d, 'docs', 'rows', rid + '.json'), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(payload, fh, indent=4)
            fh.write('\n')
    os.makedirs(os.path.join(d, 'docs', 'questions'), exist_ok=True)
    with open(os.path.join(d, 'docs', 'questions', 'q1.json'), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump({'id': 'q1', 'title': 'Should the card show combo?', 'body': 'A question for the room.',
                   'urgency': 'urgent', 'options': ['yes', 'no'], 'links': ['docs/rows/a-pending-row.json']}, fh, indent=4)
        fh.write('\n')
    subprocess.run(['git', '-C', d, 'add', 'README.md', 'tools', 'docs'], capture_output=True, text=True)
    subprocess.run(['git', '-C', d, 'commit', '-qm', 'base'], capture_output=True, text=True)
    db = os.path.join(d, 'logs', 'plan-state.db')
    c = sqlite3.connect(db)
    c.execute('create table plan_rows (id text primary key, status text, owner text, claimed text, finished text, result_note text)')
    for rid, status, reason, _, _ in fixture_rows:
        c.execute('insert into plan_rows (id,status,result_note) values (?,?,?)', (rid, status, reason))
    c.commit()
    c.close()
    ROOTS['selftest-repo'] = d
    os.environ[TOKENS_ENV] = os.path.join(d, 'manager-tokens.json')
    os.environ[PAIR_CODES_ENV] = os.path.join(d, 'manager-pair-codes.json')
    os.environ['MANAGER_STATE_DB'] = os.path.join(d, 'manager-state.db')
    ok = True

    def check(name, cond, extra=''):
        nonlocal ok
        ok = ok and cond
        print(('PASS ' if cond else 'FAIL ') + name + ((' ' + extra) if extra else ''))

    phone, _ = issue_token('selftest-phone', label='selftest phone', days=7)
    ctrl, _ = issue_token('selftest-ctrl', label='selftest control ui', days=7)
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
            try:
                return e.code, json.loads(e.read().decode())
            except Exception:
                return e.code, None

    def post_anon(path, body):
        req = urllib.request.Request(base + path, data=json.dumps(body).encode(), method='POST',
                                     headers={'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            try:
                return e.code, json.loads(e.read().decode())
            except Exception:
                return e.code, None

    def fetch(path, token=None):
        req = urllib.request.Request(base + path)
        if token:
            req.add_header('Authorization', 'Bearer ' + token)
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, r.headers.get('Content-Type', ''), r.read().decode('utf-8')
        except urllib.error.HTTPError as e:
            return e.code, e.headers.get('Content-Type', ''), e.read().decode('utf-8')

    def call(path, token, method='GET', body=None):
        """Like get(), also returning the response headers so Retry-After can be checked."""
        req = urllib.request.Request(base + path, headers={'Authorization': 'Bearer ' + token}, method=method)
        if body is not None:
            req.data = json.dumps(body).encode()
            req.add_header('Content-Type', 'application/json')
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, dict(r.headers.items()), json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            try:
                payload = json.loads(e.read().decode())
            except Exception:
                payload = None
            return e.code, dict(e.headers.items()), payload

    def header(headers, name):
        for k, v in (headers or {}).items():
            if k.lower() == name.lower():
                return v
        return None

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

    # -- project control Phase 0/1: deterministic attention states, snapshot/room, messages and question answers,
    # artifact confinement, and the static control page.
    check('attention: fresh running worker is active',
          attention_state({'running': True, 'heartbeat_stale': False})['state'] == 'active')
    check('attention: stale running worker is trouble',
          attention_state({'running': True, 'heartbeat_stale': True})['state'] == 'error')
    check('attention: a blocked row is urgent',
          attention_state({'blocked': 1})['state'] == 'urgent')
    pr_blk = classify_blocker('0041-media-keys', 'review: pull request https://github.com/kevinelong/lumen/pull/17 awaits a merge')
    check('a merge blocker names the row, action and link',
          pr_blk.get('kind') == 'merge' and pr_blk.get('label') == 'Needs merge'
          and pr_blk.get('action') == 'Merge PR #17' and pr_blk.get('url', '').endswith('/pull/17'), repr(pr_blk))
    gate_blk = classify_blocker('a-row', 'acceptance fails on the branch: python tools/gate.py')
    check('a red acceptance blocker names the failing gate',
          gate_blk.get('kind') == 'gate' and gate_blk.get('label') == 'Gate failed'
          and 'failing gate' in gate_blk.get('action', ''), repr(gate_blk))
    att_merge = attention_state({'blocked': 1, 'blocked_rows': [pr_blk]})
    check('a blocked row carries its label, action and blocker detail',
          att_merge['state'] == 'urgent' and att_merge['label'] == 'Needs merge'
          and att_merge.get('blocker', {}).get('action') == 'Merge PR #17', repr(att_merge))
    check('attention: an urgent question beats a steer question',
          attention_state({'open_questions': [{'id': 'q1', 'urgency': 'steer'}, {'id': 'q2', 'urgency': 'urgent'}]})['state'] == 'urgent')
    check('attention: a steer question is non-urgent steering',
          attention_state({'open_questions': [{'id': 'q1', 'urgency': 'steer'}]})['state'] == 'steer')
    check('attention: an empty queue is idle', attention_state({'blocked': 0})['state'] == 'idle')
    s, _ = get('/api/v1/projects', 'not-a-token')
    check('the project API refuses an unauthenticated caller', s == 401, 'code=%d' % s)
    ms_fixture = os.path.join(d, 'model-state-fixture.json')
    with open(ms_fixture, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump({'health': {'status': 'ok'},
                   'props': {'total_slots': 1, 'default_generation_settings': {'n_ctx': 8192}},
                   'slots': [{'id': 0, 'is_processing': False, 'n_ctx': 8192,
                              'n_prompt_tokens': 0, 'n_decoded': 0}],
                   'metrics': None, 'nvidia_smi': None, 'moe_cache_log': [], 'requests': []}, fh)
    os.environ['MODEL_STATE_FIXTURE'] = ms_fixture
    s, _ = get('/api/v1/model-state', 'not-a-token')
    check('the model-state API refuses an unauthenticated caller', s == 401, 'code=%d' % s)
    s, tile = get('/api/v1/model-state', ctrl)
    os.environ.pop('MODEL_STATE_FIXTURE', None)
    check('the model-state tile is served with null plus a reason, never 0',
          s == 200 and isinstance(tile, dict) and tile.get('state') == 'idle'
          and tile.get('decode_tps') is None and tile.get('vram_used_mib') is None
          and tile.get('expert_cache_hit_pct') is None
          and isinstance(tile.get('reasons'), dict) and 'decode_tps' in tile['reasons']
          and 'vram_used_mib' in tile['reasons'] and 'expert_cache_hit_pct' in tile['reasons'],
          'code=%s tile=%r' % (s, tile))
    s, snaps = get('/api/v1/projects', ctrl)
    snap = next((x for x in (snaps or {}).get('projects', []) if x['repo'] == 'selftest-repo'), None)
    check('the snapshot lists the selftest project with counts, state and questions',
          s == 200 and snap is not None and snap['rows']['blocked'] >= 1 and snap['state']['state'] == 'urgent'
          and snap['questions']['open'] == 1 and 'results' in snap and 'heartbeat' in snap,
          'code=%s snap=%r' % (s, bool(snap)))
    check('the snapshot carries actionable blocked row detail',
          snap is not None and isinstance(snap.get('blocked_detail'), list) and len(snap['blocked_detail']) >= 1
          and snap['blocked_detail'][0].get('action') and snap['blocked_detail'][0].get('label'),
          'detail=%r' % (snap or {}).get('blocked_detail'))

    # -- blocking edges: per row, what blocks it (depends_on or a shared declared file) and what it blocks.
    be = blocking_edges(d)
    check('blocking edge: a depends_on row is blocked by the row it waits on and blocks nothing back',
          be['rows']['e-wait-row']['blocked_by'] == ['e-base-row']
          and be['rows']['e-wait-row']['blocks'] == []
          and be['rows']['e-base-row']['blocked_by'] == []
          and be['rows']['e-base-row']['blocks'] == ['e-wait-row']
          and be['rows']['e-wait-row']['via'].get('e-base-row') == ['depends_on'],
          'wait=%r base=%r' % (be['rows']['e-wait-row'], be['rows']['e-base-row']))
    check('blocking edge: two rows sharing a declared file are ordered by queue position',
          be['rows']['e-share-two']['blocked_by'] == ['e-share-one']
          and be['rows']['e-share-one']['blocks'] == ['e-share-two']
          and 'shared file tools/shared_only.py' in be['rows']['e-share-two']['via'].get('e-share-one', []),
          'two=%r one=%r' % (be['rows']['e-share-two'], be['rows']['e-share-one']))
    check('blocking edge: a finished row blocks nothing through a shared file',
          be['rows']['e-share-one']['blocked_by'] == []
          and be['rows']['e-done-row']['blocked_by'] == [] and be['rows']['e-done-row']['blocks'] == []
          and not any(e['blocked_by'] == 'e-done-row' for e in be['edges']),
          'done=%r one=%r' % (be['rows']['e-done-row'], be['rows']['e-share-one']))
    check('blocking edge: the snapshot carries blocking_edges with the depends_on edge',
          snap is not None and isinstance(snap.get('blocking_edges'), dict)
          and snap['blocking_edges'].get('rows', {}).get('e-wait-row', {}).get('blocked_by') == ['e-base-row']
          and any(e.get('row') == 'e-wait-row' and e.get('blocked_by') == 'e-base-row'
                  for e in snap['blocking_edges'].get('edges', [])),
          'edges=%r' % ((snap or {}).get('blocking_edges') or {}).get('edges'))
    s, room = get('/api/v1/projects/selftest-repo', ctrl)
    check('the room includes question details and the message timeline',
          s == 200 and (room or {}).get('questions_detail') and (room or {}).get('questions_detail')[0]['id'] == 'q1'
          and isinstance((room or {}).get('messages'), list), 'code=%s' % s)
    check('the room carries manager loop timing for queued acknowledgements',
          isinstance((room or {}).get('manager'), dict) and 'log_age_seconds' in room['manager'],
          'manager=%r' % (room or {}).get('manager'))
    check('the room payload carries the blocking edges too',
          isinstance((room or {}).get('blocking_edges'), dict)
          and room['blocking_edges'].get('rows', {}).get('e-share-two', {}).get('blocked_by') == ['e-share-one'],
          'room_edges=%r' % ((room or {}).get('blocking_edges') or {}).get('rows', {}).get('e-share-two'))
    s, ctype, html = fetch('/app')
    check('the static control page is served and names Fleet Control',
          s == 200 and 'text/html' in ctype and 'Fleet Control' in html, 'code=%s' % s)
    s, ctype, mbody = fetch('/app/manifest.webmanifest')
    try:
        manifest = json.loads(mbody)
    except ValueError:
        manifest = {}
    check('the PWA manifest is served without a token and names standalone display',
          s == 200 and 'manifest+json' in ctype and manifest.get('start_url') == '/app'
          and manifest.get('display') == 'standalone'
          and isinstance(manifest.get('icons'), list) and len(manifest['icons']) >= 1
          and manifest['icons'][0].get('src') == '/app/icon.svg',
          'code=%s type=%r' % (s, ctype))
    s, ctype, swbody = fetch('/app/sw.js')
    check('the service worker is served without a token and caches the app shell',
          s == 200 and 'javascript' in ctype and "addEventListener('install'" in swbody
          and 'addAll(' in swbody and "'/app'" in swbody
          and "addEventListener('fetch'" in swbody,
          'code=%s type=%r' % (s, ctype))
    req = urllib.request.Request(base + '/app/sw.js')
    with urllib.request.urlopen(req, timeout=10) as r:
        sw_allowed = r.headers.get('Service-Worker-Allowed', '')
    check('the service worker allows the /app scope the page is served under',
          sw_allowed == '/app', 'allowed=%r' % sw_allowed)
    s, ctype, icon = fetch('/app/icon.svg')
    check('the manifest icon is served without a token',
          s == 200 and 'image/svg+xml' in ctype and '<svg' in icon, 'code=%s type=%r' % (s, ctype))
    s, ctype, body = fetch('/api/v1/projects/selftest-repo/artifacts?path=docs/rows/a-blocked-row.json', ctrl)
    check('an allowed docs artifact is served to an authenticated caller',
          s == 200 and 'a-blocked-row' in body, 'code=%s' % s)
    s, _ = get('/api/v1/projects/selftest-repo/artifacts?path=../README.md', ctrl)
    check('a traversal artifact path is refused', s == 404, 'code=%d' % s)
    s, _ = get('/api/v1/projects/selftest-repo/artifacts?path=docs/rows/../../README.md', ctrl)
    check('a nested traversal artifact path is refused', s == 404, 'code=%d' % s)
    s, _ = get('/api/v1/projects/selftest-repo/artifacts?path=.git/config', ctrl)
    check('a non-allowlisted artifact path is refused', s == 404, 'code=%d' % s)
    s, ctype, sse = fetch('/api/v1/stream?once=1', ctrl)
    check('the project stream emits an authenticated SSE event',
          s == 200 and 'text/event-stream' in ctype and 'event: projects' in sse, 'code=%s type=%r' % (s, ctype))
    msg = {'client_id': 'selftest-msg-1', 'text': 'Please keep the card concise.'}
    s, first_m = get('/api/v1/projects/selftest-repo/messages', ctrl, 'POST', msg)
    first_m = first_m or {}
    check('a message is stored with a queued receipt',
          s == 200 and first_m.get('changed') is True and first_m.get('message', {}).get('receipt') == 'queued',
          'code=%s %r' % (s, first_m))
    s, again_m = get('/api/v1/projects/selftest-repo/messages', ctrl, 'POST', msg)
    check('a repeated message with the same client_id writes nothing',
          s == 200 and (again_m or {}).get('changed') is False
          and (again_m or {}).get('message', {}).get('id') == first_m.get('message', {}).get('id'),
          'code=%s %r' % (s, again_m))
    s, _ = get('/api/v1/projects/selftest-repo/messages', ctrl, 'POST',
               {'client_id': 'selftest-msg-1', 'text': 'a different text under the same id'})
    check('the same client_id with different text is refused', s == 409, 'code=%d' % s)
    s, ans = get('/api/v1/projects/selftest-repo/questions/q1/answer', ctrl, 'POST', {'answer': 'yes'})
    check('a question answer is stored once', s == 200 and (ans or {}).get('changed') is True,
          'code=%s %r' % (s, ans))
    s, ans2 = get('/api/v1/projects/selftest-repo/questions/q1/answer', ctrl, 'POST', {'answer': 'yes'})
    check('a repeated identical answer writes nothing', s == 200 and (ans2 or {}).get('changed') is False,
          'code=%s %r' % (s, ans2))
    s, _ = get('/api/v1/projects/selftest-repo/questions/q1/answer', ctrl, 'POST', {'answer': 'no'})
    check('a contradictory second answer is refused', s == 409, 'code=%d' % s)
    s, _ = get('/api/v1/projects/selftest-repo/questions/nope/answer', ctrl, 'POST', {'answer': 'yes'})
    check('an unknown question id is refused', s == 404, 'code=%d' % s)
    s, room2 = get('/api/v1/projects/selftest-repo', ctrl)
    q1 = next((q for q in (room2 or {}).get('questions_detail', []) if q['id'] == 'q1'), {})
    check('the room shows the answered question state', q1.get('answer') == 'yes', 'q1=%r' % q1)

    s, first = get('/repos/selftest-repo/unblock', phone, 'POST', {'row': 'a-blocked-row', 'note': 'selftest'})
    check('unblock flips a blocked row to pending when its acceptance is green at the clean trunk',
          s == 200 and first.get('changed') is True and 'exit 0' in (first.get('measurement') or ''),
          'code=%s %r' % (s, first))
    s, second = get('/repos/selftest-repo/unblock', phone, 'POST', {'row': 'a-blocked-row', 'note': 'selftest'})
    check('a repeated unblock writes nothing and is refused because the row is no longer blocked',
          s == 409 and (second or {}).get('ok') is False and 'not blocked' in ((second or {}).get('error') or ''),
          'code=%s %r' % (s, second))
    s, not_blocked = get('/repos/selftest-repo/unblock', phone, 'POST', {'row': 'a-pending-row', 'note': 'selftest'})
    check('an unblock of a row that is not blocked is refused',
          s == 409 and (not_blocked or {}).get('ok') is False and 'not blocked' in ((not_blocked or {}).get('error') or ''),
          'code=%s %r' % (s, not_blocked))
    s, red = get('/repos/selftest-repo/unblock', phone, 'POST', {'row': 'a-red-row', 'note': 'selftest red'})
    c = sqlite3.connect(db)
    red_status = c.execute("select status from plan_rows where id = 'a-red-row'").fetchone()[0]
    c.close()
    red_error = (red or {}).get('error') or ''
    check('an unblock is refused while the acceptance is still red at the clean trunk, answering the failing line and leaving the row blocked',
          s == 409 and (red or {}).get('ok') is False and 'FAIL: the red gate is still red' in red_error
          and 'gate_red.py' in red_error and red_status == 'blocked',
          'code=%s status=%s %r' % (s, red_status, red))
    s, scoped = get('/repos/selftest-repo/unblock', phone, 'POST', {'row': 'a-scope-row', 'note': 'selftest scope'})
    c = sqlite3.connect(db)
    scoped_status = c.execute("select status from plan_rows where id = 'a-scope-row'").fetchone()[0]
    c.close()
    scoped_error = (scoped or {}).get('error') or ''
    check('an unblock of a scope/declaration block is refused by name and leaves the row blocked',
          s == 409 and (scoped or {}).get('ok') is False and 'scope/declaration' in scoped_error
          and 'declaration' in scoped_error and scoped_status == 'blocked',
          'code=%s status=%s %r' % (s, scoped_status, scoped))
    c = sqlite3.connect(db)
    who, n = c.execute('select who, count(*) from manager_audit group by who').fetchone()
    c.close()
    check('the write is audited once, under the device that made it', n == 1 and who == 'manager/selftest-phone',
          'who=%r rows=%d' % (who, n))

    # The desk CLI door: the same unblock write is reachable as a command, a repeat is idempotent, and an unknown row
    # names itself and exits nonzero so a script can tell a refusal from a queued row.
    cli = [sys.executable, os.path.abspath(__file__)]
    proc = subprocess.run(cli + ['--unblock', d, '--row', 'a-cli-row', '--text', 'selftest cli'],
                          capture_output=True, text=True, timeout=120)
    try:
        first_cli = json.loads(proc.stdout)
    except ValueError:
        first_cli = {}
    check('the CLI unblock flips a blocked row whose acceptance is green at the clean trunk',
          proc.returncode == 0 and first_cli.get('ok') is True and first_cli.get('status') == 'pending'
          and first_cli.get('changed') is True,
          'code=%s out=%r err=%r' % (proc.returncode, proc.stdout, proc.stderr))
    proc_again = subprocess.run(cli + ['--unblock', d, '--row', 'a-cli-row', '--text', 'selftest cli'],
                                capture_output=True, text=True, timeout=120)
    try:
        again_cli = json.loads(proc_again.stdout)
    except ValueError:
        again_cli = {}
    check('a repeated CLI unblock prints changed false and leaves the row pending',
          proc_again.returncode == 0 and again_cli.get('changed') is False and again_cli.get('status') == 'pending',
          'code=%s out=%r' % (proc_again.returncode, proc_again.stdout))
    proc_unknown = subprocess.run(cli + ['--unblock', d, '--row', 'no-such-cli-row', '--text', 'why'],
                                  capture_output=True, text=True, timeout=120)
    try:
        unknown_cli = json.loads(proc_unknown.stdout)
    except ValueError:
        unknown_cli = {}
    check('an unknown row names itself and exits nonzero from the CLI',
          proc_unknown.returncode != 0 and unknown_cli.get('ok') is False
          and 'no-such-cli-row' in str(unknown_cli.get('error') or ''),
          'code=%s out=%r err=%r' % (proc_unknown.returncode, proc_unknown.stdout, proc_unknown.stderr))

    s, ctype, text = fetch('/')
    check('the page is served without a token', s == 200 and 'text/html' in ctype and 'New work' in text,
          'code=%s type=%r' % (s, ctype))
    good = {'title': 'The preview answers the size it was asked for',
            'note': 'Filed from the web page during the selftest.',
            'acceptance': 'python tools/manager.py --selftest exits 0 and prints the add cases PASS',
            'kind': 'fix', 'size': 'small', 'files': 'tools/manager.py'}
    s, filed = get('/repos/selftest-repo/add', phone, 'POST', good)
    filed = filed or {}
    check('a row is filed from text and committed', s == 200 and filed.get('changed') is True and filed.get('committed') is True,
          'code=%s %r' % (s, filed))
    row_id = filed.get('row') or ''
    filed_path = str(filed.get('path') or '')
    check('the filed row names only a path under docs/rows',
          filed_path == 'docs/rows/%s.json' % row_id and '..' not in filed_path.split('/')
          and not os.path.isabs(filed_path) and ':' not in filed_path,
          'path=%r' % filed_path)
    spec = os.path.join(d, 'docs', 'rows', row_id + '.json')
    stored = {}
    if os.path.exists(spec):
        with open(spec, encoding='utf-8') as fh:
            stored = json.load(fh)
    check('the spec holds the acceptance, the note and origin manager',
          stored.get('acceptance') == good['acceptance'] and stored.get('note') == good['note']
          and stored.get('origin') == 'manager' and stored.get('kind') == 'fix',
          'row=%r fields=%r' % (row_id, sorted(stored)))
    shown = subprocess.run(['git', '-C', d, 'show', '--name-only', '--format=', 'HEAD'],
                           capture_output=True, text=True).stdout
    check('the commit carries only the new spec', bool(row_id) and ('docs/rows/%s.json' % row_id) in shown,
          'shown=%r' % shown.strip()[:120])
    s, again = get('/repos/selftest-repo/add', phone, 'POST', good)
    check('filing the same text again writes nothing', s == 200 and (again or {}).get('changed') is False)
    add_audit = []
    add_audit_path = os.path.join(d, 'manager-audit.log')
    if os.path.exists(add_audit_path):
        with open(add_audit_path, encoding='utf-8') as fh:
            add_audit = [line for line in fh.read().splitlines()
                         if '\tadd\t' in line and ('\t%s\t' % row_id) in line]
    check('the queued row is audited once, under the device that made it',
          len(add_audit) == 1 and 'manager/selftest-phone' in add_audit[0], 'lines=%d' % len(add_audit))
    different = dict(good)
    different['acceptance'] = 'python tools/another-gate.py must exit 0'
    s, _ = get('/repos/selftest-repo/add', phone, 'POST', different)
    check('a different row under the same title is refused', s == 409, 'code=%d' % s)
    s, refused = get('/repos/selftest-repo/add', phone, 'POST',
                     {'title': 'x' * (MAX_TITLE + 1), 'acceptance': 'python tools/check.py must exit 0'})
    check('an overlong row title is refused by length', s == 400 and 'title' in ((refused or {}).get('error') or ''))
    s, refused = get('/repos/selftest-repo/add', phone, 'POST',
                     {'title': 'An overlong note', 'acceptance': 'python tools/check.py must exit 0', 'note': 'y' * (MAX_NOTE + 1)})
    check('an overlong row note is refused by length', s == 400 and 'note' in ((refused or {}).get('error') or ''))
    s, refused = get('/repos/selftest-repo/add', phone, 'POST',
                     {'title': 'An overlong acceptance', 'acceptance': 'z' * (MAX_ACCEPTANCE + 1)})
    check('an overlong row acceptance is refused by length',
          s == 400 and 'acceptance' in ((refused or {}).get('error') or ''))
    s, refused = get('/repos/selftest-repo/add', phone, 'POST',
                     {'title': 'A row naming a path outside the tree', 'acceptance': 'python tools/check.py must exit 0',
                      'files': '../outside.py'})
    check('a row files entry that escapes the repository is refused by name',
          s == 400 and 'repository-relative' in ((refused or {}).get('error') or ''))
    s, refused = get('/repos/selftest-repo/add', phone, 'POST', ['not', 'an', 'object'])
    check('a non-object JSON body is refused', s == 400 and 'JSON object' in ((refused or {}).get('error') or ''))
    s, refused = get('/repos/selftest-repo/add', phone, 'POST', {'title': 'A row with no gate'})
    check('a row with no acceptance is refused by name', s == 400 and 'acceptance' in ((refused or {}).get('error') or ''))
    s, refused = get('/repos/selftest-repo/add', phone, 'POST',
                     {'title': 'A prose row', 'acceptance': 'New apk publicly visible on github'})
    check('a prose acceptance naming no runnable command is refused by name',
          s == 400 and 'runnable command' in ((refused or {}).get('error') or ''), 'code=%s %r' % (s, refused))
    s, derived = get('/repos/selftest-repo/add', phone, 'POST',
                     {'note': 'A derived title from the first line\n\nMore detail below.', 'acceptance': 'python tools/check.py must exit 0'})
    check('a title is derived from the work text', s == 200 and (derived or {}).get('row') == 'a-derived-title-from-the-first-line',
          'code=%s %r' % (s, derived))
    s, refused = get('/repos/selftest-repo/add', phone, 'POST', {'acceptance': 'python tools/check.py must exit 0'})
    check('a row with no text at all is refused', s == 400 and 'some text' in ((refused or {}).get('error') or ''))
    s, refused = get('/repos/selftest-repo/add', phone, 'POST',
                     {'title': 'A bad kind', 'acceptance': 'python tools/check.py must exit 0', 'kind': 'research'})
    check('an invalid kind is refused by name', s == 400 and 'fix|feature|none' in ((refused or {}).get('error') or ''))
    s, refused = get('/repos/selftest-repo/add', phone, 'POST',
                     {'id': '../evil', 'title': 'traversal', 'acceptance': 'python tools/check.py must exit 0'})
    check('a path-shaped id is refused', s == 400, 'code=%d' % s)
    s, _ = get('/repos/nope/add', phone, 'POST', good)
    check('filing to an unknown repository is refused', s == 404, 'code=%d' % s)
    s, _ = get('/repos/selftest-repo/add', 'not-a-token', 'POST', good)
    check('filing a row needs a token', s == 401, 'code=%d' % s)

    # -- steering: comment is one committed file under docs/reviews, written once, audited, and refused while a round is
    # live. The live test uses a pid that exists (this process) and then a pid that has just exited, because the guard
    # reads the process, not the file: iimage carried a 2026-12-09 claim with a dead pid until 2026-12-13.
    claim_dir = os.path.join(d, '.git', 'plan-claims')
    os.makedirs(claim_dir, exist_ok=True)
    said = {'row': row_id, 'text': 'The reviewer should read the evidence file before the acceptance run.'}
    s, first_comment = get('/repos/selftest-repo/comment', phone, 'POST', said)
    first_comment = first_comment or {}
    check('a comment is written and committed under docs/reviews',
          s == 200 and first_comment.get('changed') is True and first_comment.get('committed') is True
          and str(first_comment.get('path') or '').startswith('docs/reviews/'),
          'code=%s %r' % (s, first_comment))
    comment_rel = str(first_comment.get('path') or '')
    check('the comment names only a path under docs/reviews',
          comment_rel.startswith('docs/reviews/') and '..' not in comment_rel.split('/')
          and not os.path.isabs(comment_rel) and ':' not in comment_rel, 'path=%r' % comment_rel)
    comment_path = os.path.join(d, *comment_rel.split('/'))
    said_text = ''
    if os.path.exists(comment_path):
        with open(comment_path, encoding='utf-8') as fh:
            said_text = fh.read()
    check('the file carries the text, the row it is about and who said it',
          said['text'] in said_text and row_id in said_text and 'manager/selftest-phone' in said_text,
          'row=%r bytes=%d' % (row_id, len(said_text)))
    s, again_comment = get('/repos/selftest-repo/comment', phone, 'POST', said)
    check('saying the same thing again writes nothing, at the same path',
          s == 200 and (again_comment or {}).get('changed') is False
          and (again_comment or {}).get('path') == first_comment.get('path'), 'code=%s %r' % (s, again_comment))
    shown = subprocess.run(['git', '-C', d, 'show', '--name-only', '--format=', 'HEAD'],
                           capture_output=True, text=True).stdout
    check('the comment commit carries only that file', str(first_comment.get('path')) in shown, 'shown=%r' % shown.strip()[:120])
    audit_log = os.path.join(d, 'manager-audit.log')
    audit_lines = []
    if os.path.exists(audit_log):
        with open(audit_log, encoding='utf-8') as fh:
            audit_lines = [line for line in fh.read().splitlines() if '\tcomment\t' in line]
    check('the comment is audited once, under the device that made it',
          len(audit_lines) == 1 and 'manager/selftest-phone' in audit_lines[0], 'lines=%d' % len(audit_lines))
    s, refused = get('/repos/selftest-repo/comment', phone, 'POST', {'text': '   '})
    check('an empty comment is refused by name', s == 400 and 'some text' in ((refused or {}).get('error') or ''))
    s, refused = get('/repos/selftest-repo/comment', phone, 'POST', {'text': 'x' * (MAX_COMMENT + 1)})
    check('an overlong comment is refused by length',
          s == 400 and 'at most %d' % MAX_COMMENT in ((refused or {}).get('error') or ''))
    s, refused = get('/repos/selftest-repo/comment', phone, 'POST', {'row': '../evil', 'text': 'traversal'})
    check('a path-shaped row id is refused on a comment', s == 400, 'code=%d' % s)
    s, refused = get('/repos/selftest-repo/comment', phone, 'POST', {'row': 'no-such-row', 'text': 'about nothing'})
    check('a comment about a row not in the ledger or docs/rows is refused by name',
          s == 400 and 'no-such-row' in ((refused or {}).get('error') or ''))
    cli_say = subprocess.run([sys.executable, os.path.abspath(__file__), '--say', d, '--row', row_id,
                               '--text', said['text']], capture_output=True, text=True, timeout=60)
    try:
        desk_answer = json.loads(cli_say.stdout)
    except ValueError:
        desk_answer = {}
    check('a comment from the phone and the same text from the desk land at the same path and field',
          cli_say.returncode == 0 and desk_answer.get('changed') is False
          and desk_answer.get('path') == comment_rel and said['text'] in open(comment_path, encoding='utf-8').read(),
          'code=%s out=%r' % (cli_say.returncode, cli_say.stdout))
    with open(os.path.join(claim_dir, 'a-live-row.json'), 'w', encoding='utf-8') as fh:
        json.dump({'id': 'a-live-row', 'files': [], 'pid': os.getpid(), 'started': '2026-12-13T00:00:00Z'}, fh)
    rows_before = sorted(os.listdir(os.path.join(d, 'docs', 'rows')))
    reviews_before = sorted(os.listdir(os.path.join(d, 'docs', 'reviews')))
    s, refused = get('/repos/selftest-repo/comment', phone, 'POST', {'text': 'while a round is running'})
    check('a comment is refused while a round is live, and names the row',
          s == 409 and (refused or {}).get('live_row') == 'a-live-row', 'code=%s %r' % (s, refused))
    s, refused = get('/repos/selftest-repo/add', phone, 'POST',
                     {'title': 'A row filed while a round runs', 'acceptance': 'python tools/check.py must exit 0'})
    check('a row is refused while a round is live, and names the row',
          s == 409 and (refused or {}).get('live_row') == 'a-live-row', 'code=%s %r' % (s, refused))
    check('a write refused while a round is live leaves no file behind',
          sorted(os.listdir(os.path.join(d, 'docs', 'rows'))) == rows_before
          and sorted(os.listdir(os.path.join(d, 'docs', 'reviews'))) == reviews_before)
    os.remove(os.path.join(claim_dir, 'a-live-row.json'))
    s, after = get('/repos/selftest-repo/comment', phone, 'POST', {'text': 'after the round ended'})
    check('once the claim is gone the same comment is accepted', s == 200 and (after or {}).get('changed') is True)
    gone = subprocess.Popen([sys.executable, '-c', 'pass'])
    gone.wait()
    with open(os.path.join(claim_dir, 'a-dead-row.json'), 'w', encoding='utf-8') as fh:
        json.dump({'id': 'a-dead-row', 'files': [], 'pid': gone.pid, 'started': '2026-12-13T00:00:00Z'}, fh)
    s, stale = get('/repos/selftest-repo/comment', phone, 'POST', {'text': 'a stale claim does not block steering'})
    check('a claim whose process has exited does not refuse a comment',
          s == 200 and (stale or {}).get('changed') is True, 'code=%s %r' % (s, stale))
    os.remove(os.path.join(claim_dir, 'a-dead-row.json'))

    # -- project control Phase 2: the manager loop's write pass turns queued messages and question answers into the same
    # committed, audited docs/reviews comments; a live round keeps the receipt queued with the reason; repeating the
    # pass writes nothing.
    drained = drain_control('selftest-repo', d)
    s, room3 = get('/api/v1/projects/selftest-repo', ctrl)
    m3 = next((m for m in (room3 or {}).get('messages', []) if m['client_id'] == 'selftest-msg-1'), {})
    msg_path = str(m3.get('result_path') or '')
    msg_full = os.path.join(d, *msg_path.split('/')) if msg_path else ''
    msg_text = open(msg_full, encoding='utf-8').read() if msg_full and os.path.exists(msg_full) else ''
    msg_commit = subprocess.run(['git', '-C', d, 'log', '-1', '--format=%h', '--', msg_path],
                                capture_output=True, text=True).stdout.strip() if msg_path else ''
    check('a chat message becomes a committed manager comment',
          drained.get('ok') is True and msg_path.startswith('docs/reviews/') and bool(msg_full)
          and os.path.exists(msg_full) and 'Please keep the card concise.' in msg_text
          and msg_commit != '' and msg_commit == str(m3.get('result_commit') or ''),
          'path=%r commit=%r drain=%r' % (msg_path, msg_commit, drained))
    qpost = next((q for q in (room3 or {}).get('questions_detail', []) if q['id'] == 'q1'), {})
    ans_path = str(qpost.get('answer_path') or '')
    ans_full = os.path.join(d, *ans_path.split('/')) if ans_path else ''
    ans_text = open(ans_full, encoding='utf-8').read() if ans_full and os.path.exists(ans_full) else ''
    ans_commit = subprocess.run(['git', '-C', d, 'log', '-1', '--format=%h', '--', ans_path],
                                capture_output=True, text=True).stdout.strip() if ans_path else ''
    check('an answer becomes a committed manager comment',
          qpost.get('answer_receipt') == 'acted' and ans_path.startswith('docs/reviews/')
          and bool(ans_full) and os.path.exists(ans_full) and 'q1' in ans_text and 'Answer: yes' in ans_text
          and ans_commit != '' and ans_commit == str(qpost.get('answer_commit') or ''),
          'path=%r commit=%r answer=%r' % (ans_path, ans_commit, qpost.get('answer')))
    check('a message receipt becomes acted with a result link',
          m3.get('receipt') == 'acted' and bool(m3.get('acted_at'))
          and msg_path == m3.get('result_path') and bool(m3.get('result_commit')),
          'receipt=%r path=%r commit=%r' % (m3.get('receipt'), m3.get('result_path'), m3.get('result_commit')))
    head_after_drain = subprocess.run(['git', '-C', d, 'rev-parse', 'HEAD'],
                                      capture_output=True, text=True).stdout.strip()
    again_drain = drain_control('selftest-repo', d)
    head_after_again = subprocess.run(['git', '-C', d, 'rev-parse', 'HEAD'],
                                      capture_output=True, text=True).stdout.strip()
    check('a repeated drain writes nothing',
          again_drain.get('acted') == 0 and again_drain.get('refused') == 0
          and head_after_again == head_after_drain, 'again=%r' % (again_drain,))
    with open(os.path.join(claim_dir, 'a-live-row.json'), 'w', encoding='utf-8') as fh:
        json.dump({'id': 'a-live-row', 'files': [], 'pid': os.getpid(), 'started': '2026-12-13T00:00:00Z'}, fh)
    live_post_s, _ = get('/api/v1/projects/selftest-repo/messages', ctrl, 'POST',
                         {'client_id': 'selftest-msg-live', 'text': 'Hold this steering until the round ends.'})
    live_drain = drain_control('selftest-repo', d)
    s, room4 = get('/api/v1/projects/selftest-repo', ctrl)
    m4 = next((m for m in (room4 or {}).get('messages', []) if m['client_id'] == 'selftest-msg-live'), {})
    check('a message sent during a live round stays queued with the reason',
          live_post_s == 200 and m4.get('receipt') == 'queued'
          and 'a-live-row' in str(m4.get('receipt_note') or '')
          and live_drain.get('queued', 0) >= 1 and not m4.get('result_path'),
          'receipt=%r note=%r drain=%r' % (m4.get('receipt'), m4.get('receipt_note'), live_drain))
    os.remove(os.path.join(claim_dir, 'a-live-row.json'))
    live_drain2 = drain_control('selftest-repo', d)
    s, room5 = get('/api/v1/projects/selftest-repo', ctrl)
    m5 = next((m for m in (room5 or {}).get('messages', []) if m['client_id'] == 'selftest-msg-live'), {})
    check('the delayed message is acted on once the round ends',
          m5.get('receipt') == 'acted' and bool(m5.get('result_path'))
          and live_drain2.get('acted', 0) >= 1,
          'receipt=%r path=%r' % (m5.get('receipt'), m5.get('result_path')))

    check('the fleet list is the driver registry, not a literal',
          ROOTS.get('harness-lab', '').lower().endswith('harness-lab') and len(ROOTS) >= 4,
          'roots=%d' % len(ROOTS))

    # revocation takes effect on the next request, without restarting the process
    revoke_token('selftest-phone')
    revoke_token('selftest-ctrl')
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

    # a per-device rate limit, on its own device so the others' quota is untouched; the refusal names the wait
    burst, _ = issue_token('burst')
    burst_replies = [call('/repos', burst) for _ in range(PER_DEVICE_PER_MINUTE + 1)]
    codes = [r[0] for r in burst_replies]
    check('the per-device rate limit refuses past its window', codes[0] == 200 and codes[-1] == 429,
          'first=%d last=%d' % (codes[0], codes[-1]))
    wait_header = header(burst_replies[-1][1], 'Retry-After')
    check('an excessive request rate is answered 429 with Retry-After',
          codes[-1] == 429 and wait_header is not None
          and wait_header.strip().isdigit() and 1 <= int(wait_header) <= 61,
          'code=%d retry_after=%r' % (codes[-1], wait_header))

    # Phase 4: the audit view reads the manager's own write log behind the bearer token; the rotation endpoint
    # replaces a device's token and the value that called is refused on the next request.
    auditor, _ = issue_token('selftest-auditor', label='selftest auditor', days=7)
    s, _, audited = call('/api/v1/audit', auditor)
    audit_list = (audited or {}).get('entries') or []
    committed = [e for e in audit_list if e.get('verb') == 'comment' and e.get('repo') == 'selftest-repo']
    s_bad, _, _ = call('/api/v1/audit', 'not-a-token')
    check('the audit view lists the committed manager writes and refuses a bad token',
          s == 200 and bool(committed)
          and any('Please keep the card concise.' in str(e.get('note') or '') for e in committed)
          and any(str(e.get('verb') or '') == 'add' for e in audit_list)
          and s_bad == 401,
          'code=%s comments=%d bad=%s' % (s, len(committed), s_bad))
    rot_device = 'selftest-rotate'
    rot_old, _ = issue_token(rot_device, label='selftest rotate', days=7)
    s, _, rotated_body = call('/api/v1/token/rotate', rot_old, 'POST', {})
    new_value = (rotated_body or {}).get('token') or ''
    s_new, _, _ = call('/repos', new_value)
    s_old, _, _ = call('/repos', rot_old)
    s_anon, _, _ = call('/api/v1/token/rotate', 'not-a-token', 'POST', {})
    check('the token rotation endpoint issues a new token and refuses the old one',
          s == 200 and bool(new_value) and new_value != rot_old
          and (rotated_body or {}).get('device') == rot_device
          and s_new == 200 and s_old == 401 and s_anon == 401,
          'code=%s new=%s old=%s anon=%s' % (s, s_new, s_old, s_anon))

    # Opt-in attention alerts (haptics and sound): both default off, stored per device under fleetcontrol.haptics
    # and fleetcontrol.sound, audio created only from a user gesture, silent under prefers-reduced-motion, and
    # fired only from an attention-rail transition - never a timer or loop.
    ui_src = open(CONTROL_UI_PATH, encoding='utf-8').read()

    def _input_tag(element_id):
        m = re.search(r'<input[^>]*id="%s"[^>]*>' % re.escape(element_id), ui_src)
        return m.group(0) if m else ''

    sound_tag = _input_tag('soundToggle')
    haptic_tag = _input_tag('hapticsToggle')
    check('the sound toggle defaults off (fleetcontrol.sound read as off, checkbox unchecked) and creates audio from a user gesture',
          'type="checkbox"' in sound_tag and 'checked' not in sound_tag
          and "localStorage.getItem('fleetcontrol.sound') === 'on'" in ui_src
          and 'window.AudioContext || window.webkitAudioContext' in ui_src
          and "$('soundToggle').onchange" in ui_src,
          'tag=%r' % sound_tag)
    check('the haptics toggle defaults off (fleetcontrol.haptics read as off, checkbox unchecked) and calls navigator.vibrate(',
          'type="checkbox"' in haptic_tag and 'checked' not in haptic_tag
          and "localStorage.getItem('fleetcontrol.haptics') === 'on'" in ui_src
          and 'navigator.vibrate(' in ui_src,
          'tag=%r' % haptic_tag)
    check('the sound and haptics alerts stay silent under prefers-reduced-motion and fire only on an attention transition, never a timer',
          "matchMedia('(prefers-reduced-motion: reduce)')" in ui_src
          and 'if (attentionEvent(state.projects)) attentionAlert();' in ui_src
          and 'projects.filter(needsYou)' in ui_src
          and not re.search(r'setInterval\([^)]*(?:vibrate|soundChime|hapticTap|attentionAlert)', ui_src),
          '')

    s, _ = get('/exec', rotated)
    check('there is no shell verb even for an authorised caller', s == 404, 'code=%d' % s)
    check('a request line names method, path, code and device',
          request_note('GET', '/repos?status=blocked', 200, 'phone', 'Dalvik/2.1.0 Test', '10:09:12')
          == '10:09:12 request GET /repos -> 200 device=phone ua=Dalvik/2.1.0 Test')
    check('a refused request line carries no device',
          request_note('GET', '/repos', 401) == 'request GET /repos -> 401')
    desk = status_report(roots={'selftest-repo': d})
    # ten fixture rows exist; the refusals above left every status as it was, so the desk view read the ledger
    check('the desk view reads the ledger without HTTP or a token',
          desk[0]['repo'] == 'selftest-repo' and sum(desk[0]['rows'].values()) == 10 and desk[0]['ledger'] is True)

    # -- the manager loop's memo policy: the state the last session reasoned about is skipped, a different state is
    # run, a cut session's state is memorised only when it updated its cycle note inside its own window, and a later
    # cut overwrites an earlier exit-0 memo.
    memo_path = os.path.join(d, 'logs', 'manager-last.json')
    sig_a = 'held=[1] review=[] blocked=[iimage:1] empty=[fc]'
    sig_b = 'held=[2] review=[] blocked=[iimage:1] empty=[fc]'
    stamp_a = '2026-12-14 09:00:00'
    stamp_b = '2026-12-14 09:15:00'
    memo_exit0 = {'signature': sig_a, 'at': stamp_a, 'exit': 0, 'cut_recorded': False, 'brief': 'first'}
    answer = memo_skip(sig_a, memo_exit0, False)
    check("a signature equal to the memo's is skipped and the answer names the memo's timestamp",
          bool(answer) and stamp_a in answer, 'answer=%r' % (answer,))
    check('a signature that differs is not skipped', memo_skip(sig_b, memo_exit0, False) is None)
    cut_saved = memo_write(memo_path, sig_a, 'cut', True, brief='cut-recorded', at=stamp_a)
    nothing_path = os.path.join(d, 'logs', 'manager-last-nothing.json')
    cut_empty = memo_write(nothing_path, sig_a, 'cut', False, brief='cut-empty', at=stamp_a)
    cut_memo = {'signature': sig_a, 'at': stamp_a, 'exit': 'cut', 'cut_recorded': True, 'brief': 'cut-recorded'}
    check('a session cut at its wall budget whose cycle note the session updated inside its own window is memorised, '
          'and one that wrote nothing is not',
          cut_saved is not None and os.path.exists(memo_path) and cut_empty is None
          and not os.path.exists(nothing_path)
          and memo_skip(sig_a, cut_memo, True) is not None and stamp_a in memo_skip(sig_a, cut_memo, True)
          and memo_skip(sig_a, cut_memo, False) is None,
          'cut=%r empty=%r' % (cut_saved, cut_empty))
    earlier = memo_write(memo_path, sig_a, 0, False, brief='exit-0', at=stamp_a)
    later = memo_write(memo_path, sig_b, 'cut', True, brief='later-cut', at=stamp_b)
    with open(memo_path, encoding='utf-8') as fh:
        rewritten = json.load(fh)
    later_skip = memo_skip(sig_b, rewritten, True)
    check('a later cut overwrites an earlier exit-0 memo',
          earlier is not None and later is not None and rewritten.get('signature') == sig_b
          and rewritten.get('exit') == 'cut' and rewritten.get('at') == stamp_b
          and rewritten.get('cut_recorded') is True
          and later_skip is not None and stamp_b in later_skip
          and memo_skip(sig_a, rewritten, False) is None,
          'rewritten=%r skip=%r' % (rewritten, later_skip))

    # -- the memo signature names identities, not counts: a changed PR head, the same PR number in another repository,
    # a different blocked row and a new nightly failure each produce a new signature.
    held0 = [{'repo': 'lumen', 'number': 14, 'head': 'aaa111'}]
    review0 = [{'repo': 'fc', 'number': 9, 'head': 'bbb222'}]
    blocked0 = [{'repo': 'iimage', 'row': 'row-a'}]
    nightly0 = [{'repo': 'iimage', 'gate': 'gate-bump-subject', 'rev': 'abc123'}]
    msig = memo_signature(held0, review0, blocked0, nightly0)
    check('identical memo state keeps the same signature',
          memo_signature(held0, review0, blocked0, nightly0) == msig
          and memo_signature(held0, review0, blocked0, nightly0, empty=['fc']) != msig,
          'msig=%r' % (msig,))
    check('the memo signature changes for a new PR number, a changed head, a reused number in another repo, '
          'a different blocked row and a new nightly failure',
          memo_signature([{'repo': 'lumen', 'number': 15, 'head': 'aaa111'}], review0, blocked0, nightly0) != msig
          and memo_signature([{'repo': 'lumen', 'number': 14, 'head': 'ccc333'}], review0, blocked0, nightly0) != msig
          and memo_signature([{'repo': 'fc', 'number': 14, 'head': 'aaa111'}], review0, blocked0, nightly0) != msig
          and memo_signature(held0, review0, [{'repo': 'iimage', 'row': 'row-b'}], nightly0) != msig
          and memo_signature(held0, review0, blocked0,
                             [{'repo': 'iimage', 'gate': 'gate-installed-binary', 'rev': 'abc123'}]) != msig,
          'msig=%r' % (msig,))

    sample = (
        '2026-12-17T02:30:01 iimage: sweep FAIL in 1405.8s exit 1 revision=abc123\n'
        '    FAIL  gate-bump-subject             1s  exit 1\n'
        '    evidence: logs/nightly-20261217-iimage.txt\n'
        '2026-12-18T02:30:01 iimage: sweep FAIL in 1405.8s exit 1 revision=abc123\n'
        '    FAIL  gate-bump-subject             1s  exit 1\n'
        '    evidence: logs/nightly-20261218-iimage.txt\n'
    )
    tri = parse_nightly_log(sample)
    changed = parse_nightly_log(sample.replace('abc123', 'def456'))
    check('one failed gate over two dates folds into one triage record with first/last failure',
          len(tri) == 1 and tri[0]['first_failure'] == '2026-12-17T02:30:01'
          and tri[0]['last_failure'] == '2026-12-18T02:30:01'
          and tri[0]['first_failure'] <= tri[0]['last_failure'], 'tri=%r' % tri)
    check('the triage dedupe_key ignores the date and changes with the revision',
          len(changed) == 1 and tri[0]['dedupe_key'] != changed[0]['dedupe_key']
          and tri[0]['dedupe_key'] == _triage_key('iimage', 'gate-bump-subject', 'abc123', ''),
          'tri=%r changed=%r' % (tri, changed))

    # -- one-time QR pairing: mint with --pair-code, exchange once unauthenticated at POST /pair
    pair_one = mint_pair_code(label='selftest-pair', ttl=300, days=7, base='http://127.0.0.1:8765')
    s, paired = post_anon('/pair', {'code': pair_one['code']})
    paired_token = (paired or {}).get('token') or ''
    use_code, _ = get('/repos', paired_token)
    check('a pairing code exchange yields a working device token',
          s == 200 and bool(paired_token) and (paired or {}).get('device') == 'selftest-pair'
          and bool((paired or {}).get('expires')) and use_code == 200,
          'code=%s device=%r token_len=%d use=%s' % (s, (paired or {}).get('device'), len(paired_token), use_code))
    s, again = post_anon('/pair', {'code': pair_one['code']})
    check('a pairing code is single use',
          s >= 400 and s < 500 and 'token' not in (again or {}),
          'code=%s body=%r' % (s, again))
    expired_pair = mint_pair_code(label='selftest-expired', ttl=-1, days=7, base='http://127.0.0.1:8765')
    s, expired = post_anon('/pair', {'code': expired_pair['code']})
    check('an expired pairing code is refused',
          s == 410 and 'expired' in ((expired or {}).get('error') or '').lower()
          and 'token' not in (expired or {}),
          'code=%s body=%r' % (s, expired))
    s, wrong = post_anon('/pair', {'code': 'not-a-real-pairing-code'})
    check('a wrong pairing code is refused',
          s == 403 and 'error' in (wrong or {}) and 'token' not in (wrong or {}),
          'code=%s body=%r' % (s, wrong))
    with open(pair_codes_path(), encoding='utf-8') as fh:
        raw_pair_codes = fh.read()
    with open(os.environ[TOKENS_ENV], encoding='utf-8') as fh:
        raw_tokens = fh.read()
    stored_codes = json.loads(raw_pair_codes).get('codes') or []
    stored_hashes = [r.get('hash') for r in stored_codes]
    check('the pairing code registry stores only a hash',
          len(stored_codes) >= 2
          and pair_one['code'] not in raw_pair_codes and expired_pair['code'] not in raw_pair_codes
          and all('code' not in (r or {}) for r in stored_codes)
          and all(isinstance(h, str) and re.fullmatch(r'[0-9a-f]{64}', h) for h in stored_hashes)
          and hash_token(pair_one['code']) in stored_hashes
          and paired_token not in raw_tokens,
          'records=%d' % len(stored_codes))
    pair_codes = [post_anon('/pair', {'code': 'still-wrong-%d' % i})[0]
                  for i in range(PAIR_PER_SOURCE_PER_MINUTE + 2)]
    check('the pairing endpoint is rate-limited per source address',
          pair_codes[-1] == 429 and 403 in pair_codes, 'codes=%r' % (pair_codes,))

    srv.shutdown()
    print('capability: %s' % ', '.join(SAFE_VERBS))
    print('auth: %s' % tokens.describe())
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description='The manager: six verbs over the loop ledgers, per-device tokens.')
    ap.add_argument('--serve', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--selftest-approval', action='store_true',
                    help='offline fixture for merge approvals: identity, drift refusal, same-target allowed')
    ap.add_argument('--host', default='127.0.0.1')
    ap.add_argument('--port', type=int, default=8765)
    ap.add_argument('--issue', metavar='DEVICE', help='mint a token for one device; the value is printed once')
    ap.add_argument('--pair-code', action='store_true', help='mint a one-time pairing code and print the QR payload as JSON')
    ap.add_argument('--label', default=None)
    ap.add_argument('--days', type=int, default=None, help='expiry in days (default: none; 365 for --pair-code)')
    ap.add_argument('--ttl', type=int, default=PAIR_TTL_SECONDS, help='with --pair-code: seconds the code stays live (default 300)')
    ap.add_argument('--base', default=None, help='with --pair-code: public base URL (default: MANAGER_PUBLIC_BASE or tailnet address)')
    ap.add_argument('--rotate', action='store_true', help='replace an existing device token')
    ap.add_argument('--revoke', metavar='DEVICE', help='stop accepting this device on its next request')
    ap.add_argument('--list', action='store_true', dest='list_tokens')
    ap.add_argument('--fingerprints', action='store_true', help='with --list: the SHA-256 prefix a device token has')
    ap.add_argument('--say', metavar='REPO', help='the desk comment: writes docs/reviews/<row|fleet>-<hash>.md, audited, no token')
    ap.add_argument('--drain-control', metavar='REPO',
                    help='apply queued room messages and unanswered questions as committed comments (repo name or path)')
    ap.add_argument('--unblock', metavar='REPO', help='the desk unblock: re-queues a blocked row whose acceptance is green at the clean trunk, audited, no token')
    ap.add_argument('--text', default=None, help='with --say, --unblock or --approve-merge: the message, note or approver (otherwise stdin)')
    ap.add_argument('--approve-merge', metavar='REPO',
                    help='record a merge approval keyed to repo#number@head (with --pr, --head, --text WHO)')
    ap.add_argument('--check-merge-approval', metavar='REPO',
                    help='check whether the current head of a pull request has a matching merge approval')
    ap.add_argument('--pr', default=None, help='with --approve-merge or --check-merge-approval: the pull request number')
    ap.add_argument('--head', default=None, help='with --approve-merge or --check-merge-approval: the pull request head SHA')
    ap.add_argument('--row', default=None, help='with --say or --unblock: the row the message or write is about')
    ap.add_argument('--status', action='store_true', help='the desk view: the same read-only report, no HTTP and no token')
    ap.add_argument('--json', action='store_true', help='with --status: the structure, for a script or a notifier')
    ap.add_argument('--memo', metavar='REQUEST.json', help='with manager-loop.ps1: run one memo skip/record request')
    ap.add_argument('--nightly-triage', metavar='LOG', default=None,
                    help='deduplicated triage records (JSON) for a failed nightly sweep log')
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
    if a.selftest_approval:
        sys.exit(selftest_approval())
    if a.approve_merge:
        if not a.pr or not a.head:
            sys.exit('--approve-merge needs --pr N --head SHA')
        root = _merge_repo_root(a.approve_merge)
        who = a.text if a.text else 'desk/' + (os.environ.get('USERNAME') or os.environ.get('USER') or 'person')
        answer = record_merge_approval(root, a.approve_merge, a.pr, a.head, who, note=a.row or '')
        print(json.dumps(answer))
        sys.exit(0 if answer.get('ok') else 1)
    if a.check_merge_approval:
        if not a.pr or not a.head:
            sys.exit('--check-merge-approval needs --pr N --head SHA')
        root = _merge_repo_root(a.check_merge_approval)
        answer = approval_check(root, a.check_merge_approval, a.pr, a.head)
        print(json.dumps(answer))
        if not answer.get('allowed'):
            sys.stderr.write('%s\n' % answer.get('reason'))
        sys.exit(0 if answer.get('allowed') else 1)
    if a.memo:
        sys.exit(memo_cli(a.memo))
    if a.nightly_triage:
        try:
            records = nightly_triage(a.nightly_triage)
        except OSError as exc:
            sys.stderr.write('nightly-triage: %s\n' % exc)
            sys.exit(2)
        print(json.dumps(records, indent=1))
        return
    if a.status:
        status_report(as_json=a.json)
        return
    if a.unblock:
        root = ROOTS.get(a.unblock) or (a.unblock if os.path.isdir(a.unblock) else None)
        if not root:
            print(json.dumps({'ok': False, 'error': 'no repository named %r; known: %s' % (a.unblock, ', '.join(sorted(ROOTS)))}))
            sys.exit(1)
        text = a.text if a.text is not None else ('' if sys.stdin.isatty() else sys.stdin.read())
        who = 'desk/' + (os.environ.get('USERNAME') or os.environ.get('USER') or 'person')
        answer = unblock(root, a.row or '', text, who)
        if not answer.get('ok') and answer.get('refused') and answer.get('status') == 'pending':
            # The same call twice is a repeat, not a refusal: a row already back in the queue is what the first call
            # asked for, and reporting it ok with changed false keeps a retrying caller safe.
            answer = {'ok': True, 'changed': False, 'status': 'pending',
                      'note': 'row %s is already pending; nothing written' % (a.row or '')}
        print(json.dumps(answer))
        sys.exit(0 if answer.get('ok') else 1)
    if a.say:
        root = ROOTS.get(a.say) or (a.say if os.path.isdir(a.say) else None)
        if not root:
            sys.exit('no repository named %r; known: %s' % (a.say, ', '.join(sorted(ROOTS))))
        text = a.text if a.text is not None else ('' if sys.stdin.isatty() else sys.stdin.read())
        who = 'desk/' + (os.environ.get('USERNAME') or os.environ.get('USER') or 'person')
        code, answer = comment(root, {'text': text, 'row': a.row}, who)
        print(json.dumps(answer, indent=1))
        sys.exit(0 if code == 200 else 1)
    if a.drain_control:
        target = a.drain_control
        root = ROOTS.get(target) or (target if os.path.isdir(target) else None)
        if not root:
            sys.exit('no repository named %r; known: %s' % (target, ', '.join(sorted(ROOTS))))
        name = target if target in ROOTS else next(
            (n for n, p in ROOTS.items() if os.path.normcase(os.path.abspath(p)) == os.path.normcase(os.path.abspath(root))),
            os.path.basename(root.rstrip('\\/')))
        summary = drain_control(name, root)
        print(json.dumps(summary, indent=1))
        sys.exit(0 if summary.get('ok') else 1)
    if a.pair_code:
        print(json.dumps(mint_pair_code(a.label, a.ttl, a.days, a.base), indent=1))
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
