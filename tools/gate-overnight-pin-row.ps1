# Gate: the row for the overnight loop's pinned-project lever names an acceptance command that exists at base and
# fails at base (tools/gate-overnight-pin.ps1), instead of a test file that is not at base.
#
# Authored by the manager 2026-12-14 with the repair row it enforces. Fails at base (the row still names
# tools/test-overnight.ps1) and passes once the repair row rewrites
# docs/rows/the-overnight-loop-uses-the-hand-pinned-project.json.
$ErrorActionPreference = 'Stop'
$fail = 0
$script:checks = 0

function Check($name, [bool]$ok, $detail) {
    $script:checks++
    if ($ok) { Write-Output ("PASS  {0}" -f $name) }
    else { Write-Output ("FAIL  {0}  {1}" -f $name, $detail); $script:fail++ }
}

$root = Split-Path -Parent $PSScriptRoot
$rowPath = Join-Path $root 'docs\rows\the-overnight-loop-uses-the-hand-pinned-project.json'
$gatePath = Join-Path $root 'tools\gate-overnight-pin.ps1'

Check 'the overnight pin row file exists' (Test-Path -LiteralPath $rowPath) 'missing docs/rows/the-overnight-loop-uses-the-hand-pinned-project.json'
Check 'tools/gate-overnight-pin.ps1 exists' (Test-Path -LiteralPath $gatePath) 'missing tools/gate-overnight-pin.ps1'

if (Test-Path -LiteralPath $rowPath) {
    $row = Get-Content -LiteralPath $rowPath -Raw | ConvertFrom-Json
    $acceptance = [string]$row.acceptance
    $m = [regex]::Match($acceptance, '(?i)^\s*(?:the\s+command\s+)?(powershell(?:\.exe)?\s+-NoProfile\s+-File\s+tools[\\/]gate-overnight-pin\.ps1)\b')
    Check 'the acceptance starts with the overnight pin gate command' $m.Success 'acceptance does not start with powershell -NoProfile -File tools/gate-overnight-pin.ps1'
    Check 'the acceptance names no test-overnight.ps1 command' (-not ($acceptance -match '(?i)tools[\\/]test-overnight\.ps1')) 'acceptance still names tools/test-overnight.ps1'
    Check 'the acceptance still names the pinned-project requirement' ($acceptance -match '(?i)fleet-round-next\.txt') 'the original row requirement is missing'
}

if ($fail -gt 0) {
    Write-Output ("gate: {0} of {1} check(s) failed" -f $fail, $script:checks)
    exit 1
}
Write-Output ("gate: all {0} checks passed" -f $script:checks)
exit 0
