# tools/check-engine-copies.ps1 names a second copy of the plan engine in a registered tree, ignores the registered
# runner's own directory, prints the live registry's copies, and deletes nothing.
#
# Measured 2026-12-13 16:45: iimage carries scripts/run-plan.ps1, scripts/plan-status.ps1 and scripts/plan-dispatch.ps1
# while devloop.json's runner is C:\Users\kevin\plan-loop\scripts\run-plan.ps1. This test builds throwaway fixture
# registries to prove the check names such a copy and exits 1, stays quiet and exits 0 when the project holds only the
# registered runner's directory, leaves the fixture files present, and prints the live registry's runner and copies.
#
# Usage:
#   powershell -NoProfile -File tools/test-engine-copies.ps1
#
# Exit 0 only when every assertion holds; each failure is printed as `engine-copies-test: FAIL ...`.

[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$root = Join-Path $env:TEMP ('engine-copies-test-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$checker = Join-Path $PSScriptRoot 'check-engine-copies.ps1'
$liveRegistry = Join-Path (Split-Path -Parent $PSScriptRoot) 'devloop.json'
$checks = 0
$failed = 0

function Assert-Check([string]$Name, [bool]$Condition, [string]$Detail) {
    if ($Condition) {
        $script:checks++
        Write-Host ('ok: {0}' -f $Name)
    } else {
        $script:failed++
        Write-Host ('engine-copies-test: FAIL {0} - {1}' -f $Name, $Detail)
    }
}

function Write-FixtureFile([string]$Path, [string]$Text) {
    $dir = Split-Path -Parent $Path
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
    [System.IO.File]::WriteAllText($Path, $Text, (New-Object System.Text.UTF8Encoding($false)))
}

function Write-Registry([string]$Path, [string]$Runner, [string]$ProjectName, [string]$ProjectPath) {
    $obj = [ordered]@{
        runner   = $Runner
        projects = @(@{ name = $ProjectName; path = $ProjectPath; test = 'echo ok'; branch = 'master' })
    }
    [System.IO.File]::WriteAllText($Path, (($obj | ConvertTo-Json -Depth 6) + "`n"), (New-Object System.Text.UTF8Encoding($false)))
}

function Invoke-Checker([string[]]$Arguments) {
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $out = @(& powershell -NoProfile -ExecutionPolicy Bypass -File $checker @Arguments 2>&1 | ForEach-Object { "$_" })
        $code = $LASTEXITCODE
    } finally { $ErrorActionPreference = $previous }
    return [pscustomobject]@{ code = $code; text = ((@($out) | ForEach-Object { "$_".Trim() }) -join "`n").Trim() }
}

function Has-Line([string]$Text, [string]$Expected) {
    return @("$Text" -split "`n" | Where-Object { $_.Trim() -ieq $Expected }).Count -gt 0
}

try {
    $engineNames = @('run-plan.ps1', 'plan-status.ps1', 'plan-dispatch.ps1')

    # Fixture 1: the registered runner lives elsewhere; the project tree carries copies in its own scripts directory.
    $f1 = Join-Path $root 'fixture-copy'
    $f1Runner = Join-Path $f1 'engine\scripts\run-plan.ps1'
    Write-FixtureFile $f1Runner '# registered runner'
    $f1Project = Join-Path $f1 'copied-project'
    $f1Copies = @()
    foreach ($n in $engineNames) {
        $copyFile = Join-Path $f1Project ('scripts\' + $n)
        Write-FixtureFile $copyFile '# second copy of the engine'
        $f1Copies += $copyFile
    }
    $f1Registry = Join-Path $f1 'registry.json'
    Write-Registry $f1Registry $f1Runner 'copied-project' $f1Project

    $r1 = Invoke-Checker @('-Registry', $f1Registry)
    Assert-Check 'a second engine copy exits 1' ($r1.code -eq 1) ('exit {0}, expected 1; output: {1}' -f $r1.code, $r1.text)
    Assert-Check 'the registered runner is printed' (Has-Line $r1.text ('runner: ' + $f1Runner)) ("missing runner line in: {0}" -f $r1.text)
    foreach ($copyFile in $f1Copies) {
        $expected = ('copy: copied-project {0}' -f $copyFile)
        Assert-Check ('the copy is named with project and file: {0}' -f (Split-Path -Leaf $copyFile)) (Has-Line $r1.text $expected) ("missing '{0}' in: {1}" -f $expected, $r1.text)
        Assert-Check ('the fixture file is still present after the check: {0}' -f (Split-Path -Leaf $copyFile)) (Test-Path -LiteralPath $copyFile) ("deleted: {0}" -f $copyFile)
    }
    Assert-Check 'the registered runner file is untouched' (Test-Path -LiteralPath $f1Runner) ("deleted: {0}" -f $f1Runner)

    # Fixture 2: the project holds only the registered runner's own directory (all three engine files beside the runner).
    $f2 = Join-Path $root 'fixture-own'
    $f2Project = Join-Path $f2 'owned-project'
    $f2Runner = Join-Path $f2Project 'scripts\run-plan.ps1'
    foreach ($n in $engineNames) {
        Write-FixtureFile (Join-Path $f2Project ('scripts\' + $n)) '# the registered engine'
    }
    $f2Registry = Join-Path $f2 'registry.json'
    Write-Registry $f2Registry $f2Runner 'owned-project' $f2Project

    $r2 = Invoke-Checker @('-Registry', $f2Registry)
    Assert-Check 'only the registered runner directory exits 0' ($r2.code -eq 0) ('exit {0}, expected 0; output: {1}' -f $r2.code, $r2.text)
    Assert-Check 'only the registered runner directory reports none' (Has-Line $r2.text 'none: no extra engine copy') ("missing none line in: {0}" -f $r2.text)
    Assert-Check 'only the registered runner directory reports no copy lines' (-not ($r2.text -match '(?m)^copy:')) ("unexpected copy line in: {0}" -f $r2.text)
    foreach ($n in $engineNames) {
        $ownFile = Join-Path $f2Project ('scripts\' + $n)
        Assert-Check ('the owned engine file is still present: {0}' -f $n) (Test-Path -LiteralPath $ownFile) ("deleted: {0}" -f $ownFile)
    }

    # Live registry: the registered runner and the copies it does not name are printed beside it.
    $live = Get-Content -Raw -Encoding utf8 -LiteralPath $liveRegistry | ConvertFrom-Json
    $liveRunner = "$($live.runner)".Trim()
    $liveResult = Invoke-Checker @()
    Assert-Check 'the live runner is printed' (Has-Line $liveResult.text ('runner: ' + $liveRunner)) ("missing runner line in: {0}" -f $liveResult.text)
    $iimage = @($live.projects | Where-Object { "$($_.name)" -eq 'iimage' })
    $liveExpected = 0
    if ($iimage.Count -gt 0) {
        $iimagePath = "$($iimage[0].path)".Trim()
        foreach ($n in $engineNames) {
            $liveFile = Join-Path $iimagePath ('scripts\' + $n)
            if (Test-Path -LiteralPath $liveFile) {
                $liveExpected++
                $expected = ('copy: iimage {0}' -f $liveFile)
                Assert-Check ('the live registry names the iimage copy: {0}' -f $n) (Has-Line $liveResult.text $expected) ("missing '{0}' in: {1}" -f $expected, $liveResult.text)
            }
        }
    }
    Assert-Check 'the live registry currently carries at least one iimage copy' ($liveExpected -gt 0) 'no iimage engine copy found on disk to name'
    Assert-Check 'the live check exits 1 while the copy exists' ($liveResult.code -eq 1) ('exit {0}, expected 1' -f $liveResult.code)
} catch {
    $failed++
    Write-Host ('engine-copies-test: FAIL {0}' -f $_.Exception.Message)
} finally {
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host ('checks: {0}; failed: {1}' -f $checks, $failed)
if ($failed -gt 0) { exit 1 }
exit 0
