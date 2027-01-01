# Runs the plan loop for every registered project, ONE AT A TIME, and reports one line per project.
#
# Why this exists: iimage's scripts/run-plan.ps1 drives one repository per invocation, and nights were being
# assembled by hand - a round started, watched, and the next one started when it finished. The hand-assembly lost
# two things: a project whose round was running looked identical to one that had finished, and the machine's own
# rule (one worker at a time; harness-lab/docs/DEVLOOP-EVALUATION-2026-11-29.md, Decision 1) had nothing enforcing
# it. This file is that rule in code: it never starts a second round while one is running, because it never runs
# two rounds at once.
#
# Read: devloop.json - per project `path`, `test`, optional `branch` (the trunk a round lands on, default master),
# optional `budget`, optional `omp` (the session executable that project's rounds start, passed through to the runner
# as -Omp; it exists because a fixture must prove a round WITHOUT spending a model call on the machine's real omp).
# The runner is `runner` in that file, default iimage's scripts/run-plan.ps1. A project with no
# docs/PLAN.json is named and skipped: no ledger means nothing to claim, and inventing rows on the fly is how a
# loop starts inventing work.
#
# Usage:
#   tools\rounds.ps1                          # one round for every project that has a ledger
#   tools\rounds.ps1 -Minutes 60 -Max 1       # the machine's usual shape
#   tools\rounds.ps1 -Only rust_lessons,sim   # a subset
#   tools\rounds.ps1 -Only harness-lab -MaxPending 40   # a queue over the runner's cap, with a person's decision
#   tools\rounds.ps1 -DryRun                  # print the plan, run nothing
#   tools\rounds.ps1 -SelfTest                # the reclaim's own test (a throwaway fixture, one round)
#   tools\rounds.ps1 -CloseSelfTest           # the closing move's own test: a silent worker's round ends done+merged
#   tools\rounds.ps1 -StopSelfTest            # the stop report's own test: a claimed row and a clean round
#
# A round that does not exit 0 prints one `stopped - <project>:` line naming the exit code, the row the round left
# `active` (re-read from the store or the ledger AFTER the round, `none` when none is), the pending rows still
# remaining, and the minutes spent of the round's budget. The line is written after the round, never guessed from the
# exit code: g-harness-evals #21 (2026-12-04) stopped 104 of 150 week-runs and could not tell a stop from exhaustion
# because nothing but the exit code was recorded. Exit 0 only when every project that ran finished its round with exit
# 0 and its ledger shows no pending row left behind by this run's claim. A project that is not drivable (no ledger, not
# a git work tree, no origin) is skipped and named, never attempted.
#
# A ROUND THAT LANDED NOTHING IS NOT REPORTED AS A ROUND THAT RAN (measured 2026-12-13): the driver exits 0 after
# `merge refused (not a conflict): <row> - ...` or `stopped before starting: ...` and prints a summary with done=0,
# so reading the exit code alone reported four first-circle merges as `ran - first-circle: round finished, exit 0` with
# refused=0. The runner's own output is captured now: when its summary says done=0 and it carries a refusal marker, the
# round is reported as `refused - <project>: ...` (naming the row or the stop), is not counted as ran, adds to the
# refused count in the summary, and makes the pass exit non-zero. A summary with done>=1 is still a round that ran.

[CmdletBinding()]
param(
    [string]$Registry = '',
    [int]$Max = 1,
    [int]$Minutes = 60,
    # 0 = the runner's own cap of 16, untouched. A positive value is passed on as -MaxPending for this pass and said
    # in the start line, because the cap is a guard ("an unbounded queue is a runaway: stop and let a person look") and
    # an override that a person decided must be readable in the log rather than inferred from a round that ran anyway.
    # Measured 2026-12-13: harness-lab had 33 pending rows, every round stopped before claiming one, and nothing said
    # a person could decide otherwise.
    [int]$MaxPending = 0,
    [string[]]$Only = @(),
    [switch]$DryRun,
    # The reclaim's own test: builds a throwaway repository with an empty plan worktree for a pending row, runs one
    # round against it through this same file, and asserts the tree and branch are gone while a tree holding real work
    # is left alone. It is a switch rather than a separate test file because this row declares tools/rounds.ps1 only.
    [switch]$SelfTest,
    # The closing move's own test: one round through this file against the REAL runner devloop.json names, with a
    # stand-in session instead of the machine's omp. Measured 2026-12-04: a worker that committed correct work and left
    # `status` pending - which is what the brief instructs - had the row reported BLOCKED. The runner already runs the
    # gate on the branch, so it holds the verdict; this switch holds that behaviour in place, and the negative case too
    # (a session that commits nothing must still block). A stub runner would prove only the stub's own behaviour.
    [switch]$CloseSelfTest,
    # The stop report's own test: two throwaway fixtures through this same file - a round that exits 1 while a row is
    # still claimed, and a round that finishes cleanly - asserting the `stopped -` line names the exit code, the active
    # row, the pending rows left and the minutes spent, and that the summary keeps its shape.
    [switch]$StopSelfTest
)

# The throwaway fixtures write their commit identity and signing into their own repository config;
# the caller's GIT_* identity and config injections rank above that, so they are dropped first.
function Clear-GitFixtureEnvironment {
    foreach ($name in @(
        'GIT_AUTHOR_NAME', 'GIT_AUTHOR_EMAIL', 'GIT_AUTHOR_DATE',
        'GIT_COMMITTER_NAME', 'GIT_COMMITTER_EMAIL', 'GIT_COMMITTER_DATE',
        'GIT_CONFIG_PARAMETERS', 'GIT_CONFIG_COUNT',
        'GIT_CONFIG_GLOBAL', 'GIT_CONFIG_SYSTEM',
        'GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE')) {
        [Environment]::SetEnvironmentVariable($name, $null, 'Process')
    }
    foreach ($key in @([Environment]::GetEnvironmentVariables().Keys)) {
        $k = "$key"
        if ($k -like 'GIT_CONFIG_KEY_*' -or $k -like 'GIT_CONFIG_VALUE_*') {
            [Environment]::SetEnvironmentVariable($k, $null, 'Process')
        }
    }
}

# --- A WORKTREE WITH NO WORK IS NOT IN-FLIGHT (2026-12-04) ------------------------------------------------------
# Measured this day: the first round refused every row as "held by in-flight <row>", the state database said
# owner=NULL / status=pending, and what held the row was an EMPTY plan/* worktree left by an attempt that exited
# without committing. A driver that derives "in-flight" from the existence of a path deadlocks that row until a person
# runs `git worktree remove --force` by hand, and nothing in the driver reaps a tree that carries nothing.
#
# So this file reclaims it as the fleet's PRE-FLIGHT, before the runner is asked to start: a worktree (or a bare
# branch) named plan/<id> for a row still pending is removed when the part is certain - the branch has no commit the
# trunk does not have, the tree has no uncommitted path, and no claim record in <git-common-dir>/plan-claims names a
# pid that is still alive. Anything with work in it, or with a live owner, is left alone and is not this file's to
# destroy. The reclaim is announced on stdout and in the project's logs/rounds.log, because a removal that is not
# recorded is a mystery later.
function Get-GitText([string]$Repo, [string[]]$GitArgs) {
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $lines = @(& git -C $Repo @GitArgs 2>$null)
        $code = $LASTEXITCODE
    } finally { $ErrorActionPreference = $previous }
    return [pscustomobject]@{ code = $code; text = (($lines | ForEach-Object { "$_" }) -join "`n").Trim() }
}

function Get-PlanClaimsDir([string]$Repo) {
    $r = Get-GitText $Repo @('rev-parse', '--git-common-dir')
    if ($r.code -ne 0 -or -not $r.text) { return $null }
    $common = $r.text
    if (-not [System.IO.Path]::IsPathRooted($common)) { $common = Join-Path $Repo $common }
    return (Join-Path $common 'plan-claims')
}

# The same rule the driver's own reader applies: a record whose pid is gone constrains nothing, so it is not evidence
# of an owner. A record we cannot parse is not evidence either; it is a stale line, not a lock.
function Test-LiveClaim([string]$ClaimsDir, [string]$Id) {
    if (-not $ClaimsDir) { return $false }
    $file = Join-Path $ClaimsDir ("{0}.json" -f $Id)
    if (-not (Test-Path -LiteralPath $file)) { return $false }
    try { $record = Get-Content -Raw -LiteralPath $file | ConvertFrom-Json } catch { return $false }
    $claimed = 0
    if (-not [int]::TryParse("$($record.pid)".Trim(), [ref]$claimed) -or $claimed -le 0) { return $false }
    try { return $null -ne (Get-Process -Id $claimed -ErrorAction Stop) } catch { return $false }
}

function Invoke-PlanWorktreeReclaim([string]$Name, [string]$Repo, [string[]]$Ids, [string]$Trunk, [switch]$DryRun) {
    $messages = @()
    $ids = @($Ids | Where-Object { "$_".Trim() })
    if (-not $ids.Count) { return $messages }

    # The trunk in origin is the base a task tree is cut from; a repository without that remote falls back to the
    # local trunk, which is what a fixture (and a fresh clone before its first fetch) has.
    $trunkRef = $Trunk
    if ((Get-GitText $Repo @('rev-parse', '--verify', '--quiet', "refs/remotes/origin/$Trunk")).code -eq 0) { $trunkRef = "origin/$Trunk" }

    $claimsDir = Get-PlanClaimsDir $Repo
    $trees = @{}
    $path = $null
    foreach ($line in @((Get-GitText $Repo @('worktree', 'list', '--porcelain')).text -split "`n")) {
        if ($line -like 'worktree *') { $path = $line.Substring(9).Trim(); $trees[$path] = '' }
        elseif ($path -and $line -like 'branch refs/heads/*') { $trees[$path] = $line.Trim().Substring(18) }
    }
    $byBranch = @{}
    foreach ($tree in @($trees.Keys)) { if ($trees[$tree] -like 'plan/*') { $byBranch[$trees[$tree]] = $tree } }

    foreach ($id in $ids) {
        $branch = "plan/$id"
        $tree = if ($byBranch.ContainsKey($branch)) { $byBranch[$branch] } else { $null }
        $hasBranch = ($null -ne $tree) -or ((Get-GitText $Repo @('rev-parse', '--verify', '--quiet', "refs/heads/$branch")).code -eq 0)
        if (-not $hasBranch) { continue }
        # "No diff" is read from git, not from a clock or a name: no commit the trunk lacks, and no uncommitted path.
        $count = (Get-GitText $Repo @('rev-list', '--count', "$trunkRef..$branch")).text
        $clean = $true
        if ($tree) { $clean = -not (Get-GitText $tree @('status', '--porcelain')).text }
        if ($count -ne '0' -or -not $clean) { continue }
        if (Test-LiveClaim $claimsDir $id) { continue }

        if ($DryRun) {
            $messages += ("reclaim: {0}: would remove the empty worktree for pending row {1} at {2} and its branch {3}" -f $Name, $id, ($(if ($tree) { $tree } else { '(none, branch only)' })), $branch)
            continue
        }
        $removed = $true
        if ($tree) {
            $r = Get-GitText $Repo @('worktree', 'remove', '--force', $tree)
            if ($r.code -ne 0 -or (Test-Path -LiteralPath $tree)) {
                $removed = $false
                $messages += ("reclaim: {0}: the empty worktree at {1} could not be removed ({2}) - kept, and its branch left in place" -f $Name, $tree, (($r.text -split "`n" | Select-Object -First 1) -join ''))
            }
        }
        if (-not $removed) { continue }
        $b = Get-GitText $Repo @('branch', '-D', $branch)
        if ($b.code -ne 0) {
            $messages += ("reclaim: {0}: the empty worktree was removed but branch {1} could not be deleted ({2})" -f $Name, $branch, $b.text)
        } else {
            $messages += ("reclaim: {0}: removed the empty worktree for pending row {1} and its branch {2} - no commit outside the trunk and no uncommitted path, so it was not in-flight" -f $Name, $id, (($(if ($tree) { $tree } else { 'none' }))))
        }
        $null = Get-GitText $Repo @('worktree', 'prune')
    }

    if (-not $DryRun -and $messages.Count) {
        $logDir = Join-Path $Repo 'logs'
        if (-not (Test-Path -LiteralPath $logDir)) { New-Item -ItemType Directory -Path $logDir -Force | Out-Null }
        $stamp = (Get-Date).ToString('s')
        foreach ($m in $messages) {
            [System.IO.File]::AppendAllText(
                (Join-Path $logDir 'rounds.log'),
                ("{0} {1}`r`n" -f $stamp, $m),
                (New-Object System.Text.UTF8Encoding($false)))
        }
    }
    return $messages
}

# The test the row asks for: an empty plan worktree for a pending row, one round, and the round reclaims it. The
# fixture is a real git repository in %TEMP%; the round is this file invoked as the fleet invokes it, with a stub
# runner that records it was reached, so a reclaim that happened only because nothing else ran cannot pass.
function Invoke-ReclaimSelfTest {
    Clear-GitFixtureEnvironment
    $root = Join-Path $env:TEMP ('rounds-reclaim-selftest-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
    $repo = Join-Path $root 'fixture-repo'
    $emptyTree = Join-Path $root 'empty-tree'
    $workingTree = Join-Path $root 'working-tree'
    $doneTree = Join-Path $root 'done-tree'
    $marker = Join-Path $root 'runner-ran.txt'
    $stub = Join-Path $root 'stub-runner.ps1'
    $registry = Join-Path $root 'registry.json'
    $out = $null
    $problems = @()
    try {
        New-Item -ItemType Directory -Force -Path (Join-Path $repo 'docs') | Out-Null
        [System.IO.File]::WriteAllText((Join-Path $repo 'docs\PLAN.json'), (@{ tasks = @(
            @{ id = 'empty-tree-row'; status = 'pending'; title = 'fixture: an empty plan worktree'; files = @('x.txt') },
            @{ id = 'working-tree-row'; status = 'pending'; title = 'fixture: a tree holding work'; files = @('y.txt') },
            @{ id = 'done-tree-row'; status = 'done'; title = 'fixture: a finished row keeps its tree'; files = @('z.txt') }
        ) } | ConvertTo-Json -Depth 6))
        [System.IO.File]::WriteAllText((Join-Path $repo 'README.md'), "fixture repository for the reclaim self-test`n")
        [System.IO.File]::WriteAllText($stub, @'
param([string]$Repo = '', [string]$Main = '', [int]$Max = 1, [int]$Minutes = 1, [string]$Test = '', [string]$DependencyStore = '')
[System.IO.File]::WriteAllText((Join-Path $env:ROUNDS_SELFTEST_ROOT 'runner-ran.txt'), ("round reached the runner in {0} with '{1}'" -f $Repo, $Test))
exit 0
'@)
        [System.IO.File]::WriteAllText($registry, (@{ runner = $stub; projects = @(@{ name = 'fixture'; path = $repo; test = 'echo ok'; branch = 'master' }) } | ConvertTo-Json -Depth 6))

        $null = & git -C $repo init -q -b master 2>&1
        $null = & git -C $repo config user.name rounds-selftest 2>&1
        $null = & git -C $repo config user.email selftest@example.invalid 2>&1
        $null = & git -C $repo config commit.gpgsign false 2>&1
        $null = & git -C $repo add -A 2>&1
        $null = & git -C $repo commit -q -m 'fixture: base' 2>&1
        $null = & git -C $repo worktree add -q -b plan/empty-tree-row $emptyTree master 2>&1
        $null = & git -C $repo worktree add -q -b plan/working-tree-row $workingTree master 2>&1
        $null = & git -C $repo worktree add -q -b plan/done-tree-row $doneTree master 2>&1
        [System.IO.File]::WriteAllText((Join-Path $workingTree 'work-in-progress.txt'), "uncommitted work`n")

        # -DryRun must print the removal and delete nothing (the row's note: "DryRun only prints it").
        $dry = @(& powershell -NoProfile -ExecutionPolicy Bypass -File $PSCommandPath -Registry $registry -Only fixture -Max 1 -Minutes 1 -DryRun 2>&1)
        $dryCode = $LASTEXITCODE
        $dryText = ($dry | ForEach-Object { "$_" }) -join "`n"
        if ($dryCode -ne 0) { $problems += ("the dry run exited {0}, not 0" -f $dryCode) }
        if ($dryText -notmatch 'would remove') { $problems += "the dry run printed no 'would remove' line for the empty plan worktree" }
        if (-not (Test-Path -LiteralPath $emptyTree)) { $problems += "the dry run removed the empty plan worktree - -DryRun must only print" }
        $null = & git -C $repo rev-parse --verify --quiet refs/heads/plan/empty-tree-row 2>$null
        if ($LASTEXITCODE -ne 0) { $problems += "the dry run deleted the empty row's branch plan/empty-tree-row" }

        $env:ROUNDS_SELFTEST_ROOT = $root
        try {
            $out = @(& powershell -NoProfile -ExecutionPolicy Bypass -File $PSCommandPath -Registry $registry -Only fixture -Max 1 -Minutes 1 2>&1)
            $code = $LASTEXITCODE
        } finally { Remove-Item Env:ROUNDS_SELFTEST_ROOT -ErrorAction SilentlyContinue }
        $text = ($out | ForEach-Object { "$_" }) -join "`n"

        if ($code -ne 0) { $problems += ("the round exited {0}, not 0" -f $code) }
        if ($text -notmatch 'reclaim') { $problems += "the round printed no reclaim line" }
        if (Test-Path -LiteralPath $emptyTree) { $problems += ("the empty plan worktree at {0} survived" -f $emptyTree) }
        $null = & git -C $repo rev-parse --verify --quiet refs/heads/plan/empty-tree-row 2>$null
        if ($LASTEXITCODE -eq 0) { $problems += "the empty row's branch plan/empty-tree-row survived" }
        if (-not (Test-Path -LiteralPath $marker)) { $problems += "the round never reached the runner, so the reclaim was not a pre-flight of a real round" }
        if (-not (Test-Path -LiteralPath $workingTree)) { $problems += "the tree holding uncommitted work was removed - a reclaim must not delete work" }
        $null = & git -C $repo rev-parse --verify --quiet refs/heads/plan/working-tree-row 2>$null
        if ($LASTEXITCODE -ne 0) { $problems += "the working row's branch plan/working-tree-row was deleted" }
        # The reclaim is for PENDING rows: a finished row's tree is the driver's to read, even with no diff.
        if (-not (Test-Path -LiteralPath $doneTree)) { $problems += "the empty plan worktree of a done row was removed - only pending rows may be reclaimed" }
        $null = & git -C $repo rev-parse --verify --quiet refs/heads/plan/done-tree-row 2>$null
        if ($LASTEXITCODE -ne 0) { $problems += "the done row's branch plan/done-tree-row was deleted" }
    } finally {
        if (Test-Path -LiteralPath $repo) {
            $null = & git -C $repo worktree remove --force $emptyTree 2>&1
            $null = & git -C $repo worktree remove --force $workingTree 2>&1
            $null = & git -C $repo worktree remove --force $doneTree 2>&1
            $null = & git -C $repo worktree prune 2>&1
        }
        Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
    }
    if ($out) { foreach ($line in $out) { Write-Host "$line" } }
    if ($problems.Count) {
        foreach ($p in $problems) { Write-Host ("selftest: FAIL {0}" -f $p) }
        return 1
    }
    Write-Host "selftest: PASS - the round reclaimed the empty plan worktree of a pending row and left the tree holding work alone"
    return 0
}

if ($SelfTest) { exit (Invoke-ReclaimSelfTest) }

# --- A FINISHED ROW IS CLOSED BY THE DRIVER (2026-12-04) -------------------------------------------------------
# Measured this day: 109 s of correct work - GGUF case 5, 5/5, findings green, evidence committed - was reported
# BLOCKED because the worker recorded its result and left `status` pending, which is exactly what the brief tells a
# session to do (the store refuses `done` from anyone whose row names no commit the trunk holds). The runner already
# runs the acceptance on the branch, so it holds the verdict before the session exits; that verdict decides. The fix is
# the runner's (iimage scripts/run-plan.ps1, 2026-12-04), and this is the fleet's test of it: one round through THIS
# file against the real runner, because a stub runner would only prove the stub.
#
# The fixture is a throwaway git repository with a bare origin and TWO pending rows in the split shape the loop moved
# to on 2026-12-01: specs in docs/rows, status in logs/plan-state.db. A file ledger is not the shape to test here - it
# marks a claimed row 'running', which the driver already treated as unrecorded, so such a fixture would pass without
# exercising the closing move. The stand-in session reads a control file: `commit` writes a file, commits it, and
# hands its claim back; `empty` hands it back and commits nothing. Neither writes a status or a result, so the row is
# pending when the round reaches its verdict - the measured shape. What a round must then do: the committed branch is
# verified and lands (row done in the store, work in the trunk, tree gone); the empty one still blocks and keeps its
# tree, so the closing move cannot be a blanket "no status means done".
function Invoke-CloseSelfTest {
    Clear-GitFixtureEnvironment
    $root = Join-Path $env:TEMP ('rounds-close-selftest-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
    $repo = Join-Path $root 'fixture-repo'
    $origin = Join-Path $root 'origin.git'
    $workRoot = Join-Path $root 'fixture-repo-work'
    $control = Join-Path $root 'control.json'
    $standIn = Join-Path $root 'stand-in-session.ps1'
    $standInCmd = Join-Path $root 'stand-in-session.cmd'
    $fixtureRegistry = Join-Path $root 'registry.json'
    $silentRow = 'a-silent-worker-whose-work-passes'
    $emptyRow = 'a-silent-worker-with-nothing-to-land'
    $problems = @()
    $out = @()

    # The runner is whatever the fleet actually runs, read from the registry rather than hardcoded: the fleet's contract
    # is devloop.json, and a test that named a second path would pass against a driver no project uses. Its state tool is
    # the one beside it, which is also the one this file reads rows with.
    $registryPath = if ($Registry) { $Registry } else { Join-Path (Split-Path -Parent $PSScriptRoot) 'devloop.json' }
    $runner = ''
    try { $runner = "$((Get-Content -Raw -Encoding utf8 -LiteralPath $registryPath | ConvertFrom-Json).runner)".Trim() } catch { }
    if (-not $runner) { $runner = 'C:\Users\kevin\plan-loop\scripts\run-plan.ps1' }
    if (-not (Test-Path -LiteralPath $runner)) {
        Write-Host ("selftest: FAIL - the fleet's runner is missing at {0}, so one round cannot be run against a fixture" -f $runner)
        return 1
    }
    $stateTool = Join-Path (Split-Path -Parent $runner) 'plan-state.ts'
    if (-not (Test-Path -LiteralPath $stateTool)) { $stateTool = 'C:\Users\kevin\plan-loop\scripts\plan-state.ts' }
    if (-not (Test-Path -LiteralPath $stateTool)) {
        Write-Host ("selftest: FAIL - the row state tool is missing at {0}, so the fixture's rows cannot be seeded or read" -f $stateTool)
        return 1
    }

    try {
        # The split shape the loop moved to on 2026-12-01, and the one the measured row lived in: row specs in docs/rows,
        # status in logs/plan-state.db. A file ledger marks a claimed row 'running', which the driver already treated as
        # unrecorded - so a file-ledger fixture would pass without testing the closing move at all.
        New-Item -ItemType Directory -Force -Path (Join-Path $repo 'docs\rows') | Out-Null
        $spec = @(
            @{ id = $silentRow; title = 'fixture: the worker commits and writes no status'; acceptance = 'the fixture asserts it'; note = 'fixture row'; kind = 'none'; size = 'small'; budget = 5; origin = 'test'; status = 'pending' },
            @{ id = $emptyRow; title = 'fixture: the worker commits nothing and writes no status'; acceptance = 'the fixture asserts it'; note = 'fixture row'; kind = 'none'; size = 'small'; budget = 5; origin = 'test'; status = 'pending' }
        )
        foreach ($one in $spec) {
            [System.IO.File]::WriteAllText((Join-Path $repo ('docs\rows\{0}.json' -f $one.id)), ($one | ConvertTo-Json -Depth 4))
        }
        [System.IO.File]::WriteAllText((Join-Path $repo 'README.md'), "Fixture repository for the closing self-test. It states no version and builds no crate.`n")
        [System.IO.File]::WriteAllText((Join-Path $repo '.gitignore'), "logs/`n")
        # The stand-in does what the brief asks of a session and then hands its claim back: it commits its work, writes no
        # status and records no result, so the row stands pending when the round reaches its verdict - the measured shape.
        [System.IO.File]::WriteAllText($standIn, @'
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$control = Get-Content -Raw -LiteralPath (Join-Path $here 'control.json') | ConvertFrom-Json
$cwd = $null
for ($i = 0; $i -lt $args.Count; $i++) { if ($args[$i] -eq '--cwd') { $cwd = $args[$i + 1] } }
if (-not $cwd) { Write-Output 'the stand-in was started without --cwd'; exit 3 }
if ($control.mode -eq 'commit') {
    New-Item -ItemType Directory -Force -Path (Join-Path $cwd 'notes') | Out-Null
    [System.IO.File]::WriteAllText((Join-Path $cwd 'notes\silent-worker.txt'), "the worker wrote this and never touched docs or the store`n")
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $null = & git -C $cwd add -A 2>&1
        $null = & git -C $cwd commit -q -m 'stand-in worker: the row, committed, no status written' 2>&1
        $code = $LASTEXITCODE
    } finally { $ErrorActionPreference = $previous }
    if ($code -ne 0) { exit $code }
}
# The claim goes back and nothing else is written: no status, no result note. This is the session whose finished work the
# driver used to report BLOCKED.
& $(if ($control.bun) { $control.bun } else { 'bun' }) $control.state 'release' '--repo' $control.repo '--row' $control.task | Out-Null
exit 0
'@)
        [System.IO.File]::WriteAllText($standInCmd, "@echo off`r`npowershell -NoProfile -ExecutionPolicy Bypass -File `"%~dp0stand-in-session.ps1`" %*`r`nexit /b %ERRORLEVEL%`r`n")
        $bunPath = (Get-Command bun -ErrorAction SilentlyContinue).Source
        if (-not $bunPath) {
            Write-Host "selftest: FAIL - bun is not on PATH, so a split-ledger fixture cannot be seeded"
            return 1
        }
        # `omp` is the stand-in: the runner starts it instead of the machine's real omp, so a round costs no model call.
        [System.IO.File]::WriteAllText($fixtureRegistry, (@{ runner = $runner; projects = @(@{ name = 'fixture'; path = $repo; test = 'cmd /c exit 0'; branch = 'master'; omp = $standInCmd }) } | ConvertTo-Json -Depth 6))

        $null = & git -C $repo init -q -b master 2>&1
        $null = & git -C $repo config user.name rounds-selftest 2>&1
        $null = & git -C $repo config user.email selftest@example.invalid 2>&1
        $null = & git -C $repo config commit.gpgsign false 2>&1
        $null = & git -C $repo config core.autocrlf false 2>&1
        $null = & git -C $repo add -A 2>&1
        $null = & git -C $repo commit -q -m 'fixture: two pending rows' 2>&1
        New-Item -ItemType Directory -Force -Path $origin | Out-Null
        $null = & git -C $origin init -q --bare 2>&1
        $null = & git -C $repo remote add origin $origin 2>&1
        $null = & git -C $repo push -q -u origin master 2>&1
        $null = & bun $stateTool sync --repo $repo 2>&1

        function Set-Control([string]$Mode, [string]$Task) {
            [System.IO.File]::WriteAllText($control, (@{ mode = $Mode; task = $Task; repo = $repo; bun = $bunPath; state = $stateTool } | ConvertTo-Json))
        }
        function Get-Row([string]$Id) {
            $dump = ((& bun $stateTool dump --repo $repo 2>&1) -join '') | ConvertFrom-Json
            return $dump.rows.PSObject.Properties[$Id].Value
        }
        # Exactly what the fleet does: this file, this registry, one project, one round.
        function Invoke-OneRound {
            $env:ROUNDS_SELFTEST_ROOT = $root
            try {
                $lines = @(& powershell -NoProfile -ExecutionPolicy Bypass -File $PSCommandPath -Registry $fixtureRegistry -Only fixture -Max 1 -Minutes 1 2>&1)
                $code = $LASTEXITCODE
            } finally { Remove-Item Env:ROUNDS_SELFTEST_ROOT -ErrorAction SilentlyContinue }
            return [pscustomobject]@{ code = $code; text = (($lines | ForEach-Object { "$_" }) -join "`n") }
        }

        # --- round 1: the worker commits its work, writes no status ----------------------------------------------------
        Set-Control 'commit' $silentRow
        $run = Invoke-OneRound
        $out += @('round 1 (worker commits, no status written):', $run.text)
        if ($run.code -ne 0) { $problems += ("round 1 exited {0}, not 0" -f $run.code) }
        if ($run.text -notmatch 'no result recorded in the ledger') {
            $problems += "round 1 never reached the closing move, so the branch-with-work path was not exercised"
        }
        if ($run.text -notmatch ('done: ' + [regex]::Escape($silentRow))) {
            $said = @($run.text -split "`n" | Where-Object { $_ -match 'blocked: |done: |refused: |stopped' })
            $problems += ("round 1 did not close the silent row as done; it said: {0}" -f ($said -join ' | '))
        }
        $row = Get-Row $silentRow
        if ("$($row.status)" -ne 'done') { $problems += ("the store records the silent row as '{0}', not done" -f "$($row.status)") }
        if (-not "$($row.verified_commit)".Trim()) { $problems += "the done row names no commit, so the store accepted a done row no trunk carries" }
        if ((Get-GitText $repo @('show', 'master:notes/silent-worker.txt')).text -notmatch 'never touched') {
            $problems += "the worker's commit is not in the trunk, so the row was closed without its tree being merged"
        }
        if ((Get-GitText $repo @('rev-parse', '--verify', '--quiet', "refs/heads/plan/$silentRow")).code -eq 0) {
            $problems += "the merged row's branch plan/$silentRow survived, so the round did not finish landing it"
        }
        if (Test-Path -LiteralPath (Join-Path $workRoot $silentRow)) {
            $problems += "the merged row's worktree survived - a done row's tree is removed"
        }

        # --- round 2: a worker that commits nothing must still block, or the closing move ignores its own condition ----
        Set-Control 'empty' $emptyRow
        $run2 = Invoke-OneRound
        $out += @('round 2 (worker commits nothing, no status written):', $run2.text)
        if ($run2.code -ne 0) { $problems += ("round 2 exited {0}, not 0" -f $run2.code) }
        if ($run2.text -notmatch ('blocked: ' + [regex]::Escape($emptyRow))) {
            $problems += "a session that committed nothing and wrote no status was not blocked - the closing move must depend on the branch holding work"
        }
        $row2 = Get-Row $emptyRow
        if ("$($row2.status)" -ne 'blocked') { $problems += ("a row with an empty branch was recorded as '{0}', not blocked" -f "$($row2.status)") }
        if ("$($row2.verified_commit)".Trim()) { $problems += "the blocked row names a commit, so the store accepted a done-shaped record for empty work" }
        if ((Get-GitText $repo @('rev-parse', '--verify', '--quiet', "refs/heads/plan/$emptyRow")).code -ne 0) {
            $problems += "the blocked row's branch plan/$emptyRow is gone - a blocked row keeps its branch and tree"
        }
        if (-not (Test-Path -LiteralPath (Join-Path $workRoot $emptyRow))) {
            $problems += "the blocked row's tree was removed - a blocked row keeps its tree"
        }
    } finally {
        if (Test-Path -LiteralPath $repo) {
            $null = & git -C $repo worktree remove --force (Join-Path $workRoot $silentRow) 2>&1
            $null = & git -C $repo worktree remove --force (Join-Path $workRoot $emptyRow) 2>&1
            $null = & git -C $repo worktree prune 2>&1
        }
        Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
    }
    foreach ($line in $out) { foreach ($one in ($line -split "`n")) { Write-Host $one } }
    if ($problems.Count) {
        foreach ($p in $problems) { Write-Host ("selftest: FAIL {0}" -f $p) }
        return 1
    }
    Write-Host "selftest: PASS - a round whose worker committed and wrote no status ended done with its tree merged, and a round whose worker committed nothing still blocked"
    return 0
}

if ($CloseSelfTest) { exit (Invoke-CloseSelfTest) }

# The verdict a runner's printed output carries (2026-12-14). The exit code is not enough: a refused merge and a
# stopped-before-start both exit 0 with done=0. Returned fields: done (null when no summary line was printed), rows
# (merge/landing refusals carrying row id and reason), stoppedBefore (the stopped-before-starting reasons). Kept as a
# pure function so tools/test-rounds.ps1 can feed it fixture output through the whole file rather than reading this
# logic alone.
function Get-RoundVerdict([string[]]$Lines) {
    $text = (@($Lines) | ForEach-Object { "$_" }) -join "`n"
    $done = $null
    $summary = [regex]::Match($text, '(?m)^\s*summary:[^\r\n]*\bdone=(\d+)')
    if ($summary.Success) { $done = [int]$summary.Groups[1].Value }
    $rows = @()
    foreach ($m in [regex]::Matches($text, '(?m)^\s*(?:merge|landing) refused \(not a conflict\):\s*(.+?)\s+-\s+(.+?)\s*$')) {
        $rows += [pscustomobject]@{ row = $m.Groups[1].Value.Trim(); why = $m.Groups[2].Value.Trim() }
    }
    $stoppedBefore = @()
    foreach ($m in [regex]::Matches($text, '(?m)^\s*stopped before starting:\s*(.+?)\s*$')) {
        $stoppedBefore += $m.Groups[1].Value.Trim()
    }
    $refused = ($null -eq $done -or $done -eq 0) -and ($rows.Count -gt 0 -or $stoppedBefore.Count -gt 0)
    return [pscustomobject]@{ done = $done; rows = $rows; stoppedBefore = $stoppedBefore; refused = $refused }
}

# --- WHAT A STOPPED ROUND LEFT BEHIND (2026-12-06) ---------------------------------------------------------------
# Market 2026-12-06: g-harness-evals #21 (0.0.136, 2026-12-04T09:13Z) stopped 104 of its 150 week-runs at a planned
# half-way look and could not tell a stop from exhaustion, because the only record was the exit code. The same gap was
# here: the loop read the runner's exit code and never re-read the ledger, and both outcomes printed `round finished`.
# So a round that did not exit 0 re-reads the two places the pre-flight reads - the split store (docs/rows +
# logs/plan-state.db) or the file view (docs/PLAN.json) - after the round, and prints the row still claimed, the rows
# still pending, and the minutes spent. `running` is the store's word for a claim a round did not hand back; an older
# file ledger calls it the same, and `active` is accepted because the report must not read a synonym as no row.
function Get-PlanStateAfterRound([string]$Path, [string]$StateTool = 'C:\Users\kevin\plan-loop\scripts\plan-state.ts') {
    $rowsDir = Join-Path $Path 'docs\rows'
    $ledger = Join-Path $Path 'docs\PLAN.json'
    if (Test-Path -LiteralPath $rowsDir) {
        $dump = ((& bun $StateTool dump --repo $Path 2>$null) -join '') | ConvertFrom-Json
        $rows = @($dump.rows.PSObject.Properties | ForEach-Object { $_.Value })
    } elseif (Test-Path -LiteralPath $ledger) {
        $rows = @((Get-Content -Raw -Encoding utf8 -LiteralPath $ledger | ConvertFrom-Json).tasks)
    } else {
        return $null
    }
    $active = @($rows | Where-Object { @('running', 'active') -contains "$($_.status)".Trim().ToLowerInvariant() } |
        ForEach-Object { "$($_.id)".Trim() } | Where-Object { $_ })
    $pending = @($rows | Where-Object { "$($_.status)".Trim().ToLowerInvariant() -eq 'pending' } |
        ForEach-Object { "$($_.id)".Trim() } | Where-Object { $_ })
    return [pscustomobject]@{ active = $active; pending = $pending }
}

# The test the row asks for: two throwaway fixtures through THIS file. A round that claims a pending row (and leaves a
# second row pending) and then exits 1 without handing the claim back is the shape a crashed round leaves; the real
# runner blocks a failed row and exits 0 (the existing -CloseSelfTest holds that behaviour), so a fixture that must
# exit non-zero necessarily stands
# where the round process stands. The second fixture claims and releases its row and exits 0: a clean round, which must
# print no stop line and keep the summary's shape.
function Invoke-StopSelfTest {
    Clear-GitFixtureEnvironment
    $root = Join-Path $env:TEMP ('rounds-stop-selftest-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
    $stopRow = 'fixture-stopped-round-row'
    $cleanRow = 'fixture-clean-round-row'
    $problems = @()
    $out = @()

    # The state tool is the one beside the fleet's real runner, the same discovery the closing test uses; a fixture that
    # named a second store tool would prove a tool the fleet does not run.
    $registryPath = if ($Registry) { $Registry } else { Join-Path (Split-Path -Parent $PSScriptRoot) 'devloop.json' }
    $runner = ''
    try { $runner = "$((Get-Content -Raw -Encoding utf8 -LiteralPath $registryPath | ConvertFrom-Json).runner)".Trim() } catch { }
    if (-not $runner) { $runner = 'C:\Users\kevin\plan-loop\scripts\run-plan.ps1' }
    $stateTool = Join-Path (Split-Path -Parent $runner) 'plan-state.ts'
    if (-not (Test-Path -LiteralPath $stateTool)) { $stateTool = 'C:\Users\kevin\plan-loop\scripts\plan-state.ts' }
    if (-not (Test-Path -LiteralPath $stateTool)) {
        Write-Host ("selftest: FAIL - the row state tool is missing at {0}, so the fixture's rows cannot be seeded or read" -f $stateTool)
        return 1
    }
    $bunPath = (Get-Command bun -ErrorAction SilentlyContinue).Source
    if (-not $bunPath) {
        Write-Host "selftest: FAIL - bun is not on PATH, so a split-ledger fixture cannot be seeded"
        return 1
    }

    # The stand-in for the round process: it takes the arguments the fleet passes its runner and does the one thing the
    # report must be able to see - take a claim - then, in `stopped` mode, exits 1 still holding it. The claim survives
    # because the process ends without the release a real round performs on its way out.
    $standInBody = @'
[CmdletBinding()]
param(
    [string]$Repo = '',
    [string]$Main = 'master',
    [int]$Max = 1,
    [int]$Minutes = 60,
    [string]$Test = '',
    [string]$DependencyStore = '',
    [string]$Omp = ''
)
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$control = Get-Content -Raw -LiteralPath (Join-Path $here 'control.json') | ConvertFrom-Json
$bun = if ("$($control.bun)".Trim()) { $control.bun } else { 'bun' }
$previous = $ErrorActionPreference
$ErrorActionPreference = 'Continue'
try { $null = & $bun $control.state claim --repo $control.repo --row $control.row --worker $control.worker 2>&1; $claimCode = $LASTEXITCODE }
finally { $ErrorActionPreference = $previous }
if ($claimCode -ne 0) { Write-Output ("stand-in: the claim failed with exit {0}" -f $claimCode); exit $claimCode }
if ($control.mode -eq 'stopped') { exit 1 }
try { $null = & $bun $control.state release --repo $control.repo --row $control.row --worker $control.worker 2>&1 }
finally { $ErrorActionPreference = $previous }
exit 0
'@

    function New-StopFixture([string]$Name, [string]$Mode, [string]$Row, [string]$Root, [string]$Body, [string]$State, [string]$Bun, [string]$CompanionRow = '') {
        $repo = Join-Path $Root $Name
        New-Item -ItemType Directory -Force -Path (Join-Path $repo 'docs\rows') | Out-Null
        $spec = @{ id = $Row; title = 'fixture: the round stops here'; acceptance = 'the fixture asserts it'; note = 'fixture row'; kind = 'none'; size = 'small'; budget = 1; origin = 'test'; status = 'pending' }
        [System.IO.File]::WriteAllText((Join-Path $repo ('docs\rows\{0}.json' -f $Row)), ($spec | ConvertTo-Json -Depth 4))
        if ($CompanionRow) {
            $other = @{ id = $CompanionRow; title = 'fixture: a pending row the stopped round did not reach'; acceptance = 'the fixture asserts it'; note = 'fixture row'; kind = 'none'; size = 'small'; budget = 1; origin = 'test'; status = 'pending' }
            [System.IO.File]::WriteAllText((Join-Path $repo ('docs\rows\{0}.json' -f $CompanionRow)), ($other | ConvertTo-Json -Depth 4))
        }
        [System.IO.File]::WriteAllText((Join-Path $repo 'README.md'), "Fixture repository for the stopped-round self-test.`n")
        [System.IO.File]::WriteAllText((Join-Path $repo '.gitignore'), "logs/`n")
        # Each fixture carries its own copy of the stand-in, so its control file sits beside the script it steers.
        $standIn = Join-Path $repo 'stand-in-session.ps1'
        [System.IO.File]::WriteAllText($standIn, $Body)
        [System.IO.File]::WriteAllText((Join-Path $repo 'control.json'), (@{ mode = $Mode; row = $Row; repo = $repo; state = $State; bun = $Bun; worker = 'fixture' } | ConvertTo-Json))
        $registry = Join-Path $repo 'registry.json'
        [System.IO.File]::WriteAllText($registry, (@{ runner = $standIn; projects = @(@{ name = 'fixture'; path = $repo; test = 'cmd /c exit 0'; branch = 'master'; budget = 1 }) } | ConvertTo-Json -Depth 6))
        $null = & git -C $repo init -q -b master 2>&1
        $null = & git -C $repo config user.name rounds-selftest 2>&1
        $null = & git -C $repo config user.email selftest@example.invalid 2>&1
        $null = & git -C $repo config commit.gpgsign false 2>&1
        $null = & git -C $repo config core.autocrlf false 2>&1
        $null = & git -C $repo add -A 2>&1
        $null = & git -C $repo commit -q -m 'fixture: one pending row' 2>&1
        $null = & $Bun $State sync --repo $repo 2>&1
        # A STALE GENERATED VIEW (measured 2026-12-14 03:43:51): after seeding, docs/PLAN.json says this row is done
        # while the store is pending. A pre-flight that reads the view before the store skips the fixture "no
        # pending row" and fails these assertions, which is exactly how first-circle was idled.
        [System.IO.File]::WriteAllText((Join-Path $repo 'docs\PLAN.json'), (@{ tasks = @(@{ id = $Row; status = 'done'; title = 'stale view' }) } | ConvertTo-Json -Depth 4))
        return [pscustomobject]@{ repo = $repo; registry = $registry }
    }

    # Exactly what the fleet does: this file, this registry, one project, one round.
    function Invoke-FleetRound([string]$RegistryPath, [string]$FixtureRoot) {
        $env:ROUNDS_SELFTEST_ROOT = $FixtureRoot
        try {
            $lines = @(& powershell -NoProfile -ExecutionPolicy Bypass -File $PSCommandPath -Registry $RegistryPath -Only fixture -Max 1 -Minutes 1 2>&1)
            $code = $LASTEXITCODE
        } finally { Remove-Item Env:ROUNDS_SELFTEST_ROOT -ErrorAction SilentlyContinue }
        return [pscustomobject]@{ code = $code; text = (($lines | ForEach-Object { "$_" }) -join "`n") }
    }

    try {
        $pendingRow = 'fixture-pending-row-left'
        $stopped = New-StopFixture 'fixture-stopped' 'stopped' $stopRow $root $standInBody $stateTool $bunPath $pendingRow
        $clean = New-StopFixture 'fixture-clean' 'clean' $cleanRow $root $standInBody $stateTool $bunPath

        # --- fixture 1: the round exits 1 while the row is still claimed ----------------------------------------------
        $run = Invoke-FleetRound $stopped.registry $root
        $out += @('fixture 1 (the round exits 1 while holding a claimed row):', $run.text)
        if ($run.code -ne 1) { $problems += ("the stopped round's fleet pass exited {0}, not 1" -f $run.code) }
        $stopPattern = 'stopped - fixture: round exit 1, active row ' + [regex]::Escape($stopRow) + ', 1 pending row\(s\) remaining, [0-9.]+ of 1 min spent'
        $stopLines = @($run.text -split "`n" | Where-Object { $_ -match '^stopped - ' })
        if ($stopLines.Count -ne 1) { $problems += ("expected exactly one stopped line, found {0}: {1}" -f $stopLines.Count, ($stopLines -join ' | ')) }
        if ($run.text -notmatch $stopPattern) { $problems += "the stopped line did not name the exit code, the claimed row, the pending rows and the minutes spent" }
        if ($run.text -notmatch 'rounds: 1 ran, 0 skipped, 1 failed, 1 min per round, 1 row\(s\) per project') {
            $problems += "the summary line lost its shape"
        }
        $rowStatus = ''
        try {
            $dump = ((& $bunPath $stateTool dump --repo $stopped.repo 2>&1) -join '') | ConvertFrom-Json
            $rowStatus = "$($dump.rows.PSObject.Properties[$stopRow].Value.status)"
        } catch { }
        if ($rowStatus -ne 'running') {
            $problems += ("the store records the stopped row as '{0}', so the stop line was not read from a held claim" -f $rowStatus)
        }
        $pendingStatus = ''
        try { $pendingStatus = "$($dump.rows.PSObject.Properties[$pendingRow].Value.status)" } catch { }
        if ($pendingStatus -ne 'pending') {
            $problems += ("the store records the unreached row as '{0}', so the pending count was not read from the store" -f $pendingStatus)
        }

        # --- fixture 2: a round that finishes cleanly prints no stop line and keeps the summary's shape ----------------
        $run2 = Invoke-FleetRound $clean.registry $root
        $out += @('fixture 2 (the round finishes cleanly):', $run2.text)
        if ($run2.code -ne 0) { $problems += ("the clean round's fleet pass exited {0}, not 0" -f $run2.code) }
        if ($run2.text -match '^stopped - ') { $problems += "a round that exited 0 printed a stop line" }
        if ($run2.text -notmatch 'round finished, exit 0') { $problems += "the clean round was not reported as finished, exit 0" }
        if ($run2.text -notmatch 'rounds: 1 ran, 0 skipped, 0 failed, 1 min per round, 1 row\(s\) per project') {
            $problems += "the clean round's summary line lost its shape"
        }
        $cleanStatus = ''
        try {
            $dump2 = ((& $bunPath $stateTool dump --repo $clean.repo 2>&1) -join '') | ConvertFrom-Json
            $cleanStatus = "$($dump2.rows.PSObject.Properties[$cleanRow].Value.status)"
        } catch { }
        if ($cleanStatus -ne 'pending') {
            $problems += ("the clean fixture's row is '{0}', so it was not handed back" -f $cleanStatus)
        }
    } finally {
        Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
    }
    foreach ($line in $out) { foreach ($one in ($line -split "`n")) { Write-Host $one } }
    if ($problems.Count) {
        foreach ($p in $problems) { Write-Host ("selftest: FAIL {0}" -f $p) }
        return 1
    }
    Write-Host "selftest: PASS - a round that exited 1 while holding a claimed row printed one line naming exit 1, that row, 1 pending row remaining and the minutes spent; a round that exited 0 printed no stop line; the summary kept its shape"
    return 0
}

if ($StopSelfTest) { exit (Invoke-StopSelfTest) }

$ErrorActionPreference = 'Stop'
if (-not $Registry) { $Registry = Join-Path (Split-Path -Parent $PSScriptRoot) 'devloop.json' }
if (-not (Test-Path -LiteralPath $Registry)) { Write-Output ("rounds: no registry at {0}" -f $Registry); exit 2 }
$spec = Get-Content -Raw -Encoding utf8 -LiteralPath $Registry | ConvertFrom-Json

$runner = "$($spec.runner)"
if (-not $runner.Trim()) { $runner = 'C:\Users\kevin\plan-loop\scripts\run-plan.ps1' }
if (-not (Test-Path -LiteralPath $runner)) { Write-Output ("rounds: the runner is missing at {0}" -f $runner); exit 2 }

$projects = @($spec.projects)
if ($Only.Count) { $projects = @($projects | Where-Object { $Only -contains $_.name }) }

# Frozen evidence trees are read-only by rule, not by preference: C:\Users\kevin\ai_bench holds the lab's
# measurements (AGENTS.md), so a round there could rewrite what a published number was measured into. A registry
# entry names the prefix in `noRounds`; nothing else in this file may claim such a project.
$frozen = @($spec.noRounds)
function Test-Frozen([string]$Path) {
    foreach ($prefix in $frozen) { if ("$prefix".Trim() -and $Path.StartsWith("$prefix", [System.StringComparison]::OrdinalIgnoreCase)) { return $true } }
    return $false
}

$ran = @()
$skipped = @()
$failed = @()
$refused = @()
$stamp = (Get-Date).ToString('s')

# THE GPU IS PROBED BEFORE ANY PROJECT THAT NEEDS IT (2026-12-03). On this night the card wedged during a render round:
# nvidia-smi answered nothing, seven of its processes accumulated at four-minute intervals and none of them could be
# killed (STILL ALIVE after Stop-Process -Force), and the driver spent forty minutes against a dead GPU before it wrote
# "reboot required". A round that needs the GPU must be skipped by name rather than started into that state, so the probe
# runs once per fleet pass, with a hard timeout, because the wedged command never returns on its own.
$script:gpuHealthy = $null
# TWO ATTEMPTS, FIVE SECONDS APART (2026-12-03 08:36). The first probe after a reboot failed at 12 s and the fleet skipped
# iimage as "wedged" - while a direct nvidia-smi answered in under a second two minutes later. The first call after boot
# waits on driver/WDDM initialisation, so one slow answer is not evidence of a deadlock; a wedged card fails both attempts.
function Test-GpuHealthy {
    if ($null -ne $script:gpuHealthy) { return $script:gpuHealthy }
    $ok = $false
    for ($attempt = 1; $attempt -le 2 -and -not $ok; $attempt++) {
        if ($attempt -gt 1) { Start-Sleep -Seconds 5 }
        $out = Join-Path $env:TEMP ('rounds-gpu-{0}-{1}.txt' -f $PID, $attempt)
        try {
            $proc = Start-Process -FilePath 'nvidia-smi.exe' -ArgumentList '--query-gpu=name,memory.used,memory.total','--format=csv,noheader' -NoNewWindow -PassThru -RedirectStandardOutput $out -RedirectStandardError "$out.err" -ErrorAction Stop
            # The ANSWER IS THE TEXT, not the exit code: measured 2026-12-03 08:39, $proc.ExitCode came back empty from a
            # Start-Process -PassThru object that had already exited (waited=True, out size=46, exit=), so `-eq 0` was
            # false on a perfectly healthy card and the fleet skipped iimage. A query that printed a GPU line answered.
            if ($proc.WaitForExit(12000)) { $ok = ((Get-Content -LiteralPath $out -Raw -ErrorAction SilentlyContinue) -match '\S') }
            else { try { Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue } catch { } }
        } catch { $ok = $false }
        finally { Remove-Item -LiteralPath $out, "$out.err" -ErrorAction SilentlyContinue }
    }
    $script:gpuHealthy = $ok
    return $ok
}

foreach ($p in $projects) {
    $path = "$($p.path)"
    if (-not (Test-Path -LiteralPath $path)) { $skipped += ("{0}: the directory does not exist" -f $p.name); continue }
    if (Test-Frozen $path) { $skipped += ("{0}: frozen evidence tree - read-only by rule" -f $p.name); continue }
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try { $isRepo = ((& git -C $path rev-parse --is-inside-work-tree 2>$null) -join '').Trim() -eq 'true' }
    finally { $ErrorActionPreference = $previous }
    if (-not $isRepo) { $skipped += ("{0}: not a git work tree, so no round there could claim, test or land" -f $p.name); continue }

    $ledger = Join-Path $path 'docs\PLAN.json'
    $rowsDir = Join-Path $path 'docs\rows'
    $pending = 0
    $pendingIds = @()
    # The generated view, read once so the split store's pending rows can be compared with what the view lists. A
    # missing or unparseable view lists nothing; the store is still the record.
    $viewIds = @{}
    $viewStatus = @{}
    if (Test-Path -LiteralPath $ledger) {
        try {
            $viewDoc = Get-Content -Raw -Encoding utf8 -LiteralPath $ledger | ConvertFrom-Json
            foreach ($t in @($viewDoc.tasks)) {
                if ($null -eq $t) { continue }
                $tid = "$($t.id)".Trim()
                if ($tid) {
                    $viewIds[$tid] = $true
                    $viewStatus[$tid] = "$($t.status)".Trim().ToLowerInvariant()
                }
            }
        } catch { }
    }
    # THE STORE IS THE RECORD, THE VIEW IS NOT (measured 2026-12-14 03:43:51). first-circle carried a tracked
    # docs/PLAN.json whose tasks showed 0 pending while its store held the-ci-checks-workflow-fails-on-main-too, and
    # this pre-flight read the view first and skipped the project "no pending row". The split shape moved row status
    # to the store on 2026-12-01; a generated view that is stale must never decide whether a queue has work.
    if (Test-Path -LiteralPath $rowsDir) {
        $stateTool = 'C:\Users\kevin\plan-loop\scripts\plan-state.ts'
        try {
            $dump = ((& bun $stateTool dump --repo $path 2>$null) -join '') | ConvertFrom-Json
            $storeStatus = @{}
            if ($dump -and $dump.PSObject.Properties['rows'] -and $dump.rows) {
                foreach ($prop in $dump.rows.PSObject.Properties) {
                    $sid = "$($prop.Name)".Trim()
                    if ($sid) { $storeStatus[$sid] = "$($prop.Value.status)".Trim().ToLowerInvariant() }
                }
            }
            # A ROW SPEC THE STORE HAS NEVER IMPORTED (measured 2026-12-13: fc kept six) enters as a sync would enter
            # it: the view's status when the view names it, pending otherwise. Without this the dump alone called fc
            # "no pending row" while six specs sat in docs/rows.
            foreach ($file in @(Get-ChildItem -LiteralPath $rowsDir -Filter '*.json' -File -ErrorAction SilentlyContinue)) {
                $sid = "$($file.BaseName)".Trim()
                if (-not $sid -or $storeStatus.ContainsKey($sid)) { continue }
                $adopted = if ($viewStatus.ContainsKey($sid) -and $viewStatus[$sid]) { $viewStatus[$sid] } else { 'pending' }
                $storeStatus[$sid] = $adopted
            }
            $pendingIds = @($storeStatus.Keys | Where-Object { $storeStatus[$_] -eq 'pending' } | Sort-Object)
            $pending = $pendingIds.Count
        } catch { $skipped += ("{0}: docs/rows exists but the store could not be read - {1}" -f $p.name, $_.Exception.Message); continue }
        # A ROW THE STORE HOLDS BUT THE VIEW LACKS IS NAMED (measured 2026-12-13): the view is generated from the store
        # and nothing regenerates it, so a pending row absent from it is invisible to anything that reads the view.
        # The store still decides whether the fleet plans; the line names the repository and every missing row.
        if ($pending -gt 0) {
            $missingFromView = @($pendingIds | Where-Object { -not $viewIds.ContainsKey($_) })
            if ($missingFromView.Count) {
                Write-Output ("view-lacks-row - {0} ({1}): docs/PLAN.json does not list pending row(s) the store holds: {2}; the store is the record and the fleet plans from it" -f $p.name, $path, ($missingFromView -join ', '))
            }
        }
    } elseif (Test-Path -LiteralPath $ledger) {
        try {
            $d = Get-Content -Raw -Encoding utf8 -LiteralPath $ledger | ConvertFrom-Json
            $pend = @($d.tasks | Where-Object { "$($_.status)" -eq 'pending' })
            $pending = $pend.Count
            $pendingIds = @($pend | ForEach-Object { "$($_.id)".Trim() } | Where-Object { $_ })
        } catch { $skipped += ("{0}: the ledger does not parse - {1}" -f $p.name, $_.Exception.Message); continue }
    } else {
        $skipped += ("{0}: neither docs/PLAN.json nor docs/rows - nothing to claim" -f $p.name); continue
    }
    if ($pending -eq 0) { $skipped += ("{0}: no pending row" -f $p.name); continue }

    $branch = "$($p.branch)"
    if (-not $branch.Trim()) { $branch = 'master' }
    # A project whose entry declares requires ["gpu"] is skipped, not started, when the card does not answer: the failure
    # mode is a forty-minute round against a driver deadlock, and the honest verdict is a named skip.
    if (@($p.requires) -contains 'gpu' -and -not (Test-GpuHealthy)) {
        $skipped += ("{0}: needs the GPU, and nvidia-smi did not answer twice (12 s each) - the card is wedged or the driver did not initialise; a reboot is the fix" -f $p.name)
        continue
    }
    $test = "$($p.test)"
    if (-not $test.Trim()) { $skipped += ("{0}: no test command in the registry" -f $p.name); continue }

    # A registry entry may name the session executable (`omp`). It is passed on as -Omp and named on the round's line,
    # because a round that starts something other than the machine's omp must say so - a fixture's stand-in that reads
    # like a real session is how a test proves nothing (2026-12-01, the runner's own note).
    $ompArg = ''
    $ompPath = "$($p.omp)"
    if ($ompPath.Trim()) { $ompArg = " -Omp '" + ($ompPath -replace "'", "''") + "'" }

    # THE PRE-FLIGHT THAT STOPS AN EMPTY TREE FROM LOOKING IN-FLIGHT (2026-12-04): reclaimed here, before the runner
    # is asked to claim, because the driver reads a plan/<row> tree as a hold and never reaps one that carries no work.
    foreach ($m in (Invoke-PlanWorktreeReclaim -Name "$($p.name)" -Repo $path -Ids $pendingIds -Trunk $branch -DryRun:$DryRun)) { Write-Output $m }

    $line = ("{0} {1}: {2} pending row(s), trunk {3}, test '{4}'" -f $stamp, $p.name, $pending, $branch, $test)
    if ($ompPath.Trim()) { $line += (", session '{0}'" -f $ompPath) }
    Write-Output $line
    if ($DryRun) { $ran += ("{0}: would run" -f $p.name); continue }

    # The round runs in this process so its exit code is this file's verdict. -Main is passed explicitly because
    # the runner's default is master and three of the five registered repositories land on main.
    # A GATE THAT NEEDS AN IGNORED STORE MUST GET IT (2026-12-03). fc's `node tools/checks.mjs --strict` passes 31/31 in
    # the main checkout and fails in a fresh worktree, because node_modules, apid and huntd are ignored/untracked; the
    # driver links what a registry entry names, and until now nothing passed those names on.
    $storeArg = ''
    $stores = @($p.dependencyStores | Where-Object { "$_".Trim() })
    if ($stores.Count) { $storeArg = " -DependencyStore '" + ($stores -join ',') + "'" }
    $capArg = ''
    if ($MaxPending -gt 0) {
        $capArg = " -MaxPending $MaxPending"
        Write-Output ("{0} {1}: pending cap overridden to {2} for this pass (the runner's own is 16)" -f $stamp, $p.name, $MaxPending)
    }
    $code = 1
    $roundStarted = Get-Date
    $roundLines = New-Object System.Collections.Generic.List[string]
    try {
        # The command string goes to the child as -EncodedCommand (base64 UTF-16LE). Measured 2026-12-14 16:05: with
        # `-Command "... -Test '$test'..."` the invoking PowerShell 5.1 native-argument quoting stripped the double
        # quotes from a test command like `cmd /c "a && b"`, leaving `cmd /c a && b`, which the driver's gate wrapper
        # (PowerShell 5.1) then refused as a parse error: every harness-lab gate read "the command never started - no
        # marker was written" and three rounds were blocked falsely (Q52). EncodedCommand carries the string verbatim.
        $inner = "& '$runner' -Repo '$path' -Main '$branch' -Max $Max -Minutes $Minutes -Test '$($test.Replace("'", "''"))'$storeArg$ompArg$capArg"
        $encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($inner))
        # Stderr is drained raw, never through PowerShell's 2>&1 native-command pipeline: measured 2026-12-14
        # 16:21 and 16:29, the driver's stderr carried a CLIXML stream past 12 KB and PowerShell 5.1 threw
        # "Cannot process the XML from the 'Error' stream ... position 12287" at the end of a round that had
        # already landed its row (Q53). Raw streams do not parse XML, and a large stderr cannot block the child.
        $psi = New-Object System.Diagnostics.ProcessStartInfo
        $psi.FileName = 'powershell.exe'
        $psi.Arguments = "-NoProfile -ExecutionPolicy Bypass -EncodedCommand $encoded"
        $psi.UseShellExecute = $false
        $psi.RedirectStandardOutput = $true
        $psi.RedirectStandardError = $true
        $psi.CreateNoWindow = $true
        $psi.StandardErrorEncoding = [Text.Encoding]::UTF8
        $proc = [System.Diagnostics.Process]::Start($psi)
        $errTask = $proc.StandardError.ReadToEndAsync()
        while ($null -ne ($line = $proc.StandardOutput.ReadLine())) {
            $roundLines.Add($line)
            Write-Output $line
        }
        $proc.WaitForExit()
        $code = $proc.ExitCode
        $errText = ''
        try { $errText = $errTask.GetAwaiter().GetResult() } catch { $errText = '' }
        if ($errText -and $errText -notmatch '^\s*#< CLIXML') {
            foreach ($el in ($errText -split "`r?`n")) { if ($el.Trim()) { Write-Output ("[stderr] " + $el) } }
        }
    } catch {
        Write-Output ("{0}: the runner threw - {1}" -f $p.name, $_.Exception.Message)
        $code = 1
    }
    $spent = [math]::Round(((Get-Date) - $roundStarted).TotalMinutes, 1)
    $verdict = if ($code -eq 0) { Get-RoundVerdict $roundLines.ToArray() } else { $null }
    if ($code -eq 0 -and $verdict.refused) {
        # Nothing landed. Name every refused row and every stopped-before-starting reason, do not add the project to
        # `$ran`, count it refused and make the pass exit non-zero.
        foreach ($r in $verdict.rows) {
            $refused += ("{0}: row {1} refused - {2}" -f $p.name, $r.row, $r.why)
        }
        foreach ($s in $verdict.stoppedBefore) {
            $refused += ("{0}: stopped before starting - {1}" -f $p.name, $s)
        }
        $logLine = ("{0} {1}: rounds.ps1 round refused - done={2} ({3} refusal(s))" -f $stamp, $p.name, $(if ($null -eq $verdict.done) { 'unknown' } else { $verdict.done }), ($verdict.rows.Count + $verdict.stoppedBefore.Count))
    } elseif ($code -eq 0) {
        $ran += ("{0}: round finished, exit 0" -f $p.name)
        $logLine = ("{0} {1}: rounds.ps1 round exit 0" -f $stamp, $p.name)
    } else {
        # A STOP NAMES WHAT IT LEFT, NOT JUST ITS CODE (2026-12-06). Read after the round, from the same ledgers the
        # pre-flight read, because only the post-round state can say whether a row is still claimed and how many are
        # left. A state that cannot be read is said to be unreadable rather than reported as `none`.
        $failed += $p.name
        $active = 'unknown'
        $leftPending = 0
        try {
            $after = Get-PlanStateAfterRound -Path $path
            if ($null -eq $after) {
                $active = 'unknown (no ledger)'
            } else {
                $active = if ($after.active.Count) { $after.active -join ',' } else { 'none' }
                $leftPending = $after.pending.Count
            }
        } catch {
            $active = ('unreadable ({0})' -f $_.Exception.Message)
        }
        $stopLine = ("stopped - {0}: round exit {1}, active row {2}, {3} pending row(s) remaining, {4} of {5} min spent" -f $p.name, $code, $active, $leftPending, $spent, $Minutes)
        Write-Output $stopLine
        $ran += ("{0}: round stopped, exit {1}" -f $p.name, $code)
        $logLine = ("{0} {1}" -f $stamp, $stopLine)
    }

    $logDir = Join-Path $path 'logs'
    if (-not (Test-Path -LiteralPath $logDir)) { New-Item -ItemType Directory -Path $logDir -Force | Out-Null }
    [System.IO.File]::AppendAllText(
        (Join-Path $logDir 'rounds.log'),
        ("{0}`r`n" -f $logLine),
        (New-Object System.Text.UTF8Encoding($false)))
}

Write-Output ''
foreach ($s in $skipped) { Write-Output ("skipped - {0}" -f $s) }
foreach ($r in $refused) { Write-Output ("refused - {0}" -f $r) }
foreach ($r in $ran) { Write-Output ("ran - {0}" -f $r) }
$summaryLine = ("rounds: {0} ran, {1} skipped, {2} failed, {3} min per round, {4} row(s) per project" -f $ran.Count, $skipped.Count, $failed.Count, $Minutes, $Max)
if ($refused.Count) { $summaryLine += (", {0} refused" -f $refused.Count) }
Write-Output $summaryLine

# THE PAGE IS REGENERATED WHEN THE FLEET STOPS (2026-12-02). Its own docs listed "regenerate after every merge" as an
# open item, and the cost of that gap was measured: dashboard.html sat five days old and called a running loop idle. A
# fleet run is the moment every project has just changed, so it is the cheapest correct place to say so. A failure here
# is reported and does not change the run's exit code - the rounds are the work, the page is a view of them.
$dashboard = Join-Path $PSScriptRoot 'worker-dashboard.ps1'
if (-not $env:ROUNDS_SELFTEST_ROOT -and (Test-Path -LiteralPath $dashboard)) {
    try {
        $page = @(& powershell -NoProfile -ExecutionPolicy Bypass -File $dashboard 2>&1)
        Write-Output (($page | Where-Object { "$_".Trim() } | Select-Object -First 1))
    } catch {
        Write-Output ("dashboard: could not be regenerated - {0}" -f $_.Exception.Message)
    }
}

if ($failed.Count -or $refused.Count) { exit 1 }
exit 0
