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

  Before either sweep, a git working tree is fetched and fast-forwarded to its upstream when it is strictly behind and
  the move is a fast-forward; the line naming the fast-forward goes to logs/nightly.log and the summary. A tree that
  cannot be fast-forwarded (local commits diverging from upstream, a failed fetch, a detached HEAD) is skipped by name,
  in the summary and in its logs/nightly.log, instead of being swept stale. A project that is not a git repository, or
  whose branch has no upstream, is swept as before.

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

function Write-NightlyLine([string]$Where, [string]$Line) {
    $logDir = Join-Path $Where 'logs'
    if (-not (Test-Path -LiteralPath $logDir)) { New-Item -ItemType Directory -Path $logDir -Force | Out-Null }
    # AppendAllText with a BOM-less encoder: Add-Content writes a BOM on creation, and a BOM on the first line of a log
    # breaks the first grep anybody runs on it (measured).
    [System.IO.File]::AppendAllText((Join-Path $logDir 'nightly.log'), $Line + "`r`n", (New-Object System.Text.UTF8Encoding($false)))
}

function Invoke-GitRead([string]$Where, [string[]]$GitArgs) {
    # Full output, never Select-Object -First 1 on a native pipeline: stopping it early kills git and leaves
    # $LASTEXITCODE = -1 (measured in a temp fixture, 2026-12-24), so every read would look like a failure.
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $raw = (& git -C $Where @GitArgs 2>&1 | Out-String)
        $code = $LASTEXITCODE
    } finally { $ErrorActionPreference = $previous }
    return @{ code = $code; out = "$raw".Trim(); first = ("$raw".Trim() -split "`r?`n")[0] }
}

function Get-TrunkState([string]$Where) {
    # Reads only: names the working tree's branch and how it stands against its upstream after a fetch.
    # Kinds: nogit (nothing to compare), nousp (no upstream configured), detached, current, ahead, behind, skip.
    $r = Invoke-GitRead $Where @('rev-parse', '--is-inside-work-tree')
    if ($r.code -ne 0 -or $r.first.Trim() -ne 'true') { return @{ kind = 'nogit' } }
    $r = Invoke-GitRead $Where @('symbolic-ref', '--quiet', '--short', 'HEAD')
    if ($r.code -ne 0 -or -not $r.first.Trim()) { return @{ kind = 'detached' } }
    $branch = $r.first.Trim()
    $r = Invoke-GitRead $Where @('rev-parse', '--abbrev-ref', '--symbolic-full-name', '@{u}')
    if ($r.code -ne 0 -or -not $r.first.Trim()) { return @{ kind = 'nousp'; branch = $branch } }
    $upstream = $r.first.Trim()
    $r = Invoke-GitRead $Where @('config', "branch.$branch.remote")
    $remote = if ($r.code -eq 0 -and $r.first.Trim()) { $r.first.Trim() } else { 'origin' }
    $r = Invoke-GitRead $Where @('fetch', '--quiet', $remote)
    if ($r.code -ne 0) {
        return @{ kind = 'skip'; branch = $branch; upstream = $upstream; reason = ("git fetch $remote failed: " + ($r.out -replace '\s+', ' ')) }
    }
    $r = Invoke-GitRead $Where @('rev-parse', '--short', 'HEAD')
    $head = $r.first.Trim()
    $r2 = Invoke-GitRead $Where @('rev-parse', '--short', '@{u}')
    $want = $r2.first.Trim()
    if (-not $head -or -not $want) {
        return @{ kind = 'skip'; branch = $branch; upstream = $upstream; reason = 'could not resolve HEAD or upstream after fetch' }
    }
    if ($head -eq $want) { return @{ kind = 'current'; branch = $branch; upstream = $upstream; head = $head } }
    $r = Invoke-GitRead $Where @('merge-base', '--is-ancestor', '@{u}', 'HEAD')
    if ($r.code -eq 0) { return @{ kind = 'ahead'; branch = $branch; upstream = $upstream; head = $head; want = $want } }
    $r = Invoke-GitRead $Where @('merge-base', '--is-ancestor', 'HEAD', '@{u}')
    if ($r.code -ne 0) {
        $b = Invoke-GitRead $Where @('rev-list', '--count', 'HEAD..@{u}')
        return @{ kind = 'skip'; branch = $branch; upstream = $upstream; head = $head; want = $want;
                  reason = ("local commits of its own behind $upstream by $($b.first.Trim()) commit(s); cannot fast-forward") }
    }
    return @{ kind = 'behind'; branch = $branch; upstream = $upstream; head = $head; want = $want }
}

function Invoke-TrunkUpdate([string]$Where, [string]$Name, [string]$Stamp) {
    # Fast-forwards the tree to its upstream when it is strictly behind and the move is a fast-forward; returns
    # @{ skip = bool; summary = @() }. A tree it cannot fast-forward is skipped by name, never swept stale.
    $state = Get-TrunkState $Where
    switch ($state.kind) {
        'behind' {
            $ff = Invoke-GitRead $Where @('merge', '--ff-only', '--quiet', '@{u}')
            if ($ff.code -ne 0) {
                $why = ($ff.out -replace '\s+', ' ')
                $line = ("{0} {1}: skipped - cannot fast-forward {2} to {3}: {4}; sweep not run" -f $Stamp, $Name, $state.branch, $state.upstream, $why)
                Write-NightlyLine $Where $line
                return @{ skip = $true; summary = @($line) }
            }
            $now = Invoke-GitRead $Where @('rev-parse', '--short', 'HEAD')
            $line = ("{0} {1}: fast-forward {2} {3} -> {4} from {5}" -f $Stamp, $Name, $state.branch, $state.head, $now.first.Trim(), $state.upstream)
            Write-NightlyLine $Where $line
            return @{ skip = $false; summary = @($line) }
        }
        'skip' {
            $line = ("{0} {1}: skipped - cannot fast-forward {2}: {3}; sweep not run" -f $Stamp, $Name, $state.branch, $state.reason)
            Write-NightlyLine $Where $line
            return @{ skip = $true; summary = @($line) }
        }
        'detached' {
            $line = ("{0} {1}: skipped - detached HEAD, cannot fast-forward a trunk; sweep not run" -f $Stamp, $Name)
            Write-NightlyLine $Where $line
            return @{ skip = $true; summary = @($line) }
        }
        default { return @{ skip = $false; summary = @() } }
    }
}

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

    # The sweep measures the working tree as it finds it; a tree behind its upstream measures old code (iimage ran
    # 2026-12-24's sweep two commits behind origin/master). Fast-forward first, or skip a tree that cannot be.
    $trunk = Invoke-TrunkUpdate $path "$($p.name)" $stamp
    $summary += @($trunk.summary)
    if ($trunk.skip) { continue }

    foreach ($kind in @('sweep', 'sweepAppDriven')) {
        $command = "$($p.$kind)"
        if (-not $command.Trim()) { continue }
        $r = Run-One $path $command
        $label = if ($kind -eq 'sweep') { 'sweep' } else { 'app-driven' }
        $verdict = if ($r.code -eq 0) { 'pass' } else { 'FAIL' }
        if ($r.code -ne 0) { $failed += ("{0} {1}" -f $p.name, $label) }
        $line = ("{0} {1}: {2} {3} in {4}s exit {5}" -f $stamp, $p.name, $label, $verdict, $r.seconds, $r.code)
        Write-NightlyLine $path $line
        $summary += $line
        # a failing sweep keeps the tail of its own output beside the line
        if ($r.code -ne 0) {
            $tail = @(($r.out -split "`n") | Where-Object { "$_" -match 'FAIL|CHECK FAILED|error' } | Select-Object -First 5)
            [System.IO.File]::AppendAllText((Join-Path $path 'logs\nightly.log'), ("    " + (($tail -join "`r`n    ")) + "`r`n"), (New-Object System.Text.UTF8Encoding($false)))
        }
    }
}

$summary | ForEach-Object { Write-Output $_ }
if ($failed.Count) { Write-Output ("nightly: {0} failed - {1}" -f $failed.Count, ($failed -join ', ')); exit 1 }
Write-Output 'nightly: everything that ran passed'
exit 0
