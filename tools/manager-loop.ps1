# The manager loop: one unattended management cycle at a time, then a sleep.
#
# Built 2026-12-03 because the management layer was a chat: the workers ran without a person (rounds.ps1, run-plan.ps1)
# but the judgement between rounds - is this block a checker defect, what to queue, is a held pull request sound - only
# moved when Kevin typed "keep going". This loop spawns that judgement as a session, under the policy in
# docs/MANAGER-CYCLE.md, and stops it at a budget.
#
# Rewritten 2026-12-13 from the copy that had been running out of %TEMP%\omp-scratch since 12-03, which had gone stale in
# three measured ways: it called C:\Users\kevin\iimage\scripts\plan-status.ps1, a path the 12-09 extraction emptied (the
# engine is plan-loop now), it looked at iimage and fc only, and its "nothing to manage" test read those two pending
# counts - so with 31 rows queued in harness-lab and 6 blocked in fc it would have decided there was nothing to do. It
# also lived nowhere anyone would find it after a reboot.
#
#   powershell -NoProfile -File tools\manager-loop.ps1 -DryRun                 # measure, decide, spawn nothing
#   powershell -NoProfile -File tools\manager-loop.ps1 -Cycles 1 -Minutes 10    # one bounded cycle
#
# The lock is logs/manager.pid - distinct from the HTTP service's %LOCALAPPDATA%\omp\manager.pid, which is a different
# process with a different job; sharing one name once meant a running service refused every cycle.

param(
    [int]$Cycles = 3,
    [int]$Minutes = 20,
    [int]$SleepSec = 900,
    [switch]$DryRun,
    [switch]$Force,
    [string]$Repo = 'C:\Users\kevin\harness-lab',
    [string]$OmpPath = 'C:\Users\kevin\.local\bin\omp.exe',
    [string]$Registry = 'C:\Users\kevin\harness-lab\devloop.json',
    [string]$PlanStatus = 'C:\Users\kevin\plan-loop\scripts\plan-status.ps1',
    [string]$Gh = 'gh',
    [string]$Python = 'python'
)

$ErrorActionPreference = 'Continue'
$here = $PSScriptRoot
$logs = [System.IO.Path]::GetFullPath((Join-Path $here '..\logs'))
New-Item -ItemType Directory -Force -Path $logs | Out-Null
$lock = Join-Path $logs 'manager.pid'
$log = Join-Path $logs 'manager-loop.log'

function Note([string]$m) {
    $line = '{0}  {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $m
    Add-Content -LiteralPath $log -Value $line
    Write-Output $m
}

function Invoke-Memo([hashtable]$Request) {
    # The memo policy lives in tools/manager.py (memo_skip/memo_write) so its selftest proves it and this script does
    # not re-decide it inline. One JSON request file in, one JSON answer out; a helper that cannot answer is logged
    # rather than silently treated as a skip.
    $managerPy = Join-Path $here 'manager.py'
    $reqPath = Join-Path $logs ('manager-memo-{0}-{1}.json' -f $PID, (Get-Random))
    try {
        [System.IO.File]::WriteAllText($reqPath, ($Request | ConvertTo-Json -Compress -Depth 6), (New-Object System.Text.UTF8Encoding($false)))
        $raw = (@(& $Python $managerPy --memo $reqPath 2>$null) | Out-String).Trim()
        if (-not $raw) {
            Note ("memo: the helper at {0} gave no answer (exit {1})" -f $managerPy, $LASTEXITCODE)
            return $null
        }
        return ($raw | ConvertFrom-Json)
    } catch {
        Note ("memo: the helper could not be read - {0}" -f $_.Exception.Message)
        return $null
    } finally {
        Remove-Item -LiteralPath $reqPath -Force -ErrorAction SilentlyContinue
    }
}

function Invoke-ControlDrain([string]$RepoPath) {
    # Phase 2 of the Fleet Control plan: queued room messages and unanswered question answers become committed,
    # audited docs/reviews comments. manager.py owns the policy (the same comment() verb, idempotent, and a live
    # round keeps the receipt queued with its reason); the loop only runs the pass and records what it acted on.
    $managerPy = Join-Path $here 'manager.py'
    try {
        $raw = (@(& $Python $managerPy --drain-control $RepoPath 2>$null) | Out-String).Trim()
        if (-not $raw) { return $null }
        return ($raw | ConvertFrom-Json)
    } catch {
        Note ("control: drain failed for {0} - {1}" -f $RepoPath, $_.Exception.Message)
        return $null
    }
}

function Get-Fleet {
    # The registry is the list the driver runs from; a repository it names is measured through the engine that owns the
    # ledger, so the manager's numbers and the driver's cannot disagree.
    $state = @()
    try { $projects = @(Get-Content -Raw -LiteralPath $Registry | ConvertFrom-Json).projects }
    catch { Note ("measure: the registry %s could not be read - %s" -f $Registry, $_.Exception.Message); return $state }
    foreach ($p in $projects) {
        $pending = -1; $blocked = -1; $blockedRows = @()
        if (-not (Test-Path -LiteralPath $p.path)) {
            $state += [pscustomobject]@{ name = $p.name; path = $p.path; pending = -1; blocked = -1; blocked_rows = @() }
            continue
        }
        try {
            $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $PlanStatus -Repo $p.path 2>$null
            $line = @($out | Where-Object { $_ -match '^pending ' }) | Select-Object -First 1
            if ($line -match '^pending (\d+) \| running (\d+) \| done (\d+) \| blocked (\d+)') {
                $pending = [int]$Matches[1]; $blocked = [int]$Matches[4]
            }
            # The ledger names each blocked row id (`blocked: <row> - <why>`); the manager memo keys a block by the
            # row, not just the repository's count (architecture review 2026-12-17).
            foreach ($bl in @($out | Where-Object { "$_" -match '^blocked:\s+' })) {
                if ("$bl" -match '^blocked:\s+(\S+)') { $blockedRows += $Matches[1] }
            }
        } catch { }
        $state += [pscustomobject]@{ name = $p.name; path = $p.path; pending = $pending; blocked = $blocked; blocked_rows = $blockedRows }
    }
    return $state
}

function Get-HeldPrs($state) {
    # A held PR (needs-human) is the one thing the manager may merge, so failing to read a repository is reported rather
    # than counted as none. An open plan/* PR that is not held is a review: the worker has finished and the branch is
    # waiting to be read, but counting it grants no merge authority - that stays with needs-human and the contract.
    $held = @(); $review = @(); $unreadable = @()
    foreach ($p in $state) {
        $url = ''
        try { $url = (& git -C $p.path remote get-url origin 2>$null) } catch { }
        if (-not $url -or $url -notmatch 'github\.com[:/]([^/]+)/([^/.]+?)(\.git)?$') { continue }
        $slug = '{0}/{1}' -f $Matches[1], $Matches[2]
        $raw = ''
        try { $raw = (& $Gh pr list --repo $slug --state open --json number,title,labels,headRefName,headRefOid 2>$null | Out-String) } catch { }
        if (-not $raw.Trim()) { $unreadable += $slug; continue }
        # PowerShell 5.1's ConvertFrom-Json emits a JSON array as ONE object; wrapping it in @() leaves a nested
        # Object[] as the single $pr, which member-enumerates labels/number/title across two PRs (measured 2026-12-14:
        # lumen's two plan PRs counted as review=1 and the brief printed '#System.Object[]'). Unwrap one level.
        try { $list = @($raw | ConvertFrom-Json | ForEach-Object { $_ }) } catch { $unreadable += $slug; continue }
        foreach ($pr in $list) {
            $names = @($pr.labels | ForEach-Object { "$($_.name)" })
            if ($names -contains 'needs-human') {
                $held += [pscustomobject]@{ repo = $p.name; slug = $slug; number = $pr.number; head = "$($pr.headRefOid)"; title = $pr.title }
            } elseif ("$($pr.headRefName)" -match '^plan/') {
                $review += [pscustomobject]@{ repo = $p.name; slug = $slug; number = $pr.number; head = "$($pr.headRefOid)"; title = $pr.title; branch = "$($pr.headRefName)" }
            }
        }
    }
    return @{ held = $held; review = $review; unreadable = $unreadable }
}

function Format-Fleet($state) {
    ($state | ForEach-Object {
        if ($_.pending -lt 0) { '  {0,-26} unreadable' -f $_.name }
        else { '  {0,-26} pending {1,3}  blocked {2,2}' -f $_.name, $_.pending, $_.blocked }
    }) -join "`n"
}

if (Test-Path -LiteralPath $lock) {
    $held = (Get-Content -LiteralPath $lock -ErrorAction SilentlyContinue | Select-Object -First 1).Trim()
    if ($held -and (Get-Process -Id $held -ErrorAction SilentlyContinue)) {
        # The refusing process names itself and its parent: measured 2026-12-13, a second launch appeared a minute after the
        # scheduled one and the log could not say what started it.
        $parent = ''
        try {
            $me = Get-CimInstance Win32_Process -Filter ("ProcessId={0}" -f $PID) -ErrorAction Stop
            $parent = 'parent={0} ({1})' -f $me.ParentProcessId, ((Get-CimInstance Win32_Process -Filter ("ProcessId={0}" -f $me.ParentProcessId) -ErrorAction SilentlyContinue).Name)
        } catch { $parent = 'parent=unknown' }
        Note ("manager: refused - pid {0} already holds the lock ({1}); this launch was pid {2}, {3}" -f $held, $lock, $PID, $parent)
        exit 1
    }
}
Set-Content -LiteralPath $lock -Value $PID -Encoding ASCII
Note ("manager: start, {0} cycle(s) of {1} min, {2} s apart{3}" -f $Cycles, $Minutes, $SleepSec, $(if ($DryRun) { ', dry run' } else { '' }))

try {
    for ($cycle = 1; $cycle -le $Cycles; $cycle++) {
        $state = Get-Fleet | Where-Object { $_.name -ne 'zimage-scenes' }
        if (-not $DryRun) {
            foreach ($s in $state) {
                if (-not $s.path -or -not (Test-Path -LiteralPath $s.path)) { continue }
                $drained = Invoke-ControlDrain $s.path
                if ($drained -and (([int]$drained.acted + [int]$drained.refused) -gt 0 -or [int]$drained.queued -gt 0)) {
                    Note ("cycle {0}: control {1}: acted={2} refused={3} queued={4}" -f $cycle, $s.name, $drained.acted, $drained.refused, $drained.queued)
                }
            }
        }
        $prs = Get-HeldPrs $state
        $blocked = @($state | Where-Object { $_.blocked -gt 0 })
        $empty = @($state | Where-Object { $_.pending -eq 0 })
        $unreadable = @($state | Where-Object { $_.pending -lt 0 })
        # The memo signature is built by manager.py (memo_signature): PR entries carry repo, number and head SHA, blocks
        # carry repo and row id, and nightly failures come from each repository's logs/nightly.log triaged there. The
        # loop passes what it measured rather than assembling a count-only string.
        $blockedEntries = @()
        foreach ($b in $blocked) {
            if ($b.blocked_rows -and @($b.blocked_rows).Count) {
                foreach ($row in @($b.blocked_rows)) { $blockedEntries += @{ repo = $b.name; row = "$row" } }
            } else {
                # A count the ledger printed no row id for still changes the signature when it changes.
                for ($i = 1; $i -le [int]$b.blocked; $i++) { $blockedEntries += @{ repo = $b.name; row = "?$i" } }
            }
        }
        $nightlyLogs = @()
        foreach ($s in $state) {
            if ($s.path) { $nightlyLogs += @{ repo = $s.name; path = (Join-Path $s.path 'logs\nightly.log') } }
        }
        $sigAnswer = Invoke-Memo @{
            op = 'signature'
            held = @($prs.held | ForEach-Object { @{ repo = $_.repo; number = $_.number; head = $_.head } })
            review = @($prs.review | ForEach-Object { @{ repo = $_.repo; number = $_.number; head = $_.head } })
            blocked = $blockedEntries
            nightly_logs = $nightlyLogs
            empty = @($empty | ForEach-Object { $_.name })
        }
        $signature = if ($sigAnswer -and $sigAnswer.signature) { "$($sigAnswer.signature)" } else { '' }
        $nightlyCount = if ($sigAnswer -and $null -ne $sigAnswer.nightly) { [int]$sigAnswer.nightly } else { 0 }
        # Nothing to manage means: no held PR, no plan PR awaiting review, no block to judge, no nightly failure to
        # triage, and no queue that has run dry. A block is always worth a look - that is the checker-defect judgement -
        # and an empty queue is what the manager exists to refill.
        $nothing = ($prs.held.Count -eq 0 -and $prs.review.Count -eq 0 -and $blocked.Count -eq 0 -and $empty.Count -eq 0 -and $nightlyCount -eq 0)
        $summary = ('held={0} review={1} blocked_repos={2} empty_queues={3} nightly_failures={4} unreadable={5}' -f $prs.held.Count, $prs.review.Count, $blocked.Count, $empty.Count, $nightlyCount, $unreadable.Count)
        # A scheduler runs this every fifteen minutes, so "something" has to mean "something new": the same held PR, the
        # same review PR, the same block, the same nightly failure and the same dry queue are what the last session
        # already reasoned about, and re-spending a session on them is the way an unattended loop turns into a bill.
        # The signature (from manager.py memo_signature) is what the last cycle saw; -Force overrides.
        $memoPath = Join-Path $logs 'manager-last.json'
        $memo = $null
        if (Test-Path -LiteralPath $memoPath) {
            try { $memo = Get-Content -Raw -LiteralPath $memoPath | ConvertFrom-Json } catch { $memo = $null }
        }
        Note ("cycle {0}: {1}" -f $cycle, $summary)
        if ($nothing) {
            Note ("cycle {0}: nothing to manage ({1}) - no session spent" -f $cycle, $summary)
            if ($cycle -lt $Cycles -and -not $DryRun) { Start-Sleep -Seconds $SleepSec }
            continue
        }
        if (-not $Force) {
            $skipAnswer = Invoke-Memo @{
                op = 'skip'; signature = $signature; memo = $memo
                cut_recorded = $(if ($memo) { [bool]$memo.cut_recorded } else { $false })
            }
            if ($skipAnswer -and $skipAnswer.skip) {
                Note ("cycle {0}: {1}" -f $cycle, $skipAnswer.answer)
                if ($cycle -lt $Cycles -and -not $DryRun) { Start-Sleep -Seconds $SleepSec }
                continue
            }
        }
        if ($prs.unreadable.Count) {
            Note ("cycle {0}: `gh` could not list {1} - a held PR there is not counted ({2})" -f $cycle, $prs.unreadable.Count, ($prs.unreadable -join ', '))
        }

        $stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
        $brief = Join-Path $logs ("manager-brief-{0}.md" -f $stamp)
        $heldList = if ($prs.held.Count) { ($prs.held | ForEach-Object { '#{0} {1} ({2})' -f $_.number, $_.title, $_.slug }) -join '; ' } else { 'none' }
        $reviewList = if ($prs.review.Count) { ($prs.review | ForEach-Object { '#{0} {1} ({2})' -f $_.number, $_.title, $_.slug }) -join '; ' } else { 'none' }
        $fleetText = Format-Fleet $state
        $blockedText = if ($blocked.Count) { ($blocked | ForEach-Object { '  {0}: {1} blocked' -f $_.name, $_.blocked }) -join "`n" } else { '  none' }
        $text = @"
You are the unattended manager for ONE cycle of a fleet that runs without a person.

READ FIRST: C:\Users\kevin\harness-lab\docs\MANAGER-CYCLE.md - it is your contract: what you may decide alone, what is
forbidden without Kevin, the stop conditions, and the requirement that a question becomes a line in
docs/QUESTIONS-<date>.md rather than a reason to stop. Also read C:\Users\kevin\harness-lab\docs\LOOP-MANAGEMENT.md and the
newest docs/STATE-*.md before acting.

THIS CYCLE: $cycle of $Cycles. Wall budget: **$Minutes minutes** - stop and write the note when it is spent, even mid-task.

WHAT IS TRUE RIGHT NOW (the loop measured this, do not re-derive it):
- held pull requests (needs-human): $heldList
- plan pull requests awaiting review (not held): $reviewList
- the fleet (from devloop.json, each count read through plan-loop's plan-status.ps1):
$fleetText
- repositories with blocked rows:
$blockedText

WHAT TO DO: exactly one cycle, in this order of value:
1. A held pull request whose body shows both `Gate result: exit 0` and `Acceptance result: exit 0`, that changes no
   visibility, licence or AGENTS.md -> review it, record the approval at the PR head's approval identity
   (`python tools/manager.py --approve-merge <repo> --pr <n> --head <sha> --text <who>`, keyed to
   `<repo>#<number>@<head>`), check it with `python tools/manager.py --check-merge-approval <repo> --pr <n> --head
   <sha>` which refuses a drifted head by naming both the approved and current identities, and only then merge it and
   record what you checked. A release version bump written by
   the driver IS allowed (Kevin's word, 2026-12-14) when the bump matches the version rule (minor for a feature, patch
   for a fix) and every surface agrees (Cargo.toml, Cargo.lock, README.md, version.py): name the old and new version in
   the note. Anything else held: leave it and say why in the note. A plan pull request awaiting review (not held) is for
   reading and reporting only: record what it changes and whether a person's merge call is needed; do not merge a
   non-held PR. A CONFLICTING PR is not merged and not closed - report it.
2. A blocked row the evidence proves is a CHECKER defect (the same command passes where the worktree fails; a transient
   network answer; an extractor that lost flags) -> fix it with a test, in the smallest commit.
3. Otherwise: check whether the fleet can actually CLAIM anything before calling the queues healthy. "Pending" is not
   "claimable": read plan-status.ps1's `next:` line and run
   `powershell -NoProfile -File C:\Users\kevin\plan-loop\scripts\run-plan.ps1 -Repo <path> -Preflight -DryRun` for any
   project whose head row looks like prose. The verdicts mean (run-plan.ps1:2779-2784): `released` = the acceptance
   command exits non-zero at the base commit, so the failure it names is real and the row is claimable; `refused` = the
   command exits 0 at base, so the gate cannot tell fixed from unfixed; `unclassified` = the acceptance names no
   runnable command, or names one that is not at the base commit. A `released` head row is healthy - do not block it.
   When the head row of a queue is `refused` or `unclassified` the loop bounces on it: queue ONE small repair row whose
   acceptance is a runnable check (the head row's spec must name a command that exists and fails at base) and block the
   head row with the measured verdict
   in its note (`bun C:\Users\kevin\plan-loop\scripts\plan-state.ts set --repo <path> --row <id> --status blocked
   --note "<verdict and the command it named>"`) so the claim order moves to the next row. One repair per cycle is
   enough; record the verdict in the note. Queue 1-3 fresh rows from the fleet's record only when no repair is needed.
Do not start a worker round: rounds.ps1 owns that. Do not start or restart tools/overnight.ps1 either: a state note that
says a loop is running is a fact to read, not an instruction to relaunch it - the loop is single-instance and a second
launch only prints "already running" (a cycle session relaunched it twice on 2026-12-14). Do not publish, release, or
delete work you did not create.

STEERING YOU CAN LEAVE BEHIND: `python tools/manager.py --say <repo> --text "<one judgement>" [--row <id>]` writes a
comment under docs/reviews (committed, audited, idempotent) that the next reader and the next cycle see. Use it when the
thing you learned is guidance rather than a row.

FINISH by writing C:\Users\kevin\harness-lab\docs\MANAGER-CYCLE-$(Get-Date -Format 'yyyy-MM-dd').md with: the measurements
you read, what you decided, what you merged or fixed (with commits), what you left for Kevin and why. Then stop.
APPEND a section of at most 40 lines: every later cycle reads prior sections, and the date file reached 232 KB on
2026-12-13 and 122 KB by 09:30 on 2026-12-14. When the date file is over 60 KB, write your section to
MANAGER-CYCLE-$(Get-Date -Format 'yyyy-MM-dd')-part2.md (then -part3.md) instead of appending, and read only that
file's own section if it exists.
"@
        [System.IO.File]::WriteAllText($brief, $text, (New-Object System.Text.UTF8Encoding($false)))
        Note ("cycle {0}: session starting ({1}) - brief {2}" -f $cycle, $summary, (Split-Path -Leaf $brief))
        if ($DryRun) {
            Note ("cycle {0}: dry run - the brief is written and no session was started" -f $cycle)
            break
        }

        $sessions = Join-Path $logs 'manager-sessions'
        New-Item -ItemType Directory -Force -Path $sessions | Out-Null
        $outLog = Join-Path $logs ("manager-{0}.out" -f $stamp)
        $startedAt = Get-Date
        $proc = $null
        try {
            $proc = Start-Process -FilePath $OmpPath -ArgumentList @('--cwd', $Repo, '--thinking', 'high', "@$brief", '--session-dir', $sessions) -PassThru -WindowStyle Hidden -RedirectStandardOutput $outLog -RedirectStandardError "$outLog.err"
        } catch {
            Note ("cycle {0}: the session could not start - {1}" -f $cycle, $_.Exception.Message)
            continue
        }
        $limitMs = [int]($Minutes) * 60 * 1000
        $code = $null
        if ($proc.WaitForExit($limitMs) -or $proc.HasExited) {
            # ExitCode reads empty until Refresh() after a WaitForExit(ms) that timed out rather than the child exiting:
            # measured 2026-12-13, the first real cycle logged 'session exited  - output ...' with the code missing.
            $proc.Refresh()
            $code = $proc.ExitCode
            Note ("cycle {0}: session exited {1} - output {2}" -f $cycle, $code, (Split-Path -Leaf $outLog))
        } else {
            try { Stop-Process -Id $proc.Id -Force -ErrorAction Stop; Note ("cycle {0}: cut at the {1}-minute budget" -f $cycle, $Minutes) }
            catch { Note ("cycle {0}: budget spent and the session could not be stopped - {1}" -f $cycle, $_.Exception.Message) }
        }
        # The memo policy lives in manager.py: exit 0 is memorised, and a session cut at its wall budget is memorised
        # only when it updated its cycle note inside its own window - a cut session that wrote nothing is retried.
        $endedAt = Get-Date
        $outcome = if ($null -ne $code) { [int]$code } else { 'cut' }
        $cutRecorded = $false
        $noteName = ''
        if ($outcome -eq 'cut') {
            foreach ($day in @($startedAt.ToString('yyyy-MM-dd'), $endedAt.ToString('yyyy-MM-dd')) | Sort-Object -Unique) {
                $candidate = Join-Path $Repo ('docs\MANAGER-CYCLE-{0}.md' -f $day)
                if (Test-Path -LiteralPath $candidate) {
                    $writtenAt = (Get-Item -LiteralPath $candidate).LastWriteTime
                    if ($writtenAt -ge $startedAt.AddSeconds(-2) -and $writtenAt -le $endedAt.AddSeconds(2)) {
                        $cutRecorded = $true
                        $noteName = Split-Path -Leaf $candidate
                    }
                }
            }
        }
        $recordAnswer = Invoke-Memo @{
            op = 'record'; memo_path = $memoPath; signature = $signature; exit = $outcome
            cut_recorded = $cutRecorded; brief = (Split-Path -Leaf $brief)
            at = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
        }
        if ($recordAnswer -and $recordAnswer.recorded) {
            if ($outcome -eq 'cut') {
                Note ("cycle {0}: cut session updated {1} in its window - state memorised ({2})" -f $cycle, $noteName, $recordAnswer.memo.at)
            } else {
                Note ("cycle {0}: state memorised ({1})" -f $cycle, $recordAnswer.memo.at)
            }
        } else {
            Note ("cycle {0}: outcome {1} - the state is not recorded, so the next launch retries it" -f $cycle, $outcome)
        }
        if ($cycle -lt $Cycles) { Start-Sleep -Seconds $SleepSec }
    }
} finally {
    Remove-Item -LiteralPath $lock -ErrorAction SilentlyContinue
    Note 'manager: end'
}
