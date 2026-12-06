# Plan loop, 2026-12-05: what the night taught about supervision

Every entry carries the measurement that produced it. Nothing here is a plan; it is the record of the loop being run.

## 1. A stopped supervisor does not stop its sessions (local-llm-lab, harness-lab)

Both repositories printed `stopped before starting: the kept tree ... could not be removed ... Permission denied` and
ran **zero rounds for an hour**. The previous round's `omp.exe` sessions were alive with their working directory inside the
worktree; Windows cannot unlink a directory that is a process's cwd. They survived because the supervisors were stopped
with `Stop-Process`, which never runs the cleanup path that stops its own sessions.

- Fix in the driver (`iimage` 6204acc): `Remove-KeptTree` stops the sessions whose `--cwd` is under the tree, retries the
  delete, and if it still fails **renames the tree aside and prunes**. The archived branch is the record; a locked
  directory costs a log line, not the night.
- Reaping by hand, if it happens again:
  `Get-CimInstance Win32_Process -Filter "Name='omp.exe'"` and match `--cwd` against `*-work`.

## 2. A zero round must say why (iimage b724ef7)

Both loops logged `summary: rounds=0 done=0 review=0 blocked=0 refused=0` every 90 s while the only runnable row was
`blocked` - i.e. the reason lived in SQLite and nowhere a reader looks. A zero now carries the ledger counts:
`nothing runnable (done=10, pending=0, blocked=1)`. Same rule as the first-run metric: a zero with no explanation is a
claim that nothing was worth doing.

## 3. An instrument that cuts its own answer is measuring itself

The paper form stopped mid-sentence at 395 words and the facts form lost its 25th item, both at the 512-token reply cap.
`knowledge_deep.py` now keeps `finish_reason`, marks a reply `truncated`, excludes it from `summarize_lengths`, reports
the exclusion count, raises the long-form cap to 1600, and `--cap-selftest` proves both the exclusion and the
all-truncated case (`local-llm-lab` e9dd81a, mirrored from `ai_bench/new-items-20261007`).

## 4. The twelve tasks are validators, not work units (filed as `a-task-is-a-seeded-defect-not-a-validator`)

`harness-compare` cannot compare harnesses on a task set whose acceptance passes on a clean repo: `python scripts/check.py`
returns "0 missing" before any agent acts. A comparison task must begin from a **seeded defect**, so the acceptance can be
red for the right reason and green only after work. `opencode` driving our own llama-server was verified
(`PILOT-OK`, 122 s) - feasibility is not the blocker; the task shape is.

## 5. What is running now

Corrected 2026-12-05 13:37, because this section was true at 07:00 and not at noon. Measured: **six**
`run-plan.ps1` supervisors live (iimage, kevin-long-resume-project, local-llm-lab and three more), 28.1 GiB free
physical, 24.7 GiB commit headroom, RTX 5070 with 12,227 MiB of which 2,450 MiB was in use. No inference process
resident (0 llama-server/llama-cli/llama-bench). The night's shape was: `local-llm-lab` pending 1 (the instrument
row, unblocked by hand), `harness-lab` pending 4, `model-pack-safety` idle - all four harness-lab rows but the
harness comparison have since landed.

## 6. A killed session is not a verdict (iimage 47615a3)

Stopping a supervisor mid-round left `session exited -1`, which the driver wrote as a verdict: the row became
`blocked` with `owner=w1`, and local-llm-lab then had *nothing runnable* until a person stepped in. A kill says nothing
about the task, so the row now returns to `pending`, the claim is released, the tree is cleared, and the log line says
`killed: <id> - its session was stopped, so the row is pending again (not a verdict)`.

## 7. PowerShell 5.1 mangles a multi-line `-c` argument (same commit)

The zero-round reason printed as an empty string because a here-string passed to `python -c` arrives split into pieces
and python exits silently. One line, measured: `done=10, pending=1`.

## 8. The dispatch suite is red on drift, not load (filed: `the-claim-case-proves-a-refusal`)

Quiet and loaded runs both show 6 of 651. `case 2d` prints no `claim refused` for a live claim record and runs a
session anyway (hook 3 times where 2 expected), so a task pinned by name appears to bypass the claim policy; `case 3`
is downstream of it; `case 2` fails only on message order (the fact - a weakened test blocks the row - is correct). The
earlier `case 1` junction failures did **not** reproduce quiet: those were two workers compiling at the same time.

## 9. The comparison landed, and the fourth harness is a measured exclusion (2026-12-05 20:15)

Row `the-harnesses-are-compared-on-our-tasks` is **blocked on Claude Code**, not on the work it set out to do. The
artifact exists: `docs/HARNESS-COMPARE-2026-12-05.md`, written by `tools/harness-compare.py --run` at 20:10 against
one fixed model (`Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS`, llama.cpp build 12611, port 8099, 32768-token context,
300 s per session, at most two sessions per task):

| harness | first_run | assisted | minutes | cost_usd | tokens in/out |
|---|---|---|---|---|---|
| omp 19.4.5 | 12/12 | 12/12 | 22.88 | $0.00 | 5,756 / 1,092 |
| codex 0.158.0 | 7/12 | 7/12 | 39.08 | $0.00 | 6,079 / 1,384 |
| opencode 1.17.15 | 3/12 | 5/12 | 51.58 | $0.00 | 8,177 / 1,279 |
| claude 2.1.266 | unavailable | - | - | - | 0 / 0 |

Four runs were needed and the first three were stopped, each on a defect that would have published a wrong number:

1. a 300 s session budget returned after 11.3 min and then 37.0 min, because killing a `.cmd` wrapper left
   `opencode.exe` holding the pipes - the budget was fiction until the whole tree was killed;
2. codex scored 0/12 with every command `rejected: blocked by policy` under `--sandbox workspace-write` - it scored a
   repository it could not read, and the fix was full access on a throwaway copy;
3. **Claude Code, pointed at 127.0.0.1:8099, ran 11 sessions against the real Anthropic API for $3.42** while the
   local counters stayed still; a 200 on `POST /v1/messages` could not tell, so the tool now canaries every harness
   and refuses a row whose traffic does not move the server's counters.

Variance, measured: omp scored 11/12 in the aborted first run and 12/12 here on the same tasks and budget. One run is
not a verdict.

Follow-up filed: `our-endpoint-cannot-drive-claude-code` - a translating proxy (Anthropic messages + tool_use to chat
completions) is what would make the fourth row a number; the row is blocked until then.

## 10. A claim record with no pid holds a file and refuses every row that needs it (2026-12-05 21:20)

Observed on this repository after the comparison landed. Two pending rows (`our-endpoint-cannot-drive-claude-code`,
`the-comparison-records-each-attempt-and-refuses-an-oversized-prompt`) both declare `tools/harness-compare.py`, and
for twenty minutes every round printed:

```
claim: the-harnesses-are-compared-on-our-tasks is held for the same task by pid  (tools\harness-compare.py) - a concurrent worker, not this driver
claim refused: the-harnesses-are-compared-on-our-tasks - tools\harness-compare.py is held by in-flight the-harnesses-are-compared-on-our-tasks
```

with `summary: rounds=0 ... nothing runnable (blocked=1, done=17, pending=2)` - two rows pending, none runnable. The
pid is empty in that line: a claim record whose `pid` cannot be read was treated as a live worker, so it held its
file against both pending rows *and* refused the row it named. The registry's own rule (`Test-LiveClaim`: "a record
we cannot parse is not evidence") is not what happened.

It cleared on its own when the driver rewrote the registry at 21:17 and started the bridge row (claim pid 8252,
worker 68588 in `harness-lab-work/our-endpoint-cannot-drive-claude-code`), so this is recorded as the mechanism, not
as an open outage. The fix belongs to the driver: a record with no readable pid must be dropped and announced, as
the pid-is-gone case already is. The iimage row `the-claim-case-proves-a-refusal` is the same family.

Follow-up work is now the loop's: the claude-bridge row is claimed and running, and the comparison row stays blocked
until a bridge makes its fourth row a measurement.
