# Test and gate fixtures clear inherited GIT_* identity and config (2026-12-31)

Row: `docs/rows/git-fixtures-clear-inherited-git-config.json`
Changed: `tools/claim-vs-git.py`, `tools/check-pushed-claims.py`, `tools/gate-nightly-stale-trunk.py`,
`tools/gate-pushed-claim-checker.py`, `tools/gate-row-acceptance.py`, `tools/manager.py`,
`tools/rounds.ps1`, `tools/test-rounds-views.ps1`.

## Why

Git ranks `GIT_AUTHOR_*`, `GIT_COMMITTER_*` and injected `GIT_CONFIG_*` (command-line scope) above
the `user.*` config a fixture writes into its throwaway repository. A harness environment that
supplies its own identity or `commit.gpgsign=true` therefore changes the fixture commit's author
or aborts it (`gpg: signing failed`). Each fixture now drops those variables before `git init`
and `git commit`, and sets `commit.gpgsign=false` in its own repository config so signing is
decided by the fixture, not by the caller.

Source: kunchenguid/no-mistakes v1.106.1 PR #1981 (merged 2026-12-30, e83ee342024e) fixed nine
commit-identity tests failing under an agent harness's git identity; EveryInc/compound-engineering-plugin
PR #2288 (merged 2026-12-29, 640e37e69175) fixed the sibling git-environment leak.

## What changed

Python tools (`claim-vs-git.py`, `check-pushed-claims.py`, `gate-nightly-stale-trunk.py`,
`gate-pushed-claim-checker.py`, `gate-row-acceptance.py`, `manager.py`) gained
`clear_git_fixture_env()`, called before the first fixture `git init` (inside `selftest()` for
the tools with a production mode, at module/main start for the gates). It removes
`GIT_AUTHOR_NAME/EMAIL/DATE`, `GIT_COMMITTER_NAME/EMAIL/DATE`, `GIT_CONFIG_PARAMETERS`,
`GIT_CONFIG_COUNT`, every `GIT_CONFIG_KEY_*` / `GIT_CONFIG_VALUE_*`, and the repository-location
overrides `GIT_CONFIG_GLOBAL`, `GIT_CONFIG_SYSTEM`, `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`.
Each fixture repository also runs `git config commit.gpgsign false` beside its `user.name` and
`user.email`.

PowerShell tools (`rounds.ps1`, `test-rounds-views.ps1`) gained the same scrub as
`Clear-GitFixtureEnvironment` (process-scoped `[Environment]::SetEnvironmentVariable`, covering
all three `rounds.ps1` selftests and the views test), and every fixture configures
`commit.gpgsign false` before its first commit.

## Baseline measured (unpatched shape, 2026-12-31)

```
$ tmp=$(mktemp -d); git -C "$tmp" init -q -b master
$ git -C "$tmp" config user.name fixture; git -C "$tmp" config user.email fixture@example.invalid
$ git -C "$tmp" add a.txt
$ GIT_AUTHOR_NAME=foreign GIT_AUTHOR_EMAIL=foreign@example.com \
  GIT_COMMITTER_NAME=foreign GIT_COMMITTER_EMAIL=foreign@example.com \
  GIT_CONFIG_PARAMETERS="'commit.gpgsign=true'" git -C "$tmp" commit -q -m base
error: gpg failed to sign the data:
gpg: skipped "foreign <foreign@example.com>": No secret key
fatal: failed to write commit object
exit=128

$ git -C "$tmp" config commit.gpgsign false
$ GIT_CONFIG_PARAMETERS="'commit.gpgsign=true'" git -C "$tmp" commit -q -m base2
error: gpg failed to sign the data:
gpg: skipped "fixture <fixture@example.invalid>": No secret key
fatal: failed to write commit object
exit=128
```

The second case proves a local `commit.gpgsign=false` alone is not enough: command-line-scope
`GIT_CONFIG_PARAMETERS` outranks repository config. After unsetting the caller's variables the
same repository commits with the fixture identity:
`fixture <fixture@example.invalid> | fixture <fixture@example.invalid>`, exit 0.

## Verification: all eight selftests under the hostile environment

Environment for each run:
`GIT_CONFIG_PARAMETERS="'commit.gpgsign=true'"`,
`GIT_AUTHOR_NAME=foreign-actor`, `GIT_AUTHOR_EMAIL=foreign@example.com`,
`GIT_COMMITTER_NAME=foreign-committer`, `GIT_COMMITTER_EMAIL=foreign-committer@example.com`.

| command | exit | final line |
|---|---|---|
| `python tools/claim-vs-git.py --selftest` | 0 | `selftest: OK` |
| `python tools/check-pushed-claims.py --selftest` | 0 | `selftest: 5/5` |
| `python tools/gate-nightly-stale-trunk.py` | 0 | `5/5 checks passed` |
| `python tools/gate-pushed-claim-checker.py` | 0 | `gate: OK - a pushed claim is checked against the remote branch tip` |
| `python tools/gate-row-acceptance.py` | 0 | `gate: 5 check(s), 0 failed` |
| `python tools/manager.py --selftest` | 0 | `auth: 5 device token(s): ...` |
| `powershell -NoProfile -ExecutionPolicy Bypass -File tools/rounds.ps1 -StopSelfTest` | 0 | `selftest: PASS ...` |
| `powershell -NoProfile -ExecutionPolicy Bypass -File tools/test-rounds-views.ps1` | 0 | `views-test: PASS ...` |

`rounds.ps1 -SelfTest` (reclaim) and `-CloseSelfTest` were also changed and were run under the
same hostile environment: both exit 0 with `selftest: PASS`.

## Verification: fixture commits carry the fixture's own identity

Under the hostile environment (plus `GIT_AUTHOR_DATE`/`GIT_COMMITTER_DATE=2001-01-01T00:00:00Z`
to catch an inherited date), each fixture commit was observed by wrapping the `git` invocation
in a throwaway harness and recording `git log -1 --format=%an|%ae|%cn|%ce` on the same repository
after a successful commit. Python tools were observed through a temporary `sitecustomize.py` that
wrapped `subprocess.run`; PowerShell tools through a temporary `git.cmd` on `PATH`. Both harness
directories were removed after the run.

| tool | commits observed | identities observed |
|---|---|---|
| `claim-vs-git.py --selftest` | 3 | `selftest\|selftest@example.invalid` (author and committer) |
| `check-pushed-claims.py --selftest` | 8 | `selftest\|selftest@example.invalid` |
| `gate-pushed-claim-checker.py` | 11 | 3 x `gate\|gate@example.invalid`, 8 x `selftest\|selftest@example.invalid` |
| `gate-nightly-stale-trunk.py` | 5 | `gate\|gate@example.invalid` |
| `gate-row-acceptance.py` | 12 | 3 x `gate\|gate@example.invalid`, 9 x `selftest\|selftest@example.invalid` |
| `manager.py --selftest` | 9 | `selftest\|selftest@example.invalid` |
| `rounds.ps1 -StopSelfTest` | 2 | `rounds-selftest\|selftest@example.invalid` |
| `rounds.ps1 -SelfTest` | 1 | `rounds-selftest\|selftest@example.invalid` |
| `rounds.ps1 -CloseSelfTest` | 3 | `rounds-selftest\|selftest@example.invalid` |
| `test-rounds-views.ps1` | 2 | `rounds-views-test\|views@example.invalid` |

Zero commits carried a foreign name, foreign email or the injected 2001 date.

## Verification: GIT_CONFIG_COUNT / KEY / VALUE and invalid dates

Same eight selftests run with `GIT_CONFIG_COUNT=2`,
`GIT_CONFIG_KEY_0=commit.gpgsign` / `GIT_CONFIG_VALUE_0=true`,
`GIT_CONFIG_KEY_1=user.name` / `GIT_CONFIG_VALUE_1=foreign-config-user`, foreign
`GIT_AUTHOR_*`/`GIT_COMMITTER_*`, and `GIT_AUTHOR_DATE=GIT_COMMITTER_DATE=not-a-date` (git fails
`fatal: invalid date format: not-a-date` if either date reaches it). All eight exited 0.

## Static checks

`python -m py_compile` on all six Python files: OK.
PowerShell `Parser::ParseFile` on `tools/rounds.ps1` and `tools/test-rounds-views.ps1`: parse ok.

## Not done / limits

- Global and system git config (`~/.gitconfig`, `/etc/gitconfig`) are not removed; a local
  `user.name`/`user.email`/`commit.gpgsign=false` in every fixture repository outranks them.
- No version bump: this repository states no version.
