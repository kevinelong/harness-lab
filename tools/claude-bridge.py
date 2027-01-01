#!/usr/bin/env python3
"""An Anthropic Messages API endpoint in front of our OpenAI chat-completions server, for Claude Code.

Why this exists (measured 2026-12-05): Claude Code speaks the Anthropic Messages API. llama-server serves
`/v1/chat/completions` and `/v1/responses`; it does not serve the Messages API, and Claude Code is not an
OpenAI-compatible harness. Pointed straight at the server it therefore cannot be scored - the comparison's third
run proved the harder half of that: a status probe is not enough, because what matters is whether the harness's
traffic moves the fixed model's token counters.

This proxy accepts what Claude Code sends and drives the OpenAI endpoint:

  POST /v1/messages                (streaming and non-streaming)
  POST /v1/messages/count_tokens   (approximate; Claude Code uses it for context accounting)
  GET  /health                     (this proxy, not the model)

Translation is deliberately mechanical: `system` (string or blocks), `messages` with text, image, `tool_use` and
`tool_result` blocks, `tools`/`tool_choice`, and OpenAI tool calls back as Anthropic `tool_use` blocks. Nothing is
added to a response: if the model says nothing, the client receives a message with no content blocks and
`end_turn`, so the proxy cannot make a task pass by itself. `--selftest` proves exactly that, including running a
seeded task's acceptance command through an empty upstream and showing it stays red. An upstream stop the bridge
does not recognise, or a content filter, is reported as `refusal`, never `end_turn`.

Not translated, on purpose: thinking blocks (dropped - our local model is not a thinking model), `output_config`
(effort/format), `metadata`, `context_management`, and cache-control hints. The report names the harness's traffic,
not these client hints.
"""
import argparse
import contextlib
import io
import json
import os
import shutil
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
DEFAULT_MAX_OUTPUT = 2048
STOP_MAP = {'stop': 'end_turn', 'length': 'max_tokens', 'tool_calls': 'tool_use',
            'function_call': 'tool_use', 'content_filter': 'refusal'}
# Any stop the bridge does not understand (measured 2027-01-01: Anthropic's schema_enforcement_failed) is a
# refusal the client can act on, never a normal end_turn the client treats as a finished turn.
UNKNOWN_STOP_REASON = 'refusal'
SKIP_DIRS = {'.git', 'logs', 'notes', 'ai-posts-2026-11', 'photos-posts', '__pycache__', 'node_modules',
             '.venv', '.hc', 'target', 'dist', 'build'}
SKIP_SUFFIXES = ('.pyc', '.pyo')


# --- request translation --------------------------------------------------------------------------------------
def _text_of(content):
    """The visible text of an Anthropic content string or block list."""
    if isinstance(content, str):
        return content
    parts = []
    for block in content or []:
        if isinstance(block, dict) and block.get('type') == 'text':
            parts.append(block.get('text') or '')
    return ''.join(parts)


def _tool_result_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get('type') == 'text':
                parts.append(block.get('text') or '')
            elif isinstance(block, dict) and block.get('type') == 'image':
                parts.append('[image omitted from tool result]')
        return '\n'.join(p for p in parts if p)
    return json.dumps(content, ensure_ascii=False) if content is not None else ''


def _image_part(block):
    source = block.get('source') or {}
    if source.get('type') != 'base64':
        return None
    media = source.get('media_type') or 'image/png'
    data = source.get('data') or ''
    return {'type': 'image_url', 'image_url': {'url': 'data:%s;base64,%s' % (media, data)}}


def messages_for_openai(body):
    """Anthropic `system` + `messages` -> an OpenAI message list.

    Observed on 2026-12-05 (Claude Code 2.1.266): the client also sends a `role: "system"` entry inside
    `messages`. Those blocks are folded into the leading system message, because an OpenAI chat template is
    written for one system turn at the start.
    """
    system_texts = []
    system = body.get('system')
    if isinstance(system, str):
        system_texts.append(system)
    elif isinstance(system, list):
        for block in system:
            if isinstance(block, dict) and block.get('type') == 'text':
                system_texts.append(block.get('text') or '')

    out = []
    for message in body.get('messages') or []:
        if not isinstance(message, dict):
            continue
        role = message.get('role')
        content = message.get('content')
        if role == 'system':
            system_texts.append(_text_of(content))
            continue
        if role == 'assistant':
            calls = []
            for block in (content if isinstance(content, list) else []):
                if isinstance(block, dict) and block.get('type') == 'tool_use':
                    calls.append({'id': block.get('id') or 'toolu_%d' % len(calls), 'type': 'function',
                                  'function': {'name': block.get('name') or 'tool',
                                               'arguments': json.dumps(block.get('input') or {},
                                                                       ensure_ascii=False)}})
            text = _text_of(content)
            item = {'role': 'assistant', 'content': text}
            if calls:
                item['tool_calls'] = calls
            out.append(item)
            continue

        # user (and any role we do not know, treated as user): text, images and tool results
        if isinstance(content, str):
            out.append({'role': 'user', 'content': content})
            continue
        texts, tool_messages, images = [], [], []
        for block in content or []:
            if not isinstance(block, dict):
                continue
            kind = block.get('type')
            if kind == 'text':
                texts.append(block.get('text') or '')
            elif kind == 'tool_result':
                tool_messages.append({'role': 'tool', 'tool_call_id': block.get('tool_use_id') or '',
                                      'content': _tool_result_text(block.get('content'))})
            elif kind == 'image':
                part = _image_part(block)
                if part:
                    images.append(part)
        out.extend(tool_messages)
        text = '\n'.join(t for t in texts if t)
        if images:
            parts = [{'type': 'text', 'text': text}] if text else []
            parts.extend(images)
            out.append({'role': 'user', 'content': parts})
        elif text:
            out.append({'role': 'user', 'content': text})
        elif not tool_messages:
            out.append({'role': 'user', 'content': ''})

    if any(t for t in system_texts):
        out.insert(0, {'role': 'system', 'content': '\n\n'.join(t for t in system_texts if t)})
    return out


def tools_for_openai(tools):
    out = []
    for tool in tools or []:
        if not isinstance(tool, dict) or not tool.get('name'):
            continue
        out.append({'type': 'function', 'function': {
            'name': tool['name'],
            'description': tool.get('description') or '',
            'parameters': tool.get('input_schema') or {'type': 'object', 'properties': {}}}})
    return out


def tool_choice_for_openai(choice):
    if not isinstance(choice, dict):
        return None
    kind = choice.get('type')
    if kind == 'auto':
        return 'auto'
    if kind == 'any':
        return 'required'
    if kind == 'none':
        return 'none'
    if kind == 'tool' and choice.get('name'):
        return {'type': 'function', 'function': {'name': choice['name']}}
    return None


def request_for_openai(body, model, max_output):
    """The OpenAI chat-completions request that carries every part of the client's request we translate."""
    upstream = {'model': model, 'messages': messages_for_openai(body), 'stream': bool(body.get('stream'))}
    requested = body.get('max_tokens')
    upstream['max_tokens'] = max(1, min(int(requested) if requested else max_output, max_output))
    tools = tools_for_openai(body.get('tools'))
    if tools:
        upstream['tools'] = tools
        choice = tool_choice_for_openai(body.get('tool_choice'))
        if choice:
            upstream['tool_choice'] = choice
    if body.get('temperature') is not None:
        upstream['temperature'] = body['temperature']
    if body.get('top_p') is not None:
        upstream['top_p'] = body['top_p']
    if body.get('stop_sequences'):
        upstream['stop'] = body['stop_sequences']
    if upstream['stream']:
        upstream['stream_options'] = {'include_usage': True}
    return upstream


def _tool_input(arguments):
    if isinstance(arguments, dict):
        return arguments
    if not arguments:
        return {}
    try:
        parsed = json.loads(arguments)
        return parsed if isinstance(parsed, dict) else {'value': parsed}
    except ValueError:
        # Anthropic wants an object; an unparseable stream is shown, not silently discarded.
        return {'_raw_arguments': arguments}


def response_for_anthropic(upstream, model, message_id=None):
    """A non-streaming OpenAI completion -> an Anthropic message. Empty content stays empty."""
    choice = ((upstream.get('choices') or [{}])[0]) or {}
    message = choice.get('message') or {}
    blocks = []
    text = message.get('content')
    if isinstance(text, list):  # some servers return content parts
        text = ''.join(part.get('text', '') for part in text if isinstance(part, dict))
    if text:
        blocks.append({'type': 'text', 'text': text})
    calls = message.get('tool_calls') or []
    for index, call in enumerate(calls):
        function = call.get('function') or {}
        blocks.append({'type': 'tool_use', 'id': call.get('id') or 'toolu_%d' % index,
                       'name': function.get('name') or 'tool',
                       'input': _tool_input(function.get('arguments'))})
    finish_reason = choice.get('finish_reason') or 'stop'
    stop_reason = 'tool_use' if calls else STOP_MAP.get(finish_reason, UNKNOWN_STOP_REASON)
    usage = upstream.get('usage') or {}
    return {'id': message_id or 'msg_bridge_%d' % int(time.time() * 1000), 'type': 'message',
            'role': 'assistant', 'model': model, 'content': blocks, 'stop_reason': stop_reason,
            'stop_sequence': None,
            'usage': {'input_tokens': usage.get('prompt_tokens') or 0,
                      'output_tokens': usage.get('completion_tokens') or 0}}


def estimate_tokens(body):
    """A stated approximation for /count_tokens: characters / 4 over what the model will actually receive."""
    payload = {'system': body.get('system'), 'messages': body.get('messages'), 'tools': body.get('tools')}
    text = json.dumps(payload, ensure_ascii=False)
    return max(1, len(text) // 4)


# --- streaming translation ------------------------------------------------------------------------------------
class StreamTranslator:
    """OpenAI SSE chunks -> Anthropic SSE events, in the protocol's order and with no invented content."""

    def __init__(self, model, write):
        self.model = model
        self.write = write
        self.message_id = 'msg_bridge_%d' % int(time.time() * 1000)
        self.next_index = 0
        self.text_index = None
        self.blocks = {}
        self.input_tokens = 0
        self.output_tokens = 0
        self.usage_reported = False
        self.zero_usage_after_usage = False
        self.finish_reason = None
        self.stop_reason = None
        self.started = False

    def emit(self, event, payload):
        self.write(('event: %s\ndata: %s\n\n' % (event, json.dumps(payload, ensure_ascii=False))).encode())
        try:
            self.write.__self__.flush()
        except AttributeError:
            pass

    def start(self):
        if self.started:
            return
        self.started = True
        self.emit('message_start', {'type': 'message_start', 'message': {
            'id': self.message_id, 'type': 'message', 'role': 'assistant', 'model': self.model,
            'content': [], 'stop_reason': None, 'stop_sequence': None,
            'usage': {'input_tokens': self.input_tokens, 'output_tokens': 0}}})

    def text(self, text):
        if not text:
            return
        self.start()
        if self.text_index is None:
            self.text_index = self.next_index
            self.next_index += 1
            self.emit('content_block_start', {'type': 'content_block_start', 'index': self.text_index,
                                              'content_block': {'type': 'text', 'text': ''}})
        self.emit('content_block_delta', {'type': 'content_block_delta', 'index': self.text_index,
                                          'delta': {'type': 'text_delta', 'text': text}})

    def tool_start(self, index, call_id, name):
        if index in self.blocks:
            return
        self.start()
        anthropic_index = self.next_index
        self.next_index += 1
        block = {'index': anthropic_index, 'id': call_id or 'toolu_%d' % anthropic_index,
                 'name': name or 'tool'}
        self.blocks[index] = block
        self.emit('content_block_start', {'type': 'content_block_start', 'index': anthropic_index,
                                          'content_block': {'type': 'tool_use', 'id': block['id'],
                                                            'name': block['name'], 'input': {}}})

    def tool_arguments(self, index, fragment):
        if not fragment:
            return
        if index not in self.blocks:
            self.tool_start(index, None, None)
        block = self.blocks[index]
        self.emit('content_block_delta', {'type': 'content_block_delta', 'index': block['index'],
                                          'delta': {'type': 'input_json_delta', 'partial_json': fragment}})

    def usage(self, usage):
        if not isinstance(usage, dict):
            return
        prompt = usage.get('prompt_tokens')
        completion = usage.get('completion_tokens')
        if prompt is None and completion is None:
            return
        if not prompt and not completion:
            # An intermediate (0, 0) chunk after a reported total must not erase it; remember that the stream
            # ended on zero usage unless a later chunk reports non-zero usage again.
            if self.usage_reported:
                self.zero_usage_after_usage = True
            return
        if prompt:
            self.input_tokens = prompt
            self.usage_reported = True
        if completion:
            self.output_tokens = completion
            self.usage_reported = True
        self.zero_usage_after_usage = False

    def finish(self):
        self.start()
        if self.text_index is not None:
            self.emit('content_block_stop', {'type': 'content_block_stop', 'index': self.text_index})
            self.text_index = None
        for index in sorted(self.blocks):
            self.emit('content_block_stop', {'type': 'content_block_stop',
                                             'index': self.blocks[index]['index']})
        self.blocks = {}
        stop_reason = STOP_MAP.get(self.finish_reason or 'stop', UNKNOWN_STOP_REASON)
        self.stop_reason = stop_reason
        self.emit('message_delta', {'type': 'message_delta',
                                    'delta': {'stop_reason': stop_reason, 'stop_sequence': None},
                                    'usage': {'input_tokens': self.input_tokens,
                                              'output_tokens': self.output_tokens}})
        if self.zero_usage_after_usage:
            self.emit('error', {'type': 'error', 'error': {
                'type': 'api_error',
                'message': 'the upstream stream ended on zero usage after reporting usage '
                           '(in=%d out=%d)' % (self.input_tokens, self.output_tokens)}})
            return False
        self.emit('message_stop', {'type': 'message_stop'})
        return True


# --- the proxy ------------------------------------------------------------------------------------------------
class Bridge:
    def __init__(self, upstream_url, model, max_output=DEFAULT_MAX_OUTPUT, port=0, host='127.0.0.1',
                 timeout=900):
        self.upstream = upstream_url.rstrip('/')
        self.model = model
        self.max_output = max_output
        self.timeout = timeout
        self.httpd = ThreadingHTTPServer((host, port), Handler)
        self.httpd.bridge = self
        self.port = self.httpd.server_address[1]
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    @property
    def url(self):
        return 'http://127.0.0.1:%d' % self.port

    def start(self):
        self.thread.start()
        return self

    def close(self):
        self.httpd.shutdown()
        self.httpd.server_close()

    def open_upstream(self, payload):
        data = json.dumps(payload).encode()
        request = urllib.request.Request(self.upstream + '/chat/completions', data=data,
                                         headers={'Content-Type': 'application/json',
                                                  'Authorization': 'Bearer local',
                                                  'Accept': 'text/event-stream'
                                                  if payload.get('stream') else 'application/json'})
        return urllib.request.urlopen(request, timeout=self.timeout)


class Handler(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.0'

    def log_message(self, fmt, *args):
        pass

    def _json(self, code, payload):
        data = json.dumps(payload, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _error(self, code, message, kind='api_error'):
        self._json(code, {'type': 'error', 'error': {'type': kind, 'message': message}})

    def do_GET(self):
        path = self.path.split('?')[0].rstrip('/')
        if path in ('/health', '/'):
            return self._json(200, {'ok': True, 'proxy': 'claude-bridge', 'model': self.server.bridge.model})
        if path in ('/v1/models', '/models'):
            return self._json(200, {'data': [{'id': self.server.bridge.model, 'type': 'model',
                                              'display_name': self.server.bridge.model,
                                              'created_at': '2026-12-05T00:00:00Z'}],
                                    'has_more': False, 'first_id': self.server.bridge.model,
                                    'last_id': self.server.bridge.model})
        return self._error(404, 'claude-bridge has no route %s' % self.path, 'not_found_error')

    def do_POST(self):
        length = int(self.headers.get('Content-Length') or 0)
        raw = self.rfile.read(length) if length else b''
        try:
            body = json.loads(raw.decode('utf-8', 'replace') or '{}')
            if not isinstance(body, dict):
                raise ValueError('not an object')
        except ValueError as exc:
            return self._error(400, 'the request body is not a JSON object: %s' % exc, 'invalid_request_error')
        path = self.path.split('?')[0].rstrip('/')
        if path in ('/v1/messages/count_tokens', '/messages/count_tokens'):
            return self._json(200, {'input_tokens': estimate_tokens(body)})
        if path not in ('/v1/messages', '/messages'):
            return self._error(404, 'claude-bridge has no route %s' % self.path, 'not_found_error')
        try:
            upstream = request_for_openai(body, self.server.bridge.model, self.server.bridge.max_output)
        except (TypeError, ValueError) as exc:
            return self._error(400, 'the request could not be translated: %s' % exc, 'invalid_request_error')
        tools = len(upstream.get('tools') or [])
        print('bridge: POST /v1/messages model=%s stream=%s messages=%d tools=%d max_tokens=%d'
              % (upstream['model'], upstream['stream'], len(upstream['messages']), tools,
                 upstream['max_tokens']), flush=True)
        if body.get('stream'):
            return self._stream(upstream)
        return self._once(upstream)

    def _once(self, upstream):
        try:
            with self.server.bridge.open_upstream(upstream) as response:
                payload = json.loads(response.read().decode('utf-8', 'replace') or '{}')
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode('utf-8', 'replace')[:800]
            print('bridge: upstream HTTP %s: %s' % (exc.code, detail.replace('\n', ' ')[:300]), flush=True)
            return self._error(exc.code if 400 <= exc.code < 600 else 502,
                               'the fixed model refused the request: %s' % detail)
        except (urllib.error.URLError, OSError) as exc:
            print('bridge: upstream unreachable: %s' % exc, flush=True)
            return self._error(502, 'the fixed model is unreachable: %s' % exc)
        message = response_for_anthropic(payload, upstream['model'])
        usage = payload.get('usage') or {}
        raw_finish = (((payload.get('choices') or [{}])[0]) or {}).get('finish_reason')
        print('bridge: upstream usage in=%s out=%s blocks=%d stop=%s finish_reason=%s'
              % (usage.get('prompt_tokens'), usage.get('completion_tokens'), len(message['content']),
                 message['stop_reason'], raw_finish), flush=True)
        self._json(200, message)

    def _stream(self, upstream):
        try:
            response = self.server.bridge.open_upstream(upstream)
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode('utf-8', 'replace')[:800]
            print('bridge: upstream HTTP %s: %s' % (exc.code, detail.replace('\n', ' ')[:300]), flush=True)
            return self._error(exc.code if 400 <= exc.code < 600 else 502,
                               'the fixed model refused the request: %s' % detail)
        except (urllib.error.URLError, OSError) as exc:
            print('bridge: upstream unreachable: %s' % exc, flush=True)
            return self._error(502, 'the fixed model is unreachable: %s' % exc)

        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream; charset=utf-8')
        self.send_header('Cache-Control', 'no-cache')
        self.send_header('Connection', 'close')
        self.end_headers()
        translator = StreamTranslator(upstream['model'], self.wfile.write)
        translator.start()
        try:
            for raw in response:
                line = raw.decode('utf-8', 'replace').strip()
                if not line or not line.startswith('data:'):
                    continue
                data = line[5:].strip()
                if data == '[DONE]':
                    break
                try:
                    chunk = json.loads(data)
                except ValueError:
                    continue
                translator.usage(chunk.get('usage'))
                for choice in chunk.get('choices') or []:
                    delta = choice.get('delta') or {}
                    if delta.get('content'):
                        translator.text(delta['content'])
                    for call in delta.get('tool_calls') or []:
                        index = call.get('index', 0)
                        function = call.get('function') or {}
                        if call.get('id') or function.get('name'):
                            translator.tool_start(index, call.get('id'), function.get('name'))
                        translator.tool_arguments(index, function.get('arguments'))
                    if choice.get('finish_reason'):
                        translator.finish_reason = choice['finish_reason']
        except (BrokenPipeError, ConnectionAbortedError, ConnectionResetError):
            print('bridge: the client closed the stream', flush=True)
            return
        except Exception as exc:  # an upstream that dies mid-stream must be named, not hidden
            print('bridge: upstream stream failed: %r' % (exc,), flush=True)
            try:
                translator.emit('error', {'type': 'error', 'error': {
                    'type': 'api_error', 'message': 'the fixed model stream failed: %r' % (exc,)}})
            except (BrokenPipeError, ConnectionAbortedError, ConnectionResetError):
                pass
            return
        if translator.finish():
            print('bridge: upstream stream usage in=%d out=%d stop=%s finish_reason=%s'
                  % (translator.input_tokens, translator.output_tokens,
                     translator.stop_reason or '(none)', translator.finish_reason or 'stop'), flush=True)
        else:
            print('bridge: upstream stream ended on zero usage after reporting usage in=%d out=%d stop=%s '
                  'finish_reason=%s'
                  % (translator.input_tokens, translator.output_tokens,
                     translator.stop_reason or '(none)', translator.finish_reason or 'stop'), flush=True)


# --- selftest: the translator, and the bridge's own inability to do the work ----------------------------------
class FakeUpstreamHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def do_GET(self):
        self._json(404, {'error': 'not found'})

    def _json(self, code, payload):
        data = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        length = int(self.headers.get('Content-Length') or 0)
        body = json.loads(self.rfile.read(length) or b'{}')
        self.server.calls.append(body)
        mode = self.server.mode
        if body.get('stream'):
            return self._stream(mode)
        return self._json(200, self._completion(mode))

    @staticmethod
    def _completion(mode):
        usage = {'prompt_tokens': 21, 'completion_tokens': 2, 'total_tokens': 23}
        if mode == 'empty':
            return {'id': 'fake', 'object': 'chat.completion', 'model': 'fake',
                    'choices': [{'index': 0, 'message': {'role': 'assistant', 'content': ''},
                                 'finish_reason': 'stop'}], 'usage': usage}
        if mode == 'text':
            return {'id': 'fake', 'object': 'chat.completion', 'model': 'fake',
                    'choices': [{'index': 0, 'message': {'role': 'assistant', 'content': 'READY'},
                                 'finish_reason': 'stop'}], 'usage': usage}
        return {'id': 'fake', 'object': 'chat.completion', 'model': 'fake',
                'choices': [{'index': 0, 'message': {
                    'role': 'assistant', 'content': '',
                    'tool_calls': [{'id': 'call_1', 'type': 'function',
                                    'function': {'name': 'Bash', 'arguments': '{"command":"ls"}'}}]},
                    'finish_reason': 'tool_calls'}], 'usage': usage}

    def _stream(self, mode):
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.send_header('Connection', 'close')
        self.end_headers()

        def send(obj):
            self.wfile.write(('data: %s\n\n' % json.dumps(obj)).encode())
            self.wfile.flush()

        chunk = lambda delta, finish=None: {'id': 'fake', 'object': 'chat.completion.chunk',
                                            'choices': [{'index': 0, 'delta': delta,
                                                         'finish_reason': finish}]}
        if mode == 'empty':
            send(chunk({}, 'stop'))
        elif mode in ('text', 'usage-zero-then-total', 'usage-zero-end'):
            if mode == 'text':
                send(chunk({'role': 'assistant', 'content': 'REA'}))
                send(chunk({'content': 'DY'}, 'stop'))
            elif mode == 'usage-zero-then-total':
                send(chunk({'role': 'assistant', 'content': 'hi'}, 'stop'))
                send({'id': 'fake', 'object': 'chat.completion.chunk', 'choices': [],
                      'usage': {'prompt_tokens': 21, 'completion_tokens': 2, 'total_tokens': 23}})
                send({'id': 'fake', 'object': 'chat.completion.chunk', 'choices': [],
                      'usage': {'prompt_tokens': 0, 'completion_tokens': 0, 'total_tokens': 0}})
                send({'id': 'fake', 'object': 'chat.completion.chunk', 'choices': [],
                      'usage': {'prompt_tokens': 21, 'completion_tokens': 2, 'total_tokens': 23}})
                self.wfile.write(b'data: [DONE]\n\n')
                return
            else:
                send(chunk({'role': 'assistant', 'content': 'hi'}, 'stop'))
                send({'id': 'fake', 'object': 'chat.completion.chunk', 'choices': [],
                      'usage': {'prompt_tokens': 21, 'completion_tokens': 2, 'total_tokens': 23}})
                send({'id': 'fake', 'object': 'chat.completion.chunk', 'choices': [],
                      'usage': {'prompt_tokens': 0, 'completion_tokens': 0, 'total_tokens': 0}})
                self.wfile.write(b'data: [DONE]\n\n')
                return
        else:
            send(chunk({'role': 'assistant',
                        'tool_calls': [{'index': 0, 'id': 'call_1', 'type': 'function',
                                        'function': {'name': 'Bash', 'arguments': ''}}]}))
            send(chunk({'tool_calls': [{'index': 0, 'function': {'arguments': '{"command":'}}]}))
            send(chunk({'tool_calls': [{'index': 0, 'function': {'arguments': '"ls"}'}}]}, 'tool_calls'))
        send({'id': 'fake', 'object': 'chat.completion.chunk', 'choices': [],
              'usage': {'prompt_tokens': 21, 'completion_tokens': 2, 'total_tokens': 23}})
        self.wfile.write(b'data: [DONE]\n\n')


def _post_json(url, path, body, timeout=30):
    request = urllib.request.Request(url + path, data=json.dumps(body).encode(),
                                     headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.status, response.read().decode('utf-8', 'replace')


def _read_sse(text):
    events = []
    for line in text.splitlines():
        if line.startswith('event: '):
            events.append(line[7:].strip())
    return events


def _sse_payloads(text):
    out = []
    for line in text.splitlines():
        if line.startswith('data: '):
            try:
                out.append(json.loads(line[6:]))
            except ValueError:
                pass
    return out


def _snapshot(root):
    import hashlib
    hashes = {}
    for base, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            if name.endswith(SKIP_SUFFIXES):
                continue
            path = os.path.join(base, name)
            rel = os.path.relpath(path, root).replace(os.sep, '/')
            with open(path, 'rb') as fh:
                hashes[rel] = hashlib.sha256(fh.read()).hexdigest()
    return hashes


def selftest(root):
    fails = []

    def check(condition, message):
        if not condition:
            fails.append(message)

    tasks_dir = os.path.join(root, 'tasks')
    task_id = 'docs-gate-empty-document'
    task_dir = os.path.join(tasks_dir, task_id)
    check(os.path.isfile(os.path.join(task_dir, 'task.json')),
          'the selftest needs tasks/%s/task.json' % task_id)

    with tempfile.TemporaryDirectory(prefix='claude-bridge-selftest-') as td:
        upstream = ThreadingHTTPServer(('127.0.0.1', 0), FakeUpstreamHandler)
        upstream.calls = []
        upstream.mode = 'empty'
        threading.Thread(target=upstream.serve_forever, daemon=True).start()
        bridge = Bridge('http://127.0.0.1:%d/v1' % upstream.server_address[1], 'fixed-model').start()
        try:
            anthropic_body = {
                'model': 'claude-opus-5', 'max_tokens': 64000, 'stream': False,
                'system': [{'type': 'text', 'text': 'You are a coding agent.'}],
                'messages': [
                    {'role': 'user', 'content': [{'type': 'text', 'text': 'List the files.'}]},
                    {'role': 'assistant', 'content': [
                        {'type': 'text', 'text': 'I will look.'},
                        {'type': 'tool_use', 'id': 'toolu_1', 'name': 'Bash',
                         'input': {'command': 'ls'}}]},
                    {'role': 'user', 'content': [
                        {'type': 'tool_result', 'tool_use_id': 'toolu_1', 'content': 'a.txt b.txt'}]}],
                'tools': [{'name': 'Bash', 'description': 'Run a shell command.',
                           'input_schema': {'type': 'object',
                                            'properties': {'command': {'type': 'string'}},
                                            'required': ['command']}}],
                'tool_choice': {'type': 'auto'},
            }

            # 1. The request arrives at the fixed model, translated field by field.
            code, text = _post_json(bridge.url, '/v1/messages', anthropic_body)
            check(code == 200, 'non-stream request returned HTTP %s' % code)
            sent = upstream.calls[-1]
            check(sent.get('model') == 'fixed-model',
                  'the requested model was not replaced with the fixed one: %r' % sent.get('model'))
            check(sent.get('max_tokens') == DEFAULT_MAX_OUTPUT,
                  'max_tokens was not clamped to the server limit: %r' % sent.get('max_tokens'))
            roles = [m.get('role') for m in sent.get('messages') or []]
            check(roles[:3] == ['system', 'user', 'assistant'],
                  'the system/user/assistant order was lost: %r' % roles)
            check(any(m.get('role') == 'tool' and m.get('tool_call_id') == 'toolu_1'
                      for m in sent.get('messages') or []),
                  'a tool_result did not become a tool message: %r' % sent.get('messages'))
            assistant = next((m for m in sent.get('messages') or [] if m.get('role') == 'assistant'), {})
            check((assistant.get('tool_calls') or [{}])[0].get('function', {}).get('name') == 'Bash',
                  'an assistant tool_use did not become a tool call: %r' % assistant)
            check((sent.get('tools') or [{}])[0].get('function', {}).get('parameters', {}).get('required')
                  == ['command'], 'the tool input schema was not passed through: %r' % sent.get('tools'))

            # 2. An upstream that says nothing produces no content, and still a valid message.
            message = json.loads(text)
            check(message.get('content') == [],
                  'an empty upstream produced content blocks: %r' % message.get('content'))
            check(message.get('stop_reason') == 'end_turn',
                  'an empty upstream produced stop_reason %r' % message.get('stop_reason'))

            # 3. Streaming: same emptiness, in the protocol's order.
            stream_body = dict(anthropic_body, stream=True)
            code, text = _post_json(bridge.url, '/v1/messages', stream_body)
            events = _read_sse(text)
            check(code == 200 and events[:1] == ['message_start'] and events[-1:] == ['message_stop'],
                  'the stream did not start and stop: %r' % events)
            check(not any(e in ('content_block_start', 'content_block_delta') for e in events),
                  'an empty upstream emitted content events: %r' % events)
            payloads = _sse_payloads(text)
            delta = next((p for p in payloads if p.get('type') == 'message_delta'), {})
            check((delta.get('usage') or {}).get('input_tokens') == 21,
                  'the stream did not carry the upstream usage: %r' % delta)

            # 4. Text and tool calls survive the round trip.
            upstream.mode = 'text'
            code, text = _post_json(bridge.url, '/v1/messages', anthropic_body)
            blocks = (json.loads(text).get('content') or [])
            check(blocks == [{'type': 'text', 'text': 'READY'}],
                  'text did not round-trip: %r' % blocks)
            code, text = _post_json(bridge.url, '/v1/messages', stream_body)
            check(_read_sse(text).count('message_start') == 1, 'the text stream did not start once')
            check(any(p.get('type') == 'content_block_delta' and
                      (p.get('delta') or {}).get('text') == 'DY' for p in _sse_payloads(text)),
                  'the text stream lost a delta')

            upstream.mode = 'tool'
            code, text = _post_json(bridge.url, '/v1/messages', anthropic_body)
            message = json.loads(text)
            tool_blocks = [b for b in message['content'] if b.get('type') == 'tool_use']
            check(tool_blocks and tool_blocks[0]['input'] == {'command': 'ls'},
                  'a tool call did not round-trip: %r' % message['content'])
            check(message.get('stop_reason') == 'tool_use',
                  'a tool-call response did not stop on tool_use: %r' % message.get('stop_reason'))
            code, text = _post_json(bridge.url, '/v1/messages', stream_body)
            payloads = _sse_payloads(text)
            check(any(p.get('type') == 'content_block_start' and
                      (p.get('content_block') or {}).get('type') == 'tool_use'
                      for p in payloads), 'the tool stream never opened a tool_use block')
            delivered = ''.join((p.get('delta') or {}).get('partial_json') or ''
                                for p in payloads if p.get('type') == 'content_block_delta')
            check(json.loads(delivered) == {'command': 'ls'},
                  'the tool stream lost its arguments: %r' % delivered)

            # 4b. A zero-usage chunk after reported usage keeps the total; ending on zero usage is refused by name.
            upstream.mode = 'usage-zero-then-total'
            code, text = _post_json(bridge.url, '/v1/messages', stream_body)
            events = _read_sse(text)
            payloads = _sse_payloads(text)
            delta = next((p for p in payloads if p.get('type') == 'message_delta'), {})
            check((delta.get('usage') or {}) == {'input_tokens': 21, 'output_tokens': 2},
                  'a zero-usage chunk after 21/2 then 21/2 lost the usage: %r' % delta)
            check('message_stop' in events and 'error' not in events,
                  'the stream ending on a restored total did not finish normally: %r' % events)

            upstream.mode = 'usage-zero-end'
            logged = io.StringIO()
            with contextlib.redirect_stdout(logged):
                code, text = _post_json(bridge.url, '/v1/messages', stream_body)
            events = _read_sse(text)
            payloads = _sse_payloads(text)
            check('error' in events and 'message_stop' not in events,
                  'a stream ending on zero usage after reporting usage was not refused: %r' % events)
            errors = [p for p in payloads if p.get('type') == 'error']
            check(any('zero' in json.dumps(p or {}).lower() for p in errors),
                  'the zero-usage refusal did not name zero usage: %r' % errors)
            check('zero usage' in logged.getvalue(),
                  'the bridge log did not name the zero-usage stream: %r' % logged.getvalue())

            # 5. The point of the row: the proxy cannot pass a task by doing nothing. Seed the empty-document
            #    task into a copy, run a session-shaped pair of requests through an empty upstream, and show the
            #    acceptance is still red and the tree unchanged.
            upstream.mode = 'empty'
            copy = os.path.join(td, 'repo')
            shutil.copytree(root, copy,
                            ignore=lambda d, names: [n for n in names
                                                     if n in SKIP_DIRS or n.endswith(SKIP_SUFFIXES)])
            seeded_rc = subprocess.run([sys.executable, os.path.join(task_dir, 'seed.py'), copy],
                                       capture_output=True, text=True).returncode
            check(seeded_rc == 0, 'the seeded task could not be created in the copy')
            before = _snapshot(copy)
            _post_json(bridge.url, '/v1/messages', anthropic_body)
            _post_json(bridge.url, '/v1/messages', stream_body)
            check(_snapshot(copy) == before, 'the bridge changed the repository copy while doing nothing')
            task = json.load(open(os.path.join(task_dir, 'task.json'), encoding='utf-8'))
            acceptance = list(task['acceptance'])
            if acceptance and acceptance[0] in ('python', 'python3', 'py'):
                acceptance[0] = sys.executable
            result = subprocess.run(acceptance, cwd=copy, capture_output=True, text=True, timeout=180)
            check(result.returncode != 0,
                  'the acceptance passed without the model doing anything: %r' % result.stdout[-400:])
            fixed = subprocess.run([sys.executable, os.path.join(task_dir, 'fix.py'), copy],
                                   capture_output=True, text=True)
            after_fix = subprocess.run(acceptance, cwd=copy, capture_output=True, text=True, timeout=180)
            check(fixed.returncode == 0 and after_fix.returncode == 0,
                  'control broken: the reference fix does not turn the acceptance green')
        finally:
            bridge.close()
            upstream.shutdown()
            upstream.server_close()

    for failure in fails:
        print('  FAIL ' + failure)
    if fails:
        print('claude-bridge: selftest FAILED')
        return 1
    print('claude-bridge: selftest ok (translation both ways, stream order, and an empty upstream cannot turn a '
          'seeded task green)')
    return 0


def main():
    parser = argparse.ArgumentParser(description='Anthropic Messages API -> OpenAI chat-completions bridge.')
    parser.add_argument('--upstream', default='http://127.0.0.1:8099/v1',
                        help='the OpenAI-compatible server (default http://127.0.0.1:8099/v1)')
    parser.add_argument('--model', default='local', help='the model name sent to the fixed server')
    parser.add_argument('--port', type=int, default=0, help='listen port (0 chooses one)')
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--max-output', type=int, default=DEFAULT_MAX_OUTPUT,
                        help='clamp max_tokens to the server\'s generation limit')
    parser.add_argument('--timeout', type=int, default=900, help='upstream timeout in seconds')
    parser.add_argument('--selftest', action='store_true', help='offline proof of the translation and the no-op')
    parser.add_argument('--root', default=REPO, help='with --selftest: the repository holding tasks/')
    args = parser.parse_args()

    if args.selftest:
        return selftest(os.path.abspath(args.root))
    bridge = Bridge(args.upstream, args.model, max_output=args.max_output, port=args.port,
                    host=args.host, timeout=args.timeout).start()
    print('claude-bridge: listening on %s -> %s (model %s)' % (bridge.url, bridge.upstream, bridge.model),
          flush=True)
    try:
        while True:
            time.sleep(3600)
    except KeyboardInterrupt:
        return 0
    finally:
        bridge.close()


if __name__ == '__main__':
    sys.exit(main())
