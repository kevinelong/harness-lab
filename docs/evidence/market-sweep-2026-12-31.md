# Evidence: market sweep 2026-12-31

Row `market-sweep-2026-12-31`. What was fetched, what was checked against this tree, and the commands with
their output. Nothing below is a run of third-party code, a model call or a benchmark: this row is research,
filing, and three local measurements of this repository's own tools.

## 1. Sources, fetched 2026-12-31

Fetched directly with the GitHub API (`gh api repos/<owner>/<repo>/pulls/<n>`, `.../issues/<n>` and
`.../releases/latest`) between 2026-12-31 18:30 and 18:50 local; the UTC clock was `2027-01-01T02:45:07Z`,
so PRs merged after ~16:00 local carry UTC dates of 2027-01-01 and are dated 2026-12-31 local in the sweep.
Fields below are values returned by the API, not inferred.

| source | fetched as | created | merged/closed | version field | claim used |
|---|---|---|---|---|---|
| https://github.com/UKGovernmentBEIS/inspect_ai/pull/7645 | GitHub API pull | 2026-12-27T08:54:17Z | merged 2026-12-31T17:18:42Z (`85f59c41418fc276b59dea1f9ab65458db1a6bdd`) | latest release 0.3.299 (2026-12-29T21:36:11Z) | a Chat Completions stream reporting usage then an intermediate (0,0,0) finish chunk before the final totals must preserve prior non-zero usage; a stream ending on zero after reporting usage still raises ValueError |
| https://github.com/kunchenguid/no-mistakes/pull/1981 | GitHub API pull | 2026-12-30T12:09:40Z | merged 2026-12-30T13:56:17Z (`e83ee342024ee83394792c1d2e1159feef0325d9`) | latest release v1.106.1 (2026-10-31T05:17:34Z) | nine commit-identity tests failed under an ambient git identity because GIT_AUTHOR_*, GIT_COMMITTER_* and injected GIT_CONFIG_* outrank fixture user.*; setup now unsets them, with regression tests under a foreign identity |
| https://github.com/microsoft/agensh/issues/73 | GitHub API issue | 2026-12-30T22:29:39Z | open | latest release v1.6 (2026-12-29T14:29:41Z) | a case missing grounds gives ran=0 failed=0 invalid=1 skipped=0 and exit 0; the tester prints "no case fails", the same headline as a passing case; the headline should show what ran (0 checked, 1 invalid / 1 passed, 1 skipped) without treating a skip as failure |
| https://github.com/NVIDIA/SkillEvaluator/pull/1230 | GitHub API pull | 2026-12-29T17:02:44Z | merged 2027-01-01T02:19:57Z UTC = 2026-12-31 local (`d2f49e2fabcf92d0e6cef584aeb8135417f1d7b7`) | latest release v1.5.0 (2026-12-16T03:46:58Z) | a Python script skipped by lint for a syntax error was counted as checked in the success summary; details now separate checked from skipped ("Checked 0 script(s); skipped 1 due to syntax errors: ...") |
| https://github.com/EveryInc/compound-engineering-plugin/pull/2300 | GitHub API pull | 2027-01-01T02:27:31Z UTC | merged 2027-01-01T02:34:09Z UTC = 2026-12-31 local (`8a3dd33352e844d03bb2059e27fa23cf552313f6`) | latest release compound-engineering-v3.43.0 (2026-12-28T07:00:18Z) | AFG reported only the first conflicting local policy setting; both policy and begin now name every conflicting fixed key in a stable order |
| https://github.com/amd/gaia/pull/12205 | GitHub API pull | 2026-12-31T15:58:54Z | merged 2026-12-31T17:03:54Z (`216e5d3ed9f66e25dd18022e38230bc52aec3c1b`) | latest release v0.28.2 (2026-12-26T04:12:52Z) | the RC16 code search job finished successfully while five cases showed a damaged index looking like no matches; missing/empty/truncated/outdated metadata now gives a reason and a rebuild command |
| https://github.com/vercel-labs/skills/issues/3482 | GitHub API issue | 2026-12-31T09:22:52Z | open | latest release v1.13.1 (2026-12-29T10:14:26Z) | a failed per-repository GitHub tree check leaves a partial update count ("1 global skill has new updates" when two were checked and one failed) instead of skipping the notice |
| https://github.com/EveryInc/compound-engineering-plugin/pull/2288 | GitHub API pull | - | merged 2026-12-29T20:02:38Z (`640e37e69175`) | same repository | sibling of #1981: a fixture disables automatic Git maintenance in its own temporary home because inherited Git config raced its snapshot |

The issue #73 text's commit is `c52a3cd`; issue #3482's text names main at
`d39719a60cc463f507bec94c362b15b2bdd08a4e` (skills 1.13.1).

## 2. Our surface, checked by file and line (2026-12-31)

| claim | where | check |
|---|---|---|
| a zero-usage chunk after a non-zero one overwrites the bridge's totals to zero, with no end-of-stream validation | `tools/claude-bridge.py:318-324` (`usage`), `:326-341` (`finish`), `:462-511` (`_stream`, `translator.finish()` at `:508`) | read today and driven directly (section 3.1) |
| check-comments counts every discovered file in "record(s) checked" and prints ok when a record was skipped for too few rows | `tools/check-comments.py:35` (`MIN_ROWS = 3`), `:98-99` (skip returns True), `:145-157` (count is `len(files)`, then ok, exit 0) | read today and run (section 3.2) |
| fixtures set only `user.name`/`user.email` and inherit ambient `GIT_*` identity and config | `tools/claim-vs-git.py:167-172`, `tools/check-pushed-claims.py:143-148`, `tools/rounds.ps1:210-214,367-372,581-586`, `tools/test-rounds-views.ps1:61-66`, `tools/gate-nightly-stale-trunk.py:55-79`, `tools/gate-pushed-claim-checker.py:65-86`, `tools/gate-row-acceptance.py:58-63`, `tools/manager.py:2706-2761` | read today and run under a hostile environment (section 3.3) |
| every checker already reports all failures before exiting | `tools/check-docs.py:25,37-59,69-77,79-82`, `tools/check-claims.py:128-135,194-198`, `tools/protocol-check.ps1:7,12,128-131,133` | read today |
| a missing, empty, truncated or outdated `notes/INDEX.md` is a named failure, not an empty list | `tools/check-docs.py:68-77`, `tools/protocol-check.ps1:34-39`, `tools/gate-notes-index-fresh.py:44-53` | read today |
| a failed per-repository plan-status or `gh` read is unreadable, not zero or a complete count | `tools/manager-loop.ps1:91-93,117-139,144,181,212,239-240` | read today |
| no `Gate result`/`Acceptance result` parsing exists in tools (the held-PR rule is manager prose only) | `grep -rn 'Gate result\|Acceptance result' tools/*.py tools/*.ps1` returns only `tools/manager-loop.ps1:268` (the brief text) | read today; noted, not filed |

## 3. Measurements run on this tree

### 3.1 claude-bridge transient zero usage

```python
import importlib.util, io
spec = importlib.util.spec_from_file_location('cb', 'tools/claude-bridge.py')
cb = importlib.util.module_from_spec(spec); spec.loader.exec_module(cb)
buf = io.BytesIO()
t = cb.StreamTranslator('m', buf.write)
t.usage({'prompt_tokens': 21, 'completion_tokens': 2})
t.usage({'prompt_tokens': 0, 'completion_tokens': 0})
print('after transient zero:', t.input_tokens, t.output_tokens)
t2 = cb.StreamTranslator('m', buf.write)
t2.usage({'prompt_tokens': 21, 'completion_tokens': 2})
t2.usage({'prompt_tokens': 0, 'completion_tokens': 0})
t2.usage({'prompt_tokens': 33, 'completion_tokens': 4})
print('after zero then real:', t2.input_tokens, t2.output_tokens)
```

```
after transient zero: 0 0
after zero then real: 33 4
```

A stream that reports `21/2` and ends on `0/0` therefore finishes with `message_delta` usage `0/0`.

### 3.2 check-comments on a two-row record

```
$ tmp=$(mktemp -d)
$ printf '%s\n' '{"likes": 500}' '{"likes": 600}' > "$tmp/two.jsonl"
$ python tools/check-comments.py "$tmp/two.jsonl"
skip C:\Users\kevin\AppData\Local\Temp\tmp.84Z7OTzARB\two.jsonl: 2 row(s) < 3 - too few to judge a distribution
check-comments: 1 record(s) checked under C:\Users\kevin\AppData\Local\Temp\tmp.84Z7OTzARB\two.jsonl
check-comments: ok
rc=0
```

The record was skipped (`too few to judge`) yet counted as one checked and the run ended `ok`, exit 0.

### 3.3 git fixtures under a hostile inherited environment

The shell's own environment carries only `GIT_EDITOR`, `GIT_PAGER`, `GIT_SEQUENCE_EDITOR` and
`GIT_TERMINAL_PROMPT` (no identity or config injection). With an ambient config injection and a foreign
identity:

```
$ env GIT_CONFIG_PARAMETERS="'commit.gpgsign=true'" GIT_AUTHOR_NAME=Foreign GIT_AUTHOR_EMAIL=foreign@example.invalid GIT_COMMITTER_NAME=Foreign GIT_COMMITTER_EMAIL=foreign@example.invalid python tools/claim-vs-git.py --selftest
  File "...\tools\claim-vs-git.py", line 172, in selftest
    subprocess.run(['git', '-C', repo, 'commit', '-q', '-m', 'one'], check=True)
subprocess.CalledProcessError: Command '['git', '-C', '...\\claim-vs-git-selftest-...\\work', 'commit', '-q', '-m', 'one']' returned non-zero exit status 128.
rc=1

$ env GIT_CONFIG_PARAMETERS="'commit.gpgsign=true'" GIT_AUTHOR_NAME=Foreign GIT_AUTHOR_EMAIL=foreign@example.invalid GIT_COMMITTER_NAME=Foreign GIT_COMMITTER_EMAIL=foreign@example.invalid python tools/check-pushed-claims.py --selftest
gpg: skipped "Foreign <foreign@example.invalid>": No secret key
[GNUPG:] INV_SGNR 9 Foreign <foreign@example.invalid>
[GNUPG:] FAILURE sign 17
gpg: signing failed: No secret key

fatal: failed to write commit object
rc=1
```

## 4. Acceptance checks

```
$ python tools/gate-market-sweep-2026-12-31.py
check-task-set: 128 row(s) under C:\Users\kevin\harness-lab-work\market-sweep-2026-12-31\docs\rows
check-task-set: 12 task(s) under C:\Users\kevin\harness-lab-work\market-sweep-2026-12-31\tasks
check-task-set: ok
gate: OK - market sweep 2026-12-31 names 7 links and files 3 market row(s)
exit=0

$ python tools/check-task-set.py --root .
check-task-set: 128 row(s) under C:\Users\kevin\harness-lab-work\market-sweep-2026-12-31\docs\rows
check-task-set: 12 task(s) under C:\Users\kevin\harness-lab-work\market-sweep-2026-12-31\tasks
check-task-set: ok
exit=0

$ python tools/check-row-id-path.py --id <each new id>
a-skipped-record-is-not-counted-as-checked: 175 chars (limit 259) - OK
claude-bridge-keeps-usage-across-zero-chunks: 179 chars (limit 259) - OK
git-fixtures-clear-inherited-git-config: 169 chars (limit 259) - OK

$ python tools/check-claims.py --root . --no-selftest
check-claims: 46 marked claim(s) under C:\Users\kevin\harness-lab-work\market-sweep-2026-12-31
check-claims: ok
exit=0
```

The acceptance's second half - the three new rows carry `origin: market` with a source link and this sweep's
date (`2026-12-31`) in `note`: verified by the gate above (it loads each named row, requires
`origin == "market"` and a URL in `note`), and `jq` shows all three notes begin `Market 2026-12-31:`.

## 5. Files added

- `docs/market/2026-12-31.md`
- `docs/rows/a-skipped-record-is-not-counted-as-checked.json`
- `docs/rows/claude-bridge-keeps-usage-across-zero-chunks.json`
- `docs/rows/git-fixtures-clear-inherited-git-config.json`
- `docs/evidence/market-sweep-2026-12-31.md` (this file)

## 6. What is not evidence here

- The third-party numbers and rules (Cloudflare's chunk sequence, the nine failing tests, ran=0 invalid=1,
  the skipped-script count, the one-conflict message, the five RC16 cases, the "1 global skill" count) are
  their published PR/issue/release text. We did not reproduce them; no third-party code, model, benchmark
  or inference ran.
- `notes/INDEX.md` was not edited (the brief forbids it; plan-loop's bookkeeping regenerates it with
  `tools/notes-index.ps1`). The new worker note therefore makes the notes-index arm of `check-docs.py`
  stale on this branch until the driver's bookkeeping commit; `check-docs.py` was not used as an acceptance
  check here for that reason.
