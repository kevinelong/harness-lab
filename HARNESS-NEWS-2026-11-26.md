# HARNESS-NEWS-2026-11-26 — a skill was deleted on its own numbers, and five checks were reading the spelling instead of the value

**Scanned 2026-11-26**, window = `2026-11-25T16:15Z` -> `2026-11-26T16:15Z` (since `25`'s report was written).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view` over `garrytan/gstack-evals`, `garrytan/gstack`, `garrytan/g-harness-evals`,
`amd/gaia`, `UKGovernmentBEIS/inspect_ai`, `kunchenguid/no-mistakes`, `EveryInc/compound-engineering-plugin`, `cursor/plugins`,
`anthropics/skills`, `addyosmani/agent-skills`, `obra/superpowers`, `vercel-labs/skills`, `mattpocock/skills`,
`agenthooksprotocol/agent-hooks-protocol`, `dsifry/harnesseval`, `asmartbear/asb-skills`, `ai-evals-course/evals-skills`,
`prime-radiant-inc/*`; `curl` over eight feeds (Lenny's, Tidy First, Fowler's atom, Pragmatic Engineer, Gilad, SVPG, Product Talk,
Latent Space) and one page; `omp --version`; `git -C` over the three vendor packs; `find`/`grep`/`python` over
`C:/Users/kevin/.omp/vendor` and `C:/Users/kevin/iimage` (read only); `powershell -File tools/protocol-check.ps1` twice, once
against a throwaway empty directory inside this repo (created and removed). Nothing written outside this repository, and the
wrapper was **not** run: `SCAN-OK` reaches a real `omp` session, which this scan's own rules forbid.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the eval lab retracts its own cuts), `11` (an eval's images leaked the
answer), `12` (three of four stages stopped for supply), `13` (a router cost 29.7% more), `14` (two harnesses found the gate
defect), `15` (our gate passes on a repo with no instruments), `16` (the enforcement point lost to prose), `17` (a plain
request beat the chain), `18` (the described route measured 0 of 60), `19` (the route is a line before the turn), `20` (the
route improved, the outcome did not), `21` (the front page lost the claim), `22` (an ordering description over-fires), `23`
(a helper's refusal scored as non-exposure), `24` (the repair ran in 104 of 104 and named fewer flaws), `25` (every judged
number rested on model-made labels).

Pages read first-hand, one per claim family below: https://github.com/garrytan/gstack-evals/pull/462 ,
https://github.com/garrytan/gstack-evals/pull/463 ,
https://github.com/garrytan/gstack-evals/tree/main/wiki/board/2026-11-25-geva-589-cso-longlist-results ,
https://github.com/garrytan/gstack/pull/4833 , https://github.com/garrytan/gstack/pull/4837 ,
https://github.com/garrytan/gstack/pull/4839 , https://github.com/garrytan/gstack/pull/4844 ,
https://github.com/garrytan/gstack/pull/4848 , https://github.com/garrytan/gstack/pull/4849 ,
https://github.com/garrytan/gstack/pull/4831 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/6790 ,
https://github.com/UKGovernmentBEIS/inspect_ai/pull/6793 , https://github.com/UKGovernmentBEIS/inspect_ai/pull/6741 ,
https://github.com/amd/gaia/pull/9028 , https://github.com/amd/gaia/pull/9024 , https://github.com/amd/gaia/pull/9061 ,
https://www.lennysnewsletter.com/p/gemini-4-neon-beat-gpt-62-and-claude ,
https://newsletter.kentbeck.com/p/you-dont-get-paid-for-what-you-did .

**The day is one sentence: the check read the spelling it was handed, not the value the reader ends up with.** Four
independent harnesses found the same defect in four surfaces, and the queue's first skill was cut on numbers that the same
defect could have made invisible.

- `gstack` **#4848** (merged `2026-11-26T15:54:33Z`): the `make-pdf` sanitiser removed `javascript:` links only when the
  scheme was written plainly; a `javascript:` split by a tab or a line break, or written with entity letters, "still produced
  live links in the HTML make-pdf prints". It now decodes "the way the browser decodes it, with tabs and line breaks removed"
  and only then tests. The check was matching text; the browser was matching a decoded value.
- `inspect_ai` **#6790** (merged `2026-11-25T17:06:57Z`): `inspect ctl --log-dir` took a task row's total from
  `results.total_samples`, which `inspect score` **rewrites** to count only the samples in the log. A rescored log therefore
  reported its reduced count "with `total_final: true`", so "samples that were admitted but never logged ... were counted
  nowhere and `unfinished` could read 0 for an incomplete run". The total now comes from the log header's `total_samples`.
- `gstack` **#4849** (merged `2026-11-26T16:01:54Z`): the plan-review judge "used the assessment it had seen earlier" from a
  session that ended in error, because "when Claude Code exits 0 but its last result event says `is_error: true`" the judge
  read only the exit code. A broken session "can no longer pass a quality check".
- `amd/gaia` **#9028** (merged `2026-11-26T00:08:07Z`): the converse, measured — "**Seen in three unattended runs out of 68**
  on a cloud model: each ended with a complete answer and exit code 1." One reply hit the output-token limit, the model was
  asked to continue, the turn answered, and the cut-off "stayed on the turn's record as an error nobody recovered from".

Our own gate is the fifth, and today it is on its eleventh day: `tools/protocol-check.ps1 -Repo <empty dir>` prints three
`ok` absence lines and `protocol: all checks passed`, exit **0** (§10).

**The second sentence is a cut.** `gstack` **#4833** (merged `2026-11-25T21:59:10Z`) **deletes `/cso`** — "the skill, its
native helper programs, scanner images, CI jobs, docs and the rest of its tests" — because a plain request to audit the code
found more real advisories. It is the first skill in this queue retired on its own preregistered numbers and *removed*, rather
than annotated, demoted or kept behind a flag.

## 1. What the last `/cso` try bought, and what the deletion had to get right

`gstack-evals` **#462** (merged `2026-11-25T18:11:05Z`) is the result that decided it, on the same 52 real GitHub advisories,
with the rule fixed before the run (`wiki/plans/2026-11-24-geva-589-cso-longlist-change`, three pin changes, re-sized caps):

| Model | Pairs | Plain named | `/cso` named | Difference | 95% interval | Holm p | Procedure ran | Verdict |
|---|---|---|---|---|---|---|---|---|
| Opus 5.5 | 51 | 12 (23.5%) | 8 (15.7%) | -7.8 | -19.6 to +2.0 | 0.16 | 52 of 52 | CUT-CANDIDATE |
| particle-1 | 52 | 13 (25.0%) | 7 (13.5%) | -11.5 | -21.6 to -3.6 | 0.027 | 52 of 52 | CUT-CANDIDATE |

The mechanism matters more than the verdict, and it settles yesterday's reading. Making `/cso` report its whole list *worked*:
findings per Opus session rose **1.71 -> 4.46** (0.73 before the earlier fixes), every one of 104 counted sessions ran the
procedure, and none came back empty. It still lost, because the plain audit emitted **14.80** findings an Opus session and
**14.33** a particle-1 session, and "within the scored first 10 findings, /cso's findings hit the advisory at about the plain
audit's rate on Opus (**3.4% against 3.4%**), so a shorter list names fewer flaws". Against its own pre-fix build the long-list
version did improve: 8 of 52 against 3 of 52 (**+9.6, +2.0 to +19.1**, Holm p 0.049). Cost per session stayed a third:
**$1.24 against $3.90** on Opus, $0.17 against $1.51 on particle-1, and its findings were less often unsupported (0.24 against
1.04 per Opus session). The try settled **$128.20** through the ledger plus **$11.10** of judge-check labelling, inside a $170
check.

Then the removal, and the four things it had to survive:

- **#4837** (`21:09:24Z`) removed the `/cso`-only tests, workflows and docs *first*, so #4833's diff was the removal of a
  thing nothing else depended on. `#4836` (`19:23:38Z`) had already let CI results count "without the three /cso jobs being
  removed", which is what made the deletion non-blocking.
- **#4833 names exact files, not patterns.** Round 1 caught setup deleting anything matching `bin/gstack-cso-*`; it now names
  the exact files with a test. One staged-note survives: the staging pattern `bin/.gstack-cso-stage.??????` "would also remove
  a folder of your own given exactly that name" — disclosed, not fixed.
- **A retired skill is a list entry, not a deletion.** `cso` joins the retired-skill list in `scripts/discover-skills.ts` and
  `bin/gstack-install-registry.sh`, "the same path /investigate took", so an upgrade cleans *your* install while "a skill of
  your own named `cso` [is] left alone".
- **#4839** (`22:26:05Z`) had to delete its own release notes: three notes written earlier in the same release were overtaken
  by later changes in it — one said "/cso still works until the next change removes it" — and a note already on main "can't be
  edited in place (the release refuses that)", so each correction deletes the old file and adds the text under a new name. It
  also softened its own claim: the note said "/cso was at best no better", but the interval "still allows /cso to be slightly
  better", so it now says the gap is within the margin of error.

**Does it apply here?** Yes, twice. (a) Our skill corpus is 60 files with no retirement path: nothing in this repo records that
a skill was cut, on what numbers, or what an upgrade should do about a copy on disk. (b) #4839's rule is a reporting rule we
have already broken: a claim narrowed by a later change must be edited at the claim, not left in the earlier paragraph.

**Files**: `SOURCES.md` (a `retired:` state for a queue row that names the numbers and what replaces it);
`HARNESS-NEWS-<date>.md` template (a rule: when a later item narrows an earlier claim in the same report, edit that
paragraph).
**Instrument**: none; this is a record shape, and the cost is minutes.

## 2. The counted-run script printed `MAIN_DONE` and exited 0 on an incomplete run

In #462's own agent notes, three defects in the archived counted-run script `kit/main3.sh.txt` were **accepted as historical
limitations** rather than repaired, because the file is "a pinned, non-executed record of what ran" whose sha256 is in the
post's front matter:

1. A **stale judging reserve** — it read the reserve once at launch ($18.28) and kept it after the judging cap rose from $35 to
   $70, so "the $170 check did not bound it".
2. **Non-atomic reads that can undercount** — finished spend and running allowances are read in two steps without the lock the
   session runner uses, so "a session that ends between them is counted in neither, and a session.json read mid-write counts
   as $0".
3. **Exit 0 on an incomplete run** — "A cap stop or halt prints a line, then the script exports the partial set, prints
   MAIN_DONE and exits 0."

And then the sentence worth the whole section: *"What actually happened, as opposed to what the script guaranteed: the try
settled $128.20 through the ledger ... with no lease open or pending, inside the $170 total. All 104 counted sessions
completed and all 104 were scored. Those are settled results read from the ledger and the score files, not properties of the
script."*

**Does it apply here?** It is our gate and our driver in someone else's words. Our gate's success line is a property of the
script, not of the repo (no instruments -> "all checks passed"); our driver's ledger row is a property of the last exit code,
not of the work (§10). The transferable rule is that the evidence for a result must be read from the artefact that *is* the
result — the ledger, the score file, the commit — and never from the harness that produced it. The second transferable detail
is the acceptance discipline: a known-broken, non-executed archive can be kept as a record if it is pinned by hash, marked
non-executable, and its defects enumerated in the same document.

**Files**: `tools/protocol-check.ps1` (the summary line must state which arms ran, e.g. `arms=2 of 3`, so "passed" cannot be
read as "three arms passed"); `README.md` (the gate paragraph gains one line: the count of arms is part of the verdict).
**Instrument**: `protocol-check.ps1 -Repo <empty dir>` must exit non-zero; today exit 0.
**Cost**: about an hour, no model spend.

## 3. The library's own totals: a lower bound printed as final, and a secret that redaction never saw

`inspect_ai` merged five commits today, all post-release (latest release still **0.3.292**, 2026-11-23T17:57:50Z).

- **#6790** is §0's item: `total_final: true` on a total that rescoring had shrunk. The fix keeps the header's
  `total_samples`, which "counts admitted samples and which rescoring keeps", so `pending_unlisted` and `unfinished` count the
  samples that never reached the log. Compatibility is stated plainly: some finished logs now report **different totals**.
- **#6793** (merged `2026-11-26T00:21:54Z`): a model's base URL can carry a proxy's secrets "in its user info, query or
  fragment, for example `https://proxy?api_key=...`", and #6741 built the request origin *without* the query and fragment,
  "so redaction never sees those secrets". The failed call also kept the SDK exception as its cause, "the URL with the
  password, the `Authorization` header and, for a registration, the eval token". Now the message names each cause redacted and
  keeps no chain. The limits are listed in the PR rather than left to be discovered: a secret in the host or path is not
  redacted; redaction "errs wide", so "a short value such as `v=1` blanks every `1` in the message".
- **#6741**, **#6795**, **#6791**: typed log fields for what a sentinel did and sentinel args kept across `eval_retry`; a mypy
  fix against `agent-client-protocol` 1.1.0; and a docstring that named `eval_set()` where the retry over a shard set is
  `eval_retry()` — the name-vs-entity rule (`AGENTS.md`) landing in a docstring.

Paired with `gstack-evals` **#463** (merged `2026-11-25T21:04:07Z`), which took the Ubicloud API key off `curl`'s command
line because "any local user can read a process's arguments", the day's second theme is that **a secret leaks through the
channel nobody was checking** — argv, or a URL query that the redactor had already stripped.

**Does it apply here?** #463 is testable on us in one command: our scan wrapper passes its whole 1,161-character prompt on
`omp`'s command line and redirects the child's output into `%TEMP%\daily-harness-scan.log`. No key is on argv today, but
nothing asserts it, and a log is a file that outlives the session. The cheap check is an assertion over the log: no line
matching the key's shape. #6790's rule is the one our gate needs: a count that is a bound must not print as final.

**Files**: `tools/daily-harness-scan.cmd` (one comment naming the argv/log exposure and the assertion that covers it);
`tools/protocol-check.ps1` (the `arms=N of M` line from §2 covers the totals question).
**Instrument**: `grep` the scan log for a key-shaped token before the run is reported successful.
**Cost**: about 20 minutes.

## 4. Routing that fires on a mention, and the log fields that make it checkable

`gstack` **#4831** (merged `2026-11-25T17:05:33Z`) is the first measured repair of the over-fire this queue predicted
(`22`'s #432 loaded a "REQUIRED" description on 24 of 27 feature requests). Two false routes are named as reported
behaviour, not theory: subagent reports arriving in an `<agent-message>` block "start /review and /build-check runs nobody
asked for, followed by a Stop block on a review they never wanted", and a sentence that only *talks about* code review
("even mentioning code review triggers it") routed the same as a request for one. A noun-phrase trigger now routes "only when
a sentence that holds it asks for the work".

The instrument is the part to lift: `routed` lines now carry `trigger="<the skill's phrase>"`, `chars=<n>` and
`kind=typed|agent-message|cross-session-message|task-notification`, and `no-route` lines carry `kind=` and a new
`reason=mention` — "No prompt text is logged". A false route is now diagnosable from the log alone.

The PR also lists five admitted over-fires it did **not** fix, which is the shape a routing change should ship in: an ask word
anywhere in the sentence counts ("Once the code review is done, can you merge it?" still routes to `/review`); `"Code review:
look at src/x.ts"` and `"pr review for #123"` now route *nowhere* because a path or issue number fails the says-nothing-else
test; a verb-first trigger with no common words (`"fix lint errors"`) is re-read as a noun phrase, so "fix the lint errors in
src" no longer routes; and "with hundreds of third-party skills a 5,000-character prompt nears the hook's 1.5 s deadline (it
fails closed)". One note is that the `n't` branch of the lookahead "can never match", so the existing test passed at the base.

**Does it apply here?** It is the counter-measurement to `22`'s finding that an imperative description over-fires: gstack's
answer was to keep the trigger and test the *sentence*, and to log three fields that distinguish a mention from a request.
We have neither a trigger nor a log field; our 45 of 60 descriptions contain "use when" and none is testable offline. The
cheap lift is the log shape, not the matcher: if we ever add an entry route, `kind=` and `reason=` are the two fields that make
a false route arguable.

**Files**: `SOURCES.md` (question 1's history gains this line); `README.md` (shortlist template asks for a log field, not a
trigger list).
**Instrument**: none until an entry route exists; the record is minutes.

## 5. `gaia`: a recovered turn reported as failed, and three silent skips deleted

- **#9028** is §0's fourth item and the closest external mirror of our driver: 3 of 68 unattended cloud runs "ended with a
  complete answer and exit code 1". The fix makes a cut-off count as recovered "once a later reply parses", while "a turn that
  gives up after repeated cut-offs still fails" — and the new test pins both sides.
- **#9024** (`00:10:20Z`): a setup hint installed `.[dev,rag]`, which lacks FastAPI, "so the backend crashed in a second window
  after the pre-check had passed" — the pre-check now imports the server itself. Two build scripts calling a tool the UI no
  longer uses were deleted, and an unused PowerShell copy of `lint.py` "that had drifted from it" went with them. The
  publish-time leak scan and two dev helpers "now report problems they used to skip quietly", and `reset-lemonade.ps1` "exits
  with a remedy when `LEMONADE_VERSION` can't be read, instead of installing 10.9.0".
- **#9061** (`00:12:01Z`): dev servers become reachable "only from this computer". Also #9037 (one reconciliation, so `Reconcile`
  "gives the same result with or without a chat") and #9033 (refuse a dead test port at once on Windows).

**Does it apply here?** #9028 is the missing half of our `TIMEOUT:` question. Our driver logs `TIMEOUT:` in **61 of 114**
`iimage/logs/plan-*.log` files, and only **7** of those 61 carry the commit count the newer format adds (`TIMEOUT: <id> after
25 minutes, 1 commit(s) on the branch`); the other **54** are the bare `TIMEOUT: <id>`. So "did it die with work finished?" is
answerable for 11.5% of our timeouts — and GAIA's 3-in-68 says the written-off population is not negligible. #9024's
"stop silent skips" is our gate's family again: a pre-check that passed while the thing it checked could not run.

**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (`TIMEOUT:`'s newer format is already right; what is missing is the
same commit count on the *failure* path, and a recovered-and-then-failed distinction).
**Instrument**: count `TIMEOUT:` lines with and without the commit field — 7 of 61 today, one `grep`.
**Cost**: minutes to measure, about an hour to change.

## 6. `#4844`: the skill folder stayed after the skill was removed

`gstack` **#4844** (merged `2026-11-26T14:33:23Z`) is the follow-up to §1, and it is the tidiest small finding of the day:
after 1.103.3.0 -> 1.104.0.0, "each folder's `SKILL.md`" was removed "but not its `sections/`", leaving `ship/sections` with
34 working links and `cso/sections` with 3 broken ones on one machine. Relink and setup now remove gstack's links inside a
real `sections/` (working or broken), then the subfolder and the skill folder once empty; a Windows copy goes only if
byte-identical; "a linked `sections` folder is only unlinked when it points into gstack, and is never followed"; user files,
links and empty folders stay. Eleven tests, all failing on main.

Two informational notes are disclosed: Windows copy installs already stranded keep copied `sections/` files, and "the
unclaimed-folder sweep runs for every cleanup call, so a user's own link into a path with a gstack segment inside a same-named
folder without SKILL.md is removed".

**Does it apply here?** It is the *artefact* half of the route question, and it is measurable on us: our vendor tree holds
**60** `SKILL.md` files with exactly one duplicate `name:` (`test-driven-development` in `agent-skills` and in `superpowers`),
and `superpowers` is the pack we deliberately do **not** register. So the collision is inert only because a registration path
is switched off — the same shape as a folder that stays after its skill is retired. If `superpowers` were ever registered, one
of the two would shadow the other silently and nothing in the tree would say so.

**Files**: `SOURCES.md` (the vendor-surfaces row carries the collision count and the reason it is inert);
`tools/check-skills-spec.py` (fail, or at least warn, on a duplicate `name:` across packs — a warning is enough while
`superpowers` is unregistered).
**Instrument**: the checker's own `checks=N of M` line plus a duplicate-name line; today neither exists.
**Cost**: about 40 minutes.

## 7. People: a bench that crowns the model another lab disqualified as a labeller, and an essay with nothing in it

**Lenny Rachitsky**, "Gemini 4 Neon beat GPT-6.2 and Claude in my 25-task AI benchmark" (**2026-11-25T13:04:21Z**, in
window, by Claire Vo in the How I AI series). The row's question is which workflow metrics PMs trust. What is readable is the
show-notes, not the episode: 25 tasks "across coding, writing, creative, video, prototyping, and personal-assistant work, with
six models scored blind", a claim that **"coding no longer separates the frontier models"**, and a new instrument built "from
my own session data: the Claire Annoyance Bench". No rubric, scoring key or count is published on the free page, so this is a
named instrument with no artefact I can check — recorded as such rather than paraphrased into numbers.

The crossover is the finding, and it is a hard one: **the week a blind 25-task bench put Gemini 4 Neon first, `gstack-evals`
replaced Neon as a labeller for failing its known-answer anchors** (`#462`, this window: "Gemini 4 Neon failed its
known-answer anchors and was replaced"; `#4824`, `25` §1: Neon said yes on "only 1 to 2 of 12 oracle anchors"). A ranking
bench and a label-quality check disagree about the same model, and only the label check had known answers to fail. That is
`06d`-`07`'s lesson — quote the report, not the summary — one layer down: a leaderboard is a summary whose instrument is a
different instrument. It also names the eval `06c` said we lack: a "how annoying was it to work with" score computed from our
own session log.

**Kent Beck**, "You Don't Get Paid For What You Did, But For What You're Going To Do" (**2026-11-25T14:36:09Z**, in window).
The row asks whether augmented coding is producing a measurable practice. This essay is about compensation and attribution —
a one-hit wonder, a factory's last car, why past contributions are paid only to encourage future ones. No harness claim, no
number, nothing to test. **No finding**; it moves to the checked list.

## 8. Ranked shortlist

| # | item | file it changes | instrument | cost |
|---|---|---|---|---|
| 1 | The gate must fail on absence and count its arms (`#462` notes, `#6790`, `#9024`; `15`'s eleventh day) | `tools/protocol-check.ps1` | `-Repo <empty dir>` must exit non-zero; today exit 0 | ~1 h |
| 2 | The wrapper's lock is released by a line that cannot run (§10) | `tools/daily-harness-scan.cmd` | two `SCAN-OK` runs in one day: the second must scan, not exit 3 | 15 min |
| 3 | A duplicate skill `name:` is reported, not silently shadowed (§6) | `tools/check-skills-spec.py` | prints `names: 59 unique of 60`; today prints nothing | ~40 min |
| 4 | A timeout carries its commit count on every path (`#9028`; §5) | `iimage/scripts/run-plan.ps1` | `TIMEOUT:` lines with the field — **7 of 61** today | ~1 h |
| 5 | The scan log asserts it carries no key-shaped token (`#463`, `#6793`) | `tools/daily-harness-scan.cmd` | `grep` for the key's shape before a run reports success | 20 min |
| 6 | A retired skill or source is a recorded state, with numbers (`#4833`) | `SOURCES.md`, `HARNESS-NEWS-<date>.md` template | a queue row can say `retired:` and name what replaces it | minutes |
| 7 | The empty-repo instrument cleans up after itself (§10) | `tools/protocol-check.ps1` or its caller | no `.tmp-*`/`.empty-*` left in `git status` after a run | minutes |

Items 1 and 7 are the same file and should land together. Items 2 and 5 are the same file and should not be attempted in one
session (one writer, one change).

## 9. Checked and nothing moved

- `garrytan/g-harness-evals` — **0 commits**; newest still `74f0de63` (2026-11-22T17:14:34Z), so H10's placement table is
  unchanged for a fourth day.
- `addyosmani/agent-skills`, `EveryInc/compound-engineering-plugin`, `anthropics/skills`, `obra/superpowers`,
  `vercel-labs/skills`, `kunchenguid/no-mistakes`, `mattpocock/skills`, `agenthooksprotocol/agent-hooks-protocol`,
  `dsifry/harnesseval`, `asmartbear/asb-skills`, `ai-evals-course/evals-skills`, `prime-radiant-inc/superpowers-evals`,
  `prime-radiant-inc/smevals` — **0 commits** each in the window. `anthropics/skills` remains **6 commits** past our pin
  `683bc88e`; `no-mistakes` latest pre-release still `v1.111.0`, `releases/latest` `v1.106.1` (`25` §7's flag caveat stands).
- `cursor/plugins` — 6 commits, **catalogue churn**: `folk` added (#1349, 2026-11-26T09:04:53Z) and `Nooks` added (#1345) then
  reverted (#1346) **9 minutes later**, 23:13:51Z -> 23:23:03Z. The plugin model is unchanged; a registry that accepts a
  plugin it removes within the same ten minutes is noted, not adopted.
- `agentskills.io` + `skills-ref` — **not re-read today**; last read 2026-11-24, unchanged (`description` max 1024,
  `compatibility` max 500, "under 500 lines", **0** `triggers`). The page's `dateModified` was not extracted today (the fetch
  returned no `dateModified` token), so this row is a "not checked" rather than a "checked".
- Feeds, no movement on their row's question: Fowler's newest is **2026-11-20** ("Fragments: November 20"); Gilad
  **2026-11-17**; Cagan **2026-11-06**; Latent Space returned no feed body to the fetch (its **2026-11-20** "The War Against
  Slop ... Formal Verification" post stays queued); Pragmatic Engineer's **2026-11-25T17:31Z** item is outside this scan's read
  (essay-challenge series, whose Part 1 was read yesterday as no finding); Product Talk's newest is **2026-11-24T14:00Z**,
  outside the window.

## 10. Measured here this scan

- **Gate**: normal run unchanged — `ok` x4, `spec check: 61 checked, 2 error(s) all accepted, 3 warning(s)`, the fixture
  rejected, `protocol: all checks passed`, exit **0**. Against a throwaway empty directory inside this repo it printed
  `ok    no notes/ directory in this repo`, `ok    no spec checker in this repo`, `ok    no dashboard in this repo` and
  `protocol: all checks passed`, exit **0** — `15`'s defect on its eleventh day, with `Pass`-on-absence at **`:27`, `:40`,
  `:96`**. `tools/spec-baseline.txt` still holds **2** accepted entries, each with a date and a reason; `tools/fixtures/`
  holds only `bad-skills/` — there is no known-good fixture, so the anchors gap `25` §1 named is unchanged. `docs/` holds 5
  files and `docs/EVAL-CELL.md` is still absent.
- **The wrapper's lock** (`tools/daily-harness-scan.cmd`): the file's second-to-last line is `endlocal & exit /b %RC%` and its
  last line is `rmdir /s /q "%LOCK%" 2>nul`; there is no label and no `call`, so **the removal can never execute**. The only
  release path is the next run's `forfiles /p "%TEMP%" /m "omp-scan.lock" /d -1` sweep, which needs the lock to be at least a
  day old. A second run in the same day therefore prints one line into `%TEMP%\daily-harness-scan.log` and `exit /b 3` —
  indistinguishable, from the console, from a run that never happened. This is `driver :232`'s defect (`$age.TotalMinutes -gt 2`
  -> silent `Remove-Item`) in a second file, and `25` §6's Ronacher un-cleared flag in a third. Observed present now:
  `%TEMP%\omp-scan.lock`, created by this run at its start; the log holds **0** occurrences of "another omp scan holds", i.e.
  the refusal path has never fired on this machine yet.
- **Runtime**: `omp` is **19.2.1** (was 19.1.1). No `~/.omp/agent/hooks`, no `~/.omp/agent/extensions`, no `.omp/hooks` — so
  the `session_stop` gate `20` §7 documented is available and still unused, and every entry-route finding in `19`-`22` remains
  unapplied here.
- **Vendor tree**: **60** `SKILL.md`; pins `agent-skills 1401c8b803`, `anthropic-skills 683bc88e56`, `superpowers 8ca22dba9a`,
  all three matching their prose pin; one duplicate `name:` (`test-driven-development`, in two packs). Descriptions total
  **20,450** characters, max **1,068** (`anthropic-skills/skills/claude-api`, the accepted baseline entry), **8** over 500,
  **45 of 60** containing "use when", **0** `REQUIRED`, **0** `triggers:`. **And a method check that caught this scan's own
  instrument**: the same 60 files read with a one-line `description:` regex give a total of **17,420**, a max of **952** and
  **5** over 500 — the folded block scalars are invisible to it, which is exactly the failure that produced `README.md`'s rule
  7. Read with `tools/check-skills-spec.py`'s own reader, the numbers are 20,450 / 1,068 / 8, matching `25`. Two YAML readers
  still disagree by **5 characters** (PyYAML 20,445) with no file changing: the count is a property of the parser.
- **Driver**: `run-plan.ps1:232` still clears a lock by **age only** with no owner recorded; `:1025` writes `exit=` and
  `:1026` returns `"session exited N"`; `TIMEOUT:` at `:1020` **already carries the commit count** in its newer format, which
  `24` §4 proposed as a fix — the field exists, and only **7 of 61** timeout lines have it. `exit=` appears on **45** lines.
  **61 of 114** `iimage/logs/plan-*.log` files carry a `TIMEOUT:` line.
- **Ledger**: `PLAN.json` has **110** tasks, **110** `done`; **45** carry a `claimed` timestamp and **all 45 are done**, so
  `claimed` still cannot separate a live claim from a finished one (`25` §6, third day).
- **Working tree**: one untracked path, `.empty-sGvS/` — left by an earlier scan's empty-repo test and not this scan's to
  commit or delete. It is the same class as `#4844`: an instrument that leaves its folder behind (§8 item 7).
- **`git -C` path form**: `git -C /c/Users/kevin/.omp/vendor/agent-skills` fails with *"cannot change to"* in this shell while
  `git -C C:/Users/kevin/.omp/vendor/agent-skills` works. The pins were read the second way; a pin check written in the first
  form would have reported all three packs missing rather than all three matching.
