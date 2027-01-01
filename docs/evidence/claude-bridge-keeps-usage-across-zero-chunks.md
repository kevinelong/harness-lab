# claude-bridge-keeps-usage-across-zero-chunks

Date: 2026-12-31. Origin: market. Source: UKGovernmentBEIS/inspect_ai 0.3.299, PR #7645
(85f59c41418f, merged 2026-12-31), which keeps prior non-zero Chat Completions usage across an
intermediate `(0, 0, 0)` chunk and refuses a stream that ends on zero usage after reporting usage.

## Change

`tools/claude-bridge.py`:

- `StreamTranslator.usage` (:322) keeps the last non-zero `prompt_tokens`/`completion_tokens`.
  A chunk whose prompt and completion counts are both zero/falsy no longer overwrites them; if
  usage was already reported it sets `zero_usage_after_usage`. A later non-zero chunk replaces
  the kept counts it carries and clears `zero_usage_after_usage`.
- `StreamTranslator.finish` (:343) emits the usual `message_delta` with the kept usage, then, when
  `zero_usage_after_usage` is set, emits an SSE `error` event naming zero usage and returns
  `False` instead of emitting `message_stop`.
- `Handler._stream` (:532) logs the refusal (`bridge: upstream stream ended on zero usage after
  reporting usage ...`) instead of the normal usage line.
- `--selftest` fake upstream gains modes `usage-zero-then-total` (21/2, 0/0, 21/2 -> `message_delta`
  usage 21/2 and normal stop) and `usage-zero-end` (21/2, 0/0 and end -> `error` naming zero usage,
  no `message_stop`, bridge log names zero usage); the existing empty, text and tool streams remain.

## Measurements

Before the change, `python tools/gate-claude-bridge-usage.py` exited 1 with 3 failures
(zero chunk erased 21/2 to 0/0; no error event; no error naming zero usage).

After the change:

```
$ python tools/gate-claude-bridge-usage.py
PASS  a zero-usage chunk after 21/2 keeps message_delta usage 21/2 (got {'input_tokens': 21, 'output_tokens': 2})
PASS  a later non-zero chunk replaces the kept total (got {'input_tokens': 30, 'output_tokens': 5})
PASS  a stream ending on zero usage after reporting usage emits an error event and no message_stop (events: ['message_start', 'content_block_start', 'content_block_delta', 'content_block_stop', 'message_delta', 'error'])
PASS  the error event names zero usage (payloads: [{'type': 'error', 'error': {'type': 'api_error', 'message': 'the upstream stream ended on zero usage after reporting usage (in=21 out=2)'}}])
PASS  claude-bridge.py --selftest exits 0 (exit 0: ['claude-bridge: selftest ok (translation both ways, stream order, and an empty upstream cannot turn a seeded task green)'])
gate: OK - the bridge keeps usage across a zero chunk and refuses a stream that ends on zero usage
exit 0
```

`python tools/claude-bridge.py --selftest` exited 0, with the new `usage-zero-then-total` and
`usage-zero-end` modes passing alongside the existing empty, text and tool streams.
