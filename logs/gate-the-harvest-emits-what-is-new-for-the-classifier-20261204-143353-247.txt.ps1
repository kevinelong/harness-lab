$ErrorActionPreference = 'Continue'
$global:LASTEXITCODE = 0
$deadline = (Get-Date).AddSeconds(60)
while (-not (Test-Path -LiteralPath 'C:\Users\kevin\harness-lab\logs\gate-the-harvest-emits-what-is-new-for-the-classifier-20261204-143353-247.txt.go') -and (Get-Date) -lt $deadline) { Start-Sleep -Milliseconds 20 }
[System.IO.File]::WriteAllText('C:\Users\kevin\harness-lab\logs\gate-the-harvest-emits-what-is-new-for-the-classifier-20261204-143353-247.txt.started', "$PID")
try {
    & {
python tools/check-docs.py --root .
    } 2>&1 | ForEach-Object { "$_" } | Out-File -LiteralPath 'C:\Users\kevin\harness-lab\logs\gate-the-harvest-emits-what-is-new-for-the-classifier-20261204-143353-247.txt' -Encoding utf8
} catch {
    ('the gate wrapper could not run the command: ' + $_.Exception.Message) | Out-File -LiteralPath 'C:\Users\kevin\harness-lab\logs\gate-the-harvest-emits-what-is-new-for-the-classifier-20261204-143353-247.txt' -Append -Encoding utf8
}
[System.IO.File]::WriteAllText('C:\Users\kevin\harness-lab\logs\gate-the-harvest-emits-what-is-new-for-the-classifier-20261204-143353-247.txt.exit', "$global:LASTEXITCODE")