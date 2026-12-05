$pidPath = Join-Path (Join-Path $env:LOCALAPPDATA 'omp') 'manager.pid'
if (Test-Path $pidPath) {
    $id = (Get-Content -LiteralPath $pidPath).Trim()
    if ($id -and (Get-Process -Id $id -ErrorAction SilentlyContinue)) { Stop-Process -Id $id -Force; "stopped manager $id" } else { 'not running' }
    Remove-Item -LiteralPath $pidPath -Force -ErrorAction SilentlyContinue
} else { 'no pid file' }
