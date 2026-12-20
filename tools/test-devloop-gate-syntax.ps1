# Every project's devloop test/sweep command is pasted into a Windows PowerShell 5.1 wrapper by the driver
# (scripts/run-plan.ps1 Invoke-GateCommand), so a command that only parses under PowerShell 7 (for example `a && b`)
# never starts: the wrapper exits at parse time with no start marker and the round blocks `the command never
# started - no marker was written`.
#
# Measured 2026-12-20 11:51-11:53: 15ball-scoresheet's `node --test && cd server && go test ./...` produced two
# parse errors under powershell.exe 5.1 in both the task worktree and the master smoke (each 0.2 s, unfinished),
# while the same chain passed by hand in the kept worktree and in main. The entry now runs
# tools/gate-15ball.ps1; this gate keeps any devloop entry from reintroducing the shape.
#
# Usage:
#   powershell -NoProfile -File tools/test-devloop-gate-syntax.ps1
#
# Exit 0 only when every command parses under PowerShell 5.1 and the known-bad shape is rejected.
[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$checks = 0
$failed = 0

function Assert-Check([string]$Name, [bool]$Condition, [string]$Detail = '') {
    $script:checks++
    if ($Condition) {
        Write-Host ("  ok   {0}" -f $Name)
    } else {
        $script:failed++
        Write-Host ("  FAIL {0}{1}" -f $Name, $(if ($Detail) { " :: $Detail" } else { '' }))
    }
}

function Get-ParseErrors([string]$Text) {
    $e = $null
    [System.Management.Automation.Language.Parser]::ParseInput($Text, [ref]$null, [ref]$e) | Out-Null
    return @($e)
}

$devloopPath = Join-Path (Split-Path -Parent $PSScriptRoot) 'devloop.json'
$devloop = Get-Content -Raw -LiteralPath $devloopPath | ConvertFrom-Json

# Checks 1-2: the checker catches the known-bad shape and accepts a plain one.
Assert-Check 'known-bad && chain is rejected by the parser' ((Get-ParseErrors 'node --test && cd server && go test ./...').Count -gt 0)
Assert-Check 'plain command parses cleanly' ((Get-ParseErrors 'node --test').Count -eq 0)

# Check 3: no devloop test or sweep command fails to parse under PowerShell 5.1.
$bad = @()
$total = 0
foreach ($p in $devloop.projects) {
    foreach ($field in 'test', 'sweep') {
        $cmd = $p.$field
        if ([string]::IsNullOrWhiteSpace([string]$cmd)) { continue }
        $total++
        $errs = Get-ParseErrors ([string]$cmd)
        if ($errs.Count -gt 0) {
            $bad += ("{0}.{1}: {2} :: {3}" -f $p.name, $field, $cmd, $errs[0].Message)
        }
    }
}
Assert-Check ("all {0} devloop test/sweep command(s) parse under PowerShell 5.1" -f $total) ($bad.Count -eq 0) ($bad -join '; ')

# Check 4: the 15ball-scoresheet entry points at the wrapper, and the wrapper exists and parses.
$ball = @($devloop.projects | Where-Object { $_.name -eq '15ball-scoresheet' })[0]
$wrapper = Join-Path $PSScriptRoot 'gate-15ball.ps1'
Assert-Check '15ball-scoresheet test and sweep call tools/gate-15ball.ps1' (
    $ball -and ("$($ball.test)" -match 'gate-15ball\.ps1') -and ("$($ball.sweep)" -match 'gate-15ball\.ps1'))
Assert-Check 'tools/gate-15ball.ps1 exists and parses cleanly' (
    (Test-Path -LiteralPath $wrapper) -and ((Get-ParseErrors (Get-Content -Raw -LiteralPath $wrapper)).Count -eq 0))

Write-Host ('checks: {0}; failed: {1}' -f $checks, $failed)
if ($failed -gt 0) { exit 1 }
Write-Host 'test-devloop-gate-syntax: PASS - every devloop gate command parses under PowerShell 5.1'
exit 0
