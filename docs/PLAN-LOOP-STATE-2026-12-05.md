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

Corrected 2026-12-05 15:05, because this section was true at 07:00 and not at noon. Measured: **six**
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

## 9. The comparison instrument exists and its task set is 12; the run waits for the box (2026-12-05 15:10)

Row `the-harnesses-are-compared-on-our-tasks`, still pending. What is measured now:

- `tools/harness-compare.py` runs the whole pipeline offline (`--selftest`, 12 tasks x 4 stub harnesses, rc=0, 62.9 s)
  and points each real CLI at the model once (`--smoke`): omp 19.4.5, OpenCode 1.17.15 and Codex 0.158.0 reached the
  endpoint; Claude Code answered `POST /v1/messages` with 404 because our server speaks OpenAI chat completions and
  Responses, so it will be reported unavailable, never scored on nothing.
- The task set grew 4 -> 12 seeded defects (`check-task-set.py --seed-selftest`: every task clean=PASS, seeded=FAIL,
  fixed=PASS, 15.2 s). It covers three gates; the other instruments need inputs a copy cannot carry, and that is
  stated in the evidence instead of padded with validators.
- The row's blocked worktree was the previous attempt's `.hc/` scratch (`?? .hc/`), and the branch tip was an
  ancestor of master, so nothing was lost when it was removed. The tool now writes scratch to %TEMP% and `--selftest`
  proves the tree is byte-identical afterwards.
- **The real run is deferred, not done**: it is one inference workload of 12 tasks x 3 harnesses, and six supervisors
  are live on the box. Command and candidate model are in `docs/evidence/the-harnesses-are-compared-on-our-tasks.md`.
