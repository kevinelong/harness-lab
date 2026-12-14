# A round that landed a row is not counted as a stall.
#
# Measured 2026-12-14 02:14: harness-lab landed the-a-pack-declares-the-engine-it-needs (done=1) while its pending
# count stayed at 34 -> 34 because the worker filed a row as it landed one. The stall rule in tools/overnight.ps1
# read only the pending count, so that round counted as a stall; a second progress-less round then dropped the
# project with 34 rows still pending.
#
# fixture: a throwaway registry (devloop.json) naming one project, a stand-in plan-status.ps1 that prints `pending 34`,
# and a stand-in fleet-round.ps1 whose output carries a driver summary line (`summary: ... done=N review=M ...`).
# tools/overnight.ps1 is run in-process with Get-Date advanced 70 s per call (so a round lasts 70 s, past the 60 s
# short-round refusal guard) and Start-Sleep stubbed out; the singleton guard's Get-CimInstance is stubbed to report
# no sibling. Four checks:
#   1. summary done=1 and pending 34 -> 34, -Once:
#        -> no `stalled:` line, the project runs and the round is noted
#   2. the same done=1 stand-in without -Once (until 00:20, clock 23:50):
#        -> at least 3 rounds run, no `stalled:` line, the project stays in scope until the deadline
#   3. summary done=0 and pending 34 -> 34, without -Once:
#        -> a second pass prints `stalled: fixture twice with no row closed or claimed away` exactly once,
#           two rounds ran, and the project is dropped (`stop: no project in scope has a pending row`)
#   4. summary `done=0 review=1` (a row landed as a pull request, so it left pending), without -Once:
#        -> at least 3 rounds run, no `stalled:` line, the project is not dropped
#
# Usage:
#   powershell -NoProfile -File tools/test-overnight-stall.ps1
#
# Exit 0 only when every assertion holds; each failure is printed as `overnight-stall-test: FAIL ...`.

[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$root = Join-Path $env:TEMP ('overnight-stall-test-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$overnight = Join-Path $PSScriptRoot 'overnight.ps1'
$checks = 0
$failed = 0

function Assert-Check([string]$Name, [bool]$Condition, [string]$Detail) {
    $script:checks++
    if ($Condition) {
        Write-Host ("overnight-stall-test: ok {0}" -f $Name)
    } else {
        $script:failed++
        Write-Host ("overnight-stall-test: FAIL - {0} ({1})" -f $Name, $Detail)
    }
}

function Write-Utf8([string]$Path, [string]$Text) {
    $dir = Split-Path -Parent $Path
    if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
    [System.IO.File]::WriteAllText($Path, $Text, (New-Object System.Text.UTF8Encoding($false)))
}

function New-Scenario([string]$Name, [string]$Summary) {
    $dir = Join-Path $root $Name
    $repo = Join-Path $dir 'repo'
    New-Item -ItemType Directory -Force -Path $dir, $repo | Out-Null
    Write-Utf8 (Join-Path $dir 'devloop.json') (@{ projects = @(@{ name = 'fixture'; path = $repo }) } | ConvertTo-Json -Depth 5)

    $planStatus = Join-Path $dir 'plan-status.ps1'
    Write-Utf8 $planStatus @'
param([string]$Repo)
Write-Output 'pending 34 | running 0 | done 0 | blocked 0 of 34'
Write-Output 'next: row-x (size small, files tools/x.ps1; 0 passed over)'
'@

    $fleet = Join-Path $dir 'fleet-round-standin.ps1'
    Write-Utf8 $fleet @"
param([string[]]`$Only = @(), [int]`$Max = 0, [int]`$MaxPending = 0, [int]`$Minutes = -1)
Write-Output '  summary: rounds=1 $Summary blocked=0 refused=0 minutes=5.0 runner=abc thinking=high'
exit 0
"@
    return [pscustomobject]@{ here = $dir; fleet = $fleet; planStatus = $planStatus }
}

function Invoke-Overnight {
    param(
        [pscustomobject]$Scenario,
        [string]$Until,
        [switch]$Once,
        [datetime]$ClockStart = [datetime]'2026-12-14 23:50:00'
    )
    $global:OvernightTestClock = $ClockStart
    $global:OvernightTestClockStep = 70
    function Get-Date {
        param([string]$Format)
        $t = $global:OvernightTestClock
        $global:OvernightTestClock = $t.AddSeconds($global:OvernightTestClockStep)
        if ($Format) { return $t.ToString($Format) }
        return $t
    }
    function Start-Sleep { param([int]$Seconds = 0) }
    function Get-CimInstance { throw 'stubbed by test-overnight-stall' }

    $callArgs = @{ Until = $Until; Here = $Scenario.here; FleetRound = $Scenario.fleet; PlanStatus = $Scenario.planStatus; Only = @('fixture') }
    if ($Once) { $callArgs['Once'] = $true }
    $out = @(& $overnight @callArgs 2>&1)
    $text = ((($out | ForEach-Object { "$_" }) -join "`n") -replace "`r", '')
    return [pscustomobject]@{ text = $text; rounds = ([regex]::Matches($text, '(?m)^round: fixture ')).Count }
}

try {
    if (-not (Test-Path -LiteralPath $overnight)) { throw ("overnight.ps1 is missing at {0}" -f $overnight) }

    # 1. done=1 with pending unchanged, -Once: not a stall, the round runs.
    $a = New-Scenario 'done1-once' 'done=1 review=0'
    $r1 = Invoke-Overnight -Scenario $a -Until '23:59' -Once
    Assert-Check 'done=1 -Once runs the round' ($r1.rounds -ge 1) ("rounds {0}: {1}" -f $r1.rounds, $r1.text)
    Assert-Check 'done=1 -Once prints no stalled line' (-not ($r1.text -match '(?m)^stalled: ')) $r1.text
    Assert-Check 'done=1 -Once keeps the project in scope' ($r1.text -match 'end: 1 round\(s\) ran') $r1.text

    # 2. done=1 with pending unchanged, several passes: stays in scope until the deadline.
    $b = New-Scenario 'done1-loop' 'done=1 review=0'
    $r2 = Invoke-Overnight -Scenario $b -Until '00:20'
    Assert-Check 'done=1 loop runs at least 3 rounds' ($r2.rounds -ge 3) ("rounds {0}: {1}" -f $r2.rounds, $r2.text)
    Assert-Check 'done=1 loop prints no stalled line' (-not ($r2.text -match '(?m)^stalled: ')) $r2.text
    Assert-Check 'done=1 loop keeps the project in scope (deadline, not empty scope)' (($r2.text -match 'stop: the deadline arrived') -and -not ($r2.text -match 'stop: no project in scope has a pending row')) $r2.text

    # 3. done=0 with pending unchanged: second pass stalls once and drops the project.
    $c = New-Scenario 'done0-loop' 'done=0 review=0'
    $r3 = Invoke-Overnight -Scenario $c -Until '00:20'
    $stallMatches = [regex]::Matches($r3.text, '(?m)^stalled: fixture twice with no row closed or claimed away')
    Assert-Check 'done=0 prints the stalled line exactly once' ($stallMatches.Count -eq 1) ("count {0}: {1}" -f $stallMatches.Count, $r3.text)
    Assert-Check 'done=0 stops after two rounds' ($r3.rounds -eq 2) ("rounds {0}: {1}" -f $r3.rounds, $r3.text)
    Assert-Check 'done=0 drops the project from scope' ($r3.text -match 'stop: no project in scope has a pending row') $r3.text

    # 4. done=0 review=1 (row landed as a pull request, still pending): not a stall.
    $d = New-Scenario 'review1-loop' 'done=0 review=1'
    $r4 = Invoke-Overnight -Scenario $d -Until '00:20'
    Assert-Check 'review=1 loop runs at least 3 rounds' ($r4.rounds -ge 3) ("rounds {0}: {1}" -f $r4.rounds, $r4.text)
    Assert-Check 'review=1 prints no stalled line' (-not ($r4.text -match '(?m)^stalled: ')) $r4.text
    Assert-Check 'review=1 keeps the project in scope' (-not ($r4.text -match 'stop: no project in scope has a pending row')) $r4.text
} catch {
    $failed++
    Write-Host ("overnight-stall-test: FAIL - threw: {0}" -f $_.Exception.Message)
    Write-Host $_.ScriptStackTrace
} finally {
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host ('checks: {0}; failed: {1}' -f $checks, $failed)
if ($failed -gt 0) { exit 1 }
Write-Host 'test-overnight-stall: PASS - a round whose driver summary reports done=1 or review=1 is not a stall; done=0 with an unchanged pending count stalls once on the second pass and drops the project'
exit 0
