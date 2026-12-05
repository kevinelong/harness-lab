# Proves that a round which stops before starting a session leaves every file its row declares exactly as it was.
#
#   powershell -NoProfile -File tools/run-plan-fixture/Test-FailedRoundKeepsFiles.ps1
#   powershell -NoProfile -File tools/run-plan-fixture/Test-FailedRoundKeepsFiles.ps1 -KeepFixture
#
# Measured 2026-12-04: two rounds on model-pack-safety were refused at "the working tree is not clean" and each left
# `D scripts/check-packs.ps1` in that repository's main tree - the checker every other row is judged by. The deleting
# step was never found in the logs, so this fixture makes the invariant executable instead of remembered: one round is
# run against a throwaway repository, the round fails at the pre-start cleanliness gate, and the file the fixture row
# declares is compared byte for byte and by `git status` before and after.
#
# The round is a REAL round of the same driver the fleet uses (devloop.json's `runner`), pointed at a throwaway
# repository with a bare origin. It is refused before any session: the main tree is deliberately left dirty, which is
# the exact message the measured failure carried ("stopped before starting: the working tree is not clean"). A fake
# omp records whether it was ever started, so "nothing ran" is a fact rather than a reading of the log. The row's gate
# is a script that exits 1 on purpose, so a driver that stopped refusing at the cleanliness gate would still produce a
# red gate instead of quietly starting a session.
#
# What it asserts:
#   a. the round's own log says it stopped before starting at the cleanliness gate;
#   b. the fake session never started - no marker, and no task tree under the work root;
#   c. scripts/check-packs.ps1 (the row's declared file) still exists with the same SHA256;
#   d. `git status --porcelain -- scripts/check-packs.ps1` is empty;
#   e. the main tree's whole status is exactly what it was before the round (the test's own dirty README, and nothing
#      the round added: its bookkeeping commits the ledger and the note, so they do not appear as dirt);
#   f. the assertion can fail: deleting the file and editing it are both detected by the same checker (the negative
#      control), which is what makes a green here mean something.
#
# -KeepFixture leaves the throwaway repository and its log in place and prints the path.
param(
    [string]$Runner = '',
    [switch]$KeepFixture
)

$ErrorActionPreference = 'Stop'

$here = $PSScriptRoot
$harnessRoot = (Resolve-Path -LiteralPath (Join-Path $here '..\..')).Path.TrimEnd('\')
if (-not $Runner) {
    $registry = Join-Path $harnessRoot 'devloop.json'
    if (-not (Test-Path -LiteralPath $registry)) { throw ("no devloop.json at {0}, so the runner the fleet uses cannot be named" -f $registry) }
    $spec = Get-Content -Raw -Encoding utf8 -LiteralPath $registry | ConvertFrom-Json
    $Runner = "$($spec.runner)"
}
if (-not $Runner -or -not (Test-Path -LiteralPath $Runner)) { throw ("the driver is missing at {0}" -f $Runner) }
$Runner = (Resolve-Path -LiteralPath $Runner).Path

$script:checks = 0
$script:failed = 0

function Check([string]$what, $actual, $expected) {
    $script:checks++
    if ("$actual" -eq "$expected") {
        Write-Output ("ok: {0} = {1}" -f $what, $actual)
    } else {
        $script:failed++
        Write-Output ("CHECK FAILED: {0}: expected '{1}', got '{2}'" -f $what, $expected, $actual)
    }
}

function Check-True([string]$what, [bool]$value, [string]$detail = '') {
    $script:checks++
    if ($value) {
        Write-Output ("ok: {0}" -f $what)
    } else {
        $script:failed++
        Write-Output ("CHECK FAILED: {0}{1}" -f $what, $(if ($detail) { " - $detail" } else { '' }))
    }
}

function Write-Text([string]$Path, [string]$Text) {
    $parent = Split-Path -Parent $Path
    if ($parent) { New-Item -ItemType Directory -Force -Path $parent | Out-Null }
    [System.IO.File]::WriteAllText($Path, $Text, (New-Object System.Text.UTF8Encoding($false)))
}

function GitIn([string]$Where, [string[]]$Arguments) {
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $output = & git -C $Where @Arguments 2>&1
        $code = $LASTEXITCODE
    } finally { $ErrorActionPreference = $previous }
    if ($code -ne 0) { throw ("git {0} failed in {1}: {2}" -f ($Arguments -join ' '), $Where, ($output -join "`n")) }
    return $output
}

function Get-StatusText([string]$Where) {
    $lines = @(& git -C $Where status --porcelain 2>&1 | ForEach-Object { "$_".TrimEnd() } | Where-Object { $_ })
    return ($lines -join "`n")
}

# The assertion under test, kept in one place so the negative control exercises the same code the round is judged by.
# It answers with the list of problems; an empty list is the invariant holding.
function Get-DeclaredFileProblems([string]$RepoRoot, [string[]]$Paths) {
    $problems = @()
    foreach ($rel in @($Paths)) {
        $full = Join-Path $RepoRoot $rel
        if (-not (Test-Path -LiteralPath $full -PathType Leaf)) {
            $problems += ("{0}: missing from the main tree" -f $rel)
            continue
        }
        $dirty = @(& git -C $RepoRoot status --porcelain -- $rel 2>&1 | ForEach-Object { "$_".Trim() } | Where-Object { $_ })
        if ($dirty.Count) { $problems += ("{0}: git reports it changed ({1})" -f $rel, ($dirty -join '; ')) }
    }
    return $problems
}

$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$base = Join-Path $env:TEMP ("harness-failed-round-$stamp")
$fixture = Join-Path $base 'repo'
$workRoot = Join-Path $base 'repo-work'
$origin = Join-Path $base 'origin.git'
$fakeOmp = Join-Path $base 'fake-omp.cmd'
$sessionMarker = Join-Path $base 'session-started.txt'
$roundOutput = Join-Path $base 'round.out.txt'
New-Item -ItemType Directory -Force -Path $fixture | Out-Null

# The row this fixture declares. Its `files` is the declaration the bug ate; the gate fails on purpose and is never
# reached on the path under test.
$rowId = 'a-fixture-row-declares-check-packs'
$declared = @('scripts/check-packs.ps1')
$checkPacksText = @'
# This file is the row's declared path. The round under test must leave it in the main tree, byte for byte.
Write-Output 'fixture check-packs: still here'
exit 0
'@
$gateText = @'
# The fixture's gate. It fails on purpose: this test is about a round that stops before starting, and a driver that
# stopped refusing at the cleanliness gate must still produce a red gate rather than a silent session.
Write-Output 'gate-fails: this gate always fails (fixture)'
exit 1
'@
$plan = [ordered]@{
    why   = 'fixture: one round that fails before starting must not delete what its row declares'
    rules = @()
    tasks = @(
        [ordered]@{
            id         = $rowId
            title      = 'A round that stops before starting leaves the declared file alone'
            acceptance = 'powershell -NoProfile -File scripts/gate-fails.ps1 must exit 1 (fixture)'
            note       = 'fixture row: scripts/check-packs.ps1 is the declared file the round must not touch'
            files      = @('scripts\check-packs.ps1')
            kind       = 'none'
            size       = 'small'
            budget     = 1
            origin     = 'fixture'
            status     = 'pending'
        }
    )
}

Write-Text (Join-Path $fixture 'scripts\check-packs.ps1') $checkPacksText
Write-Text (Join-Path $fixture 'scripts\gate-fails.ps1') $gateText
Write-Text (Join-Path $fixture 'docs\PLAN.json') ($plan | ConvertTo-Json -Depth 6)
Write-Text (Join-Path $fixture 'README.md') "# Failed-round fixture`n`nA throwaway repository used by tools/run-plan-fixture.`n"
Write-Text (Join-Path $fixture '.gitignore') "logs/`n"

# A session that starts at all proves the round did not stop; it leaves a marker outside the tree so the marker itself
# cannot be mistaken for work.
Write-Text $fakeOmp (@"
@echo off
echo started > "$sessionMarker"
exit /b 0
"@)

$null = GitIn $fixture @('init', '-q', '-b', 'master')
$null = GitIn $fixture @('config', 'user.name', 'failed-round fixture')
$null = GitIn $fixture @('config', 'user.email', 'fixture@example.invalid')
$null = GitIn $fixture @('add', '-A')
$null = GitIn $fixture @('commit', '-q', '-m', 'fixture: the row, its gate, and the file it declares')
$null = GitIn $base @('init', '-q', '--bare', $origin)
$null = GitIn $fixture @('remote', 'add', 'origin', $origin)
$null = GitIn $fixture @('push', '-q', '-u', 'origin', 'master')

# The pre-start gate: a dirty main tree. This is the refusal the measured round carried, and it costs no session.
$readme = Join-Path $fixture 'README.md'
Write-Text $readme ((Get-Content -Raw -LiteralPath $readme) + "`nA deliberate uncommitted change: the round must stop before starting.`n")

$declaredFull = Join-Path $fixture $declared[0]
$hashBefore = (Get-FileHash -LiteralPath $declaredFull -Algorithm SHA256).Hash
$statusBefore = Get-StatusText $fixture
$problemsBefore = Get-DeclaredFileProblems $fixture $declared

# One real round of the fleet's driver. -Max 1 so at most one row is claimed; the dirty tree refuses it after the claim
# and before any tree or session exists.
$testCommand = 'powershell -NoProfile -File scripts/gate-fails.ps1'
$roundLines = @(& powershell.exe -NoProfile -ExecutionPolicy Bypass -File $Runner -Repo $fixture -Main master -Max 1 -Minutes 1 `
        -Test $testCommand -Omp $fakeOmp -WorkRoot $workRoot -Worker fixture 2>&1 | ForEach-Object { "$_" })
$roundCode = $LASTEXITCODE
[System.IO.File]::WriteAllLines($roundOutput, $roundLines, (New-Object System.Text.UTF8Encoding($false)))

$planLogs = @(Get-ChildItem -LiteralPath (Join-Path $fixture 'logs') -Filter 'plan-*.log' -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime)
$planLog = if ($planLogs.Count) { $planLogs[$planLogs.Count - 1].FullName } else { '' }
$planText = if ($planLog) { Get-Content -Raw -LiteralPath $planLog } else { '' }

$hashAfter = if (Test-Path -LiteralPath $declaredFull) { (Get-FileHash -LiteralPath $declaredFull -Algorithm SHA256).Hash } else { '(missing)' }
$statusAfter = Get-StatusText $fixture
$problemsAfter = Get-DeclaredFileProblems $fixture $declared
$declaredStatusAfter = @(& git -C $fixture status --porcelain -- $declared[0] 2>&1 | ForEach-Object { "$_".Trim() } | Where-Object { $_ })

Write-Output ("fixture: {0}" -f $base)
Write-Output ("driver:  {0}" -f $Runner)
Write-Output ("row:     {0} declares {1}" -f $rowId, ($declared -join ', '))

# a. the round stopped at the pre-start gate. The line is on the driver's console; the plan log carries the claim it
# released, so both are readable evidence and either may hold it.
$roundText = ($roundLines -join "`n")
$stopLine = 'stopped before starting: the working tree is not clean'
Check-True 'the round says it stopped before starting at the cleanliness gate' (($planText -match $stopLine) -or ($roundText -match $stopLine)) ("log: " + $planLog)

# b. nothing started
Check-True 'no session was started' (-not (Test-Path -LiteralPath $sessionMarker))
Check-True 'no task tree was created' (-not (Test-Path -LiteralPath $workRoot) -or @(Get-ChildItem -LiteralPath $workRoot -Force -ErrorAction SilentlyContinue).Count -eq 0)

# c. the declared file survives, byte for byte
Check-True 'the declared file still exists in the main tree' (Test-Path -LiteralPath $declaredFull -PathType Leaf)
Check 'the declared file is byte-identical' $hashAfter $hashBefore

# d. git status is clean for it
Check 'git status is clean for the declared file' (($declaredStatusAfter -join '; ')) ''
Check-True 'the declared-file checker finds no problem after the round' (@($problemsAfter).Count -eq 0) (($problemsAfter -join '; '))

# e. nothing else moved either
Check 'the round left the main tree exactly as it found it' $statusAfter $statusBefore

# f. negative control: the same checker must catch a deletion and an edit
Remove-Item -LiteralPath $declaredFull -Force
$missing = @(Get-DeclaredFileProblems $fixture $declared)
Check-True 'the checker reports a deleted declared file' (@($missing).Count -gt 0) (($missing -join '; '))
$null = GitIn $fixture @('checkout', '--', $declared[0])
Write-Text $declaredFull ((Get-Content -Raw -LiteralPath $declaredFull) + "# edited by the negative control`n")
$edited = @(Get-DeclaredFileProblems $fixture $declared)
Check-True 'the checker reports an edited declared file' (@($edited).Count -gt 0) (($edited -join '; '))
$null = GitIn $fixture @('checkout', '--', $declared[0])
Check 'the fixture is restored after the negative control' ((Get-StatusText $fixture)) $statusBefore

Write-Output ''
Write-Output ("round: exit {0}; log {1}" -f $roundCode, $planLog)
Write-Output ("checks: {0}; failed: {1}" -f $script:checks, $script:failed)

if ($KeepFixture) {
    Write-Output ("kept: {0}" -f $base)
} else {
    # The driver may still be flushing a redirected stream; retry briefly rather than reporting a cleanup failure as
    # a test result.
    for ($i = 0; $i -lt 5; $i++) {
        try { Remove-Item -LiteralPath $base -Recurse -Force -ErrorAction Stop; break } catch { Start-Sleep -Milliseconds 200 }
    }
}

if ($script:failed -gt 0) { exit 1 }
exit 0
