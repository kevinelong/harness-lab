# Every attempt is on disk as it lands, and an oversized prompt is a named refusal

Task `the-comparison-records-each-attempt-and-refuses-an-oversized-prompt`. Measured 2026-12-05. The failure this
fixes is recorded in `docs/evidence/harness-compare-died-2026-12-05.md`: 15 attempts held in memory for two hours,
54 HTTP 400s read as harness verdicts, and no report.

## What changed, in `tools/harness-compare.py`

1. **`results.jsonl` is written as each attempt finishes.** `Results.write()` appends one JSON object, then flushes
   and `os.fsync`s it. `run_matrix()` calls it once per finished session, so a killed process cannot lose an
   attempt that already landed. The file is also the report's whole input.
2. **A prompt larger than the served context is refused by name before it is sent.** `Server.token_count()` asks
   the server's own tokenizer (`POST /tokenize`); a prompt count above `--ctx` is recorded as
   `refused: prompt N > ctx M`, before the repository is copied, seeded or a harness session starts. A server 400
   that still happens (the harness adds its own system prompt and tools, which the pre-check cannot see) is read
   out of the harness output by `refusal_from_output()` - both the measured text
   `request (35119 tokens) exceeds the available context size (32768 tokens)` and its comma-separated variant -
   and recorded in the same form.
3. **`--report <results.jsonl> --out <file.md>` regenerates the report from the file alone** (no model, no task
   set, no memory). `--run` renders its report through the same function, so the two can never disagree. The
   default results file is `docs/HARNESS-COMPARE-<date>.results.jsonl` (or beside a `--out` report); `--results`
   overrides it and the path is printed before the model loads.

### The file's schema (one JSON object per line)

| kind | when | carries |
|---|---|---|
| `run` | first line, before any attempt | schema, date, model, build, port, base_url, tasks (ids), harnesses, ctx, timeout, price_in, price_out, machine, override |
| `harness` | once availability is known | harness, version, unavailable (reason or null) |
| `attempt` | as each session finishes | harness, task, seed, seed_sha256, session, outcome, tokens {in,out}, seconds, prompt_tokens, tokenizer, changed, acceptance_rc |
| `end` | after the last attempt | complete: true |
| `meta` | after a scratch prune | scratch, scratch_kept |

`--report` refuses a file with no `run` record or a corrupt line, says `Partial results` and exits 1 when the
`end` record is missing, and treats `refused: ...` as incomplete (a refusal is not a harness verdict).

A real `results.jsonl` from the demonstration below (port is the throwaway stub server's):

```
{"ctx": 100000, "kind": "run", "model": "qwen3-coder-30b", "port": 56276, "price_in": 2.0,
 "price_out": 6.0, "schema": 1, "tasks": ["claims-gate-evidence-without-date", "docs-gate-not-utf8"],
 "timeout": 120}
{"harness": "demo-fix", "kind": "harness", "unavailable": null, "version": "stub (fix)"}
{"acceptance_rc": 0, "changed": true, "harness": "demo-fix", "kind": "attempt", "outcome": "passed",
 "prompt_tokens": 153, "seconds": 0.16479039192199707, "seed": "seed.py",
 "seed_sha256": "c151ad81acdce89da89521e493a967f44b2456de0f745eadfbfdfe14eddb84d2", "session": 1,
 "task": "claims-gate-evidence-without-date", "tokenizer": "tokenizer", "tokens": {"in": 7, "out": 5}}
{"acceptance_rc": 0, "changed": true, "harness": "demo-fix", "kind": "attempt", "outcome": "passed",
 "prompt_tokens": 137, "seconds": 0.17407488822937012, "seed": "seed.py",
 "seed_sha256": "c93427ea76bd02406aaa954365c412fb0e0b8230609f3b8268b1aebc843ce9c0", "session": 1,
 "task": "docs-gate-not-utf8", "tokenizer": "tokenizer", "tokens": {"in": 7, "out": 5}}
{"complete": true, "kind": "end"}
```

(The lines are wrapped here for reading; in the file each is one line.)

## What was measured

### The tool's own selftest

```
$ python tools/harness-compare.py --selftest
harness-compare: selftest ok (12 task(s) x 5 stub harnesses, a silent one refused, an incomplete row refused,
every attempt on disk, an oversized prompt refused, --report from the file alone)
exit 0, 82.75 s
```

The selftest now proves, with the real `tasks/` and a stub model server:

- one attempt record per executed session, matching the measured session count, and every record carrying
  `harness, task, seed, outcome, tokens, seconds` plus the seed's sha256;
- the rows rebuilt from the file (`first_run`, `assisted`, `sessions`, `per_task`, `minutes`, tokens) equal the
  in-memory rows the run measured;
- a `ctx 10` run records `refused: prompt 160 > ctx 10`, makes **no request beyond the canary**, starts no
  session, copies no repository, and the report names it in a `Refused` section and reports exit 1;
- a harness whose session printed the server's exact 400 is recorded as `refused: prompt 35119 > ctx 32768`, not
  counted as a pass or a failure; the comma-separated text is read too;
- `--report` on a complete file exits 0 with the table; on the partial file below it exits 1 and says
  `Partial results`;
- the first run of this selftest **failed**, naming `stub-silent`'s per-task cells as `{}` in memory and
  `not run` from the file - the test has teeth, and the fix made the file-derived row match.

The interruption is its own test, run as a child process: it kills the tool with `os._exit(9)` on the second
session (`argv` call three: canary, session 1, session 2), so no handler or `finally` runs. Result:

```
exit=9
{"harness": null, "kind": "run", ...}
{"harness": "stub-interrupted", "kind": "harness", ...}
{"harness": "stub-interrupted", "kind": "attempt", "outcome": "failed", "seconds": 0.1449...,
 "session": 1, "task": "claims-gate-evidence-without-date", "tokens": {"in": 7, "out": 5}}
  (no attempt for session 2 - it never finished; no end record)
$ python tools/harness-compare.py --report interrupted.jsonl --out PARTIAL.md
harness-compare: wrote ...\HARNESS-COMPARE-PARTIAL.md
  incomplete the results file is partial: it has no end record, so the report covers only the 1 attempt(s)
  that landed
exit 1
```

### The acceptance commands, end to end, in a throwaway directory

```
$ python tools/harness-compare.py --report .../results.jsonl --out .../HARNESS-COMPARE-2026-12-05.md
harness-compare: wrote ...\HARNESS-COMPARE-2026-12-05.md
exit 0
# ... header, then:
| harness | version | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|---|
| demo-fix | stub (fix) | 2/2 | 2/2 | 0.01 | $0.0001 | 14/10 |

# run again from an unrelated working directory (C:\Users\kevin\AppData\Local\Temp), absolute paths:
$ python .../tools/harness-compare.py --report .../results.jsonl --out .../report-from-elsewhere.md
harness-compare: wrote ...\report-from-elsewhere.md
exit 0
```

The second invocation is the `--report` claim: nothing in it reads `tasks/`, the model, or the tool's repository.

Refusal, as recorded and as reported:

```
harness-compare: demo-refuse claims-gate-evidence-without-date refused: prompt 156 > ctx 10
{"harness": "demo-refuse", "outcome": "refused: prompt 156 > ctx 10", "prompt_tokens": 156, "seconds": 0.0,
 "seed": "seed.py", "task": "claims-gate-evidence-without-date", "tokenizer": "tokenizer",
 "tokens": {"in": 0, "out": 0}}
model requests beyond the canary: 0
--report on the refusal file: exit 1
| claims-gate-evidence-without-date | refused: prompt 156 > ctx 10 |
## Refused, and why
- **demo-refuse / claims-gate-evidence-without-date**: refused: prompt 156 > ctx 10 - the request never
  reached generation, so this is not a harness verdict
```

## What this does not prove

- **No real model was loaded.** The lab gates (>=9 GiB free physical, >=8 GiB commit headroom, one inference
  workload, nothing resident) were left alone; every measurement above uses the tool's stub server. The
  pre-send tokenizer path is exercised against the stub's `POST /tokenize`; the real llama-server endpoint is the
  documented API but was not called in this turn. The 400 reader was exercised on the server's exact error text.
- **The pre-check counts our prompt only.** The harness's system prompt and tool schemas are added later, so a
  harness 400 can still arrive; that is why the output reader exists and why both are recorded in the same form.
  If `/tokenize` cannot answer, the fallback is a stated chars/3 overestimate, so it errs towards refusing.
- **`refused:` is an incomplete cell.** `--run` now exits 1 (and keeps its transcripts) when any attempt was
  refused, instead of publishing a report of zeros. That is deliberate; it is not a harness comparison.
- This branch changes only `tools/harness-compare.py` and this evidence; `results.jsonl` and the report are
  generated output of a run, written beside the report, never committed by the tool.

## Re-verified on the current tree (2026-12-14)

The implementation is already on `master`, merged at `05408e3` (`merge plan/the-comparison-records-each-attempt-and-refuses-an-oversized-prompt: ...`, carrying `2535bf5`). No code change was needed this turn; the row was re-dispatched after that merge, and its acceptance was re-run on the current tree (which has since gained ranking, per-solved and corrections rows).

### What was measured

- `python tools/harness-compare.py --selftest` -> **exit 0 in 185.05 s** over the 12 real tasks. The assertions covering this row's acceptance all passed: one `attempt` record per executed session with `harness, task, seed, outcome, tokens, seconds`; file-derived rows equal to in-memory rows; a `ctx 10` run records `refused: prompt 160 > ctx 10` with zero requests beyond the canary; `stub-400`'s exact server 400 is recorded `refused: prompt 35119 > ctx 32768`; a complete file passed to `--report` exits 0; and a child killed with `os._exit(9)` after one attempt leaves that attempt on disk with no end record, and `--report` on that partial file exits 1 with `Partial results`.
- `python tools/harness-compare.py --report docs/HARNESS-COMPARE-2026-12-06.results.jsonl --out <tmp>/regen.md` -> exit 0, report written from the results file alone.
- Working tree clean after the selftest (it wrote nothing into the repo).

### Correction (2026-12-14)

Point 2 above says the pre-send refusal happens "before the repository is copied, seeded or a harness session starts". Since `7ae4855` (2026-12-06) the copy and its seed are made **before** the prompt is built, so the prompt is measured against the real file list; a refusal is still recorded before any harness session starts or any request is sent, and the copy is then removed (`run_matrix` calls `shutil.rmtree(base)`, which the selftest asserts). The original measurement stands; only the ordering sentence was stale.
