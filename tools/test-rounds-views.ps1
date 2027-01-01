# What the fleet plans from must agree with the queue it plans: a pending row the store holds but docs/PLAN.json
# does not list is named before a round is decided, and a fixture whose view agrees with its store still runs.
#
# Measured 2026-12-13: fc kept six row specs its store had never imported so rounds.ps1 called it 'no pending row'
# while six files sat in docs/rows, and the view is generated from the store by nothing that runs by itself. This
# test builds two throwaway split-ledger repositories in %TEMP% - one whose view omits the pending row the store
# holds, one whose generated view lists it - and drives tools/rounds.ps1 against each through this branch's own
# file. The first runs with -DryRun and must name the repository and the missing row without reporting 'no pending
# row'; the second runs through a stub runner and must reach it, unchanged.
#
# Usage:
#   powershell -NoProfile -File tools/test-rounds-views.ps1
#
# Exit 0 only when every assertion holds; each failure is printed as `views-test: FAIL ...`.

[CmdletBinding()]
param(
    [string]$Registry = ''
)

$ErrorActionPreference = 'Stop'

$root = Join-Path $env:TEMP ('rounds-views-test-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$rounds = Join-Path $PSScriptRoot 'rounds.ps1'
$problems = @()
$out = @()

# The throwaway fixtures write their commit identity and signing into their own repository config;
# the caller's GIT_* identity and config injections rank above that, so they are dropped first.
function Clear-GitFixtureEnvironment {
    foreach ($name in @(
        'GIT_AUTHOR_NAME', 'GIT_AUTHOR_EMAIL', 'GIT_AUTHOR_DATE',
        'GIT_COMMITTER_NAME', 'GIT_COMMITTER_EMAIL', 'GIT_COMMITTER_DATE',
        'GIT_CONFIG_PARAMETERS', 'GIT_CONFIG_COUNT',
        'GIT_CONFIG_GLOBAL', 'GIT_CONFIG_SYSTEM',
        'GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE')) {
        [Environment]::SetEnvironmentVariable($name, $null, 'Process')
    }
    foreach ($key in @([Environment]::GetEnvironmentVariables().Keys)) {
        $k = "$key"
        if ($k -like 'GIT_CONFIG_KEY_*' -or $k -like 'GIT_CONFIG_VALUE_*') {
            [Environment]::SetEnvironmentVariable($k, $null, 'Process')
        }
    }
}

Clear-GitFixtureEnvironment

$registryPath = if ($Registry) { $Registry } else { Join-Path (Split-Path -Parent $PSScriptRoot) 'devloop.json' }
$runner = ''
try { $runner = "$((Get-Content -Raw -Encoding utf8 -LiteralPath $registryPath | ConvertFrom-Json).runner)".Trim() } catch { }
if (-not $runner) { $runner = 'C:\Users\kevin\plan-loop\scripts\run-plan.ps1' }
$stateTool = Join-Path (Split-Path -Parent $runner) 'plan-state.ts'
if (-not (Test-Path -LiteralPath $stateTool)) { $stateTool = 'C:\Users\kevin\plan-loop\scripts\plan-state.ts' }
if (-not (Test-Path -LiteralPath $stateTool)) {
    Write-Host ("views-test: FAIL - the row state tool is missing at {0}" -f $stateTool)
    exit 1
}
$bunPath = (Get-Command bun -ErrorAction SilentlyContinue).Source
if (-not $bunPath) {
    Write-Host "views-test: FAIL - bun is not on PATH, so a split-ledger fixture cannot be seeded"
    exit 1
}

function Write-Utf8([string]$Path, [string]$Text) {
    $dir = Split-Path -Parent $Path
    if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
    [System.IO.File]::WriteAllText($Path, $Text, (New-Object System.Text.UTF8Encoding($false)))
}

function New-ViewFixture([string]$Name, [string]$Row, [string]$Mode, [string]$StubRunner) {
    $repo = Join-Path $root $Name
    Write-Utf8 (Join-Path $repo ('docs\rows\{0}.json' -f $Row)) (@{
        id = $Row; title = 'fixture: a pending row whose view may lack it'; acceptance = 'the fixture asserts it'
        note = 'fixture row'; kind = 'none'; size = 'small'; budget = 1; origin = 'test'; status = 'pending'
    } | ConvertTo-Json -Depth 4)
    Write-Utf8 (Join-Path $repo 'README.md') "Fixture repository for the view-vs-store test.`n"
    Write-Utf8 (Join-Path $repo '.gitignore') "logs/`ndocs/PLAN.json`n"
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $null = & git -C $repo init -q -b master 2>&1
        $null = & git -C $repo config user.name rounds-views-test 2>&1
        $null = & git -C $repo config user.email views@example.invalid 2>&1
        $null = & git -C $repo config commit.gpgsign false 2>&1
        $null = & git -C $repo config core.autocrlf false 2>&1
        $null = & git -C $repo add -A 2>&1
        $null = & git -C $repo commit -q -m 'fixture: one pending row spec' 2>&1
        $null = & $bunPath $stateTool sync --repo $repo 2>&1
        $dump = ((& $bunPath $stateTool dump --repo $repo 2>&1) -join '') | ConvertFrom-Json
    } finally { $ErrorActionPreference = $previous }
    $status = ''
    try { $status = "$($dump.rows.PSObject.Properties[$Row].Value.status)" } catch { }
    if ($status -ne 'pending') {
        $problems += ("{0}: the fixture store does not hold pending row {1} (status '{2}')" -f $Name, $Row, $status)
    }
    if ($Mode -eq 'missing') {
        # The view exists and lists another row, but not the pending row the store holds.
        Write-Utf8 (Join-Path $repo 'docs\PLAN.json') ('{"why":"fixture","rules":[],"tasks":[{"id":"another-row-the-view-lists","status":"pending"}]}' + "`n")
    } else {
        # The view generated from the store and docs/rows, the shape the driver plans from when they agree.
        $planStatus = Join-Path (Split-Path -Parent $stateTool) 'plan-status.ps1'
        $regenerated = $false
        if (Test-Path -LiteralPath $planStatus) {
            try {
                $previous = $ErrorActionPreference
                $ErrorActionPreference = 'Continue'
                try { $null = & powershell -NoProfile -File $planStatus -Repo $repo -Regenerate 2>&1; $regenCode = $LASTEXITCODE }
                finally { $ErrorActionPreference = $previous }
                if ($regenCode -eq 0 -and (Test-Path -LiteralPath (Join-Path $repo 'docs\PLAN.json'))) { $regenerated = $true }
            } catch { }
        }
        if (-not $regenerated) {
            Write-Utf8 (Join-Path $repo 'docs\PLAN.json') ('{"why":"fixture","rules":[],"tasks":[{"id":"' + $Row + '","status":"pending"}]}' + "`n")
        }
    }
    $fixtureRunner = if ($Mode -eq 'agree') { $StubRunner } else { $runner }
    $reg = Join-Path $root ('{0}-registry.json' -f $Name)
    Write-Utf8 $reg (@{ runner = $fixtureRunner; projects = @(@{ name = $Name; path = $repo; test = 'cmd /c exit 0'; branch = 'master'; budget = 1 }) } | ConvertTo-Json -Depth 6)
    return [pscustomobject]@{ repo = $repo; registry = $reg; row = $Row }
}

function Invoke-Rounds([string]$RegistryFile, [string]$OnlyName, [switch]$DryRun) {
    $env:ROUNDS_SELFTEST_ROOT = $root
    $env:ROUNDS_VIEWS_MARKER = $root
    try {
        $invokeArgs = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', $rounds, '-Registry', $RegistryFile, '-Only', $OnlyName, '-Max', '1', '-Minutes', '1')
        if ($DryRun) { $invokeArgs += '-DryRun' }
        $lines = @(& powershell @invokeArgs 2>&1)
        $code = $LASTEXITCODE
    } finally {
        Remove-Item Env:ROUNDS_SELFTEST_ROOT -ErrorAction SilentlyContinue
        Remove-Item Env:ROUNDS_VIEWS_MARKER -ErrorAction SilentlyContinue
    }
    return [pscustomobject]@{ code = $code; text = (($lines | ForEach-Object { "$_" }) -join "`n") }
}

try {
    $stub = Join-Path $root 'stub-runner.ps1'
    Write-Utf8 $stub @'
param([string]$Repo = '', [string]$Main = '', [int]$Max = 1, [int]$Minutes = 1, [string]$Test = '', [string]$DependencyStore = '', [string]$Omp = '', [int]$MaxPending = 0)
$marker = Join-Path $env:ROUNDS_VIEWS_MARKER 'runner-ran.txt'
[System.IO.File]::WriteAllText($marker, ("round reached the runner in {0}`n" -f $Repo))
exit 0
'@

    # --- fixture 1: the store holds a pending row docs/PLAN.json does not list --------------------------------
    $missingRow = 'row-the-view-hides'
    $missing = New-ViewFixture 'fixture-missing-view' $missingRow 'missing' $stub
    $viewPath = Join-Path $missing.repo 'docs\PLAN.json'
    $viewBefore = Get-Content -Raw -Encoding utf8 -LiteralPath $viewPath
    $run = Invoke-Rounds $missing.registry 'fixture-missing-view' -DryRun
    $out += @('fixture 1 (store holds a pending row the view does not list, -DryRun):', $run.text)
    if ($run.code -ne 0) { $problems += ("fixture 1 exited {0}, not 0" -f $run.code) }
    $viewLines = @($run.text -split "`n" | Where-Object { $_ -match 'view-lacks-row' })
    if ($viewLines.Count -ne 1) {
        $problems += ("expected exactly one line naming the missing view row, found {0}" -f $viewLines.Count)
    } else {
        $line = $viewLines[0]
        if ($line -notmatch [regex]::Escape($missingRow)) { $problems += "the missing-row line does not name the missing row $missingRow" }
        if ($line -notmatch [regex]::Escape('fixture-missing-view')) { $problems += "the missing-row line does not name the repository fixture-missing-view" }
        if ($line -notmatch [regex]::Escape($missing.repo)) { $problems += "the missing-row line does not name the repository path" }
    }
    if ($run.text -match 'no pending row') { $problems += "rounds.ps1 reported the fixture as having no pending row" }
    if ($run.text -notmatch '1 pending row\(s\)') { $problems += "the dry run did not plan the fixture's one pending row from the store" }
    if ($run.text -notmatch 'would run') { $problems += "the dry run did not mark the fixture as one that would run" }
    $viewAfter = Get-Content -Raw -Encoding utf8 -LiteralPath $viewPath
    if ($viewAfter -ne $viewBefore) { $problems += "the dry run edited docs/PLAN.json instead of printing the named line" }

    # --- fixture 2: the view agrees with the store and the round still runs ------------------------------------
    $agreeRow = 'row-the-view-lists'
    $agree = New-ViewFixture 'fixture-agreeing-view' $agreeRow 'agree' $stub
    $agreeViewPath = Join-Path $agree.repo 'docs\PLAN.json'
    $agreeBefore = Get-Content -Raw -Encoding utf8 -LiteralPath $agreeViewPath
    $marker = Join-Path $root 'runner-ran.txt'
    if (Test-Path -LiteralPath $marker) { Remove-Item -LiteralPath $marker -Force }
    $run2 = Invoke-Rounds $agree.registry 'fixture-agreeing-view'
    $out += @('fixture 2 (view agrees with the store, a round through a stub runner):', $run2.text)
    if ($run2.code -ne 0) { $problems += ("fixture 2 exited {0}, not 0" -f $run2.code) }
    if (-not (Test-Path -LiteralPath $marker)) { $problems += "the agreeing fixture never reached the runner" }
    if ($run2.text -match 'view-lacks-row') { $problems += "the agreeing fixture printed a missing-view-row line" }
    if ($run2.text -notmatch '1 pending row\(s\)') { $problems += "the agreeing fixture's pending row was not planned" }
    if ($run2.text -notmatch 'round finished, exit 0') { $problems += "the agreeing fixture's round was not reported finished, exit 0" }
    if ($run2.text -notmatch 'rounds: 1 ran, 0 skipped, 0 failed') { $problems += "the agreeing fixture's summary lost its shape" }
    $agreeAfter = Get-Content -Raw -Encoding utf8 -LiteralPath $agreeViewPath
    if ($agreeAfter -ne $agreeBefore) { $problems += "the agreeing fixture's docs/PLAN.json was changed" }
} finally {
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
}

foreach ($line in $out) { foreach ($one in ($line -split "`n")) { Write-Host $one } }
if ($problems.Count) {
    foreach ($p in $problems) { Write-Host ("views-test: FAIL {0}" -f $p) }
    exit 1
}
Write-Host "views-test: PASS - a pending row the store holds but docs/PLAN.json lacks was named by repository and row without reporting 'no pending row'; a fixture whose view agrees with its store still ran unchanged"
exit 0
