# What our local harness is built on (verified 2026-12-05)

A side-chat answer this morning said *"omp is not a fork of Pi"*. That was inference from interfaces, and the binary
contradicts it.

## Evidence

```
strings C:\Users\kevin\.local\bin\omp.exe | grep -oiE "@mariozechner/[a-z0-9._-]+|pi-ai|pi-agent|pi-tui|pi-mono" | sort | uniq -c | sort -rn
    813 pi-ai
    745 pi-tui
     54 pi-agent
```

`pi-ai`, `pi-tui` and `pi-agent` are the `@mariozechner/pi` package family - the stack behind `pi`, Mario Zechner's coding
agent. `omp --version` reports **omp/19.4.4**, and the plan layer above it is unambiguously ours (PowerShell: `run-plan.ps1`,
`rounds.ps1`, `docs/rows`, the gates).

## What follows, and why it changes the comparison

| layer | whose it is | evidence |
|---|---|---|
model/agent/tui runtime | **Pi's** (`pi-ai`, `pi-agent`, `pi-tui`) | the strings above |
provider wiring, config, sessions | ours on top of Pi's runtime (`~/.omp/agent/config.yml`, JSONL sessions, `__omp_supervised`, `__omp_worker_daemon`) | process tree names, config |
plan loop, ledgers, rows, gates | **ours**, and this is where every bug and fix of the last two nights has lived | `iimage/scripts/run-plan.ps1`, `harness-lab/tools/*`, `docs/rows` |

So a benchmark of **omp vs Pi** compares two front-ends on the same substrate; the informative comparison is **omp vs
OpenCode, Codex and Claude Code**, which share no runtime with us. This machine already has three of the four:

```
opencode  1.17.15   C:\Users\kevin\AppData\Roaming\npm\opencode.cmd
codex     0.158.0   C:\Users\kevin\AppData\Roaming\npm\codex.cmd
claude    (CLI)     C:\Users\kevin\.local\bin\claude.exe
omp       19.4.4    C:\Users\kevin\.local\bin\omp.exe   (Pi runtime + our plan layer)
```

## The measurement this makes possible

One fixed model served by our own `llama-server` (OpenAI-compatible, so all four can drive it), the **12-task seeded set**,
scored by **first-run pass rate, assisted pass, minutes and cost per task** - the metrics we built this week. That is row
`the-harnesses-are-compared-on-our-tasks`, and its value is that it replaces somebody else's leaderboard with our substrate.

That "all four can drive it" was wrong on 2026-12-05 and is corrected here, measured:

- **omp** and **opencode** need a provider block only (omp's `models.yml` under a private agent dir; opencode's
  `opencode.json` with `@ai-sdk/openai-compatible`). Both reached our server on their first attempt.
- **codex 0.158.0** no longer supports `wire_api = "chat"`; it drives our server through `/v1/responses`, which
  llama.cpp b12611 serves. Its home also cannot live under `%TEMP%`.
- **Claude Code** speaks the Anthropic Messages API, which llama-server does not serve, so it is given a translating
  endpoint: `tools/claude-bridge.py` accepts `/v1/messages` (streaming and not), system blocks, `tool_use` /
  `tool_result` and tool schemas, and drives `/v1/chat/completions`. Measured 2026-12-05 with a one-task run: the
  canary saw 675 of the fixed server's prompt tokens for a Claude Code session, the session's acceptance came back
  green, and the bridge log carried every request. Earlier that day the same harness, pointed straight at the
  server, was declared unavailable because its traffic did not move those counters - a status code is not evidence
  of routing, and the canary is.

One correction that the bridge run forces: Claude Code's session JSON reports `total_cost_usd` and `input_tokens`
from its own model-price table, not from a server. The run through the bridge still printed
`total_cost_usd: 1.289795` and `input_tokens: 251584`, so those fields cannot be used as evidence that traffic went
to Anthropic - the earlier `$3.42` was the same client-side estimate, not a bill. Routing is measured by the fixed
server's counters, and only by those.

So all four are comparable on this substrate, with Claude Code through the bridge. The exact invocations and the
full measurement record are in `docs/evidence/the-harnesses-are-compared-on-our-tasks.md` and
`docs/evidence/our-endpoint-cannot-drive-claude-code.md`.
