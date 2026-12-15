# Gate: the overnight loop takes the hand-pinned project before the longest queue, and keeps the pin through a
# gated skip.
#
# Fixture: a throwaway registry (devloop.json) naming projects A and B with B holding more pending rows, a stand-in
# plan-status.ps1 that prints `pending N` from a per-project file, and a stand-in fleet-round.ps1 that records the
# -Only it received and can be made to print `skip: ...` (gated) by a marker file. tools/overnight.ps1 -Once is run
# against it:
#   1. logs/fleet-round-next.txt names A while B has more pending rows
#        -> the round is launched for A and the pin file is deleted; the log names the pin
#   2. no pin file
#        -> the round is launched for B (the longest queue)
#   3. pin names A and the stand-in fleet-round only skips (gated)
#        -> the round is tried for A and the pin file is left in place
#
# Authored by the manager 2026-12-14 with the repair row it enforces. Fails at base (overnight.ps1 ignores the pin)
# and passes once tools/overnight.ps1 reads logs/fleet-round-next.txt.
#
# Exit 0 only when every assertion holds; each failure is printed as `overnight-gate: FAIL ...`.

[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$root = Join-Path $env:TEMP ('overnight-gate-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$overnight = Join-Path $PSScriptRoot 'overnight.ps1'
$checks = 0
$failed = 0

function Assert-Check([string]$Name, [bool]$Condition, [string]$Detail) {
    $script:checks++
    if ($Condition) {
        Write-Host ("overnight-gate: ok {0}" -f $Name)
    } else {
        $script:failed++
        Write-Host ("overnight-gate: FAIL - {0} ({1})" -f $Name, $Detail)
    }
}

function Write-Utf8([string]$Path, [string]$Text) {
    $dir = Split-Path -Parent $Path
    if ($dir -and -not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
    [System.IO.File]::WriteAllText($Path, $Text, (New-Object System.Text.UTF8Encoding($false)))
}

try {
    if (-not (Test-Path -LiteralPath $overnight)) { throw ("overnight.ps1 is missing at {0}" -f $overnight) }

    $here = Join-Path $root 'here'
    $repoA = Join-Path $root 'A'
    $repoB = Join-Path $root 'B'
    New-Item -ItemType Directory -Force -Path $here, $repoA, $repoB | Out-Null

    Write-Utf8 (Join-Path $here 'devloop.json') (@{
        projects = @(
            @{ name = 'A'; path = $repoA },
            @{ name = 'B'; path = $repoB }
        )
    } | ConvertTo-Json -Depth 5)

    # B has more pending rows than A in every case.
    Write-Utf8 (Join-Path $root 'pending-A.txt') '2'
    Write-Utf8 (Join-Path $root 'pending-B.txt') '5'

    $planStatus = Join-Path $root 'plan-status.ps1'
    Write-Utf8 $planStatus @'
param([string]$Repo)
$name = Split-Path -Leaf $Repo
$file = Join-Path $PSScriptRoot ("pending-{0}.txt" -f $name)
$n = if (Test-Path -LiteralPath $file) { [int](Get-Content -Raw -LiteralPath $file).Trim() } else { 0 }
Write-Output ("pending {0} | running 0 | done 0 | blocked 0 of {0}" -f $n)
Write-Output 'next: x (size small, files tools/x.ps1; 0 passed over)'
'@

    $callsPath = Join-Path $root 'fleet-calls.jsonl'
    $skipFlag = Join-Path $root 'fleet-skip.flag'
    $fleetRound = Join-Path $root 'fleet-round.ps1'
    Write-Utf8 $fleetRound @'
param([string[]]$Only = @(), [int]$Max = 0, [int]$MaxPending = 0, [int]$Minutes = -1)
$calls = Join-Path $PSScriptRoot 'fleet-calls.jsonl'
$record = [pscustomobject]@{ Only = @($Only); Max = $Max; MaxPending = $MaxPending; Minutes = $Minutes }
[System.IO.File]::AppendAllText($calls, ($record | ConvertTo-Json -Compress) + "`n")
if (Test-Path -LiteralPath (Join-Path $PSScriptRoot 'fleet-skip.flag')) {
    Write-Output 'skip: gated by stand-in'
    exit 0
}
Write-Output 'round: stand-in ran'
exit 0
'@

    $pinFile = Join-Path $here 'logs\fleet-round-next.txt'

    # A live overnight loop on the machine makes tools/overnight.ps1's singleton guard refuse a second launch, so the
    # script is run in-process with the host-process probe stubbed to report no live loop.
    function Get-CimInstance { throw 'stubbed by gate-overnight-pin' }
    try {
        # 1. Pin names A while B has more pending rows: A runs and the pin is deleted.
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $pinFile) | Out-Null
        Write-Utf8 $pinFile 'A'
        Remove-Item -LiteralPath $callsPath -ErrorAction SilentlyContinue
        $ovOut = & $overnight -Once -Until '23:59' -Here $here -FleetRound $fleetRound -PlanStatus $planStatus 2>&1
        # @( ... ) outside the if: a one-element array unrolled inside the branch assignment is a scalar with no .Count.
        $calls = @(if (Test-Path -LiteralPath $callsPath) { Get-Content -LiteralPath $callsPath | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json } })
        Assert-Check 'pinned project A runs ahead of longer queue B' ($calls.Count -eq 1 -and @($calls[0].Only) -contains 'A') ("calls: {0}" -f (($ovOut | ForEach-Object { "$_" }) -join ' | '))
        Assert-Check 'pin is deleted once the round starts' (-not (Test-Path -LiteralPath $pinFile)) 'pin file still present'
        $dayLog = Join-Path $here ('logs\overnight-{0}.log' -f (Get-Date -Format 'yyyyMMdd'))
        $logText = if (Test-Path -LiteralPath $dayLog) { Get-Content -Raw -LiteralPath $dayLog } else { '' }
        Assert-Check 'the log names the pinned project' ($logText -match 'pinned: A') $logText

        # 2. No pin: the longest queue (B) is picked.
        Remove-Item -LiteralPath $pinFile -ErrorAction SilentlyContinue
        Remove-Item -LiteralPath $callsPath -ErrorAction SilentlyContinue
        $ovOut = & $overnight -Once -Until '23:59' -Here $here -FleetRound $fleetRound -PlanStatus $planStatus 2>&1
        $calls = @(if (Test-Path -LiteralPath $callsPath) { Get-Content -LiteralPath $callsPath | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json } })
        Assert-Check 'with no pin the longer queue B is picked' ($calls.Count -eq 1 -and @($calls[0].Only) -contains 'B') ("calls: {0}" -f (($ovOut | ForEach-Object { "$_" }) -join ' | '))

        # 3. A gated skip tries the pinned project and leaves the pin in place.
        Write-Utf8 $pinFile 'A'
        Write-Utf8 $skipFlag '1'
        Remove-Item -LiteralPath $callsPath -ErrorAction SilentlyContinue
        $ovOut = & $overnight -Once -Until '23:59' -Here $here -FleetRound $fleetRound -PlanStatus $planStatus 2>&1
        $calls = @(if (Test-Path -LiteralPath $callsPath) { Get-Content -LiteralPath $callsPath | Where-Object { $_.Trim() } | ForEach-Object { $_ | ConvertFrom-Json } })
        Assert-Check 'gated skip tries the pinned project' ($calls.Count -eq 1 -and @($calls[0].Only) -contains 'A') ("calls: {0}" -f (($ovOut | ForEach-Object { "$_" }) -join ' | '))
        Assert-Check 'gated skip leaves the pin in place' (Test-Path -LiteralPath $pinFile) 'pin file was deleted'
    } finally {
        Remove-Item -LiteralPath Function:\Get-CimInstance -ErrorAction SilentlyContinue
    }
} catch {
    $failed++
    Write-Host ("overnight-gate: FAIL - threw: {0}" -f $_.Exception.Message)
} finally {
    Remove-Item -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host ('checks: {0}; failed: {1}' -f $checks, $failed)
if ($failed -gt 0) { exit 1 }
Write-Host 'gate-overnight-pin: PASS - the pinned project runs ahead of the longest queue, the pin is deleted once the round starts, no pin picks the longest queue, and a gated skip leaves the pin in place'
exit 0
