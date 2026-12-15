# Evidence - token-saving-fine-tunes-report-two-numbers (2026-12-04)

## Change

`instruments/tokens_vs_accuracy.py` (new) measures a "fewer tokens, same accuracy" claim on both axes
for the same prompts. It asks the two `knowledge_deep` forms that a token-saving fine-tune changes the
most - `facts` ("list 25 checkable facts") and `paper` ("about 550 words") - and prints per form:

| column | what it is |
|---|---|
| `tokens/reply` | `usage.completion_tokens` from the engine when reported; otherwise a declared `approx(chars/4)` |
| `token source` | `usage` or `approx(chars/4)` - never an unlabelled estimate |
| `written` | facts listed / words written |
| `requested` | 25 / 550, parsed from the prompt itself |
| `kept` | written / requested - the axis a truncated answer loses first |
| `grounded` | fraction of sentences naming a corpus proper noun or a corpus figure |
| `numeric_ok` | numeric-claim accuracy against the corpus figures |

The grounding checks are a faithful copy of `local-llm-lab/instruments/knowledge-deep-mirror/knowledge_deep.py`
(`content_tokens`, `figures`, `verify_text`, the mid-sentence-capital entity rule, the pinned STOP set),
so a rate printed here means what a rate printed there means. `pdf` is accepted as a synonym for `paper`
because the row's acceptance writes "facts/pdf"; in `knowledge_deep` the one-page form is `paper`.

Why both numbers: our own gpt-oss run requested 25 facts and got 15, asked for 550 words and got 328.
Tokens fall when output falls; a lone token ratio reports that as an efficiency gain. The instrument
keeps the two numbers in one table, and `kept` makes the truncation visible instead of implicit.

A run with `--corpus` uses the pinned knowledge_deep corpus; without it the script uses a one-page
embedded sample and the output says so (`corpus:` line), rather than implying a verified corpus.

## Acceptance, run 2026-12-04

Command: `python instruments/tokens_vs_accuracy.py --selftest`

```
tokens_vs_accuracy: offline checks passed
STUB ENGINE (offline canned replies; not a model verdict)
corpus: embedded sample (1 page, not the pinned knowledge_deep corpus)
form   tokens/reply  token source     written  requested  kept  grounded  numeric_ok
------------------------------------------------------------------------------------
facts  188           approx(chars/4)  15       25         0.60  1.00      1.00
paper  524           approx(chars/4)  346      550        0.63  1.00      -
facts: 15 listed, 6 with a figure, 0 ungrounded (of 15 listed)
paper: 2 papers, 2 on subject, 1 distinct topics, mean 346 words, 524 tokens

STUB HTTP ENDPOINT (real request path, canned content; not a model verdict)
corpus: embedded sample (1 page, not the pinned knowledge_deep corpus)
form   tokens/reply  token source     written  requested  kept  grounded  numeric_ok
------------------------------------------------------------------------------------
facts  137           usage            15       25         0.60  1.00      1.00
paper  524           approx(chars/4)  346      550        0.63  1.00      -
facts: 15 listed, 6 with a figure, 0 ungrounded (of 15 listed)
paper: 1 papers, 1 on subject, 1 distinct topics, mean 346 words, 524 tokens
selftest ok
exit=0
```

What the selftest asserts (assertions, not printed prose): corpus entity and number extraction; the
usage path returns the engine's 137 and says `usage`; the no-usage path returns a labelled approximation;
the 15-of-25 facts reply scores `kept=0.60`; the 346-of-550 paper scores below 0.75; an empty reply
scores tokens 0, produced 0, grounded 0.0, numeric `None` (not a division by zero); and the real HTTP
request path through `EngineResponder` reads `usage.completion_tokens` and the `pdf` alias.

The CLI run path (the same code `--url` takes) was exercised through a stub endpoint in a second
process, not only in-process:

Command: `python instruments/tokens_vs_accuracy.py --url http://127.0.0.1:<port> --model stub-engine --forms facts,pdf --seeds 2`

```
SERVED MODEL: stub-engine at http://127.0.0.1:61503
corpus: embedded sample (1 page, not the pinned knowledge_deep corpus)
form   tokens/reply  token source     written  requested  kept  grounded  numeric_ok
------------------------------------------------------------------------------------
facts  137           usage            15       25         0.60  1.00      1.00
paper  506           approx(chars/4)  334      550        0.61  1.00      -
facts: 15 listed, 6 with a figure, 0 ungrounded (of 15 listed)
paper: 2 papers, 2 on subject, 1 distinct topics, mean 334 words, 506 tokens
sampling: temperature=0 seed=20261009 max_tokens=1024
CLI EXIT=0
```

An unknown form is refused rather than ignored (measured: `--forms reason` exits 2 with
`unknown form(s): reason`). A silently ignored flag would look like a default (SUBSTRATES review
question 3).

Command: `python tools/check-docs.py --root .`

```
check-docs: 112 markdown file(s) under C:\Users\kevin\harness-lab-work\token-saving-fine-tunes-report-two-numbers
check-docs: ok
```

## Not measured here

**No model was loaded or queried.** The row says the model run is Lane C, and this worktree holds no
model run: the tables above are canned replies over the real code and request path. A verdict on
Caveling 2 Mini's "43 % tokens at 100.5 % accuracy" needs the served model; the command is:

```
python instruments/tokens_vs_accuracy.py --url http://127.0.0.1:8080 --model <name> ^
    --corpus C:/Users/kevin/local-llm-lab/instruments/knowledge-deep-mirror/knowledge-deep-corpus-20261010.json ^
    --forms facts,paper --seeds 3 --json <result>.json
```

Until that run, every number about the claim stays `UNVERIFIED`.

Limits: grounding is a discriminator, not truth (a fact naming a real entity can still be false);
`facts` is one reply per model, so n=1; the embedded sample corpus is one page, which is why a live
comparison should pass `--corpus`. Token counts are the engine's own `usage` when it reports them, and
across engines those tokenisers differ - compare models on the same engine, or read the `token source`
column first.

## Re-verified 2026-12-14

The instrument is already on trunk at `a85de03` (2026-12-04); the row was re-served pending and no
instrument edit was needed. Checked on branch `plan/token-saving-fine-tunes-report-two-numbers`
at `6233291`.

Command: `python instruments/tokens_vs_accuracy.py --selftest`

```
tokens_vs_accuracy: offline checks passed
STUB ENGINE (offline canned replies; not a model verdict)
corpus: embedded sample (1 page, not the pinned knowledge_deep corpus)
form   tokens/reply  token source     written  requested  kept  grounded  numeric_ok
------------------------------------------------------------------------------------
facts  188           approx(chars/4)  15       25         0.60  1.00      1.00
paper  524           approx(chars/4)  346      550        0.63  1.00      -
facts: 15 listed, 6 with a figure, 0 ungrounded (of 15 listed)
paper: 2 papers, 2 on subject, 1 distinct topics, mean 346 words, 524 tokens

STUB HTTP ENDPOINT (real request path, canned content; not a model verdict)
corpus: embedded sample (1 page, not the pinned knowledge_deep corpus)
form   tokens/reply  token source     written  requested  kept  grounded  numeric_ok
------------------------------------------------------------------------------------
facts  137           usage            15       25         0.60  1.00      1.00
paper  524           approx(chars/4)  346      550        0.63  1.00      -
facts: 15 listed, 6 with a figure, 0 ungrounded (of 15 listed)
paper: 1 papers, 1 on subject, 1 distinct topics, mean 346 words, 524 tokens
selftest ok
EXIT=0
```

CLI run in a second process against a local OpenAI-compatible stub endpoint (real HTTP request
path, canned content; not a model verdict). `pdf` is passed to prove the alias:

Command: `python instruments/tokens_vs_accuracy.py --url http://127.0.0.1:<port> --model stub-engine --forms facts,pdf --seeds 2`

```
SERVED MODEL: stub-engine at http://127.0.0.1:49685
corpus: embedded sample (1 page, not the pinned knowledge_deep corpus)
form   tokens/reply  token source     written  requested  kept  grounded  numeric_ok
------------------------------------------------------------------------------------
facts  137           usage            15       25         0.60  1.00      1.00
paper  524           approx(chars/4)  346      550        0.63  1.00      -
facts: 15 listed, 6 with a figure, 0 ungrounded (of 15 listed)
paper: 2 papers, 2 on subject, 1 distinct topics, mean 346 words, 524 tokens
sampling: temperature=0 seed=20261009 max_tokens=1024
CLI EXIT=0
```

Command: `python tools/check-docs.py --root .`

```
check-docs: 210 markdown file(s) under C:\Users\kevin\harness-lab-work\token-saving-fine-tunes-report-two-numbers
check-docs: ok
EXIT=0
```

Also run: `python tools/check-claims.py --root .` -> `check-claims: 25 marked claim(s)`,
`check-claims: ok`, exit 0.

The served-model run against a real weights-loaded engine stays Lane C: no model was loaded in
this worktree. Command for that run is the one recorded above (llama-server `--url`, `--model`,
`--corpus` pinned knowledge_deep JSON, `--forms facts,paper --seeds 3`). Until then every number
about the fine-tune claim stays `UNVERIFIED`.
