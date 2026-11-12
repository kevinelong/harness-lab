# Worker dashboard: one generated HTML page for every project a loop runs in.
#
# Why generated rather than hosted: the page is only allowed to be as stale as it says it is. Each row carries the age of its heartbeat, so
# "running" is a claim with a timestamp next to it, not a badge that lies. Nothing here writes to the projects it reads.
param(
    [string]$Out = 'C:\Users\kevin\harness-lab\dashboard.html',
    [string[]]$Projects = @(
        'C:\Users\kevin\iimage|iimage',
        'C:\Users\kevin\rust_lessons|rust_lessons',
        'C:\Users\kevin\harness-lab|harness-lab',
        'C:\Users\kevin\local-llm-lab|local-llm-lab',
        # fc is not on the plan driver yet: it has docs/PLAN-agent-worker-platform.md
        # (owner review required) and no docs/PLAN.json, and its local checkout was 47 commits
        # behind origin/main when this row was added. The row is here so the drift and the plan's
        # state are visible beside the projects that do run, not so a worker can claim it.
        'C:\Users\kevin\projects\fc\fc|fc'
    )
)
$ErrorActionPreference = 'Stop'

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

    $ledger = Read-Json (Join-Path $root 'docs\PLAN.json')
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
        HasPlan  = ($tasks.Count -gt 0)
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
$html += '<table><tr><th>Project</th><th>Version</th><th>Running</th><th>Heartbeat</th><th>Current task</th><th>Last done</th><th>Queue</th><th>Parked</th><th>Notes</th><th>Links</th></tr>'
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
    $html += ('<td>{0}</td><td>{1}</td><td>{2} pending · {3} blocked · {4} done</td><td>{5}</td><td>{6}</td><td>{7}</td></tr>' -f `
        $r.Running, $r.LastDone, $r.Pending, $r.Blocked, $r.Done, $r.Parked, $r.Notes, ($links -join ' · '))
}
$html += '</table>'
$html += '<p class="small">Read-only. Regenerate with <code>powershell -NoProfile -File tools/worker-dashboard.ps1</code>.</p>'

[System.IO.File]::WriteAllText($Out, ($html -join "`n"), (New-Object System.Text.UTF8Encoding($false)))
Write-Output ("dashboard: {0} ({1} projects, {2} bytes)" -f $Out, $rows.Count, (Get-Item -LiteralPath $Out).Length)
$rows | ForEach-Object { Write-Output ("  {0,-14} {1,-10} {2}" -f $_.Name, $_.Version, $_.Running) }
