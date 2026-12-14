# The gate a task-shaped project can have: a claim about a document, checked.
#
#   powershell -NoProfile -File tools/gate-note.ps1 -Doc docs/CHECKLIST.md -AllChecked
#   powershell -NoProfile -File tools/gate-note.ps1 -Doc README.md -Requires '^## Sources'
#   powershell -NoProfile -File tools/gate-note.ps1 -Doc docs/coverage.md -Count '^\| .* \|' -Expect 24
#   powershell -NoProfile -File tools/gate-note.ps1 -SelfTest
#
# Why this exists (Kevin, 2026-12-13): a registry entry needs a trunk and a gate. Software has both by construction; a
# research pack, a render matrix, a scan or a document set has neither until someone writes them. Without something like
# this, registering those folders means registering a project whose round has nothing to judge, and the honest options
# were "no gate at all" or a hand-written script per folder. This is the one script: it exits non-zero and NAMES what is
# wrong, so a round can be judged by it, and the same command is what a row's acceptance names.
#
# The rules are deliberately small. A gate that can assert anything asserts nothing: every rule here is a property a
# reader can check by eye in the document, and each failure names the line it read.
param(
    [string]$Doc,
    [switch]$AllChecked,
    [string]$Count,
    [int]$Expect = -1,
    [string]$Requires,
    [string]$Root = (Get-Location).Path,
    [switch]$SelfTest
)

$ErrorActionPreference = 'Stop'
$script:problems = New-Object System.Collections.ArrayList

function Note([string]$m) { Write-Output $m }

function Add-Problem([string]$m) { [void]$script:problems.Add($m) }

# Every unchecked box, with the line number a reader can go to. Both `- [ ]` and `* [ ]` count, indented or not; a box
# with a comment after it (`- [ ] x`) is still unchecked.
function Get-Unchecked([string[]]$lines) {
    $found = @()
    for ($i = 0; $i -lt $lines.Count; $i++) {
        if ($lines[$i] -match '^\s*[-*]\s\[\s?\]') { $found += ('line {0}: {1}' -f ($i + 1), $lines[$i].Trim()) }
    }
    return $found
}

function Get-Checked([string[]]$lines) {
    return @($lines | Where-Object { $_ -match '^\s*[-*]\s\[[xX]\]' })
}

function Test-Doc([string]$path, [string[]]$lines) {
    $text = ($lines -join "`n")
    if ($AllChecked) {
        $checked = Get-Checked $lines
        $open = Get-Unchecked $lines
        if ($checked.Count -eq 0 -and $open.Count -eq 0) {
            Add-Problem ("{0} has no checklist: -AllChecked needs at least one '- [ ]' / '- [x]' line, and a document that never had one must not pass" -f $path)
        } elseif ($open.Count -gt 0) {
            Add-Problem ("{0} has {1} unchecked item(s): {2}" -f $path, $open.Count, (($open | Select-Object -First 5) -join ' | '))
        } else {
            Note ("checked: {0} item(s) all complete in {1}" -f $checked.Count, $path)
        }
    }
    if ($Count) {
        $n = [regex]::Matches($text, $Count, [System.Text.RegularExpressions.RegexOptions]::Multiline).Count
        $want = if ($Expect -ge 0) { $Expect } else { -1 }
        if ($want -lt 0) {
            Add-Problem ("-Count '{0}' was given without -Expect, so nothing says what the number should be" -f $Count)
        } elseif ($n -ne $want) {
            Add-Problem ("{0}: /{1}/ matched {2} time(s), expected {3}" -f $path, $Count, $n, $want)
        } else {
            Note ("count: /{0}/ = {1} in {2}" -f $Count, $n, $path)
        }
    }
    if ($Requires) {
        if (-not [regex]::IsMatch($text, $Requires, [System.Text.RegularExpressions.RegexOptions]::Multiline)) {
            Add-Problem ("{0} does not contain /{1}/" -f $path, $Requires)
        } else {
            Note ("requires: /{0}/ found in {1}" -f $Requires, $path)
        }
    }
}

function Invoke-Gate([string]$root, [string]$doc) {
    $path = if ([System.IO.Path]::IsPathRooted($doc)) { $doc } else { Join-Path $root $doc }
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
        Add-Problem ("the document does not exist: {0} (a note gate reads a file; a missing file is a failure, not a skip)" -f $path)
        return
    }
    $lines = [System.IO.File]::ReadAllLines($path)
    Test-Doc $doc $lines
}

function Invoke-SelfTest {
    $tmp = Join-Path ([System.IO.Path]::GetTempPath()) ('gate-note-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
    New-Item -ItemType Directory -Path $tmp | Out-Null
    $script:cases = 0
    $script:failed = 0
    function Check([string]$what, $actual, $expected) {
        $script:cases++
        if ("$actual" -eq "$expected") { Write-Output ("PASS {0}" -f $what) }
        else { $script:failed++; Write-Output ("FAIL {0}: expected '{1}', got '{2}'" -f $what, $expected, $actual) }
    }
    # Each case builds a document, runs the gate as a child process, and judges the exit code - the contract a round sees.
    function Gate([string]$name, [string]$content, [string[]]$flags) {
        $p = Join-Path $tmp $name
        [System.IO.File]::WriteAllText($p, $content, (New-Object System.Text.UTF8Encoding($false)))
        $argv = @('-NoProfile', '-File', $PSCommandPath, '-Doc', $p) + $flags
        $out = & powershell @argv 2>&1
        return @{ code = $LASTEXITCODE; text = ($out -join "`n") }
    }
    $r = Gate 'open.md' "- [x] one`n- [ ] two`n" @('-AllChecked')
    Check 'an unchecked item fails' $r.code 1
    Check 'and the failure names the line' ([bool]($r.text -match 'line 2: - \[ \] two')) 'True'
    $r = Gate 'done.md' "- [x] one`n- [x] two`n" @('-AllChecked')
    Check 'a finished checklist passes' $r.code 0
    $r = Gate 'none.md' "# a document with no checklist`n" @('-AllChecked')
    Check 'a document that never had a checklist does not pass' $r.code 1
    Check 'and says so' ([bool]($r.text -match 'has no checklist')) 'True'
    $r = Gate 'new.md' "- [ ] one`n" @('-AllChecked')
    Check 'a fresh checklist with open items fails' $r.code 1
    $r = Gate 'rows.md' "| a |`n| b |`n| c |`n" @('-Count', '^\| [a-z] \|\s*$', '-Expect', '3')
    Check 'a count that matches passes' $r.code 0
    $r = Gate 'rows2.md' "| a |`n| b |`n" @('-Count', '^\| [a-z] \|\s*$', '-Expect', '3')
    Check 'a count that does not match fails' $r.code 1
    Check 'and names both numbers' ([bool]($r.text -match 'matched 2 time\(s\), expected 3')) 'True'
    $r = Gate 'src.md' "## Sources`n`n- one`n" @('-Requires', '^## Sources')
    Check 'a required section passes' $r.code 0
    $r = Gate 'src2.md' "## Reading`n" @('-Requires', '^## Sources')
    Check 'a missing section fails' $r.code 1
    $absent = & powershell -NoProfile -File $PSCommandPath -Doc (Join-Path $tmp 'absent.md') -AllChecked 2>&1
    Check 'a missing document fails' $LASTEXITCODE 1
    Check 'and says the file is missing' ([bool](($absent -join "`n") -match 'does not exist')) 'True'
    $r = Gate 'combo.md' "- [x] done`n## Sources`n" @('-AllChecked', '-Requires', '^## Sources')
    Check 'two rules that both hold pass together' $r.code 0
    $r = Gate 'combo2.md' "- [ ] open`n## Sources`n" @('-AllChecked', '-Requires', '^## Sources')
    Check 'one of two rules failing fails the gate' $r.code 1
    $r = Gate 'count-noexpect.md' "| a |`n" @('-Count', '^\| [a-z] \|\s*$')
    Check 'a count without an expectation is a failure, not a pass' $r.code 1
    Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
    Write-Output ("gate-note selftest: {0} case(s), {1} failed" -f $script:cases, $script:failed)
    if ($script:failed -gt 0) { exit 1 }
    exit 0
}

if ($SelfTest) { Invoke-SelfTest }

if (-not $Doc) { Write-Output 'gate-note: -Doc is required (or -SelfTest)'; exit 2 }
if (-not ($AllChecked -or $Count -or $Requires)) {
    Write-Output 'gate-note: name at least one rule (-AllChecked, -Count with -Expect, or -Requires); a gate with no rule judges nothing'
    exit 2
}

Invoke-Gate $Root $Doc
if ($script:problems.Count -gt 0) {
    foreach ($p in $script:problems) { Write-Output ('gate-note: ' + $p) }
    Write-Output ("gate-note: {0} problem(s) in {1}" -f $script:problems.Count, $Doc)
    exit 1
}
Write-Output ("gate-note: {0} passed" -f $Doc)
exit 0
