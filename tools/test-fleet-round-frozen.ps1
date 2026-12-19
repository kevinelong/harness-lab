# The fleet rotation does not spend a tick on a project under devloop.json's noRounds prefix.
#
# Measured 2026-12-19 06:59: diagram-bench (C:\Users\kevin\ai_bench\image-models-20261020) is registered under the
# noRounds prefix C:\Users\kevin\ai_bench and has a pending row. tools/fleet-round.ps1's rotation picked it, wrote it
# to fleet-round-state.json, launched rounds.ps1, and rounds.ps1 skipped it as "frozen evidence tree - read-only by
# rule": the tick was spent and the next claimable row waited a full rotation. The goals doc already says the fleet
# rotation skips a path under noRounds, so the skip belongs in fleet-round's selection, not one layer down.
#
# fixture: two temporary registries, a stand-in plan-status.ps1 reporting one pending row per project, and a
# stand-in gh.cmd reporting no open pull requests. tools/fleet-round.ps1 -DecisionOnly is run against them:
#   1. devloop.json with noRounds=[<root>\ai_bench] and projects frozen (first, under it) then live
#        -> exit 0, skip=false, a line `skip project frozen: ...frozen...`, and `rotation: live (after nothing)`
#   2. the same with only the frozen project registered
#        -> exit 0, skip=true, and no `rotation:` line (nothing is picked)
#   3. tools/test-fleet-round.ps1 still exits 0
#
# Usage:
#   powershell -NoProfile -File tools/test-fleet-round-frozen.ps1
#
# Exit 0 only when every assertion holds; each failure is printed as `fleet-round-frozen-test: FAIL ...`.

[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$root = Join-Path $env:TEMP ('fleet-round-frozen-test-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$fleetRound = Join-Path $PSScriptRoot 'fleet-round.ps1'
$checks = 0
$failed = 0

function Assert-Check([string]$Name, [bool]$Condition, [string]$Detail) {
    $script:checks++
    if ($Condition) {
        Write-Host ("fleet-round-frozen-test: ok {0}" -f $Name)
    } else {
        $script:failed++
        Write-Host ("fleet-round-frozen-test: FAIL - {0} ({1})" -f $Name, $Detail)
    }
}

function Write-Utf8([string]$Path, [string]$Text) {
    $dir = Split-Path -Parent $Path
    if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
    [System.IO.File]::WriteAllText($Path, $Text, (New-Object System.Text.UTF8Encoding($false)))
}

function Has-Line([string]$Text, [string]$Expected) {
    return @($Text -split "`n" | Where-Object { $_.Trim() -ceq $Expected }).Count -gt 0
}

function Invoke-Decision([string]$Here) {
    $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $fleetRound -DecisionOnly -Here $Here -PlanStatus $planStatus -Gh $ghPath 2>&1
    $code = $LASTEXITCODE
    return [pscustomobject]@{
        code = $code
        text = (((@($out) | ForEach-Object { "$_" }) -join "`n") -replace "`r", '').Trim()
    }
}

try {
    if (-not (Test-Path -LiteralPath $fleetRound)) { throw ("fleet-round.ps1 is missing at {0}" -f $fleetRound) }

    $here = Join-Path $root 'here'
    $frozenRoot = Join-Path $root 'ai_bench'
    $frozenRepo = Join-Path $frozenRoot 'frozen-repo'
    $liveRepo = Join-Path $root 'live-repo'
    $bin = Join-Path $root 'bin'
    New-Item -ItemType Directory -Force -Path $here, $frozenRepo, $liveRepo, $bin | Out-Null

    & git -C $frozenRepo init -q 2>$null | Out-Null
    & git -C $frozenRepo remote add origin 'https://github.com/kevinelong/fleet-frozen-repo-fixture.git' 2>$null | Out-Null
    & git -C $liveRepo init -q 2>$null | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'git init failed in the fixture repository' }
    & git -C $liveRepo remote add origin 'https://github.com/kevinelong/fleet-frozen-fixture.git' 2>$null | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'git remote add failed in the fixture repository' }

    $planStatus = Join-Path $root 'plan-status.ps1'
    Write-Utf8 $planStatus @'
param([string]$Repo)
$leaf = Split-Path -Leaf $Repo
Write-Output 'pending 1 | running 0 | done 0 | blocked 0 of 1'
Write-Output ("next: {0}-row (size small, files tools/x.ps1; 0 passed over)" -f $leaf)
'@

    $ghPath = Join-Path $bin 'gh.cmd'
    Write-Utf8 $ghPath @'
@echo off
echo []
exit /b 0
'@

    # 1. Frozen project first in the registry, claimable project second: the rotation picks the live one.
    Write-Utf8 (Join-Path $here 'devloop.json') (@{
        noRounds = @($frozenRoot)
        projects = @(@{ name = 'frozen'; path = $frozenRepo }, @{ name = 'live'; path = $liveRepo })
    } | ConvertTo-Json -Depth 5)
    $r = Invoke-Decision $here
    Assert-Check 'rotation skips the frozen project and picks the live one' ($r.code -eq 0 -and (Has-Line $r.text 'skip=false') -and -not (Has-Line $r.text 'skip=true') -and ($r.text -match '(?m)^rotation: live \(after nothing\)$')) ("exit {0}: {1}" -f $r.code, $r.text)
    Assert-Check 'decision names the frozen project as skipped' ($r.text -match '(?im)^skip project frozen:.*frozen') $r.text

    # 2. Only a frozen pending project: nothing is picked.
    $onlyHere = Join-Path $root 'only-frozen'
    New-Item -ItemType Directory -Force -Path $onlyHere | Out-Null
    Write-Utf8 (Join-Path $onlyHere 'devloop.json') (@{
        noRounds = @($frozenRoot)
        projects = @(@{ name = 'frozen'; path = $frozenRepo })
    } | ConvertTo-Json -Depth 5)
    $r2 = Invoke-Decision $onlyHere
    Assert-Check 'a registry whose only pending project is frozen takes no row' ($r2.code -eq 0 -and (Has-Line $r2.text 'skip=true') -and ($r2.text -notmatch '(?m)^rotation:')) ("exit {0}: {1}" -f $r2.code, $r2.text)

    # 2b. overnight.ps1 (restarted every 15 min by omp-loop-claim) ranks projects by pending count and must skip a
    #     project under noRounds too, even when that frozen project holds the largest queue.
    $overnight = Join-Path $PSScriptRoot 'overnight.ps1'
    $hereOv = Join-Path $root 'overnight-here'
    New-Item -ItemType Directory -Force -Path $hereOv | Out-Null
    Write-Utf8 (Join-Path $hereOv 'devloop.json') (@{
        noRounds = @($frozenRoot)
        projects = @(@{ name = 'frozen'; path = $frozenRepo }, @{ name = 'live'; path = $liveRepo })
    } | ConvertTo-Json -Depth 5)
    $planStatusOv = Join-Path $root 'plan-status-overnight.ps1'
    Write-Utf8 $planStatusOv @'
param([string]$Repo)
$leaf = Split-Path -Leaf $Repo
if ($leaf -eq 'frozen-repo') { Write-Output 'pending 2 | running 0 | done 0 | blocked 0 of 2' }
else { Write-Output 'pending 1 | running 0 | done 0 | blocked 0 of 1' }
Write-Output 'next: x-row'
'@
    $called = Join-Path $root 'overnight-called.txt'
    $fleetStub = Join-Path $root 'fleet-stub.ps1'
    Write-Utf8 $fleetStub @"
param([string[]]`$Only, [int]`$Max, [int]`$MaxPending, [int]`$Minutes)
Add-Content -LiteralPath '$called' -Value (`$Only -join ',')
Write-Output 'rounds: 0 ran, 0 skipped'
exit 0
"@
    # A live overnight loop on the machine makes tools/overnight.ps1's singleton guard refuse a second launch, so the
    # script is run in-process with the host-process probe stubbed to report no live loop: this checks the frozen
    # project selection, not the guard (same shape as check 7 in tools/test-fleet-round.ps1).
    function Get-CimInstance { throw 'stubbed by test-fleet-round-frozen' }
    try {
        $outOv = & $overnight -Here $hereOv -FleetRound $fleetStub -PlanStatus $planStatusOv -Until '23:59' -Once 2>&1
        $ovCode = 0
    } catch {
        $outOv = @($_.Exception.Message)
        $ovCode = 1
    } finally {
        Remove-Item -LiteralPath Function:\Get-CimInstance -ErrorAction SilentlyContinue
    }
    $ovText = (((@($outOv) | ForEach-Object { "$_" }) -join "`n") -replace "`r", '')
    $calledText = if (Test-Path -LiteralPath $called) { (Get-Content -Raw -LiteralPath $called) -replace "`r", '' } else { '' }
    Assert-Check 'overnight skips the frozen project even when it has the longest queue' ($ovCode -eq 0 -and ($calledText.Trim() -eq 'live')) ("exit {0}: called=[{1}]: {2}" -f $ovCode, $calledText.Trim(), $ovText)

    # 3. The existing fleet-round test still passes.
    $existing = Join-Path $PSScriptRoot 'test-fleet-round.ps1'
    $outExisting = & powershell -NoProfile -ExecutionPolicy Bypass -File $existing 2>&1
    $existingCode = $LASTEXITCODE
    Assert-Check 'existing tools/test-fleet-round.ps1 still exits 0' ($existingCode -eq 0) ("exit {0}: {1}" -f $existingCode, ((@($outExisting) | ForEach-Object { "$_" }) -join "`n"))
} catch {
    $failed++
    Write-Host ("fleet-round-frozen-test: FAIL - unexpected error ({0})" -f $_.Exception.Message)
} finally {
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host ("fleet-round-frozen-test: {0} check(s), {1} failed" -f $checks, $failed)
if ($failed -gt 0) { exit 1 }
exit 0
