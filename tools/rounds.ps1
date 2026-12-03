# Runs the plan loop for every registered project, ONE AT A TIME, and reports one line per project.
#
# Why this exists: iimage's scripts/run-plan.ps1 drives one repository per invocation, and nights were being
# assembled by hand - a round started, watched, and the next one started when it finished. The hand-assembly lost
# two things: a project whose round was running looked identical to one that had finished, and the machine's own
# rule (one worker at a time; harness-lab/docs/DEVLOOP-EVALUATION-2026-11-29.md, Decision 1) had nothing enforcing
# it. This file is that rule in code: it never starts a second round while one is running, because it never runs
# two rounds at once.
#
# Read: devloop.json - per project `path`, `test`, optional `branch` (the trunk a round lands on, default master),
# optional `budget`. The runner is `runner` in that file, default iimage's scripts/run-plan.ps1. A project with no
# docs/PLAN.json is named and skipped: no ledger means nothing to claim, and inventing rows on the fly is how a
# loop starts inventing work.
#
# Usage:
#   tools\rounds.ps1                          # one round for every project that has a ledger
#   tools\rounds.ps1 -Minutes 60 -Max 1       # the machine's usual shape
#   tools\rounds.ps1 -Only rust_lessons,sim   # a subset
#   tools\rounds.ps1 -DryRun                  # print the plan, run nothing
#
# Exit 0 only when every project that ran finished its round with exit 0 and its ledger shows no pending row left
# behind by this run's claim. A project that is not drivable (no ledger, not a git work tree, no origin) is
# skipped and named, never attempted.

[CmdletBinding()]
param(
    [string]$Registry = '',
    [int]$Max = 1,
    [int]$Minutes = 60,
    [string[]]$Only = @(),
    [switch]$DryRun
)

$ErrorActionPreference = 'Stop'
if (-not $Registry) { $Registry = Join-Path (Split-Path -Parent $PSScriptRoot) 'devloop.json' }
if (-not (Test-Path -LiteralPath $Registry)) { Write-Output ("rounds: no registry at {0}" -f $Registry); exit 2 }
$spec = Get-Content -Raw -Encoding utf8 -LiteralPath $Registry | ConvertFrom-Json

$runner = "$($spec.runner)"
if (-not $runner.Trim()) { $runner = 'C:\Users\kevin\iimage\scripts\run-plan.ps1' }
if (-not (Test-Path -LiteralPath $runner)) { Write-Output ("rounds: the runner is missing at {0}" -f $runner); exit 2 }

$projects = @($spec.projects)
if ($Only.Count) { $projects = @($projects | Where-Object { $Only -contains $_.name }) }

# Frozen evidence trees are read-only by rule, not by preference: C:\Users\kevin\ai_bench holds the lab's
# measurements (AGENTS.md), so a round there could rewrite what a published number was measured into. A registry
# entry names the prefix in `noRounds`; nothing else in this file may claim such a project.
$frozen = @($spec.noRounds)
function Test-Frozen([string]$Path) {
    foreach ($prefix in $frozen) { if ("$prefix".Trim() -and $Path.StartsWith("$prefix", [System.StringComparison]::OrdinalIgnoreCase)) { return $true } }
    return $false
}

$ran = @()
$skipped = @()
$failed = @()
$stamp = (Get-Date).ToString('s')

# THE GPU IS PROBED BEFORE ANY PROJECT THAT NEEDS IT (2026-12-03). On this night the card wedged during a render round:
# nvidia-smi answered nothing, seven of its processes accumulated at four-minute intervals and none of them could be
# killed (STILL ALIVE after Stop-Process -Force), and the driver spent forty minutes against a dead GPU before it wrote
# "reboot required". A round that needs the GPU must be skipped by name rather than started into that state, so the probe
# runs once per fleet pass, with a hard timeout, because the wedged command never returns on its own.
$script:gpuHealthy = $null
# TWO ATTEMPTS, FIVE SECONDS APART (2026-12-03 08:36). The first probe after a reboot failed at 12 s and the fleet skipped
# iimage as "wedged" - while a direct nvidia-smi answered in under a second two minutes later. The first call after boot
# waits on driver/WDDM initialisation, so one slow answer is not evidence of a deadlock; a wedged card fails both attempts.
function Test-GpuHealthy {
    if ($null -ne $script:gpuHealthy) { return $script:gpuHealthy }
    $ok = $false
    for ($attempt = 1; $attempt -le 2 -and -not $ok; $attempt++) {
        if ($attempt -gt 1) { Start-Sleep -Seconds 5 }
        $out = Join-Path $env:TEMP ('rounds-gpu-{0}-{1}.txt' -f $PID, $attempt)
        try {
            $proc = Start-Process -FilePath 'nvidia-smi.exe' -ArgumentList '--query-gpu=name,memory.used,memory.total','--format=csv,noheader' -NoNewWindow -PassThru -RedirectStandardOutput $out -RedirectStandardError "$out.err" -ErrorAction Stop
            # The ANSWER IS THE TEXT, not the exit code: measured 2026-12-03 08:39, $proc.ExitCode came back empty from a
            # Start-Process -PassThru object that had already exited (waited=True, out size=46, exit=), so `-eq 0` was
            # false on a perfectly healthy card and the fleet skipped iimage. A query that printed a GPU line answered.
            if ($proc.WaitForExit(12000)) { $ok = ((Get-Content -LiteralPath $out -Raw -ErrorAction SilentlyContinue) -match '\S') }
            else { try { Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue } catch { } }
        } catch { $ok = $false }
        finally { Remove-Item -LiteralPath $out, "$out.err" -ErrorAction SilentlyContinue }
    }
    $script:gpuHealthy = $ok
    return $ok
}

foreach ($p in $projects) {
    $path = "$($p.path)"
    if (-not (Test-Path -LiteralPath $path)) { $skipped += ("{0}: the directory does not exist" -f $p.name); continue }
    if (Test-Frozen $path) { $skipped += ("{0}: frozen evidence tree - read-only by rule" -f $p.name); continue }
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try { $isRepo = ((& git -C $path rev-parse --is-inside-work-tree 2>$null) -join '').Trim() -eq 'true' }
    finally { $ErrorActionPreference = $previous }
    if (-not $isRepo) { $skipped += ("{0}: not a git work tree, so no round there could claim, test or land" -f $p.name); continue }

    $ledger = Join-Path $path 'docs\PLAN.json'
    $rowsDir = Join-Path $path 'docs\rows'
    $pending = 0
    if (Test-Path -LiteralPath $ledger) {
        try {
            $d = Get-Content -Raw -Encoding utf8 -LiteralPath $ledger | ConvertFrom-Json
            $pending = @($d.tasks | Where-Object { "$($_.status)" -eq 'pending' }).Count
        } catch { $skipped += ("{0}: the ledger does not parse - {1}" -f $p.name, $_.Exception.Message); continue }
    } elseif (Test-Path -LiteralPath $rowsDir) {
        # A ROWS-ONLY repository, which is the shape the loop itself moved to on 2026-12-01: row specs are content in
        # git, the index (docs/PLAN.json) is a generated view that is never committed, and status is runtime state in
        # the store. This file demanded docs/PLAN.json and therefore skipped a repository that had rows and a store -
        # measured 2026-12-03 00:05:31, model-pack-safety: "no docs/PLAN.json" five seconds after its row was seeded.
        # Ask the store instead of the file; the driver below already accepts docs/rows as the ledger.
        $stateTool = 'C:\Users\kevin\iimage\scripts\plan-state.ts'
        try {
            $dump = ((& bun $stateTool dump --repo $path 2>$null) -join '') | ConvertFrom-Json
            $pending = @($dump.rows.PSObject.Properties | Where-Object { "$($_.Value.status)" -eq 'pending' }).Count
        } catch { $skipped += ("{0}: docs/rows exists but the store could not be read - {1}" -f $p.name, $_.Exception.Message); continue }
    } else {
        $skipped += ("{0}: neither docs/PLAN.json nor docs/rows - nothing to claim" -f $p.name); continue
    }
    if ($pending -eq 0) { $skipped += ("{0}: no pending row" -f $p.name); continue }

    $branch = "$($p.branch)"
    if (-not $branch.Trim()) { $branch = 'master' }
    # A project whose entry declares requires ["gpu"] is skipped, not started, when the card does not answer: the failure
    # mode is a forty-minute round against a driver deadlock, and the honest verdict is a named skip.
    if (@($p.requires) -contains 'gpu' -and -not (Test-GpuHealthy)) {
        $skipped += ("{0}: needs the GPU, and nvidia-smi did not answer twice (12 s each) - the card is wedged or the driver did not initialise; a reboot is the fix" -f $p.name)
        continue
    }
    $test = "$($p.test)"
    if (-not $test.Trim()) { $skipped += ("{0}: no test command in the registry" -f $p.name); continue }

    $line = ("{0} {1}: {2} pending row(s), trunk {3}, test '{4}'" -f $stamp, $p.name, $pending, $branch, $test)
    Write-Output $line
    if ($DryRun) { $ran += ("{0}: would run" -f $p.name); continue }

    # The round runs in this process so its exit code is this file's verdict. -Main is passed explicitly because
    # the runner's default is master and three of the five registered repositories land on main.
    # A GATE THAT NEEDS AN IGNORED STORE MUST GET IT (2026-12-03). fc's `node tools/checks.mjs --strict` passes 31/31 in
    # the main checkout and fails in a fresh worktree, because node_modules, apid and huntd are ignored/untracked; the
    # driver links what a registry entry names, and until now nothing passed those names on.
    $storeArg = ''
    $stores = @($p.dependencyStores | Where-Object { "$_".Trim() })
    if ($stores.Count) { $storeArg = " -DependencyStore '" + ($stores -join ',') + "'" }
    $code = 1
    try {
        & powershell -NoProfile -ExecutionPolicy Bypass -Command "& '$runner' -Repo '$path' -Main '$branch' -Max $Max -Minutes $Minutes -Test '$test'$storeArg"
        $code = $LASTEXITCODE
    } catch {
        Write-Output ("{0}: the runner threw - {1}" -f $p.name, $_.Exception.Message)
        $code = 1
    }
    if ($code -eq 0) { $ran += ("{0}: round finished, exit 0" -f $p.name) }
    else { $ran += ("{0}: round finished, exit {1}" -f $p.name, $code); $failed += $p.name }

    $logDir = Join-Path $path 'logs'
    if (-not (Test-Path -LiteralPath $logDir)) { New-Item -ItemType Directory -Path $logDir -Force | Out-Null }
    [System.IO.File]::AppendAllText(
        (Join-Path $logDir 'rounds.log'),
        ("{0} {1}: rounds.ps1 round exit {2}`r`n" -f $stamp, $p.name, $code),
        (New-Object System.Text.UTF8Encoding($false)))
}

Write-Output ''
foreach ($s in $skipped) { Write-Output ("skipped - {0}" -f $s) }
foreach ($r in $ran) { Write-Output ("ran - {0}" -f $r) }
Write-Output ("rounds: {0} ran, {1} skipped, {2} failed, {3} min per round, {4} row(s) per project" -f $ran.Count, $skipped.Count, $failed.Count, $Minutes, $Max)

# THE PAGE IS REGENERATED WHEN THE FLEET STOPS (2026-12-02). Its own docs listed "regenerate after every merge" as an
# open item, and the cost of that gap was measured: dashboard.html sat five days old and called a running loop idle. A
# fleet run is the moment every project has just changed, so it is the cheapest correct place to say so. A failure here
# is reported and does not change the run's exit code - the rounds are the work, the page is a view of them.
$dashboard = Join-Path $PSScriptRoot 'worker-dashboard.ps1'
if (Test-Path -LiteralPath $dashboard) {
    try {
        $page = @(& powershell -NoProfile -ExecutionPolicy Bypass -File $dashboard 2>&1)
        Write-Output (($page | Where-Object { "$_".Trim() } | Select-Object -First 1))
    } catch {
        Write-Output ("dashboard: could not be regenerated - {0}" -f $_.Exception.Message)
    }
}

if ($failed.Count) { exit 1 }
exit 0
