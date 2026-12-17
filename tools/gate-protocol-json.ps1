# Gate for the-protocol-check-emits-json.
# Fails at base: protocol-check.ps1 has no -Json parameter.
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$fixture = Join-Path $env:TEMP ('protocol-json-gate-{0}' -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
function Invoke-JsonCheck([string]$repo) {
    $prev = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $out = @(& powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'protocol-check.ps1') -Repo $repo -Json 2>&1 | ForEach-Object { "$_" })
    $code = $LASTEXITCODE
    $ErrorActionPreference = $prev
    return [pscustomobject]@{ code = $code; text = ($out -join "`n").Trim() }
}
try {
    New-Item -ItemType Directory -Force -Path $fixture | Out-Null
    $good = Invoke-JsonCheck $fixture
    if ($good.code -ne 0) { Write-Output ("gate: FAIL - passing fixture exited {0}: {1}" -f $good.code, $good.text); exit 1 }
    $goodObj = $null
    try { $goodObj = $good.text | ConvertFrom-Json } catch { Write-Output ("gate: FAIL - -Json output is not JSON: {0}" -f $good.text); exit 1 }
    if ($null -eq $goodObj -or $goodObj.ok -ne $true) { Write-Output 'gate: FAIL - passing fixture JSON does not say ok=true'; exit 1 }
    if ($null -eq $goodObj.checks -or [int]$goodObj.checks -lt 1) { Write-Output 'gate: FAIL - passing fixture JSON has no positive checks count'; exit 1 }
    if ($null -eq $goodObj.failures -or @($goodObj.failures).Count -ne 0) { Write-Output 'gate: FAIL - passing fixture JSON lists failures'; exit 1 }

    [System.IO.File]::WriteAllText((Join-Path $fixture 'dashboard.html'), '<html><body>hand edited</body></html>', (New-Object System.Text.UTF8Encoding($false)))
    $bad = Invoke-JsonCheck $fixture
    if ($bad.code -eq 0) { Write-Output 'gate: FAIL - broken dashboard fixture exited 0'; exit 1 }
    $badObj = $null
    try { $badObj = $bad.text | ConvertFrom-Json } catch { Write-Output ("gate: FAIL - failing -Json output is not JSON: {0}" -f $bad.text); exit 1 }
    if ($null -eq $badObj -or $badObj.ok -ne $false) { Write-Output 'gate: FAIL - failing fixture JSON does not say ok=false'; exit 1 }
    if ($null -eq $badObj.failures -or @($badObj.failures).Count -lt 1) { Write-Output 'gate: FAIL - failing fixture JSON names no failure'; exit 1 }
    if (($badObj.failures -join ' ') -notmatch 'dashboard\.html') { Write-Output ('gate: FAIL - failing fixture JSON does not name dashboard.html: {0}' -f ($badObj.failures -join ' ')); exit 1 }
} finally {
    Remove-Item -LiteralPath $fixture -Recurse -Force -ErrorAction SilentlyContinue
}
Write-Output 'gate: OK - protocol-check -Json emits ok/checks/failures for pass and fail fixtures'
exit 0
