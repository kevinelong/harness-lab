# Starts the manager surface (tools/manager.py) detached, loopback by default, with a token that never reaches a log.
#
#   powershell -NoProfile -File tools/manager-start.ps1              # 127.0.0.1:8765
#   powershell -NoProfile -File tools/manager-start.ps1 -TailnetAddress 100.x.y.z
#
# The token lives in %LOCALAPPDATA%\omp\manager-token, ACL-restricted to this account. It is printed ONCE when created
# and never again: read it from the file, which a person can do and a screenshot of the console cannot.
param([string]$Address = '127.0.0.1', [int]$Port = 8765)
$ErrorActionPreference = 'Stop'
$dir = Join-Path $env:LOCALAPPDATA 'omp'
New-Item -ItemType Directory -Force -Path $dir | Out-Null
$tokenPath = Join-Path $dir 'manager-token'
$fresh = $false
if (-not (Test-Path -LiteralPath $tokenPath)) {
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
$token = (Get-Content -Raw -LiteralPath $tokenPath).Trim()

$pidPath = Join-Path $dir 'manager.pid'
if (Test-Path $pidPath) {
    $old = (Get-Content -LiteralPath $pidPath -ErrorAction SilentlyContinue).Trim()
    if ($old -and (Get-Process -Id $old -ErrorAction SilentlyContinue)) { Write-Output "already running pid $old"; exit 0 }
}
$env:MANAGER_TOKEN = $token
if ($Address -ne '127.0.0.1' -and $Address -ne '::1') { $env:MANAGER_ALLOW_NONLOOPBACK = '1' }
$py = Join-Path $PSScriptRoot 'manager.py'
$out = Join-Path $dir 'manager.log'
$p = Start-Process -FilePath 'python' -ArgumentList @($py, '--serve', '--host', $Address, '--port', $Port) -PassThru -WindowStyle Hidden -RedirectStandardOutput $out -RedirectStandardError ($out + '.err')
Set-Content -LiteralPath $pidPath -Value $p.Id
Start-Sleep -Seconds 1
if ($p.HasExited) { Write-Output ("manager exited " + $p.ExitCode + " - see " + $out + ".err"); exit 1 }
if ($fresh) { Write-Output "token created in $tokenPath (this is the only time it is shown):"; Write-Output $token }
Write-Output ("manager pid " + $p.Id + " on http://" + $Address + ":" + $Port)
Write-Output ("try: curl -H `"Authorization: Bearer `$(Get-Content -Raw " + $tokenPath + ")`" http://" + $Address + ":" + $Port + "/repos")
