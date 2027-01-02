# The harness repo's own gate: the things that must stay true for its claims to hold.
#
# Run after the daily scan (the wrapper calls it) and by hand when editing tools. Exit 1 on a failure, so a scheduled task's LastTaskResult
# tells the truth rather than "the scan wrote a file, therefore all is well".
param([string]$Repo = 'C:\Users\kevin\harness-lab', [string]$SpecRoot = '', [string]$Python = '', [switch]$Json)
$ErrorActionPreference = 'Stop'
$failures = @()
$checks = 0

# -Json keeps stdout to one machine-readable object: ok (bool), checks (int), failures (string array). The human
# lines are suppressed; the exit code still says pass (0) or fail (1).
function Fail([string]$what) { $script:failures += $what; $script:checks++; if (-not $Json) { Write-Output ("FAIL  {0}" -f $what) } }
function Pass([string]$what) { $script:checks++; if (-not $Json) { Write-Output ("ok    {0}" -f $what) } }

# A note has a heading when line 1 is an ATX heading ('^#'), or line 1 is prose and line 2 is a
# setext underline (only '=' or only '-'). Measured 2026-12-29: a note whose line 2 is '=====' was
# rejected by the old first-line-only '^#' test; a note with no heading on either line must still fail.
function Test-NoteHeading([string]$Path) {
    $head = @(Get-Content -LiteralPath $Path -TotalCount 2)
    if ($head.Count -eq 0) { return $false }
    if ($head[0] -match '^#') { return $true }
    if ($head.Count -ge 2 -and $head[0].Trim() -and ($head[1].Trim() -match '^[=-]+$')) { return $true }
    return $false
}

# 1. every note has a heading, and the index lists exactly the note files
$notes = Join-Path $Repo 'notes'
if (Test-Path -LiteralPath $notes) {
    $files = @(Get-ChildItem -LiteralPath $notes -File | Where-Object { $_.Name -notin @('README.md', 'INDEX.md') })
    if ($files.Count -gt 0) {
        $missingHeading = @($files | Where-Object { -not (Test-NoteHeading $_.FullName) })
        if ($missingHeading.Count -gt 0) { Fail ("note without a heading: {0}" -f (($missingHeading | ForEach-Object Name) -join ', ')) }
        else { Pass ("{0} notes all start with a heading" -f $files.Count) }
        $index = Join-Path $notes 'INDEX.md'
        if (Test-Path -LiteralPath $index) {
            $stale = @($files | Where-Object { -not ((Get-Content -Raw -LiteralPath $index) -match [regex]::Escape($_.Name)) })
            if ($stale.Count -gt 0) { Fail ("notes/INDEX.md is stale - run tools/notes-index.ps1 ({0} missing)" -f $stale.Count) }
            else { Pass 'notes/INDEX.md lists every note' }
        } else { Fail 'notes/INDEX.md is missing - run tools/notes-index.ps1' }
    }
} else { Fail ("notes/ directory is missing: {0}" -f $notes) }

# 2. the spec check runs, and its RESULT is judged - an exit code and a known-bad fixture, not its last line.
#
# This check was wrong when it landed (measured 2026-11-08): it piped the checker through `Select-Object -Last 1` and
# called Pass on whatever came out, so it printed "ok" and exited 0 while the checker exited 1 with two errors, and it
# could not tell a clean tree from a broken one. Two rules came out of that, both from README.md rule 7:
#   a. branch on the process's exit code and its parsed JSON, never on its prose;
#   b. prove the checker can fail, by running it against tools/fixtures/bad-skills and requiring a non-zero exit.
$spec = Join-Path $Repo 'tools\check-skills-spec.py'
$baselinePath = Join-Path $Repo 'tools\spec-baseline.txt'
# -Python takes precedence; without it resolve from HARNESS_LAB_PYTHON, then python on PATH, then the known local venv.
$python = $Python
$pythonSource = 'supplied -Python'
if (-not $python) {
    $python = $env:HARNESS_LAB_PYTHON
    $pythonSource = 'HARNESS_LAB_PYTHON'
}
if (-not $python) {
    $onPath = Get-Command python -ErrorAction SilentlyContinue
    if ($onPath) { $python = $onPath.Source; $pythonSource = 'python on PATH' }
}
if (-not $python) {
    $python = 'C:\Users\kevin\ai_bench\image-models-20261020\.venv\Scripts\python.exe'
    $pythonSource = 'default interpreter path'
}
if (-not (Test-Path -LiteralPath $spec)) {
    Fail ("spec checker is missing: {0}" -f $spec)
} elseif (-not (Test-Path -LiteralPath $python -PathType Leaf)) {
    Fail ("no python interpreter for check-skills-spec.py: {0} (from {1}) does not exist" -f $python, $pythonSource)
} else {
    $specArgs = @($spec, '--json')
    if ($SpecRoot) { $specArgs += @('--root', $SpecRoot) }
    $raw = @(& $python @specArgs 2>&1)
    $code = $LASTEXITCODE
    $report = $null
    try { $report = ($raw -join "`n") | ConvertFrom-Json } catch { $report = $null }
    if (-not $report) {
        Fail ("spec check produced no parsable result (exit {0}): {1}" -f $code, (($raw -join ' ').Trim()))
    } else {
        $accepted = @()
        if (Test-Path -LiteralPath $baselinePath) {
            $accepted = @(Get-Content -LiteralPath $baselinePath | Where-Object { $_.Trim() -and -not $_.Trim().StartsWith('#') } |
                ForEach-Object { ($_ -split '\s\|\s', 2)[0].Trim() })
        }
        $new = @($report.errors | Where-Object { $accepted -notcontains $_ })
        $stale = @($accepted | Where-Object { $report.errors -notcontains $_ })
        if ($new.Count -gt 0) {
            Fail ("spec check: {0} error(s) not in spec-baseline.txt ({1} checked)" -f $new.Count, $report.checked)
            if (-not $Json) { $new | Select-Object -First 5 | ForEach-Object { Write-Output ("      {0}" -f $_) } }
        } else {
            Pass ("spec check: {0} checked, {1} error(s) all accepted, {2} warning(s)" -f `
                $report.checked, $report.errors.Count, $report.warnings.Count)
        }
        # The baseline describes the DEFAULT root set. Under -SpecRoot (the arm that proves the gate can fail) every
        # entry legitimately does not reproduce, and telling the operator to delete them was wrong - measured
        # 2026-11-09: `-SpecRoot <warning-only tree>` printed "note  spec-baseline.txt has 2 entries that no longer
        # reproduce - delete them" over a baseline that was still exactly right for the real tree. A sensor that
        # misreads correct work is gstack GST-2131's class, and it trains the operator to ignore the note.
        if ($SpecRoot) {
            if (-not $Json) { Write-Output 'note  baseline not compared: a supplied -SpecRoot is not the tree spec-baseline.txt describes' }
        } elseif ($stale.Count -gt 0) {
            $noun = if ($stale.Count -eq 1) { 'entry that no longer reproduces' } else { 'entries that no longer reproduce' }
            if (-not $Json) {
                Write-Output ("note  spec-baseline.txt has {0} {1} - delete {2}, or a future regression is accepted silently" -f `
                    $stale.Count, $noun, $(if ($stale.Count -eq 1) { 'it' } else { 'them' }))
            }
        }
        $fixture = Join-Path $Repo 'tools\fixtures\bad-skills'
        if (Test-Path -LiteralPath $fixture) {
            $fx = @(& $python $spec --root $fixture 2>&1)
            if ($LASTEXITCODE -ne 0) { Pass 'spec checker rejects the known-bad fixture' }
            else { Fail 'spec checker ACCEPTED the known-bad fixture - it is not reading what it claims to read' }
        } else {
            Fail 'no known-bad fixture: a checker that has never failed reads green when it has checked nothing'
        }
        # The must-allow arm: a checker that rejected every skill would pass the known-bad arm forever. Run it
        # against a clean fixture (relative to -Repo) and require exit 0, errors empty, and checked >= 2.
        $goodFixture = Join-Path $Repo 'tools\fixtures\good-skills'
        if (Test-Path -LiteralPath $goodFixture) {
            $goodOut = @(& $python $spec --root $goodFixture --json 2>&1)
            $goodCode = $LASTEXITCODE
            $goodReport = $null
            try { $goodReport = ($goodOut -join "`n") | ConvertFrom-Json } catch { $goodReport = $null }
            $goodChecked = if ($goodReport -and $null -ne $goodReport.checked) { [int]$goodReport.checked } else { 0 }
            $goodErrorCount = if ($goodReport -and $null -ne $goodReport.errors) { @($goodReport.errors).Count } else { -1 }
            if ($goodReport -and $goodCode -eq 0 -and $goodErrorCount -eq 0 -and $goodChecked -ge 2) {
                Pass ("spec checker accepts the clean fixture ({0} skills, 0 errors)" -f $goodChecked)
            } else {
                $detail = if ($goodErrorCount -gt 0 -and $goodReport) { ' first: ' + $goodReport.errors[0] } else { '' }
                Fail ("spec checker REJECTED the clean fixture: exit {0}, {1} error(s), {2} checked{3}" -f `
                    $goodCode, $(if ($goodErrorCount -ge 0) { $goodErrorCount } else { 'unknown' }), $goodChecked, $detail)
            }
        } else {
            Fail 'no must-allow fixture: a checker that rejects everything reads green on the known-bad fixture alone'
        }
    }
}

# 3. the dashboard is generated, never hand-edited
$dash = Join-Path $Repo 'dashboard.html'
if (Test-Path -LiteralPath $dash) {
    $body = Get-Content -Raw -LiteralPath $dash
    if ($body -match 'Generated \d{4}-\d\d-\d\d') { Pass 'dashboard carries its generation time' }
    else { Fail 'dashboard.html has no generation stamp - regenerate it' }
} else { Fail ("dashboard.html is missing: {0}" -f $dash) }

if ($Json) {
    $ok = ($failures.Count -eq 0)
    [ordered]@{ ok = $ok; checks = $checks; failures = @($failures) } | ConvertTo-Json -Compress -Depth 5
    if ($ok) { exit 0 } else { exit 1 }
}
if ($failures.Count -gt 0) { Write-Output ("protocol: {0} failure(s)" -f $failures.Count); exit 1 }
Write-Output 'protocol: all checks passed'
exit 0
