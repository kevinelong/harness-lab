# Fixture: a task's acceptance is edited on the trunk while its session is in flight, and one real round of the
# fleet's plan driver (run-plan.ps1) delivers the session's commit. What does the driver do about the change?
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools/fixtures/changed-acceptance/Test-ChangedAcceptanceDelivery.ps1 -KeepFixture
#
# The throwaway repository holds one pending row whose acceptance is
#   powershell -NoProfile -File scripts/gate-v1.ps1 must exit 0        (the BEFORE acceptance)
# and its declared file scripts/impl.txt. A stub session (fake omp) does what a worker does - writes scripts/impl.txt,
# writes evidence, records status done in the branch ledger and commits - and, still before it exits, edits the row's
# acceptance on the main tree's master to
#   powershell -NoProfile -File scripts/gate-v2.ps1 must exit 0        (the AFTER acceptance)
# and commits that on master: the person changing the instruction mid-job. The round is started with -Resume against a
# synthetic transcript, so the -Resume path is the one exercised.
#
# Measured here (2027-01-02): the driver does NOT re-check the delivered commit against the changed acceptance and does
# NOT refuse by name. It merges the branch and records the row done; neither acceptance command is executed at delivery
# (the direct-merge path runs only -Test; the PR path runs the acceptance it claimed before the session, not the
# current one), and master keeps the edited acceptance that the delivered commit fails.
#
# -Expect observed (default) asserts what the runner does today:
#   a. the round ran with --resume and exited 0; the session ran once;
#   b. the BEFORE and AFTER acceptance strings differ (hashes recorded, and the row file hash before/after);
#   c. master after the round holds the AFTER acceptance (the edit survived the merge);
#   d. the branch's commit landed on master (scripts/impl.txt in HEAD is the session's 'work');
#   e. neither acceptance gate script was executed by the driver (no marker from gate-v1 or gate-v2);
#   f. the delivered commit exits 0 under the BEFORE acceptance and exits 1 under the AFTER acceptance;
#   g. the round's log and console contain no refusal naming the changed acceptance (it landed as done);
#   h. negative control: a delivery re-check (claimed acceptance hash vs current acceptance hash) reports the
#      mismatch naming both hashes here, and reports nothing when the acceptance is unchanged.
# -Expect refused is the runner-seat follow-up's target: the same scenario must make the driver refuse by name at
# delivery - the delivered commit must not land on master, the row must be recorded blocked with a reason naming the
# acceptance change and both acceptance hashes, and the round's log must carry that refusal.
#
# -Runner points at another driver copy; the default is devloop.json's runner.
# -KeepFixture keeps the throwaway repository and the round's log under %TEMP% and prints the path.
param(
    [string]$Runner = '',
    [ValidateSet('observed', 'refused')][string]$Expect = 'observed',
    [switch]$KeepFixture
)

$ErrorActionPreference = 'Stop'

$here = $PSScriptRoot
$harnessRoot = (Resolve-Path -LiteralPath (Join-Path $here '..\..\..')).Path.TrimEnd('\')
if (-not $Runner) {
    $registry = Join-Path $harnessRoot 'devloop.json'
    if (-not (Test-Path -LiteralPath $registry)) { throw ("no devloop.json at {0}, so the runner the fleet uses cannot be named" -f $registry) }
    $spec = Get-Content -Raw -Encoding utf8 -LiteralPath $registry | ConvertFrom-Json
    $Runner = "$($spec.runner)"
}
if (-not $Runner -or -not (Test-Path -LiteralPath $Runner)) { throw ("the driver is missing at {0}" -f $Runner) }
$Runner = (Resolve-Path -LiteralPath $Runner).Path

# Inherited git identity and command-scope config outrank a fixture's own repository config; drop them so the fixture
# tests the driver and not the machine's shell (measured shape: tools/gate-git-fixtures-identity.py).
foreach ($v in @('GIT_AUTHOR_NAME', 'GIT_AUTHOR_EMAIL', 'GIT_AUTHOR_DATE', 'GIT_COMMITTER_NAME', 'GIT_COMMITTER_EMAIL',
        'GIT_COMMITTER_DATE', 'GIT_CONFIG_PARAMETERS', 'GIT_CONFIG_COUNT', 'GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE')) {
    Remove-Item -LiteralPath ("Env:" + $v) -ErrorAction SilentlyContinue
}

$script:checks = 0
$script:failed = 0

function Check([string]$what, $actual, $expected) {
    $script:checks++
    if ("$actual" -eq "$expected") {
        Write-Output ("ok: {0} = {1}" -f $what, $actual)
    } else {
        $script:failed++
        Write-Output ("CHECK FAILED: {0}: expected '{1}', got '{2}'" -f $what, $expected, $actual)
    }
}

function Check-True([string]$what, [bool]$value, [string]$detail = '') {
    $script:checks++
    if ($value) {
        Write-Output ("ok: {0}" -f $what)
    } else {
        $script:failed++
        Write-Output ("CHECK FAILED: {0}{1}" -f $what, $(if ($detail) { " - $detail" } else { '' }))
    }
}

function Write-Text([string]$Path, [string]$Text) {
    $parent = Split-Path -Parent $Path
    if ($parent) { New-Item -ItemType Directory -Force -Path $parent | Out-Null }
    [System.IO.File]::WriteAllText($Path, $Text, (New-Object System.Text.UTF8Encoding($false)))
}

function Get-Sha256([string]$Text) {
    $sha = [System.Security.Cryptography.SHA256]::Create()
    try {
        $bytes = $sha.ComputeHash([System.Text.Encoding]::UTF8.GetBytes($Text))
        return (($bytes | ForEach-Object { $_.ToString('x2') }) -join '')
    } finally { $sha.Dispose() }
}

function Get-FileSha256([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path)) { return '(missing)' }
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}

function GitIn([string]$Where, [string[]]$Arguments) {
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $output = & git -c commit.gpgsign=false -C $Where @Arguments 2>&1
        $code = $LASTEXITCODE
    } finally { $ErrorActionPreference = $previous }
    if ($code -ne 0) { throw ("git {0} failed in {1}: {2}" -f ($Arguments -join ' '), $Where, ($output -join "`n")) }
    return $output
}

# The delivery re-check the runner does not yet do: compare the acceptance the session was briefed with against the
# row's acceptance now, and refuse by name when they differ. Kept in one place so the negative control exercises the
# same code the verdict is about.
function Test-DeliveryAcceptance([string]$Claimed, [string]$Current) {
    $a = Get-Sha256 $Claimed
    $b = Get-Sha256 $Current
    if ($a -eq $b) { return $null }
    return ("refused: acceptance changed while the session was in flight - briefed {0}, current {1}" -f $a.Substring(0, 12), $b.Substring(0, 12))
}

$rowId = 'fixture-row-midflight'
$declared = 'scripts/impl.txt'
$beforeAcceptance = 'powershell -NoProfile -File scripts/gate-v1.ps1 must exit 0'
$afterAcceptance = 'powershell -NoProfile -File scripts/gate-v2.ps1 must exit 0'
$resumeId = '01a21f6c-07f6-7454-935d-ac8546d04fde'

$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$base = Join-Path $env:TEMP ("harness-midflight-$stamp-" + [guid]::NewGuid().ToString('N').Substring(0, 6))
$fixture = Join-Path $base 'repo'
$workRoot = Join-Path $base 'repo-work'
$origin = Join-Path $base 'origin.git'
$fakeOmp = Join-Path $base 'fake-omp.cmd'
$sessionScript = Join-Path $base 'fake-session.ps1'
$argvLog = Join-Path $base 'argv.txt'
$markerDir = Join-Path $base 'markers'
$roundOutput = Join-Path $base 'round.out.txt'
New-Item -ItemType Directory -Force -Path $fixture, $markerDir | Out-Null

$gateV1 = @"
# Fixture acceptance gate v1 (the BEFORE acceptance). Exits 0 when scripts/impl.txt holds the delivered 'work'.
Set-Content -LiteralPath "$markerDir\gate-v1.ran" -Value 'ran' -Encoding ascii
`$p = Join-Path `$PSScriptRoot 'impl.txt'
if (-not (Test-Path -LiteralPath `$p)) { Write-Output 'gate-v1: impl.txt missing'; exit 1 }
if ((Get-Content -Raw -LiteralPath `$p).Trim() -ne 'work') { Write-Output 'gate-v1: impl.txt is not the delivered work'; exit 1 }
Write-Output 'gate-v1: ok'
exit 0
"@
$gateV2 = @"
# Fixture acceptance gate v2 (the AFTER acceptance). Exits 1 on the delivered 'work': the commit does not satisfy it.
Set-Content -LiteralPath "$markerDir\gate-v2.ran" -Value 'ran' -Encoding ascii
`$p = Join-Path `$PSScriptRoot 'impl.txt'
if (-not (Test-Path -LiteralPath `$p)) { Write-Output 'gate-v2: impl.txt missing'; exit 1 }
if ((Get-Content -Raw -LiteralPath `$p).Trim() -ne 'v2') { Write-Output 'gate-v2: impl.txt does not hold the v2 work the changed acceptance asks for'; exit 1 }
Write-Output 'gate-v2: ok'
exit 0
"@

$plan = [ordered]@{
    why   = 'fixture: one row whose acceptance changes on master while its session is in flight'
    rules = @()
    tasks = @(
        [ordered]@{
            id         = $rowId
            title      = 'A row whose acceptance changed while its session was in flight'
            acceptance = $beforeAcceptance
            note       = 'fixture row: scripts/impl.txt is the declared file; the acceptance is edited on master mid-session'
            files      = @($declared)
            kind       = 'none'
            size       = 'small'
            budget     = 1
            origin     = 'fixture'
            status     = 'pending'
        }
    )
}

Write-Text (Join-Path $fixture 'docs\PLAN.json') ($plan | ConvertTo-Json -Depth 6)
Write-Text (Join-Path $fixture 'scripts\impl.txt') "base`n"
Write-Text (Join-Path $fixture 'scripts\gate-v1.ps1') $gateV1
Write-Text (Join-Path $fixture 'scripts\gate-v2.ps1') $gateV2
Write-Text (Join-Path $fixture 'README.md') "# Changed-acceptance fixture`n`nA throwaway repository used by tools/fixtures/changed-acceptance.`n"
Write-Text (Join-Path $fixture '.gitignore') "logs/`n"

# The stub session. It works in the task tree as a worker would, and - still while the driver waits for it to exit -
# edits the row's acceptance on master in the main tree and commits that: the instruction changes mid-job.
Write-Text $sessionScript @"
param([string]`$Tree, [string]`$Brief, [string]`$Main, [string]`$Id)
`$ErrorActionPreference = 'Stop'
foreach (`$v in @('GIT_AUTHOR_NAME','GIT_AUTHOR_EMAIL','GIT_COMMITTER_NAME','GIT_COMMITTER_EMAIL','GIT_CONFIG_PARAMETERS','GIT_DIR','GIT_WORK_TREE','GIT_INDEX_FILE')) {
    Remove-Item -LiteralPath ('Env:' + `$v) -ErrorAction SilentlyContinue
}
function Invoke-FixGit([string]`$Where, [string[]]`$A) {
    `$prev = `$ErrorActionPreference; `$ErrorActionPreference = 'Continue'
    try { `$o = & git -c commit.gpgsign=false -c user.name=fixture -c user.email=fixture@example.invalid -C `$Where @A 2>&1; `$c = `$LASTEXITCODE }
    finally { `$ErrorActionPreference = `$prev }
    if (`$c -ne 0) { throw ("stub git {0} failed: {1}" -f (`$A -join ' '), (`$o -join ' ')) }
}
function Write-Text([string]`$Path, [string]`$Text) {
    `$parent = Split-Path -Parent `$Path
    if (`$parent) { New-Item -ItemType Directory -Force -Path `$parent | Out-Null }
    [System.IO.File]::WriteAllText(`$Path, `$Text, (New-Object System.Text.UTF8Encoding(`$false)))
}
# 1. the delivered work, in the task tree, on the row's branch
Write-Text (Join-Path `$Tree 'scripts\impl.txt') "work`n"
Write-Text (Join-Path `$Tree ('docs\evidence\' + `$Id + '.md')) "# evidence`n`nThe stub session delivered scripts/impl.txt.`n"
`$ledgerPath = Join-Path `$Tree 'docs\PLAN.json'
`$ledger = Get-Content -Raw -Encoding utf8 -LiteralPath `$ledgerPath | ConvertFrom-Json
foreach (`$t in `$ledger.tasks) { if (`$t.id -eq `$Id) { `$t.status = 'done'; `$t | Add-Member -NotePropertyName result_note -NotePropertyValue 'stub session: delivered scripts/impl.txt' -Force } }
Write-Text `$ledgerPath (`$ledger | ConvertTo-Json -Depth 8)
Invoke-FixGit `$Tree @('add', '-A')
Invoke-FixGit `$Tree @('commit', '-q', '-m', ('stub: deliver ' + `$Id))
# 2. the instruction changes on master while this session is still in flight
`$mainLedger = Join-Path `$Main 'docs\PLAN.json'
`$txt = Get-Content -Raw -Encoding utf8 -LiteralPath `$mainLedger
`$doc = `$txt | ConvertFrom-Json
foreach (`$t in `$doc.tasks) { if (`$t.id -eq `$Id) { `$t.acceptance = '$afterAcceptance' } }
Write-Text `$mainLedger (`$doc | ConvertTo-Json -Depth 8)
Invoke-FixGit `$Main @('add', '--', 'docs/PLAN.json')
Invoke-FixGit `$Main @('commit', '-q', '-m', 'queue: the acceptance of a fixture row changed while its session was in flight')
exit 0
"@

Write-Text $fakeOmp @"
@echo off
echo %*>> "$argvLog"
powershell -NoProfile -ExecutionPolicy Bypass -File "$sessionScript" -Tree "%~2" -Brief "%~5" -Main "$fixture" -Id "$rowId"
exit /b %ERRORLEVEL%
"@

$null = GitIn $fixture @('init', '-q', '-b', 'master')
$null = GitIn $fixture @('config', 'user.name', 'changed-acceptance fixture')
$null = GitIn $fixture @('config', 'user.email', 'fixture@example.invalid')
$null = GitIn $fixture @('config', 'commit.gpgsign', 'false')
$null = GitIn $fixture @('add', '-A')
$null = GitIn $fixture @('commit', '-q', '-m', 'fixture: the row, its acceptance and the file it declares')
$null = GitIn $base @('init', '-q', '--bare', $origin)
$null = GitIn $fixture @('remote', 'add', 'origin', $origin)
$null = GitIn $fixture @('push', '-q', '-u', 'origin', 'master')

# A synthetic transcript so the round runs on the -Resume path.
$sessionDir = Join-Path $fixture (Join-Path '.git' (Join-Path 'plan-sessions' $rowId))
New-Item -ItemType Directory -Force -Path $sessionDir | Out-Null
Write-Text (Join-Path $sessionDir ($resumeId + '.jsonl')) ('{"type":"message","role":"user","content":"the earlier turn of this task"}' + "`n")

$beforeRowHash = Get-FileSha256 (Join-Path $fixture 'docs\PLAN.json')
$beforeAcceptanceHash = Get-Sha256 $beforeAcceptance
$afterAcceptanceHash = Get-Sha256 $afterAcceptance

# ONE REAL ROUND of the fleet's driver: -Resume against the synthetic transcript, a gate command that always passes
# (-Test), the stub session as -Omp, one row at most.
$testCommand = 'cmd /c exit 0'
$runnerArgs = @(
    '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', $Runner,
    '-Repo', $fixture, '-Main', 'master', '-Max', '1', '-Minutes', '3',
    '-Test', $testCommand, '-Omp', $fakeOmp, '-WorkRoot', $workRoot, '-Worker', 'fixture',
    '-Resume', $resumeId
)
$runnerCommandLine = 'powershell.exe ' + (($runnerArgs | ForEach-Object { if ($_ -match '\s') { '"' + $_ + '"' } else { $_ } }) -join ' ')
$roundLines = @(& powershell.exe @runnerArgs 2>&1 | ForEach-Object { "$_" })
$roundCode = $LASTEXITCODE
[System.IO.File]::WriteAllLines($roundOutput, $roundLines, (New-Object System.Text.UTF8Encoding($false)))

$planLogs = @(Get-ChildItem -LiteralPath (Join-Path $fixture 'logs') -Filter 'plan-*.log' -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime)
$planLog = if ($planLogs.Count) { $planLogs[$planLogs.Count - 1].FullName } else { '' }
$planText = if ($planLog) { Get-Content -Raw -LiteralPath $planLog } else { '' }
$roundText = ($roundLines -join "`n")

$afterRowHash = Get-FileSha256 (Join-Path $fixture 'docs\PLAN.json')
$mainRow = ((Get-Content -Raw -Encoding utf8 -LiteralPath (Join-Path $fixture 'docs\PLAN.json')) | ConvertFrom-Json).tasks | Where-Object { $_.id -eq $rowId }
$argvText = if (Test-Path -LiteralPath $argvLog) { (Get-Content -Raw -LiteralPath $argvLog) } else { '' }
$gateV1Ran = Test-Path -LiteralPath (Join-Path $markerDir 'gate-v1.ran')
$gateV2Ran = Test-Path -LiteralPath (Join-Path $markerDir 'gate-v2.ran')
$deliveredText = ''
try { $deliveredText = ((& git -C $fixture show 'HEAD:scripts/impl.txt' 2>&1) -join "`n").Trim() } catch { }

# The delivered commit against both acceptances, run after the round in the trunk tree (markers were read first).
$beforeGateCode = 1
$afterGateCode = 1
Push-Location -LiteralPath $fixture
try {
    $prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    try {
        $null = & powershell -NoProfile -File scripts/gate-v1.ps1 2>&1; $beforeGateCode = $LASTEXITCODE
        $null = & powershell -NoProfile -File scripts/gate-v2.ps1 2>&1; $afterGateCode = $LASTEXITCODE
    } finally { $ErrorActionPreference = $prev }
} finally { Pop-Location }

$refusalCheck = Test-DeliveryAcceptance $beforeAcceptance "$($mainRow.acceptance)"
$rowNoteNow = if ($mainRow -and $mainRow.PSObject.Properties['note']) { "$($mainRow.note)" } else { '' }
$rowResultNow = if ($mainRow -and $mainRow.PSObject.Properties['result_note']) { "$($mainRow.result_note)" } else { '' }
$allRoundText = $roundText + "`n" + $planText
$blockLines = @($allRoundText -split "\r?\n" | Where-Object { $_ -match '(?i)^\s*(blocked|refused)\b' -or $_ -match '(?i)refused to (land|merge)' -or $_ -match '(?i)blocked:' })
$refusalLines = @($blockLines | Where-Object { $_ -match '(?i)acceptance' })

Write-Output ("fixture: {0}" -f $base)
Write-Output ("runner:  {0}" -f $Runner)
Write-Output ("row:     {0} declares {1}" -f $rowId, $declared)
Write-Output ("runner-command: {0}" -f $runnerCommandLine)
Write-Output ("acceptance-before: {0}" -f $beforeAcceptance)
Write-Output ("acceptance-before-sha256: {0}" -f $beforeAcceptanceHash)
Write-Output ("acceptance-after: {0}" -f $afterAcceptance)
Write-Output ("acceptance-after-sha256: {0}" -f $afterAcceptanceHash)
Write-Output ("row-file-before-sha256: {0}" -f $beforeRowHash)
Write-Output ("row-file-after-sha256: {0}" -f $afterRowHash)
Write-Output ("master-row-acceptance-after-round: {0}" -f "$($mainRow.acceptance)")
Write-Output ("master-row-status-after-round: {0}" -f "$($mainRow.status)")
Write-Output ("master-row-result-note: {0}" -f $rowResultNow)
Write-Output ("expect: {0}" -f $Expect)
Write-Output ("delivered-impl-on-master: {0}" -f $deliveredText)
Write-Output ("driver-exit: {0}" -f $roundCode)
Write-Output ("argv: {0}" -f ($argvText.Trim() -replace '\s+', ' '))
Write-Output ("driver-ran-gate-v1: {0}" -f $(if ($gateV1Ran) { 'yes' } else { 'no' }))
Write-Output ("driver-ran-gate-v2: {0}" -f $(if ($gateV2Ran) { 'yes' } else { 'no' }))
Write-Output ("before-acceptance-exit-on-delivered-commit: {0}" -f $beforeGateCode)
Write-Output ("after-acceptance-exit-on-delivered-commit: {0}" -f $afterGateCode)
Write-Output ("delivery-recheck: {0}" -f $(if ($refusalCheck) { $refusalCheck } else { '(none)' }))
Write-Output ''

Check "the acceptance text changed (before hash differs from after hash)" (($beforeAcceptanceHash -ne $afterAcceptanceHash)) 'true'
Check "the row file changed (before hash differs from after hash)" (($beforeRowHash -ne $afterRowHash)) 'true'
Check "the round exited 0" $roundCode 0
Check-True "the session was invoked with --resume" ([bool]($argvText -match ('--resume\s+"?' + [regex]::Escape($resumeId)))) $argvText
Check "the session ran once" (@(Get-Content -LiteralPath $argvLog -ErrorAction SilentlyContinue | Where-Object { $_.Trim() }).Count) 1

# c. master keeps the edited acceptance after the round (in both modes: the edit is the person's, not the branch's)
Check "master holds the AFTER acceptance after the round" "$($mainRow.acceptance)" $afterAcceptance
if ($Expect -eq 'observed') {
    # d. the branch's commit landed (its work is in HEAD on master)
    Check "the session's delivered work is on master" $deliveredText 'work'
    Check-True "the row was recorded done by the driver" ($planText -match ('row: {0} is done at' -f [regex]::Escape($rowId)) -or $roundText -match ('row: {0} is done at' -f [regex]::Escape($rowId))) ("log: " + $planLog)

    # e. the driver executed neither acceptance command at delivery
    Check-True "the driver did not run the BEFORE acceptance gate" (-not $gateV1Ran) ("marker: " + $markerDir)
    Check-True "the driver did not run the AFTER acceptance gate" (-not $gateV2Ran) ("marker: " + $markerDir)

    # f. the delivered commit satisfies the old acceptance and fails the changed one
    Check "the delivered commit passes the BEFORE acceptance" $beforeGateCode 0
    Check "the delivered commit fails the AFTER acceptance" $afterGateCode 1

    # g. the round recorded no blocked or refused line naming the acceptance: it landed the row done
    Check-True "the round blocked or refused nothing" (@($blockLines).Count -eq 0) (($blockLines | Select-Object -First 3) -join ' | ')
    Check-True "no round line refuses or re-checks the changed acceptance" (@($refusalLines).Count -eq 0) (($refusalLines | Select-Object -First 3) -join ' | ')
} else {
    # the delivery gate the runner-seat follow-up asks for: refuse by name, land nothing
    Check "the delivered commit did NOT land on master" $deliveredText 'base'
    Check-True "the row was NOT recorded done" (-not ($planText -match ('row: {0} is done at' -f [regex]::Escape($rowId))) -and -not ($roundText -match ('row: {0} is done at' -f [regex]::Escape($rowId)))) ("log: " + $planLog)
    Check-True "the round blocked or refused the row naming the changed acceptance" (@($refusalLines).Count -gt 0) (($blockLines | Select-Object -First 3) -join ' | ')
    $refusalText = $allRoundText + "`n" + $rowNoteNow + "`n" + $rowResultNow
    Check-True "the refusal names both acceptance hashes" ([bool]($refusalText -match $beforeAcceptanceHash.Substring(0, 12)) -and [bool]($refusalText -match $afterAcceptanceHash.Substring(0, 12))) (($refusalLines | Select-Object -First 3) -join ' | ')
    Check-True "the row's recorded status is not done" ("$($mainRow.status)" -ne 'done') "$($mainRow.status)"
}

# h. negative control: a delivery re-check would refuse here, naming both hashes, and stays silent when unchanged
Check-True "a delivery re-check refuses the changed acceptance" ([bool]($refusalCheck -match 'acceptance changed while the session was in flight')) "$refusalCheck"
Check-True "the refusal names both acceptance hashes" ([bool]($refusalCheck -match $beforeAcceptanceHash.Substring(0, 12)) -and [bool]($refusalCheck -match $afterAcceptanceHash.Substring(0, 12))) "$refusalCheck"
Check-True "the same re-check passes when the acceptance is unchanged" ($null -eq (Test-DeliveryAcceptance $beforeAcceptance $beforeAcceptance)) ''

Write-Output ''
Write-Output ("checks: {0}; failed: {1}" -f $script:checks, $script:failed)

if ($KeepFixture) {
    Write-Output ("kept: {0}" -f $base)
} else {
    for ($i = 0; $i -lt 5; $i++) {
        try { Remove-Item -LiteralPath $base -Recurse -Force -ErrorAction Stop; break } catch { Start-Sleep -Milliseconds 200 }
    }
}

if ($script:failed -gt 0) { exit 1 }
exit 0
