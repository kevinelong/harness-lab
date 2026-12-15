# Evidence - our-endpoint-cannot-drive-claude-code (2026-12-05)

Row `our-endpoint-cannot-drive-claude-code`: Claude Code's traffic must reach the fixed model, or the exclusion is
the answer. This page is the measurement that makes it reachable, and it corrects one reading from the aborted
third comparison run.

## What changed

1. **`tools/claude-bridge.py` (new).** An Anthropic Messages API endpoint in front of our OpenAI
   chat-completions server. It translates `system` (string or blocks), `messages` with text / image / `tool_use` /
   `tool_result` blocks, `tools` and `tool_choice`, in both directions, including streaming (OpenAI deltas ->
   `message_start`, `content_block_*`, `message_delta`, `message_stop`). It also answers
   `/v1/messages/count_tokens` with a stated character/4 estimate and `/health` for the harness.
   `--selftest` proves the translation and, more importantly, that the proxy cannot pass a task by itself: a
   seeded task is copied, a session-shaped request pair goes through an upstream that returns nothing, the copy is
   unchanged, the acceptance stays red, and the reference fix then turns it green.

2. **`tools/harness-compare.py`.**
   - `ClaudeHarness` starts the bridge and gives the session only its URL (`ANTHROPIC_BASE_URL`); its
     `CLAUDE_CONFIG_DIR` is scratch, the API key is `local`, and `ANTHROPIC_AUTH_TOKEN`,
     `CLAUDE_CODE_OAUTH_TOKEN` and the Bedrock/Vertex switches are removed from the environment, so no login or
     keychain entry can take the traffic elsewhere. The bridge stops with the harness.
   - The `blocked` reason and the `/v1/messages` status probe are gone: a status code never proved routing. The
     existing canary (server prompt tokens before/after one session) is now the only gate.
   - `--smoke` drives Claude Code through the bridge like the other harnesses instead of skipping it.
   - A bare `--run` uses the fixed 2026-12-05 model when it is present, and the served context defaults to 32768:
     Claude Code's Anthropic system prompt plus 27 tools measured 16,846 prompt tokens before any task text, which
     does not fit the old 16384 default.

3. **`docs/LOCAL-HARNESS-LINEAGE.md`.** The "three of four" conclusion and the 404/200 status reasoning are
   replaced with the bridge measurement and the client-side-cost correction below.

## The acceptance command, run for real

```
python tools/harness-compare.py --run --harnesses claude --tasks docs-gate-empty-document --out %TEMP%/bridge.md
```

Preflight before it (nothing loaded): `1 task(s) selected, 32.5 GiB free, 31.2 GiB commit headroom, 0 plan
worker(s) [], 0 inference process(es), 0 supervisor(s)` - `the run may start`.

Output (2026-12-05, 381.50 s wall):

```
check-task-set: seed selftest ok (12 task(s), 3 required)
harness-compare: machine at start - 32.6 GiB free, 31.2 GiB commit headroom, 0 worker(s), 0 inference process(es), 0 supervisor(s)
harness-compare: claude    canary ok (675 prompt token(s), 25.7 s)
harness-compare: claude    docs-gate-empty-document         first_run
harness-compare: wrote C:\Users\kevin\AppData\Local\Temp\bridge.md
rc=0
```

`%TEMP%/bridge.md`, as written by the tool:

| harness | version | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|---|
| claude | 2.1.266 (Claude Code) | 1/1 | 1/1 | 5.50 | $0.0000 | 697/28 |

The same run's scratch (`C:\Users\kevin\AppData\Local\Temp\harness-compare-2026-12-05-0uvr0w7g`, outside the
repository) holds the proof of the route:

- `runs/harness-claude/bridge.log` - 14 `POST /v1/messages` lines, every one followed by an upstream usage line:
  one canary request (`in=16846`, `stop=stop`) and 13 task requests from `in=17012` to `in=20396`, the model
  answering with tool calls until the final `stop=stop`. Claude Code executed those tools; the empty document was
  removed by an edit, not by the bridge.
- `transcripts/claude-docs-gate-empty-document-s1.txt` - the session exited 0 after 5.503 min.
- `transcripts/claude-docs-gate-empty-document-s1.acceptance.txt` - `check-docs: ok`, `exit=0`.
- `runs/claude/docs-gate-empty-document/repo/docs/` - no `SEEDED-EMPTY-DOCUMENT.md`; the seeded empty file was
  removed, which is the repair.

## The exclusion canary, measured

```
$ python tools/harness-compare.py --smoke --only claude
smoke: claude    2.1.266 (Claude Code) | exit=0 0.6s requests=1 REACHED THE MODEL
smoke: every harness reached the endpoint (Claude Code through its Messages API bridge)
rc=0
```

Against the stub model, the request count is 1 and the only route to it is the bridge. Against the real model, the
canary's 675 prompt tokens and the row's 697/28 are read from `llamacpp:prompt_tokens_total` /
`llamacpp:tokens_predicted_total` on the fixed server, not from the client.

## The proxy's own proof: it cannot do the work

```
$ python tools/claude-bridge.py --selftest
claude-bridge: selftest ok (translation both ways, stream order, and an empty upstream cannot turn a seeded task green)
rc=0        (2.15 s wall)
```

The selftest asserts, on its own run:

- the requested model is replaced by the fixed one and `max_tokens` is clamped to the server's generation limit;
- `system` + `messages` become an OpenAI list in order, a `tool_result` becomes a `tool` message with its
  `tool_use_id`, an assistant `tool_use` becomes a tool call, and the tool `input_schema` passes through;
- an upstream that returns no content produces a message with no content blocks, `end_turn`, and a stream with
  `message_start`/`message_stop` and no `content_block_*` events;
- text and tool calls survive both the non-streaming and streaming round trips, including the assembled
  `input_json_delta` arguments;
- with `docs-gate-empty-document` seeded into a copy, two session-shaped requests through the empty upstream leave
  the copy byte-identical and the acceptance red, and the reference fix then makes it green.

## Harness pipeline regression

```
$ python tools/harness-compare.py --selftest
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, a silent one refused, an incomplete row refused)
rc=0        (75.81 s wall)
```

The stub harnesses still cover first-run, assisted, no-attempt and slow-clock rows, and the silent harness is still
refused by the canary. The Claude bridge is closed after each harness row and in the run's `finally`, so a refused
row cannot leave a listening proxy behind.

## Correction: `total_cost_usd` is the client's estimate, not a bill

The session JSON of the run above reports `"total_cost_usd":1.289795`, `"input_tokens":251584` and
`"modelUsage":{"claude-opus-5[1m]":{...}}` - while the bridge log shows every request arriving at our server and the
fixed counters moving. Those fields are computed by Claude Code from its own model-price table, so they are the
same shape of number whether the request went to Anthropic or to a local proxy.

Consequence for the record: the aborted third run's `$3.42` (and the `0.346` / `345649` in one session JSON) was
this client-side estimate, not evidence of API spend. The observation that mattered then was the still server
counters; the canary now measures that directly, and it is the only routing proof this comparison accepts.

## Not done, and why

- One task, one session, one run: Claude Code scored 1/1 on `docs-gate-empty-document` in 5.50 min. That is a
  proof of the route, not a 12-task verdict, and no other row is claimed here.
- Not translated on purpose: thinking blocks (the local model is not a thinking model), `output_config`
  effort/format, `metadata`, `context_management` and cache-control hints. The title-generation call's JSON schema
  is ignored; the session still completed, and its title is cosmetic.
- The server's counters count evaluated prompt tokens, not the whole prompt: the client's own sum for this session
  was 251,584 input tokens while the report row reads 697, because llama-server reuses its prompt cache between
  turns. The report says "tokens from the server's `/metrics` counters", which is exactly what those numbers are;
  they are comparable with the other harness rows on the same counter, not with a billing statement.

## Fragility introduced

- The bridge pins the translation to what Claude Code 2.1.266 sends today (system blocks, a `system` role inside
  `messages`, 23 tool schemas, streaming). A new client shape will show up as an upstream 400 or an empty response,
  and the canary will refuse the row rather than score it.
- `--max-output 2048` must stay below llama-server's `-n`; the harness passes both, so a future `-n` change must
  move the bridge's cap with it.
- The context default of 32768 is a measurement, not a maximum: a longer task conversation can exceed it. A 12-task
  run should keep the measured preflight and check the bridge log for upstream 400s.

## Re-check 2026-12-14: the engine moved, the bridge still reaches the model

The acceptance command was run again on 2026-12-14 and first failed before loading any model:

```
harness-compare: no llama-server at D:/build/llamacpp-b12611/build-cuda/bin/llama-server.exe
rc=1
```

The b12611 Windows package had been re-extracted flat into `D:/build/llamacpp-b12611/` (directory `build-cuda/` no
longer exists; `D:/build/llamacpp-b12611/llama-server.exe` reports `version: 1.0.0-dev (build 12611, commit
690b87d88)`, the same build the 2026-12-05 run used). `tools/harness-compare.py` now resolves the binary across
both layouts (`LLAMA_PATHS` + `resolve_llama()`): `D:/build/llamacpp-b12611/llama-server.exe` first, the old
`build-cuda/bin/` path as fallback. Nothing about the bridge or the model changed.

The same acceptance command after that fix:

```
$ python tools/harness-compare.py --run --harnesses claude --tasks docs-gate-empty-document --out %TEMP%/bridge.md
...
harness-compare: claude measured tail - its sessions run at 1200 s (asked 600): a 900 s cap killed a cell that passed at 832.7 s (2026-12-06)
harness-compare: claude    canary ok (411 prompt token(s), 52.2 s)
harness-compare: claude    docs-gate-empty-document         first_run
harness-compare: wrote C:\Users\kevin\AppData\Local\Temp\bridge.md
rc=0        (366.68 s wall)
```

`%TEMP%/bridge.md`, written by the tool:

| harness | version | attempted | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|---|---|
| claude | 2.1.266 (Claude Code) | 1/1 | 1/1 | 1/1 | 4.32 | $0.0000 | 691/19 |

The scratch (`C:\Users\kevin\AppData\Local\Temp\harness-compare-2026-12-14-h3t08aje`, kept) carries the route
proof: `runs/harness-claude/bridge.log` has 10 `POST /v1/messages` lines - one canary (`in=16840`, `stop=stop`) and
9 task requests from `in=17004` to `in=22668`, all with `model=Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS` and
`tools=23`; `runs/claude/docs-gate-empty-document/repo/docs/SEEDED-EMPTY-DOCUMENT.md` is gone; and the acceptance
transcript ends `check-docs: ok`, `exit=0`.

Bridge and pipeline self-checks on the same tree:

```
$ python tools/claude-bridge.py --selftest
claude-bridge: selftest ok (translation both ways, stream order, and an empty upstream cannot turn a seeded task green)
rc=0

$ python tools/harness-compare.py --smoke --only claude
smoke: claude    2.1.266 (Claude Code) | exit=0 1.2s requests=1 REACHED THE MODEL
smoke: every harness reached the endpoint (Claude Code through its Messages API bridge)
rc=0
```
