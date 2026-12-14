# A fleet-round tick that lands on a live runner refuses by name instead of dying with a sharing violation.
#
# fixture: a throwaway directory in %TEMP% passed as -Here to tools/fleet-round.ps1 -CheckOnly, with a
# pre-existing logs/fleet-round.log holding a sentinel line.
#   1. a live helper process holds logs/fleet-round.lock with FileShare.None and its own pid written inside:
#        -> the second launch exits 0, prints that another runner holds fleet-round.lock naming the holder pid,
#           and appends nothing to logs/fleet-round.log
#   2. logs/fleet-round.lock carries a pid that is no longer alive:
#        -> the second launch removes it, rewrites it with its own pid and proceeds (log grows, exit 0)
#
# Usage:
#   powershell -NoProfile -File tools/test-fleet-round-lock.ps1
#
# Registers no scheduled task. Exit 0 only when every assertion holds; each failure is printed as
# `fleet-round-lock-test: FAIL ...`.

[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$root = Join-Path $env:TEMP ('fleet-round-lock-test-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$fleetRound = Join-Path $PSScriptRoot 'fleet-round.ps1'
$checks = 0
$failed = 0
$holder = $null

function Assert-Check([string]$Name, [bool]$Condition, [string]$Detail) {
    $script:checks++
    if ($Condition) {
        Write-Host ("fleet-round-lock-test: ok {0}" -f $Name)
    } else {
        $script:failed++
        Write-Host ("fleet-round-lock-test: FAIL - {0} ({1})" -f $Name, $Detail)
    }
}

function Write-Utf8([string]$Path, [string]$Text) {
    $dir = Split-Path -Parent $Path
    if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
    [System.IO.File]::WriteAllText($Path, $Text, (New-Object System.Text.UTF8Encoding($false)))
}

function Quote-Arg([string]$Value) {
    if ($Value -match '[\s"]') { return '"' + ($Value -replace '"', '\"') + '"' }
    return $Value
}

function Invoke-FleetRound([string]$HerePath) {
    $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $fleetRound -Here $HerePath -CheckOnly 2>&1
    $code = $LASTEXITCODE
    $text = (((@($out) | ForEach-Object { "$_" }) -join "`n") -replace "`r", '')
    return [pscustomobject]@{ code = $code; text = $text.Trim() }
}

function Get-DeadPid {
    $p = Start-Process powershell -ArgumentList '-NoProfile', '-Command', 'exit 0' -PassThru -WindowStyle Hidden
    $deadPid = $p.Id
    $p.WaitForExit(10000) | Out-Null
    return $deadPid
}

try {
    if (-not (Test-Path -LiteralPath $fleetRound)) { throw ("fleet-round.ps1 is missing at {0}" -f $fleetRound) }

    $here = Join-Path $root 'here'
    $logs = Join-Path $here 'logs'
    New-Item -ItemType Directory -Force -Path $logs | Out-Null
    $lockPath = Join-Path $logs 'fleet-round.lock'
    $logPath = Join-Path $logs 'fleet-round.log'
    $sentinel = 'sentinel: pre-existing log line, the refusal must not append to it'
    Write-Utf8 $logPath ($sentinel + "`n")

    # 1. A live holder with FileShare.None and its pid written inside the lock.
    $readyPath = Join-Path $root 'holder-ready.txt'
    $holderScript = Join-Path $root 'holder.ps1'
    Write-Utf8 $holderScript @'
param([string]$Lock, [string]$Ready)
$h = [System.IO.File]::Open($Lock, [System.IO.FileMode]::OpenOrCreate, [System.IO.FileAccess]::ReadWrite, [System.IO.FileShare]::None)
$bytes = [System.Text.Encoding]::UTF8.GetBytes("$PID")
$h.SetLength(0)
$h.Write($bytes, 0, $bytes.Length)
$h.Flush()
[System.IO.File]::WriteAllText($Ready, "$PID", (New-Object System.Text.UTF8Encoding($false)))
Start-Sleep -Seconds 120
'@
    $holder = Start-Process powershell -PassThru -WindowStyle Hidden -ArgumentList @(
        '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', (Quote-Arg $holderScript),
        '-Lock', (Quote-Arg $lockPath), '-Ready', (Quote-Arg $readyPath)
    )
    $waited = 0
    while (-not (Test-Path -LiteralPath $readyPath) -and $waited -lt 150) { Start-Sleep -Milliseconds 100; $waited++ }
    if (-not (Test-Path -LiteralPath $readyPath)) {
        throw ("holder did not become ready; process alive: {0}" -f [bool](Get-Process -Id $holder.Id -ErrorAction SilentlyContinue))
    }
    $holderPid = (Get-Content -LiteralPath $readyPath -ErrorAction Stop | Select-Object -First 1).Trim()
    $holderPid = [int]$holderPid

    $live = Invoke-FleetRound $here
    Assert-Check 'live holder: second launch exits 0' ($live.code -eq 0) ("exit {0}: {1}" -f $live.code, $live.text)
    Assert-Check 'live holder: output says another runner holds fleet-round.lock' ($live.text -match 'another runner holds\s+fleet-round\.lock') $live.text
    Assert-Check 'live holder: output names the holder pid' ($live.text -match ('\b{0}\b' -f $holderPid)) ("expected pid {0} in: {1}" -f $holderPid, $live.text)
    $afterLive = [System.IO.File]::ReadAllText($logPath)
    Assert-Check 'live holder: nothing appended to fleet-round.log' ($afterLive -ceq ($sentinel + "`n")) ("log: {0}" -f $afterLive)

    Stop-Process -Id $holder.Id -Force -ErrorAction SilentlyContinue
    try { $holder.WaitForExit(5000) | Out-Null } catch { }
    $holder = $null
    Start-Sleep -Milliseconds 200

    # 2. The same lock file, but its pid is no longer alive.
    $deadPid = Get-DeadPid
    Write-Utf8 $lockPath ("{0}`n" -f $deadPid)
    $beforeStale = [System.IO.File]::ReadAllText($logPath)

    $psiArgs = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', (Quote-Arg $fleetRound), '-Here', (Quote-Arg $here), '-CheckOnly')
    $startInfo = New-Object System.Diagnostics.ProcessStartInfo
    $startInfo.FileName = 'powershell.exe'
    $startInfo.Arguments = ($psiArgs -join ' ')
    $startInfo.UseShellExecute = $false
    $startInfo.RedirectStandardOutput = $true
    $startInfo.RedirectStandardError = $true
    $startInfo.CreateNoWindow = $true
    $proc = New-Object System.Diagnostics.Process
    $proc.StartInfo = $startInfo
    $proc.Start() | Out-Null
    $stalePid = $proc.Id
    $stdout = $proc.StandardOutput.ReadToEnd()
    $stderr = $proc.StandardError.ReadToEnd()
    $proc.WaitForExit(30000) | Out-Null
    $staleCode = $proc.ExitCode
    $staleText = ((($stdout + "`n" + $stderr) -replace "`r", '')).Trim()

    Assert-Check 'stale lock: second launch exits 0' ($staleCode -eq 0) ("exit {0}: {1}" -f $staleCode, $staleText)
    Assert-Check 'stale lock: second launch does not refuse' ($staleText -notmatch 'another runner holds') $staleText
    $lockAfter = ''
    if (Test-Path -LiteralPath $lockPath) { $lockAfter = ([System.IO.File]::ReadAllText($lockPath)).Trim() }
    Assert-Check 'stale lock: lock rewritten with the second launch pid' ($lockAfter -eq "$stalePid") ("expected {0}, lock holds '{1}'" -f $stalePid, $lockAfter)
    $afterStale = [System.IO.File]::ReadAllText($logPath)
    Assert-Check 'stale lock: launch proceeds and appends to fleet-round.log' ($afterStale.Length -gt $beforeStale.Length) ("log unchanged: {0}" -f $afterStale)
} catch {
    $failed++
    Write-Host ("fleet-round-lock-test: FAIL - threw: {0}" -f $_.Exception.Message)
} finally {
    if ($holder) { Stop-Process -Id $holder.Id -Force -ErrorAction SilentlyContinue }
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host ('checks: {0}; failed: {1}' -f $checks, $failed)
if ($failed -gt 0) { exit 1 }
Write-Host 'test-fleet-round-lock: PASS - a live holder refuses by name with its pid and no log append; a stale lock is taken over and rewritten'
exit 0
