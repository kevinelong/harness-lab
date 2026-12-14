# The overnight loop must exist as its own scheduled task: omp-overnight-loop, daily, running tools\overnight.ps1
# -Until 07:00 with the same InteractiveToken principal and IgnoreNew policy as the other tasks, and an
# ExecutionTimeLimit that covers a night (>= 8 hours). -Status must expect it and report it missing when absent.
#
# This checks the XML schedule.ps1 emits (-PrintXml, which registers nothing) and runs -Status with a stand-in
# schtasks.cmd first on PATH, so the test never queries, creates or deletes a real scheduled task.
#
# Usage:
#   powershell -NoProfile -File tools/test-overnight-task.ps1
#
# Exit 0 only when every assertion holds; each failure is printed as `overnight-task-test: FAIL - <assertion>`.

[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$schedule = Join-Path $PSScriptRoot 'schedule.ps1'
$root = Join-Path $env:TEMP ('overnight-task-test-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$bin = Join-Path $root 'bin'
$log = Join-Path $root 'schtasks.log'
$problems = @()
$oldPath = $env:PATH
$oldLog = $env:OVERNIGHT_TASK_SCHTASKS_LOG

function Write-Utf8([string]$Path, [string]$Text) {
    $dir = Split-Path -Parent $Path
    if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
    [System.IO.File]::WriteAllText($Path, $Text, (New-Object System.Text.UTF8Encoding($false)))
}

function Check([string]$Name, [bool]$Ok, [string]$Detail) {
    if ($Ok) {
        Write-Host ("overnight-task-test: PASS - {0}" -f $Name)
    } else {
        $script:problems += ("{0}: {1}" -f $Name, $Detail)
        Write-Host ("overnight-task-test: FAIL - {0} ({1})" -f $Name, $Detail)
    }
}

function Invoke-Schedule([string[]]$Arguments) {
    $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $schedule @Arguments 2>&1
    $code = $LASTEXITCODE
    return @{ code = $code; text = (($out | ForEach-Object { $_.ToString() }) -join "`n").Trim() }
}

function Get-XmlText([xml]$Doc, [string]$LocalName) {
    $node = $Doc.SelectSingleNode("//*[local-name()='$LocalName']")
    if ($null -eq $node) { return '' }
    return $node.InnerText
}

try {
    if (-not (Test-Path -LiteralPath $schedule)) { throw ("schedule.ps1 is missing at {0}" -f $schedule) }
    New-Item -ItemType Directory -Force -Path $bin | Out-Null

    # A schtasks that records every call and answers "no such task" (exit 1, empty output).
    Write-Utf8 (Join-Path $bin 'schtasks.cmd') (@'
@echo off
echo %*>>"%OVERNIGHT_TASK_SCHTASKS_LOG%"
exit /b 1
'@)
    $env:PATH = "$bin;$oldPath"
    $env:OVERNIGHT_TASK_SCHTASKS_LOG = $log

    # 1. -PrintXml emits parseable XML for omp-overnight-loop and touches no scheduled task.
    $r = Invoke-Schedule @('-PrintXml', 'omp-overnight-loop')
    Check 'PrintXml exits 0' ($r.code -eq 0) ("exit {0}: {1}" -f $r.code, $r.text)
    $doc = $null
    try { $doc = [xml]$r.text } catch { $doc = $null }
    Check 'PrintXml emits parseable XML' ($null -ne $doc) $r.text
    Check 'PrintXml calls no scheduled task' (-not (Test-Path -LiteralPath $log)) ("schtasks was called: {0}" -f (Get-Content -Raw -LiteralPath $log -ErrorAction SilentlyContinue))
    if ($null -eq $doc) { throw 'cannot inspect task XML because -PrintXml did not emit parseable XML' }

    # 2. The task runs tools\overnight.ps1 with -Until 07:00.
    $command = Get-XmlText $doc 'Command'
    $arguments = Get-XmlText $doc 'Arguments'
    Check 'overnight task command is powershell' ($command -match '(?i)(^|[\\/])powershell(\.exe)?$') ("command='" + $command + "'")
    Check 'overnight task runs tools\overnight.ps1' ($arguments -match '(?i)tools[\\/]overnight\.ps1') ("arguments='" + $arguments + "'")
    Check 'overnight task passes -Until 07:00' ($arguments -match '(?i)-Until\s+07:00') ("arguments='" + $arguments + "'")

    # 3. Principal and multiple-instance policy match the other two tasks.
    $principal = Get-XmlText $doc 'LogonType'
    $policy = Get-XmlText $doc 'MultipleInstancesPolicy'
    Check 'omp-overnight-loop is InteractiveToken' ($principal -eq 'InteractiveToken') ("LogonType='" + $principal + "'")
    Check 'omp-overnight-loop ignores a new instance' ($policy -eq 'IgnoreNew') ("MultipleInstancesPolicy='" + $policy + "'")
    foreach ($other in @('omp-manager-cycle', 'omp-fleet-round')) {
        $o = Invoke-Schedule @('-PrintXml', $other)
        Check ("PrintXml for {0} exits 0" -f $other) ($o.code -eq 0) ("exit {0}: {1}" -f $o.code, $o.text)
        $od = $null
        try { $od = [xml]$o.text } catch { $od = $null }
        Check ("{0} XML parses" -f $other) ($null -ne $od) $o.text
        if ($null -ne $od) {
            Check ("LogonType matches {0}" -f $other) ((Get-XmlText $od 'LogonType') -eq $principal) ("{0} vs {1}" -f (Get-XmlText $od 'LogonType'), $principal)
            Check ("MultipleInstancesPolicy matches {0}" -f $other) ((Get-XmlText $od 'MultipleInstancesPolicy') -eq $policy) ("{0} vs {1}" -f (Get-XmlText $od 'MultipleInstancesPolicy'), $policy)
        }
    }

    # 4. ExecutionTimeLimit covers a night: at least 8 hours.
    $limitText = Get-XmlText $doc 'ExecutionTimeLimit'
    $limit = $null
    try { $limit = [System.Xml.XmlConvert]::ToTimeSpan($limitText) } catch { $limit = $null }
    Check 'ExecutionTimeLimit is an ISO 8601 duration' ($null -ne $limit) ("ExecutionTimeLimit='" + $limitText + "'")
    Check 'ExecutionTimeLimit covers at least 8 hours' (($null -ne $limit) -and ($limit -ge [TimeSpan]::FromHours(8))) ("ExecutionTimeLimit='" + $limitText + "' (" + $limit + ")")

    # 5. -Status expects omp-overnight-loop and reports it missing when absent (fake schtasks answers absent).
    if (Test-Path -LiteralPath $log) { Remove-Item -LiteralPath $log -Force }
    $s = Invoke-Schedule @('-Status')
    $statusLines = @($s.text -split "`r?`n")
    Check '-Status exits 0 against an absent task set' ($s.code -eq 0) ("exit {0}: {1}" -f $s.code, $s.text)
    Check '-Status reports omp-overnight-loop missing' (($statusLines | Where-Object { $_ -match '^omp-overnight-loop:\s+not installed' }).Count -gt 0) $s.text
    foreach ($name in @('omp-manager-cycle', 'omp-fleet-round', 'omp-overnight-loop')) {
        Check ("-Status expects {0}" -f $name) (($statusLines | Where-Object { $_.StartsWith($name) }).Count -gt 0) $s.text
    }
    $calls = ''
    if (Test-Path -LiteralPath $log) { $calls = Get-Content -Raw -LiteralPath $log }
    Check '-Status queried omp-overnight-loop' ($calls -match '(?im)/Query\s+/TN\s+omp-overnight-loop\b') $calls
    Check 'no scheduled task was created or deleted' (-not ($calls -match '(?im)/(Create|Delete)\b')) $calls
} finally {
    $env:PATH = $oldPath
    if ($null -eq $oldLog) { Remove-Item Env:OVERNIGHT_TASK_SCHTASKS_LOG -ErrorAction SilentlyContinue } else { $env:OVERNIGHT_TASK_SCHTASKS_LOG = $oldLog }
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
}

if ($problems.Count) {
    Write-Host ("overnight-task-test: {0} failure(s)" -f $problems.Count)
    exit 1
}
Write-Host 'overnight-task-test: all passed'
exit 0
