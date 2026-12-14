# Install, inspect or remove the scheduled loop tasks. Idempotent: -Install replaces all of them, -Remove deletes them.
# -PrintXml <name> emits one task's registration XML without registering it.
#
#   powershell -NoProfile -File tools\schedule.ps1 -Status
#   powershell -NoProfile -File tools\schedule.ps1 -Install
#   powershell -NoProfile -File tools\schedule.ps1 -Remove
#   powershell -NoProfile -File tools\schedule.ps1 -PrintXml omp-overnight-loop
#
# Four tasks, on Kevin's decision of 2026-12-13 that fifteen minutes is a fine start:
#
#   omp-manager-cycle  every 15 min   tools\manager-loop.ps1 -Cycles 1 -Minutes 20
#   omp-fleet-round    every 15 min   tools\fleet-round.ps1   (one round, behind its own memory and residency gates)
#   omp-loop-claim     every 15 min   tools\overnight.ps1 -Until 07:00  (a no-op while a loop is alive: the script's
#                                     single-instance guard exits 0 with 'already running (pid N)'; it restarts the
#                                     back-to-back loop after a crash, a reboot, or its own deadline, measured 2026-12-14)
#   omp-overnight-loop daily at 23:00 tools\overnight.ps1 -Until 07:00  (a scheduled night-long run, not a child of a
#                                     manager cycle's shell; ExecutionTimeLimit PT10H covers the night, and the script's
#                                     single-instance guard makes a repeat tick a no-op)
#
# All are InteractiveToken tasks, like omp-nightly-loop: a round runs a project's own gate, and some of those open a
# window, which needs the person's session rather than Session 0. All start only when logged on, for the same reason.
#
# Why each is safe to fire every fifteen minutes, and why neither needs a queue of its own:
#   - manager-loop.ps1 takes logs/manager.pid, skips a cycle when no PR is held and no row is blocked and no queue is dry,
#     and memorises the state it last reasoned about in logs/manager-last.json, so the same held PR is not paid for twice.
#   - fleet-round.ps1 measures free physical, commit headroom and a resident model server, treats a live logs/run-plan.pid
#     as "a round is running", and exits 0 with the reason when it will not start. rounds.ps1 takes its own locks.
# Task Scheduler's MultipleInstancesPolicy is IgnoreNew on all of them, so a slow session is not stacked by the next tick.

param(
    [switch]$Install,
    [switch]$Remove,
    [switch]$Status,
    [string]$PrintXml = '',
    [int]$ManagerMinutes = 15,
    [int]$RoundMinutes = 15
)

$ErrorActionPreference = 'Stop'
$here = $PSScriptRoot

function Task-Xml([string]$description, [string]$script, [string]$arguments, [int]$everyMinutes, [string]$limit, [string]$startAt = '') {
    if (-not (Test-Path -LiteralPath $script)) { throw "no script at $script" }
    if ($startAt) {
        $now = Get-Date
        $at = [datetime]::ParseExact(('{0} {1}' -f $now.ToString('yyyy-MM-dd'), $startAt), 'yyyy-MM-dd HH:mm', $null)
        if ($at -le $now) { $at = $at.AddDays(1) }
        $start = $at.ToString('yyyy-MM-ddTHH:mm:ss')
    } else {
        $start = (Get-Date).AddMinutes(2).ToString('yyyy-MM-ddTHH:mm:ss')
    }
    $repetition = ''
    if ($everyMinutes -gt 0) {
        $repetition = "`n      <Repetition>`n        <Interval>PT${everyMinutes}M</Interval>`n        <StopAtDurationEnd>false</StopAtDurationEnd>`n      </Repetition>"
    }
    @"
<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Description>$description</Description>
    <URI>\$([System.IO.Path]::GetFileNameWithoutExtension($script))</URI>
  </RegistrationInfo>
  <Principals>
    <Principal id="Author">
      <UserId>$([System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value)</UserId>
      <LogonType>InteractiveToken</LogonType>
      <RunLevel>LeastPrivilege</RunLevel>
    </Principal>
  </Principals>
  <Settings>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <StartWhenAvailable>true</StartWhenAvailable>
    <ExecutionTimeLimit>$limit</ExecutionTimeLimit>
    <Enabled>true</Enabled>
    <WakeToRun>false</WakeToRun>
  </Settings>
  <Triggers>
    <CalendarTrigger>
      <StartBoundary>$start</StartBoundary>
      <Enabled>true</Enabled>$repetition
      <ScheduleByDay>
        <DaysInterval>1</DaysInterval>
      </ScheduleByDay>
    </CalendarTrigger>
  </Triggers>
  <Actions Context="Author">
    <Exec>
      <Command>powershell</Command>
      <Arguments>-NoProfile -ExecutionPolicy Bypass -File "$script" $arguments</Arguments>
      <WorkingDirectory>C:\Users\kevin\harness-lab</WorkingDirectory>
    </Exec>
  </Actions>
</Task>
"@
}

$tasks = @(
    @{
        name = 'omp-manager-cycle'
        description = 'One manager cycle: judge held PRs, blocks and dry queues. Skips itself when nothing changed.'
        script = Join-Path $here 'manager-loop.ps1'
        arguments = '-Cycles 1 -Minutes 20'
        minutes = $ManagerMinutes
        limit = 'PT25M'
    },
    @{
        name = 'omp-fleet-round'
        description = 'One fleet round behind the memory and residency gates; exits 0 with a reason when it will not start.'
        script = Join-Path $here 'fleet-round.ps1'
        arguments = ''
        minutes = $RoundMinutes
        limit = 'PT2H'
    },
    @{
        name = 'omp-loop-claim'
        description = 'Keeps the back-to-back loop alive: starts overnight.ps1 only when no sibling loop is running.'
        script = Join-Path $here 'overnight.ps1'
        arguments = '-Until 07:00'
        minutes = 15
        limit = 'PT1M'
    },
    @{
        name = 'omp-overnight-loop'
        description = 'Runs the back-to-back overnight loop for one night, scheduled independently of any cycle shell.'
        script = Join-Path $here 'overnight.ps1'
        arguments = '-Until 07:00'
        minutes = 0
        limit = 'PT10H'
        startAt = '23:00'
    }
)

if ($PrintXml) {
    $picked = @($tasks | Where-Object { $_.name -eq $PrintXml })
    if (-not $picked.Count) {
        throw ("unknown task '{0}'; known: {1}" -f $PrintXml, (($tasks | ForEach-Object { $_.name }) -join ', '))
    }
    $t = $picked[0]
    Write-Output (Task-Xml $t.description $t.script $t.arguments $t.minutes $t.limit $t.startAt)
    return
}

if ($Remove) {
    foreach ($t in $tasks) {
        $out = & schtasks /Delete /TN $t.name /F 2>&1
        Write-Output ("{0}: {1}" -f $t.name, ($out -join ' '))
    }
    return
}

if ($Status) {
    foreach ($t in $tasks) {
        $xml = & schtasks /Query /TN $t.name /XML 2>$null
        if (-not $xml) { Write-Output ("{0}: not installed" -f $t.name); continue }
        $state = (& schtasks /Query /TN $t.name /FO LIST 2>$null | Select-String '^Status:' | Select-Object -First 1) -replace '^Status:\s+', ''
        $next = (& schtasks /Query /TN $t.name /FO LIST 2>$null | Select-String '^Next Run Time:' | Select-Object -First 1) -replace '^Next Run Time:\s+', ''
        $interval = ([regex]::Match(($xml -join "`n"), '<Interval>PT(\d+)M</Interval>')).Groups[1].Value
        $cadence = if ($interval) { "every $interval min" } else { 'daily' }
        Write-Output ("{0,-18} {1,-8} {2,-13} next {3}" -f $t.name, $state, $cadence, $next)
    }
    Write-Output ''
    Write-Output 'logs: C:\Users\kevin\harness-lab\logs\manager-loop.log, logs\fleet-round.log, logs\overnight-YYYYMMDD.log'
    return
}

foreach ($t in $tasks) {
    $xmlText = Task-Xml $t.description $t.script $t.arguments $t.minutes $t.limit $t.startAt
    $tmp = Join-Path ([System.IO.Path]::GetTempPath()) ($t.name + '.xml')
    [System.IO.File]::WriteAllText($tmp, $xmlText, [System.Text.Encoding]::Unicode)
    $out = & schtasks /Create /TN $t.name /XML $tmp /F 2>&1
    Write-Output ("{0}: {1}" -f $t.name, ($out -join ' '))
    Remove-Item -LiteralPath $tmp -ErrorAction SilentlyContinue
}
