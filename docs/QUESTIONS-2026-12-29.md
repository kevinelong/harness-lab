# Questions - 2026-12-29

## Q77 - a dead round's llama-server stalls every fleet round again; Q76 still open (measured 2026-12-29 01:30)

Recurrence of Q76 (QUESTIONS-2026-12-28.md), with a cleaner measurement than last night. The local-llm-lab round
`the-qwen4-iq2-xxs-knowledge-score-is-remeasured-on-b13762` ran 01:14:45-01:23:19 PST (512.6 s, 8.54 min measured,
budget 30 min) and was ended by the 5-quiet-minute watchdog, not by its budget. The worker's python started
`llama-server.exe` at 01:16:54 (`C:/Users/kevin/ai_bench/staged-llamacpp-b13762/bin/llama-server.exe -m
D:/models/qwen4-35b-a3b/Qwen4-35B-A3B-UD-IQ2_XXS-00001-of-00002.gguf --host 127.0.0.1 --port 8080 -c 8192 -np 1
-ngl 99 -ncmoe 16 -t 16 -fa on`), pid **8780**, parent 82568 already gone, port 8080 owned by 8780, 9,790 MiB of
12,227 MiB VRAM in use (nvidia-smi twice 5 s apart: 2 % then 0 % - card not wedged).

Measured 01:30: free physical 34.11 GiB; commit limit 71.96 GiB, committed 57.71 GiB -> **headroom 14.24 GiB**
(above the manager's 4 GiB stop threshold, so this cycle was not a stop - unlike 12-28 at 1.07 GiB). Yet
`fleet-round.log` 01:29:13 already skipped: "free=34.2 GiB commit_headroom=14.58 GiB models=[llama-server(8780)]
- a model server is resident: llama-server(8780)". **Every fleet round in every project is refused while pid 8780
lives**, so the fleet is stalled even though the machine has headroom.

Cause of the leak: the worker launched the server with `subprocess.Popen` and recorded `server.pid` in its scratch
`C:/Users/kevin/ai_bench/qwen4-knowledge-b13762-20261229/`; the driver's post-round orphan check names only
cargo/rustc (`orphaned tests: none - no cargo or rustc process started with <id> was still running`), so nothing
stopped the server when the session was killed. Nothing was killed by this cycle: Q76 ("may the manager stop a model
server whose owning session has exited?") is still unanswered, and the conservative choice stands.

Questions for Kevin:
1. **Q76** - may the manager stop a dead round's llama-server (pid 8780 here)? One `Stop-Process` restores
   fleet-round for all projects; without it the fleet waits for a person.
2. Should the driver (plan-loop) treat a resident model server as an orphan to report/stop after a round whose
   session died, the way it already handles orphaned cargo/rustc? The measured cost of not doing so is a night's
   fleet stall with 14 GiB of headroom free.

## Q78 - iimage's nightly gate-installed-binary fails: release binary missing and the Start Menu runs the debug build (measured 2026-12-29 02:30)

`C:/Users/kevin/iimage/logs/nightly.log` 2026-12-29T02:30:02: `iimage: sweep FAIL in 1521.9s exit 1`,
`FAIL gate-installed-binary 0s exit 1`, `gates: 1 of 41 failed`, with two FAIL lines:
`the release binary exists C:\Users\kevin\iimage\target\release\iimage.exe` (the file does not exist; only
`target\debug\iimage.exe`, 18,936,320 bytes, dated 2026-12-29 02:31, is present) and
`the Start Menu entry points at it C:\Users\kevin\iimage\target\debug\iimage.exe` (the `iimage.lnk` shortcut target
is the debug binary, not the release one). This is the first night the gate failed; 12-26..12-28 failed on the
wheel-storm flake and `move-confirm-responsive` instead (the latter fixed by PR #38). The app-driven sweep passed in
57.6 s exit 0.

Not a checker defect: `scripts/gate-installed-binary.ps1` skips in a linked worktree (`exit 0`), so it can only
judge the primary checkout; both FAILs describe the real state of `C:\Users\kevin\iimage`. A worker row cannot fix it
(the worktree has its own `target\` and the shortcut can only point at the primary checkout), and the manager did not
rebuild or re-point Kevin's Start Menu shortcut.

Question for Kevin: rebuild the release binary in the primary checkout (`cargo build --release`, ~1m20 in the record)
and re-point the Start Menu / taskbar shortcuts at `target\release\iimage.exe`, or say the debug entry is intended.
