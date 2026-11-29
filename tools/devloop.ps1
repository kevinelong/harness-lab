<#
.SYNOPSIS
  Is this project drivable by the plan loop? Read-only, one table.

.DESCRIPTION
  tools/run-plan.ps1 asks "is this ROW ready" (preflight); this asks the question before it: "is this REPOSITORY drivable
  at all". The difference is measured: iimage-master-0950 holds 14 pending rows and is not a git repository, so no round
  there could ever claim, test, push or land - and nothing said so until this file existed.

  Checks per project: a directory that is a git work tree; a ledger that parses; how many rows are pending; the test
  command it would be judged by; where its version lives; an origin to push to; whether a dependency store is tracked
  (which a .gitignore rule exists to prevent); how many gates guard it.

.PARAMETER Registry
  The JSON registry (default: ../devloop.json next to this tools/ directory).

.PARAMETER RunTests
  Execute each project's test command. Off by default: this is a report, and running three suites is not a read.

.PARAMETER Only
  Names to check, comma separated. Omit for every project in the registry.
#>
[CmdletBinding()]
param(
    [string]$Registry = '',
    # -Status: what is where, right now, joined from what the loop already writes. It reads state and never claims work, so it
    # is safe to run while rounds are in flight - and it is a VIEW: the ledger stays the only queue.
    [switch]$Status,
    [switch]$RunTests,
    [string[]]$Only = @()
)

$ErrorActionPreference = 'Stop'
if (-not $Registry) { $Registry = Join-Path (Split-Path -Parent $PSScriptRoot) 'devloop.json' }
if (-not (Test-Path -LiteralPath $Registry)) { Write-Output ("devloop: no registry at {0}" -f $Registry); exit 2 }
$spec = Get-Content -Raw -Encoding utf8 -LiteralPath $Registry | ConvertFrom-Json
$projects = @($spec.projects)
if ($Only.Count) { $projects = @($projects | Where-Object { $Only -contains $_.name }) }

function GitQuiet([string]$Where, [string[]]$GitArgs) {
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try { return @(& git -C $Where @GitArgs 2>$null) } finally { $ErrorActionPreference = $previous }
}

$rows = @()
foreach ($p in $projects) {
    $problems = @()
    $path = "$($p.path)"
    if (-not (Test-Path -LiteralPath $path)) {
        $rows += [pscustomobject]@{ project = $p.name; drivable = 'NO'; pending = '-'; version = '-'; origin = '-'; gates = '-'; budget = "$($p.budget)"; note = 'the directory does not exist' }
        continue
    }
    $isRepo = ((GitQuiet $path @('rev-parse', '--is-inside-work-tree')) -join '').Trim() -eq 'true'
    if (-not $isRepo) { $problems += 'not a git work tree' }

    $pending = '-'
    $ledger = Join-Path $path 'docs\PLAN.json'
    if (-not (Test-Path -LiteralPath $ledger)) {
        $problems += 'no docs/PLAN.json'
    } else {
        try {
            $d = Get-Content -Raw -Encoding utf8 -LiteralPath $ledger | ConvertFrom-Json
            $tasks = @($d.tasks)
            $pending = @($tasks | Where-Object { $_.status -eq 'pending' }).Count
        } catch { $problems += 'the ledger does not parse' }
    }

    $version = 'none'
    if (Test-Path -LiteralPath (Join-Path $path 'Cargo.toml')) {
        $version = 'cargo'
        if (-not (Select-String -LiteralPath (Join-Path $path 'Cargo.toml') -Pattern '(?m)^version\s*=' -Quiet)) { $problems += 'Cargo.toml states no version' }
    } elseif (Test-Path -LiteralPath (Join-Path $path 'version.py')) {
        $version = 'version.py'
        if (-not (Select-String -LiteralPath (Join-Path $path 'version.py') -Pattern 'VERSION\s*=\s*[''"][0-9]+\.[0-9]+\.[0-9]+[''"]' -Quiet)) { $problems += 'version.py states no VERSION line' }
    }
    if ("$($p.version)" -and "$($p.version)" -ne $version) { $problems += ("the registry says {0} but the tree says {1}" -f $p.version, $version) }

    if (-not "$($p.test)".Trim()) { $problems += 'no test command in the registry' }

    $origin = '-'
    if ($isRepo) {
        $remotes = GitQuiet $path @('remote')
        if (@($remotes | Where-Object { "$_".Trim() }).Count) { $origin = 'yes' } else { $origin = 'NONE'; $problems += 'no git remote to push to' }
        $stray = @(GitQuiet $path @('ls-files') | Where-Object { "$_" -match '(^|/)(node_modules|target|dist|\.venv|venv|__pycache__)/' })
        if ($stray.Count) { $problems += ("{0} dependency-store file(s) tracked" -f $stray.Count) }
    }

    $gates = 0
    $gateDir = Join-Path $path 'scripts'
    if (Test-Path -LiteralPath $gateDir) { $gates = @(Get-ChildItem -LiteralPath $gateDir -Filter 'gate-*.ps1' -ErrorAction SilentlyContinue).Count }
    # A warning, not a blocker: the test command is the acceptance, and zimage-scenes landed nine rows on that alone. Gates
    # are what keeps a sweep a regression check, so a project without them is drivable and unguarded - said plainly.
    $gatesNote = if ($gates -eq 0 -and $isRepo) { 'no gates: only the test command guards its invariants' } else { '' }

    $note = if ($problems.Count) { $problems -join '; ' } elseif ($gatesNote) { $gatesNote } else { 'ok' }
    if ($RunTests -and "$($p.test)".Trim()) {
        $previous = $ErrorActionPreference
        $ErrorActionPreference = 'Continue'
        try {
            Push-Location $path
            try { & cmd /c "$($p.test)" *> $null; $code = $LASTEXITCODE } finally { Pop-Location }
        } finally { $ErrorActionPreference = $previous }
        if ($code -ne 0) { $note = ($problems + ("the test command exits {0}" -f $code)) -join '; ' }
        else { $note = if ($problems.Count) { $problems -join '; ' } elseif ($gatesNote) { 'tests green; ' + $gatesNote } else { 'ok, tests green' } }
    }

    $drivable = if ($problems.Count) { 'NO' } else { 'yes' }
    $rows += [pscustomobject]@{
        project = $p.name; drivable = $drivable; pending = $pending; version = $version
        origin = $origin; gates = $gates; budget = "$($p.budget)"; note = $note
    }
}

if ($Status) {
    # One row per project: the work that is waiting, the work that is running, what is blocked and WHO has to act, and how the
    # last round ended. Everything here comes from docs/PLAN.json and the logs the loop already writes (summary: ...), so no
    # separate state exists to disagree with them.
    $out = @()
    foreach ($p in $projects) {
        $path = "$($p.path)"
        $pending = 0; $running = 0; $blocked = @(); $done = 0
        $ledger = Join-Path $path 'docs\PLAN.json'
        if (Test-Path -LiteralPath $ledger) {
            try {
                $d = Get-Content -Raw -Encoding utf8 -LiteralPath $ledger | ConvertFrom-Json
                foreach ($task in @($d.tasks)) {
                    switch ("$($task.status)") {
                        'pending' { $pending++ }
                        'running' { $running++ }
                        'done'    { $done++ }
                        'blocked' {
                            $why = "$($task.note)"
                            if (-not $why) { $why = '(no note)' }
                            if ($why.Length -gt 46) { $why = $why.Substring(0, 43) + '...' }
                            $blocked += ("{0} [{1}]" -f $task.id, $why)
                        }
                    }
                }
            } catch { }
        }
        $last = ''
        $logDir = Join-Path $path 'logs'
        if (Test-Path -LiteralPath $logDir) {
            # the durable record the loop appends to, before falling back to a detached run's own log
            $runsLog = Join-Path $logDir 'runs.log'
            if (Test-Path -LiteralPath $runsLog) {
                $tail = @(Get-Content -LiteralPath $runsLog -ErrorAction SilentlyContinue | Where-Object { "$_".Trim() } | Select-Object -Last 1)
                if ($tail.Count) { $last = ($tail[0] -replace '^\S+\s+', '').Trim() }
            }
            $newest = Get-ChildItem -LiteralPath $logDir -Filter 'run-*.log' -ErrorAction SilentlyContinue |
                Sort-Object LastWriteTime -Descending | Select-Object -First 1
            if ($newest) {
                $text = ''
                try { $text = Get-Content -Raw -Encoding utf8 -LiteralPath $newest.FullName -ErrorAction Stop } catch { }
                $summary = @($text -split "`n" | Where-Object { $_ -match '^summary: ' } | Select-Object -Last 1)
                if ($summary.Count) {
                    $last = ($summary[0] -replace '^summary: ', '').Trim()
                    if ($last.Length -gt 58) { $last = $last.Substring(0, 55) + '...' }
                } else {
                    $last = 'running (no summary yet)'
                }
            }
        }
        # what last night said, because a schedule nobody reads is a schedule that fails silently
        $nightly = '-'
        $nlog = Join-Path $logDir 'nightly.log'
        if (Test-Path -LiteralPath $nlog) {
            $recent = @(Get-Content -LiteralPath $nlog -ErrorAction SilentlyContinue | Where-Object { "$_".Trim() } | Select-Object -Last 4)
            $parts = @()
            $sweepLine = @($recent | Where-Object { $_ -match ' sweep (pass|FAIL) ' })[-1]
            $appLine = @($recent | Where-Object { $_ -match ' app-driven (pass|FAIL) ' })[-1]
            if ($sweepLine) { $parts += ('sweep ' + $(if ($sweepLine -match ' sweep pass ') { 'pass' } else { 'FAIL' })) }
            if ($appLine) { $parts += ('app ' + $(if ($appLine -match ' app-driven pass ') { 'pass' } else { 'FAIL' })) }
            if ($parts.Count) { $nightly = $parts -join ', ' }
        }
        $out += [pscustomobject]@{
            project = $p.name
            pending = $pending
            running = $running
            blocked = $blocked.Count
            nightly = $nightly
            'who acts' = if ($blocked.Count) { ($blocked -join '; ') } else { '-' }
            'last run' = if ($last) { $last } else { '-' }
        }
    }
    $out | Format-Table -AutoSize | Out-String -Width 220 | Write-Output
    $totalPending = (@($out | ForEach-Object { $_.pending }) | Measure-Object -Sum).Sum
    $totalBlocked = (@($out | ForEach-Object { $_.blocked }) | Measure-Object -Sum).Sum
    $totalRunning = (@($out | ForEach-Object { $_.running }) | Measure-Object -Sum).Sum
    Write-Output ("status: {0} project(s), {1} pending, {2} running, {3} blocked - blocked rows name who acts" -f $out.Count, $totalPending, $totalRunning, $totalBlocked)
    exit 0
}

$rows | Format-Table -AutoSize | Out-String -Width 220 | Write-Output
$blocked = @($rows | Where-Object { $_.drivable -ne 'yes' })
Write-Output ("devloop: {0} project(s), {1} drivable, {2} not - the reasons are in the note column" -f $rows.Count, ($rows.Count - $blocked.Count), $blocked.Count)
if ($blocked.Count) { exit 1 }
exit 0
