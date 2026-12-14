# One fleet round, or a stated reason it did not start. Built for Task Scheduler, safe to also run by hand.
#
#   powershell -NoProfile -File tools\fleet-round.ps1
#   powershell -NoProfile -File tools\fleet-round.ps1 -CheckOnly      # the gates and the verdict, no round
#
# Why the gates exist: rounds start an omp worker that runs a project's own gate - cargo builds, windowed checks, a
# native binary - and the lab's rule is that nothing else is resident while inference runs, and that a worker starts only
# with memory to finish. So this refuses (and says which gate refused) rather than queueing work it cannot pay for. Every
# number is measured here, not assumed: free physical, commit headroom, a resident model server, and a round already
# holding the driver's pid file.

param(
    [int]$Max = 1,
    [int]$MaxPending = 40,
    [int]$MinFreeGiB = 9,
    [int]$MinCommitGiB = 8,
    [int]$Candidates = 6,
    [string[]]$Only = @(),
    [switch]$CheckOnly,
    [string]$Here = 'C:\Users\kevin\harness-lab',
    [string]$PlanStatus = 'C:\Users\kevin\plan-loop\scripts\plan-status.ps1'
)

$ErrorActionPreference = 'Continue'
$logs = Join-Path $Here 'logs'
New-Item -ItemType Directory -Force -Path $logs | Out-Null
$log = Join-Path $logs 'fleet-round.log'

# One runner at a time, whatever launched it. Measured 2026-12-14 00:13: a scheduled tick started while the 23:59 round
# still held this log, and the second launcher died with 0x80070020 (ERROR_SHARING_VIOLATION) instead of refusing by
# name - the task then reported failure for work it never attempted. A stale lock (its pid gone) is taken over.
$lockPath = Join-Path $logs 'fleet-round.lock'
$lockHandle = $null
for ($attempt = 0; $attempt -lt 2; $attempt++) {
    try {
        $lockHandle = [System.IO.File]::Open($lockPath, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write, [System.IO.FileShare]::None)
        break
    } catch {
        $holder = 0
        try { $holder = [int]((Get-Content -LiteralPath $lockPath -ErrorAction Stop | Select-Object -First 1)) } catch { $holder = 0 }
        if ($holder -and (Get-Process -Id $holder -ErrorAction SilentlyContinue)) {
            Write-Output ('fleet-round: another runner holds {0} (pid {1}) - this launch does nothing' -f (Split-Path -Leaf $lockPath), $holder)
            exit 0
        }
        Remove-Item -LiteralPath $lockPath -ErrorAction SilentlyContinue
    }
}
if ($lockHandle) {
    $bytes = [System.Text.Encoding]::UTF8.GetBytes("$PID")
    $lockHandle.Write($bytes, 0, $bytes.Length)
    $lockHandle.Flush()
}

function Note([string]$m) {
    Add-Content -LiteralPath $log -Value ('{0}  {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $m)
    Write-Output $m
}

function GiB([double]$bytes) { [math]::Round($bytes / 1GB, 2) }

$os = Get-CimInstance Win32_OperatingSystem
$freeGiB = GiB ($os.FreePhysicalMemory * 1KB)
$perf = Get-CimInstance Win32_PerfRawData_PerfOS_Memory
$commitHeadroomGiB = GiB ([double]$perf.CommitLimit - [double]$perf.CommittedBytes)

# A model server is a process that HOLDS weights, not a service that is merely installed. Measured 2026-12-13: an
# `ollama app.exe` and `ollama.exe` tray pair sat at 48 MB each with `ollama ps` empty, and a gate that matched the name
# `ollama` refused every round while nothing was loaded. So the name list is the loaders, and ollama is asked what it has.
$loaders = '^(llama-server|llama-cli|llama-bench|lms|koboldcpp|vllm|ollama_llama_server)$'
$models = @(Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -match $loaders } |
    ForEach-Object { '{0}({1})' -f $_.ProcessName, $_.Id })
if (@(Get-Process -Name 'ollama' -ErrorAction SilentlyContinue).Count) {
    $ps = & ollama ps 2>$null
    $loaded = @($ps | Select-Object -Skip 1 | Where-Object { $_.Trim() })
    if ($loaded.Count) { $models += ('ollama:{0}' -f (($loaded | ForEach-Object { ($_ -split '\s+')[0] }) -join ',')) }
}

# Every project keeps its own logs\run-plan.pid; a round in any of them is a worker, and the lab runs one by default.
$roundLive = $null
$pidFiles = @()
$pidFiles += Get-ChildItem -Path (Split-Path -Parent $Here) -Filter 'run-plan.pid' -Recurse -Depth 2 -File -ErrorAction SilentlyContinue
$pidFiles += (Get-Item -LiteralPath (Join-Path $logs 'run-plan.pid') -ErrorAction SilentlyContinue)
foreach ($f in ($pidFiles | Sort-Object -Unique FullName)) {
    $claimed = (Get-Content -LiteralPath $f.FullName -ErrorAction SilentlyContinue | Select-Object -First 1)
    if (-not $claimed) { continue }
    $claimed = $claimed.Trim()
    if ($claimed -and (Get-Process -Id $claimed -ErrorAction SilentlyContinue)) { $roundLive = ('{0}({1})' -f (Split-Path -Leaf (Split-Path -Parent (Split-Path -Parent $f.FullName))), $claimed); break }
}

$roundNote = if ($roundLive) { $roundLive } else { 'none' }
$measure = 'free={0} GiB commit_headroom={1} GiB models=[{2}] round_pid=[{3}]' -f $freeGiB, $commitHeadroomGiB, ($models -join ','), $roundNote
$reasons = @()
if ($freeGiB -lt $MinFreeGiB) { $reasons += ('free physical {0} GiB is under the {1} GiB gate' -f $freeGiB, $MinFreeGiB) }
if ($commitHeadroomGiB -lt $MinCommitGiB) { $reasons += ('commit headroom {0} GiB is under the {1} GiB gate' -f $commitHeadroomGiB, $MinCommitGiB) }
if ($models.Count) { $reasons += ('a model server is resident: {0}' -f ($models -join ', ')) }
if ($roundLive) { $reasons += ('a round already holds the driver pid {0}' -f $roundLive) }

if ($reasons.Count) {
    Note ('skip: {0} - {1}' -f $measure, ($reasons -join '; '))
    exit 0
}
Note ('start: {0}' -f $measure)

# One row, not one row per project. `rounds.ps1 -Max N` is per project, so a launch without -Only would run a row in
# every queue it can find - the nightly job's shape, not a fifteen-minute tick's. So this picks ONE project: the next one
# in registry order (after the one last used) that has a pending row, read through plan-loop's own plan-status.ps1 so the
# count is the driver's. The rotation is remembered in logs/fleet-round-state.json.
$stateFile = Join-Path $logs 'fleet-round-state.json'
$lastName = ''
if (Test-Path -LiteralPath $stateFile) {
    try { $lastName = (Get-Content -Raw -LiteralPath $stateFile | ConvertFrom-Json).last } catch { $lastName = '' }
}
$pin = Join-Path $logs 'fleet-round-next.txt'
if (-not $Only.Count -and (Test-Path -LiteralPath $pin)) {
    # A hand-pinned next project, consumed by the launch that uses it. Measured 2026-12-13: rotation reaches a given
    # queue every few hours, and a row queued to fix a red trunk should not wait that long; `powershell tools\fleet-round.ps1
    # -Only iimage` cannot be used for this because it runs immediately, while the point is to let the scheduled launch
    # own the round (one worker at a time, behind the gates).
    $pinned = (Get-Content -LiteralPath $pin -ErrorAction SilentlyContinue | Select-Object -First 1).Trim()
    if ($pinned) {
        $Only = @($pinned)
        if (-not $CheckOnly) { Remove-Item -LiteralPath $pin -ErrorAction SilentlyContinue }
        Note ('pinned: {0} (from {1}{2})' -f $pinned, (Split-Path -Leaf $pin), $(if ($CheckOnly) { ', not consumed by a check run' } else { '' }))
    }
}
if (-not $Only.Count) {
    $names = @(); $paths = @{}
    try {
        $projects = @((Get-Content -Raw -LiteralPath (Join-Path $Here 'devloop.json') | ConvertFrom-Json).projects |
            Where-Object { $_.name -ne 'zimage-scenes' })
        foreach ($p in $projects) { $names += $p.name; $paths[$p.name] = $p.path }
    } catch { Note ('skip: devloop.json could not be read - ' + $_.Exception.Message); exit 0 }
    $start = 0
    if ($lastName) {
        $at = [array]::IndexOf($names, $lastName)
        if ($at -ge 0) { $start = $at + 1 }
    }
    $picked = $null
    for ($i = 0; $i -lt $names.Count -and $i -lt $Candidates; $i++) {
        $name = $names[(($start + $i) % $names.Count)]
        $path = $paths[$name]
        if (-not $path) { continue }
        $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $PlanStatus -Repo $path 2>$null
        $line = @($out | Where-Object { $_ -match '^pending ' }) | Select-Object -First 1
        if ($line -match '^pending (\d+)' -and [int]$Matches[1] -gt 0) { $picked = $name; break }
    }
    if (-not $picked) {
        Note ('skip: none of the first {0} project(s) in the rotation has a pending row' -f $Candidates)
        exit 0
    }
    $Only = @($picked)
    Note ('rotation: {0} (after {1})' -f $picked, $(if ($lastName) { $lastName } else { 'nothing' }))
    # The rotation is advanced only when a round is actually going to run. Measured 2026-12-13: -CheckOnly wrote it, so a
    # check run at 10:53 consumed iimage's turn and the 10:58 tick started first-circle instead of the row Kevin approved.
}

if ($CheckOnly) { Note ('check only: the gates passed and the next launch would run {0} (the rotation is not advanced)' -f ($Only -join ',')); exit 0 }

[System.IO.File]::WriteAllText($stateFile, ([pscustomobject]@{ last = ($Only | Select-Object -First 1); at = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss') } | ConvertTo-Json -Compress), (New-Object System.Text.UTF8Encoding($false)))
$rounds = Join-Path $Here 'tools\rounds.ps1'
$args = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', $rounds, '-Max', $Max, '-MaxPending', $MaxPending)
if ($Only.Count) { $args += @('-Only') + $Only }
$started = Get-Date
& powershell @args 2>&1 | ForEach-Object { Add-Content -LiteralPath $log -Value ('  {0}' -f $_) }
$code = $LASTEXITCODE
Note ('end: of {0} round(s), exit {1} after {2} s' -f $Max, $code, [int]((Get-Date) - $started).TotalSeconds)
exit $code
