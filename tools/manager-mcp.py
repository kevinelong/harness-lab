#!/usr/bin/env python3
"""The manager's verbs as MCP tools, so a session can steer the fleet the way the phone can.

Why. On 2026-12-13 the manager surface was seven typed verbs over HTTP and a chat session had no path to any of them: a
judgement typed into a chat died with the turn, while the same sentence spent through `/repos/<repo>/add` or
`/repos/<repo>/comment` becomes a committed, audited file the next round reads. This server is that path, and it is not
a second implementation: it imports `manager.py` beside it and calls the same functions the HTTP surface calls, so the
guards (a round live in the repository, idempotent writes, paths confined to docs/rows and docs/reviews) cannot drift
between the two doors.

    o2ctl mcp mount manager -- python <this file>          # what a session mounts
    python <this file>                                     # a JSON-RPC line reader on stdin/stdout

Writes are audited as `mcp/<user>`: the device name says which door the sentence came through. No token is involved
because there is no socket - the process runs as the person at the desk, which is strictly less exposure than any
client holding a bearer secret.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import manager  # noqa: E402  (the surface itself: ROOTS, counts, rows, add_row, comment, unblock, live_claim)

SERVER = {'name': 'manager', 'version': '0.4'}
PROTOCOL = '2024-11-05'
WHO = 'mcp/' + (os.environ.get('USERNAME') or os.environ.get('USER') or 'session')


class Refused(Exception):
    """A tool call the surface would refuse: the message is the answer, not a crash."""


def root_for(name):
    root = manager.ROOTS.get(str(name or ''))
    if not root:
        raise Refused('no repository named %r; known: %s' % (name, ', '.join(sorted(manager.ROOTS))))
    return root


def tool_repos(_args):
    out = []
    for name, root in sorted(manager.ROOTS.items()):
        counted = manager.counts(root)
        if counted is None:
            continue
        out.append({'repo': name, 'rows': counted, 'last_round': manager.last_round(root),
                    'live_row': manager.live_claim(root)})
    return {'repos': out}


def tool_rows(args):
    return {'repo': args.get('repo'), 'rows': manager.rows(root_for(args.get('repo')), args.get('status') or None)}


def tool_last(args):
    return {'repo': args.get('repo'), 'last_round': manager.last_round(root_for(args.get('repo')))}


def tool_comment(args):
    code, answer = manager.comment(root_for(args.get('repo')),
                                   {'text': args.get('text'), 'row': args.get('row')}, WHO)
    answer = dict(answer or {})
    answer['status'] = code
    return answer


def tool_add(args):
    body = {key: args.get(key) for key in ('title', 'note', 'acceptance', 'kind', 'size', 'files', 'budget', 'id')
            if args.get(key) is not None}
    code, answer = manager.add_row(root_for(args.get('repo')), body, WHO)
    answer = dict(answer or {})
    answer['status'] = code
    return answer


def tool_unblock(args):
    root = root_for(args.get('repo'))
    answer = manager.unblock(root, args.get('row') or '', args.get('note'), WHO)
    answer = dict(answer or {})
    answer['status'] = 200 if answer.get('ok') else 404
    return answer


TOOLS = [
    {'name': 'manager_repos',
     'description': 'Every repository the loop runs, with its row counts, its last round and the row a worker is on now.',
     'inputSchema': {'type': 'object', 'properties': {}}},
    {'name': 'manager_rows',
     'description': 'One repository\'s rows, optionally by status (pending, running, done, blocked).',
     'inputSchema': {'type': 'object', 'properties': {
         'repo': {'type': 'string', 'description': 'a name from manager_repos'},
         'status': {'type': 'string', 'description': 'pending | running | done | blocked'}},
         'required': ['repo']}},
    {'name': 'manager_last',
     'description': 'The last round\'s summary line for one repository.',
     'inputSchema': {'type': 'object', 'properties': {'repo': {'type': 'string'}}, 'required': ['repo']}},
    {'name': 'manager_comment',
     'description': 'Say one thing about a queue: committed to docs/reviews, audited, written once. Refused while a round is live.',
     'inputSchema': {'type': 'object', 'properties': {
         'repo': {'type': 'string'},
         'text': {'type': 'string', 'description': 'the judgement, in words'},
         'row': {'type': 'string', 'description': 'optional row id the message is about'}},
         'required': ['repo', 'text']}},
    {'name': 'manager_add',
     'description': 'File one row spec: title (or note), the acceptance that proves it done, kind, size, files.',
     'inputSchema': {'type': 'object', 'properties': {
         'repo': {'type': 'string'},
         'title': {'type': 'string'},
         'note': {'type': 'string'},
         'acceptance': {'type': 'string', 'description': 'a command and what it prints'},
         'kind': {'type': 'string', 'description': 'fix | feature | none'},
         'size': {'type': 'string', 'description': 'small | medium | long'},
         'files': {'type': 'array', 'items': {'type': 'string'}},
         'budget': {'type': 'integer'}},
         'required': ['repo', 'acceptance']}},
    {'name': 'manager_unblock',
     'description': 'Put a blocked row back to pending, with a note saying why.',
     'inputSchema': {'type': 'object', 'properties': {
         'repo': {'type': 'string'}, 'row': {'type': 'string'}, 'note': {'type': 'string'}},
         'required': ['repo', 'row']}},
]

HANDLERS = {'manager_repos': tool_repos, 'manager_rows': tool_rows, 'manager_last': tool_last,
            'manager_comment': tool_comment, 'manager_add': tool_add, 'manager_unblock': tool_unblock}


def call_tool(name, args):
    handler = HANDLERS.get(name)
    if not handler:
        return True, 'no tool named %r; available: %s' % (name, ', '.join(sorted(HANDLERS)))
    try:
        return False, json.dumps(handler(args or {}), indent=1)
    except Refused as e:
        return True, str(e)


def answer(msg_id, result=None, error=None):
    payload = {'jsonrpc': '2.0', 'id': msg_id}
    if error is not None:
        payload['error'] = error
    else:
        payload['result'] = result
    sys.stdout.write(json.dumps(payload) + '\n')
    sys.stdout.flush()


def handle(message):
    method = message.get('method')
    msg_id = message.get('id')
    if method == 'initialize':
        params = message.get('params') or {}
        return {'protocolVersion': params.get('protocolVersion') or PROTOCOL,
                'capabilities': {'tools': {'listChanged': False}},
                'serverInfo': SERVER}
    if method == 'tools/list':
        return {'tools': TOOLS}
    if method == 'tools/call':
        params = message.get('params') or {}
        failed, text = call_tool(params.get('name'), params.get('arguments') or {})
        result = {'content': [{'type': 'text', 'text': text}]}
        if failed:
            result['isError'] = True
        return result
    if method == 'ping':
        return {}
    if method in ('notifications/initialized', 'notifications/cancelled'):
        return None
    raise KeyError(method)


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except ValueError:
            continue
        msg_id = message.get('id')
        if msg_id is None and not str(message.get('method') or '').startswith('tools/'):
            try:
                handle(message)
            except KeyError:
                pass
            continue
        try:
            result = handle(message)
        except KeyError as e:
            answer(msg_id, error={'code': -32601, 'message': 'no method %s' % e})
            continue
        except Exception as e:                       # a tool's own crash is answered, never a dead server
            answer(msg_id, error={'code': -32603, 'message': '%s: %s' % (type(e).__name__, e)})
            continue
        if result is not None:
            answer(msg_id, result=result)


if __name__ == '__main__':
    main()
