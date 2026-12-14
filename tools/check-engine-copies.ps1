# Name a second copy of the plan engine inside a registered project tree, without deleting or trusting it.
#
#   powershell -NoProfile -File tools\check-engine-copies.ps1                  # the live registry
#   powershell -NoProfile -File tools\check-engine-copies.ps1 -Registry <path>  # a fixture registry
#
# Measured 2026-12-13 16:45: plan-loop's docs/STATE.md has said since 2026-12-09 "remove iimage's copy of the engine
# once the fleet runs from here", and iimage still carries scripts/run-plan.ps1, scripts/plan-status.ps1 and
# scripts/plan-dispatch.ps1 while devloop.json's runner is C:\Users\kevin\plan-loop\scripts\run-plan.ps1. The copy is
# not harmless: the manager launcher measured on 2026-12-09 called C:\Users\kevin\iimage\scripts\plan-status.ps1,
# which the 12-09 extraction had emptied, so it measured two repositories and called the fleet healthy. Removing
# iimage's copy is a person's call, so this check only names the divergence. It never deletes anything.
#
# An engine file is any of run-plan.ps1, plan-status.ps1, plan-dispatch.ps1 found under a registered project's path.
# Files in the registered runner's own directory are the engine itself, not a copy; any other directory is a second copy.
#
# Prints one line per finding:
#   runner: <registered runner>              always
#   copy: <project> <file>                   a second copy (one per file)
#   none: no extra engine copy               when every registered tree is clean
# Exits 1 when at least one extra copy is found, 0 when none is found.
param(
    [string]$Registry = (Join-Path (Split-Path -Parent $PSScriptRoot) 'devloop.json')
)

$ErrorActionPreference = 'Stop'

$engineNames = @('run-plan.ps1', 'plan-status.ps1', 'plan-dispatch.ps1')
$skipDirs = @('.git', 'node_modules', 'target', 'dist', 'build', 'vendor', '.venv', 'venv', '.cache',
    '__pycache__', '.next', '.nuxt', '.deno', 'Pods', 'DerivedData')

if (-not (Test-Path -LiteralPath $Registry)) {
    throw "registry not found: $Registry"
}
$spec = Get-Content -Raw -Encoding utf8 -LiteralPath $Registry | ConvertFrom-Json
$runner = "$($spec.runner)".Trim()
if (-not $runner) {
    Write-Output 'error: registry names no runner'
    exit 1
}

function Normalize-Path([string]$Path) {
    if (-not $Path) { return '' }
    return [System.IO.Path]::GetFullPath($Path).TrimEnd('\', '/')
}

$runnerNorm = Normalize-Path $runner
$runnerDir = Normalize-Path (Split-Path -Parent $runner)

function Get-EngineFiles([string]$Root) {
    $found = New-Object System.Collections.Generic.List[string]
    if (-not (Test-Path -LiteralPath $Root -PathType Container)) { return $found }
    $queue = New-Object System.Collections.Queue
    $queue.Enqueue(@($Root, 0))
    while ($queue.Count -gt 0) {
        $item = $queue.Dequeue()
        $dir = [string]$item[0]
        $depth = [int]$item[1]
        foreach ($e in @(Get-ChildItem -LiteralPath $dir -Force -ErrorAction SilentlyContinue)) {
            if ($e.PSIsContainer) {
                if ($depth -ge 4) { continue }
                if ($skipDirs -contains $e.Name) { continue }
                if (($e.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) { continue }
                $queue.Enqueue(@($e.FullName, ($depth + 1)))
            } elseif ($engineNames -contains $e.Name) {
                $found.Add($e.FullName)
            }
        }
    }
    return $found
}

Write-Output ('runner: {0}' -f $runner)
$copies = New-Object System.Collections.Generic.List[string]
foreach ($p in @($spec.projects)) {
    if ($null -eq $p) { continue }
    $projectPath = "$($p.path)".Trim()
    if (-not $projectPath) { continue }
    $name = "$($p.name)".Trim()
    if (-not $name) { $name = Split-Path -Leaf $projectPath }
    foreach ($file in (Get-EngineFiles $projectPath)) {
        $fileNorm = Normalize-Path $file
        if ($fileNorm -ieq $runnerNorm) { continue }
        if ((Normalize-Path (Split-Path -Parent $file)) -ieq $runnerDir) { continue }
        $copies.Add(('copy: {0} {1}' -f $name, $file))
    }
}

foreach ($line in $copies) { Write-Output $line }
if ($copies.Count -eq 0) {
    Write-Output 'none: no extra engine copy'
    exit 0
}
exit 1
