# Starts the manager surface (tools/manager.py) detached, loopback by default, with a token that never reaches a log.
#
#   powershell -NoProfile -File tools/manager-start.ps1              # 127.0.0.1:8765
#   powershell -NoProfile -File tools/manager-start.ps1 -TailnetAddress 100.x.y.z
#
# Auth is per device now (tools/manager.py --issue <device>): the registry at %LOCALAPPDATA%\omp\manager-tokens.json
# holds a hash per device and the service re-reads it, so `--revoke <device>` takes effect on the next request.
# The older single MANAGER_TOKEN is still honoured ONLY when no registry exists, and this script stops minting it the
# moment one does - one shared secret is exactly what per-device tokens replace.
#
#   powershell -NoProfile -File tools/manager-start.ps1 -Address 100.x.y.z
#   python tools/manager.py --issue phone --label "S23" --days 365     # prints the token once
#   python tools/manager.py --list            # which devices exist, and whether each is live
#   python tools/manager.py --revoke phone    # the next request from that device gets a 401
param([string]$Address = '127.0.0.1', [int]$Port = 8765)
$ErrorActionPreference = 'Stop'
$dir = Join-Path $env:LOCALAPPDATA 'omp'
New-Item -ItemType Directory -Force -Path $dir | Out-Null
$tokenPath = Join-Path $dir 'manager-token'
$registryPath = Join-Path $dir 'manager-tokens.json'
$fresh = $false
if (-not (Test-Path -LiteralPath $registryPath) -and -not (Test-Path -LiteralPath $tokenPath)) {
    $bytes = New-Object byte[] 48
    $rng = [System.Security.Cryptography.RandomNumberGenerator]::Create()
    $rng.GetBytes($bytes)
    $rng.Dispose()
    $token = [Convert]::ToBase64String($bytes).TrimEnd('=').Replace('+', '-').Replace('/', '_')
    [System.IO.File]::WriteAllText($tokenPath, $token, (New-Object System.Text.UTF8Encoding($false)))
    $fresh = $true
}
try {
    $acl = Get-Acl $tokenPath
    $acl.SetAccessRuleProtection($true, $false)
    $acl.Access | ForEach-Object { $acl.RemoveAccessRule($_) | Out-Null }
    $me = [System.Security.Principal.WindowsIdentity]::GetCurrent().Name
    $acl.AddAccessRule((New-Object System.Security.AccessControl.FileSystemAccessRule($me, 'Read', 'Allow')))
    Set-Acl -Path $tokenPath -AclObject $acl
} catch { Write-Output ("acl: could not restrict the token file - " + $_.Exception.Message) }
# A registry means per-device auth: the shared token is neither read nor passed on.
if (Test-Path -LiteralPath $registryPath) { $token = '' } else {
    $token = (Get-Content -Raw -LiteralPath $tokenPath).Trim()
}

$pidPath = Join-Path $dir 'manager.pid'
if (Test-Path $pidPath) {
    $old = (Get-Content -LiteralPath $pidPath -ErrorAction SilentlyContinue).Trim()
    if ($old -and (Get-Process -Id $old -ErrorAction SilentlyContinue)) { Write-Output "already running pid $old"; exit 0 }
}
if ($token) { $env:MANAGER_TOKEN = $token } else { Remove-Item Env:MANAGER_TOKEN -ErrorAction SilentlyContinue }
if ($Address -ne '127.0.0.1' -and $Address -ne '::1') { $env:MANAGER_ALLOW_NONLOOPBACK = '1' }
$py = Join-Path $PSScriptRoot 'manager.py'
$out = Join-Path $dir 'manager.log'
$p = Start-Process -FilePath 'python' -ArgumentList @($py, '--serve', '--host', $Address, '--port', $Port) -PassThru -WindowStyle Hidden -RedirectStandardOutput $out -RedirectStandardError ($out + '.err')
Set-Content -LiteralPath $pidPath -Value $p.Id
Start-Sleep -Seconds 1
if ($p.HasExited) { Write-Output ("manager exited " + $p.ExitCode + " - see " + $out + ".err"); exit 1 }
if ($fresh) { Write-Output "legacy token created in $tokenPath (this is the only time it is shown):"; Write-Output $token }
if (Test-Path -LiteralPath $registryPath) {
    Write-Output "auth: per-device tokens from $registryPath (issue with: python tools\manager.py --issue <device>)"
}
Write-Output ("manager pid " + $p.Id + " on http://" + $Address + ":" + $Port)
Write-Output ("try: curl -H `"Authorization: Bearer `$(Get-Content -Raw " + $tokenPath + ")`" http://" + $Address + ":" + $Port + "/repos")
