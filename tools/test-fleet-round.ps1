# A fleet tick does not spend a round on a row an open pull request already holds, and an unread pull-request list
# never counts as a reason to skip.
#
# fixture: a throwaway registry (devloop.json) naming one repository whose origin is a GitHub slug, a stub
# plan-status.ps1 that prints `pending 1` and `next: <row>`, a stand-in gh.cmd that prints one JSON list, and a
# stand-in rounds.ps1 that leaves a marker if it is called. tools/fleet-round.ps1 -DecisionOnly is run against it:
#   1. open PR headRefName plan/m2-aim-missiles and next: m2-aim-missiles
#        -> skip=true, line `review: m2-aim-missiles awaits pull request #1`, no round launched (no marker)
#   2. the same PR and next: m3-aim-missiles
#        -> skip=false
#   3. empty open-PR list and next: m2-aim-missiles
#        -> skip=false
#   4. gh missing (a path that does not exist)
#        -> skip=false, output says the list was unread, never skip=true
#   5. gh exits non-zero
#        -> skip=false, output says the list was unread, never skip=true
#   6. a real launch against a stand-in rounds script (-MinFreeGiB 0 -MinCommitGiB 0)
#        -> fleet-round -Only harness-lab -Minutes 45 passes -Minutes 45; without -Minutes it passes 60
#   7. the same for tools/overnight.ps1 -Minutes 45 against a stand-in fleet-round
#        -> fleet-round is called with -Minutes 45
#
# Usage:
#   powershell -NoProfile -File tools/test-fleet-round.ps1
#
# Exit 0 only when every assertion holds; each failure is printed as `fleet-round-test: FAIL ...`.

[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$root = Join-Path $env:TEMP ('fleet-round-test-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$fleetRound = Join-Path $PSScriptRoot 'fleet-round.ps1'
$checks = 0
$failed = 0

function Assert-Check([string]$Name, [bool]$Condition, [string]$Detail) {
    $script:checks++
    if ($Condition) {
        Write-Host ("fleet-round-test: ok {0}" -f $Name)
    } else {
        $script:failed++
        Write-Host ("fleet-round-test: FAIL - {0} ({1})" -f $Name, $Detail)
    }
}

function Write-Utf8([string]$Path, [string]$Text) {
    $dir = Split-Path -Parent $Path
    if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
    [System.IO.File]::WriteAllText($Path, $Text, (New-Object System.Text.UTF8Encoding($false)))
}

function Has-Line([string]$Text, [string]$Expected) {
    return @($Text -split "`n" | Where-Object { $_.Trim() -ceq $Expected }).Count -gt 0
}

function Invoke-Decision([string]$NextRow, [string]$PrJson, [string]$GhPath) {
    Write-Utf8 $nextRowPath $NextRow
    if ($null -ne $PrJson) { Write-Utf8 $responsePath $PrJson }
    $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $fleetRound -DecisionOnly -Only fixture -Here $here -PlanStatus $planStatus -Gh $GhPath 2>&1
    $code = $LASTEXITCODE
    return [pscustomobject]@{
        code = $code
        text = (((@($out) | ForEach-Object { "$_" }) -join "`n") -replace "`r", '').Trim()
    }
}

try {
    if (-not (Test-Path -LiteralPath $fleetRound)) { throw ("fleet-round.ps1 is missing at {0}" -f $fleetRound) }

    $here = Join-Path $root 'here'
    $repo = Join-Path $root 'repo'
    $bin = Join-Path $root 'bin'
    $badBin = Join-Path $root 'bad-bin'
    New-Item -ItemType Directory -Force -Path $here, $repo, $bin, $badBin | Out-Null

    & git -C $repo init -q 2>$null | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'git init failed in the fixture repository' }
    & git -C $repo remote add origin 'https://github.com/kevinelong/fleet-round-fixture.git' 2>$null | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'git remote add failed in the fixture repository' }

    $registry = Join-Path $here 'devloop.json'
    Write-Utf8 $registry (@{ projects = @(@{ name = 'fixture'; path = $repo }) } | ConvertTo-Json -Depth 5)

    $planStatus = Join-Path $root 'plan-status.ps1'
    $nextRowPath = Join-Path $root 'next-row.txt'
    Write-Utf8 $planStatus @'
param([string]$Repo)
$next = (Get-Content -LiteralPath (Join-Path $PSScriptRoot 'next-row.txt') -ErrorAction Stop | Select-Object -First 1).Trim()
Write-Output 'pending 1 | running 0 | done 0 | blocked 0 of 1'
Write-Output ("next: {0} (size small, files tools/x.ps1; 0 passed over)" -f $next)
'@

    # A rounds.ps1 stand-in that records the arguments it was called with, so the minute budget crossing the
    # fleet-round boundary can be read back.
    $roundsMarker = Join-Path $here 'tools\rounds-called.txt'
    Write-Utf8 (Join-Path $here 'tools\rounds.ps1') @'
param([int]$Max = 0, [int]$MaxPending = 0, [string[]]$Only = @(), [int]$Minutes = -1)
[System.IO.File]::WriteAllText((Join-Path $PSScriptRoot 'rounds-called.txt'), 'called')
$record = [pscustomobject]@{ Max = $Max; MaxPending = $MaxPending; Only = @($Only); Minutes = $Minutes }
[System.IO.File]::WriteAllText((Join-Path $PSScriptRoot 'rounds-args.json'), ($record | ConvertTo-Json -Compress))
'@

    $responsePath = Join-Path $bin 'gh-response.json'
    Write-Utf8 (Join-Path $bin 'gh.cmd') @'
@echo off
type "%~dp0gh-response.json"
exit /b 0
'@
    Write-Utf8 (Join-Path $badBin 'gh.cmd') @'
@echo off
echo gh failed 1>&2
exit /b 3
'@
    $missingGh = Join-Path $root 'no-such-gh.cmd'

    # 1. Open PR holds the row the plan-status names.
    $r = Invoke-Decision 'm2-aim-missiles' '[{"number":1,"headRefName":"plan/m2-aim-missiles"}]' (Join-Path $bin 'gh.cmd')
    Assert-Check 'held row answers skip=true' ($r.code -eq 0 -and (Has-Line $r.text 'skip=true')) ("exit {0}: {1}" -f $r.code, $r.text)
    Assert-Check 'held row names the review line' (Has-Line $r.text 'review: m2-aim-missiles awaits pull request #1') $r.text
    Assert-Check 'held row launches no round' (-not (Test-Path -LiteralPath $roundsMarker)) 'rounds stand-in was called'

    # 2. Same open PR, but the project's next row is a different row.
    $r = Invoke-Decision 'm3-aim-missiles' '[{"number":1,"headRefName":"plan/m2-aim-missiles"}]' (Join-Path $bin 'gh.cmd')
    Assert-Check 'other next row answers skip=false' ($r.code -eq 0 -and (Has-Line $r.text 'skip=false') -and -not (Has-Line $r.text 'skip=true')) ("exit {0}: {1}" -f $r.code, $r.text)

    # 3. Open-PR list is empty.
    $r = Invoke-Decision 'm2-aim-missiles' '[]' (Join-Path $bin 'gh.cmd')
    Assert-Check 'empty PR list answers skip=false' ($r.code -eq 0 -and (Has-Line $r.text 'skip=false') -and -not (Has-Line $r.text 'skip=true')) ("exit {0}: {1}" -f $r.code, $r.text)

    # 4. gh is missing: unread, never skip=true.
    $r = Invoke-Decision 'm2-aim-missiles' $null $missingGh
    Assert-Check 'missing gh answers skip=false' ($r.code -eq 0 -and (Has-Line $r.text 'skip=false') -and -not (Has-Line $r.text 'skip=true')) ("exit {0}: {1}" -f $r.code, $r.text)
    Assert-Check 'missing gh says the list was unread' ($r.text -match '(?i)unread') $r.text

    # 5. gh exits non-zero: unread, never skip=true.
    $r = Invoke-Decision 'm2-aim-missiles' $null (Join-Path $badBin 'gh.cmd')
    Assert-Check 'non-zero gh answers skip=false' ($r.code -eq 0 -and (Has-Line $r.text 'skip=false') -and -not (Has-Line $r.text 'skip=true')) ("exit {0}: {1}" -f $r.code, $r.text)
    Assert-Check 'non-zero gh says the list was unread' ($r.text -match '(?i)unread') $r.text

    Assert-Check 'no round was launched in any case' (-not (Test-Path -LiteralPath $roundsMarker)) 'rounds stand-in was called'

    # 5b. The rotation must find a pending row beyond the old first-six window. Measured 2026-12-17: last=fc and
    # the six projects after fc were empty while lumen waited 7+ positions back; every tick skipped and last never
    # advanced, so nothing could ever run again.
    $rotHere = Join-Path $root 'rot-here'
    $rotPlan = Join-Path $root 'rot-plan-status.ps1'
    New-Item -ItemType Directory -Force -Path $rotHere, (Join-Path $root 'proj1') | Out-Null
    & git -C (Join-Path $root 'proj1') init -q 2>$null | Out-Null
    & git -C (Join-Path $root 'proj1') remote add origin 'https://github.com/kevinelong/rot-fixture.git' 2>$null | Out-Null
    $rotProjects = @(1..8 | ForEach-Object { @{ name = "proj$_"; path = (Join-Path $root "proj$_") } })
    Write-Utf8 (Join-Path $rotHere 'devloop.json') (@{ projects = $rotProjects } | ConvertTo-Json -Depth 5)
    New-Item -ItemType Directory -Force -Path (Join-Path $rotHere 'logs') | Out-Null
    Write-Utf8 (Join-Path $rotHere 'logs\fleet-round-state.json') '{"last":"proj1","at":"2026-12-17 09:00:00"}'
    Write-Utf8 $rotPlan @'
param([string]$Repo)
if ((Split-Path -Leaf $Repo) -eq 'proj1') {
    Write-Output 'pending 1 | running 0 | done 0 | blocked 0 of 1'
    Write-Output 'next: r1 (size small, files tools/x.ps1; 0 passed over)'
} else {
    Write-Output 'pending 0 | running 0 | done 1 | blocked 0 of 1'
}
'@
    Write-Utf8 $responsePath '[]'
    $rotOut = & powershell -NoProfile -ExecutionPolicy Bypass -File $fleetRound -DecisionOnly -Here $rotHere -PlanStatus $rotPlan -Gh (Join-Path $bin 'gh.cmd') 2>&1
    $rotText = ((@($rotOut) | ForEach-Object { "$_" }) -join "`n") -replace "`r", ''
    Assert-Check 'rotation scans past the first six projects' ($LASTEXITCODE -eq 0 -and (Has-Line $rotText 'skip=false') -and ($rotText -match 'rotation: proj1 \(after proj1\)')) ("exit {0}: {1}" -f $LASTEXITCODE, $rotText)

    # 6. The minute budget reaches the rounds script: fleet-round -Minutes 45 forwards -Minutes 45; without -Minutes
    # it forwards rounds.ps1's own default 60. Gates are zeroed and the fixture Here keeps the lock and pid scan in
    # temp; the stand-in gh reports no open pull requests so the row is run.
    $launchHere = Join-Path $root 'launch'
    $launchRepo = Join-Path $root 'launch-repo'
    New-Item -ItemType Directory -Force -Path $launchHere, $launchRepo | Out-Null
    & git -C $launchRepo init -q 2>$null | Out-Null
    & git -C $launchRepo remote add origin 'https://github.com/kevinelong/fleet-round-launch-fixture.git' 2>$null | Out-Null
    Write-Utf8 (Join-Path $launchHere 'devloop.json') (@{ projects = @(@{ name = 'harness-lab'; path = $launchRepo }) } | ConvertTo-Json -Depth 5)
    Write-Utf8 $nextRowPath 'm2-aim-missiles'
    Write-Utf8 $responsePath '[]'
    Write-Utf8 (Join-Path $launchHere 'tools\rounds.ps1') @'
param([int]$Max = 0, [int]$MaxPending = 0, [string[]]$Only = @(), [int]$Minutes = -1)
$record = [pscustomobject]@{ Max = $Max; MaxPending = $MaxPending; Only = @($Only); Minutes = $Minutes }
[System.IO.File]::WriteAllText((Join-Path $PSScriptRoot 'rounds-args.json'), ($record | ConvertTo-Json -Compress))
'@

    $launchArgs = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', $fleetRound, '-Only', 'harness-lab', '-Here', $launchHere, '-PlanStatus', $planStatus, '-Gh', (Join-Path $bin 'gh.cmd'), '-MinFreeGiB', '0', '-MinCommitGiB', '0')
    $withMinutes = $launchArgs + @('-Minutes', '45')
    $null = & powershell @withMinutes 2>&1
    $launchCode = $LASTEXITCODE
    $argsPath = Join-Path $launchHere 'tools\rounds-args.json'
    Assert-Check 'fleet-round -Minutes 45 launches rounds' ($launchCode -eq 0 -and (Test-Path -LiteralPath $argsPath)) ("exit {0}; args file present: {1}" -f $launchCode, (Test-Path -LiteralPath $argsPath))
    if (Test-Path -LiteralPath $argsPath) {
        $got = Get-Content -Raw -LiteralPath $argsPath | ConvertFrom-Json
        Assert-Check 'fleet-round forwards -Minutes 45 to rounds' ($got.Minutes -eq 45 -and (@($got.Only) -contains 'harness-lab')) ("args: {0}" -f (Get-Content -Raw -LiteralPath $argsPath))
    }

    Remove-Item -LiteralPath $argsPath -ErrorAction SilentlyContinue
    $null = & powershell @launchArgs 2>&1
    $launchCode = $LASTEXITCODE
    Assert-Check 'fleet-round without -Minutes launches rounds' ($launchCode -eq 0 -and (Test-Path -LiteralPath $argsPath)) ("exit {0}; args file present: {1}" -f $launchCode, (Test-Path -LiteralPath $argsPath))
    if (Test-Path -LiteralPath $argsPath) {
        $got = Get-Content -Raw -LiteralPath $argsPath | ConvertFrom-Json
        Assert-Check 'fleet-round defaults -Minutes to 60 for rounds' ($got.Minutes -eq 60) ("args: {0}" -f (Get-Content -Raw -LiteralPath $argsPath))
    }

    # 8. A leftover lock file naming a live pid that is NOT holding it must not refuse the launch. Measured
    # 2026-12-15: logs/fleet-round.lock still named pid 8004 from the 10:29 round, which by 10:32 was Firefox,
    # so every scheduled tick from 10:44 to 15:14 exited 0 in 2 s and no round ran. A lock actually held open by a
    # live runner is still refused, by name, with no round launched.
    $lockFile = Join-Path $launchHere 'logs\fleet-round.lock'
    Remove-Item -LiteralPath $argsPath -ErrorAction SilentlyContinue
    Write-Utf8 $lockFile "$PID"
    $null = & powershell @launchArgs 2>&1
    $staleCode = $LASTEXITCODE
    Assert-Check 'stale lock naming a live unrelated pid still launches rounds' ($staleCode -eq 0 -and (Test-Path -LiteralPath $argsPath)) ("exit {0}; args file present: {1}" -f $staleCode, (Test-Path -LiteralPath $argsPath))
    Remove-Item -LiteralPath $argsPath -ErrorAction SilentlyContinue
    $held = [System.IO.File]::Open($lockFile, [System.IO.FileMode]::Create, [System.IO.FileAccess]::Write, [System.IO.FileShare]::Read)
    try {
        $heldBytes = [System.Text.Encoding]::UTF8.GetBytes("$PID")
        $held.Write($heldBytes, 0, $heldBytes.Length)
        $held.Flush()
        $heldOut = & powershell @launchArgs 2>&1
        $heldCode = $LASTEXITCODE
    } finally { $held.Dispose() }
    $heldText = ((@($heldOut) | ForEach-Object { "$_" }) -join ' | ')
    Assert-Check 'held lock refuses the launch and names the holder' ($heldCode -eq 0 -and $heldText -match 'another runner holds fleet-round\.lock' -and -not (Test-Path -LiteralPath $argsPath)) ("exit {0}; {1}" -f $heldCode, $heldText)
    Remove-Item -LiteralPath $lockFile -ErrorAction SilentlyContinue

    # 7. overnight.ps1 -Minutes 45 still hands the budget to fleet-round.
    $ovHere = Join-Path $root 'overnight'
    New-Item -ItemType Directory -Force -Path $ovHere | Out-Null
    Write-Utf8 (Join-Path $ovHere 'devloop.json') (@{ projects = @(@{ name = 'harness-lab'; path = $launchRepo }) } | ConvertTo-Json -Depth 5)
    $ovFleetArgs = Join-Path $root 'overnight-fleet-args.json'
    $ovFleet = Join-Path $root 'standin-fleet-round.ps1'
    Write-Utf8 $ovFleet @'
param([string[]]$Only = @(), [int]$Max = 0, [int]$MaxPending = 0, [int]$Minutes = -1)
$record = [pscustomobject]@{ Only = @($Only); Max = $Max; MaxPending = $MaxPending; Minutes = $Minutes }
[System.IO.File]::WriteAllText((Join-Path $PSScriptRoot 'overnight-fleet-args.json'), ($record | ConvertTo-Json -Compress))
Write-Output 'skip: stand-in'
exit 0
'@
    $ovPlanStatus = Join-Path $root 'overnight-plan-status.ps1'
    Write-Utf8 $ovPlanStatus @'
param([string]$Repo)
Write-Output 'pending 2 | running 0 | done 0 | blocked 0 of 2'
Write-Output 'next: m2-aim-missiles (size small, files tools/x.ps1; 0 passed over)'
'@
    # A live overnight loop on the machine makes tools/overnight.ps1's singleton guard refuse a second launch, so the
    # script is run in-process with the host-process probe stubbed to report no live loop: this checks the -Minutes
    # forwarding, not the guard.
    $overnight = Join-Path $PSScriptRoot 'overnight.ps1'
    function Get-CimInstance { throw 'stubbed by test-fleet-round' }
    try {
        $ovOut = & $overnight -Once -Until '23:59' -Minutes 45 -Here $ovHere -FleetRound $ovFleet -PlanStatus $ovPlanStatus -Only harness-lab 2>&1
    } finally {
        Remove-Item -LiteralPath Function:\Get-CimInstance -ErrorAction SilentlyContinue
    }
    Assert-Check 'overnight -Minutes 45 reaches fleet-round' (Test-Path -LiteralPath $ovFleetArgs) ("{0}" -f (($ovOut | ForEach-Object { "$_" }) -join ' | '))
    if (Test-Path -LiteralPath $ovFleetArgs) {
        $got = Get-Content -Raw -LiteralPath $ovFleetArgs | ConvertFrom-Json
        Assert-Check 'overnight forwards -Minutes 45' ($got.Minutes -eq 45) ("args: {0}" -f (Get-Content -Raw -LiteralPath $ovFleetArgs))
    }
} catch {
    $failed++
    Write-Host ("fleet-round-test: FAIL - threw: {0}" -f $_.Exception.Message)
} finally {
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host ('checks: {0}; failed: {1}' -f $checks, $failed)
if ($failed -gt 0) { exit 1 }
Write-Host 'test-fleet-round: PASS - an open PR holds its row with the review line and no round; another row or an empty list runs; unread lists run and say unread; the minute budget crosses fleet-round (default 60, or 45 from overnight)'
exit 0
