# The acceptance test for a-round-that-landed-nothing-is-not-reported-as-a-success (2026-12-14).
#
# What it proves, through the real tools/rounds.ps1 against throwaway fixture repositories and a stub runner that
# prints a runner-shaped round output and exits 0 (the shape the real driver leaves after a refused merge or a
# stopped-before-starting):
#   1. `merge refused (not a conflict): <row> - ...` with `done=0` is reported as `refused - <project>: row <row>
#      refused`, is not reported as `ran - <project>: round finished`, adds to the refused count, and the pass exits
#      non-zero.
#   2. A summary with `done=1` is still reported as `ran - <project>: round finished, exit 0`, even with a refusal
#      line above it.
#   3. `stopped before starting: the working tree is not clean` with `done=0` names the project as refused, is not
#      reported as `ran`, and its refused count is at least 1.
#
# Exits 0 only when every assertion holds.

$ErrorActionPreference = 'Stop'
$root = Join-Path $env:TEMP ('test-rounds-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$roundsPath = Join-Path $PSScriptRoot 'rounds.ps1'
$failures = @()
$transcript = @()

$stubBody = @'
param(
    [string]$Repo = '',
    [string]$Main = 'master',
    [int]$Max = 1,
    [int]$Minutes = 60,
    [string]$Test = '',
    [string]$DependencyStore = '',
    [string]$Omp = '',
    [int]$MaxPending = 0
)
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
[System.IO.File]::WriteAllText((Join-Path $here 'seen-test.txt'), "$Test")
if (Test-Path -LiteralPath (Join-Path $here 'stderr-noise.txt')) {
    [Console]::Error.Write("#< CLIXML`n<Objs Version=`"1.1.0.1`"><Obj S=`"progress`">" + ("x" * 13000))
}
Get-Content -Raw -Encoding UTF8 -LiteralPath (Join-Path $here 'round-output.txt')
exit 0
'@

function New-Fixture([string]$DirName, [string]$OutputText, [string]$TestCommand = 'cmd /c exit 0') {
    $repo = Join-Path $root $DirName
    New-Item -ItemType Directory -Force -Path (Join-Path $repo 'docs') | Out-Null
    [System.IO.File]::WriteAllText((Join-Path $repo 'docs\PLAN.json'), (@{ tasks = @(
        @{ id = 'fixture-row'; status = 'pending'; title = 'fixture: a pending row'; files = @('x.txt') }
    ) } | ConvertTo-Json -Depth 6))
    [System.IO.File]::WriteAllText((Join-Path $repo 'README.md'), "fixture repository for the rounds refusal test`n")
    [System.IO.File]::WriteAllText((Join-Path $repo 'round-output.txt'), $OutputText)
    $stub = Join-Path $repo 'stub-runner.ps1'
    [System.IO.File]::WriteAllText($stub, $stubBody)
    $registry = Join-Path $repo 'registry.json'
    [System.IO.File]::WriteAllText($registry, (@{ runner = $stub; projects = @(@{ name = 'fixture'; path = $repo; test = $TestCommand; branch = 'master' }) } | ConvertTo-Json -Depth 6))
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $null = & git -C $repo init -q -b master 2>&1
        $null = & git -C $repo config user.name rounds-test 2>&1
        $null = & git -C $repo config user.email test@example.invalid 2>&1
        $null = & git -C $repo config core.autocrlf false 2>&1
        $null = & git -C $repo add -A 2>&1
        $null = & git -C $repo commit -q -m 'fixture: base' 2>&1
    } finally { $ErrorActionPreference = $previous }
    return [pscustomobject]@{ name = 'fixture'; repo = $repo; registry = $registry }
}

function Invoke-Rounds([object]$Fixture) {
    $env:ROUNDS_SELFTEST_ROOT = $root
    try {
        $lines = @(& powershell -NoProfile -ExecutionPolicy Bypass -File $roundsPath -Registry $Fixture.registry -Only $Fixture.name -Max 1 -Minutes 1 2>&1)
        $code = $LASTEXITCODE
    } finally {
        Remove-Item Env:ROUNDS_SELFTEST_ROOT -ErrorAction SilentlyContinue
    }
    return [pscustomobject]@{ code = $code; text = (($lines | ForEach-Object { "$_" }) -join "`n") }
}

function Get-RefusedCount([string]$Text) {
    $m = [regex]::Match($Text, '(?m)^rounds:[^\r\n]*,\s*(\d+)\s+refused\s*$')
    if (-not $m.Success) { return -1 }
    return [int]$m.Groups[1].Value
}

try {
    # --- case 1: merge refused with done=0 ----------------------------------------------------------------------
    $mergeRefused = @(
        '  union refused: m2-aim-missiles - git failed the merge and no path conflicts',
        '  merge refused (not a conflict): m2-aim-missiles - git failed the merge and no path conflicts',
        '  kept tree: C:\fixture\m2-aim-missiles (branch plan/m2-aim-missiles, log plan.log)',
        '  released m2-aim-missiles unclaimed by w1 in C:\fixture\logs\plan-state.db - the status is not a tracked file',
        '  plan-loop: 0 task(s) done, master tests green',
        '  summary: rounds=0 done=0 review=0 blocked=0 refused=0 minutes=8.8 runner=abc thinking=high nothing runnable (pending=4)',
        '  plan loop finished after 0 task(s)'
    ) -join "`n"
    $one = New-Fixture 'merge-refused' $mergeRefused
    $run = Invoke-Rounds $one
    $transcript += @('case 1 (merge refused, done=0):', $run.text)
    if ($run.code -eq 0) { $failures += 'case 1: a pass holding only a refused round exited 0' }
    if ($run.text -notmatch '(?m)^refused - fixture: row m2-aim-missiles refused - git failed the merge and no path conflicts') {
        $failures += 'case 1: the report did not name m2-aim-missiles as refused'
    }
    if ($run.text -match 'ran - fixture: round finished') {
        $failures += 'case 1: a refused round printed "ran - fixture: round finished"'
    }
    if ((Get-RefusedCount $run.text) -lt 1) {
        $failures += 'case 1: the summary refused count is not at least 1'
    }

    # --- case 2: done=1 is still a round that ran ---------------------------------------------------------------
    $doneOne = @(
        '  union refused: m2-aim-missiles - git failed the merge and no path conflicts',
        '  merge refused (not a conflict): m2-aim-missiles - git failed the merge and no path conflicts',
        '  summary: rounds=1 done=1 review=0 blocked=0 refused=0 minutes=5.0 runner=abc thinking=high',
        '  plan loop finished after 1 task(s)'
    ) -join "`n"
    $two = New-Fixture 'done-one' $doneOne
    $run2 = Invoke-Rounds $two
    $transcript += @('case 2 (summary done=1):', $run2.text)
    if ($run2.code -ne 0) { $failures += ("case 2: a round with done=1 exited {0}, not 0" -f $run2.code) }
    if ($run2.text -notmatch '(?m)^ran - fixture: round finished, exit 0$') {
        $failures += 'case 2: a round whose summary reads done=1 was not printed as "ran - fixture: round finished, exit 0"'
    }

    # --- case 3: stopped before starting with done=0 ------------------------------------------------------------
    $stoppedBefore = @(
        '  stopped before starting: the working tree is not clean: commit or stash before running the plan',
        '  released m2-aim-missiles unclaimed by w1 in C:\fixture\logs\plan-state.db - the status is not a tracked file',
        '  plan-loop: 0 task(s) done, master tests green',
        '  summary: rounds=0 done=0 review=0 blocked=0 refused=0 minutes=0 runner=abc thinking=high',
        '  plan loop finished after 0 task(s)'
    ) -join "`n"
    $three = New-Fixture 'stopped-before' $stoppedBefore
    $run3 = Invoke-Rounds $three
    $transcript += @('case 3 (stopped before starting, done=0):', $run3.text)
    if ($run3.code -eq 0) { $failures += 'case 3: a stopped-before-starting round exited 0' }
    if ($run3.text -notmatch '(?m)^refused - fixture: stopped before starting - the working tree is not clean') {
        $failures += 'case 3: the report did not name the project as refused for stopped before starting'
    }
    if ($run3.text -match 'ran - fixture: round finished') {
        $failures += 'case 3: a stopped-before-starting round printed "ran - fixture: round finished"'
    }
    if ((Get-RefusedCount $run3.text) -lt 1) {
        $failures += 'case 3: the summary refused count is not at least 1'
    }

    # --- case 4: a test command carrying double quotes reaches the runner verbatim (Q52) ---------------------------
    $quoted = 'cmd /c "python tools/check-docs.py --root . && python tools/check-claims.py --root ."'
    $four = New-Fixture 'quoted-test' $stoppedBefore $quoted
    $run4 = Invoke-Rounds $four
    $transcript += @('case 4 (quoted test command):', $run4.text)
    $seenPath = Join-Path $four.repo 'seen-test.txt'
    $seen = if (Test-Path -LiteralPath $seenPath) { Get-Content -Raw -Encoding UTF8 -LiteralPath $seenPath } else { $null }
    $transcript += @("case 4 seen-test: [$seen]")
    if ($seen -ne $quoted) {
        $failures += ("case 4: the runner received Test=[{0}] instead of [{1}]" -f $seen, $quoted)
    }

    # --- case 5: a runner writing a large CLIXML error stream does not throw (Q53) ------------------------------
    $five = New-Fixture 'stderr-noise' $doneOne
    [System.IO.File]::WriteAllText((Join-Path $five.repo 'stderr-noise.txt'), 'noise')
    $run5 = Invoke-Rounds $five
    $transcript += @('case 5 (large CLIXML stderr):', $run5.text)
    if ($run5.text -match 'the runner threw') { $failures += 'case 5: a large CLIXML stderr from the runner threw' }
    if ($run5.code -ne 0) { $failures += ("case 5: a large CLIXML stderr from the runner exited {0}, not 0" -f $run5.code) }
    if ($run5.text -notmatch '(?m)^ran - fixture: round finished, exit 0$') {
        $failures += 'case 5: the round was not reported as ran after a large CLIXML stderr'
    }
} finally {
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
}

foreach ($line in $transcript) { foreach ($one in ($line -split "`n")) { Write-Host $one } }
if ($failures.Count) {
    foreach ($f in $failures) { Write-Host ("test-rounds: FAIL {0}" -f $f) }
    exit 1
}
Write-Host 'test-rounds: PASS - a refused merge and a stopped-before-starting round with done=0 are named refused, add to the refused count and fail the pass; a done=1 round still prints ran; a test command with double quotes reaches the runner verbatim; a large CLIXML stderr does not throw'
exit 0
