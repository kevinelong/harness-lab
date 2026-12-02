# Worker dashboard: one generated HTML page for every project a loop runs in.
#
# Why generated rather than hosted: the page is only allowed to be as stale as it says it is. Each row carries the age of its heartbeat, so
# "running" is a claim with a timestamp next to it, not a badge that lies. Nothing here writes to the projects it reads.
param(
    [string]$Out = 'C:\Users\kevin\harness-lab\dashboard.html',
    # WHICH PROJECTS (2026-12-02). The list was five paths chosen by hand, and two of them (harness-lab,
    # local-llm-lab) carried no queue at all - so a page about the loops showed two rows permanently at zero while
    # the repositories that do carry rows were not on it. With no -Projects argument the list is now DISCOVERED: a
    # directory is a project when it has docs/rows, scripts/run-plan.ps1, or docs/PLAN.json. That is the loop's own
    # definition of a queue, so the page cannot miss a repository that starts one, and fc (a plan with no driver) is
    # on it for the same reason it was before - its absence from the driver is the fact worth seeing.
    [string[]]$Projects = @()
)
$ErrorActionPreference = 'Stop'

# The discovery pass. Two levels are enough for this machine's layout: C:\Users\kevin\<repo> and
# C:\Users\kevin\projects\<group>\<repo>. Names that are copies rather than projects are skipped by name, and the
# skip list says why, because a silently skipped repository is the failure this replaces.
if (-not $Projects.Count) {
    # agent-plan-loop is skipped by name: its own HEAD says 'retire: the loop lives in kevinelong/iimage', so a
    # retired prototype beside the loops that run would be a row nobody can act on.
    $skip = @('iimage-work', 'node_modules', 'target', '.git', 'AppData', 'dist', 'build', 'agent-plan-loop')
    $candidates = @()
    foreach ($dir in @('C:\Users\kevin', 'C:\Users\kevin\projects')) {
        if (-not (Test-Path -LiteralPath $dir)) { continue }
        $candidates += @(Get-ChildItem -Directory -LiteralPath $dir -ErrorAction SilentlyContinue)
        if ($dir -like '*\projects') {
            foreach ($group in $candidates | Where-Object { $_.FullName -like "$dir\*" }) {
                $candidates += @(Get-ChildItem -Directory -LiteralPath $group.FullName -ErrorAction SilentlyContinue)
            }
        }
    }
    foreach ($c in ($candidates | Sort-Object FullName -Unique)) {
        if ($skip -contains $c.Name) { continue }
        if ($c.Name -like 'iimage-master-*') { continue }
        $has = (Test-Path -LiteralPath (Join-Path $c.FullName 'docs\rows')) -or
               (Test-Path -LiteralPath (Join-Path $c.FullName 'scripts\run-plan.ps1')) -or
               (Test-Path -LiteralPath (Join-Path $c.FullName 'docs\PLAN.json'))
        if ($has) { $Projects += ('{0}|{1}' -f $c.FullName, $c.Name) }
    }
    if (-not $Projects.Count) { Write-Output 'dashboard: no project carries a queue - nothing to show'; exit 0 }
    Write-Output ("dashboard: discovered {0} project(s): {1}" -f $Projects.Count, (($Projects | ForEach-Object { ($_ -split '\|')[1] }) -join ', '))
}

function Read-Json([string]$path) {
    if (-not (Test-Path -LiteralPath $path)) { return $null }
    try { return (Get-Content -Raw -LiteralPath $path | ConvertFrom-Json) } catch { return $null }
}

function Age([datetime]$then) {
    if (-not $then) { return 'never' }
    $s = [int]((Get-Date) - $then).TotalSeconds
    if ($s -lt 90) { return "$s s" }
    if ($s -lt 5400) { return "{0:0} min" -f ($s / 60) }
    return "{0:0.0} h" -f ($s / 3600)
}

$rows = @()
foreach ($entry in $Projects) {
    $parts = $entry -split '\|'
    $root = $parts[0]; $name = if ($parts.Count -gt 1) { $parts[1] } else { Split-Path $root -Leaf }
    if (-not (Test-Path -LiteralPath $root)) { continue }

    # THE VIEW IS REGENERATED BEFORE IT IS READ (2026-12-02). docs/PLAN.json stopped being a tracked record on
    # 2026-12-01: it is a view of docs/rows plus the store, written on demand. A dashboard that reads it without
    # asking for a fresh one reports whatever the last round left behind - which is how this page sat five days old
    # and called a running loop idle. The repository's own tool is the authority for its own view, so it is asked,
    # and a refusal is printed instead of being papered over.
    $viewNote = ''
    $statusTool = Join-Path $root 'scripts\plan-status.ps1'
    # An older repository's plan-status.ps1 has no -Regenerate, and asking it prints its whole status report instead -
    # which then landed in this table's Data cell (measured 2026-12-02 on agent-plan-loop). The flag is checked for in
    # the script's own text, and only a NON-ZERO exit becomes a note, so a healthy call says nothing at all.
    if ((Test-Path -LiteralPath $statusTool) -and ((Get-Content -Raw -LiteralPath $statusTool) -match '-Regenerate')) {
        $previous = $ErrorActionPreference
        $ErrorActionPreference = 'Continue'
        try {
            $reg = @(& powershell -NoProfile -ExecutionPolicy Bypass -File $statusTool -Repo $root -Regenerate 2>&1)
            $regCode = $LASTEXITCODE
        } catch {
            $reg = @("failed - $($_.Exception.Message)"); $regCode = 1
        } finally { $ErrorActionPreference = $previous }
        if ($regCode -ne 0) {
            $firstLine = ($reg | Where-Object { "$_".Trim() } | Select-Object -First 1)
            $viewNote = 'view: ' + ("$firstLine".Trim() -replace '&','&amp;' -replace '<','&lt;')
            if ($viewNote.Length -gt 160) { $viewNote = $viewNote.Substring(0, 157) + '...' }
        }
    }
    $viewPath = Join-Path $root 'docs\PLAN.json'
    $viewAge = if (Test-Path -LiteralPath $viewPath) { Age (Get-Item -LiteralPath $viewPath).LastWriteTime } else { 'none' }
    $viewStale = $false
    if (Test-Path -LiteralPath $viewPath) {
        $viewStale = (((Get-Date) - (Get-Item -LiteralPath $viewPath).LastWriteTime).TotalMinutes -gt 90)
    }

    $ledger = Read-Json $viewPath
    $tasks = if ($ledger) { @($ledger.tasks) } else { @() }
    $running = @($tasks | Where-Object { $_.status -eq 'running' })
    $pending = @($tasks | Where-Object { $_.status -eq 'pending' })
    $blocked = @($tasks | Where-Object { $_.status -eq 'blocked' })
    $done = @($tasks | Where-Object { $_.status -eq 'done' })
    $lastDone = if ($done.Count) { $done[-1] } else { $null }

    $hb = Read-Json (Join-Path $root 'logs\plan-heartbeat.json')
    $alive = $false; $ping = 'never'; $hbTask = ''
    if ($hb) {
        $hbTask = $hb.task
        $hbPath = Join-Path $root 'logs\plan-heartbeat.json'
        $ping = Age (Get-Item -LiteralPath $hbPath).LastWriteTime
        if ($hb.pid) { $alive = [bool](Get-Process -Id $hb.pid -ErrorAction SilentlyContinue) }
    }

    $version = ''
    $cargo = Join-Path $root 'Cargo.toml'
    if (Test-Path -LiteralPath $cargo) {
        $m = Select-String -LiteralPath $cargo -Pattern '^version\s*=\s*"([^"]+)"' | Select-Object -First 1
        if ($m) { $version = $m.Matches[0].Groups[1].Value }
    }

    $notesDir = Join-Path $root 'notes'
    $noteCount = if (Test-Path -LiteralPath $notesDir) {
        @(Get-ChildItem -LiteralPath $notesDir -File | Where-Object { $_.Name -notin @('README.md', 'INDEX.md') }).Count
    } else { 0 }

    $backlog = Join-Path $root 'docs\PLAN-BACKLOG.md'
    $parked = if (Test-Path -LiteralPath $backlog) { ([regex]::Matches((Get-Content -Raw -LiteralPath $backlog), '(?m)^### ')).Count } else { 0 }

    $head = ''
    Push-Location -LiteralPath $root
    try { $head = (& git log -1 --format='%h %s' 2>$null) -join '' } finally { Pop-Location }

    # LAST THREE DONE (2026-12-02). The generated view carries no completion time, so its order is row order and not
    # the order things finished (measured: 143 finished at 10:04, 144 at 12:05, 145 at 12:58, while the view lists
    # them by position). The store carries `finished`, so the column reads plan-state.ts dump and says so; a
    # repository with no store falls back to the view's own tail and the cell names that as the weaker source.
    $lastThree = @()
    $lastThreeSource = ''
    $stateTool = Join-Path $root 'scripts\plan-state.ts'
    if ((Test-Path -LiteralPath $stateTool) -and (Test-Path -LiteralPath (Join-Path $root 'logs\plan-state.db'))) {
        $previous = $ErrorActionPreference
        $ErrorActionPreference = 'Continue'
        try {
            $dump = (& bun $stateTool dump --repo $root 2>&1) -join "`n"
            $parsed = $dump | ConvertFrom-Json
            if ($parsed -and $parsed.rows) {
                $lastThree = @($parsed.rows.PSObject.Properties.Value |
                    Where-Object { $_.status -eq 'done' -and "$($_.finished)".Trim() } |
                    Sort-Object finished | Select-Object -Last 3 | Sort-Object finished -Descending)
                if ($lastThree.Count) { $lastThreeSource = 'store' }
            }
        } catch { } finally { $ErrorActionPreference = $previous }
    }
    if (-not $lastThree.Count -and $done.Count) {
        $lastThree = @($done | Select-Object -Last 3 | Sort-Object -Descending { $_.id } |
            ForEach-Object { [pscustomobject]@{ id = $_.id; finished = '' } })
        $lastThreeSource = 'view order'
    }

    $rows += [pscustomobject]@{
        Name     = $name
        Root     = $root
        Version  = $version
        Head     = $head
        Running  = ($running | ForEach-Object { "$($_.id) [$($_.owner)]" }) -join ', '
        Alive    = $alive
        Ping     = $ping
        Heartbeat = $hbTask
        LastDone = if ($lastDone) { $lastDone.id } else { '' }
        Pending  = $pending.Count
        Blocked  = $blocked.Count
        Done     = $done.Count
        Parked   = $parked
        Notes    = $noteCount
        Data     = $viewAge
        DataStale = $viewStale
        ViewNote = $viewNote
        LastThree = $lastThree
        LastThreeSource = $lastThreeSource
        HasPlan  = ($tasks.Count -gt 0)
    }
}

# Two checkouts of one project (fc has one under C:\Users\kevin and one under projects\fc) would otherwise appear as
# two rows with the same name; the name says which is which, and the full path is under it either way.
foreach ($group in ($rows | Group-Object Name | Where-Object { $_.Count -gt 1 })) {
    foreach ($r in $group.Group) {
        $r.Name = '{0} ({1})' -f $r.Name, ((Split-Path (Split-Path $r.Root -Parent) -Leaf))
    }
}

$css = @'
body{font:14px/1.5 -apple-system,Segoe UI,Roboto,sans-serif;background:#14161a;color:#e6e6e6;margin:24px}
h1{font-size:18px;font-weight:600;margin:0 0 4px}
.sub{color:#8b93a1;margin:0 0 20px}
table{border-collapse:collapse;width:100%}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid #2a2f38;vertical-align:top}
th{color:#8b93a1;font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.04em}
tr:hover td{background:#191c21}
.on{color:#57d38c}.off{color:#8b93a1}.stale{color:#e0b050}.bad{color:#e06c6c}
code{background:#1e2229;padding:1px 5px;border-radius:4px;font-size:12px}
a{color:#6ba7f5;text-decoration:none}a:hover{text-decoration:underline}
.small{font-size:12px;color:#8b93a1}
'@

$html = @()
$html += '<!doctype html><meta charset="utf-8"><title>Worker dashboard</title>'
$html += "<style>$css</style>"
$html += '<h1>Worker dashboard</h1>'
$html += ('<p class="sub">Generated {0}. Every "running" carries the age of its heartbeat: if the age is large, the worker is not running.</p>' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))
$html += '<table><tr><th>Project</th><th>Version</th><th>Running</th><th>Heartbeat</th><th>Data</th><th>Current task</th><th>Last done</th><th>Queue</th><th>Parked</th><th>Notes</th><th>Links</th><th>Last three done</th></tr>'
foreach ($r in $rows) {
    $state = if ($r.Alive) { '<span class="on">running</span>' } else { '<span class="off">idle</span>' }
    if ($r.Alive -and $r.Ping -match 'h$') { $state = '<span class="stale">running, stale ping</span>' }
    if (-not $r.HasPlan -and -not $r.Alive) { $state = '<span class="off">no loop</span>' }
    $links = @()
    if (Test-Path (Join-Path $r.Root 'README.md')) { $links += ('<a href="file:///{0}/README.md">README</a>' -f ($r.Root -replace '\\','/')) }
    if (Test-Path (Join-Path $r.Root 'notes\INDEX.md')) { $links += ('<a href="file:///{0}/notes/INDEX.md">notes</a>' -f ($r.Root -replace '\\','/')) }
    if (Test-Path (Join-Path $r.Root 'docs\PLAN.json')) { $links += ('<a href="file:///{0}/docs/PLAN.json">plan</a>' -f ($r.Root -replace '\\','/')) }
    if (Test-Path (Join-Path $r.Root 'docs\PLAN-BACKLOG.md')) { $links += ('<a href="file:///{0}/docs/PLAN-BACKLOG.md">backlog</a>' -f ($r.Root -replace '\\','/')) }
    $html += ('<tr><td><strong>{0}</strong><div class="small"><code>{1}</code></div><div class="small">{2}</div></td>' -f $r.Name, $r.Root, $r.Head)
    $html += ('<td>{0}</td><td>{1}</td><td>{2}<div class="small">{3}</div></td>' -f $r.Version, $state, $r.Ping, $r.Heartbeat)
    $dataNote = ''
    if ($r.ViewNote) { $dataNote = '<div class="small">{0}</div>' -f $r.ViewNote }
    $dataCell = if ($r.DataStale) { '<td class="stale">{0}{1}</td>' -f $r.Data, $dataNote } else { '<td>{0}{1}</td>' -f $r.Data, $dataNote }
    $html += $dataCell
    $html += ('<td>{0}</td><td>{1}</td><td>{2} pending · {3} blocked · {4} done</td><td>{5}</td><td>{6}</td><td>{7}</td>' -f `
        $r.Running, $r.LastDone, $r.Pending, $r.Blocked, $r.Done, $r.Parked, $r.Notes, ($links -join ' · '))
    # The column on the right: the three most recently finished rows, newest first, with the time each one finished.
    # The source is named under it when it is the weaker one, so a row order cannot pass for a completion order.
    $threeCell = @()
    foreach ($t in @($r.LastThree)) {
        $when = ''
        $stamp = "$($t.finished)".Trim()
        if ($stamp -match '^(\d{4})-(\d{2})-(\d{2})[ T](\d{2}:\d{2})') { $when = ' <span class="small">' + $Matches[2] + '-' + $Matches[3] + ' ' + $Matches[4] + '</span>' }
        $threeCell += ('<div>{0}{1}</div>' -f $t.id, $when)
    }
    if (-not $threeCell.Count) { $threeCell = @('<span class="off">none</span>') }
    if ($r.LastThreeSource -and $r.LastThreeSource -ne 'store') { $threeCell += ('<div class="small">from {0}</div>' -f $r.LastThreeSource) }
    $html += ('<td class="small">{0}</td></tr>' -f ($threeCell -join ''))
}
$html += '</table>'
$html += '<p class="small">Read-only. Regenerate with <code>powershell -NoProfile -File tools/worker-dashboard.ps1</code>.</p>'

[System.IO.File]::WriteAllText($Out, ($html -join "`n"), (New-Object System.Text.UTF8Encoding($false)))
Write-Output ("dashboard: {0} ({1} projects, {2} bytes)" -f $Out, $rows.Count, (Get-Item -LiteralPath $Out).Length)
$rows | ForEach-Object { Write-Output ("  {0,-22} v{1,-8} {2,-26} hb={3,-8} data={4,-8} {5} pending / {6} done / {7} blocked | last: {8}" -f `
    $_.Name, $_.Version, $_.Running, $_.Ping, $_.Data, $_.Pending, $_.Done, $_.Blocked, ((@($_.LastThree) | ForEach-Object { $_.id }) -join ', ')) }
