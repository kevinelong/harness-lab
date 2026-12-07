# Where this stands, 2026-12-07 10:35 - read this first

A session closed here. This page is the handover: what is true, what is in flight, and the next action with the command
that does it. The narrative that led here is `docs/PLAN-LOOP-STATE-2026-12-05.md` (sections 1-16); this page supersedes
nothing in it, it says which of those threads are now closed.

## What is true, measured today

**The harness comparison is finished.** The control question is answered with five measurements, all with their
settings in `docs/evidence/the-harnesses-are-compared-on-our-tasks.md`: the plain arm was file-blind at first (0/12
twice, failing two different ways), the fixed arm scores **7/12** at 32k/900 and **6/12 first-run, 9/12 assisted** at
64k/900, and claude scores **12/12** against that control (`06e`). The controlled pair (32k/300 vs 64k/300) says a
session at 64k costs ~2.3x the wall clock on this 12 GB card, so at a fixed budget the larger window loses completions;
every 64k/900 run shows claude's sessions average ~11 minutes, which is why a 300 s run cannot measure it. `06f`
(plain, omp, codex, opencode at 64k/900) **landed at 10:33** and is no longer in flight: omp 12/12, opencode 6/12
(7/12 with a second attempt), codex 7/9 with 3 cells refused by its own 32768-token catalog, control 7/12 first and
10/12 assisted. The evidence file carries the table; the reading is that the budget, not the window, is what those 300 s
runs measured.

**The manager service (0.2) is live** on `100.83.169.1:8765`, pid from `%LOCALAPPDATA%\omp\manager.pid`:
- per-device tokens in `%LOCALAPPDATA%\omp\manager-tokens.json` (hashes only), `--issue/--rotate/--list/--revoke`, and
  a revoke lands on that device's next request because the registry is re-read when its mtime moves;
- every response logs `HH:MM:SS request GET /repos -> 200 device=phone ua=<agent>`, and every refusal logs
  `auth refused: presented chars=N sha256=xxxxxxxx` - so "did it arrive" and "which token" are both answerable;
- `python tools\manager.py --status [--json]` is the desk view: same ledgers, no token, no HTTP;
- `python tools\manager.py --selftest` is **17 checks, 0 failures**, deterministic (the suite silences its own
  request log because 60 threaded request lines used to split its PASS lines: 17/17/16 across three runs).

**The Fleet APK (0.1.4) is published** at `http://100.83.169.1:8790/` (a throwaway `python -m http.server` bound to the
tailnet address). `sha256 076140e4...6930`. Its tests are **9, 0 failures**, including a wire test that drives the real
`ManagerClient` against a loopback socket; with the whitespace cleaning removed, 2 fail.

## What the phone is doing

Nothing, as far as this box can tell: the live log holds only probes marked `ua=probe/kevin-shell`. If the app ever
connects it will appear as `ua=Dalvik/...`. The phone's token is `%LOCALAPPDATA%\omp\manager-token-phone`
(43 chars, `sha256 bc001147`), and the downloaded page still carries it - **strip it from
`C:\Users\kevin\apk-share\index.html` and stop the `apk-share` service once the app is confirmed connected**
(`o2ctl services stop apk-share`). **A browser probe is not a check.** The log's one non-probe line on 2026-12-07 was
`10:35:35 request GET /health -> 401 ua=Mozilla/5.0 (Windows NT; Windows NT 10.0` - a Windows browser, not the app,
asking for a path this surface does not have. Auth runs before routing, so a browser gets **401 without a token** on any
path, and **404 with one**: `{"error": "not a verb this surface has", "verbs": ["repos","rows","last","report","unblock"]}`.
The desk-equivalent check is `python tools/manager.py --status`, or curl with the header; `/health` was deliberately not
added so the surface stays five verbs wide.

The answers it needs, if it refuses: `401` with `sha256 bc001147` means a correct
token was refused (my bug); any other fingerprint means a different 43 characters arrived; no log line means the
request never reached the box.

## The next action, and why it is a row

The design question Kevin asked last - "should steering go through the manager?" - has an answer and a row:
`docs/rows/the-manager-steers-in-typed-verbs.json`. The contract in `MANAGER-CYCLE.md` already grants the *cycle* five
kinds of action (read everything, queue rows, fix a false block, merge a held PR, write the note) while the *surface*
grants one write (unblock). The two a phone actually needs are **comment** and **queue**; the row's acceptance names
the guardrails - typed JSON, ids only from the ledger, length caps, an audit row per write, refusal while that
repository has a live plan claim, paths confined to `docs/rows` and `docs/reviews`, and the write committed as
bookkeeping. Everything in the contract's "must not without Kevin" list (merge, visibility, licence, release version,
`AGENTS.md`, running anything) stays out of the verbs.

**Filing a row is not enough to make it runnable - measured at this close-out.** The row was written as a spec
(`docs/rows/<id>.json`, committed) and inserted into the store, and `tools/rounds.ps1 -Only harness-lab -DryRun` still
said **"skipped - harness-lab: no pending row"**, because the driver plans from the generated view `docs/PLAN.json`,
which held 24 rows and not this one. Adding the entry to the view turned the same dry run into
**"harness-lab: 1 pending row(s) ... would run"**. So after filing a row, run the dry run and check; if it says no
pending row, add the entry to `docs/PLAN.json` (generated, git-ignored) from the spec plus the store. The deeper fix -
the driver regenerating the view from `docs/rows` and the store before planning - is not done, and belongs in its own
row with an acceptance like *"a newly filed spec appears as pending to `rounds.ps1 -DryRun` with no hand edit"*.

**A worker is queued for it, not running:** at 10:31 `llama-server` was resident (another session's `06f`) and commit
headroom was 6.0 GiB against the lab's 8 GiB gate. A detached launcher waits for 9 GiB free, 8 GiB headroom, no
`llama-server` and no `harness-compare` python, then runs one round:

```
powershell -NoProfile -File C:\Users\kevin\harness-lab\tools\rounds.ps1 -Only harness-lab -Max 1 -Minutes 30
```

Its log is `%TEMP%\handoff-worker.log` **Status at 10:35: the gates opened and the worker is running.** 06f ended, the box went to 34.4 GiB free and 24.7 GiB
headroom, and the launcher started a round which is now driving the loop's own row
`an-arm-runs-at-the-context-the-run-serves` (an `omp` session under `harness-lab-work`). The launcher allows three
rounds, so the steering row is behind that one in the queue rather than orphaned.

**The first attempt at this handover proved a trap worth naming:** the round claimed a row, then stopped with
*"the working tree is not clean: commit or stash before running the plan"* - because this repository **tracks `logs/`**,
and my own ledger write (the row insert) plus the driver's deleted `run-plan.pid` made the tree dirty. The driver says
so itself: *"logs/plan-state.db is NOT git-ignored in this repository ... add logs/ to .gitignore"*. So before starting
any round by hand, check `git status` and commit the bookkeeping state; the deeper fix - ignoring `logs/`, because the
state store belongs with the runtime and not the record - is a row, not a close-out edit.

and its last line says what the round did. If it never starts, the gate never
opened - start it by hand when the box is quiet; the row stays `pending` until something claims it.

## Also open, all small

- **iimage has 3 blocked rows and 1 pending** (175 done) - `python tools\manager.py --status` shows them; nobody has
  read why. Look before unblocking: a blocked row is a worker's report, not a queue item.
- `dashboard.html` is from 12-04 18:45: the rounds that ran since came through `run-plan.ps1` directly, which does not
  regenerate it. Either run `tools\worker-dashboard.ps1` or teach the driver to regenerate on every round.
- The iimage blur fix is deployed (`0.219.3`, commit `be8fa62`); its full suite was never run - the box was busy. That
  is the one caveat on it.

## Lessons this session paid for, so they are not paid twice

1. **A settings column catches its own author.** I wrote `06d | 64k / 300 s`; the run record said 900, and the zero was
   empty replies (0-1 output token a task), not a budget cut. Two claims in this repo were false by the time they were
   read - "claude is not comparable" and "the control still needs its re-run" - and both are corrected in place.
2. **A suite whose output cannot be counted is not evidence** - the request log's threaded prints split its own PASS
   lines (17/17/16).
3. **A device token identifies who, not what** - hence `ua=` on every request line.
4. **A capability the surface does not expose is not a capability** - the manager's contract has five actions; the
   phone can reach one. That is the row above.
