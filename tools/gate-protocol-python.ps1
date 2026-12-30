# Gate for the-protocol-check-takes-a-python-path.
# Fails at base: protocol-check.ps1 ignores unknown named arguments when no -Python parameter exists,
# so it runs the hardcoded interpreter and never touches the wrapper this gate hands it.
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$fixture = Join-Path $env:TEMP ('protocol-python-gate-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$marker = Join-Path $env:TEMP ('protocol-python-marker-{0}.txt' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
$wrapper = Join-Path $env:TEMP ('protocol-python-wrapper-{0}.cmd' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
try {
    New-Item -ItemType Directory -Force -Path (Join-Path $fixture 'tools\fixtures\bad-skills'), (Join-Path $fixture 'notes') | Out-Null
    $stub = @'
import sys, json
if '--root' in sys.argv:
    print('bad fixture rejected')
    sys.exit(1)
print(json.dumps({"checked": 1, "errors": [], "warnings": []}))
'@
    $utf8 = New-Object System.Text.UTF8Encoding($false)
    [System.IO.File]::WriteAllText((Join-Path $fixture 'tools\check-skills-spec.py'), $stub, $utf8)
    [System.IO.File]::WriteAllText((Join-Path $fixture 'tools\fixtures\bad-skills\SKILL.md'), "# fixture`n", $utf8)
    [System.IO.File]::WriteAllText((Join-Path $fixture 'notes\2026-01-01-fixture.md'), "# Fixture note`n`nbody`n", $utf8)
    [System.IO.File]::WriteAllText((Join-Path $fixture 'notes\INDEX.md'), "# Index`n`n- 2026-01-01-fixture.md`n", $utf8)
    [System.IO.File]::WriteAllText((Join-Path $fixture 'dashboard.html'), '<html><!-- Generated 2026-01-01 --></html>', $utf8)

    $py = $null
    $cmd = Get-Command python -ErrorAction SilentlyContinue
    if ($cmd) { $py = $cmd.Source }
    if (-not $py -and $env:HARNESS_LAB_PYTHON) { $py = $env:HARNESS_LAB_PYTHON }
    if (-not $py) {
        $candidate = 'C:\Users\kevin\ai_bench\image-models-20261020\.venv\Scripts\python.exe'
        if (Test-Path -LiteralPath $candidate) { $py = $candidate }
    }
    if (-not $py) { Write-Output 'gate: FAIL - no python interpreter available to pass'; exit 1 }

    $env:GATE_REAL_PY = $py
    $env:GATE_PY_MARKER = $marker
    $cmdText = @'
@echo off
echo invoked>"%GATE_PY_MARKER%"
"%GATE_REAL_PY%" %*
'@
    $cmdText = ($cmdText -replace "`r?`n", "`r`n")
    [System.IO.File]::WriteAllText($wrapper, $cmdText, (New-Object System.Text.UTF8Encoding($false)))
    Remove-Item -LiteralPath $marker -ErrorAction SilentlyContinue

    $prev = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $out = @(& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'protocol-check.ps1') -Repo $fixture -Python $wrapper 2>&1 | ForEach-Object { "$_" })
    $code = $LASTEXITCODE
    $ErrorActionPreference = $prev
    $text = ($out -join "`n")
    if ($code -ne 0) {
        Write-Output ("gate: FAIL - protocol-check exited {0}`n{1}" -f $code, $text)
        exit 1
    }
    if (-not (Test-Path -LiteralPath $marker)) {
        Write-Output 'gate: FAIL - protocol-check did not use the supplied -Python interpreter (wrapper marker absent)'
        exit 1
    }
    if ($text -notmatch 'spec check: 1 checked') {
        Write-Output ("gate: FAIL - the supplied python path did not run the spec check`n{0}" -f $text)
        exit 1
    }
    if ($text -notmatch 'protocol: all checks passed') {
        Write-Output ("gate: FAIL - protocol-check did not finish with the pass line`n{0}" -f $text)
        exit 1
    }

    # An explicit -Python that does not exist must fail with a sentence naming it, not a cryptic missing-file error.
    $missing = Join-Path $env:TEMP ('protocol-python-missing-{0}.exe' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
    $ErrorActionPreference = 'Continue'
    $badOut = @(& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'protocol-check.ps1') -Repo $fixture -Python $missing 2>&1 | ForEach-Object { "$_" })
    $badCode = $LASTEXITCODE
    $ErrorActionPreference = $prev
    $badText = ($badOut -join "`n")
    if ($badCode -eq 0) {
        Write-Output 'gate: FAIL - protocol-check accepted a missing -Python path'; exit 1
    }
    if ($badText -notmatch [regex]::Escape($missing)) {
        Write-Output ("gate: FAIL - missing -Python failure does not name the interpreter`n{0}" -f $badText); exit 1
    }

    # Without -Python, HARNESS_LAB_PYTHON supplies the interpreter.
    Remove-Item -LiteralPath $marker -ErrorAction SilentlyContinue
    $prevEnv = $env:HARNESS_LAB_PYTHON
    $env:HARNESS_LAB_PYTHON = $wrapper
    $ErrorActionPreference = 'Continue'
    $envOut = @(& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'protocol-check.ps1') -Repo $fixture 2>&1 | ForEach-Object { "$_" })
    $envCode = $LASTEXITCODE
    $ErrorActionPreference = $prev
    if ($null -eq $prevEnv) { Remove-Item Env:HARNESS_LAB_PYTHON -ErrorAction SilentlyContinue } else { $env:HARNESS_LAB_PYTHON = $prevEnv }
    $envText = ($envOut -join "`n")
    if ($envCode -ne 0 -or -not (Test-Path -LiteralPath $marker) -or $envText -notmatch 'protocol: all checks passed') {
        Write-Output ("gate: FAIL - HARNESS_LAB_PYTHON default was not used`n{0}" -f $envText); exit 1
    }
} finally {
    Remove-Item -LiteralPath $fixture -Recurse -Force -ErrorAction SilentlyContinue
    Remove-Item -LiteralPath $marker -Force -ErrorAction SilentlyContinue
    Remove-Item -LiteralPath $wrapper -Force -ErrorAction SilentlyContinue
    Remove-Item Env:GATE_REAL_PY -ErrorAction SilentlyContinue
    Remove-Item Env:GATE_PY_MARKER -ErrorAction SilentlyContinue
}
Write-Output 'gate: OK - protocol-check used the supplied python path and passed the fixture'
exit 0
