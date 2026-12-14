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

    # A rounds.ps1 stand-in that would leave a marker if the tick launched a round.
    $roundsMarker = Join-Path $here 'tools\rounds-called.txt'
    Write-Utf8 (Join-Path $here 'tools\rounds.ps1') @'
param()
Set-Content -LiteralPath (Join-Path $PSScriptRoot 'rounds-called.txt') -Value 'called'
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
} catch {
    $failed++
    Write-Host ("fleet-round-test: FAIL - threw: {0}" -f $_.Exception.Message)
} finally {
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host ('checks: {0}; failed: {1}' -f $checks, $failed)
if ($failed -gt 0) { exit 1 }
Write-Host 'test-fleet-round: PASS - an open PR holds its row with the review line and no round; another row or an empty list runs; unread lists run and say unread'
exit 0
