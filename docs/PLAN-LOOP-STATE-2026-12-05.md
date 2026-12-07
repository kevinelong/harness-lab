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

## 9. The comparison landed with all four harnesses, and the denominators moved (2026-12-06 00:40)

`docs/HARNESS-COMPARE-2026-12-05b.md`, written from `docs/HARNESS-COMPARE-2026-12-05.results.jsonl` (51 attempts),
one fixed model (`Qwen3-Coder-30B-A3B-Instruct.i1-IQ4_XS`, llama.cpp b12611, port 8099, 32768 ctx, 300 s/session, at
most two sessions per task):

| harness | attempted | first_run | assisted | minutes | cost_usd |
|---|---|---|---|---|---|
| omp 19.4.5 | 12/12 | 11/12 | 11/12 | 25.59 | $0.00 |
| claude 2.1.266 (through tools/claude-bridge.py) | 11/12 | 9/11 | 9/11 | 53.71 | $0.00 |
| codex 0.158.0 | 10/12 | 6/10 | 6/10 | 29.32 | $0.00 |
| opencode 1.17.15 | 7/12 | 3/7 | 3/7 | 26.13 | $0.00 |

Eight of forty-eight task-attempts were refused before generation (`prompt N > ctx 32768`): opencode and claude send
the largest own prompts, and this 12 GB card serves 32k. The tool refuses by name and never counts a refusal as a
failed attempt - but the first rendering showed `first_run 3/12` for opencode regardless, which is the number a reader
would quote. Attempts are now the denominator and the refusal count is a column; `--report` rebuilt the file from the
results alone.

Five runs were needed, and the first three were stopped on defects that would have published wrong numbers:

1. a 300 s session budget returned after 11.3 min, then 37.0 min, because killing a `.cmd` wrapper left
   `opencode.exe` holding the pipes;
2. codex scored 0/12 with every command `rejected: blocked by policy` under `--sandbox workspace-write`;
3. **Claude Code, pointed at 127.0.0.1:8099, ran 11 sessions against the real Anthropic API for $3.42** while the
   local counters stayed still - a 200 on `POST /v1/messages` could not tell, so every harness is canaried now and a
   row whose traffic does not move the server's counters is unavailable, never scored.

Variance, measured: omp scored 11/12 in the aborted run 1 and 12/12 in run 4 on the same tasks and budget. One run is
not a verdict.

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

## 11. The first market sweep filed three rows, and two of five candidates were already ours (2026-12-06 00:55)

`docs/market/2026-12-06.md` (row `market-sweep-2026-12-06`, worker merged at `dbcfe3c`): five candidates read
directly today, each checked against this tree by file and line. Two are already done and say where the proof lives -
g-harness-evals **#23**'s "control corpus verified by execution" is `--seed-selftest` (`tools/check-task-set.py`), and
gstack-evals **#475**'s denominator/halt halves are the `attempted` column and `refused:` cells this repo added for
the comparison. Three are gaps and are rows, smallest first:

1. `a-stopped-round-names-the-work-it-left` (small) - from #21: a stop must name the row it left claimed, the pending
   count and the minutes; `tools/rounds.ps1` prints the exit code and nothing else.
2. `a-resumed-comparison-skips-a-cell-it-measured` (medium) - from #475 and OpenCode v2.4.5: `--run` truncates the
   results file (`Results.__init__` opens it `'w'`, `tools/harness-compare.py:1004`) where a restart must skip a
   completed cell and retry a refused one.
3. `the-comparison-carries-a-plain-arm` (medium) - from #528: four harnesses are ranked against each other and never
   against the model alone, so a ceiling hides the comparison.

Checked here before filing: the three specs carry `origin: market`, the two cited code facts are where the sweep says
(`:1004` open `'w'`, `:927` `HARNESS_CLASSES`, `:1463` `report_complete`), both source URLs answer 200 today, and
`check-task-set`, `check-docs`, `check-claims` are green (24 rows, 12 tasks). The loop will take the three in order.

## 12. The 64k/300s rerun answered the context question and exposed an unfair control (2026-12-06 12:20)

Row `the-harnesses-are-compared-on-our-tasks`, evidence updated. Two runs now differ only in context
(`docs/HARNESS-COMPARE-2026-12-05b.md` 32k/300 and `2026-12-06b.md` 64k/300): omp 11/12 at 32k against 6/12 (8 with
assistance) at 64k, opencode 3/12 against 2/12, codex 6/12 against 4/10, because a session at 64k costs **2.3x the
wall clock** (1.97 -> 4.63 min for omp) on a 12 GB card. Context bought nothing at a fixed budget.

Two findings, both fixed in `b887ed3`:

- **the plain control was unfair** - it was given the task text and no file contents, so it was asked to repair
  files it had never read (1/12). It now sees the copy's file list, the text of every path the seed touched, and a
  delete directive; its old 12 cells are the first definition's and are to be re-measured.
- a row with no token counters printed `$0.0000` beside `tokens unavailable`; cost is now unavailable too.

**claude's arm is the open work**: its canary stalled 186.8 s (no tokens) while another session's `plain,claude`
run held a second 64k server from 11:09, and this session's cargo builds overlapped it. The resume skips the 60
measured cells and runs claude's 12 when the box is quiet.

## 13. A new project: the phone gets its own client for the five verbs (2026-12-06 12:35)

`C:\Users\kevin\harness-manager-android` (**Fleet**, 0.1.1, private repo `kevinelong/harness-manager-android`,
`origin/main` = `800229b`): Kotlin/Compose over `tools/manager.py`'s surface - Fleet (counts and the last round line
verbatim, stamped `as of`), Rows (filter, Unblock with a confirmation and the server's own answer), Report, and a
Connect screen that keeps the token under an Android Keystore key. Built here: JDK 17 + SDK on `D:/android-sdk`
(platform 35, build-tools 35.0.0), Gradle caches on `D:/gradle-home` because C: has 8.4 GiB free, `app-debug.apk`
8,756,531 bytes, **5 JVM tests green** (the tailnet-only plain-http rule, `repos`, `rows`, `unblock`, `report`).

The concession is stated in the manifest and compensated in code: `usesCleartextTraffic=true` because the manager
serves plain HTTP on its 100.64/10 address and the tailnet is WireGuard; `UrlRules` refuses plain http anywhere else,
and a test pins that `100.200.0.1` is refused. Two limits are written in the README rather than discovered later:
rows carry `id/status/owner` only (the surface has no verb for a title; that text would be a file read by path), and
`manager.py` still holds **one** shared token, so per-device revocation is the next server change.

Not done: release signing (debug-signed APK), notifications, an in-tunnel TLS front, and installing it on the phone.

## 14. Per-device tokens: revocation that lands without a restart (2026-12-06 20:45)

`tools/manager.py` 0.2. The old shape read `MANAGER_TOKEN` once at `--serve`, so "revoke this phone" meant restarting
the service for every device - a shared secret with a restart as its only lever. Now a registry at
`%LOCALAPPDATA%\omp\manager-tokens.json` holds a **hash** per device with created/expires/revoked, and the service
**re-reads it when the file's mtime moves**, so a revoke is a 401 on that device's next request while the others keep
serving. `--issue/--rotate/--list/--revoke` are the four commands; audit rows now carry `manager/<device>`; a per-device
limit is 60 requests a minute (429 past it). The five verbs are untouched - `capability: repos, rows, last, report,
unblock` - because this changes who may call, not what exists.

Selftest, 14/14 PASS: unauth 401; device 200; legacy 200 only while a registry serves; unknown 401; unblock flips and
is idempotent; the audit names `manager/selftest-phone`; **revoked -> 401 with no restart**; rotation kills the old
value; expired 401; the registry contains no plaintext token; the 61st request in a minute 429s; `/exec` still 404.

Deployed and measured on the live surface (bound `100.83.169.1:8765`, pid 11736, log line `auth: 1 device token(s):
phone`): phone token **200**, old shared token **401**, no token **401**. The phone's token is
`%LOCALAPPDATA%\omp\manager-token-phone` (written once at issue, ACL-restricted like the old file);
`manager-start.ps1` no longer mints or passes the shared token when a registry exists.

Open: the APK is installed by Kevin but not yet exercised against this surface by me; notifications and an in-tunnel
TLS front remain v0.2. `docs/REMOTE-ACCESS.md` and the app README carry the new rotation steps.

## 15. The phone is blocked on its token, and the box can now prove which one arrived (2026-12-06 15:30)

Install went in, then a refusal: 0.1.2 reported "43 characters were sent" and the service refused it, while the same 43
characters from `manager-token-phone` answer **200** from this box and hash to the live registry record (`bc001147`).
0.1.2 fixed one real defect on the way - it saved the *trimmed* token while sending the field's *raw* text, so a paste
carrying the file's trailing newline failed every call in the session; 0.1.3 adds the SHA-256 prefix of exactly what it
sent to the refusal message, so the next attempt names the value.

The box side stopped guessing: a refusal logs `auth refused: presented chars=N sha256=xxxxxxxx`, and every response
logs `request <METHOD> <path> -> <code> device=<id>`, because after the refusal the log was silent for twenty minutes
and there was no way to tell "the app was never opened" from "the request never left the phone" from "it succeeded".
`python tools/manager.py --list --fingerprints` prints each device's hash prefix to compare with the app's number.

**Open and measurable:** the phone has made no request in the last ninety minutes (five logged requests, all mine), so
the failure is either the paste or the phone's path to the box. One browser test decides it: `http://100.83.169.1:8765/repos`
on the phone answers `{"error": "unauthorised"}` if the path is fine. Wireless adb (pairing code) would let me read
logcat instead of asking.

Also queued for the comparison: the **plain arm's re-run** against the fixed control (the old file-blind definition
scored 1/12 at 64k/300 and 0/12 at 64k/900; both are measurements of the arm that had no file text, not the control),
and claude's missing **64k/300** cell. Neither can run while another session holds the GPU.

## 16. The control thread closed itself, and the record had to be corrected to say so (2026-12-07 09:20)

The comparison's last open question was the control: my section 12 said the plain arm's zeros measured an arm that had
never been shown the files, and that its fair re-run was still owed. The loop did that overnight, and the honest record
is now five measurements rather than the two I had:

| run | settings | arm | first_run | assisted |
|---|---|---|---|---|
| 06c | 64k/900 | plain, file-blind | 0/12 | 0/12 |
| 06d | 64k/300 | plain, fixed prompt at 300 s | 0/12 | 0/12 (three output tokens for twelve sessions - an artifact) |
| plain-arm-sees-the-copy | 32k/900 | plain, fixed | **7/12** | 7/12 |
| dae4045 / 06e | 64k/900 | plain, fixed + the second attempt | 6/12 | **9/12** |
| 06e | 64k/900 | claude against that control | **12/12** | 12/12 |

Three claims in `docs/evidence/the-harnesses-are-compared-on-our-tasks.md` were false by the time I reread it, and all
three were corrected in place rather than left to be believed: "Claude Code is not comparable on this substrate" (the
bridge exists and its row is done), "the control still needs its re-run" (it had had four), and the note that the old
arm's twelve cells "must be re-measured" (they were; the control's scores are 7/12 at 32k/900 and 6/12 first-run /
9/12 assisted at 64k/900). A control's own score moves with the settings, so every row now carries them.

`06f` (plain, omp, codex, opencode at 64k/900) was still running at 09:20 - 30 attempts, opencode not started - so the
box is not available for a measurement of mine, and the phone has still never made a request. Both are external waits,
not work in progress.
