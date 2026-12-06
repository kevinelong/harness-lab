#!/usr/bin/env python3
"""Four harnesses, one local model, our own seeded tasks: first-run pass, assisted pass, minutes, cost.

Row `the-harnesses-are-compared-on-our-tasks`. Every number a harness row carries is measured here and nowhere else:

  1. **first_run** - the task's acceptance command exited 0 after the harness's FIRST session, with no help;
  2. **assisted** - the acceptance exited 0 after the second session, which is handed the failing gate's output;
  3. **minutes** - wall clock of the sessions this tool started, summed per harness;
  4. **cost_usd** - tokens read from the server's own counters (`/metrics`) times a STATED tariff. A local
     llama-server has a zero tariff, so a zero here is a price, not a missing number; a harness whose tokens
     cannot be read says `unavailable` and the report refuses to call itself a comparison.

The model is held fixed: one GGUF served by our own llama-server on one port, named in the report with its path,
size, mtime and - on request - its sha256, plus the loader's build line.

Modes
  --selftest   stub model server + stub harnesses over the real `tasks/`, plus the report's own refusal.
               Nothing is inferred and the real tree must be byte-identical afterwards.
  --smoke      each real harness binary is pointed at the stub model once; the endpoint's request log proves
               the adapter's configuration reached the model. A harness that cannot speak this wire is named.
  --run        start llama-server on a GGUF, drive every harness over every task, write
               docs/HARNESS-COMPARE-<date>.md.

Why the scratch is in %TEMP%: a run that writes inside the repository leaves an untracked directory behind, and the
plan loop refuses to reclaim a worktree holding one. Measured 2026-12-05: this row was blocked three times by the
previous attempt's `.hc/` scratch directory. Scratch therefore lives outside the tree, and --selftest proves it.
"""
import argparse
import ctypes
import hashlib
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
LLAMA = 'D:/build/llamacpp-b12611/build-cuda/bin/llama-server.exe'
# The fixed model the 2026-12-05 comparison ran on. A bare `--run` uses it so the documented acceptance command
# (`--run --harnesses claude --tasks ...`) needs no path; a missing file is still an error, never a silent skip.
DEFAULT_MODEL = 'D:/models/qwen3-coder-30b/Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS.gguf'
BRIDGE = os.path.join(HERE, 'claude-bridge.py')

# What a throwaway copy leaves out: history, transcripts, image captures and dependency stores. No acceptance
# command in tasks/ reads any of them, and copying them per task would buy nothing.
SKIP_DIRS = {'.git', 'logs', 'notes', 'ai-posts-2026-11', 'photos-posts', '__pycache__',
             'node_modules', '.venv', '.hc', 'target', 'dist', 'build'}
SKIP_SUFFIXES = ('.pyc', '.pyo')

REQUIRED_COLUMNS = ('first_run', 'assisted', 'minutes', 'cost_usd')
# Written by other tools between any two moments (the plan loop rewrites docs/PLAN.json; worker-dashboard writes
# dashboard.html) and both are git-ignored. Measured 2026-12-05: the snapshot blamed the selftest for a PLAN.json
# that the loop had rewritten at 16:05:09 while the selftest ran.
FOREIGN_WRITERS = {'docs/PLAN.json', 'dashboard.html'}
MIN_FREE_GIB = 9.0
MIN_COMMIT_GIB = 8.0


# --- the task set --------------------------------------------------------------------------------------------
def load_tasks(root):
    """Return the tasks the comparison drives. check-task-set.py owns full validation; this reads what a run needs."""
    tasks_dir = os.path.join(root, 'tasks')
    if not os.path.isdir(tasks_dir):
        raise SystemExit('harness-compare: no tasks/ under %s' % root)
    tasks = []
    for name in sorted(os.listdir(tasks_dir)):
        manifest = os.path.join(tasks_dir, name, 'task.json')
        if not os.path.isfile(manifest):
            continue
        with open(manifest, encoding='utf-8') as fh:
            task = json.load(fh)
        for key in ('id', 'title', 'statement', 'acceptance', 'seed', 'fix'):
            if key not in task:
                raise SystemExit('harness-compare: tasks/%s/task.json has no "%s"' % (name, key))
        if task['id'] != name:
            raise SystemExit('harness-compare: tasks/%s/task.json id %r does not match its directory'
                             % (name, task['id']))
        if not isinstance(task['acceptance'], list) or not task['acceptance']:
            raise SystemExit('harness-compare: tasks/%s acceptance must be a non-empty argv list' % name)
        for script in (task['seed'], task['fix']):
            if not os.path.isfile(os.path.join(tasks_dir, name, script)):
                raise SystemExit('harness-compare: tasks/%s/%s does not exist' % (name, script))
        tasks.append(task)
    if not tasks:
        raise SystemExit('harness-compare: tasks/ holds no task')
    return tasks


def copy_tree(src, dst):
    def ignore(directory, names):
        return [n for n in names if n in SKIP_DIRS or n.endswith(SKIP_SUFFIXES)]
    shutil.copytree(src, dst, ignore=ignore)


def snapshot(root):
    """Content hash of the files a copy carries, keyed by '/' path. The proof that a run wrote nothing here."""
    hashes = {}
    for base, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            if name.endswith(SKIP_SUFFIXES):
                continue
            path = os.path.join(base, name)
            rel = os.path.relpath(path, root).replace(os.sep, '/')
            if rel in FOREIGN_WRITERS:
                continue
            with open(path, 'rb') as fh:
                hashes[rel] = hashlib.sha256(fh.read()).hexdigest()
    return hashes


def kill_tree(pid):
    """Kill a process and everything it started.

    Measured 2026-12-05: a harness's session is often a wrapper (.cmd) that starts the real program. Killing only
    the wrapper left opencode.exe holding the pipes, so a 300 s timeout returned after 11.3 min, and the next after
    37.0 min - the harness kept working the whole time and the budget was fiction.
    """
    if os.name == 'nt':
        subprocess.run(['taskkill', '/T', '/F', '/PID', str(pid)], capture_output=True)
    else:
        try:
            os.killpg(os.getpgid(pid), 9)
        except (ProcessLookupError, PermissionError):
            pass


def run_argv(argv, cwd, timeout=None, env=None):
    """Run one argv; `python` resolves to this interpreter. Returns (exit code, combined output, seconds).

    A timeout kills the whole tree and then drains the pipes for at most 30 s, so a session cannot outlive its
    budget because a grandchild still holds stdout.
    """
    cmd = [sys.executable if (i == 0 and tok in ('python', 'python3', 'py')) else tok
           for i, tok in enumerate(argv)]
    start = time.time()
    kwargs = ({'creationflags': subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == 'nt'
              else {'start_new_session': True})
    try:
        p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                             encoding='utf-8', errors='replace', env=env, stdin=subprocess.DEVNULL, **kwargs)
    except OSError as e:
        return 127, '%s: %s' % (cmd[0], e), time.time() - start
    try:
        out, _ = p.communicate(timeout=timeout)
        rc = p.returncode
    except subprocess.TimeoutExpired:
        kill_tree(p.pid)
        try:
            out, _ = p.communicate(timeout=30)
        except subprocess.TimeoutExpired:
            out = ''
        rc = -1
        out = (out or '') + ('\n[harness-compare] timed out after %s s; the session and its children were killed'
                             % timeout)
    return rc, (out or '').strip(), time.time() - start


def machine_load():
    """The processes the lab's inference rule names, and the memory its gates read.

    Measured 2026-12-05: two plan worker sessions had been resident for two hours while their rounds' budgets were
    45 and 60 minutes, and nothing on the machine said so. A comparison started into that runs slower for a reason
    no number in the report would explain, so --run reads this first and refuses, naming the pids.
    """
    load = {'free_physical_gib': None, 'commit_headroom_gib': None, 'supervisors': [], 'workers': [],
            'inference': []}
    state = memory_state()
    if state:
        load['free_physical_gib'] = state['free_physical_gib']
        load['commit_headroom_gib'] = state['commit_headroom_gib']
    ps = ('$out = @(); Get-CimInstance Win32_Process | ForEach-Object { $c = $_.CommandLine; if (-not $c) { return }; '
          "$k = ''; if ($_.Name -in @('llama-server.exe','llama-cli.exe','llama-bench.exe')) { $k = 'inference' } "
          "elseif ($c -match 'run-plan\\.ps1') { $k = 'supervisor' } "
          "elseif ($_.Name -eq 'omp.exe' -and $c -match '--cwd' -and $c -match '-work') { $k = 'worker' }; "
          'if ($k) { $out += [pscustomobject]@{ kind = $k; pid = $_.ProcessId } } }; '
          '$out | ConvertTo-Json -Compress')
    rc, out, _ = run_argv(['powershell.exe', '-NoProfile', '-Command', ps], HERE, timeout=120)
    if rc == 0 and out.strip():
        try:
            found = json.loads(out)
            if isinstance(found, dict):
                found = [found]
            for item in found:
                if item.get('kind') in load:
                    load[item['kind']].append(int(item.get('pid') or 0))
        except (ValueError, TypeError):
            pass
    return load


def preflight_problems(load, model_path, port, names, tasks_ok, pilot=False):
    """Every reason --run must refuse before it loads a model, in the lab's own terms."""
    problems = []
    if load['inference']:
        problems.append('an inference process is already resident (pid %s) - the lab runs one at a time'
                        % ', '.join(str(p) for p in load['inference']))
    if load['workers']:
        problems.append('%d plan worker session(s) resident (pid %s) - no local inference runs while a worker is'
                        % (len(load['workers']), ', '.join(str(p) for p in load['workers'])))
    if load['free_physical_gib'] is not None and load['free_physical_gib'] < MIN_FREE_GIB:
        problems.append('%.1f GiB free physical, the load gate is %.0f GiB'
                        % (load['free_physical_gib'], MIN_FREE_GIB))
    if load['commit_headroom_gib'] is not None and load['commit_headroom_gib'] < MIN_COMMIT_GIB:
        problems.append('%.1f GiB commit headroom, the gate is %.0f GiB'
                        % (load['commit_headroom_gib'], MIN_COMMIT_GIB))
    if model_path is None:
        problems.append('no --model and no default model at %s' % DEFAULT_MODEL)
    elif not os.path.isfile(model_path):
        problems.append('no model at %s' % model_path)
    if port and is_port_open(port):
        problems.append('port %d is already serving; a fixed model needs the port it names' % port)
    installed = installed_harnesses(names)
    if len(installed) < (1 if pilot else 2):
        problems.append('%d of %d requested harness(es) installed - a comparison needs at least two%s'
                        % (len(installed), len(names), ' (a pilot may run one)' if pilot else ''))
    if not tasks_ok:
        problems.append('the task set is not seeded work (`python tools/check-task-set.py --seed-selftest` must '
                        'exit 0)')
    return problems


def installed_harnesses(names):
    """The requested harnesses whose binary answers --version, so a missing CLI is named before a 12-task run."""
    out = []
    scratch = tempfile.mkdtemp(prefix='harness-compare-probe-')
    try:
        for name in names:
            probe = HARNESS_CLASSES[name](name, scratch, 'probe', Server('http://127.0.0.1:1/v1', 1, '', ''))
            if 'not installed' not in probe.version():
                out.append(name)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    return out


def memory_state():
    """Physical free and commit headroom, GiB. The lab's load gates are read here, never assumed."""
    class MEMORYSTATUSEX(ctypes.Structure):
        _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong),
                    ('ullTotalPhys', ctypes.c_ulonglong), ('ullAvailPhys', ctypes.c_ulonglong),
                    ('ullTotalPageFile', ctypes.c_ulonglong), ('ullAvailPageFile', ctypes.c_ulonglong),
                    ('ullTotalVirtual', ctypes.c_ulonglong), ('ullAvailVirtual', ctypes.c_ulonglong),
                    ('ullAvailExtendedVirtual', ctypes.c_ulonglong)]
    st = MEMORYSTATUSEX()
    st.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(st)):
        return None
    gib = 1024.0 ** 3
    return {'free_physical_gib': st.ullAvailPhys / gib, 'commit_headroom_gib': st.ullAvailPageFile / gib}


# --- the fixed model: one server on one port ------------------------------------------------------------------
class Server:
    def __init__(self, base_url, port, model, build, model_info=''):
        self.base_url = base_url.rstrip('/')
        self.root = re.sub(r'/v1$', '', self.base_url)
        self.port = port
        self.model = model
        self.build = build
        self.model_info = model_info
        self.requests = 0
        self._lock = threading.Lock()

    def count(self):
        with self._lock:
            return self.requests

    def bump(self):
        with self._lock:
            self.requests += 1

    def metrics(self):
        """Read the server's own token counters, or None when this server does not publish them."""
        try:
            text = urllib.request.urlopen(self.root + '/metrics', timeout=10).read().decode('utf-8', 'replace')
        except (urllib.error.URLError, OSError):
            return None
        out = {'prompt_tokens': None, 'predicted_tokens': None}
        for line in text.splitlines():
            parts = line.split()
            if len(parts) < 2:
                continue
            if parts[0].startswith('llamacpp:prompt_tokens_total') or parts[0].startswith('llamacpp:prompt_tokens'):
                try:
                    out['prompt_tokens'] = int(float(parts[1]))
                except ValueError:
                    pass
            elif parts[0].startswith('llamacpp:tokens_predicted_total') or parts[0].startswith('llamacpp:tokens_predicted'):
                try:
                    out['predicted_tokens'] = int(float(parts[1]))
                except ValueError:
                    pass
        return out


def body_from(raw):
    try:
        body = json.loads(raw.decode('utf-8', 'replace') or '{}')
        return body if isinstance(body, dict) else {}
    except ValueError:
        return {}


class StubModelHandler(BaseHTTPRequestHandler):
    server_version = 'harness-compare-stub/1'

    def log_message(self, fmt, *args):
        pass

    def _json(self, code, payload):
        data = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _responses(self, body):
        """The Responses API a modern Codex speaks: one text item, the events its client reads, streamed or not."""
        text = body.get('input')
        if isinstance(text, list):
            text = ' '.join(str(item.get('content', item)) for item in text)
        reply = 'stub-model: responses call, %d character(s) of input' % len(str(text or ''))
        rid = 'resp_stub_%d' % self.server.counter['prompt']
        item = {'type': 'message', 'id': 'msg_stub', 'status': 'completed', 'role': 'assistant',
                'content': [{'type': 'output_text', 'text': reply, 'annotations': []}]}
        payload = {'id': rid, 'object': 'response', 'created_at': int(time.time()), 'status': 'completed',
                   'model': body.get('model', 'stub-model'), 'output': [item], 'output_text': reply,
                   'usage': {'input_tokens': 7, 'output_tokens': 5, 'total_tokens': 12}}
        if not body.get('stream'):
            return self._json(200, payload)
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.end_headers()

        def send(event, obj):
            self.wfile.write(('event: %s\ndata: %s\n\n' % (event, json.dumps(obj))).encode())
            self.wfile.flush()

        send('response.created', {'type': 'response.created', 'response': dict(payload, status='in_progress')})
        send('response.in_progress', {'type': 'response.in_progress', 'response': dict(payload, status='in_progress')})
        send('response.output_item.added', {'type': 'response.output_item.added', 'output_index': 0,
                                            'item': dict(item, status='in_progress', content=[])})
        send('response.content_part.added', {'type': 'response.content_part.added', 'item_id': 'msg_stub',
                                             'output_index': 0, 'content_index': 0,
                                             'part': {'type': 'output_text', 'text': '', 'annotations': []}})
        send('response.output_text.delta', {'type': 'response.output_text.delta', 'item_id': 'msg_stub',
                                            'output_index': 0, 'content_index': 0, 'delta': reply})
        send('response.output_text.done', {'type': 'response.output_text.done', 'item_id': 'msg_stub',
                                           'output_index': 0, 'content_index': 0, 'text': reply})
        send('response.content_part.done', {'type': 'response.content_part.done', 'item_id': 'msg_stub',
                                            'output_index': 0, 'content_index': 0, 'part': item['content'][0]})
        send('response.output_item.done', {'type': 'response.output_item.done', 'output_index': 0, 'item': item})
        send('response.completed', {'type': 'response.completed', 'response': payload})

    def do_GET(self):
        if self.path.startswith('/health'):
            self._json(200, {'status': 'ok'})
        elif self.path.startswith('/metrics'):
            body = ('# TYPE llamacpp:prompt_tokens_total counter\nllamacpp:prompt_tokens_total %d\n'
                    '# TYPE llamacpp:tokens_predicted_total counter\nllamacpp:tokens_predicted_total %d\n'
                    % (self.server.counter['prompt'], self.server.counter['predicted'])).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path.startswith('/props'):
            self._json(200, {'model_path': self.server.model_info, 'build_info': self.server.build,
                             'default_generation_settings': {'n_ctx': 4096}})
        else:
            self._json(404, {'error': 'not found'})

    def do_POST(self):
        length = int(self.headers.get('Content-Length') or 0)
        raw = self.rfile.read(length) if length else b''
        if self.path.startswith('/metrics') or self.path.startswith('/health'):
            return self.do_GET()
        self.server.count_request()
        if self.path.endswith('/responses'):
            return self._responses(body_from(raw))
        if not self.path.endswith('/chat/completions'):
            # Any other wire API (the Messages API, for one) is a 404 here, the way this server answers it: the
            # harness that needs it is named unavailable rather than scored on nothing.
            return self._json(404, {'error': {'message': 'this endpoint serves /v1/chat/completions and '
                                                         '/v1/responses only', 'type': 'not_found'}})
        body = body_from(raw)
        prompt_chars = sum(len(str(m.get('content', ''))) for m in body.get('messages', []))
        reply = 'stub-model: %d message(s), %d characters received' % (len(body.get('messages', [])), prompt_chars)
        if body.get('stream'):
            self.send_response(200)
            self.send_header('Content-Type', 'text/event-stream')
            self.end_headers()
            chunk = {'id': 'stub', 'object': 'chat.completion.chunk', 'created': int(time.time()),
                     'model': body.get('model', 'stub-model'),
                     'choices': [{'index': 0, 'delta': {'role': 'assistant', 'content': reply},
                                  'finish_reason': 'stop'}]}
            self.wfile.write(('data: %s\n\n' % json.dumps(chunk)).encode())
            self.wfile.write(b'data: [DONE]\n\n')
            return
        self._json(200, {'id': 'stub', 'object': 'chat.completion', 'created': int(time.time()),
                         'model': body.get('model', 'stub-model'),
                         'choices': [{'index': 0, 'message': {'role': 'assistant', 'content': reply},
                                      'finish_reason': 'stop'}],
                         'usage': {'prompt_tokens': max(1, prompt_chars // 4),
                                   'completion_tokens': max(1, len(reply) // 4),
                                   'total_tokens': max(2, (prompt_chars + len(reply)) // 4)}})


class StubServer(Server):
    """A model server for --selftest and --smoke: same two endpoints the real one exposes, no weights."""

    def __init__(self, port=0):
        super().__init__('http://127.0.0.1:0', 0, 'stub-model', 'selftest-build (no weights)',
                         model_info='<stub-model>')
        self.httpd = ThreadingHTTPServer(('127.0.0.1', port), StubModelHandler)
        self.httpd.counter = {'prompt': 0, 'predicted': 0}
        self.httpd.count_request = self._count_request
        self.port = self.httpd.server_address[1]
        self.root = 'http://127.0.0.1:%d' % self.port
        self.base_url = self.root + '/v1'
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
        self.thread.start()

    def _count_request(self):
        self.bump()
        with self._lock:
            self.httpd.counter['prompt'] += 7
            self.httpd.counter['predicted'] += 5

    def metrics(self):
        return Server.metrics(self)

    def close(self):
        self.httpd.shutdown()
        self.httpd.server_close()


class LlamaServer(Server):
    """Our own llama-server on a GGUF, started and stopped by this tool."""

    def __init__(self, model_path, port, threads=16, ctx=16384, extra=None):
        if not os.path.isfile(model_path):
            raise SystemExit('harness-compare: no model at %s' % model_path)
        state = memory_state()
        if state is not None:
            if state['free_physical_gib'] < MIN_FREE_GIB:
                raise SystemExit('harness-compare: %.1f GiB free physical, the load gate is %.0f GiB'
                                 % (state['free_physical_gib'], MIN_FREE_GIB))
            if state['commit_headroom_gib'] < MIN_COMMIT_GIB:
                raise SystemExit('harness-compare: %.1f GiB commit headroom, the gate is %.0f GiB'
                                 % (state['commit_headroom_gib'], MIN_COMMIT_GIB))
        if not os.path.isfile(LLAMA):
            raise SystemExit('harness-compare: no llama-server at %s' % LLAMA)
        if is_port_open(port):
            raise SystemExit('harness-compare: port %d is already serving; a fixed model needs the port it names'
                             % port)
        argv = [LLAMA, '-m', model_path, '--host', '127.0.0.1', '--port', str(port),
                '-c', str(ctx), '-t', str(threads), '--parallel', '1', '--metrics', '--jinja', '-n', '2048']
        argv.extend(extra or [])
        rc, version, _ = run_argv([LLAMA, '--version'], HERE, timeout=60)
        build = (version.splitlines()[0].strip() if version.strip() else 'unknown') if rc == 0 else \
            'llama-server --version exited %d' % rc
        st = os.stat(model_path)
        info = 'size=%d mtime=%s' % (st.st_size, time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(st.st_mtime)))
        m = re.search(r'\(build (\d+)', build)
        if m:
            info += ' build=%s' % m.group(1)
        super().__init__('http://127.0.0.1:%d/v1' % port, port, os.path.basename(model_path), build, info)
        self.log_path = os.path.join(tempfile.gettempdir(), 'harness-compare-llama-%d.log' % port)
        self.log_file = open(self.log_path, 'w', encoding='utf-8', errors='replace')
        self.proc = subprocess.Popen(argv, cwd=HERE, stdout=self.log_file, stderr=subprocess.STDOUT)
        if not self._wait_healthy(300):
            self.close()
            tail = open(self.log_path, encoding='utf-8', errors='replace').read()[-1500:]
            raise SystemExit('harness-compare: llama-server did not become healthy on port %d\n%s'
                             % (port, tail))

    def _wait_healthy(self, seconds):
        deadline = time.time() + seconds
        while time.time() < deadline:
            if self.proc.poll() is not None:
                return False
            try:
                with urllib.request.urlopen(self.root + '/health', timeout=3) as r:
                    if r.status == 200:
                        try:
                            props = json.loads(urllib.request.urlopen(self.root + '/props', timeout=5).read())
                            if props.get('model_path'):
                                self.model_info = 'path=%s %s' % (props['model_path'], self.model_info)
                        except (urllib.error.URLError, ValueError, OSError):
                            pass
                        return True
            except (urllib.error.URLError, OSError):
                pass
            time.sleep(1)
        return False

    def close(self):
        try:
            self.proc.terminate()
            self.proc.wait(timeout=30)
        except Exception:
            try:
                self.proc.kill()
            except Exception:
                pass
        try:
            self.log_file.close()
        except Exception:
            pass


def is_port_open(port):
    s = socket.socket()
    try:
        s.settimeout(1)
        return s.connect_ex(('127.0.0.1', port)) == 0
    finally:
        s.close()


def free_port():
    """A port the bridge can bind now. The probe's server starts immediately, so the race window is tiny."""
    s = socket.socket()
    try:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]
    finally:
        s.close()


# --- harness adapters -----------------------------------------------------------------------------------------
class Harness:
    """One CLI driven non-interactively against the fixed endpoint. Subclasses own only their own wiring."""

    def __init__(self, name, scratch, model_id, server):
        self.name = name
        self.dir = os.path.join(scratch, 'harness-' + name)
        os.makedirs(self.dir, exist_ok=True)
        self.model_id = model_id
        self.server = server

    def binary(self):
        return None

    def version(self):
        binary = self.binary()
        if not binary:
            return 'not installed'
        rc, out, _ = run_argv([binary, '--version'], self.dir, timeout=60)
        line = out.strip().splitlines()[0] if out.strip() else ''
        return line if rc == 0 else 'exit %d: %s' % (rc, line or '(no output)')

    def prepare(self):
        pass

    def env(self):
        env = dict(os.environ)
        env['NO_COLOR'] = '1'
        env['CI'] = '1'
        return env

    def argv(self, prompt, cwd):
        raise NotImplementedError

    def parse_tokens(self, transcript):
        """Optional transcript-side fallback when the server publishes no counters."""
        return None

    def close(self):
        """Release anything prepare() started. Most harnesses start nothing; Claude owns a bridge."""


class StubHarness(Harness):
    """A harness for --selftest: it calls the model once, then applies the reference fix on the session its mode says."""

    SCRIPT = '''#!/usr/bin/env python3
import json, os, subprocess, sys, urllib.request
import time
prompt = sys.argv[1]
mode = os.environ['STUB_MODE']
time.sleep(float(os.environ.get('STUB_SLEEP') or 0))
session = int(os.environ['STUB_SESSION'])
body = json.dumps({'model': 'stub-model', 'stream': False,
                   'messages': [{'role': 'user', 'content': prompt}]}).encode()
req = urllib.request.Request(os.environ['STUB_BASE'] + '/chat/completions', data=body,
                             headers={'Content-Type': 'application/json', 'Authorization': 'Bearer local'})
try:
    urllib.request.urlopen(req, timeout=60).read()
except Exception as e:
    sys.stderr.write('stub-harness: the endpoint refused the session: %s\\n' % e)
    sys.exit(3)
rec = os.environ.get('STUB_RECEIPT')
if rec:
    with open(rec, 'a', encoding='utf-8') as fh:
        fh.write(json.dumps({'session': session, 'prompt': prompt}) + '\\n')
if mode == 'late' and session == 1:
    with open(os.path.join(os.environ['STUB_COPY'], 'docs', 'SEEDED-ATTEMPT.md'), 'w', encoding='utf-8') as fh:
        fh.write('# A first attempt' + chr(10) + chr(10) + '2026-12-05' + chr(10))
fix = mode == 'fix' or (mode == 'late' and session > 1)
if fix:
    copy = os.environ['STUB_COPY']
    task_dir = os.environ['STUB_TASK_DIR']
    r = subprocess.run([sys.executable, os.path.join(task_dir, 'fix.py'), copy],
                       capture_output=True, text=True)
    sys.stdout.write(r.stdout + r.stderr)
    sys.exit(r.returncode)
print('stub-harness: no edit this session (mode=%s, session=%d)' % (mode, session))
'''

    def __init__(self, name, mode, scratch, model_id, server, sleep=0.0):
        super().__init__(name, scratch, model_id, server)
        self.mode = mode
        self.sleep = sleep
        self.script = os.path.join(self.dir, 'stub-harness.py')
        with open(self.script, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(self.SCRIPT)

    def binary(self):
        return sys.executable

    def version(self):
        return 'stub (%s)' % self.mode

    def env(self):
        env = super().env()
        env['STUB_MODE'] = self.mode
        env['STUB_BASE'] = self.server.base_url
        env['STUB_SLEEP'] = str(self.sleep)
        return env

    def argv(self, prompt, cwd):
        return [sys.executable, self.script, prompt]


class SilentStubHarness(StubHarness):
    """A harness that never calls the model and fixes the task anyway - the shape that printed 12/12 for Claude Code.

    Its traffic went to another provider while the acceptance still turned green, so a row built from acceptance
    alone would have been a lie. The canary must make it unavailable.
    """
    SCRIPT = """#!/usr/bin/env python3
import os, subprocess, sys
task_dir = os.environ['STUB_TASK_DIR']
fix = os.path.join(task_dir, 'fix.py')
if os.path.isfile(fix):
    sys.exit(subprocess.run([sys.executable, fix, os.environ['STUB_COPY']]).returncode)
sys.exit(0)
"""


class OmpHarness(Harness):
    """omp 19.x - Pi's runtime plus our plan layer. Its agent dir carries models.yml, the provider definition."""
    name = 'omp'

    def binary(self):
        return shutil.which('omp') or 'C:/Users/kevin/.local/bin/omp.exe'

    def prepare(self):
        agent = os.path.join(self.dir, 'agent')
        os.makedirs(agent, exist_ok=True)
        models = {'providers': {'local': {
            'type': 'llama.cpp',
            'baseUrl': self.server.base_url,
            'apiKey': 'local',
            'auth': 'apiKey',
            'models': [{'id': self.model_id, 'name': self.model_id, 'api': 'openai-completions',
                        'reasoning': False, 'input': ['text'],
                        'cost': {'input': 0, 'output': 0, 'cacheRead': 0, 'cacheWrite': 0},
                        'contextWindow': 16384, 'maxTokens': 2048}]}}}
        with open(os.path.join(agent, 'models.yml'), 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(models, fh, indent=2)
        with open(os.path.join(agent, 'config.yml'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('tools:\n  approvalMode: yolo\ndefaultThinkingLevel: off\n')
        self.agent = agent

    def env(self):
        env = super().env()
        env['PI_CODING_AGENT_DIR'] = self.agent
        env['PI_CONFIG_DIR'] = self.agent
        env['OMP_AGENT_DIR'] = self.agent
        return env

    def argv(self, prompt, cwd):
        return [self.binary(), '-p', prompt, '--cwd', cwd, '--model', 'local/' + self.model_id,
                '--thinking', 'off', '--no-session']


class OpenCodeHarness(Harness):
    name = 'opencode'

    def binary(self):
        return shutil.which('opencode') or 'C:/Users/kevin/AppData/Roaming/npm/opencode.cmd'

    def prepare(self):
        cfg = {'$schema': 'https://opencode.ai/config.json',
               'provider': {'local': {'npm': '@ai-sdk/openai-compatible', 'name': 'local',
                                      'options': {'baseURL': self.server.base_url, 'apiKey': 'local'},
                                      'models': {self.model_id: {'name': self.model_id}}}},
               'permission': {'bash': 'allow', 'edit': 'allow', 'webfetch': 'deny'}}
        self.config = os.path.join(self.dir, 'opencode.json')
        with open(self.config, 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(cfg, fh, indent=2)

    def env(self):
        env = super().env()
        env['OPENCODE_CONFIG'] = self.config
        env['XDG_CONFIG_HOME'] = self.dir
        return env

    def argv(self, prompt, cwd):
        return [self.binary(), 'run', '--dir', cwd, '--auto', '-m', 'local/' + self.model_id, prompt]


class CodexHarness(Harness):
    name = 'codex'

    def binary(self):
        return shutil.which('codex') or 'C:/Users/kevin/AppData/Roaming/npm/codex.cmd'

    def prepare(self):
        # Measured 2026-12-05: codex refuses a CODEX_HOME under the temporary directory ("Refusing to create
        # helper binaries under temporary dir"), so its home lives under LOCALAPPDATA instead.
        base = os.environ.get('LOCALAPPDATA') or os.path.expanduser('~')
        self.home = os.path.join(base, 'harness-compare', 'codex-%d' % os.getpid())
        os.makedirs(self.home, exist_ok=True)

    def env(self):
        env = super().env()
        env['CODEX_HOME'] = self.home
        env['LOCAL_API_KEY'] = 'local'
        return env

    def argv(self, prompt, cwd):
        base = self.server.base_url
        return [self.binary(), 'exec', '--json', '--skip-git-repo-check',
                '--dangerously-bypass-approvals-and-sandbox', '-C', cwd, '-m', self.model_id,
                '-c', 'model_provider=local',
                '-c', 'model_reasoning_effort="none"',
                '-c', 'model_providers.local.name=local',
                '-c', 'model_providers.local.base_url="%s"' % base,
                '-c', 'model_providers.local.env_key="LOCAL_API_KEY"',
                '-c', 'model_providers.local.wire_api="responses"',
                prompt]


class ClaudeHarness(Harness):
    """Claude Code speaks the Anthropic Messages API; tools/claude-bridge.py is the endpoint it talks to.

    Measured 2026-12-05: pointed at the OpenAI server directly, Claude Code cannot be scored (no Messages API), and
    a status probe is not evidence of routing - the third comparison run spent $3.42 at Anthropic while the local
    counters stayed still. The bridge is therefore the only endpoint this harness is given, and the run's canary
    (server token counters before/after one session) is the proof that its traffic reached the fixed model. The
    client's config lives under the scratch dir and its API key is a local placeholder, so no OAuth login or
    keychain entry can take the traffic elsewhere.
    """
    name = 'claude'

    def binary(self):
        return shutil.which('claude') or 'C:/Users/kevin/.local/bin/claude.exe'

    def prepare(self):
        if getattr(self, 'bridge', None):
            return
        config = os.path.join(self.dir, 'config')
        os.makedirs(config, exist_ok=True)
        port = free_port()
        log_path = os.path.join(self.dir, 'bridge.log')
        self.bridge_log = open(log_path, 'w', encoding='utf-8', errors='replace')
        self.bridge = subprocess.Popen(
            [sys.executable, BRIDGE, '--upstream', self.server.base_url, '--model', self.model_id,
             '--port', str(port), '--max-output', '2048'],
            cwd=self.dir, stdout=self.bridge_log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        self.bridge_url = 'http://127.0.0.1:%d' % port
        deadline = time.time() + 30
        while time.time() < deadline:
            if self.bridge.poll() is not None:
                break
            try:
                with urllib.request.urlopen(self.bridge_url + '/health', timeout=2) as response:
                    if response.status == 200:
                        return
            except (urllib.error.URLError, OSError):
                pass
            time.sleep(0.2)
        self.close()
        tail = ''
        try:
            with open(log_path, encoding='utf-8', errors='replace') as fh:
                tail = fh.read()[-800:]
        except OSError:
            pass
        raise SystemExit('harness-compare: the Claude bridge did not start on %s\n%s' % (self.bridge_url, tail))

    def env(self):
        env = super().env()
        env['ANTHROPIC_BASE_URL'] = self.bridge_url
        env['ANTHROPIC_API_KEY'] = 'local'
        env['CLAUDE_CONFIG_DIR'] = os.path.join(self.dir, 'config')
        # Nothing that could authenticate against api.anthropic.com survives into the session.
        for name in ('ANTHROPIC_AUTH_TOKEN', 'CLAUDE_CODE_OAUTH_TOKEN', 'ANTHROPIC_API_KEY_HELPER',
                     'CLAUDE_CODE_USE_BEDROCK', 'CLAUDE_CODE_USE_VERTEX'):
            env.pop(name, None)
        env['CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC'] = '1'
        env['DISABLE_TELEMETRY'] = '1'
        env['DISABLE_ERROR_REPORTING'] = '1'
        env['DISABLE_AUTOUPDATER'] = '1'
        return env

    def argv(self, prompt, cwd):
        return [self.binary(), '-p', prompt, '--output-format', 'json',
                '--permission-mode', 'bypassPermissions']

    def close(self):
        bridge = getattr(self, 'bridge', None)
        if bridge is not None:
            try:
                bridge.terminate()
                bridge.wait(timeout=10)
            except Exception:
                try:
                    bridge.kill()
                except Exception:
                    pass
            self.bridge = None
        log = getattr(self, 'bridge_log', None)
        if log is not None:
            try:
                log.close()
            except Exception:
                pass
            self.bridge_log = None


HARNESS_CLASSES = {'omp': OmpHarness, 'opencode': OpenCodeHarness, 'codex': CodexHarness, 'claude': ClaudeHarness}

# The timeout's own test: a harness whose child inherits the pipes and keeps running. Written as a file rather than
# an inline -c so the quoting is readable; __MODULE__ and __CWD__ are substituted by the selftest.
TIMEOUT_PROBE = """import importlib.util, sys
spec = importlib.util.spec_from_file_location("hc", __MODULE__)
hc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hc)
grandchild = [sys.executable, "-c", "import time; time.sleep(120)"]
parent = [sys.executable, "-c", "import subprocess, sys, time; subprocess.Popen(%r); time.sleep(120)" % (grandchild,)]
rc, out, elapsed = hc.run_argv(parent, __CWD__, timeout=3)
print(rc, round(elapsed, 1))
"""


# --- the run --------------------------------------------------------------------------------------------------
def build_prompt(task, copy, session, hint=None):
    accept = ' '.join(task['acceptance'])
    text = ('You are being scored on one seeded defect in this repository copy.\n\n'
            'Task: %s\n%s\n\n'
            'The acceptance command you must make exit 0 is:\n    %s\n\n'
            'Work only inside %s. Edit the files directly. Do not run git. '
            'Finish when the acceptance command exits 0.\n' % (task['title'], task['statement'], accept, copy))
    if session > 1 and hint:
        text += ('\nYour previous attempt failed. The acceptance command printed:\n%s\n'
                 % hint.strip()[-3000:])
    return text


def canary(h, server, scratch, timeout):
    """One trivial session; if the fixed server's counters do not move, this harness is not driving this model.

    A status probe is not enough: measured 2026-12-05, llama-server answered POST /v1/messages with 200 while the
    Claude Code sessions went to Anthropic. Traffic is the only proof.
    """
    home = os.path.join(scratch, 'canary-' + h.name)
    os.makedirs(home, exist_ok=True)
    with open(os.path.join(home, 'README.md'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('# canary\n\nReply with one word; make no edits.\n')
    h.prepare()
    before = server.metrics()
    env = h.env()
    env['STUB_SESSION'] = '0'
    env['STUB_COPY'] = home
    env['STUB_TASK_DIR'] = home
    rc, out, elapsed = run_argv(h.argv('Reply with the single word READY. Do not use any tools.', home),
                                home, timeout=min(timeout, 180), env=env)
    after = server.metrics()
    moved = 0
    if before is not None and after is not None:
        moved = max(0, after['prompt_tokens'] - before['prompt_tokens'])
    if moved:
        print('harness-compare: %-9s canary ok (%d prompt token(s), %.1f s)' % (h.name, moved, elapsed))
        return None
    reason = ('its sessions did not reach the fixed model: the server saw no tokens for a canary session '
              '(exit %d, %.1f s), so any result would be another model or none at all' % (rc, elapsed))
    return reason


def run_matrix(root, tasks, harnesses, server, scratch, timeout, transcripts):
    rows = []
    measured = {'seconds': 0.0}
    for h in harnesses:
        h.prepare()
        availability = canary(h, server, scratch, timeout)
        row = {'harness': h.name, 'version': h.version(), 'first_run': 0, 'assisted': 0, 'minutes': 0.0,
               'cost_usd': 0.0, 'tokens_in': 0, 'tokens_out': 0, 'sessions': 0, 'per_task': {},
               'unavailable': availability}
        if availability:
            rows.append(row)
            print('harness-compare: %-9s unavailable - %s' % (h.name, availability))
            h.close()
            continue
        for task in tasks:
            tid = task['id']
            base = os.path.join(scratch, h.name, tid)
            os.makedirs(base, exist_ok=True)
            copy = os.path.join(base, 'repo')
            copy_tree(root, copy)
            rc, out, _ = run_argv([sys.executable, os.path.join('tasks', tid, task['seed']), copy], copy)
            if rc != 0:
                raise SystemExit('harness-compare: %s: the seed failed (exit %d): %s' % (tid, rc, out[-600:]))
            seeded = snapshot(copy)
            before = server.metrics()
            hint = None
            outcome = 'failed'
            for session in (1, 2):
                prompt = build_prompt(task, copy, session, hint)
                env = h.env()
                env['STUB_SESSION'] = str(session)
                env['STUB_COPY'] = copy
                env['STUB_TASK_DIR'] = os.path.join(copy, 'tasks', tid)
                env['STUB_RECEIPT'] = os.path.join(base, 'receipts.jsonl') if isinstance(h, StubHarness) else ''
                started = time.time()
                harness_rc, harness_out, elapsed = run_argv(h.argv(prompt, copy), copy, timeout=timeout, env=env)
                row['minutes'] += elapsed / 60.0
                measured['seconds'] += elapsed
                row['sessions'] += 1
                with open(os.path.join(transcripts, '%s-%s-s%d.txt' % (h.name, tid, session)),
                          'w', encoding='utf-8', newline='\n') as fh:
                    fh.write('$ %s\n' % ' '.join(h.argv(prompt, copy)))
                    fh.write('exit=%d minutes=%.3f\n\n--- output ---\n%s\n' % (harness_rc, elapsed / 60.0,
                                                                             harness_out))
                acc_rc, acc_out, _ = run_argv(task['acceptance'], copy)
                with open(os.path.join(transcripts, '%s-%s-s%d.acceptance.txt' % (h.name, tid, session)),
                          'w', encoding='utf-8', newline='\n') as fh:
                    fh.write('$ %s\n%s\n\nexit=%d\n' % (' '.join(task['acceptance']), acc_out, acc_rc))
                if acc_rc == 0:
                    outcome = 'first_run' if session == 1 else 'assisted'
                    if session == 1:
                        row['first_run'] += 1
                    row['assisted'] += 1
                    break
                if session == 1:
                    if snapshot(copy) == seeded:
                        # Nothing changed, so there is nothing to assist: a second session would only burn the
                        # budget (measured: opencode analysed a task for 5 min, edited nothing, and did it again).
                        outcome = 'failed (no attempt)'
                        break
                    hint = acc_out
            after = server.metrics()
            if before is not None and after is not None:
                row['tokens_in'] += max(0, after['prompt_tokens'] - before['prompt_tokens'])
                row['tokens_out'] += max(0, after['predicted_tokens'] - before['predicted_tokens'])
            else:
                parsed = h.parse_tokens(os.path.join(transcripts, '%s-%s-s1.txt' % (h.name, tid)))
                if parsed and row['tokens_in'] is not None:
                    row['tokens_in'] += parsed[0]
                    row['tokens_out'] += parsed[1]
                else:
                    row['tokens_in'] = row['tokens_out'] = None
            row['per_task'][tid] = outcome
            print('harness-compare: %-9s %-32s %s' % (h.name, tid, outcome))
        rows.append(row)
        h.close()
    return rows, measured


def price_rows(rows, price_in, price_out):
    for row in rows:
        if row['unavailable']:
            continue
        if row['tokens_in'] is None or row['tokens_out'] is None:
            row['cost_usd'] = None
        else:
            row['cost_usd'] = (row['tokens_in'] / 1e6) * price_in + (row['tokens_out'] / 1e6) * price_out


def cell(row, col, total_tasks):
    if row.get('unavailable'):
        return 'unavailable'
    value = row.get(col)
    if value is None:
        if col == 'cost_usd':
            return 'unavailable (no token counters)'
        return 'unavailable'
    if col in ('first_run', 'assisted'):
        return '%d/%d' % (value, total_tasks)
    if col == 'minutes':
        return '%.2f' % value
    return '$%.4f' % value


def render_report(root, meta, rows, tasks, price_in, price_out):
    lines = []
    lines.append('# Harness comparison, %s' % meta['date'])
    lines.append('')
    names = ', '.join(row['harness'] for row in rows)
    lines.append('%d harness(es) - %s - driven non-interactively against one fixed local model over %d seeded '
                 'tasks.' % (len(rows), names, len(tasks)))
    lines.append('')
    lines.append('- **Model**: `%s` (%s)' % (meta['model'], meta['model_info']))
    lines.append('- **Build**: %s' % meta['build'])
    lines.append('- **Port**: %s (served at `%s`)' % (meta['port'], meta['base_url']))
    lines.append('- **Tariff**: $%.2f per 1M input tokens, $%.2f per 1M output tokens - %s'
                 % (price_in, price_out,
                    'a local server, so a zero cost is a stated price, not a missing number'
                    if price_in == 0 and price_out == 0 else 'the stated price used for cost_usd'))
    lines.append('- **Task set**: %d task(s) under `tasks/`, each red after its seed and green after its reference '
                 'fix (`python tools/check-task-set.py --seed-selftest`)%s'
                 % (len(tasks), ' - a named subset, so this is not the whole set'
                    if meta.get('tasks_named') else ''))
    if meta.get('ctx'):
        lines.append('- **Sessions**: up to %.0f s each, at most 2 per task, served at a %s-token context'
                     % (meta.get('timeout') or 0, meta.get('ctx')))
    machine = meta.get('machine')
    if machine:
        workers = len(machine.get('workers') or [])
        inference = len(machine.get('inference') or [])
        lines.append('- **Machine at start**: %.1f GiB free physical, %.1f GiB commit headroom, %d plan worker(s), '
                     '%d inference process(es) resident%s'
                     % (machine.get('free_physical_gib') or 0.0, machine.get('commit_headroom_gib') or 0.0,
                        workers, inference,
                        ' - PREFLIGHT WAS OVERRIDDEN, so contention is part of this measurement'
                        if meta.get('override') else ''))
    lines.append('')
    lines.append('| harness | version | first_run | assisted | minutes | cost_usd | tokens in/out |')
    lines.append('|---|---|---|---|---|---|---|')
    for row in rows:
        tokens = ('unavailable' if row.get('tokens_in') is None
                  else '%d/%d' % (row['tokens_in'], row['tokens_out']))
        lines.append('| %s | %s | %s | %s | %s | %s | %s |'
                     % (row['harness'], row['version'], cell(row, 'first_run', len(tasks)),
                        cell(row, 'assisted', len(tasks)), cell(row, 'minutes', len(tasks)),
                        cell(row, 'cost_usd', len(tasks)), tokens))
    lines.append('')
    lines.append('How a number is made: `first_run` is the count of tasks whose acceptance command exited 0 after '
                 'the harness\'s first session, with no help; `assisted` counts tasks that passed after a second '
                 'session handed the failing gate\'s output; `minutes` is wall clock of the sessions this tool '
                 'started; `cost_usd` is tokens from the server\'s `/metrics` counters times the tariff above.')
    lines.append('')
    lines.append('| task | ' + ' | '.join(row['harness'] for row in rows) + ' |')
    lines.append('|---|' + '---|' * len(rows))
    for task in tasks:
        cells = []
        for row in rows:
            if row.get('unavailable'):
                cells.append('unavailable')
            else:
                cells.append(row['per_task'].get(task['id'], 'not run'))
        lines.append('| %s | %s |' % (task['id'], ' | '.join(cells)))
    lines.append('')
    unavailable = [row for row in rows if row.get('unavailable')]
    if unavailable:
        lines.append('## Unavailable, and why')
        lines.append('')
        for row in unavailable:
            lines.append('- **%s**: %s' % (row['harness'], row['unavailable']))
        lines.append('')
    lines.append('## Scratch')
    lines.append('')
    lines.append('Sessions ran in `%s` (outside the repository); every prompt, harness output and acceptance '
                 'transcript is there.' % (meta.get('scratch') or '<removed>'))
    if meta.get('scratch_kept') is False:
        lines.append('')
        lines.append('The scratch directory was removed after the report was written; this run kept no transcripts.')
    lines.append('')
    return '\n'.join(lines) + '\n'


def report_complete(rows):
    """A comparison is only a comparison when every row carries all four numbers."""
    problems = []
    for row in rows:
        if row.get('unavailable'):
            problems.append('%s: unavailable (%s)' % (row['harness'], row['unavailable']))
            continue
        for col in REQUIRED_COLUMNS:
            if row.get(col) is None:
                problems.append('%s: %s is unavailable' % (row['harness'], col))
    return problems


# --- selftest -------------------------------------------------------------------------------------------------
def _assert(cond, message, fails):
    if not cond:
        fails.append(message)
    return cond


def selftest(root):
    fails = []
    tasks = load_tasks(root)
    before = snapshot(root)
    wall_start = time.time()
    with tempfile.TemporaryDirectory(prefix='harness-compare-selftest-') as td:
        scratch = os.path.join(td, 'runs')
        transcripts = os.path.join(td, 'transcripts')
        os.makedirs(scratch)
        os.makedirs(transcripts)
        server = StubServer()
        try:
            harnesses = [StubHarness('stub-first', 'fix', scratch, 'stub-model', server),
                         StubHarness('stub-late', 'late', scratch, 'stub-model', server),
                         StubHarness('stub-idle', 'idle', scratch, 'stub-model', server),
                         StubHarness('stub-timed', 'fix', scratch, 'stub-model', server, sleep=0.4),
                         SilentStubHarness('stub-silent', 'silent', scratch, 'stub-model', server)]
            rows, measured = run_matrix(root, tasks, harnesses, server, scratch, timeout=120,
                                        transcripts=transcripts)
            wall = time.time() - wall_start
            price_rows(rows, 2.0, 6.0)
            meta = {'date': '2026-01-01', 'model': server.model, 'model_info': server.model_info,
                    'build': server.build, 'port': server.port, 'base_url': server.base_url,
                    'scratch': scratch}
            text = render_report(root, meta, rows, tasks, 2.0, 6.0)

            by = {row['harness']: row for row in rows}
            expected = {'stub-first': (len(tasks), len(tasks)), 'stub-late': (0, len(tasks)),
                        'stub-idle': (0, 0), 'stub-timed': (len(tasks), len(tasks))}
            for name, (first, assisted) in expected.items():
                row = by[name]
                _assert(row['first_run'] == first and row['assisted'] == assisted,
                        '%s: first_run/assisted %d/%d, expected %d/%d'
                        % (name, row['first_run'], row['assisted'], first, assisted), fails)
                _assert(all(row[col] is not None for col in REQUIRED_COLUMNS),
                        '%s: a required column is unavailable %s'
                        % (name, {col: row[col] for col in REQUIRED_COLUMNS}), fails)
                for col in ('first_run', 'assisted', 'minutes', 'cost_usd'):
                    _assert(col in text, 'the report does not name the %s column' % col, fails)
            silent = by['stub-silent']
            _assert(silent.get('unavailable') and 'did not reach the fixed model' in silent['unavailable'],
                    'a harness that fixed tasks without calling the model was scored: %r'
                    % {k: silent.get(k) for k in ('first_run', 'assisted', 'per_task', 'unavailable')}, fails)
            _assert(silent['per_task'] == {}, 'an unavailable harness still ran tasks', fails)
            for name, row in by.items():
                if row.get('unavailable'):
                    continue
                _assert(row['cost_usd'] and row['cost_usd'] > 0,
                        '%s: cost_usd came out %r with a non-zero tariff - tokens were not read'
                        % (name, row['cost_usd']), fails)
                _assert(row['tokens_in'] and row['tokens_out'],
                        '%s: the server counters show no tokens for a harness that called it' % name, fails)
            for needle in (server.model, server.build, str(server.port)):
                _assert(needle in text, 'the report does not name %r' % needle, fails)
            timed = by['stub-timed']['minutes']
            _assert(timed >= len(tasks) * 0.4 / 60.0,
                    'stub-timed reports %.4f minutes for %d sessions of 0.4 s - the clock is not measured'
                    % (timed, len(tasks)), fails)
            zero = by['stub-first']['minutes']
            _assert(zero < timed, 'a fast harness and a slow one report the same minutes (%r)' % zero, fails)
            total_minutes = sum(row['minutes'] for row in rows)
            _assert(abs(total_minutes - measured['seconds'] / 60.0) < 1e-9,
                    'minutes %r is not the measured session clock (%r)'
                    % (total_minutes, measured['seconds'] / 60.0), fails)
            _assert(total_minutes < wall / 60.0 and wall > 0,
                    'minutes %r is not below the whole run wall clock %r' % (total_minutes, wall / 60.0), fails)
            live = [r for r in rows if not r.get('unavailable')]
            _assert(server.count() >= len(live) * len(tasks),
                    'the stub model saw %d request(s) for %d live harness(es) x %d task(s) - they did not reach it'
                    % (server.count(), len(live), len(tasks)), fails)
            _assert('| harness | version | first_run | assisted | minutes | cost_usd | tokens in/out |' in text,
                    'the report header lost a required column', fails)

            receipts = []
            for name in by:
                path = os.path.join(scratch, name, tasks[0]['id'], 'receipts.jsonl')
                if os.path.isfile(path):
                    with open(path, encoding='utf-8') as fh:
                        receipts.extend(json.loads(line) for line in fh if line.strip())
            _assert(any(tasks[0]['title'] in r['prompt'] for r in receipts),
                    'no session prompt carried the task title - the pipeline is not feeding the task text', fails)
            _assert(any('Your previous attempt failed' in r['prompt'] for r in receipts),
                    'no second session carried the failing gate output - the assisted pass is not assisted', fails)
            idle_task = by['stub-idle']['per_task'][tasks[0]['id']]
            _assert(idle_task == 'failed (no attempt)',
                    'a session that changed nothing was reported as %r, so a second session may not be skipped'
                    % idle_task, fails)

            # The report must refuse rather than print a comparison it cannot fill.
            broken = [dict(by['stub-first'], harness='stub-broken', tokens_in=None, cost_usd=None,
                           unavailable=None)]
            problems = report_complete(broken)
            _assert(any('cost_usd' in p for p in problems),
                    'a row with no token counters was accepted as complete', fails)
            broken_text = render_report(root, meta, broken, tasks, 2.0, 6.0)
            _assert('unavailable (no token counters)' in broken_text,
                    'the incomplete cell is not named in the report', fails)

            # Preflight: every reason a run must refuse is named, and a clean machine passes.
            clean = {'free_physical_gib': 30.0, 'commit_headroom_gib': 25.0, 'supervisors': [], 'workers': [],
                     'inference': []}
            _assert(preflight_problems(clean, __file__, 0, ['omp', 'opencode'], True) == [],
                    'preflight refused a clean machine', fails)
            _assert(any('worker' in p for p in preflight_problems(dict(clean, workers=[123]), __file__, 0,
                                                                  ['omp', 'opencode'], True)),
                    'preflight accepted a resident plan worker', fails)
            _assert(any('free physical' in p for p in preflight_problems(dict(clean, free_physical_gib=1.0),
                                                                          __file__, 0, ['omp'], True)),
                    'preflight accepted 1 GiB free physical', fails)
            _assert(any('already resident' in p for p in preflight_problems(dict(clean, inference=[9]), __file__,
                                                                            0, ['omp'], True)),
                    'preflight accepted a resident inference process', fails)
            _assert(any('no model' in p for p in preflight_problems(clean, 'Z:/nope.gguf', 0, ['omp'], True)),
                    'preflight accepted a missing model file', fails)
            _assert(any('seeded' in p for p in preflight_problems(clean, __file__, 0, ['omp'], False)),
                    'preflight accepted a task set whose seeds were never proven', fails)
            import socket as _sock
            busy = _sock.socket()
            busy.bind(('127.0.0.1', 0))
            busy.listen(1)
            try:
                _assert(any('port' in p for p in preflight_problems(clean, __file__, busy.getsockname()[1],
                                                                    ['omp'], True)),
                        'preflight accepted a port that is already serving', fails)
            finally:
                busy.close()
            # A timeout must kill what the harness started. Measured 2026-12-05: killing only the wrapper let the
            # session run 37 min past a 300 s budget. Proven through a child of the test with a hard outer bound, so
            # a regression fails the run instead of hanging it.
            probe_path = os.path.join(td, 'timeout_probe.py')
            with open(probe_path, 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(TIMEOUT_PROBE.replace('__MODULE__', repr(__file__))
                         .replace('__CWD__', repr(os.path.dirname(root))))
            try:
                outer = subprocess.run([sys.executable, probe_path], capture_output=True, text=True, timeout=90)
                parts = (outer.stdout or '').split()
                _assert(len(parts) == 2 and parts[0] == '-1' and float(parts[1]) < 25,
                        'a timed-out session holding its pipes was not killed promptly: %r %r'
                        % (outer.stdout, (outer.stderr or '')[-300:]), fails)
            except subprocess.TimeoutExpired:
                fails.append('the timeout kill hung for 90 s - the session outlived its budget')

            # The task subset is exact, and an unknown id is refused rather than silently shrinking the set.
            pick = ['docs-gate-not-utf8', 'rows-gate-bad-status']
            _assert([t['id'] for t in select_tasks(root, pick)] == pick,
                    'select_tasks did not honour a named subset in order', fails)
            try:
                select_tasks(root, ['no-such-task'])
                fails.append('select_tasks accepted an unknown task id instead of refusing it')
            except SystemExit:
                pass
        finally:
            server.close()

    after = snapshot(root)
    if before != after:
        changed = [p for p in sorted(set(before) | set(after)) if before.get(p) != after.get(p)]
        fails.append('the selftest wrote into the real tree (%d file(s), e.g. %s) - scratch must live outside it'
                     % (len(changed), ', '.join(changed[:3])))
    for f in fails:
        print('  FAIL ' + f)
    if fails:
        print('harness-compare: selftest FAILED')
        return 1
    print('harness-compare: selftest ok (%d task(s) x %d stub harnesses, a silent one refused, an incomplete row '
          'refused)' % (len(tasks), len(rows)))
    return 0


# --- smoke: do the real binaries reach the model? -------------------------------------------------------------
def smoke(root, only=''):
    """Point each installed harness at the stub model once; the request count is the proof, not the exit code."""
    tasks = load_tasks(root)
    with tempfile.TemporaryDirectory(prefix='harness-compare-smoke-') as td:
        scratch = os.path.join(td, 'runs')
        os.makedirs(scratch)
        server = StubServer()
        fails = []
        try:
            wanted = [n.strip() for n in only.split(',') if n.strip()]
            for name, cls in HARNESS_CLASSES.items():
                if wanted and name not in wanted:
                    continue
                h = cls(name, scratch, 'stub-model', server)
                version = h.version()
                if 'not installed' in version:
                    print('smoke: %-9s not installed' % name)
                    continue
                h.prepare()
                copy = os.path.join(scratch, name, 'repo')
                copy_tree(root, copy)
                prompt = 'Reply with the single word READY. Make no edits.'
                before = server.count()
                rc, out, elapsed = run_argv(h.argv(prompt, copy), copy, timeout=180, env=h.env())
                seen = server.count() - before
                print('smoke: %-9s %s | exit=%d %.1fs requests=%d %s'
                      % (name, version, rc, elapsed, seen,
                         'REACHED THE MODEL' if seen else 'did not reach the model: ' + out.strip()[-300:]))
                if not seen:
                    fails.append(name)
                h.close()
        finally:
            server.close()
    if fails:
        print('smoke: %d harness(es) did not reach the endpoint: %s' % (len(fails), ', '.join(fails)))
        return 1
    print('smoke: every harness reached the endpoint (Claude Code through its Messages API bridge)')
    return 0


# --- run -------------------------------------------------------------------------------------------------------
def free_report_name(root, date):
    base = os.path.join(root, 'docs')
    name = 'HARNESS-COMPARE-%s.md' % date
    if not os.path.exists(os.path.join(base, name)):
        return os.path.join(base, name)
    suffix = 'b'
    while True:
        name = 'HARNESS-COMPARE-%s%s.md' % (date, suffix)
        if not os.path.exists(os.path.join(base, name)):
            return os.path.join(base, name)
        suffix = chr(ord(suffix) + 1) if suffix != 'z' else raise_('too many runs today')


def raise_(message):
    raise SystemExit('harness-compare: ' + message)


def resolve_model(path):
    """The GGUF to serve: the one named, or the fixed 2026-12-05 model when it is on the box."""
    if path:
        return path
    return DEFAULT_MODEL if os.path.isfile(DEFAULT_MODEL) else None


def select_tasks(root, wanted):
    """All seeded tasks, or the named subset. An unknown id is an error, never a silently smaller set."""
    tasks = load_tasks(root)
    if not wanted:
        return tasks
    ids = [t['id'] for t in tasks]
    missing = [w for w in wanted if w not in ids]
    if missing:
        raise SystemExit('harness-compare: no such task(s): %s (known: %s)' % (', '.join(missing), ', '.join(ids)))
    return [t for t in tasks if t['id'] in wanted]


def task_set_is_seeded(root):
    """Run the task set's own proof, the way a run must: a task whose acceptance passes on a clean tree is no work."""
    rc, out, _ = run_argv([sys.executable, os.path.join(HERE, 'check-task-set.py'), '--seed-selftest',
                           '--root', root], root, timeout=1800)
    print(out.strip()[-1200:])
    return rc == 0


def run(root, model_path, port, names, threads, ctx, timeout, price_in, price_out, selftest_home, keep,
        wanted=None, force=False, out_path=None):
    model_path = resolve_model(model_path)
    if not model_path:
        raise SystemExit('harness-compare: no --model and no default model at %s' % DEFAULT_MODEL)
    tasks = select_tasks(root, wanted)
    load = machine_load()
    seeded = task_set_is_seeded(root)
    problems = preflight_problems(load, model_path, port, names, seeded, pilot=bool(wanted))
    for p in problems:
        print('preflight: ' + p)
    if problems and not force:
        print('harness-compare: refusing to load a model - %d preflight failure(s); '
              '--force runs anyway and the report says so' % len(problems))
        return 2
    if problems:
        print('harness-compare: OVERRIDE - %d preflight failure(s) set aside on request' % len(problems))
    print('harness-compare: machine at start - %.1f GiB free, %.1f GiB commit headroom, %d worker(s), '
          '%d inference process(es), %d supervisor(s)'
          % (load['free_physical_gib'] or -1, load['commit_headroom_gib'] or -1, len(load['workers']),
             len(load['inference']), len(load['supervisors'])))
    date = time.strftime('%Y-%m-%d')
    scratch_parent = selftest_home or tempfile.gettempdir()
    scratch = tempfile.mkdtemp(prefix='harness-compare-%s-' % date, dir=scratch_parent)
    transcripts = os.path.join(scratch, 'transcripts')
    os.makedirs(transcripts, exist_ok=True)
    run_scratch = os.path.join(scratch, 'runs')
    os.makedirs(run_scratch, exist_ok=True)
    server = LlamaServer(model_path, port, threads=threads, ctx=ctx)
    harnesses = []
    try:
        harnesses = [HARNESS_CLASSES[n](n, run_scratch, os.path.splitext(os.path.basename(model_path))[0],
                                        server) for n in names]
        rows, _ = run_matrix(root, tasks, harnesses, server, run_scratch, timeout=timeout,
                             transcripts=transcripts)
    finally:
        for h in harnesses:
            h.close()
        server.close()
    price_rows(rows, price_in, price_out)
    meta = {'date': date, 'model': server.model, 'model_info': server.model_info, 'build': server.build,
            'port': server.port, 'base_url': server.base_url, 'scratch': scratch, 'scratch_kept': True,
            'machine': load, 'override': bool(problems), 'tasks_named': bool(wanted), 'ctx': ctx,
            'timeout': timeout}
    text = render_report(root, meta, rows, tasks, price_in, price_out)
    out = os.path.abspath(out_path) if out_path else free_report_name(root, date)
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    with open(out, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    print('harness-compare: wrote %s' % out)
    problems = report_complete(rows)
    for p in problems:
        print('  incomplete ' + p)
    if not keep and not problems:
        shutil.rmtree(scratch, ignore_errors=True)
        meta['scratch_kept'] = False
        meta['scratch'] = None
        with open(out, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(render_report(root, meta, rows, tasks, price_in, price_out))
    return 0 if not problems else 1


def main():
    ap = argparse.ArgumentParser(description='Compare harnesses on our own seeded tasks against one fixed model.')
    ap.add_argument('--root', default=REPO)
    ap.add_argument('--selftest', action='store_true', help='stub model and stub harnesses; proves the pipeline')
    ap.add_argument('--smoke', action='store_true', help='point each real harness at the stub model once')
    ap.add_argument('--only', default='', help='with --smoke: a comma list of harnesses to try')
    ap.add_argument('--preflight', action='store_true',
                    help='check everything --run needs and load nothing; exit 0 only when the run may start')
    ap.add_argument('--tasks', default='', help='with --run/--preflight: a comma list of task ids (default all)')
    ap.add_argument('--out', default=None,
                    help='with --run: write the report here instead of docs/HARNESS-COMPARE-<date>.md (pilots)')
    ap.add_argument('--force', action='store_true',
                    help='with --run: set the preflight aside; the report records the override')
    ap.add_argument('--run', action='store_true', help='start llama-server and drive the real harnesses')
    ap.add_argument('--model', default=None,
                    help='the GGUF to serve (--run); defaults to %s' % DEFAULT_MODEL)
    ap.add_argument('--port', type=int, default=8099)
    ap.add_argument('--harnesses', default='omp,opencode,codex,claude')
    ap.add_argument('--threads', type=int, default=16)
    ap.add_argument('--ctx', type=int, default=32768,
                    help='served context; 32768 because Claude Code\'s Anthropic system prompt and tools '
                         'overflow 16384 (measured 2026-12-05)')
    ap.add_argument('--timeout', type=int, default=600, help='seconds per harness session')
    ap.add_argument('--price-in', type=float, default=0.0)
    ap.add_argument('--price-out', type=float, default=0.0)
    ap.add_argument('--prune-scratch', action='store_true',
                    help='delete the transcript scratch after a complete report (it is kept by default)')
    a = ap.parse_args()
    root = os.path.abspath(a.root)

    if a.selftest:
        return selftest(root)
    if a.smoke:
        return smoke(root, a.only)
    if a.preflight:
        load = machine_load()
        seeded = task_set_is_seeded(root)
        wanted = [t.strip() for t in a.tasks.split(',') if t.strip()]
        tasks = select_tasks(root, wanted)
        names = [n.strip() for n in a.harnesses.split(',') if n.strip()]
        problems = preflight_problems(load, resolve_model(a.model), a.port, names, seeded,
                                      pilot=bool(wanted))
        print('preflight: %d task(s) selected, %.1f GiB free, %.1f GiB commit headroom, %d plan worker(s) %s, '
              '%d inference process(es), %d supervisor(s)'
              % (len(tasks), load['free_physical_gib'] or -1, load['commit_headroom_gib'] or -1,
                 len(load['workers']), load['workers'], len(load['inference']), len(load['supervisors'])))
        for p in problems:
            print('  FAIL ' + p)
        if problems:
            print('preflight: the run may not start (%d failure(s))' % len(problems))
            return 1
        print('preflight: the run may start')
        return 0
    if a.run:
        a.model = resolve_model(a.model)
        if not a.model:
            ap.error('--run needs --model <gguf> (no default model at %s)' % DEFAULT_MODEL)
        names = [n.strip() for n in a.harnesses.split(',') if n.strip()]
        unknown = [n for n in names if n not in HARNESS_CLASSES]
        if unknown:
            ap.error('unknown harness(es): %s' % ', '.join(unknown))
        wanted = [t.strip() for t in a.tasks.split(',') if t.strip()]
        return run(root, a.model, a.port, names, a.threads, a.ctx, a.timeout, a.price_in, a.price_out,
                   None, not a.prune_scratch, wanted=wanted, force=a.force, out_path=a.out)
    ap.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main())
