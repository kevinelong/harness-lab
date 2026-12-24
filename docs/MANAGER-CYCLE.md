# The manager cycle: what an unattended manager may decide, and what it must leave to Kevin

The workers already run without a person: `keep-going.ps1` starts rounds, `run-plan.ps1` drives one row, and the
`needs-human` label keeps a change to the judge out of the keeper's hands. What did not exist until 2026-12-03 was a loop
for the **management** layer - the judgement between rounds: which block is a checker defect, what to queue next, whether a
held pull request is sound. That judgement lived in a chat session, so it only moved when Kevin typed "keep going".

This page is the contract for one unattended manager cycle. It is a brief, not advice: a session started from it does the
cycle and stops.

## What the manager may do without being asked

1. **Read everything**: `harness-lab/devloop.json`, each repository's `plan-status.ps1`, open pull requests with their
   labels and bodies, the newest round logs, `harness-lab/docs/STATE-*.md`, `docs/PLAN-BACKLOG.md`.
2. **Queue rows**: write `docs/rows/<id>.json` in a repository, with an acceptance a machine can run. A row is cheaper to
   reverse than a decision, so when in doubt the manager *queues* rather than acts.
3. **Fix a checker when a block is proven false** - the evidence is a reproduction (the same command passing where the
   worktree fails, a transient 5xx, an extractor that lost flags), and the fix carries a test or a documented measurement.
4. **Merge a held (`needs-human`) pull request** only when all of these hold, and record each in the cycle note:
   - its body shows `Gate result: exit 0` **and** `Acceptance result: exit 0`;
   - it changes no repository's visibility, licence, or `AGENTS.md`;
   - a release version bump **written by the driver** is allowed (Kevin's word, 2026-12-14): the bump must be the one
     the version rule calls for (minor for a feature, patch for a fix, all surfaces agreeing - `Cargo.toml`,
     `Cargo.lock`, `README.md`, `version.py`), the PR must touch no other version surface, and the note must name the
     old and new version;
   - the merge is the reviewer's decision, so the note says what was checked (the two lines above, the files touched, and
     one sentence on why the change is safe).
5. **Write the record**: a cycle note in `harness-lab/docs/MANAGER-CYCLE-<date>.md`, and update the state note it read.
6. **Restart the monitor** if it is not running; shut WSL down if it is idle.

## What it must not do, ever, without Kevin

- Publish: change a repository's visibility, push a release, tag, or edit `AGENTS.md`.
- Delete work it did not create: a branch someone else owns, a kept tree with uncommitted changes, a `plan-stale/*` branch.
- Lower a gate, skip a check, or merge with a red `Gate result:` line because "the failure looks unrelated".
- Start local inference while a round is resident, or run two workers on one repository.
- Ask a question and stop. **A question becomes a line in `docs/QUESTIONS-<date>.md`, and the cycle continues with the
  conservative choice** (queue a row, leave the PR held, take no destructive action). That is the whole point: the loop
  must not pause for a person.

## Stop conditions (report, do not proceed)

- `nvidia-smi` does not answer twice, 5 s apart (the card is wedged - 2026-12-03, 02:07).
- free physical below 6 GiB, or commit headroom below 4 GiB.
- another manager holds the lock, or a worker round is writing the same tree.
- the cycle's own budget is spent.

## Budget and cadence

One cycle is at most **20 minutes** of a session's work. Between cycles the loop sleeps 15 minutes. A cycle with nothing
to do (no held PR, queues not empty, no proven checker defect) writes one line and exits, so the loop costs almost nothing
when the fleet is healthy.

## Starting it

```powershell
# measure and decide, spawn nothing: the fleet table, the held PRs, and what the cycle would do
powershell -NoProfile -File C:\Users\kevin\harness-lab\tools\manager-loop.ps1 -DryRun

# one bounded cycle, then stop; brief and session output go to harness-lab\logs\
powershell -NoProfile -File C:\Users\kevin\harness-lab\tools\manager-loop.ps1 -Cycles 1 -Minutes 20
```

The launcher lives in `tools/` (moved there 2026-12-13 from `%TEMP%\omp-scratch`, which no reboot survives) and takes a
lock at `logs/manager.pid` - not `%LOCALAPPDATA%\omp\manager.pid`, which is the HTTP service's, so a running service
does not refuse a cycle.

**What it measures before spending a session.** The fleet comes from `devloop.json` and every count is read through
`plan-loop/scripts/plan-status.ps1`, so the manager's numbers are the driver's. Held PRs come from `gh pr list` per
repository with a GitHub origin. A cycle is skipped - one line, no session - when there is no held PR, no blocked row in
any repository, no nightly failure in any repository's `logs/nightly.log`, and no queue that has run dry. Measured
2026-12-13: `held=1 blocked_repos=2 empty_queues=7`, which is why the launcher spawns a session today; the version it
replaced looked at iimage and fc only and would have skipped.

**The memo signature names identities, not counts (2026-12-18).** The state memorised in `logs/manager-last.json` is
`tools/manager.py`'s `memo_signature(held, review, blocked, nightly, empty=None)`:

- held and review PRs: `repo#number@head` (the head SHA is `headRefOid` from `gh pr list`);
- blocked rows: `repo:row` (the row id from `plan-status.ps1`'s `blocked:` lines, not the repository's count);
- nightly failures: `repo:gate@revision` (each repository's `logs/nightly.log` parsed by `nightly_triage`, folded so a
  repeated failure on a new date keeps its key);
- empty queues: the repository names, unchanged from the earlier signature.

The loop calls `manager.py --memo` with `op: signature` and the state it measured, then uses that string for the skip and
record requests; it no longer assembles `held=[numbers] review=[numbers] blocked=[name:count] empty=[names]` itself.
Architecture review 2026-12-17 found that count-only form skipped when a PR got a new head, when another repository reused
a PR number, when a different row was blocked with the same count, and when nightly failures appeared. Identical inputs
produce the same signature. The gate is `python tools/gate-manager-memo-identity.py`.

**Steering the fleet from anywhere.** `python tools/manager.py --say <repo> --text "<judgement>" [--row <id>]` writes a
comment under `docs/reviews/` (committed **and pushed**, audited, idempotent; the answer carries `pushed` and a
`push_note` when it did not reach the branch); `tools/manager-mcp.py` exposes the same verbs to a chat
session as MCP tools, calling the same functions, so neither door can drift from the other.

## Running it on a schedule (installed 2026-12-13; Kevin: "15 minutes is a fine start")

```powershell
powershell -NoProfile -File tools\schedule.ps1 -Install     # -Status and -Remove also exist
```

| task | cadence | runs | why that is safe every fifteen minutes |
|---|---|---|---|
| `omp-manager-cycle` | 15 min | `tools\manager-loop.ps1 -Cycles 1 -Minutes 10` | skips when no PR is held, no row is blocked and no queue is dry; memorises the state it last reasoned about in `logs/manager-last.json`, so the same held PR is not paid for twice (`-Force` overrides), and writes that memo only for a session that exited 0, so a crash is retried |
| `omp-fleet-round` | 15 min | `tools\fleet-round.ps1` | gates on free physical >= 9 GiB, commit headroom >= 8 GiB, no loaded model and no live `logs/run-plan.pid`; then runs ONE row in ONE project, rotating through `devloop.json`, because `rounds.ps1 -Max` is per project and a bare launch is the nightly shape rather than a tick's. A project whose path sits under a `noRounds` prefix in `devloop.json` is skipped before selection with `skip project <name>: ...`, the same case-insensitive prefix rule `rounds.ps1` applies, so a frozen evidence tree costs no tick (measured 2026-12-19 06:59: diagram-bench took a tick that `rounds.ps1` refused as frozen). `tools\overnight.ps1` reads the same `noRounds` prefix and skips those projects before ranking by pending count (measured 2026-12-19 07:14:43 and 07:29:46: overnight called `fleet-round.ps1 -Only` for diagram-bench) |

A hand-pinned next project goes in `logs/fleet-round-next.txt` (one name); the next launch takes it and deletes the file,
and a `-CheckOnly` run reports it without consuming it. Rotation alone reaches a given queue every few hours, and a row
queued to fix a red trunk should not wait that long.

Both are `InteractiveToken` tasks like `omp-nightly-loop` (a project's gate may open a window) with
`MultipleInstancesPolicy` `IgnoreNew`. Measured at install: `Ready`, next run 10:58:36, `Repeat: Every 0:15`.

The residency gate asked `ollama ps`, not the process name: the `ollama` tray pair sits at 48 MB each with nothing
loaded, and a name match - measured 2026-12-13 - refused every round while no model was resident.

### The write pushes (2026-12-13, found by the 12:59 cycle)

`commit_path` pushed nothing, so a comment written from the phone and a comment written from the desk could sit on
different disks, and the fleet - which reads the branch - saw neither until someone ran `git push` by hand. The 12:59
cycle found three such comments. `push_trunk()` now pushes the one commit the surface made and returns `pushed` plus a
`push_note` on failure, which every write answer carries; a repository with no remote says so instead of looking done.
Verified end to end: `comment` returned `{"committed": true, "commit": "6bd046c", "pushed": true}`, and `origin/master`
matched the local commit within the same call.

## Nightly sweep failures become triage records (`--nightly-triage`, 2026-12-18)

The nightly sweep's failures lived only in each repository's `logs/nightly.log`, one summary line per date, so iimage's
failures on every date Dec 10-17 never reached the manager's counts (the 10:29 cycle note listed 229 done and zero
blocked). `tools/manager.py --nightly-triage <log>` now parses a nightly log into JSON triage records, one per
`(repo, gate, revision, symptom)`:

```powershell
python tools/manager.py --nightly-triage C:\Users\kevin\iimage\logs\nightly.log
```

Each record carries `repo`, `gate`, `first_failure`, `last_failure`, `revision` (`unknown` when the log does not name
one, as in the logs `tools/nightly.ps1` writes today), `evidence_path` (the `evidence:` detail when present, otherwise
the log path read) and a `dedupe_key` hashed from `(repo, gate, revision, symptom)`. Occurrences with the same key fold
into one record, so a new date with the same revision keeps the same `dedupe_key` and a changed revision changes it;
`first_failure` is the earliest timestamp and `last_failure` the latest. A failure block with no `FAIL <gate>` detail
(the app-driven crash on 2026-12-13) becomes one record named for the sweep kind. `nightly_triage_signature(records)`
returns `nightly=[<sorted dedupe_keys>]` for a caller that already holds triage records, so a recurring failure on a new
date does not spend a new session. `tools/manager-loop.ps1` now reads each visible repository's `logs/nightly.log`
through `memo_signature`'s `nightly_logs` input (see above), so a new nightly failure changes the memo signature and a
fleet whose only finding is a nightly failure is no longer skipped as "nothing to manage".

The gate is `python tools/gate-nightly-triage.py`. Its revision check had an inverted comparison (`!=` where the
changed-revision case requires `==`, so a correct implementation failed and a constant key passed); corrected in the
same change.

## The nightly sweep runs on the trunk it names (measured 2026-12-24 03:44)

`tools/nightly.ps1` ran each project's sweep in its working tree as it found it. Measured 2026-12-24 03:31-03:55:
iimage's local `master` was at `be19bda`, two commits behind `origin/master` (`6b0e1ae`, PR #39 merged 2026-12-23
23:15), so the 02:30 sweep ran the old `scripts/gates.ps1` and logged `gate-press-queue FAIL` with no output while the
pulled trunk measures PASS in 114 s.

Before either sweep kind, the script now runs a trunk preflight on the project directory:

- **Fast-forward when strictly behind**: `git fetch` of the branch's remote, then `git merge --ff-only @{u}` when
  `HEAD` is an ancestor of its upstream. The line `YYYY-MM-DDTHH:MM:SS <name>: fast-forward <branch> <old> -> <new>
  from <upstream>` goes to the project's `logs/nightly.log` and the summary, then the sweep runs on the new tree.
- **Skip by name when it cannot fast-forward**: local commits diverging from the upstream, a failed fetch, or a
  detached HEAD write `<name>: skipped - cannot fast-forward ...; sweep not run` to the summary and the project's
  `logs/nightly.log`, and neither sweep kind runs. Skip is not a failure (exit stays 0 when everything that ran
  passed); a tree behind its upstream is never swept.
- **Unchanged**: not a git repository, or a branch with no upstream -> swept as before; `HEAD` equal to or ahead of
  its upstream -> swept as before (not stale).

The gate is `python tools/gate-nightly-stale-trunk.py`: a fixture one commit behind its bare origin must be
fast-forwarded and swept fresh (log line naming the fast-forward), and a fixture with a local commit must be skipped
by name in summary and log without its sweep running. Measured 5/5 after the change (0/5 before).

## A cycle's notes are a dirty tree for the next round (measured 2026-12-14 02:15)

A cycle that edits `docs/MANAGER-CYCLE-<date>.md`, `docs/STATE-<date>.md` or `docs/QUESTIONS-<date>.md` and has not yet
committed them holds the repository dirty, and a round started in that window refuses with `stopped before starting: the
working tree is not clean`. Measured at 02:15:48: the round claimed a row, refused, released the claim, finished in 18 s,
was reported `round finished, exit 0`, was counted as the second stall, and the overnight loop dropped harness-lab with 34
rows pending. Commit the notes before the cycle's last measured action - not merely before it ends - or write them outside
the tree and move them in at the end (Q39).
