# The manager's own measurement must count an open plan/* pull request nobody labelled: with one waiting, the loop has
# something to read and must not skip the cycle, while a needs-human PR stays held and a non-plan PR is neither.
#
# This builds a throwaway registry, a stub plan-status.ps1, a git repository whose origin is a GitHub slug and a stand-in
# gh.cmd on PATH that answers with one JSON list per case, then runs tools/manager-loop.ps1 -DryRun against each.
#
# Usage:
#   powershell -NoProfile -File tools/test-manager-loop.ps1
#
# Exit 0 only when every assertion holds; each failure is printed as `manager-loop-test: FAIL ...`.

[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$root = Join-Path $env:TEMP ('manager-loop-test-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$manager = Join-Path $PSScriptRoot 'manager-loop.ps1'
$logsDir = Join-Path (Split-Path -Parent $PSScriptRoot) 'logs'
$memoPath = Join-Path $logsDir 'manager-last.json'
$problems = @()
$savedMemo = $null
$oldPath = $env:PATH

function Write-Utf8([string]$Path, [string]$Text) {
    $dir = Split-Path -Parent $Path
    if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
    [System.IO.File]::WriteAllText($Path, $Text, (New-Object System.Text.UTF8Encoding($false)))
}

function Check([string]$Name, [bool]$Ok, [string]$Detail) {
    if ($Ok) {
        Write-Host ("manager-loop-test: PASS - {0}" -f $Name)
    } else {
        $script:problems += ("{0}: {1}" -f $Name, $Detail)
        Write-Host ("manager-loop-test: FAIL - {0} ({1})" -f $Name, $Detail)
    }
}

try {
    if (-not (Test-Path -LiteralPath $manager)) { throw ("manager-loop.ps1 is missing at {0}" -f $manager) }

    # Preserve any memo the worktree already held: a stale signature would otherwise skip a cycle for a reason the test
    # is not measuring. -DryRun never writes one, so restoring it is enough.
    if (Test-Path -LiteralPath $memoPath) {
        $savedMemo = Get-Content -Raw -LiteralPath $memoPath
        Remove-Item -LiteralPath $memoPath -Force
    }

    New-Item -ItemType Directory -Force -Path $root | Out-Null
    $repo = Join-Path $root 'fixture-repo'
    $bin = Join-Path $root 'bin'
    New-Item -ItemType Directory -Force -Path $repo | Out-Null
    New-Item -ItemType Directory -Force -Path $bin | Out-Null

    & git -C $repo init -q 2>$null | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "git init failed in the fixture repository" }
    & git -C $repo remote add origin 'https://github.com/kevinelong/manager-loop-fixture.git' 2>$null | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "git remote add failed in the fixture repository" }

    $planStatus = Join-Path $root 'plan-status.ps1'
    Write-Utf8 $planStatus @'
param([string]$Repo)
Write-Output 'pending 2 | running 0 | done 0 | blocked 0'
'@

    $registry = Join-Path $root 'devloop.json'
    Write-Utf8 $registry (@{ projects = @(@{ name = 'fixture'; path = $repo }) } | ConvertTo-Json -Depth 4)

    $responsePath = Join-Path $bin 'gh-response.json'
    Write-Utf8 (Join-Path $bin 'gh.cmd') (@'
@echo off
type "%~dp0gh-response.json"
'@)

    $env:PATH = "$bin;$oldPath"

    function Invoke-Manager([string]$PrJson, [string]$Case) {
        Write-Utf8 $responsePath $PrJson
        $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $manager -DryRun -Cycles 1 -Registry $registry -PlanStatus $planStatus 2>&1
        $code = $LASTEXITCODE
        return @{ code = $code; text = (($out | Out-String).Trim()) }
    }

    # 1. One open unlabelled plan/* pull request and a non-empty queue: review=1 and the cycle runs.
    $r = Invoke-Manager '[{"number":41,"title":"plan/some-row: a change","labels":[],"headRefName":"plan/some-row"}]' 'review'
    Check 'review PR counts as review=1' ($r.text -match 'held=0 review=1') $r.text
    Check 'review PR does not skip the cycle' (($r.text -notmatch 'nothing to manage') -and ($r.text -match 'session starting')) $r.text
    Check 'review case exits 0' ($r.code -eq 0) ("exit {0}: {1}" -f $r.code, $r.text)

    # 2. No pull request at all and a non-empty queue: skips exactly as before (nothing to manage, no session).
    $r = Invoke-Manager '[]' 'none'
    Check 'no PR prints review=0' ($r.text -match 'held=0 review=0') $r.text
    Check 'no PR with non-empty queue skips' (($r.text -match 'nothing to manage') -and ($r.text -notmatch 'session starting')) $r.text
    Check 'empty PR case exits 0' ($r.code -eq 0) ("exit {0}: {1}" -f $r.code, $r.text)

    # 3. A needs-human plan PR is held (not review), and an unlabelled non-plan PR is not held.
    $r = Invoke-Manager '[{"number":42,"title":"held plan","labels":[{"name":"needs-human"}],"headRefName":"plan/held-row"},{"number":43,"title":"unlabelled other","labels":[],"headRefName":"feature/other"}]' 'held'
    Check 'held counts only needs-human PRs' ($r.text -match 'held=1 review=0') $r.text
    Check 'held PR runs the cycle' ($r.text -match 'session starting') $r.text
    Check 'held case exits 0' ($r.code -eq 0) ("exit {0}: {1}" -f $r.code, $r.text)

    # 4. Two plan PRs in one repository's JSON list (measured 2026-12-14 on lumen): PS 5.1 ConvertFrom-Json emits the
    # array as one object, so the naive @() wrap saw one nested Object[] and counted review=1 instead of 2.
    $r = Invoke-Manager '[{"number":44,"title":"plan/first","labels":[],"headRefName":"plan/first"},{"number":45,"title":"plan/second","labels":[],"headRefName":"plan/second"}]' 'two-reviews'
    Check 'two review PRs count as review=2' ($r.text -match 'held=0 review=2') $r.text
    Check 'two review PRs run the cycle' ($r.text -match 'session starting') $r.text
    Check 'two-review case exits 0' ($r.code -eq 0) ("exit {0}: {1}" -f $r.code, $r.text)
} finally {
    $env:PATH = $oldPath
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
    if ($null -ne $savedMemo) {
        Write-Utf8 $memoPath $savedMemo
    }
}

if ($problems.Count) {
    Write-Host ("manager-loop-test: {0} failure(s)" -f $problems.Count)
    exit 1
}
Write-Host 'manager-loop-test: all passed'
exit 0
