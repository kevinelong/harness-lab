# A round is live only if its pid answers: tools/check-fleet-alive.ps1 probes the pid its heartbeat names rather than
# trusting the `alive` field it recorded.
#
# Measured 2026-12-13, four times (iimage 23320, first-circle 20100, iimage 286068, first-circle 42336): each heartbeat
# still read 'alive: true' with a frozen elapsed while Get-Process returned nothing for its pid. This test builds a
# throwaway fixture whose logs/plan-heartbeat.json carries a written field that lies in both directions:
#   - a pid that has exited, with alive: true  -> must print 'stale: <task> pid <n>' and exit 1
#   - the test's own pid, with alive: false    -> must print 'alive: <task> pid <n>' and exit 0
#   - no heartbeat file                        -> must print 'none: no round recorded' and exit 0
#
# Usage:
#   powershell -NoProfile -File tools/test-fleet-alive.ps1
#
# Exit 0 only when every assertion holds; each failure is printed as `fleet-alive-test: FAIL ...`.

[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$root = Join-Path $env:TEMP ('fleet-alive-test-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$checker = Join-Path $PSScriptRoot 'check-fleet-alive.ps1'
$fixture = Join-Path $root 'repo'
$logs = Join-Path $fixture 'logs'
$hbPath = Join-Path $logs 'plan-heartbeat.json'
$task = 'a-fixture-row-whose-round-stopped'
$checks = 0
$failed = 0

function Assert-Check([string]$Name, [bool]$Condition, [string]$Detail) {
    if ($Condition) {
        $script:checks++
        Write-Host ('ok: {0}' -f $Name)
    } else {
        $script:failed++
        Write-Host ('fleet-alive-test: FAIL {0} - {1}' -f $Name, $Detail)
    }
}

function Write-Heartbeat([string]$Task, [int]$OwnerPid, [bool]$WrittenAlive) {
    $obj = [ordered]@{
        task    = $Task
        branch  = ('plan/' + $Task)
        tree    = $fixture
        started = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
        elapsed = 42
        pid     = $OwnerPid
        alive   = $WrittenAlive
    }
    [System.IO.File]::WriteAllText($hbPath, (($obj | ConvertTo-Json) + "`n"), (New-Object System.Text.UTF8Encoding($false)))
}

function Invoke-Checker {
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $out = @(& powershell -NoProfile -ExecutionPolicy Bypass -File $checker -Repo $fixture 2>&1 | ForEach-Object { "$_" })
        $code = $LASTEXITCODE
    } finally { $ErrorActionPreference = $previous }
    return [pscustomobject]@{ code = $code; text = ((@($out) | ForEach-Object { "$_".Trim() }) -join "`n").Trim() }
}

# A pid that has definitely exited: start a short process, wait for it, and confirm Get-Process cannot see it.
function Get-DeadPid {
    for ($i = 0; $i -lt 10; $i++) {
        $p = Start-Process -FilePath 'cmd.exe' -ArgumentList '/c', 'exit', '0' -PassThru -WindowStyle Hidden
        $null = $p.WaitForExit(10000)
        $candidate = $p.Id
        $p.Dispose()
        if (-not (Get-Process -Id $candidate -ErrorAction SilentlyContinue)) { return $candidate }
    }
    throw 'could not obtain a pid that no longer answers'
}

try {
    New-Item -ItemType Directory -Force -Path $logs | Out-Null

    # 1. A dead owner whose heartbeat still claims alive.
    $deadPid = Get-DeadPid
    Write-Heartbeat $task $deadPid $true
    $dead = Invoke-Checker
    $expectDead = ('stale: {0} pid {1}' -f $task, $deadPid)
    Assert-Check 'a dead pid exits 1' ($dead.code -eq 1) ('exit {0}, expected 1' -f $dead.code)
    Assert-Check 'a dead pid is named stale, ignoring alive:true' ($dead.text -eq $expectDead) ("got '{0}', expected '{1}'" -f $dead.text, $expectDead)

    # 2. The test's own living process, with the written field set to false.
    Write-Heartbeat $task $PID $false
    $alive = Invoke-Checker
    $expectAlive = ('alive: {0} pid {1}' -f $task, $PID)
    Assert-Check 'a live pid exits 0' ($alive.code -eq 0) ('exit {0}, expected 0' -f $alive.code)
    Assert-Check 'a live pid is named alive, ignoring alive:false' ($alive.text -eq $expectAlive) ("got '{0}', expected '{1}'" -f $alive.text, $expectAlive)

    # 3. No heartbeat file at all.
    Remove-Item -LiteralPath $hbPath -ErrorAction SilentlyContinue
    $none = Invoke-Checker
    Assert-Check 'no heartbeat exits 0' ($none.code -eq 0) ('exit {0}, expected 0' -f $none.code)
    Assert-Check 'no heartbeat says none' ($none.text -eq 'none: no round recorded') ("got '{0}', expected 'none: no round recorded'" -f $none.text)
} catch {
    $failed++
    Write-Host ('fleet-alive-test: FAIL {0}' -f $_.Exception.Message)
} finally {
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host ('checks: {0}; failed: {1}' -f $checks, $failed)
if ($failed -gt 0) { exit 1 }
exit 0
