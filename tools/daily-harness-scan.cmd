@echo off
REM Daily harness/workflow research scan - one non-interactive omp run.
REM Created 2026-11-06 for Kevin: "another daily research task like our local llm one, but for expanding on the work we did
REM today building custom harnesses and workflows."
REM Registered as the Windows scheduled task "omp daily harness scan" (daily 07:45, runs when available).
REM
REM The scan is READING ONLY: no clones, installs, builds, runs of third-party code, inference or benchmarks. It writes one file
REM (HARNESS-NEWS-<date>.md), refreshes the reads in SOURCES.md, updates the README report list, and commits only those paths -
REM never "git add -A", so an unrelated uncommitted change is never swept into its commit.
REM
REM Run it by hand the same way the task runs it; the log is %TEMP%\daily-harness-scan.log.
REM Pass a single word to exercise the mechanism without running a scan (a quoted phrase with a colon trips cmd's parser):
REM   daily-harness-scan.cmd SCAN-OK
setlocal
set "REPO=C:\Users\kevin\harness-lab"
set "OMP=%USERPROFILE%\.local\bin\omp.exe"
set "LOG=%TEMP%\daily-harness-scan.log"
set "PROMPT=Standing instruction: the daily harness and workflow research scan. Read C:\Users\kevin\harness-lab\README.md (the rules), SOURCES.md (the artefact queue), PEOPLE.md (the people queue; read at most two of them per scan, and answer the question each row names) and the most recent HARNESS-NEWS-*.md, then write today's HARNESS-NEWS-<YYYY-MM-DD>.md: what moved since the previous scan about custom agent harnesses and development workflows (skill packs, plugin/hook models, plan-and-loop drivers, evaluation harnesses, spec-to-code pipelines); every claim with a source and a date; whether it applies to our surfaces named in SOURCES.md and which file it would change; what an existing instrument would test it and what that costs; a ranked shortlist of at most seven items; and a checked-and-nothing-moved list. Mark each source read in SOURCES.md, update the README report list, then commit exactly those paths and push - never git add -A. Reading only: no clones, installs, builds, no running of third-party code, no inference or benchmarks. Write only inside C:\Users\kevin\harness-lab: reading C:\Users\kevin\ai_bench\image-models-20261020 and C:\Users\kevin\local-llm-lab evidence is allowed for comparison, modifying anything there is not."
set "PROMPT=%PROMPT% Also cover, every run and with priority: multi-agent and swarm architecture news - swarm speed/quality benchmarks (e.g. Vals, OpenCollab, SWE-Team-Bench, AsynCodeBench), parallel candidates and selection vs retry, planner/reviewer/implementer role separation, delegation and handoff failures, orchestration frameworks (Symphony, LangGraph, Microsoft Agent Framework, OpenAI Agents SDK, Agentic Workflows), and cost per verified outcome - plus agent harness architecture news (skill packs, hooks, evaluation harnesses, headless mode, permission and approval models).
set "PROMPT=%PROMPT% Also check the Google Photos phone-screenshot source every run: the automatic album Collections -> Screenshots & recordings via the signed-in Chrome browser relay (photos.google.com) and the durable triage queue in C:\Users\kevin\harness-lab\photos-posts\ (README.md, TLDR.md, untriaged raw/NNN.jpg, manifest.json labels). Triage at least 12 untriaged raw/NNN.jpg this run (or all if fewer remain) with an LLM/agent/harness angle: keep as NNN.md sidecar + TLDR.md row, or record in SKIPPED.md with number, capture time, what it is and category; update the TLDR.md/README.md counts. Reporting 'N remain untriaged' without triaging them is not a pass. Tag kept items [GP] with capture timestamp and transcribed claim, and if Google Photos is unreachable say so explicitly rather than skipping silently.
set "RUNVERIFY=1"
if not "%~1"=="" set "PROMPT=%~1"
if not "%~1"=="" set "RUNVERIFY=0"

set "LOCK=%TEMP%\omp-scan.lock"
REM One omp scan at a time: the lab news scan (07:30) and this one (08:15) share a machine that measures, and two sessions at once is
REM the interference the lab rules forbid. Creation of a directory is atomic, so it is the lock. A lock older than a day is stale -
REM no scan runs that long under a 90-minute cap - and is cleared rather than blocking every future run.
if exist "%LOCK%" forfiles /p "%TEMP%" /m "omp-scan.lock" /d -1 /c "cmd /c rmdir /s /q @path" >nul 2>&1
if exist "%LOCK%" (
  echo [%DATE% %TIME%] another omp scan holds %LOCK% - exiting >> "%LOG%"
  exit /b 3
)
mkdir "%LOCK%" 2>nul
echo %RANDOM% > "%LOCK%\pid"
echo [%DATE% %TIME%] daily harness scan start >> "%LOG%"
REM Marker: the verifier accepts a suffixed same-day file, so it must know when THIS run started.
type nul > "%TEMP%\daily-harness-scan.start"
"%OMP%" -p "%PROMPT%" --cwd "%REPO%" --thinking high --max-time 90m >> "%LOG%" 2>&1
set "RC=%ERRORLEVEL%"
echo [%DATE% %TIME%] daily harness scan exit %RC% >> "%LOG%"
REM A start line without this exit line means the wrapper was killed. A clean exit code is not evidence that a report exists.
REM The repo gate runs whether or not a scan happened: a broken tool must fail the scheduled task, not wait to be noticed.
powershell -NoProfile -ExecutionPolicy Bypass -File "%REPO%\tools\protocol-check.ps1" >> "%LOG%" 2>&1
if errorlevel 1 set "RC=1"
if "%RUNVERIFY%"=="1" powershell -NoProfile -ExecutionPolicy Bypass -File "%REPO%\tools\verify-scan.ps1" -Repo "%REPO%" -Marker "%TEMP%\daily-harness-scan.start" >> "%LOG%" 2>&1
if errorlevel 1 set "RC=1"
endlocal & exit /b %RC%
rmdir /s /q "%LOCK%" 2>nul
