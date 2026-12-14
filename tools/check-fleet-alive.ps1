# Is a round actually running? Read the round's heartbeat, then probe the pid it names.
#
#   powershell -NoProfile -File tools\check-fleet-alive.ps1 -Repo <project>
#
# Measured 2026-12-13, four times, each hand-diagnosed by a different manager cycle: iimage 23320 (12:14),
# first-circle 20100 (12:28), iimage 286068 (13:43) and first-circle 42336 (13:59) all answered Get-Process with
# nothing while their logs/plan-heartbeat.json still read 'alive: true' with a frozen elapsed. The field is written by
# the round, not probed by anything, so a dead owner reads as a live round and the fleet defers to it. This prober
# ignores the written `alive` field and asks the process table instead.
#
# Prints exactly one line, and exits non-zero when a recorded round is not answering:
#   alive: <task> pid <n>     the pid answered                          - exit 0
#   stale: <task> pid <n>     the pid did not answer                    - exit 1
#   none: no round recorded   no logs/plan-heartbeat.json               - exit 0
# A heartbeat that cannot be parsed, or names no pid, is stale (pid 0): it cannot prove a live round.
param(
    [string]$Repo = (Split-Path -Parent $PSScriptRoot)
)

$ErrorActionPreference = 'Stop'

$hbPath = Join-Path $Repo 'logs\plan-heartbeat.json'
if (-not (Test-Path -LiteralPath $hbPath)) {
    Write-Output 'none: no round recorded'
    exit 0
}

$task = 'unknown'
$hbPid = 0
try {
    $hb = Get-Content -Raw -Encoding utf8 -LiteralPath $hbPath | ConvertFrom-Json
    if ($hb.task) { $task = "$($hb.task)" }
    if ($null -ne $hb.pid) { $hbPid = [int]$hb.pid }
} catch {
    $hbPid = 0
}

if ($hbPid -le 0) {
    Write-Output ('stale: {0} pid {1}' -f $task, $hbPid)
    exit 1
}

if (Get-Process -Id $hbPid -ErrorAction SilentlyContinue) {
    Write-Output ('alive: {0} pid {1}' -f $task, $hbPid)
    exit 0
}

Write-Output ('stale: {0} pid {1}' -f $task, $hbPid)
exit 1
