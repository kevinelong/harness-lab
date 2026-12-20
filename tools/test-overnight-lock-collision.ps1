# A fleet-round launch that never ran because another runner held the lock is a gated skip, not a round.
#
# Measured 2026-12-20 10:14:45 (logs/overnight-20261220.log): the scheduled tick's fleet-round held
# logs/fleet-round.lock (rotation musictag-lab, logs/fleet-round.log 10:14:13) while overnight.ps1 launched
# fleet-round.ps1 for harness-manager-android. The launcher printed
#   fleet-round: another runner holds fleet-round.lock (pid ...) - this launch does nothing
# and exited 0 in 2 s, so overnight counted it as `round: harness-manager-android exit 0 in 2 s, pending 1 -> 1`
# and `short round: ... a refusal, not a stall` - a round that never happened, under a project that never ran, plus a
# 60 s sleep on a tick that skipped nothing of its own.
#
# fixture: a throwaway registry naming one project, a stand-in plan-status.ps1 that prints `pending 1`, and a
# stand-in fleet-round.ps1 that prints the lock-collision line and exits 0. tools/overnight.ps1 is run in-process
# with Get-Date advanced 70 s per call and Start-Sleep stubbed out. Five checks:
#   1. -Once: no `round: fixture` line and no `short round: fixture` line
#   2. -Once: a `gated: fixture - ... another runner holds` line names the collision
#   3. -Once: the end line reads `end: 0 round(s) ran, 1 gated skip(s)`
#   4. no -Once (until 00:20, clock 23:50): at least 3 gated lines and no round line
#   5. no -Once: no `stalled: fixture` line, the project is not dropped, and the loop stops at the deadline
#
# Usage:
#   powershell -NoProfile -File tools/test-overnight-lock-collision.ps1
#
# Exit 0 only when every assertion holds; each failure is printed as `overnight-lock-test: FAIL ...`.

[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$root = Join-Path $env:TEMP ('overnight-lock-test-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$overnight = Join-Path $PSScriptRoot 'overnight.ps1'
$checks = 0
$failed = 0

function Assert-Check([string]$Name, [bool]$Condition, [string]$Detail) {
    $script:checks++
    if ($Condition) {
        Write-Host ("overnight-lock-test: ok {0}" -f $Name)
    } else {
        $script:failed++
        Write-Host ("overnight-lock-test: FAIL - {0} ({1})" -f $Name, $Detail)
    }
}

function Write-Utf8([string]$Path, [string]$Text) {
    $dir = Split-Path -Parent $Path
    if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
    [System.IO.File]::WriteAllText($Path, $Text, (New-Object System.Text.UTF8Encoding($false)))
}

function New-Scenario([string]$Name) {
    $dir = Join-Path $root $Name
    $repo = Join-Path $dir 'repo'
    New-Item -ItemType Directory -Force -Path $dir, $repo | Out-Null
    Write-Utf8 (Join-Path $dir 'devloop.json') (@{ projects = @(@{ name = 'fixture'; path = $repo }) } | ConvertTo-Json -Depth 5)

    $planStatus = Join-Path $dir 'plan-status.ps1'
    Write-Utf8 $planStatus @'
param([string]$Repo)
Write-Output 'pending 1 | running 0 | done 0 | blocked 0 of 1'
Write-Output 'next: row-x (size small, files tools/x.ps1; 0 passed over)'
'@

    $fleet = Join-Path $dir 'fleet-round-standin.ps1'
    Write-Utf8 $fleet @'
param([string[]]$Only = @(), [int]$Max = 0, [int]$MaxPending = 0, [int]$Minutes = -1)
Write-Output 'fleet-round: another runner holds fleet-round.lock (pid 4242) - this launch does nothing'
exit 0
'@
    return [pscustomobject]@{ here = $dir; fleet = $fleet; planStatus = $planStatus }
}

function Invoke-Overnight {
    param(
        [pscustomobject]$Scenario,
        [string]$Until,
        [switch]$Once,
        [datetime]$ClockStart = [datetime]'2026-12-20 23:50:00'
    )
    $global:OvernightLockClock = $ClockStart
    $global:OvernightLockClockStep = 70
    function Get-Date {
        param([string]$Format)
        $t = $global:OvernightLockClock
        $global:OvernightLockClock = $t.AddSeconds($global:OvernightLockClockStep)
        if ($Format) { return $t.ToString($Format) }
        return $t
    }
    function Start-Sleep { param([int]$Seconds = 0) }
    function Get-CimInstance { throw 'stubbed by test-overnight-lock-collision' }

    $callArgs = @{ Until = $Until; Here = $Scenario.here; FleetRound = $Scenario.fleet; PlanStatus = $Scenario.planStatus; Only = @('fixture') }
    if ($Once) { $callArgs['Once'] = $true }
    $out = @(& $overnight @callArgs 2>&1)
    $text = ((($out | ForEach-Object { "$_" }) -join "`n") -replace "`r", '')
    return [pscustomobject]@{
        text  = $text
        rounds = ([regex]::Matches($text, '(?m)^round: fixture ')).Count
        gated = ([regex]::Matches($text, '(?m)^gated: fixture ')).Count
    }
}

try {
    if (-not (Test-Path -LiteralPath $overnight)) { throw ("overnight.ps1 is missing at {0}" -f $overnight) }

    # 1-3. -Once with a lock-collision launcher: gated, not a round.
    $a = New-Scenario 'lock-once'
    $r1 = Invoke-Overnight -Scenario $a -Until '23:59' -Once
    Assert-Check 'lock collision -Once prints no round line' ((-not ($r1.text -match '(?m)^round: fixture ')) -and (-not ($r1.text -match '(?m)^short round: fixture '))) $r1.text
    Assert-Check 'lock collision -Once prints a gated line naming the collision' ($r1.text -match '(?m)^gated: fixture - .*another runner holds') $r1.text
    Assert-Check 'lock collision -Once counts 0 rounds and 1 gated skip' ($r1.text -match 'end: 0 round\(s\) ran, 1 gated skip\(s\)') $r1.text

    # 4-5. A loop that keeps colliding: gated every time, never stalled or dropped, stops at the deadline.
    $b = New-Scenario 'lock-loop'
    $r2 = Invoke-Overnight -Scenario $b -Until '00:20'
    Assert-Check 'lock collision loop gates at least 3 passes and runs no round' (($r2.gated -ge 3) -and ($r2.rounds -eq 0)) ("gated {0}, rounds {1}: {2}" -f $r2.gated, $r2.rounds, $r2.text)
    Assert-Check 'lock collision loop never stalls or drops the project and stops at the deadline' ((-not ($r2.text -match '(?m)^stalled: fixture ')) -and (-not ($r2.text -match 'stop: no project in scope has a pending row')) -and ($r2.text -match 'stop: the deadline arrived')) $r2.text
} catch {
    $failed++
    Write-Host ("overnight-lock-test: FAIL - threw: {0}" -f $_.Exception.Message)
    Write-Host $_.ScriptStackTrace
} finally {
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host ('checks: {0}; failed: {1}' -f $checks, $failed)
if ($failed -gt 0) { exit 1 }
Write-Host 'test-overnight-lock-collision: PASS - a fleet-round launch that loses the lock is a gated skip, not a round, a stall, or a dropped project'
exit 0
