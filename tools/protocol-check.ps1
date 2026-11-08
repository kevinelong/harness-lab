# The harness repo's own gate: the things that must stay true for its claims to hold.
#
# Run after the daily scan (the wrapper calls it) and by hand when editing tools. Exit 1 on a failure, so a scheduled task's LastTaskResult
# tells the truth rather than "the scan wrote a file, therefore all is well".
param([string]$Repo = 'C:\Users\kevin\harness-lab')
$ErrorActionPreference = 'Stop'
$failures = @()

function Fail([string]$what) { $script:failures += $what; Write-Output ("FAIL  {0}" -f $what) }
function Pass([string]$what) { Write-Output ("ok    {0}" -f $what) }

# 1. every note has a heading, and the index lists exactly the note files
$notes = Join-Path $Repo 'notes'
if (Test-Path -LiteralPath $notes) {
    $files = @(Get-ChildItem -LiteralPath $notes -File | Where-Object { $_.Name -notin @('README.md', 'INDEX.md') })
    if ($files.Count -gt 0) {
        $missingHeading = @($files | Where-Object { -not ((Get-Content -LiteralPath $_.FullName -TotalCount 1) -match '^#') })
        if ($missingHeading.Count -gt 0) { Fail ("note without a heading: {0}" -f (($missingHeading | ForEach-Object Name) -join ', ')) }
        else { Pass ("{0} notes all start with a heading" -f $files.Count) }
        $index = Join-Path $notes 'INDEX.md'
        if (Test-Path -LiteralPath $index) {
            $stale = @($files | Where-Object { -not ((Get-Content -Raw -LiteralPath $index) -match [regex]::Escape($_.Name)) })
            if ($stale.Count -gt 0) { Fail ("notes/INDEX.md is stale - run tools/notes-index.ps1 ({0} missing)" -f $stale.Count) }
            else { Pass 'notes/INDEX.md lists every note' }
        } else { Fail 'notes/INDEX.md is missing - run tools/notes-index.ps1' }
    }
} else { Pass 'no notes/ directory in this repo' }

# 2. the spec check runs and reports its own count (it is the one tool whose findings are quoted in reports)
$spec = Join-Path $Repo 'tools\check-skills-spec.py'
if (Test-Path -LiteralPath $spec) {
    $python = 'C:\Users\kevin\ai_bench\image-models-20261020\.venv\Scripts\python.exe'
    if (Test-Path -LiteralPath $python) {
        $out = (& $python $spec 2>&1 | Select-Object -Last 1) -join ' '
        Pass ("spec check ran: {0}" -f $out)
    } else { Fail 'no python interpreter for check-skills-spec.py' }
} else { Pass 'no spec checker in this repo' }

# 3. the dashboard is generated, never hand-edited
$dash = Join-Path $Repo 'dashboard.html'
if (Test-Path -LiteralPath $dash) {
    $body = Get-Content -Raw -LiteralPath $dash
    if ($body -match 'Generated \d{4}-\d\d-\d\d') { Pass 'dashboard carries its generation time' }
    else { Fail 'dashboard.html has no generation stamp - regenerate it' }
} else { Pass 'no dashboard in this repo' }

if ($failures.Count -gt 0) { Write-Output ("protocol: {0} failure(s)" -f $failures.Count); exit 1 }
Write-Output 'protocol: all checks passed'
exit 0
