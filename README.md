# harness-lab

A daily, reading-only research scan about **custom harnesses and development workflows** — the layer above the model: agent
skill packs, plugin systems, task runners, spec-to-code pipelines, evaluation harnesses, and the unattended-loop patterns we
build on this box. It exists because that work is moving weekly and none of it is in a changelog we follow.

It is the sibling of `local-llm-lab`'s nightly news scan: same shape (one non-interactive `omp` run, `--thinking high`, one
report per day, dated claims with sources), different subject.

## What it produces

- `HARNESS-NEWS-<YYYY-MM-DD>.md` — one per day: what moved, each claim with a source and a date, whether it applies to *our*
  harnesses (OMP skills, the vendored skill packs, `agent-plan-loop`, `image-models` gates, the lab's measurement harness),
  what an existing instrument would test it, what the test costs, and a ranked shortlist.
- `SOURCES.md` — the standing seed list, each entry with when it was last checked and what was found, so the scan does not
  re-read the same README every day.

## Rules the scan runs under

1. **Reading only.** No installs, no clones, no builds, no runs of third-party code, no inference, no benchmarks. Fetching a
   README or a release page is reading; `npm i` is not.
2. **Every claim dated.** A repo that exists is not news; a commit, a release, a benchmark number or a changed claim is.
3. **Names that cost us.** If an item implies changing our harness, say which file and what it would break.
4. **Never `git add -A`.** The scan commits only `HARNESS-NEWS-<date>.md`, `SOURCES.md` and this README's index.
5. **No invented sources.** If a page cannot be read, it says so instead of paraphrasing what it imagines is there.

## Running it

```bat
tools\daily-harness-scan.cmd            :: the real scan, as the scheduled task runs it
tools\daily-harness-scan.cmd SCAN-OK    :: exercises the mechanism without scanning
```

Log: `%TEMP%\daily-harness-scan.log`. Scheduled task: **`omp daily harness scan`**, daily 07:45, run-when-available.

## Reports

| date | headline |
|---|---|
| 2026-11-06 | seeded from the skill-pack comparison video: 11 repos, none read yet |
