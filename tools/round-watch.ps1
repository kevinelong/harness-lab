# Watches a detached plan round and answers one question: is it still making progress?
#
# Why this exists. On 2026-12-01 a round was killed by the caller's own tool timeout while it was
# working, and the watcher watching it was a log grep: it waited for a "done:" line in
# logs/plan-<stamp>-<id>.log. The last line that file ever received was an older "claim refused", the
# round looked alive for six hours, and nobody had agreed where "done" is announced. Two lessons are
# built in here:
#
#   * completion is the DRIVER's own process state (its pid file and its exit), not a string in a log;
#   * progress is the newest WRITE anywhere the round touches - the worktree, the session store, the
#     log - sampled over time. A round that reads for twenty minutes and then writes is working; a
#     round whose trees stopped changing is not.
#
#   powershell -NoProfile -File harness-lab/tools/round-watch.ps1 -Repo C:\Users\kevin\iimage
#   ... -StopOnStall                  # also stop the driver when the stall is confirmed
#   ... -NoProgressHours 2            # the threshold (default 2)
#
# Exit codes: 0 the round ended on its own (the answer printed), 2 a stall was observed (and stopped
# with -StopOnStall), 3 the watcher could not find a round to watch.

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$Repo,
    [int]$NoProgressHours = 2,
    [int]$PollSeconds = 30,
    [switch]$StopOnStall,
    [int]$MaxHours = 24
)

$ErrorActionPreference = 'Stop'
$pidFile = Join-Path $Repo 'logs\run-plan.pid'
$workRoot = "$Repo-work"
$logDir = Join-Path $Repo 'logs'
$sessionsRoot = Join-Path $env:USERPROFILE '.omp\agent\sessions'

function Get-DriverPid {
    if (-not (Test-Path -LiteralPath $pidFile)) { return $null }
    $text = (Get-Content -LiteralPath $pidFile -Raw -ErrorAction SilentlyContinue)
    $value = 0
    if (-not [int]::TryParse("$text".Trim(), [ref]$value)) { return $null }
    if (-not (Get-Process -Id $value -ErrorAction SilentlyContinue)) { return $null }
    return $value
}

# The newest write time anywhere the round can leave a mark. Directories count: a worktree created a
# second ago is progress even if no file inside it has been written yet.
# Scoped on purpose: the session store holds thousands of transcripts, and rescanning all of them
# every poll is how a watchdog becomes the load it is watching for. The round's own session lives in
# the directory named after its worktree, so that one directory and the worktree are enough.
function Get-RoundDirs {
    $dirs = @($logDir)
    if (Test-Path -LiteralPath $workRoot) {
        Get-ChildItem -LiteralPath $workRoot -Directory -Force -ErrorAction SilentlyContinue |
            Sort-Object LastWriteTime -Descending | Select-Object -First 1 |
            ForEach-Object {
                $dirs += $_.FullName
                $sessionDir = Join-Path $sessionsRoot ("-" + (Split-Path $Repo -Leaf) + "-work-" + $_.Name)
                if (Test-Path -LiteralPath $sessionDir) { $dirs += $sessionDir }
            }
    }
    return $dirs
}

function Get-NewestWrite([datetime]$Since) {
    $newest = $Since
    foreach ($root in (Get-RoundDirs)) {
        if (-not (Test-Path -LiteralPath $root)) { continue }
        Get-ChildItem -LiteralPath $root -Recurse -File -Force -ErrorAction SilentlyContinue |
            Where-Object { $_.LastWriteTime -gt $newest } |
            ForEach-Object { if ($_.LastWriteTime -gt $newest) { $newest = $_.LastWriteTime } }
    }
    return $newest
}

$started = Get-Date
$pidSeen = Get-DriverPid
if (-not $pidSeen) {
    Write-Output ("round-watch: no driver is running for {0} (no live pid in {1})" -f $Repo, $pidFile)
    exit 3
}
Write-Output ("round-watch: watching pid {0} for {1}; stall threshold {2} h, poll {3} s" -f $pidSeen, $Repo, $NoProgressHours, $PollSeconds)

$lastProgress = Get-NewestWrite (Get-Date)
Write-Output ("round-watch: newest write now {0:HH:mm:ss}" -f $lastProgress)

while ($true) {
    Start-Sleep -Seconds $PollSeconds
    $pidNow = Get-DriverPid
    if (-not $pidNow) {
        # the driver finished: its own last lines are the verdict, and they are in the newest log
        $log = Get-ChildItem -LiteralPath $logDir -Filter 'plan-*.log' -File -ErrorAction SilentlyContinue |
            Sort-Object LastWriteTime -Descending | Select-Object -First 1
        Write-Output ("round-watch: the driver exited at {0:HH:mm:ss}; last log line:" -f (Get-Date))
        if ($log) { Get-Content -LiteralPath $log.FullName -Tail 3 | ForEach-Object { Write-Output ("    " + $_) } }
        exit 0
    }
    $newest = Get-NewestWrite $lastProgress
    if ($newest -gt $lastProgress) {
        Write-Output ("round-watch: progress at {0} ({1:N1} min before this poll)" -f $newest.ToString('HH:mm:ss'), ((Get-Date) - $newest).TotalMinutes)
        $lastProgress = $newest
    }
    $stalled = ((Get-Date) - $lastProgress).TotalHours
    if ($stalled -ge $NoProgressHours) {
        Write-Output ("round-watch: NO PROGRESS for {0:N2} h (last write {1:HH:mm:ss}); driver pid {2}" -f $stalled, $lastProgress, $pidNow)
        if ($StopOnStall) {
            & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $Repo 'scripts\run-plan-bg.ps1') -Action Stop -Repo $Repo | ForEach-Object { Write-Output ("    " + $_) }
            Write-Output ("round-watch: stopped the driver after the stall")
        }
        exit 2
    }
    if (((Get-Date) - $started).TotalHours -ge $MaxHours) {
        Write-Output ("round-watch: still progressing after {0} h of watching; handing back" -f $MaxHours)
        exit 0
    }
}
