# Evidence - the-determinism-gate-runs-first (2026-12-05)

## Change

`tools/check-determinism.py` (new) is the cheapest standard in front of any claim about accuracy:
the same input goes through the same responder twice, and if the replies differ the tool refuses
to report. Measured 2026-12-04: f16 against itself produced two different 25-fact lists at
temperature 0 on 16 CPU threads - so a single run cannot attribute a difference to a change.

Responder contract - any program, not one engine's API:

```
<command>   receives the prompt on stdin, writes one reply on stdout, exits 0
```

```
python tools/check-determinism.py --cmd "<responder>" --input prompt.txt [--repeat 2]
python tools/check-determinism.py --cmd "<responder>" --text "one sentence"
python tools/check-determinism.py --selftest
```

- Default is two runs of one input; `--repeat N` compares N. `--label` names the responder in the
  pass/refusal line. `--report PATH` writes a JSON record (command, input hash, run count, reply
  hash and text) **only** when the runs agree; a divergent run writes nothing, which is the
  "refuses to report" half made concrete.
- Exit 0 identical, exit 1 REFUSED (divergent replies, or an empty reply every time), exit 2 the
  responder itself failed (non-zero exit, timeout, unreadable input). A crashed responder is never
  green.
- Comparison is on the reply after normalising line endings and trailing blank lines; every other
  character difference is a refusal. The divergence is named by character position and by the
  whitespace-delimited token on each side, so a refusal says `token '42'` vs `token '24'` rather
  than "the outputs differ".

Non-vacuity runs inside every invocation (unless `--no-selftest`): a temporary directory holds
stub responders, and the CLI is invoked on itself as a subprocess - stable must exit 0 and write
its report, the one-token flip must exit 1 with `REFUSED flip` and both tokens, the flip's report
must not exist, a responder that exits 3 must exit 2, `--repeat 3` must compare three runs, and a
silent responder must be refused as an empty reply. A determinism gate that has never refused
anything is green over nothing (README rule 7).

## Acceptance, run 2026-12-05

CLAIM | gate: python tools/check-determinism.py --selftest exits 0 | date: 2026-12-05 | evidence: docs/evidence/the-determinism-gate-runs-first.md

```
$ python tools/check-determinism.py --selftest
  selftest stable:   ok
  selftest report:   ok
  selftest flip:     ok
  selftest no-report: ok
  selftest crash:    ok
  selftest repeat:   ok
  selftest silent:   ok
check-determinism: selftest ok (stable passed; one-token flip REFUSED by name; refusal wrote no report; crashing responder exited 2; three runs compared; two empty replies refused)
exit=0
```

The flip stub emits `the answer is 42` on its first call and `the answer is 24` on its second; the
refusal read `REFUSED flip` and carried `token '42'` against `token '24'`. That is the "a stub
responder that flips one token is REFUSED by name and a stable one passes" half of the acceptance,
proven by the same CLI the real run uses.

### A real run whose two replies differ exits 1

Responder written outside the repository (a real subprocess, `--no-selftest` so this is the gate's
own run), alternating one token per call:

```
$ python tools/check-determinism.py --cmd "python $TD/alternating.py" \
    --label alternating-real --input "$TD/prompt.txt" --report "$TD/refused.json" --no-selftest
check-determinism: alternating-real: 2 run(s) of one input (sha256=be75ce1d216fa3da, 19 bytes)
  run 1: 16 bytes, sha256=ff29438fb7a23c7e
  run 2: 16 bytes, sha256=fb2ef1d538a5137b
check-determinism: REFUSED alternating-real: 2 run(s) of one input produced 2 different replies
  first difference: run 1 vs run 2 at character 14
    run 1: 'answer is 42'  token '42'
    run 2: 'answer is 24'  token '24'
  a difference between two runs of one input cannot be attributed to a change
  report not written: C:/Users/kevin/AppData/Local/Temp/tmp.mwsrnij45C/refused.json (a divergent run is not a measurement)
exit=1
```

`refused.json` was absent after the run. The stable responder through the same path (`--input`
file, report requested) exited 0, printed `identical across 2 run(s) - deterministic`, and wrote:

```
check-determinism: stable-real: 2 run(s) of one input (sha256=be75ce1d216fa3da, 19 bytes)
  run 1: 16 bytes, sha256=ff29438fb7a23c7e
  run 2: 16 bytes, sha256=ff29438fb7a23c7e
check-determinism: stable-real: identical across 2 run(s) - deterministic (reply sha256=ff29438fb7a23c7e, 16 bytes)
  report written: C:/Users/kevin/AppData/Local/Temp/tmp.mwsrnij45C/stable.json
check-determinism: ok
exit=0

{
 "label": "stable-real",
 "command": "python C:/Users/kevin/AppData/Local/Temp/tmp.mwsrnij45C/stable.py",
 "input_sha256": "be75ce1d216fa3da",
 "input_bytes": 19,
 "runs": 2,
 "deterministic": true,
 "reply_sha256": "ff29438fb7a23c7e",
 "reply": "the answer is 42"
}
```

so `--report` is proof the run happened, not a free pass.

Other edge cases, same session:

```
$ python tools/check-determinism.py --cmd "python $TD/silent.py" --label silent-real --text q --no-selftest
check-determinism: silent-real: 2 run(s) of one input (sha256=8e35c2cd3bf6641b, 1 bytes)
  run 1: 0 bytes, sha256=e3b0c44298fc1c14
  run 2: 0 bytes, sha256=e3b0c44298fc1c14
check-determinism: REFUSED silent-real: every run returned an empty reply - nothing to measure
exit=1

$ python tools/check-determinism.py --cmd "python $TD/boom.py" --label boom-real --text q --no-selftest
check-determinism: boom-real: 2 run(s) of one input (sha256=8e35c2cd3bf6641b, 1 bytes)
check-determinism: responder FAILED on run 1: exited 3 (stderr: boom)
check-determinism: a failed responder is not a measurement
exit=2

$ python tools/check-determinism.py --no-selftest
check-determinism.py: error: --cmd is required: a responder that reads the prompt on stdin and prints one reply (--selftest needs neither)
exit=2
```

### The repository gate still passes

CLAIM | gate: python tools/check-docs.py --root . exits 0 | date: 2026-12-05 | evidence: docs/evidence/the-determinism-gate-runs-first.md

```
$ python tools/check-docs.py --root .
check-docs: 142 markdown file(s) under C:\Users\kevin\harness-lab-work\the-determinism-gate-runs-first
check-docs: ok
exit=0
```

`python tools/check-claims.py --root .` also exits 0 (10 marked claims, including this file's two).

## Limitation

The gate proves that the runs it made agree, nothing more. It cannot prove an engine is
deterministic beyond those runs: with `--repeat 2` a responder that flips on one call in a
thousand passes most of the time. `--repeat` is the knob: use it against the same input the claim
will be made from, and record the count. The refusal above was produced by a responder that
alternates by construction, so the gate was shown a violation on demand rather than waiting for
sampling noise to supply one.

The gate also does not choose the input. It is the same-input check, so the prompt file is part of
the evidence a claim should name - the report records `input_sha256` for exactly that reason.

It does not replace the resource gates: running a local model through it is still a load, and the
one-inference-workload rule applies before the command starts.

## Re-verified 2026-12-14 (row re-queued; tool unchanged from 22a481b)

The tool already landed in 22a481b and this branch inherited it; the row was pending again, so
every acceptance item was re-run on 2026-12-14 before touching anything:

```
$ python tools/check-determinism.py --selftest
  selftest stable:   ok
  selftest report:   ok
  selftest flip:     ok
  selftest no-report: ok
  selftest crash:    ok
  selftest repeat:   ok
  selftest silent:   ok
check-determinism: selftest ok (stable passed; one-token flip REFUSED by name; refusal wrote no report; crashing responder exited 2; three runs compared; two empty replies refused)
exit=0

$ python tools/check-determinism.py --cmd "python <tmp>/alternating.py" --label alternating-real \
    --input <tmp>/prompt.txt --report <tmp>/refused.json --no-selftest
check-determinism: alternating-real: 2 run(s) of one input (sha256=da2433310e0e3061, 20 bytes)
  run 1: 16 bytes, sha256=ff29438fb7a23c7e
  run 2: 16 bytes, sha256=fb2ef1d538a5137b
check-determinism: REFUSED alternating-real: 2 run(s) of one input produced 2 different replies
  first difference: run 1 vs run 2 at character 14
    run 1: 'answer is 42'  token '42'
    run 2: 'answer is 24'  token '24'
  a difference between two runs of one input cannot be attributed to a change
  report not written: C:\Users\kevin\AppData\Local\Temp\tmp.yl9QpH4v7u\refused.json (a divergent run is not a measurement)
exit=1
REPORT_ABSENT

$ python tools/check-docs.py --root .
check-docs: 176 markdown file(s) under C:\Users\kevin\harness-lab-work\the-determinism-gate-runs-first
check-docs: ok
exit=0
```

CLAIM | gate: python tools/check-determinism.py --selftest exits 0 and a divergent real run exits 1 | date: 2026-12-14 | evidence: docs/evidence/the-determinism-gate-runs-first.md
