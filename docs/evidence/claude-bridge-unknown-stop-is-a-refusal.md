# A content-filtered or unrecognised upstream finish_reason is reported as stop_reason refusal, not end_turn (2027-01-01)

Row `claude-bridge-unknown-stop-is-a-refusal`.
Branch `plan/claude-bridge-unknown-stop-is-a-refusal`.
Source: HARNESS-NEWS-2027-01-01 item 1 (ranked shortlist 1) and inspect_ai #7775
(2026-12-31T21:17Z, UKGovernmentBEIS/inspect_ai): Anthropic's `schema_enforcement_failed`
arrived as `stop_reason unknown` with empty text, was cached and replayed, and the agent
bridge told its client the turn ended normally.

## Base state (measured 2027-01-01, before this change)

`tools/claude-bridge.py` mapped `content_filter` to `end_turn` in `STOP_MAP` (:44-45) and
defaulted any unknown `finish_reason` to `end_turn` in both the non-streaming path (:238)
and the streaming path (:353).

`python tools/gate-claude-bridge-stop.py` exited 1, 5 of 10 checks failing:

```
FAIL  non-stream: content_filter is stop_reason refusal (got 'end_turn')
FAIL  non-stream: an unknown finish_reason is stop_reason refusal (got 'end_turn')
FAIL  non-stream: finish_reason unknown is stop_reason refusal (got 'end_turn')
FAIL  stream: content_filter is message_delta stop_reason refusal (got 'end_turn')
FAIL  stream: an unknown finish_reason is message_delta stop_reason refusal (got 'end_turn')
PASS  non-stream: finish_reason stop still maps to end_turn (got 'end_turn')
PASS  stream: finish_reason stop still maps to end_turn (got 'end_turn')
PASS  non-stream: finish_reason length still maps to max_tokens (got 'max_tokens')
PASS  stream: finish_reason length still maps to max_tokens (got 'max_tokens')
PASS  claude-bridge.py --selftest exits 0 (exit 0: ['claude-bridge: selftest ok (translation both ways, stream order, and an empty upstream cannot turn a seeded task green)'])
gate: FAILED - 5 check(s) failed
```

`python tools/claude-bridge.py --selftest` exited 0 at base.

## What changed

`tools/claude-bridge.py` only:

- `STOP_MAP` now maps `content_filter` to `refusal` and keeps the four known stops
  (`stop`->`end_turn`, `length`->`max_tokens`, `tool_calls`/`function_call`->`tool_use`).
- New `UNKNOWN_STOP_REASON = 'refusal'`: any `finish_reason` not in `STOP_MAP` — including
  `schema_enforcement_failed` and `unknown` — is reported as `refusal` instead of `end_turn`.
- `response_for_anthropic` and `StreamTranslator.finish()` both use that lookup; the stream
  path stores the mapped value on `translator.stop_reason` for logging.
- Both bridge log lines now carry the mapped `stop` and the raw upstream
  `finish_reason=...`, so a filtered or unrecognised stop is named in the log instead of
  being reported only as its mapped Anthropic value.

## Measurements after the last edit

### `python tools/gate-claude-bridge-stop.py` (exit 0)

```
PASS  non-stream: content_filter is stop_reason refusal (got 'refusal')
PASS  non-stream: an unknown finish_reason is stop_reason refusal (got 'refusal')
PASS  non-stream: finish_reason unknown is stop_reason refusal (got 'refusal')
PASS  stream: content_filter is message_delta stop_reason refusal (got 'refusal')
PASS  stream: an unknown finish_reason is message_delta stop_reason refusal (got 'refusal')
PASS  non-stream: finish_reason stop still maps to end_turn (got 'end_turn')
PASS  stream: finish_reason stop still maps to end_turn (got 'end_turn')
PASS  non-stream: finish_reason length still maps to max_tokens (got 'max_tokens')
PASS  stream: finish_reason length still maps to max_tokens (got 'max_tokens')
PASS  claude-bridge.py --selftest exits 0 (exit 0: ['claude-bridge: selftest ok (translation both ways, stream order, and an empty upstream cannot turn a seeded task green)'])
gate: OK - a content-filtered or unrecognised upstream stop is a named refusal, not end_turn
```

### `python tools/gate-claude-bridge-usage.py` (exit 0)

```
PASS  a zero-usage chunk after 21/2 keeps message_delta usage 21/2 (got {'input_tokens': 21, 'output_tokens': 2})
PASS  a later non-zero chunk replaces the kept total (got {'input_tokens': 30, 'output_tokens': 5})
PASS  a stream ending on zero usage after reporting usage emits an error event and no message_stop (events: ['message_start', 'content_block_start', 'content_block_delta', 'content_block_stop', 'message_delta', 'error'])
PASS  the error event names zero usage (payloads: [{'type': 'error', 'error': {'type': 'api_error', 'message': 'the upstream stream ended on zero usage after reporting usage (in=21 out=2)'}}])
PASS  claude-bridge.py --selftest exits 0 (exit 0: ['claude-bridge: selftest ok (translation both ways, stream order, and an empty upstream cannot turn a seeded task green)'])
gate: OK - the bridge keeps usage across a zero chunk and refuses a stream that ends on zero usage
```

### `python tools/claude-bridge.py --selftest` (exit 0)

```
claude-bridge: selftest ok (translation both ways, stream order, and an empty upstream cannot turn a seeded task green)
```

### Full mapping probe (offline fixture, throwaway script, deleted)

Every `finish_reason` in both paths, then through the running bridge against a stub upstream
(offline, no model, no inference):

```
finish_reason='stop'                     non-stream=end_turn   stream=end_turn
finish_reason='length'                   non-stream=max_tokens stream=max_tokens
finish_reason='tool_calls'               non-stream=tool_use   stream=tool_use
finish_reason='function_call'            non-stream=tool_use   stream=tool_use
finish_reason='content_filter'           non-stream=refusal    stream=refusal
finish_reason='schema_enforcement_failed' non-stream=refusal   stream=refusal
finish_reason='unknown'                  non-stream=refusal    stream=refusal
finish_reason=None                       non-stream=end_turn   stream=end_turn
```

Raw upstream `finish_reason` the bridge logs (both paths, three unrecognised values):

```
bridge: POST /v1/messages model=fixed-model stream=False messages=1 tools=0 max_tokens=16
bridge: upstream usage in=3 out=1 blocks=1 stop=refusal finish_reason=content_filter
client non-stream finish_reason='content_filter'         -> stop_reason='refusal'
bridge: POST /v1/messages model=fixed-model stream=True messages=1 tools=0 max_tokens=16
bridge: upstream stream usage in=3 out=1 stop=refusal finish_reason=content_filter
client stream finish_reason='content_filter'         -> message_delta stop_reason='refusal'
bridge: POST /v1/messages model=fixed-model stream=False messages=1 tools=0 max_tokens=16
bridge: upstream usage in=3 out=1 blocks=1 stop=refusal finish_reason=schema_enforcement_failed
client non-stream finish_reason='schema_enforcement_failed' -> stop_reason='refusal'
bridge: POST /v1/messages model=fixed-model stream=True messages=1 tools=0 max_tokens=16
bridge: upstream stream usage in=3 out=1 stop=refusal finish_reason=schema_enforcement_failed
client stream finish_reason='schema_enforcement_failed' -> message_delta stop_reason='refusal'
bridge: POST /v1/messages model=fixed-model stream=False messages=1 tools=0 max_tokens=16
bridge: upstream usage in=3 out=1 blocks=1 stop=refusal finish_reason=unknown
client non-stream finish_reason='unknown'                -> stop_reason='refusal'
bridge: POST /v1/messages model=fixed-model stream=True messages=1 tools=0 max_tokens=16
bridge: upstream stream usage in=3 out=1 stop=refusal finish_reason=unknown
client stream finish_reason='unknown'                -> message_delta stop_reason='refusal'
```
