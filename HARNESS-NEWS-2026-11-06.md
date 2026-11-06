# HARNESS-NEWS-2026-11-06 — seed

**Window:** this is the seeding entry, not a scan. It records why the task exists, what the starting list is, and what is *not*
yet known, so tomorrow's scan has a dated baseline to move from.

## Source that started it

The user pointed at a short comparing coding-agent skill packs:

- "Three AI Coding Skill Packs Compared | AI-Native Builder Week 2 Day 2", George Wang, uploaded **2026-11-04**, 2:33,
  1.8K views — https://www.youtube.com/watch?v=TlHP1St5CYE (accessed 2026-11-06; **no transcript available**, so only the
  description's repo list was readable — no claim in this file rests on the video's spoken content).

The description names eleven repositories. They are **queued, not verified**: none has been read, and no statement about their
content, quality or activity is made here. The queue lives in `SOURCES.md` with a "read?" column, so progress is visible instead of
assumed.

| repo | the one thing worth checking first |
|---|---|
| https://github.com/addyosmani/agent-skills | how it maps task → skill, versus our `using-agent-skills` |
| https://github.com/anthropics/skills | packaging conventions around a skill definition |
| https://github.com/obra/superpowers | its dispatch mechanism — the reason we left it unregistered |
| https://github.com/mattpocock/skills | granularity of a single-practice skill |
| https://github.com/cursor/plugins/tree/main/pstack | hooks/plugin extension points, a different shape from skills |
| https://github.com/EveryInc/compound-engineering-plugin | whether its spec → plan → review chain is better than `PLAN.json` + the driver |
| https://github.com/kunchenguid/no-mistakes | how it encodes constraints and refuses shortcuts |
| https://github.com/garrytan/gstack | claimed breadth versus implemented breadth |
| https://github.com/multica-ai/andrej-karpathy-skills | a small set as a control: does size predict usefulness |
| https://github.com/affaan-m/ECC | what survived the rename from `everything-claude-code` |
| https://github.com/georgewangyu/GeorgeCodingAgent | its loop, not its prompt library |

## What is already known on this box (the "does it apply here" side)

These are not sources; they are the surfaces any item has to be compared against. Dates are when each was last measured.

| surface | evidence | date |
|---|---|---|
| plan loop driver | one task per session, branch, suite gate, merge; `Invoke-Invoke-GitQuiet` typo made every successful task exit 1 | 2026-11-06 |
| loop survival | a `Start-Process` child dies with the tool's job object; a persisted service survives | 2026-11-05/06 |
| UI test harness | asserts the first screen after launch; windows mapped off-screen so a run steals no focus | 2026-11-03 |
| measurement gates | startup 6.2 s on 2,935 pictures; merge-equivalence gate in two seconds | 2026-11-02/03 |
| skill packs | 25 engineering skills, 19 document/design skills vendored and pinned | 2026-10-06 |

## Checked and nothing moved

- Nothing. This is the first entry; the scan starts from tomorrow.

## Shortlist for tomorrow's scan

1. Read `addyosmani/agent-skills` and answer one question: does its task → skill map beat ours, and by what measure?
2. Read `EveryInc/compound-engineering-plugin` for anything its chain does that our driver does not.
3. Check `anthropics/skills` release activity since 2026-10-06 (our vendored pin date) and say whether the pin should move.
