# Keep the fleet working, one row at a time, until a stated hour. Built for an overnight stretch.
#
#   powershell -NoProfile -File tools\overnight.ps1 -Until 07:00
#   powershell -NoProfile -File tools\overnight.ps1 -Until 02:00 -Projects harness-lab,iimage
#
# Why this exists beside the scheduled tick: the tick runs ONE row every fifteen minutes on a rotation across every
# registered project, which is right for a working day and far too slow for eight idle hours. This loop runs rounds
# back to back, taking the queue with the most pending rows first, and it inherits every gate the tick has - the same
# launcher does the measuring, the lock, and the refusal by name. It adds no second kind of worker.
#
# It does NOT merge. A round that lands as a pull request leaves the row blocked and awaiting a person, which is the
# driver's rule; this loop keeps going on the rows that remain claimable and says at the end which PRs wait.

param(
    [string]$Until = '07:00',
    [int]$Minutes = 45,
    [int]$MaxPending = 60,
    [string[]]$Only = @(),
    [int]$GateSkipSleepSec = 180,
    [string]$Here = 'C:\Users\kevin\harness-lab',
    [string]$FleetRound = 'C:\Users\kevin\harness-lab\tools\fleet-round.ps1',
    [string]$PlanStatus = 'C:\Users\kevin\plan-loop\scripts\plan-status.ps1',
    [switch]$Once
)

$ErrorActionPreference = 'Continue'
$logs = Join-Path $Here 'logs'
New-Item -ItemType Directory -Force -Path $logs | Out-Null
$log = Join-Path $logs ('overnight-{0}.log' -f (Get-Date -Format 'yyyyMMdd'))

function Note([string]$m) {
    Add-Content -LiteralPath $log -Value ('{0}  {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $m)
    Write-Output $m
}

# One loop at a time. The manager-cycle sessions also start this script when the state note says a loop is running,
# and two of them then raced the driver's pid file and each other for rounds (measured 2026-12-14: extra begin lines
# at 02:30 and 02:45 beside the loop started at 02:25). A launch that finds a live sibling says so and does nothing.
$mine = $PID
try {
    $siblings = @(Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" -ErrorAction Stop |
        Where-Object { $_.ProcessId -ne $mine -and $_.CommandLine -match 'overnight\.ps1' })
} catch { $siblings = @() }
if ($siblings.Count -gt 0) {
    $who = ($siblings | ForEach-Object { $_.ProcessId }) -join ','
    Note ('already running (pid {0}) - this launch (pid {1}) does nothing' -f $who, $mine)
    exit 0
}

# The deadline is the next time the clock reads $Until; a value already past today means tomorrow.
$now = Get-Date
$target = [datetime]::ParseExact(('{0} {1}' -f $now.ToString('yyyy-MM-dd'), $Until), 'yyyy-MM-dd HH:mm', $null)
if ($target -le $now) { $target = $target.AddDays(1) }

# Named $Only, not $Projects: PowerShell variable names are case-insensitive, so a parameter called $Projects and a
# variable called $projects are the same slot, and the scope filter below then compared the full list with itself and
# selected nothing (measured 2026-12-14, first run printed '0 project(s) in scope').
$scope = @($Only)
$projects = @()
$noRounds = @()
try {
    $spec = Get-Content -Raw -LiteralPath (Join-Path $Here 'devloop.json') | ConvertFrom-Json
    if ($null -ne $spec.noRounds) { $noRounds = @($spec.noRounds | ForEach-Object { "$_".Trim() } | Where-Object { $_ }) }
    $projects = @($spec.projects | Where-Object { $_.name -ne 'zimage-scenes' })
} catch { Note ('stop: devloop.json could not be read - ' + $_.Exception.Message); exit 1 }
if ($scope.Count) { $projects = @($projects | Where-Object { $scope -contains $_.name }) }

# Same rule as rounds.ps1's Test-Frozen. A project under devloop noRounds is frozen evidence, so it is not ranked
# here either: measured 2026-12-19 07:14:43 and 07:29:46, overnight's most-pending ranking picked diagram-bench and
# spent the tick on a project fleet-round's rotation already refused (logs/overnight-20261219.log).
function Test-Frozen([string]$Path) {
    foreach ($prefix in $noRounds) {
        if ("$prefix".Trim() -and $Path.StartsWith("$prefix", [System.StringComparison]::OrdinalIgnoreCase)) { return $true }
    }
    return $false
}
$frozenProjects = @()
foreach ($p in @($projects)) {
    if (Test-Frozen "$($p.path)") {
        $frozenProjects += "$($p.name)"
        Note ('skip project {0}: frozen evidence tree under devloop noRounds - not in the overnight ranking' -f $p.name)
    }
}
if ($frozenProjects.Count) { $projects = @($projects | Where-Object { $frozenProjects -notcontains "$($_.name)" }) }

function Get-Pending([string]$path) {
    $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $PlanStatus -Repo $path 2>$null
    $line = @($out | Where-Object { $_ -match '^pending ' }) | Select-Object -First 1
    if ($line -match '^pending (\d+)') { return [int]$Matches[1] }
    return -1
}

# The driver's own summary line (rounds.ps1 prints `summary: ... done=N review=M ...`) distinguishes a landing from a
# halt when the pending count cannot: measured 2026-12-14 02:14, harness-lab landed a row (done=1) and stayed at
# pending 34 -> 34 because the worker filed a new row as it landed one. fleet-round.ps1 streams the runner's output to
# logs/fleet-round.log rather than its stdout, so both the captured output and the lines appended to that log during
# the round are read.
function Get-DriverSummary([string]$text) {
    $done = $null
    $m = [regex]::Match($text, '(?m)^\s*summary:[^\r\n]*\bdone=(\d+)')
    if ($m.Success) { $done = [int]$m.Groups[1].Value }
    $review = 0
    $r = [regex]::Match($text, '(?m)^\s*summary:[^\r\n]*\breview=(\d+)')
    if ($r.Success) { $review = [int]$r.Groups[1].Value }
    return [pscustomobject]@{ done = $done; review = $review }
}

function Get-AppendedLog([string]$path, [long]$from) {
    try {
        if (-not (Test-Path -LiteralPath $path)) { return '' }
        $len = (Get-Item -LiteralPath $path).Length
        if ($len -le $from) { return '' }
        $fs = [System.IO.File]::Open($path, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, [System.IO.FileShare]::ReadWrite)
        try {
            $null = $fs.Seek($from, [System.IO.SeekOrigin]::Begin)
            $buf = New-Object byte[] ($len - $from)
            $read = $fs.Read($buf, 0, $buf.Length)
            return [System.Text.Encoding]::UTF8.GetString($buf, 0, $read)
        } finally { $fs.Dispose() }
    } catch { return '' }
}

Note ('begin: until {0}, {1} project(s) in scope, {2} min per round, max pending {3}' -f $target.ToString('yyyy-MM-dd HH:mm'), $projects.Count, $Minutes, $MaxPending)

$pinFile = Join-Path $logs 'fleet-round-next.txt'
$done = 0; $skips = 0; $stalls = @{}; $touched = @{}
while ($true) {
    if ((Get-Date) -ge $target) { Note 'stop: the deadline arrived'; break }

    # The queue with the most pending rows first, so an eight-hour stretch spends itself where the work is. A hand
    # pin (logs/fleet-round-next.txt, the same file fleet-round.ps1 reads) is taken before that ranking: it exists so
    # one named project - a red trunk, a row someone approved - runs next rather than waiting for the rotation.
    $counts = @{}
    foreach ($p in $projects) {
        $n = Get-Pending $p.path
        if ($n -gt 0) { $counts[$p.name] = $n }
    }
    if (-not $counts.Count) {
        Note 'stop: no project in scope has a pending row'
        break
    }
    $pinned = ''
    try {
        if (Test-Path -LiteralPath $pinFile) {
            $pinned = ((Get-Content -LiteralPath $pinFile -ErrorAction SilentlyContinue | Select-Object -First 1) + '').Trim()
        }
    } catch { $pinned = '' }
    if ($pinned -and $counts.ContainsKey($pinned)) {
        $pick = $pinned
        $before = $counts[$pinned]
        Note ('pinned: {0} (from {1}) - taken ahead of the longest queue' -f $pick, (Split-Path -Leaf $pinFile))
    } else {
        $pinned = ''
        $pick = ($counts.GetEnumerator() | Sort-Object -Property Value -Descending | Select-Object -First 1).Key
        $before = $counts[$pick]
    }

    $started = Get-Date
    $fleetLog = Join-Path $logs 'fleet-round.log'
    $fleetLogLen = 0
    try { if (Test-Path -LiteralPath $fleetLog) { $fleetLogLen = (Get-Item -LiteralPath $fleetLog).Length } } catch { $fleetLogLen = 0 }
    $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $FleetRound -Only $pick -Max 1 -MaxPending $MaxPending -Minutes $Minutes 2>&1
    $code = $LASTEXITCODE
    $text = ($out -join "`n")
    # A launch that lost the lock to another runner never ran a round: fleet-round.ps1 prints
    # `fleet-round: another runner holds fleet-round.lock (pid N) - this launch does nothing` (or `could not acquire`)
    # and exits 0 in ~2 s (measured 2026-12-20 10:14:45, logs/overnight-20261220.log). Counting that as a round logged
    # `round: ...` and `short round: ...` under a project that never ran; treating it as a gated skip names the
    # collision and sleeps like any other gate, so it can never count as a stall or drop the project.
    $skipLine = @($out | Where-Object { "$_" -match '^skip: ' }) | Select-Object -First 1
    $lockLine = @($out | Where-Object { "$_" -match '^fleet-round: .*this launch does nothing' }) | Select-Object -First 1
    $skipped = ($null -ne $skipLine) -or ($null -ne $lockLine)
    # The pin is consumed only by a round that actually starts; a gated skip left it in place so the next launch
    # tries the same project again.
    if ($pinned -and -not $skipped) { Remove-Item -LiteralPath $pinFile -ErrorAction SilentlyContinue }
    $after = Get-Pending ($projects | Where-Object { $_.name -eq $pick } | Select-Object -First 1).path
    $secs = [int]((Get-Date) - $started).TotalSeconds
    $touched[$pick] = $true

    if ($skipped) {
        $reason = if ($null -ne $skipLine) { "$skipLine" } else { "$lockLine".Trim() }
        Note ('gated: {0} - {1}' -f $pick, $reason)
        $skips++
        if ($Once) { break }
        Start-Sleep -Seconds $GateSkipSleepSec
        continue
    }

    $done++
    Note ('round: {0} exit {1} in {2} s, pending {3} -> {4}' -f $pick, $code, $secs, $before, $after)

    # A round that ends in under a minute did not spend the night's hours: the driver refused or found nothing claimable
    # and returned. Measured 2026-12-14 02:15:59 - an 18-second harness-lab round counted as a stall, and the second one
    # took the biggest queue out of scope while it was still landing a row every eight minutes.
    if ($secs -lt 60) {
        Note ('short round: {0} ended in {1} s with pending {2} -> {3} - a refusal, not a stall, so it is not counted' -f $pick, $secs, $before, $after)
        if ($Once) { break }
        Start-Sleep -Seconds 60
        continue
    }
    # A round whose driver summary reports a landing (done=1 for a merged row, review=1 for a row landed as a pull
    # request) is not a stall even when the pending count stayed level, which happens when the worker files a new row
    # as it lands one (measured 2026-12-14 02:14, pending 34 -> 34, done=1). Otherwise a round that leaves the count
    # where it was could not finish; two of those in a row take the project out of scope for the night rather than
    # spending every remaining hour on it.
    $summary = Get-DriverSummary ($text + "`n" + (Get-AppendedLog $fleetLog $fleetLogLen))
    if (($null -ne $summary.done -and $summary.done -ge 1) -or $summary.review -ge 1) {
        $stalls[$pick] = 0
        Note ('landed: {0} driver summary done={1} review={2} with pending {3} -> {4} - not a stall' -f $pick, $summary.done, $summary.review, $before, $after)
    } elseif ($after -ge $before) {
        $stalls[$pick] = 1 + [int]($stalls[$pick])
        if ($stalls[$pick] -ge 2) {
            Note ('stalled: {0} twice with no row closed or claimed away - out of scope until a person looks' -f $pick)
            $projects = @($projects | Where-Object { $_.name -ne $pick })
        }
    } else {
        $stalls[$pick] = 0
    }
    if ($Once) { break }
}

$waiting = @()
foreach ($p in ($projects | Where-Object { $touched.ContainsKey($_.name) })) {
    $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $PlanStatus -Repo $p.path 2>$null
    $blocked = @($out | Where-Object { $_ -match '^blocked: .*awaits a merge' })
    foreach ($b in $blocked) { $waiting += ('{0}: {1}' -f $p.name, $b.Trim()) }
}
Note ('end: {0} round(s) ran, {1} gated skip(s), {2} project(s) touched' -f $done, $skips, $touched.Count)
if ($waiting.Count) {
    Note ('pull requests waiting for a person:')
    foreach ($w in $waiting) { Note ('  ' + $w) }
}
