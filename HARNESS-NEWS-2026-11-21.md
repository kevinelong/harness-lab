# HARNESS-NEWS-2026-11-21 - the lab withdrew the claim from its own front page, and priced the discipline that made the withdrawal publishable

**Scanned 2026-11-21**, window = `2026-11-20T16:15Z` -> `2026-11-21T16:15Z` (since `20`'s report was written).
Reading only: no clones, installs, builds, no third-party code run, no inference, no benchmark.
Local commands run today: `gh api` / `gh pr view`, `curl` over five feeds plus the CodeScene post and the Latent Space
article, `omp --version`, `git hash-object`, `find`/`grep`/`awk` over `C:/Users/kevin/.omp/{agent,vendor}` and this repo's
`tools/`, `powershell -File tools/protocol-check.ps1` (this repo's own gate), and `C:/Users/kevin/iimage`
(`scripts/run-plan.ps1`, `logs/`, `docs/PLAN.json` - read only). Nothing written outside this repository.

Previous: `06`-`06d` (seed, our pin, Torres, harnesseval), `07` (README-vs-report correction), `08` (our gate could not
fail), `09` (a 45-run audit of one skill), `10` (the gstack eval lab retracts its own two cuts), `11` (a published eval
found its own images leaking the answer), `12` (three of four eval stages stopped for supply), `13` (a decision router
cost 29.7% more), `14` (two harnesses found the gate defect from opposite signs), `15` (our gate passes on a repository
with no instruments), `16` (the enforcement point lost to prose), `17` (a plain request beat the engineered chain by
37.9 points), `18` (the described skill-entry route measured 0 of 60), `19` (the route that fires is a line before the
turn), `20` (the route got better and the outcome did not move).

**Yesterday's flat outcome column reached the product page today.** `gstack` **#4598** (merged `2026-11-21T08:47:06Z`)
deletes the promise from the README: *"gstack doesn't make a coding agent fix more everyday bugs"*, because the lab's own
test on 100 GitHub bugs and features found **58 fixed with gstack against 61 of 99 without** and the skill-pack
head-to-head read **-4.0 points, 95% interval -11.0 to +2.2** with security fixes tied at 29 of 60. Five marketing lines
were rewritten to say what `/review` and `/ship` check and record instead of what they save you.

**The same repo then made that discipline cost money up front rather than after the fact.** `gstack` **#4591** (merged
`2026-11-21T07:37:21Z`) turns `/eval-plan` into a checker that refuses a plan whose pilot would not have caught its own
failure: every arm gets an uncounted pilot at **most a tenth of its budget**, the judge is checked **per arm**, the plan
carries a **cost line**, anything above **500 dollars** takes **one** planned look at half the units, and a "smaller
change" arm must be scored with tests. The evidence is the lab's own audit: **23.7% of 28,836 dollars** spent on its last
30 evals settled nothing, and the single biggest loss (**2,033 dollars**) was a judge that failed its check **after the
whole grid ran**.

**And a judge that could not agree with two humans published no number at all** (`gstack-evals` **#406**, merged
`2026-11-21T10:56:50Z`): kappa **0.36** against a preregistered 0.6, so the judgement is `FIX-METHOD` on the instrument
and the post ends at its pilot - with three transferable reasons why, one of which is that **41 of its findings had no
readable text for the judge to read**.

**The day's second thread is checkers that cannot see what they check.** `gstack-evals` **#408** found that **30 of 618**
test files skipped every test on the runner and every `/ship` receipt that reused that run counted them as **passing** -
*"gstack already reads this list (`skipped_files`); our writer never wrote it."* Its sibling **#404** deleted a
hand-written shell lexer for a real bash parser because *"every review of the hand lexer found more shell forms it read
wrong, and the last full review found nine"*. And `gstack` **#4585** shipped, as one of nine team-learned habits,
*"check that a check can see what you changed and counts what its name says"*.

**Measured here, the day corrected one of our own repeated sentences.** Every scan since `09` has said *"all three HEADs
still match the prose pins"*. The vendor trees carry **no `.git`** - they are file copies - so no HEAD exists to check.
What can be checked is content identity, and it is now checked: four sampled files across the three packs are
**byte-identical** to their pinned commits (`agent-skills@1401c8b8` x2, `anthropics/skills@683bc88e`,
`obra/superpowers@8ca22dba`). See §7.

## 1. `gstack` #4598: the front page lost the claim the eval could not support

Merged `2026-11-21T08:47:06Z` (GST-3261), docs only, four human-facing Markdown files plus a changelog fragment.

- **The new paragraph**: *"The README now says plainly that gstack doesn't make a coding agent fix more everyday bugs, and
  describes `/review` and `/ship` by what they check and record."* The test it cites: *"our own test on 100 GitHub bugs
  and features found no gain (Claude Opus 5.5 fixed 58 with gstack, 61 of 99 without)"*.
- **The numbers it puts behind that**, from the skill-pack head-to-head (`#352`, corrected by `#387`): *"no difference in
  the fix rate with gstack on Claude Opus 5.5: -4.0 points, 95% interval -11.0 to +2.2, and security fixes tied at 29 of
  60."*
- **What changed in the product text**: five lines that promised fewer bugs ("Catch what CI misses", "AI-written changes
  you can trust", "/review finds the bugs...", "Nothing falls through the cracks") now say what the tool does;
  `docs/skills.md`'s `/review` row moved with it; `docs/why-gstack.md` and `docs/ON_THE_LOC_CONTROVERSY.md` keep Garry's
  numbers *"credited to AI coding agents plus his workflow"*, and **the Karpathy section now says gstack has a step for
  each failure mode, "not that it enforces them"**.
- **What the reviewers caught**: three places wrote **"61 of 99"** without the README's "(one task didn't score)" - the
  interval's denominator was nearly flattened into a different claim; all three ship as named notes.

**Does it apply here?** Yes, as a standard rather than a fact. Our own `README.md` and every report we ship carry claims
of the form "the gate enforces X" - `tools/protocol-check.ps1` prints `protocol: all checks passed` while three of its
arms pass on **absence** (`:27`, `:40`, `:96`), which is the same shape as "trust us" in a page that is supposed to be
the measurement. The transferable rule from #4598 is narrower and cheaper than it looks: **when an eval reads flat, the
claim goes, not the tool**.
**Files**: `README.md` (this repo - the "What it produces" list should say what the gate does *not* cover), and this
scan's §11 item 2.
**Instrument**: the gate itself, plus a fixture that a repo with no instruments must fail. **Cost**: the fixture is the
afternoon `20` §11 item 4 already owed.

## 2. `gstack` #4591: the eval plan now pays for its own failure modes before any session runs

Merged `2026-11-21T07:37:21Z` (GST-3218). `/eval-plan` and `gstack-eval-plan` only; plans frozen before `2026-11-21`
keep the old rules.

| rule now enforced | where it is held |
|---|---|
| name the decision each outcome changes | `## Decisions` (already checked) |
| an **uncounted pilot per arm**, at most **10%** of its budget, showing the part ran, the judge passes **on that arm's outputs**, and the units can be supplied | `## Pilot`: `share:`, `counted: no`, `ran:`, `judge:`, `supply:` |
| the pilot draws **every unit type**, in a seeded order that does not depend on concurrency | `## Pilot`: `units:`, `seed:` |
| judge checked **per arm**, at a stated reasoning effort; `judge --check` prints `JUDGE_ARM:` per arm and fails any arm below its bar | `## Scoring`: `per-arm: yes`, `effort:` |
| a **cost line** | `## Cost`: `paid:`, `meter:`, `ledger:` |
| one look at **half** the units above **500 dollars** paid, O'Brien-Fleming bounds plus a futility bound | `## Interim look`: `at: 50%`, `looks: 1` |
| a "smaller change" arm must carry a **regression-test bar** | beside the arm |
| no answers readable on the task machine - now a **hard check** for plans frozen on or after `2026-11-21` | `answers:` under held-out exposure |
| a small question gets a three-line **quick look capped at 100 dollars**, and `results --check` refuses it with `EVAL_QUICK_LOOK_NO_NUMBER` | `prereg --init --quick` |

- **The audit behind it, quoted with its numbers**: *"23.7% of the 28,836 dollars spent on our last 30 evals settled
  nothing, mostly through arms and judges that broke after the full run"*; the largest single loss **2,033 dollars** was
  a judge that failed its check after the whole grid had run; a pilot that drew **one unit type** planned a 77% yield and
  got **9%**; the "smaller change" instruction cut code to **0.44x** and wrote fewer tests (**28 of 100 sessions against
  79**, the #387 correction); and a reader that inherited its parent's highest effort cost *"about four times the
  default"*.
- **It publishes its own follow-up date**: cost per decision is **1,922 dollars today** and *"gets recounted over plans
  written under these checks on Monday 2026-12-07"*.
- **What it does not do**: the summary says *"Nothing to do as a reader"*, and the PR is honest that the new rules are
  refusals in a checker, not proofs - a plan can still be wrong in ways no template row sees.

**Does it apply here?** Directly, and it is the template our `docs/EVAL-CELL.md` has lacked for nine scans. The three
fields we have never written are on that list: a **pilot share**, a **per-arm judge check**, and a **cost line**. Our
driver has none of the three: no pilot, no judge, and `docs/PLAN.json` has **no cost field at all** (measured today, §10).
**Files**: `docs/EVAL-CELL.md` (new), `tools/protocol-check.ps1` (a plan with no cost line and no pilot should fail an
arm the way `no-instruments/` should).
**Instrument**: `tools/protocol-check.ps1` plus its fixtures - and the honest note that a checker for *our* plans has no
counterpart to `judge --check` because we have no judge.
**Cost**: one writing pass plus three fixtures, no model spend.

## 3. `gstack-evals` #406: a judge at kappa 0.36 published no number, and said why in three lessons

Merged `2026-11-21T10:56:50Z`. The judged sample of `/ship`'s extra review voices *"ends at its pilot with no number"*.

- **The instrument failed its preregistered bar**: the judge (Gemini 4 Carbon) agreed with the gold labels at **kappa
  0.36**, under the preregistered **0.6**, so the plan's first decision row fires: **`FIX-METHOD` on the instrument**.
  The main run *"never started"*; the pilot ledger lease is settled.
- **Three lessons it says anyone measuring AI code review should take**:
  1. *"Fix commits and our own packets often left the judge nothing to read"* - **41 findings with no readable text**:
     **23** where the fix commit described the fix but the packet carried only a bare reference line, **18** with no
     describing text anywhere.
  2. *"Two frontier labellers disagree on what a blocker is"* - the **18 blocker-line splits**: **9 of 15** in eval or
     test code, **6** in product code or docs.
  3. The judge *"returned empty answers at a 16,000-token output cap"*.
- **The ceiling on the answers it did have**: **0.58** - printed as a ceiling, not a result.
- **The custodian detail worth copying**: a **keyless check found no run of 12 words from any private packet** in the
  change, and private items appear only as counts. Its gold table (`gold-check-public.tsv`) and the three scripts ship
  byte-identical as text attachments, and a pre-landing adversarial reader *"recomputed every published number from the
  attached data"* and found they reconcile.

**Does it apply here?** Yes, twice. First as the answer to "what does a lab publish when its judge fails" - the pattern
is now three-for-three in this queue (`#383` kappa 0.444 then 0.419, `#347` supply, here 0.36): **the failure is
published with the repair's date and no number**. Second, the "no readable text" count is a defect class in **our** briefs:
a brief that names a task id and a path but no symptom gives the next reader - model or human - nothing to judge. The
driver's 114 logs carry an id and a title, and 54 of 61 timeouts carry no commit count (`20` §10).
**Files**: `docs/EVAL-CELL.md` (an "instrument failed" column), `C:/Users/kevin/iimage/scripts/run-plan.ps1` (the brief
template's failure line).
**Instrument**: none needed to start; the countable first step is a census of how many of our 114 briefs name a symptom
rather than a path.
**Cost**: one script over `iimage/logs/brief-*.md`, free.

## 4. `gstack-evals` #394: a guard measured as a recall/precision pair, on 254,322 real commands

Merged `2026-11-21T08:08:05Z` (GST-3168), one wiki findings post, no code.

| measure (agents' own eval commands, replayed) | before | after (stable v1.102.1.0) |
|---|---|---|
| destructive commands caught | 443 | **930 of 948** |
| harmful commands it asks on | 1.40% | **0.39%** |

- **The replay set is the instrument**: **254,322** Bash commands that agents ran in their evals, compared across gstack
  main `5afef04e` and three later guard builds.
- **What it still gets wrong, in the same post**: **981** harmless asks remain, **18** destructive commands get **no
  prompt**, and **in headless sessions the guard warns instead of stopping**. A guard that warns in the unattended mode
  is the mode our driver runs in.
- **The public half is separable**: `synthetic.jsonl` holds **102** commands rebuilt from public reports of agents wiping
  data, each with its sources, plus two hand-written probe tables; commands from private sessions stay out of the repo.

**Does it apply here?** Yes, and it is the measurement our `tools/protocol-check.ps1` has never had: a rate at which it
fires on **correct** work. Today's run says `2 error(s) all accepted, 3 warning(s)` - warnings with no denominator and no
false-positive rate. `#394`'s shape (a frozen corpus, before/after, both error directions, and the failure modes named
next to the win) is liftable with no model spend.
**Files**: `tools/protocol-check.ps1`, `tools/fixtures/`, a new `tools/guard-corpus/` or a replayed set of our own
`notes/` and `tools/spec-baseline.txt` cases.
**Instrument**: the gate itself, run twice (before/after an edit) over a frozen corpus of known-good and known-bad
trees. **Cost**: the corpus is the work - an afternoon, and it wants the `no-instruments/` fixture first.

## 5. Checks that could not see: `#408` (a reader with no writer), `#404` (a hand lexer), `#4585` (three teams' version of the same bug), `#390` (judging without re-running)

- **`gstack-evals` #408** (merged `2026-11-21T12:16:22Z`): on CI run **44893547386**, **30 of 618** test files skipped
  **every** test (most need Docker), and *"every `/ship` receipt that reused that run counted them as passing"*. The
  cause is the sentence to keep: **"gstack already reads this list (`skipped_files`); our writer never wrote it."** The
  fix makes the record list skip-only files, so `/ship` runs them locally - **87 s** for 30 files, 29 of which skip there
  too, and **one ran 3 passing tests CI had skipped**. Two fail-opens ship disclosed: a file that skips only *some* tests
  still counts as covered, and *"a test that returns early instead of using `skipIf` reports as a pass, so its file is
  never listed"*.
- **`gstack-evals` #404** (merged `2026-11-21T11:54:58Z`): the day-one eval replaced a **hand-written lexer** with a real
  bash parser (**mvdan/sh** through `sh-syntax 0.8.7`), because *"every review of the hand lexer found more shell forms
  it read wrong, and the last full review found nine"*. It re-scored the stored sessions at the new head and **all 50
  counted sessions read the same** - the published counts do not move. Two design decisions travel: a call it cannot read
  makes the **session uncountable** rather than silently counted as "ran nothing" (the fallback announces itself), and a
  **receipt now carries `rows_sha256` and `checker_sha256`**, so *"a reading counts only when every check stage ran that
  checker"*.
- **`gstack` #4585** (merged `2026-11-21T06:11:32Z`) turns nine team-learned habits into agent-loaded prose. The one that
  belongs in this report: *"check that a check can see what you changed and counts what its name says"* - three teams, and
  the failures are ours too: *"a reading-time clock that couldn't see added text; a 'briefs before prep' count that
  counted polls; a model 'loss' that was the harness refusing 607 of 607 page reads"*. Beside it: *"never write a file
  back from a cut-off read"* (**4** teams; *"a 240-line record file came back as 44 lines"*), and *"a green fake or dry run
  isn't done until one run drives the real path"*.
- **`gstack-evals` #390** (merged `2026-11-21T10:10:05Z`): changing the judge model, rubric or judge code no longer
  reruns agent sessions - each judgment has its own key over judge model + rubric + `sha256` of the judge's code, and
  `--resume` re-judges from the saved answer. Judge prompts now send a shared prefix as its own block with a 5-minute
  `cache_control` marker (Anthropic) or `prompt_cache_key` (OpenAI). The disclosed cost edge: on Anthropic the proxy
  reserves that prefix at the **cache-write** rate (1.25x), so a judge request above roughly **189 KB** would *"pass the
  judge allowance and leave the cell unjudged"*.

**Does it apply here?** `#408` is our gate's exact defect in a different costume: an arm that reads a signal nobody
writes. `#404`'s receipt binding is the cheapest upgrade this repo has ever been offered - our `tools/spec-baseline.txt`
records an error string and a date, and nothing records **which checker version** produced it, so a checker edit that
stops emitting an error is indistinguishable from a fix. `#4585`'s third failure ("a model loss that was the harness
refusing 607 of 607 page reads") is the one to remember when a run looks productive: the reads failed.
**Files**: `tools/protocol-check.ps1` (digest the checker into each accepted line), `tools/spec-baseline.txt` format,
`docs/EVAL-CELL.md`.
**Instrument**: the gate's own run today is the baseline - `61 checked, 2 error(s) all accepted, 3 warning(s)`.
**Cost**: 1-2 hours, no model spend.

## 6. `gstack` #4602: an eval grader treats the agent's repo as hostile

Merged `2026-11-21T08:37:13Z` (GST-3354), in `/eval-plan`'s template and generated `SKILL.md`, plus a comment in the
`prereg --init` template.

- **The rule**: a grader that runs git *inside a repo the agent worked in* runs it against a **sanitized copy of `.git`** -
  no repo, system or global config; no hooks; no attributes (`.gitattributes` or `info/attributes`); no textconv or
  external diff; no signature display; the grader's environment holds **no API keys** - and a test that plants each
  setting.
- **The subtlety that makes it more than a checklist**: *"The copied index files keep their original timestamps, because a
  fresh mtime turns off git's same-second check and a same-second, same-size edit then reads as committed."*
- **The evidence**: one team reproduced it - *"a planted `core.fsmonitor`, a clean filter (also through
  `.git/info/attributes`) or `gpg.program` with `log.showSignature` ran code on the grading machine beside the proxy
  holding the keys"*.
- **A second habit in the same PR**: *"Take each result row's model from the captured requests, on every scored row,
  timeouts included"* - because *"a CLI release changed its default model, and a model check that skipped timed-out rows
  would have let a timeout on the wrong model into a paired comparison"*.
- **What stayed prose, and why**: *"The hostile-repo rule stays prose. It is a template row and a comment, not a
  `prereg --check` failure."* Making it hard needs a `grader:` line checked like `answers:`, with a dated grandfather
  rule - *"that is new tooling and is left for a follow-up"*.

**Does it apply here?** Yes, and we have the runner that would be exploited: `scripts/run-plan.ps1` runs `git` against the
agent's own tree to count commits and to decide merge equivalence, inside the same session that just wrote the code, with
an environment that holds the API key. That is the substrate of the gate, and #4602 says a gate over an agent-authored
tree is not trustworthy until the tree is treated as hostile.
**Files**: `C:/Users/kevin/iimage/scripts/run-plan.ps1` (commit counting, `:1020`/`:1026`), a fixture beside
`tools/fixtures/`.
**Instrument**: a planted `core.fsmonitor` in a throwaway repo, then the driver's own commit count run over it. **Cost**:
minutes to plant, an hour to wire, no model spend.

## 7. Measured here: our pins were never checkable the way we said they were

- **The correction**: the vendor tree holds **no `.git`** - `git -C C:/Users/kevin/.omp/vendor/agent-skills rev-parse`
  reports *not a git repository*, and the same for `anthropic-skills` and `superpowers`. So *"all three HEADs still match
  the prose pins"*, printed in `09`-`20`, was **not a measurement**: there is no HEAD. What is measurable is content
  identity, and it is now measured: `git hash-object` locally against `gh api repos/<repo>/contents/<path>?ref=<pin>`
  returns the same blob for all four sampled paths -

  | pack | pin | path | blob | match |
  |---|---|---|---|---|
  | `addyosmani/agent-skills` | `1401c8b8` | `skills/using-agent-skills/SKILL.md` | `d56ac03a...` | yes |
  | `addyosmani/agent-skills` | `1401c8b8` | `README.md` | `c6039f4d...` | yes |
  | `anthropics/skills` | `683bc88e` | `skills/docx/SKILL.md` | `fb954a46...` | yes |
  | `obra/superpowers` | `8ca22dba` | `skills/test-driven-development/SKILL.md` | `46838cc9...` | yes |

  Four of 60 sampled, not 60; the census below is the content-level half.
- **The vendor tree is otherwise unchanged**: **60** `SKILL.md` files, exactly one duplicate `name:`
  (`test-driven-development` x2, different bodies), **0 of 60** carry `triggers:` and **0 of 60** carry
  `allowed-tools:`.
- **Description weight, with its measurement basis stated because the numbers are not comparable**: a block-aware parse of
  the 60 frontmatter descriptions totals **20,459 characters** with a maximum of **1,068** (`anthropics/skills` `claude-api`,
  the one accepted in `tools/spec-baseline.txt`). `19` and `20` printed **21,249**; that count included quoting and
  indentation, so only the maximum is comparable across days. Treat the total as "about 20.5k characters" until one
  method is fixed in a tool.
- **`omp` is still 19.0.1**, and `~/.omp/agent/last-changelog-version` now reads **19.0.1** too (it read 18.19.0 yesterday,
  mtime `2026-11-20 14:33`). Zero hooks and zero extensions installed: no `~/.omp/agent/hooks`, no `.omp/` in this repo.
- **`AGENTS.md` is 416 lines / 28,788 characters** (was 406 / 28,227 in `19`), names **two** skills by handle
  (`skill://using-agent-skills`, `skill://lab-evidence-discipline`) across four `skill://` occurrences, and still states no
  executable check of any rule in it.
- **Our gate ran today, unchanged**: `tools/protocol-check.ps1` is still `4f7bed2` (2026-11-09); output was
  `ok no notes/ directory`, `ok spec check: 61 checked, 2 error(s) all accepted, 3 warning(s)`,
  `ok spec checker rejects the known-bad fixture`, `ok dashboard carries its generation time`,
  `protocol: all checks passed`, **exit 0**. The three `Pass`-on-absence branches are still at `:27`, `:40`, `:96`, and
  `tools/spec-baseline.txt` still holds **2** accepted entries (lines 12-13). `tools/fixtures/` still holds **one**
  directory, `bad-skills/`, and no `no-instruments/`. So rule 7's known-bad case for the *spec* checker exists and fires,
  and the *gate-level* known-bad case (a repo with no instruments) still does not exist - the distinction `15` made and
  nine scans have kept.
- **`docs/` holds five files** and `docs/EVAL-CELL.md` is still absent.
- **The driver has not run since `2026-11-13`**: `scripts/run-plan.ps1` is still `83bc7df`; `logs/` holds **114**
  `plan-*.log`, **61** with a `TIMEOUT:` line, **0** with `session exited`, and the newest log is
  `plan-20261113-002632-an-image-from-the-clipboard-becomes-a-picture.log` (2026-11-13 00:42). So the 88.5% unanswerable
  timeout population (`20` §10) is **closed, not growing** - the next run starts a new record, which makes this the cheap
  moment to add a field before the population doubles.
- **`docs/PLAN.json`: 110 tasks, 110 `done`, 27 with `minutes`, 0 with `measured`, and no cost field at all** - the keys
  are `id, status, title, acceptance, origin, note, finished, size, files, owner, claimed, minutes, minutes_source`, with
  `result`, `budget` and `depends_on` appearing **once each**. `#4591`'s "cost per decision" (1,922 dollars) and `#394`'s
  caught/asked pair have no column here to be computed from.

## 8. Smaller instruments, same day

- **`amd/gaia` #8631** (merged `2026-11-21T08:54:00Z`): `gaia -p "/calculators ..." --no-skills` *"still loaded the
  calculators skill and answered from its instructions, even though the run reported `load_skill` as withheld"* - a typed
  `/<skill-name>` turned the skill on **past the withheld tools**. Now a withheld `load_skill` covers the typed command in
  every front end, and the answer says skills are off. Two new refusal cases **fail on main and pass here**.
- **`amd/gaia` #8663** (merged `2026-11-20T22:24:38Z`): on Windows the agent shows a file with `type` or `Get-Content`,
  not `cat` - so a file it had just written *"was still told the file 'has not been read back completely' and nudged to
  read it again, and the note could end up in the answer itself"*. The recogniser now unwraps
  `powershell -Command "..."` (`-File` and `-EncodedCommand` are **not** unwrapped), is case-insensitive, accepts `more`,
  `gc`, `-Path`/`-LiteralPath`, `-Raw`/`-Encoding`, and still requires the printed text to equal the file on disk.
  *"Evals: not run here."*
- **`amd/gaia` #6117** (merged `2026-11-21T09:48:53Z`): the scorecard gate now takes `--expected-version` from the
  flagship npm package and **refuses a stale card**; the historical card keeps its measured `agent.version: 0.1.1` rather
  than *"relabeling old results as 0.3.2"*, and the README stops calling a harness-validation result a product baseline.
  It *"deliberately blocks the next flagship release"* until a full scorecard exists.
- **`inspect_ai` #6694** (merged `2026-11-21T15:10:14Z`): `install_skills()` with no `user` inside a
  `sandbox_identity(cwd=...)` scope resolved a relative `dir` against the **provider's** working directory, so on an image
  whose cwd is `/root` the default call targeted `/root/skills` and failed with `PermissionError`. It now resolves against
  the scope's cwd - and **an explicit `user` deliberately does not**, because that install writes with the default user's
  authority and *"resolving it into a directory the member controls ... would let a symbolic link the member planted there
  redirect those writes to a protected file"*. Also `#6675` (logs record the tool call id a bridged agent received) and
  `#6624` (replay shows a bridged agent's tool calls and results **as the model saw them**).
- **`EveryInc/compound-engineering-plugin` #2093** (merged `2026-11-20T19:45:27Z`): learnings a refresh marks stale now
  **arrive labelled** (`stale_reason`, `stale_date`) instead of reading like current guidance, and a later refresh that
  settles the doc removes the mark. The reason to copy is the mechanism: a contract test *"pins the writer, the schema,
  every researcher copy (found by glob, so a fifth copy is checked too), and the clearing rule"* - and it *"fails 6 of 8
  assertions against the pre-change skills"*. The behavioural eval reports a **null**: *"both hosts already noticed
  `status: stale` in frontmatter before the change, so stale docs being quoted as current did not reproduce on these
  models."*
- **`gstack-evals` #393** (merged `2026-11-21T11:04:33Z`, plan only, no paid session): **B1f asks whether two rewritten
  `description`s can replace the routing hook** - *"gstack routes Claude Code to prove-it with a hook. B1f asks whether a
  better skill description does the same job without the hook, and whether it over-loads the skill on tasks it does not
  fit."* This is the first plan in the queue aimed at the one route our 60 skills could actually take, since the Agent
  Skills spec has no `triggers:` and our vendored files carry none (§10).
- **`gstack-evals` #412** (merged `2026-11-21T13:58:52Z`): the head-to-head runner was made to obey its **frozen** stop
  rules before any paid session - a cap stop makes every cell of that part **incomplete**, Sol is stopped at **300
  responses** by polling the rollout every 5 s, a failed container launch leaves nothing running, and commands run in a
  **non-login shell** (`allow_login_shell=false`) *"so an image whose /etc/profile resets PATH can't hide bun or the
  task's tools"*. Two review notes stay open: a relaunch after a cap stop keeps the cap-stopped session (spend, not a
  number), and the closing rollout read keeps its 60 s timeout so a wall-limited run can end a minute late.

**Does it apply here / instrument / cost.** `#8631` is the rule for our frozen-harness screens: *"kept with
`--no-skills`"* is a **claim about a withheld tool**, and a typed command bypassed it - one grep of the lab's wrapper plus
one line in `AGENTS.md`'s session discipline covers it, free. `#8663` is the platform-blindness class: a detector written
for the reference platform, caught by the one in use - ours are PowerShell and Python, so the mirror question is whether
`tools/check-skills-spec.py` and `run-plan.ps1`'s parsers ever assume a POSIX shell; a read of the two files answers it,
an hour. `#2093`'s glob-found copies are exactly the fix our three-carriers problem needs (the same rule written in
`AGENTS.md`, a skill, and a README drifts silently), and the test costs ~40 lines.

## 9. People read: two, both moved, one with a measured number

- **Martin Fowler**, *"Fragments: November 20"* (`martinfowler.com`, **2026-11-20 13:38 -05:00**, i.e. `18:38Z`, in the
  window). Two items on our subject:
  - **Markus Borg's pre-registered study (CodeScene, dated 2026-10-26, surfaced here for the first time)** - *"Healthy
    code needs 22 to 35% fewer tokens for agentic code review"*. **465 agent-authored pull requests from 246 open-source
    repositories** (TypeScript, Python, Go, C#, JavaScript; drawn across three Code Health tiers and three PR sizes), run
    through the **same five-agent review-and-fix pipeline** with **three LLMs**, prompts published in full, hypotheses and
    analysis plan **pre-registered on OSF in August 2026**. Per Code Health point: **deepseek-v4-flash 6.1%** (95% CI 3.4
    to 8.6), **qwen3.6 4.8%** (1.4 to 8.1), **claude-sonnet-5 3.5%** (0.1 to 6.8); across the 6.9-point contrast from 2.8
    to 9.7 that is **35.0%, 28.9% and 21.8%** fewer tokens. *"Diff size was the strongest driver of cost for every LLM,
    and Code Health was unrelated to it"* - two separate levers. The review stage is a median **84.7-86.2%** of tokens and
    the association concentrates there; **the number of review comments is unrelated to Code Health**, but one point buys
    **5.0-7.6% lower review cost per finding**. Two named smells predicted cost (**Complex Method**, **Complex
    Conditional**); **Code Duplication predicted nothing** and is reported as a failed prediction. And the finding that
    indicts a batch fix pass: *"After the review agents finished, the fix agent applied all their comments in a single
    pass. The median change in Code Health was zero for every LLM and every tier"* - among the PRs that moved, **drops
    outnumbered gains** for all three (158 to 94 for deepseek-v4-flash). **Does it apply here?** Yes, to the one column our
    ledger lacks: cost. The liftable instrument is not the metric, it is the design - a pre-registered question, one
    frozen pipeline, three models analysed separately because *"they differ in serving stack and caching"*, and effects
    quoted **within** model because raw totals are not comparable. **Files**: `docs/EVAL-CELL.md` (a cost column and the
    "do not compare raw totals across models" note), `docs/PLAN.json` (a `tokens`/`usd` field). **Cost**: fields are
    free; a comparison costs paid runs we do not have.
  - **Steve Yegge, on X (2026-11-20), quoted by Fowler**: *"If you don't pace your AI to human speeds, everything starts
    breaking around you, even at small operations like my online video game."* Fowler's gloss: *"There's an argument for
    keeping the agents to a human-governable speed ... should still be limited by those the agents are supposed to
    serve."* This is our driver's failure mode stated from the other side: 114 logs, 61 timeouts, 54 of which cannot say
    whether work was on the branch, at a cadence nobody watched.
- **Latent Space**, *"The War Against Slop and an Emerging Weapon to Fight it: Formal Verification"* (Richard MacManus,
  **2026-11-20**, 6 min). The row asks which harness patterns are being productised; the answer today is a
  **verification layer sold as part of the loop** - `&Truth`'s "veri-coding", Harmonic's `Aristotle` (*"AI writes the
  proofs and Lean checks every step of them, so a result never rests on the AI being right"*), Theorem, Axiom Math. The
  claim worth carrying is the objection, from Clark Barrett (cvc5's co-creator) about what agents currently call
  verification: *"The main difference is really just, how do you know when you're done ... they find a ton of problems.
  They raise those issues. But you're never quite sure, did I find all of them or is there one more lurking there that my
  tool can't find?"* That is the difference between our gate's `all checks passed` and a proof, stated in one sentence.
  The one comparison with a denominator: Anthropic and Theorem, **36 small verification tasks**, *"Opus 5.5 reached a 50%
  solve rate using about 40% fewer tokens than Opus 5"* - and the workflow claim, that *"more of the developer's time will
  be spent on spec writing and reviewing than on coding or reviewing code"*. **Does it apply here?** Not as tooling - Lean
  and Rocq are out of scope on this box and the commercial forms are closed - but as the bar for the word "verified" in
  our own reports. **Files**: `README.md`'s rule list (a line saying what `ok` means), `docs/SUBSTRATES.md`.
  **Cost**: free.

Neither read reverses a standing question, and both are recorded with their denominators rather than as enthusiasm.

## 10. Measured here this scan (not from any queue row)

- **The pin claim was not checkable and is now** (§7): no `.git` in `C:/Users/kevin/.omp/vendor/*`; four sampled paths
  match their pinned commits' blobs exactly.
- **`omp` 19.0.1**; `last-changelog-version` **19.0.1** (mtime `2026-11-20 14:33`); no hooks, no extensions.
- **Vendor census**: 60 `SKILL.md`, one duplicate `name:`, 0 `triggers:`, 0 `allowed-tools:`, descriptions **20,459**
  characters block-aware with max **1,068** (method stated because `19`/`20`'s 21,249 counted differently).
- **`AGENTS.md` 416 lines / 28,788 characters**, two handles.
- **Our gate ran and passed with its known shape**: `4f7bed2`, `61 checked, 2 accepted, 3 warnings`, fixture rejected,
  exit 0, `Pass`-on-absence at `:27`, `:40`, `:96`, 2 baseline entries, one fixture directory.
- **The driver is idle since 2026-11-13** (114 logs, 61 timeouts, 0 `session exited`, newest log 2026-11-13 00:42) and
  `docs/PLAN.json` has 110 done tasks, 27 with `minutes`, **0 cost fields**.

## 11. Ranked shortlist

1. **Write `docs/EVAL-CELL.md` with `#4591`'s paid discipline as its fixed headings** - pilot share per arm, per-arm
   judge check, cost line, one interim look above a threshold, a "not powered" field, an "instrument failed" column
   (`#406`), and "identical settings across runs" (`#412`). Nine scans have called this file absent; today the upstream
   template is public and finished. **Change**: one new file. **Cost**: free.
2. **Give `tools/protocol-check.ps1` the two things `#394` and `#408` show it lacks** - a frozen corpus so it has a
   **false-positive rate over known-good work**, and a writer for the signal it reads. Its own `no-instruments/` fixture
   first: a repo with no instruments must fail, and today it passes. **Change**: `tools/fixtures/`, the three
   `Pass`-on-absence arms, `tools/guard-corpus/`. **Cost**: an afternoon; no model spend.
3. **Bind every accepted baseline line to the checker that produced it** (`#404`'s `rows_sha256`/`checker_sha256`) - a
   sha of `tools/check-skills-spec.py` beside each entry, so "the error stopped appearing" separates a fix from a mute.
   **Change**: `tools/spec-baseline.txt` format + `tools/protocol-check.ps1`. **Cost**: 1-2 hours.
4. **Treat the agent's own tree as hostile in the driver** (`#4602`) - plant `core.fsmonitor`, a clean filter and a
   `gpg.program`, then run the driver's commit counting over the copy. **Change**: a fixture plus a line in
   `run-plan.ps1`'s commit path. **Cost**: ~1 hour, no model spend.
5. **Add cost and read-back columns to the ledger while the population is closed** - `docs/PLAN.json` has 0 dollar fields
   for 110 tasks and the driver has not run since 2026-11-13, so a `tokens`/`usd`/`work_kept` field costs nothing now and
   is unauditable later (the 61 timeout lines prove it). **Change**: `run-plan.ps1`'s per-task write, `docs/PLAN.json`
   schema. **Cost**: minutes.
6. **Check our own withheld-tool claim** (`#8631`) - "kept with `--no-skills`" is a claim about a tool that a typed
   `/skill` used to bypass; confirm the wrapper cannot be bypassed the same way, and write the sentence into the lab's
   discipline note. **Change**: `AGENTS.md` (session discipline), the lab wrapper's comment. **Cost**: free.
7. **Read `#393`'s B1f result when it lands, and do not build a hook before it** - the only measured route we could take
   is either a rewritten `description` (which our 60 files could carry today) or a `before_agent_start` extension (which
   a description test may make unnecessary). **Change**: nothing yet; the decision boundary is `docs/EVAL-CELL.md`'s
   first cell. **Cost**: free to wait, ~40 lines of TS if the description route fails.

## 12. Checked and nothing moved

- **`agentskills.io` + `skills-ref`**: re-fetched, unchanged - `"dateModified":"2026-08-04T22:53:14.470Z"`, `description`
  *"Max 1024 characters"*, *"under 500 lines"*, and **no `triggers:` key exists in the spec** (0 occurrences), which is why
  `gstack` #4506's 0 -> 40 of 60 route cannot be expressed in our vendored format. Our three measured violations stand,
  two accepted in the baseline.
- **Zero commits in the window**: `kunchenguid/no-mistakes` (release v1.111.0), `vercel-labs/skills` (v1.9.0),
  `addyosmani/agent-skills` (0.6.17), `anthropics/skills` (pin `683bc88e`, 6 behind), `obra/superpowers`,
  `mattpocock/skills` (v1.3.2), `ai-evals-course/evals-skills`, `asmartbear/asb-skills`,
  `prime-radiant-inc/superpowers-evals`, `prime-radiant-inc/smevals`, `agenthooksprotocol/agent-hooks-protocol`
  (`turn.finish.before` still observation-only), `dsifry/harnesseval`, `multica-ai/andrej-karpathy-skills`,
  `affaan-m/ECC`, `georgewangyu/GeorgeCodingAgent`.
- **`cursor/plugins`: moved, catalogue only** - 5 commits, three of them Google's own current Google Docs/Sheets/Slides
  icons (`#1312`, `#1313`, `#1314`) and the Sabre Developer Hub plugin (`#1307`). Plugin model unchanged; standing
  question 1 unchanged.
- **Sites checked, no movement**: `simonwillison.net` (newest **2026-11-20T19:21Z** is *Quoting Ravi Vakil* / *Quoting
  Levent Alpöge*; the token-fraud link post read in `20` is still the last instrument-bearing entry), `lucumr.pocoo.org`
  (newest post 2026-11-09; the feed's `updated` stamp moved again), `ampcode.com`, `svpg.com` (2026-11-06),
  `producttalk.org` (2026-11-18, read in `19`), `tidyfirst.substack.com` (2026-11-12, paywalled),
  `shreyasdoshi.substack.com` (2026-10-01), `newsletter.pragmaticengineer.com` (2026-11-19, read in `20`),
  `reforge.com`, `itamargilad.com` (a new item dated 2026-11-17 sits above the 2026-10-27 Eric Ries interview; not read
  this scan, so it is **queued**, not "nothing moved").
- **Not read, and recorded as not read**: `gstack` #4583 (the new page on running gstack work across more than one agent
  system - title and date only), `gstack` #4468 (`/office-hours`' dated KILL/CONTINUE line - body read, not evaluated),
  `gstack` #4600/#4608/#4612 (CI shard and Codex temp-file fixes, titles only), and `gaia` #8709/#8707 (one pid-based
  process-tree kill) beyond their titles.
