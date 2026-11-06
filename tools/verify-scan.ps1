# Verifies that a real scan produced a report written by *this* run.
#
# A clean exit code is not evidence: the 2026-10-21 lab scan exited 0 having written nothing, and a killed wrapper writes a start
# line and no exit line. So: a HARNESS-NEWS-<today>*.md newer than the marker file, whose body carries at least one dated source.

param(
    [Parameter(Mandatory = $true)][string]$Repo,
    [Parameter(Mandatory = $true)][string]$Marker
)

$ErrorActionPreference = 'Stop'
$today = Get-Date -Format 'yyyy-MM-dd'

if (-not (Test-Path -LiteralPath $Marker)) {
    Write-Output 'verify: no marker - the wrapper did not start'
    exit 1
}
$started = (Get-Item -LiteralPath $Marker).LastWriteTime

$reports = @(Get-ChildItem -LiteralPath $Repo -Filter ("HARNESS-NEWS-{0}*.md" -f $today) -ErrorAction SilentlyContinue |
    Where-Object { $_.LastWriteTime -ge $started })

if ($reports.Count -eq 0) {
    Write-Output ("verify: FAILED - no HARNESS-NEWS-{0}*.md written after {1:HH:mm:ss}" -f $today, $started)
    exit 1
}

$report = $reports | Sort-Object LastWriteTime -Descending | Select-Object -First 1
$body = Get-Content -LiteralPath $report.FullName -Raw
$dates = [regex]::Matches($body, '20\d\d-\d\d-\d\d').Count
$links = [regex]::Matches($body, 'https?://').Count

if ($dates -lt 3 -or $links -lt 3) {
    Write-Output ("verify: FAILED - {0} is thin (dates={1} links={2}); a report without dated sources is not a report" -f $report.Name, $dates, $links)
    exit 1
}

Write-Output ("verify: ok - {0}, {1} dates, {2} links" -f $report.Name, $dates, $links)
exit 0
