# Evidence - the-claude-arm-proves-it-reaches-the-model-before-it-is-scored (2026-12-14)

Row `the-claude-arm-proves-it-reaches-the-model-before-it-is-scored`. The Claude arm must prove it reaches the fixed
model before it is scored: a zero-token canary session makes the arm `unavailable`, and now quotes the last lines of
the bridge log so the reason is readable.

## What changed (2026-12-14)

`tools/harness-compare.py`:

- `Harness.log_tail()` / `Harness.log_label` (base returns empty); `ClaudeHarness.log_tail()` reads the last 800
  characters of its `bridge.log`, and `ClaudeHarness.log_label` is `bridge log`.
- `canary()` appends ` - last lines of its bridge log:\n<tail>` to the `unavailable` reason when a session moved zero
  server prompt tokens and the harness owns a log. The report's "Unavailable, and why" section and the results file
  carry that tail with the refusal.
- `SilentStubHarness` (the selftest's no-traffic harness) writes `silent-stub: no request was sent to the model` to
  its `session.log`; the selftest asserts the canary refusal contains both `last lines of its stub log` and that
  line. Measured 2026-12-14: `python tools/harness-compare.py --selftest` ->
  `harness-compare: selftest ok (... a silent one refused ...)` exit 0 in 187.35 s.

`tools/claude-bridge.py` was not changed; its selftest stayed green:
`claude-bridge: selftest ok` exit 0 in 2.97 s.

## The acceptance run of record: docs/HARNESS-COMPARE-2026-12-06c.md

Produced by `python tools/harness-compare.py --run --harnesses plain,claude --ctx 65536 --timeout 900` on
2026-12-06 (commit `a39cb3f`), revised 2026-12-06 for its prompt-order correction. Verified 2026-12-14 against the
committed results file:

```
$ jq -s '[.[]|select(.kind=="attempt" and .harness=="claude")] |
    {attempts:length, first_run:(map(select(.outcome=="passed" and .session==1))|length),
     tokens_in:(map(.tokens.in)|add), tokens_out:(map(.tokens.out)|add)}' \
    docs/HARNESS-COMPARE-2026-12-06c.results.jsonl
{"attempts":12,"first_run":10,"tokens_in":5649,"tokens_out":1365}
```

Regenerated from that file alone with today's tree:

```
$ python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06c.results.jsonl --out %TEMP%/hc-06c-check.md
harness-compare: wrote C:\Users\kevin\AppData\Local\Temp\hc-06c-check.md
  corrections: 1 rendered in the report
| claude | 2.1.266 (Claude Code) | 12/12 | 10/12 (95% CI 0.516-0.979, n=12) | 10/12 (95% CI 0.516-0.979, n=12) | 121.98 | 12.20 | $0.0000 | 5649/1365 | 701 |
```

Claude attempted 12/12, and the 5649/1365 tokens are the fixed server's counter totals (not client estimates).
Note: the 12-task run was not repeated on 2026-12-14; the claude arm's measured session tail runs at the 1200 s floor
and a 12-task pair takes roughly two hours (06c was 121.98 min for claude alone), beyond this row's 60-minute budget.

## Fresh route proof on the 2026-12-14 tree

One claude session at the same served context and asked timeout:

```
$ python tools/harness-compare.py --run --harnesses claude --tasks docs-gate-empty-document \
    --ctx 65536 --timeout 900 --out %TEMP%/hc-claude-canary-20261214.md
harness-compare: machine at start - 38.0 GiB free, 31.6 GiB commit headroom, 0 worker(s), 0 inference process(es), 0 supervisor(s)
harness-compare: claude measured tail - its sessions run at 1200 s (asked 900): a 900 s cap killed a cell that passed at 832.7 s (2026-12-06)
harness-compare: claude    canary ok (525 prompt token(s), 32.9 s)
harness-compare: claude    docs-gate-empty-document         first_run
harness-compare: wrote C:\Users\kevin\AppData\Local\Temp\hc-claude-canary-20261214.md
rc=0        (362.70 s wall)
```

| harness | version | attempted | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|---|---|
| claude | 2.1.266 (Claude Code) | 1/1 | 1/1 | 1/1 | 4.83 | $0.0000 | 547/18 |

`results.jsonl` carries 1 claude attempt (`outcome=passed`, `session=1`, `acceptance_rc=0`, `tokens={in:547,out:18}`)
and the harness record with `unavailable: null`. The scratch bridge log
(`C:\Users\kevin\AppData\Local\Temp\harness-compare-2026-12-14-owhw1noz\runs\harness-claude\bridge.log`) has 10
`POST /v1/messages` lines, all routed to `Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS` with `tools=23`, ending
`upstream stream usage in=20561 out=187 stop=stop`.

The canary line is printed during the run, not stored in the Markdown report; the report's token columns and the
results file's attempts are the same server-counter traffic the canary exists to prove.

## Checks after the edit

- `python tools/harness-compare.py --selftest` -> ok, exit 0, 187.35 s (includes the zero-token stub whose refusal
  now quotes its log tail).
- `python tools/claude-bridge.py --selftest` -> ok, exit 0, 2.97 s.
- `python tools/check-docs.py --root .` -> ok, exit 0.
- `python tools/check-claims.py --root .` -> ok, exit 0.

## Fragility

- The bridge log tail is capped at the last 800 characters; a chatty bridge can push the failing request's line
  out of the quoted tail, and the full log stays under the scratch directory named in the report.
- A canary session that hangs to its 180 s cap is killed; the bridge log then shows the last request received,
  which may be a mid-stream line rather than an error.
