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
    # Per-round minute budget handed to rounds.ps1, which defaults to 60 when this is not named. overnight.ps1 launches
    # this script with -Minutes 45; before this parameter existed that budget was dropped here and a medium row could hold
    # the machine for 120 minutes (measured 2026-12-14: lumen 0009-library logged "the loop's -Minutes is 60").
    [int]$Minutes = 60,
    [int]$MinFreeGiB = 9,
    [int]$MinCommitGiB = 8,
    # 0 = scan every project after the last one used. Measured 2026-12-17: with the default 6, and
    # fleet-round-state last=fc, the first six after fc were sim, tile-lab, model-pack-safety,
    # local-video-models, local-voice-models and local-llm-lab - all empty - while lumen and fc
    # waited with pending rows 7+ places back. The loop skipped every tick and never advanced
    # (last changes only when a round runs). Keep a positive value when a caller needs a bounded scan.
    [int]$Candidates = 0,
    [string[]]$Only = @(),
    [switch]$CheckOnly,
    # Print the tick's decision (skip=true/false, the review line and any unread note) without measuring the gates,
    # writing state or launching a round. Used by tools/test-fleet-round.ps1 and by a person asking what the next
    # launch would do.
    [switch]$DecisionOnly,
    [string]$Here = 'C:\Users\kevin\harness-lab',
    [string]$PlanStatus = 'C:\Users\kevin\plan-loop\scripts\plan-status.ps1',
    [string]$Gh = 'gh'
)

$ErrorActionPreference = 'Continue'
$logs = Join-Path $Here 'logs'
$log = Join-Path $logs 'fleet-round.log'

if (-not $DecisionOnly) {
    New-Item -ItemType Directory -Force -Path $logs | Out-Null

    # One runner at a time, whatever launched it. Measured 2026-12-14 00:13: a scheduled tick started while the 23:59 round
    # still held this log, and the second launcher died with 0x80070020 (ERROR_SHARING_VIOLATION) instead of refusing by
    # name - the task then reported failure for work it never attempted. A stale lock (its pid gone) is taken over.
    #
    # The holder opens the lock with FileShare.Read so its pid can be read while it lives. A holder that opened with
    # FileShare.None (the pre-fix protocol) cannot be read through the filesystem at all, so Restart Manager is asked
    # which process has the file open. Either way a live holder is named and this launch exits 0 without touching the log.
    # Whether a holder is alive is the OS's answer - can the file be opened for write? - not a pid lookup. The holder
    # opens the lock for writing with FileShare.Read, so an open holder refuses the write probe; a file whose holder
    # exited keeps its bytes but the probe opens it. Measured 2026-12-15: logs/fleet-round.lock still named pid 8004
    # from the 10:29 round, and by 10:32 that pid was Firefox - every scheduled tick from 10:44 to 15:14 then exited
    # 0 in 2 s naming "another runner holds fleet-round.lock (pid 8004)" while no round ran.
    function Test-LockHeld([string]$LockPath) {
        if (-not (Test-Path -LiteralPath $LockPath)) { return $false }
        $probe = $null
        try {
            $probe = [System.IO.File]::Open($LockPath, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Write, [System.IO.FileShare]::ReadWrite)
            return $false
        } catch {
            return $true
        } finally {
            if ($probe) { $probe.Dispose() }
        }
    }

    function Get-LockHolderPid([string]$LockPath) {
        if (-not (Test-Path -LiteralPath $LockPath)) { return 0 }
        $text = $null
        try {
            $fs = [System.IO.File]::Open($LockPath, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, [System.IO.FileShare]::ReadWrite)
            try {
                $reader = New-Object System.IO.StreamReader($fs, [System.Text.Encoding]::UTF8)
                try { $text = $reader.ReadToEnd() } finally { $reader.Dispose() }
            } finally { $fs.Dispose() }
        } catch [System.IO.IOException] {
            $text = $null
        } catch { return 0 }
        if ($null -ne $text) {
            $first = @($text -split "`r?`n")[0].Trim()
            $value = 0
            if ([int]::TryParse($first, [ref]$value) -and $value -gt 0 -and (Get-Process -Id $value -ErrorAction SilentlyContinue)) { return $value }
            return 0
        }
        try {
            if (-not ('FleetRoundLockHolder' -as [type])) {
                Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public static class FleetRoundLockHolder {
    [DllImport("rstrtmgr.dll", CharSet=CharSet.Unicode)] static extern int RmStartSession(out uint session, int flags, System.Text.StringBuilder key);
    [DllImport("rstrtmgr.dll")] static extern int RmEndSession(uint session);
    [DllImport("rstrtmgr.dll", CharSet=CharSet.Unicode)] static extern int RmRegisterResources(uint session, uint nFiles, string[] files, uint nApplications, IntPtr applications, uint nServices, string[] services);
    [DllImport("rstrtmgr.dll")] static extern int RmGetList(uint session, out uint needed, ref uint count, IntPtr infos, out uint reasons);
    public static uint[] Pids(string path) {
        uint session; var key = new System.Text.StringBuilder(64);
        if (RmStartSession(out session, 0, key) != 0) return new uint[0];
        try {
            if (RmRegisterResources(session, 1, new[] { path }, 0, IntPtr.Zero, 0, null) != 0) return new uint[0];
            uint needed = 0, count = 0, reasons;
            if (RmGetList(session, out needed, ref count, IntPtr.Zero, out reasons) != 234) return new uint[0];
            int size = 668;
            IntPtr buffer = Marshal.AllocHGlobal(size * (int)needed);
            try {
                count = needed;
                if (RmGetList(session, out needed, ref count, buffer, out reasons) != 0) return new uint[0];
                uint[] pids = new uint[count];
                for (int i = 0; i < (int)count; i++) pids[i] = (uint)Marshal.ReadInt32(buffer, i * size);
                return pids;
            } finally { Marshal.FreeHGlobal(buffer); }
        } finally { RmEndSession(session); }
    }
}
'@
            }
            foreach ($candidate in @([FleetRoundLockHolder]::Pids($LockPath))) {
                if ($candidate -gt 0 -and (Get-Process -Id $candidate -ErrorAction SilentlyContinue)) { return [int]$candidate }
            }
        } catch { }
        return 0
    }

    $lockPath = Join-Path $logs 'fleet-round.lock'
    $lockHandle = $null
    for ($attempt = 0; $attempt -lt 2; $attempt++) {
        try {
            $lockHandle = [System.IO.File]::Open($lockPath, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write, [System.IO.FileShare]::Read)
            break
        } catch [System.IO.IOException] {
            if (Test-LockHeld $lockPath) {
                $holder = Get-LockHolderPid $lockPath
                if ($holder -gt 0) {
                    Write-Output ('fleet-round: another runner holds {0} (pid {1}) - this launch does nothing' -f (Split-Path -Leaf $lockPath), $holder)
                } else {
                    Write-Output ('fleet-round: another runner holds {0} - this launch does nothing' -f (Split-Path -Leaf $lockPath))
                }
                exit 0
            }
            Remove-Item -LiteralPath $lockPath -ErrorAction SilentlyContinue
        } catch {
            Write-Output ('fleet-round: could not acquire {0}: {1} - this launch does nothing' -f (Split-Path -Leaf $lockPath), $_.Exception.Message)
            exit 0
        }
    }
    if (-not $lockHandle) {
        Write-Output ('fleet-round: another runner holds {0} - this launch does nothing' -f (Split-Path -Leaf $lockPath))
        exit 0
    }
    $bytes = [System.Text.Encoding]::UTF8.GetBytes("$PID")
    $lockHandle.Write($bytes, 0, $bytes.Length)
    $lockHandle.Flush()
}

function Note([string]$m) {
    if ($DecisionOnly) {
        Write-Output $m
        return
    }
    Add-Content -LiteralPath $log -Value ('{0}  {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $m)
    Write-Output $m
}

function GiB([double]$bytes) { [math]::Round($bytes / 1GB, 2) }

# A row an open pull request already holds is not claimed again. Measured 2026-12-13, four times: first-circle's
# m2-aim-missiles was taken at 11:28, 12:28, 13:59 and 15:58, each round spending 8-9 of its 45 minutes to end at
# 'union refused: m2-aim-missiles - git failed the merge and no path conflicts' while PR #1 held the same work.
# plan-status names the row the driver would claim on its 'next: <id>' line; gh's open headRefNames say which branches
# already wait. The comparison is conservative: an unread list (gh missing, exit non-zero, an unparseable answer or a
# repository not on GitHub) runs the round exactly as before, so a network failure cannot freeze a queue.
function Get-PlanStatusInfo([string]$Script, [string]$RepoPath) {
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $out = @(& powershell -NoProfile -ExecutionPolicy Bypass -File $Script -Repo $RepoPath 2>$null)
    } finally { $ErrorActionPreference = $previous }
    $pending = -1
    $line = @($out | Where-Object { $_ -match '^pending (\d+)' }) | Select-Object -First 1
    if ($line -match '^pending (\d+)') { $pending = [int]$Matches[1] }
    $nextLine = @($out | Where-Object { $_ -match '^next:\s+' }) | Select-Object -First 1
    $next = ''
    if ($nextLine -match '^next:\s+([^\s(]+)' -and $Matches[1] -ne 'nothing') { $next = $Matches[1] }
    return [pscustomobject]@{ pending = $pending; next = $next; text = (($out | ForEach-Object { "$_" }) -join "`n") }
}

function Get-OpenPrs([string]$RepoPath, [string]$GhCommand) {
    $result = [pscustomobject]@{ ok = $false; reason = ''; slug = ''; list = @() }
    $url = ''
    try { $url = ((& git -C $RepoPath remote get-url origin 2>$null) | Select-Object -First 1) } catch { $url = '' }
    if (-not $url) { $result.reason = 'no origin remote'; return $result }
    if ($url -notmatch 'github\.com[:/]([^/]+)/([^/.]+?)(\.git)?$') { $result.reason = ('origin is not a GitHub repository: {0}' -f $url); return $result }
    $result.slug = '{0}/{1}' -f $Matches[1], $Matches[2]
    if (-not (Get-Command -Name $GhCommand -CommandType Application -ErrorAction SilentlyContinue)) {
        $result.reason = ('gh missing ({0})' -f $GhCommand)
        return $result
    }
    $raw = ''
    $code = 1
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $raw = (@(& $GhCommand pr list --repo $result.slug --state open --json number,headRefName 2>$null) | Out-String)
        $code = $LASTEXITCODE
    } catch {
        $result.reason = ('gh failed: {0}' -f $_.Exception.Message)
        return $result
    } finally { $ErrorActionPreference = $previous }
    if ($code -ne 0) { $result.reason = ('gh exit {0}' -f $code); return $result }
    if (-not $raw.Trim()) { $result.reason = 'gh gave an empty answer'; return $result }
    try { $result.list = @($raw | ConvertFrom-Json) } catch { $result.reason = ('gh answer could not be parsed: {0}' -f $_.Exception.Message); return $result }
    $result.ok = $true
    return $result
}

function Get-PrDecision([string]$Name, [string]$RepoPath, [string]$NextRow, [string]$GhCommand) {
    $d = [pscustomobject]@{ skip = $false; line = ''; unread = $false; unreadLine = ''; row = $NextRow }
    if (-not $NextRow) { return $d }
    $prs = Get-OpenPrs $RepoPath $GhCommand
    if (-not $prs.ok) {
        $d.unread = $true
        $d.unreadLine = ('prs: unread - {0} open pull requests could not be read ({1}); running the round as before' -f $Name, $prs.reason)
        return $d
    }
    $hit = @($prs.list | Where-Object { "$($_.headRefName)" -eq ('plan/' + $NextRow) } | Select-Object -First 1)
    if ($hit.Count) {
        $d.skip = $true
        $d.line = ('review: {0} awaits pull request #{1}' -f $NextRow, $hit[0].number)
    }
    return $d
}

if (-not $DecisionOnly) {
    $os = Get-CimInstance Win32_OperatingSystem
    $freeGiB = GiB ($os.FreePhysicalMemory * 1KB)
    $perf = Get-CimInstance Win32_PerfRawData_PerfOS_Memory
    $commitHeadroomGiB = GiB ([double]$perf.CommitLimit - [double]$perf.CommittedBytes)
} else {
    $freeGiB = 0; $commitHeadroomGiB = 0
}

if (-not $DecisionOnly) {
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
}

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
        if (-not $CheckOnly -and -not $DecisionOnly) { Remove-Item -LiteralPath $pin -ErrorAction SilentlyContinue }
        Note ('pinned: {0} (from {1}{2})' -f $pinned, (Split-Path -Leaf $pin), $(if ($CheckOnly -or $DecisionOnly) { ', not consumed by a check run' } else { '' }))
    }
}

$names = @(); $paths = @{}; $noRounds = @(); $registryOk = $false; $registryErr = ''
try {
    $spec = Get-Content -Raw -LiteralPath (Join-Path $Here 'devloop.json') | ConvertFrom-Json
    $projects = @($spec.projects)
    if ($null -ne $spec.noRounds) { $noRounds = @($spec.noRounds | ForEach-Object { "$_".Trim() } | Where-Object { $_ }) }
    foreach ($p in $projects) {
        $paths["$($p.name)"] = "$($p.path)"
        if ("$($p.name)" -ne 'zimage-scenes') { $names += "$($p.name)" }
    }
    $registryOk = $true
} catch { $registryErr = $_.Exception.Message }

# Same rule as rounds.ps1's Test-Frozen: a project whose path sits under a devloop noRounds prefix is frozen
# evidence, read-only by rule. Skipping it here means the rotation does not spend a tick on a project rounds.ps1
# would refuse anyway (measured 2026-12-19 06:59: diagram-bench took a tick and the next claimable row waited a
# full rotation).
function Test-Frozen([string]$Path) {
    foreach ($prefix in $noRounds) {
        if ("$prefix".Trim() -and $Path.StartsWith("$prefix", [System.StringComparison]::OrdinalIgnoreCase)) { return $true }
    }
    return $false
}

$decision = [pscustomobject]@{ skip = $false; line = ''; unread = $false; unreadLine = ''; row = '' }
$unreadNoted = $false

if (-not $Only.Count) {
    if (-not $registryOk) { Note ('skip: devloop.json could not be read - ' + $registryErr); exit 0 }
    $start = 0
    if ($lastName) {
        $at = [array]::IndexOf($names, $lastName)
        if ($at -ge 0) { $start = $at + 1 }
    }
    $picked = $null
    $heldLines = @()
    $frozenLines = @()
    $limit = if ($Candidates -gt 0 -and $Candidates -lt $names.Count) { $Candidates } else { $names.Count }
    for ($i = 0; $i -lt $limit; $i++) {
        $name = $names[(($start + $i) % $names.Count)]
        $path = $paths[$name]
        if (-not $path) { continue }
        if (Test-Frozen $path) {
            $frozenLine = ('skip project {0}: frozen evidence tree under devloop noRounds - the rotation looks at the next project' -f $name)
            $frozenLines += $frozenLine
            Note $frozenLine
            continue
        }
        $info = Get-PlanStatusInfo $PlanStatus $path
        if (-not ($info.pending -gt 0)) { continue }
        $candidate = Get-PrDecision $name $path $info.next $Gh
        if ($candidate.unread) { Note $candidate.unreadLine; $unreadNoted = $true }
        if ($candidate.skip) {
            $heldLines += $candidate.line
            Note ('skip project {0}: {1} - the rotation looks at the next project' -f $name, $candidate.line)
            continue
        }
        $picked = $name
        $decision = $candidate
        break
    }
    if (-not $picked) {
        $skipReasons = @($heldLines) + @($frozenLines)
        if ($skipReasons.Count) {
            Note ('skip=true: no row is taken - {0}' -f ($skipReasons -join '; '))
            if ($DecisionOnly) {
                Write-Output 'skip=true'
                foreach ($l in $skipReasons) { Write-Output $l }
            }
            exit 0
        }
        $scope = if ($Candidates -gt 0 -and $Candidates -lt $names.Count) { 'first {0} project(s)' -f $Candidates } else { '{0} project(s)' -f $names.Count }
        Note ('skip: none of the {0} in the rotation has a pending row' -f $scope)
        if ($DecisionOnly) { Write-Output 'skip=true' }
        exit 0
    }
    $Only = @($picked)
    Note ('rotation: {0} (after {1})' -f $picked, $(if ($lastName) { $lastName } else { 'nothing' }))
    # The rotation is advanced only when a round is actually going to run. Measured 2026-12-13: -CheckOnly wrote it, so a
    # check run at 10:53 consumed iimage's turn and the 10:58 tick started first-circle instead of the row Kevin approved.
} else {
    # -Only or a pin picks the project directly; the pull-request check still applies to its next row.
    $name = $Only[0]
    $path = if ($paths.ContainsKey($name)) { $paths[$name] } else { '' }
    if (-not $path) {
        $reason = if (-not $registryOk) { 'devloop.json could not be read: ' + $registryErr } else { 'not named in devloop.json' }
        $decision = [pscustomobject]@{ skip = $false; line = ''; unread = $true; unreadLine = ('prs: unread - {0} open pull requests could not be read ({1}); running the round as before' -f $name, $reason); row = '' }
    } elseif (Test-Frozen $path) {
        $decision = [pscustomobject]@{ skip = $true; line = ('project {0} is frozen evidence (under devloop noRounds)' -f $name); unread = $false; unreadLine = ''; row = '' }
    } else {
        $info = Get-PlanStatusInfo $PlanStatus $path
        $decision = Get-PrDecision $name $path $info.next $Gh
    }
}

if ($decision.skip) {
    if ($DecisionOnly) {
        Write-Output 'skip=true'
        Write-Output $decision.line
        exit 0
    }
    Note ('skip=true: {0} - no round is launched' -f $decision.line)
    exit 0
}
if ($decision.unread -and -not $unreadNoted) {
    if ($DecisionOnly) { Write-Output $decision.unreadLine } else { Note $decision.unreadLine }
}
if ($DecisionOnly) {
    Write-Output 'skip=false'
    exit 0
}

if ($CheckOnly) { Note ('check only: the gates passed and the next launch would run {0} (the rotation is not advanced)' -f ($Only -join ',')); exit 0 }

[System.IO.File]::WriteAllText($stateFile, ([pscustomobject]@{ last = ($Only | Select-Object -First 1); at = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss') } | ConvertTo-Json -Compress), (New-Object System.Text.UTF8Encoding($false)))
$rounds = Join-Path $Here 'tools\rounds.ps1'
$args = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', $rounds, '-Max', $Max, '-MaxPending', $MaxPending, '-Minutes', $Minutes)
if ($Only.Count) { $args += @('-Only') + $Only }
$started = Get-Date
& powershell @args 2>&1 | ForEach-Object { Add-Content -LiteralPath $log -Value ('  {0}' -f $_) }
$code = $LASTEXITCODE
Note ('end: of {0} round(s), exit {1} after {2} s' -f $Max, $code, [int]((Get-Date) - $started).TotalSeconds)
exit $code
