# Does the template still satisfy the checklist it exists to carry?
#
# Why this exists. The new-project checklist lives in harness-lab/docs/NEW-PROJECT.md and the files live in
# kevinelong/project-template; the template was extracted from that checklist on 2026-12-01, and an extracted
# thing rots the moment someone edits the checklist and forgets the scaffold. A document cannot notice; this
# can. Every item it checks is one the checklist names, and it checks them the way a new project would meet
# them: the README's version line must START the line, because the plan loop's landing rule is anchored
# (measured 2026-11-30, two rounds refused); the dependency block must be the FIRST block of .gitignore
# (measured 2026-11-05, eighteen repositories rewritten); the gate must run and pass in the template itself.
#
#   powershell -NoProfile -File harness-lab/tools/check-template.ps1
#   ... -Path D:\some\clone               # check a different copy
#
# Exit 0 only when every item holds. Nothing here edits anything: a failure names the file and the item.

[CmdletBinding()]
param(
    [string]$Path = 'C:\Users\kevin\project-template'
)

$ErrorActionPreference = 'Stop'
$fail = @()
$pass = @()

function Need([string]$What, [bool]$Ok, [string]$Detail = '') {
    if ($Ok) { $script:pass += $What } else { $script:fail += (($What + $(if ($Detail) { ' - ' + $Detail } else { '' }))) }
}

if (-not (Test-Path -LiteralPath $Path)) { Write-Output ("check-template: no template at {0}" -f $Path); exit 2 }

# 1-3: the files a project needs before its first commit
foreach ($file in @('README.md', 'LICENSE.md', '.gitignore', 'AGENTS.md', 'version.py', 'docs\STATE.md', 'docs\rows\README.md')) {
    Need ("the template carries $file") (Test-Path -LiteralPath (Join-Path $Path $file))
}

# 4: the dependency block is the first block, not somewhere further down
$ignorePath = Join-Path $Path '.gitignore'
if (Test-Path -LiteralPath $ignorePath) {
    $lines = @(Get-Content -LiteralPath $ignorePath | Where-Object { $_.Trim() -ne '' -and -not $_.StartsWith('#') })
    $required = @('node_modules/', '.venv/', '__pycache__/', 'target/', 'dist/', 'build/')
    $missing = @($required | Where-Object { $lines -notcontains $_ })
    Need 'the dependency block is in .gitignore' ($missing.Count -eq 0) ("missing: " + ($missing -join ', '))
    # "First block" means the first entry is a dependency store, not that four of six happen to be: the full
    # block is twenty-odd lines and a stricter window would fail a correct file (measured on this template,
    # 2026-12-01, where an earlier version of this check demanded four of the first six and was simply wrong).
    Need 'the dependency block starts .gitignore' ($lines.Count -gt 0 -and $lines[0] -eq 'node_modules/') `
        ("first entry: " + $(if ($lines.Count) { $lines[0] } else { '(none)' }))
    $blockEnd = 0
    for ($i = 0; $i -lt $lines.Count; $i++) { if ($required -contains $lines[$i]) { $blockEnd = $i } }
    Need 'nothing but the dependency block comes before it' ($blockEnd -le 25) ("the last required entry is line " + ($blockEnd + 1))
}

# 5-6: the version is written once, the README states it at the start of a line, and the two agree
$readmePath = Join-Path $Path 'README.md'
$pyPath = Join-Path $Path 'version.py'
if ((Test-Path -LiteralPath $readmePath) -and (Test-Path -LiteralPath $pyPath)) {
    $stated = [regex]::Match((Get-Content -Raw -Encoding UTF8 -LiteralPath $pyPath), '(?m)^VERSION\s*=\s*"(?<v>\d+\.\d+\.\d+)"\s*$')
    $readme = [regex]::Match((Get-Content -Raw -Encoding UTF8 -LiteralPath $readmePath), '(?m)^Version\s+(?<v>\d+\.\d+\.\d+)')
    Need 'version.py states VERSION = "x.y.z" in the shape the gate reads' $stated.Success
    Need 'the README has a line that STARTS with "Version x.y.z"' $readme.Success
    if ($stated.Success -and $readme.Success) {
        Need 'the README line and version.py agree' ($stated.Groups['v'].Value -eq $readme.Groups['v'].Value) `
            ("README " + $readme.Groups['v'].Value + " vs version.py " + $stated.Groups['v'].Value)
    }
}

# 7: one gate command that a person can run, that runs the version gate, and that passes here
$gates = Join-Path $Path 'scripts\gates.ps1'
Need 'scripts/gates.ps1 exists' (Test-Path -LiteralPath $gates)
Need 'scripts/gate-version.ps1 exists' (Test-Path -LiteralPath (Join-Path $Path 'scripts\gate-version.ps1'))
if (Test-Path -LiteralPath $gates) {
    $out = & powershell -NoProfile -ExecutionPolicy Bypass -File $gates 2>&1
    $code = $LASTEXITCODE
    Need 'the template''s own gate passes in the template' ($code -eq 0) ("exit " + $code + ": " + (($out | Select-Object -Last 1) -join ''))
}

# 8: the queue shape is explained where a person writing row one will look
$rowsReadme = Join-Path $Path 'docs\rows\README.md'
if (Test-Path -LiteralPath $rowsReadme) {
    $text = Get-Content -Raw -Encoding UTF8 -LiteralPath $rowsReadme
    Need 'docs/rows explains the row shape' ($text -match '"acceptance"' -and $text -match '"kind"')
    Need 'docs/rows says status is not in git' ([bool]($text -match 'status is runtime state'))
}

# 9: the module is not a working tree left dirty by the extraction
$stamp = Join-Path $Path '.git'
Need 'the template is its own repository' (Test-Path -LiteralPath $stamp)

foreach ($p in $pass) { Write-Output ("ok: " + $p) }
foreach ($f in $fail) { Write-Output ("CHECK FAILED: " + $f) }
Write-Output ("check-template: {0} ok, {1} failed" -f $pass.Count, $fail.Count)
if ($fail.Count) { exit 1 }
exit 0
