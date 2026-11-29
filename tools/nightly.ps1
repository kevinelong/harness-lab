<#
.SYNOPSIS
  The nightly sweep: every drivable project, deterministic gates first, then the app-driven ones.

.DESCRIPTION
  The deterministic gates belong in the plan loop's sweep, where a red stops a change; the APP-DRIVEN ones start a process
  and read pixels, so they can fail for reasons that have nothing to do with the code (a stolen foreground window, a locked
  desktop). That is why they are not in the default sweep - and why they need a scheduled run of their own instead of being
  forgotten between deliberate ones.

  Reads devloop.json: per project, `sweep` (deterministic) and optionally `sweepAppDriven`, which runs after it because it
  needs a private desktop. One line per project per sweep in its own logs/nightly.log, and one summary line here. Exit 0 only
  if everything that ran passed; a project that is not drivable is named and skipped, not attempted.

.PARAMETER Registry
  devloop.json (default: the one beside tools/).

.PARAMETER Only
  Project names, comma separated.
#>
[CmdletBinding()]
param(
    [string]$Registry = '',
    [string[]]$Only = @()
)
$ErrorActionPreference = 'Stop'
if (-not $Registry) { $Registry = Join-Path (Split-Path -Parent $PSScriptRoot) 'devloop.json' }
$spec = Get-Content -Raw -Encoding utf8 -LiteralPath $Registry | ConvertFrom-Json
$projects = @($spec.projects)
if ($Only.Count) { $projects = @($projects | Where-Object { $Only -contains $_.name }) }

function Run-One([string]$Where, [string]$Command) {
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $sw = [System.Diagnostics.Stopwatch]::StartNew()
    try {
        Push-Location $Where
        try { $out = & cmd /c $Command 2>&1 | ForEach-Object { "$_" } | Out-String; $code = $LASTEXITCODE }
        finally { Pop-Location }
    } finally { $ErrorActionPreference = $previous; $sw.Stop() }
    return @{ code = $code; seconds = [math]::Round($sw.Elapsed.TotalSeconds, 1); out = $out }
}

$failed = @()
$summary = @()
$stamp = (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss')

foreach ($p in $projects) {
    $path = "$($p.path)"
    if (-not (Test-Path -LiteralPath $path)) { $summary += ("{0}: skipped - the directory does not exist" -f $p.name); continue }
    if (-not (Test-Path -LiteralPath (Join-Path $path 'docs\PLAN.json'))) { $summary += ("{0}: skipped - no ledger" -f $p.name); continue }

    foreach ($kind in @('sweep', 'sweepAppDriven')) {
        $command = "$($p.$kind)"
        if (-not $command.Trim()) { continue }
        $r = Run-One $path $command
        $label = if ($kind -eq 'sweep') { 'sweep' } else { 'app-driven' }
        $verdict = if ($r.code -eq 0) { 'pass' } else { 'FAIL' }
        if ($r.code -ne 0) { $failed += ("{0} {1}" -f $p.name, $label) }
        $line = ("{0} {1}: {2} {3} in {4}s exit {5}" -f $stamp, $p.name, $label, $verdict, $r.seconds, $r.code)
        $logDir = Join-Path $path 'logs'
        if (-not (Test-Path -LiteralPath $logDir)) { New-Item -ItemType Directory -Path $logDir -Force | Out-Null }
        # AppendAllText with a BOM-less encoder: Add-Content writes a BOM on creation, and a BOM on the first line of a log
        # breaks the first grep anybody runs on it (measured).
        [System.IO.File]::AppendAllText((Join-Path $logDir 'nightly.log'), $line + "`r`n", (New-Object System.Text.UTF8Encoding($false)))
        $summary += $line
        # a failing sweep keeps the tail of its own output beside the line
        if ($r.code -ne 0) {
            $tail = @(($r.out -split "`n") | Where-Object { "$_" -match 'FAIL|CHECK FAILED|error' } | Select-Object -First 5)
            [System.IO.File]::AppendAllText((Join-Path $logDir 'nightly.log'), ("    " + (($tail -join "`r`n    ")) + "`r`n"), (New-Object System.Text.UTF8Encoding($false)))
        }
    }
}

$summary | ForEach-Object { Write-Output $_ }
if ($failed.Count) { Write-Output ("nightly: {0} failed - {1}" -f $failed.Count, ($failed -join ', ')); exit 1 }
Write-Output 'nightly: everything that ran passed'
exit 0
