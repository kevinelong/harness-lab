# Can this project's gate actually run in a task tree? Prove it before the fleet points at it.
#
# Built 2026-12-04 after fc blocked three rows in a row for three different environment defects and none for its own code:
#   - a bare worktree has no node_modules, so `--strict` counted 31 skips as failures (registry had no stores);
#   - the registry then named the tracked `apid/` instead of the ignored `apid/node_modules` (checks.mjs tests the latter);
#   - a surviving junction left a directory git had deregistered, which refused every later attempt.
# Each was found by a person reading a block. This script finds them in one minute, before a row is spent.
#
#   powershell -NoProfile -File tools/check-project-drivable.ps1                 # every registered project
#   powershell -NoProfile -File tools/check-project-drivable.ps1 -Only fc,tile-lab
#
# It creates a throwaway worktree at the project's trunk, links the stores its registry entry declares, runs its gate, and
# compares the result with the same gate in the main checkout. A project whose gate passes in main and fails (or skips) in
# the worktree is NOT drivable: that is the verdict, named with the count of skips.
param(
    [string[]]$Only = @(),
    [int]$Minutes = 12,
    [string]$Registry = 'C:\Users\kevin\harness-lab\devloop.json'
)

$ErrorActionPreference = 'Continue'
$spec = Get-Content -Raw -Encoding utf8 -LiteralPath $Registry | ConvertFrom-Json
$projects = @($spec.projects)
if ($Only.Count) { $projects = @($projects | Where-Object { $Only -contains $_.name }) }

function Run-Gate([string]$Dir, [string]$Command, [int]$LimitSec) {
    $out = Join-Path $env:TEMP ("drivable-{0}.log" -f ([guid]::NewGuid().ToString('N').Substring(0, 8)))
    $codeFile = "$out.code"
    $escapedCode = $codeFile.Replace("'", "''")
    # The wrapper records the gate's own exit code into a file. Start-Process -PassThru leaves ExitCode empty for a
    # redirected process under PowerShell 5.1 (measured 2026-12-14, again), and `-Command "& { <cmd> }"` swallows the
    # exit code unless the block exits with $LASTEXITCODE itself - lumen's gate exited 3 in a test and the old wrapper
    # reported 0. Read the marker, never the Process object; the wrapper still exits with the code so a caller of this
    # script can see it too.
    $wrapped = "& { " + $Command + " }; `$ok = `$?; `$ec = `$LASTEXITCODE; if (`$null -eq `$ec) { if (`$ok) { `$ec = 0 } else { `$ec = 1 } }; Set-Content -LiteralPath '$escapedCode' -Value `$ec -Encoding ascii; exit `$ec"
    $proc = Start-Process -FilePath 'powershell.exe' -ArgumentList '-NoProfile', '-Command', $wrapped -WorkingDirectory $Dir -PassThru -WindowStyle Hidden -RedirectStandardOutput $out -RedirectStandardError "$out.err"
    # WaitForExit(ms) returns false while the redirected streams are still flushing, even for a process that has already
    # ended - measured 2026-12-04, the same trap as the GPU probe: a 10 s gate was reported as "timeout" after 10 s. Ask
    # HasExited first, and only a process that is genuinely still running is a timeout.
    $null = $proc.WaitForExit($LimitSec * 1000)
    $exited = [bool]$proc.HasExited
    if (-not $exited) { try { Stop-Process -Id $proc.Id -Force } catch { } }
    try { $proc.WaitForExit() } catch { }
    $rawCode = $null
    if (Test-Path -LiteralPath $codeFile) {
        try { $rawCode = (Get-Content -LiteralPath $codeFile -Raw -ErrorAction Stop).Trim() } catch { }
    }
    $text = (Get-Content -LiteralPath $out -Raw -ErrorAction SilentlyContinue) + (Get-Content -LiteralPath "$out.err" -Raw -ErrorAction SilentlyContinue)
    Remove-Item -LiteralPath $out, "$out.err", $codeFile -ErrorAction SilentlyContinue
    # A gate may print "31 passed · 0 failed · 0 skipped" (fc), one "ok" per check (iimage), or its own summary with
    # no counts at all (lumen prints "gates: all passed") - counts are read where printed, and the exit code is the
    # verdict's fallback. An unread code is named, never treated as 0.
    $passed = 0
    $failed = 0
    $skipCount = 0
    foreach ($m in [regex]::Matches("$text", '(?i)(\d+)\s+passed')) { $passed += [int]$m.Groups[1].Value }
    foreach ($m in [regex]::Matches("$text", '(?i)(\d+)\s+failed')) { $failed += [int]$m.Groups[1].Value }
    foreach ($m in [regex]::Matches("$text", '(?i)(\d+)\s+skipped')) { $skipCount += [int]$m.Groups[1].Value }
    if (-not $passed -and -not $failed) {
        $passed = ([regex]::Matches("$text", '(?im)^\s*ok\b')).Count
        $failed = ([regex]::Matches("$text", '(?im)^\s*(FAIL|not ok|CHECK FAILED)\b')).Count
    }
    $tail = @("$text" -split "`r?`n" | Where-Object { $_.Trim() } | Select-Object -Last 3) -join ' | '
    $codeOut = 'timeout'
    if ($exited) {
        $codeOut = 'unread'
        if ($rawCode -match '^-?\d+$') { $codeOut = [int]$rawCode }
        else {
            try { $proc.Refresh() } catch { }
            try { if ($null -ne $proc.ExitCode -and "$($proc.ExitCode)" -match '^-?\d+$') { $codeOut = [int]$proc.ExitCode } } catch { }
        }
    }
    return [ordered]@{ exited = $exited; code = $codeOut; passed = $passed; failed = $failed; skipped = $skipCount; tail = $tail }
}

$rows = @()
foreach ($p in $projects) {
    $path = "$($p.path)"
    if (-not (Test-Path -LiteralPath $path)) { $rows += [pscustomobject]@{ project = $p.name; drivable = 'no'; why = 'the directory does not exist'; main = ''; tree = '' }; continue }
    $isRepo = ((& git -C $path rev-parse --is-inside-work-tree 2>$null) -join '').Trim() -eq 'true'
    if (-not $isRepo) { $rows += [pscustomobject]@{ project = $p.name; drivable = 'n/a'; why = 'not a git work tree'; main = ''; tree = '' }; continue }
    $branch = if ("$($p.branch)".Trim()) { "$($p.branch)".Trim() } else { 'master' }
    $test = "$($p.test)"
    if (-not $test.Trim()) { $rows += [pscustomobject]@{ project = $p.name; drivable = 'n/a'; why = 'no test in the registry'; main = ''; tree = '' }; continue }

    $main = Run-Gate $path $test ($Minutes * 60)
    $tmp = Join-Path $env:TEMP ("drivable-{0}-{1}" -f ($p.name -replace '[^\w.-]', '-'), [guid]::NewGuid().ToString('N').Substring(0, 6))
    $treeResult = $null
    $note = ''
    try {
        & git -C $path worktree add -q --detach $tmp "origin/$branch" 2>&1 | Out-Null
        if (-not (Test-Path -LiteralPath $tmp)) { throw "the worktree was not created at origin/$branch" }
        foreach ($raw in @($p.dependencyStores)) {
            foreach ($piece in ("$raw" -split '[,;]')) {
                $rel = "$piece".Trim().Replace('/', '\')
                if (-not $rel) { continue }
                $src = Join-Path $path $rel
                $dst = Join-Path $tmp $rel
                if (-not (Test-Path -LiteralPath $src)) { $note += "missing store '$rel' in the main checkout; "; continue }
                $parent = Split-Path -Parent $dst
                if (-not (Test-Path -LiteralPath $parent)) { New-Item -ItemType Directory -Force -Path $parent | Out-Null }
                if (-not (Test-Path -LiteralPath $dst)) { New-Item -ItemType Junction -Path $dst -Target $src -ErrorAction SilentlyContinue | Out-Null }
            }
        }
        $treeResult = Run-Gate $tmp $test ($Minutes * 60)
    } catch {
        $note += $_.Exception.Message
    } finally {
        if (Test-Path -LiteralPath $tmp) {
            foreach ($raw in @($p.dependencyStores)) {
                foreach ($piece in ("$raw" -split '[,;]')) {
                    $rel = "$piece".Trim().Replace('/', '\')
                    if (-not $rel) { continue }
                    $dst = Join-Path $tmp $rel
                    $item = $null
                    try { $item = Get-Item -LiteralPath $dst -Force -ErrorAction Stop } catch { continue }
                    if ($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) {
                        try { [System.IO.Directory]::Delete($dst, $false) } catch { }
                    }
                }
            }
            & git -C $path worktree remove --force $tmp 2>&1 | Out-Null
            & git -C $path worktree prune 2>&1 | Out-Null
            if (Test-Path -LiteralPath $tmp) { Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue }
        }
    }
    $verdict = 'yes'
    $why = $note.Trim()
    if (-not $treeResult) { $verdict = 'no'; $why = "the task tree could not be built: $note" }
    elseif ($treeResult.code -eq 'timeout') { $verdict = 'NO'; $why = "the gate timed out in the task tree after $Minutes minute(s)" }
    elseif (-not ($main.code -is [int])) { $verdict = 'NO'; $why = ("the gate's exit code could not be read in the main checkout ({0})" -f $main.code) }
    elseif (-not ($treeResult.code -is [int])) { $verdict = 'NO'; $why = ("the gate's exit code could not be read in the task tree ({0})" -f $treeResult.code) }
    elseif (${treeResult}.skipped -gt 0 -and $treeResult.passed -eq 0) { $verdict = 'NO'; $why = ("{0} skipped and none passed in the task tree - the gate could not run there" -f $treeResult.skipped) }
    elseif ($treeResult.failed -gt 0 -or $treeResult.code -ne 0) {
        $verdict = 'NO'
        $why = ("gate exit {0} in the task tree against {1} in main; {2} skipped{3}" -f $treeResult.code, $main.code, $treeResult.skipped, $(if ($why) { "; $why" } else { '' }))
    }
    elseif ($treeResult.passed -eq 0 -and $treeResult.failed -eq 0 -and $treeResult.skipped -eq 0 -and -not $why) {
        # no counts were printed (lumen prints "gates: all passed"): say that the verdict rests on the read exit code.
        $why = ("gate printed no pass/fail counts; exit {0} read in the task tree and {1} in main" -f $treeResult.code, $main.code)
    }
    $rows += [pscustomobject]@{
        project  = $p.name
        drivable = $verdict
        why      = $why
        main     = ("exit {0} ok={1} fail={2} skip={3}" -f $main.code, $main.passed, $main.failed, $main.skipped)
        tree     = $(if ($treeResult) { "exit {0} ok={1} fail={2} skip={3}" -f $treeResult.code, $treeResult.passed, $treeResult.failed, $treeResult.skipped } else { '' })
    }
}

$rows | Format-Table project, drivable, main, tree, why -AutoSize -Wrap | Out-String -Width 220 | Write-Output
$bad = @($rows | Where-Object { $_.drivable -eq 'NO' }).Count
Write-Output ("drivable: {0} of {1} projects cannot run their gate in a task tree" -f $bad, $rows.Count)
if ($bad) { exit 1 }
exit 0
