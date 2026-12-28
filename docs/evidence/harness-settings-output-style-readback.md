# Harness output-style and approval settings read back from config and a run log (2026-12-28)

Row `harness-settings-output-style-readback`. Branch `plan/harness-settings-output-style-readback`.
Source: `photos-posts/051.md` - an X thread claiming Claude Code's `/config outputStyle=proactive` makes an
agent "do more and pester less often"; the reply names the trade: fewer check-ins, more diff review.
This is the read-back branch: what our harnesses declare for output style, approvals and interruptions, and
what a real driver log shows happened. No model was run for this row; only `omp config get/list` and file reads.

## Where the settings are declared

- `C:/Users/kevin/.omp/agent/config.yml` (280 lines; the live omp config, versioned in `omp-config`) -
  read back through `C:/Users/kevin/.local/bin/omp.exe` (omp/19.8.15) `config get` / `config list --json`.
- `C:/Users/kevin/plan-loop/scripts/run-plan.ps1` - the plan-loop worker driver: `-Thinking` default
  `'high'` (line 142) and the session argv `--cwd "{tree}" --thinking {Thinking} @"{brief}" --session-dir ...`
  (line 2195). No approval, output-style or sandbox flag exists in the argv.
- `C:/Users/kevin/harness-lab/tools/manager-loop.ps1:317` - the manager cycle starts omp with
  `--cwd <Repo> --thinking high @"<brief>" --session-dir <dir>`; same absence of approval/output-style flags.
- `C:/Users/kevin/harness-lab/tools/harness-compare.py` - the comparison runner's per-arm settings:
  omp temp `config.yml` with `tools.approvalMode: yolo` (line 1203), opencode `permission`
  `{bash: allow, edit: allow, webfetch: deny}` plus `--auto` (lines 1233, 1245), codex
  `--dangerously-bypass-approvals-and-sandbox` (line 1274), Claude Code `-p ... --output-format json
  --permission-mode bypassPermissions` (line 1349) and no `--output-style`.
- `C:/Users/kevin/.claude/settings.json` and `settings.local.json` - Claude Code's own config.

## Settings read back

| Setting | Value | Observed effect |
|---|---|---|
| omp `outputStyle` (the post's lever: `proactive`) | **not a setting**: `omp config get outputStyle` prints `Unknown setting: outputStyle`; not in `config.yml`; `config list --json` (728 keys) has no key containing `outputstyle`, and no `output-style` | No effect observed in this run - omp 19.8.15 offers no output-style switch to set. Named logs read: `logs/plan-20261228-085920-harness-settings-output-style-readback.log` and `logs/manager-20261228-083011.out`. The nearest keys are unrelated (`mnemopi.proactiveLinking: false`, `tools.agentCursorStyle: raster`). |
| Claude Code `outputStyle` (`proactive`) | **not set**: no `outputStyle` in `~/.claude/settings.json` or `settings.local.json`, no `~/.claude/output-styles/` directory, and `harness-compare.py:1349` passes no `--output-style` | No effect observed in this run - no Claude arm ran; named log `logs/plan-20261228-085920-harness-settings-output-style-readback.log`. |
| omp `tools.approvalMode` (`config.yml:18`) | `yolo` (`omp config get tools.approvalMode` -> `yolo`) | Unattended tool use with zero prompts. In this row's driver log `logs/plan-20261228-085920-harness-settings-output-style-readback.log` the session was started as `engine=omp model=config-default thinking=high budget=20m` and ran `omp config`, `git`, and file reads with no approval step. The 08:30 manager cycle (`logs/manager-loop.log:5736`) ran 20 minutes and committed/pushed `a33ecd9` unattended; `logs/manager-20261228-083011.out` (2,335,677 bytes) contains 0 matches for `approval required|waiting for approval|permission prompt`, and its `.err` file is 0 bytes. |
| omp `tools.approval` (`config.yml:19-21`) | `bash: allow`, `eval: allow`; `tools.approvalKeys: default` | Same run: no approval prompt in the manager cycle output (0 matches above) or the finished 719-line worker log `logs/plan-20261228-082452-ledger-records-max-concurrent-agents-supervised.log` (0 matches). Effect beyond `approvalMode: yolo` cannot be separated in a log that already has yolo. |
| omp `bash.allowCompoundCommands` (`config.yml:23`) + 114 `bash.patterns` (`config.yml:24-280`, all `approval: allow`) | `true`; 114 allow rules | No effect isolated in this run; these are the allow-list beneath `approvalMode: yolo`. Named log `logs/manager-20261228-083011.out`. |
| omp `interruptMode` / `ttsr.interruptMode` / `input.confirmInterrupt` | `immediate` / `always` / `false` (`omp config get` and `config list`) | No effect observed in this run - the session was never user-interrupted; the only interruption was the driver's wall budget (next row). Named log `logs/manager-loop.log`. |
| omp `ask.enabled` / `ask.timeout` / `ask.notify` (check-ins) | `true` / `0` / `on` | No effect observed in this run - no `ask` call appears in the named logs `logs/manager-20261228-083011.out` or `logs/plan-20261228-085920-harness-settings-output-style-readback.log`. |
| plan-loop driver `-Thinking` (`run-plan.ps1:142`) and argv (`run-plan.ps1:2195`) | default `high`; `--cwd <tree> --thinking high @"<brief>" --session-dir <dir>` | The value is recorded in the run log and honored on the command line: `logs/plan-20261228-085920-harness-settings-output-style-readback.log` line 2 reads `engine=omp model=config-default thinking=high budget=20m row=harness-settings-output-style-readback`; `logs/fleet-round.log:16870` reports `summary: ... thinking=high`. Same argv shape for manager cycles (`manager-loop.ps1:317`). No `--output-style`/approval flag in either argv: approvals come from `config.yml`. |
| plan-loop / manager budget (`run-plan.ps1` `Get-TaskBudget`; `manager-loop.ps1` `-Minutes`) | this row `budget=20m`; manager cycle 20 min | Observed: `logs/manager-loop.log:5737` - `2026-12-28 08:50:11  cycle 1: cut at the 20-minute budget` after `session starting` at `08:30:11` (`logs/manager-loop.log:5736`): the driver killed the session with `Stop-Process` at its budget, and the session's output still ends with its recap. That is the interruption setting actually in force. |
| harness-compare Claude arm (`harness-compare.py:1349`) | `--permission-mode bypassPermissions`; `CLAUDE_CONFIG_DIR` points at the scratch dir (line 1332) so `~/.claude/settings.json` is not loaded | No effect observed in this run - no comparison arm ran; named log `logs/plan-20261228-085920-harness-settings-output-style-readback.log`. |
| harness-compare other arms (`harness-compare.py:1203,1233,1245,1274`) | omp `approvalMode: yolo`; opencode `bash: allow`, `edit: allow`, `webfetch: deny` + `--auto`; codex `--dangerously-bypass-approvals-and-sandbox` | No effect observed in this run - no comparison arm ran; named log `logs/plan-20261228-085920-harness-settings-output-style-readback.log`. |
| Claude Code `permissions.defaultMode`, `skipDangerousModePermissionPrompt` (`~/.claude/settings.json`) | `bypassPermissions`, `true`; `settings.local.json` adds only an allow list | No effect observed in this run - no Claude Code run; matching comparator flag is the next row up. Named log `logs/plan-20261228-085920-harness-settings-output-style-readback.log`. |

## How measured (2026-12-28, omp/19.8.15)

```
$ omp --version
omp/19.8.15
$ omp config get outputStyle
Unknown setting: outputStyle
$ omp config get tools.approvalMode
yolo
$ omp config get interruptMode
immediate
$ omp config get ttsr.interruptMode
always
$ omp config get input.confirmInterrupt
false
$ omp config get ask.enabled   -> true
$ omp config get ask.timeout   -> 0
$ omp config get ask.notify    -> on
$ omp config get bash.allowCompoundCommands -> true
$ omp config list --json | (728 keys; any key containing "outputstyle": False;
  keys containing "style" or "proactive": ['mnemopi.proactiveLinking', 'tools.agentCursorStyle'])
$ grep -c 'approval required|waiting for approval|permission prompt' \
    C:/Users/kevin/harness-lab/logs/manager-20261228-083011.out    -> 0
$ wc -c C:/Users/kevin/harness-lab/logs/manager-20261228-083011.out.err -> 0
$ python tools/gate-harness-settings-readback.py
gate: OK - harness output-style/approval settings read back with observed effects
$ python tools/check-docs.py --root .
check-docs: 337 markdown file(s) under C:\Users\kevin\harness-lab-work\harness-settings-output-style-readback
check-docs: ok
```

## Finding

The post's lever is Claude Code-specific: omp 19.8.15 has no `outputStyle` key at all (the config read
answers `Unknown setting`), and our Claude Code config does not set one either. The "pester less" half of
the trade is already realised in this lab by a different switch: `tools.approvalMode: yolo` in
`~/.omp/agent/config.yml` (and `--permission-mode bypassPermissions` for the Claude comparator arm), so
runtime check-ins are zero by configuration. The other half - more post-hoc diff review - is not measured
here and is the sibling row `harness-compare-reports-interruptions-and-review-time`.
