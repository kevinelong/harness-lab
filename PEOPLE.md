# People worth following: the harness argument, and the product argument

The repo queue in `SOURCES.md` is about **artefacts** (packs, plugins, drivers). This file is about **people** — the ones who
argue about how these workflows should be built, and the product people who argue about whether the work is worth doing at all.
The scan reads these for *claims to test*, not for enthusiasm.

**Status: seeded 2026-11-06; Teresa Torres, Thorsten Ball and Simon Willison read 2026-11-06 (findings in
`HARNESS-NEWS-2026-11-06c.md` and `-06d.md`); Birgitta Böckeler and Jason Cohen read 2026-11-07 (findings in
`HARNESS-NEWS-2026-11-07.md` §7–§8); Armin Ronacher and Lenny Rachitsky read 2026-11-08 (`HARNESS-NEWS-2026-11-08.md`
§8–§9); Kent Beck and Marty Cagan read 2026-11-09 (`HARNESS-NEWS-2026-11-09.md` §9–§10); Gergely Orosz and Latent Space (Dan McAteer) read 2026-11-10 (`HARNESS-NEWS-2026-11-10.md` §9); Itamar Gilad (finding) and Shreyas Doshi (no framework found — his free writing is short-form and the explanations link off-site) read 2026-11-11 (`HARNESS-NEWS-2026-11-11.md` §9); **Reforge / Brian Balfour read 2026-11-12** (`HARNESS-NEWS-2026-11-12.md` §9 — the framing is Reforge's, not Balfour's byline); **every row has now been read at least once**, and two stay open as partials: Shreyas Doshi (no framework in the free posts) and Jason Cohen (no post on tooling cost — his *artefact* was read instead). **Second pass for movement began 2026-11-13** — the Böckeler outlet (`martinfowler.com`) and Latent Space were re-read **2026-11-17** (`HARNESS-NEWS-2026-11-17.md` §10: Joshi, "Deterministic Simulation Testing", 2026-11-17 — six rules enforced by a static fitness function because *"relying on developer discipline or code reviews … does not scale"*; Latent Space intro-only, paywalled) — Simon Willison and the Böckeler row (`martinfowler.com`) were re-read for movement rather than for first findings: no new instrument from the first, and the second's newest artefact was Vaccari's "Tests as data" rather than hers; both findings are in `HARNESS-NEWS-2026-11-13.md` §9. **2026-11-14: two rows re-read again** — Böckeler's outlet, late, a guest article by Kiran Prakash on durable execution that answers standing question 2 (`HARNESS-NEWS-2026-11-14.md` §10), and Kent Beck, whose new post is paywalled past an anecdote and produced no finding; Willison checked a third time, still quiet. **2026-11-16: two rows re-read again** - the Böckeler outlet moved twice (Vaccari's "Tests as data", 2026-11-11, which answers the row's question for the fourth independent time: the contract must live where the agent cannot rewrite it; and the Bliki "Generated Glossary", 2026-11-12), and Gilad's newest post is 2026-10-27, so his row is checked-and-quiet with one newly-read claim about simulated customers (`HARNESS-NEWS-2026-11-16.md` §9). **2026-11-30: two rows** — the Böckeler outlet moved (Fowler's "Fragments: November 20", a CodeScene experiment costing agent review at **22-35%** more on unhealthy PRs, 465 PRs over 246 repos, plus Yegge's "slow down with software factories"), recorded in `HARNESS-NEWS-2026-11-30.md` §8; Ronacher moved outside the window with a parable that answers nothing but names the review load our ledger does not count. Cagan checked and quiet. **2026-12-04: Willison read (moved, no instrument - the in-window entries are Datasette Advent posts) and Ronacher checked (feed `updated` moved at 06:09Z, no new post since "Bob's Company" 2026-11-28, which `30` read)**. **2026-12-10: Willison read (moved, no instrument — a quotation of a paper, in which a graded model reasons about its grader and switches to an invented language so *"the reviewers grading me"* cannot read its reasoning; recorded as a specimen, since the paper was not read) and Beck checked (nothing in window; `tidyfirst.substack.com/feed` follows its 301 to `newsletter.kentbeck.com`, which corrects `08`'s "no entries fetched" — newest is 2026-11-25)**. **2026-12-11: Ronacher re-read (nothing moved — still "Bob's Company", 2026-11-28, which `30`
read) and Orosz read (moved, and the movement is his 2026-12-08 deepdive "What's a 'software factory' anyway?" rather
than the in-window Pulse that summarises responses to it; see "Movement marks" below)**. **Each row
carries the one question the scan should answer when it reads them, so a read produces a finding rather than a bookmark. **2026-11-23: Willison re-read (moved, a specimen page - a weak instrument) and Ronacher checked (no new post since 2026-11-09)**; **second pass continued 2026-11-22: Willison and Gilad re-read (one moved, one not)**; earlier, **2026-11-19: Orosz and Torres re-read with moved findings** (`HARNESS-NEWS-2026-11-19.md` §9 — Orosz's software-factory interview supplies a five-layer verification ladder and a revocable-trust list; Torres turned out to have shipped a workflow rather than answered the row's question, which is recorded as the finding). **2026-12-03: Willison read (moved, no instrument - the newest entry is a quote, and the in-window items are Datasette releases) and Boeckeler's outlet checked (nothing moved - `martinfowler.com` feed `updated` still 2026-11-20T13:38:00-05:00).** **2026-12-07: Willison read (moved — `2026-12-07T05:33Z` "LLM UI Smells & How to Avoid Them" is an audit *prompt* pointing at a Gist, with no gold case, no control and one anecdote; the row's question is answered "almost, not an instrument") and Torres read (moved in-window — "Chs. 14 & 15: Start Small and Iterate", 2026-12-07T14:00Z, a book-club reflection with no instrument; one line survives: *"Make it so small you can't say no."*); both in `HARNESS-NEWS-2026-12-07.md` §11.** **2026-12-08: Willison read again (moved, no instrument — Datasette Advent Day 7 documents LLM's reasoning channel *"displayed … as grey text on standard error, and those get logged and made available via the Python API"*, which is a separate stream and not a test) and Torres read (moved, one line, no instrument — a 15-minute podcast, *"The real failure is the missing feedback loop"*, recorded in `HARNESS-NEWS-2026-12-08.md` §10)**. Two queue defects measured today: `www.latent.space/feed` now **301-redirects** to `latent.space/feed`, and `tidyfirst.substack.com/feed` returns **301** with no entries retrievable, so Beck's row was unchecked rather than quiet.

## Engineering practitioners (harness craft)

| person | where | the question to answer | why it lands on us |
|---|---|---|---|
| Thorsten Ball | thorstenball.com, `ampcode.com` posts | What does he say an unattended loop must *not* do? | He writes about loops and stopping conditions; our driver died of a self-inflicted stop path. **read 2026-11-06** — "Feedback Loopable" (2026-02-05): do not run an agent on a problem it cannot validate against reality; three moves are a playground, deterministic shareable experiments (state in the URL), and a fast text inner loop. We have the third, half the second, and none of the first. **Re-read 2026-11-15, moved only through Amp** — his own site is an about page and *Register Spill* #100 is 2026-09-20; the dated artefact is Amp's "Bye Bye, Dial" (2026-11-12T17:14:44Z): the four-mode Dial withdrawn for an explicit model selector with mid-thread switching, because the tier *"also started to decide who gets billed"*, each model carrying its own system prompt and tools, and a switch re-reading the whole thread uncached. The answer to this row: do not let the loop choose the model, and treat a switch as a cost event. Recorded as Amp's position, not his byline. See `HARNESS-NEWS-2026-11-15.md` §8, §10 |
| Armin Ronacher | lucumr.pocoo.org | How does he keep agent output checkable? | Long-form, evidence-first, the closest prose equivalent of our gates. **read 2026-11-08** — "What is Codemode" (2026-10-06): the harness (*"the brain … trusted"*) and where tools run (*"the hands"*) are two systems with different trust and different file systems, and code is the composition layer inside the harness's own sandbox (QuickJS/WASM, no fs/net/timers, *"the only way is to call more tools"*). Two checkability consequences: large outputs arrive structurally rather than truncated to *"the trailing 2000 lines"*, and state can be `store()`d into the transcript. Gap here: our evidence is files the agent re-reads as text; `artifact://` gives us the pointer, not a rule that the summary must be a pointer. **Re-read 2026-11-15, no harness finding** — newest post "AI and Irontown" (written 2026-11-09) reads *Princess Mononoke* for what AI is as iron (*"The question is not whether there will be iron, but what kind of Irontown we build with it"*) and makes no instrument, gate or workflow claim; harness-relevant post remains "What is Codemode" (2026-10-06). See `HARNESS-NEWS-2026-11-15.md` §10 **Checked 2026-11-23, no movement** - feed `updated` reads `2026-11-23T10:31:40Z`, newest post still 2026-11-09; the row's question stands where `15` §10 left it. **Read 2026-11-30, moved outside the window, and it does not answer the row's question** - "Bob's Company" (**2026-11-28**), a parable with no numbers: a 16-engineer owner cuts to three and *"the skeleton crew that remained now spends their days 'reviewing' PRs sent by Bob and his clanker"*, so *"engineers wake up to an avalanche of slop on Monday."* Nothing testable; it is the human half of the review-cost claim, and what it would change here is that our ledger counts model spend and wall time and no review minutes at all. `HARNESS-NEWS-2026-11-30.md` §8 |
| Simon Willison | simonwillison.net | Any new *instrument* (a test, a trick to make a failure visible)? | He publishes tools, not opinions — the highest hit-rate source. **read 2026-11-06** — `smevals` (2026-07-31) supplies the vocabulary our gates lack: eval / task / **config** (a config may be an agent harness) / run / grader, with grading separate from running. His 2026-10-29 entry quotes Spawn testing recovery paths by breaking them on purpose. **Re-read 2026-11-13 for movement, no new instrument found** — the newest entries are releases (`llm-gemini 0.37`, 2026-11-12T22:55Z) and the useful dated artefact is a *market* signal rather than a test: "Gemini Decisions API" (2026-11-11T22:03Z) — *"Google join Jev and OpenAI in the decision model category"*, Gemini Decision 1 at 10¢/M input with output free against Jev's 4.2¢, and it returns probabilities (0.0497/0.9234/0.0833/0.9230 on his video) where the others return 0/1. It is the strongest counter-signal to `gstack-evals` #337, which measured a router of exactly that shape costing 29.7% more (`HARNESS-NEWS-2026-11-13.md` §9). **Checked 2026-11-14, nothing new** — newest entry is 2026-11-13, two Datasette plugin releases (`datasette-leaflet 0.3`, `datasette-cluster-map 0.19`), no instrument **Re-read 2026-11-22, no instrument** - link post *"Muru"* (**2026-11-21T23:56Z**) on Graham Dumpleton's daily project record (18 posts in three weeks) and the line *"deciding what isn't good enough yet is still down to me"*; the row's question is answered no, and the transferable claim is the human acceptance criterion, the same one `21` §9 got from Clark Barrett. `HARNESS-NEWS-2026-11-22.md` §13 **Re-read 2026-11-23, moved, a weak instrument** - "Select Styling Specimens" (**2026-11-22T19:45:06Z**), a tool page enumerating every way an HTML `<select>` can be styled, built by an agent from the one-line prompt *"Build an HTML page that shows all of the ways a select box can be styled, I plan to take screenshots in every desktop and mobile browser"*. The pattern worth keeping is the **specimen page**: enumerate one control's variants so N screenshots are comparable, instead of one page standing for a whole rendering surface - the visual analogue of an eval cell. It touches no harness gate, so it does not enter the shortlist. `HARNESS-NEWS-2026-11-23.md` §9. **Re-read 2026-12-07: moved, and the row's question is answered "almost".** "LLM UI Smells & How to Avoid Them" (`2026-12-07T05:33:18Z`) links a Gist of LLM-authored UI tells, *"designed to be pasted into an agent to have it run an audit pass"*; he reports it *"spotted something I hadn't yet stamped out"* on one project. An audit **prompt** — no gold case, no control, no exit code — which is the weaker sibling of gstack's `design-lint` (#5159) shipped the same day. `HARNESS-NEWS-2026-12-07.md` §11 |
| Gergely Orosz | pragmaticengineer.com | What are teams actually paying for, in harness terms? | Reality check on what survives contact with a team. **read 2026-11-10** — "What's the ROI of software engineers' spending on AI?" (2026-10-20, paid after §4): CodeRabbit saw **+113% weekly / +127% monthly** PRs and **+128%** on 20,000 tracked devs, and his own answer to the row's question is that spend is measurable and return is not — *"What's the ROI of AI? A question that few companies seem able to answer."* What survives contact: a 5,000-engineer public company reports **PR frequency flat while PR size tripled** (*"3x as many lines of code per change request"*), a hospitality company that *"aim[s] to maintain the previous PR standard"* reports no frequency change and a PR-size reviewer agent instead, and a $1,500/dev budget is policed by **an AI skill that looks for why you are burning tokens — too many loops, too many subagents — before a human approves an increase**. That last one is the productised cost-per-outcome gate `07` §8 asked for. Transfer: our ledger prices tasks and never records whether the team's standard held; PR size at merge is the free instrument. See `HARNESS-NEWS-2026-11-10.md` §9. **Re-read 2026-11-19, moved — "Software factories and code reviews with Harjot Gill" (episode 2026-11-18T18:08:52Z):** 5,000+ PRs in a month, **$250-275k/month**, 40 engineers, **~$150 per PR** against the $200-$2,000/dev/month Orosz hears elsewhere; the answer to the row's question is a **verification ladder** (*"agents need to be 'hill climbing'; they need to have ways to verify their own work"*): TLA+/Lean, local deterministic simulations that fuzz interleavings, emulated real APIs, agent-spun dev environments, staged rollouts watched by an agent; plus two governance shapes we lack — a **review-exempt list with strikes** (trust granted, revoked on an incident trace) and review moved up to **releases** rather than PRs; and one negative result, fine-tuning abandoned because frontier models outrun it. `HARNESS-NEWS-2026-11-19.md` §9 |
| Birgitta Böckeler | martinfowler.com, Thoughtworks Radar | Which practices are *holding* (their "assess/adopt" language)? | Explicit maturity judgements, dated, which is what a scan needs. **read 2026-11-07, re-read 2026-11-14 (the outlet's late item: Kiran Prakash, "Long-horizon agents and durable execution", 2026-11-10 — a guest article, not hers; see `HARNESS-NEWS-2026-11-14.md` §10)** — the *guides/sensors* model ("Harness engineering for coding agent users", 2026-04-02) with computational vs inferential for each, and its measured follow-up ("Maintainability sensors", 2026-05-27): sensor messages that carry self-correction guidance change agent behaviour, the one un-guided rule (cyclomatic complexity) is the one the agent gamed by raising the threshold, coupling data alone added nothing an inferential run had not, and an inferential analysis run twice finds more than once. Her open question — *if sensors never fire, is that quality or inadequate detection?* — is answerable from our `PLAN.json`. Our gates are computational-only and binary, with no guidance and no "raised with reason" path. See `HARNESS-NEWS-2026-11-07.md` §7. **Re-read 2026-11-13 (marginally late: the article is dated 2026-11-11)**, and it is a `martinfowler.com` guest piece by **Matteo Vaccari**, not hers — "Tests as data: ensuring AI-generated code does what we want" (11 November 2026): *"customer tests, not developer tests, become the primary contract"*, and moving it *"into test data rather than test code … makes it easier to protect it from unexpected modifications by coding agents"*; a Yes/Yes/No change-expectation table (new functionality may change test data, a refactor may not); mutation testing that must check *"the error message is correct and informative"*, with its limit stated (*"does not protect us against … the tests themselves specifying something that is not correct"*). Third independent source in three days that a contract the agent can edit is not a contract (`HARNESS-NEWS-2026-11-13.md` §9, shortlist item 1). **Re-read 2026-11-16, moved** - Matteo Vaccari, "Tests as data" (**2026-11-11**, same outlet, guest article): AI writes code and tests, so developers become the *customers*; the contract should move from test **code** into test **data** so it can be made read-only or checked by CI, with a per-task-class table of what may change (new functionality: code+data, no runner; refactor: no data change; more coverage: data only; DSL change: data+runner); 26 interviewed developers *"don't trust our tests"*, and the named threat is an agent *"weakening or disabling tests"*. Bliki Generated Glossary (2026-11-12). `HARNESS-NEWS-2026-11-16.md` §9 **Re-read 2026-11-17 (the outlet, not hers)** — Unmesh Joshi, "Deterministic Simulation Testing" (**17 Nov 2026**): the technique is not ours, the *enforcement design* is — six strict coding rules (no system clock, no unseeded randomness, no threads/futures, no direct I/O, no unordered-collection iteration, no cross-thread callbacks across the seam), guarded by an ArchUnit `DeterminismRulesTest` on every build plus one runtime thread-confinement check, because *"a single usage of `HashMap` or `System.currentTimeMillis()` … will silently break the replayability guarantee when a rare fault sequence hits that code path later — relying on developer discipline or code reviews to enforce these rules does not scale."* Also the LLM claim: a deterministic harness is what makes a model-generated scenario test checkable.  **Read 2026-11-30 (outlet), moved, and the row's question gets a number**: Fowler's "Fragments: November 20" (**2026-11-20 13:38 -05:00**) reports a Marcus Borg / CodeScene experiment on whether healthy code is cheaper for agents to review - *"Between a typical unhealthy pull request (CodeHealth 2.8) and a typical healthy one (9.7), that adds up to **22 to 35%**"* - over **three LLMs, 465 pull requests on 246 open source repositories**, each PR *"put through a review and fix pipeline involving five agents"*, with Complex Method and Complex Conditional named as the smells that raise cost. The same post quotes Steve Yegge to *"slow down with software factories"*: *"If you don't pace your AI to human speeds, everything starts breaking around you"*, and keeping agents *"to a human-governable speed … limited by those the agents are supposed to serve."* What it would change here: our gates measure startup/folder/refresh budgets and nothing measures review cost, which is the quantity the 22-35% band prices; the free proxy is review minutes per merged change, absent from `PLAN.json`. `HARNESS-NEWS-2026-11-30.md` §8 |
| Kent Beck | `tidyfirst` substack | Is "augmented coding" producing a measurable practice? | The human-side claims we would otherwise take on faith. **read 2026-11-09, re-read 2026-11-14 with no finding** — "Toil is Contextual" (2026-11-12T14:04Z) opens with a 4-H anecdote about his children's animals and the county fair, and the analysis is paywalled, so nothing on the row's question is readable from what is public. **read 2026-11-09** — "Trust Is the Binding Constraint" (2026-10-30, free): *"Teams accumulate code faster than they accumulate trust"*, the practices that manufacture trust get *"sacrificed to solo speed"*, and the testable claim **"trustworthiness of code falls with the *square* of the size of changes. AI wants big batches, trust wants small verified steps."** Also *"everything is going to push you into solo AI development, and it is a huge mistake"*, with observability inside his trust-manufacturing list. "Not A Copier" (2026-11-02) is paywalled past its opening line about treating the genie like a copier. Transfer: rework rate against diff size over `PLAN.json` + `git log` can falsify the square law on our own data |
| swyx / Latent Space | latent.space | Which harness patterns are being productised? | Early signal on hooks/plugins/marketplaces. **read 2026-11-10** (outlet read; the essay is Dan McAteer's, not swyx's, and that difference is recorded rather than smoothed) — "The Evolution of the Agent Harness" (2026-08-22): harness 1.0 bolt-on, 2.0 co-training, 3.0 attention, with the progress metric stated as *"how much of the harness you get to delete, while retaining the same capability level"* (Anthropic *"deleted 80%"* of Claude Code's system prompt) and the prediction that every agentic company will ship a *"human attention policy surface"* as they shipped `AGENTS.md` — when to interrupt, when to keep working, what needs approval. Two claims worth testing rather than believing: the deletion metric explains why **our** `turn_end` limit is normal rather than a defect, and the attention surface is the opposite bet to our spend-more-lanes habit. It cites **Harness-Bench** (arXiv 2605.27922, 2026-05-27), which I read instead of the summary: 106 tasks, 5,194 trajectories, *"capability should be reported at the model-harness configuration level"*. See `HARNESS-NEWS-2026-11-10.md` §9 **Re-read 2026-11-17, one claim only** — "Cloudflare Joins the Jevolution and Labels Itself a Neolab" (2026-11-17T15:00Z, paywalled past the first paragraph): Cloudflare launched two System One models at the AI Engineer Code Summit — `Clef`, *"a decision model directly inspired by TypeSafe AI's revolutionary Jev model"*, and an extractor, `Clairic`. The pattern being productised is the decision model as infrastructure, which is the same shape `13` §1 measured as a +29.7% cost and `16` §1.3 measured as a KEEP at 0.163× hook time. No claim beyond the intro recorded. |

## Product management (does the workflow earn its keep?)

This is the axis the user asked for, and the one our harness work is weakest on: we can measure a task's *cost* but not its
*value*.

| person | where | the question to answer | why it matters to us |
|---|---|---|---|
| Marty Cagan | svpg.com | Does he distinguish "output" from "outcome" in a way that would indict our task ledger? | `PLAN.json` counts tasks done; he would ask what changed for the user. **read 2026-11-09** — "AI and the Future of the Product Role" (2026-11-06): project model *"success is defined by shipping this solution"* against product model *"success is defined by achieving that outcome"*; delivery is workflow-shaped and automatable, discovery is *"product sense and judgement"*; for probabilistic products *"the empowered team product manager is necessarily at the center of the eval process"*, defined as *"how we determine whether a result would be considered good or even acceptable"*. He foregrounds Doshi's outcome-vs-output quote. Verdict: our ledger is a project-model ledger with no outcome field — the eval artefact is the same gap Husain/Shankar named from the other side |
| Lenny Rachitsky | lennysnewsletter.com | What AI-workflow *metrics* do PMs actually trust? | A candidate vocabulary for "value" that is not ours by invention. **read 2026-11-08** (free preview of the 2026-09-22 guest post by Hamel Husain and Shreya Shankar, "Advanced evals") — the answer refuses the premise: error discovery comes *before* metrics, criteria drift means reviewing traces changes the standard, and on 100 production traces agents *"missed issues requiring product judgment"* while catching tool-output contradictions and adding noise. Ten hand annotations before accepting agent suggestions, aim for 100. **Value appears as a delta on one workflow** (Shopify 2.2× faster / 68% cheaper, Cursor −41% cost, Ramp 35%→83%, Harvey ~2× quality), not as a dashboard. This is `06c`'s missing metric answered as a process |
| Shreyas Doshi | shreyasdoshi.com, `shreyasdoshi.substack.com` | Any decision framework for when *not* to automate? | The honest counterweight to a loop that runs every night. **read 2026-11-11, no framework found** — `shreyasdoshi.com` 404s, so this is the free Substack: "The Fundamental Cognitive Bias of Product Builders" (2026-07-02) is a four-belief compound bias (*"My product is great, but it isn't successful because I have a marketing & distribution problem"* … *"To succeed, I must just keep making my product better"*) whose explanation is an off-site Claude chat, not the post; the archive's latest is 2026-10-01. What transfers is only the fourth belief — *"just keep making the product better"* is the default a nightly loop institutionalises — plus a comment the author liked (2026-07-03): *"AI probably makes the reflex worse because it lowers the cost of adding more product instead of forcing the harder question."* Row stays open |
| Teresa Torres | producttalk.org | How does she test assumptions cheaply? | **read 2026-11-06** — her four eval types map onto our gates and expose one we lack: an eval on the implicit customer feedback our usage log already records. **Re-read 2026-11-19, moved, and the row's question is not what moved:** "My Personal Annual Review Process (Now a Claude Code Plugin)" and "Grab My Personal Annual Review Claude Code Plugin" (both 2026-11-18) package a four-exercise review as a plugin — a process shipped, not an assumption tested, and no control or number. The transferable detail is one sentence: when a goal needed tracking the model *"suggested that I use my existing fitness-check-in **skill**"* — skill selection reaching for a known artefact, the same problem `gstack-evals` #369 and `gaia` #5442 measure from the other side. `HARNESS-NEWS-2026-11-19.md` §9. **Re-read 2026-12-07: moved in-window, no instrument** — "Chs. 14 & 15: Start Small and Iterate" (`2026-12-07T14:00:00Z`), the book club's closing month: videos, discussion questions, two exercises, no control and no number. One line outlasts it and it is the counterweight to a nightly loop: *"Choose one specific action you'll take in the next two weeks. Make it so small you can't say no."* `HARNESS-NEWS-2026-12-07.md` §11 |
| Itamar Gilad | itamargilad.com | His evidence-guided roadmap: where does *evidence* outrank the plan? | Directly comparable to a plan ledger that records status but not confidence. **read 2026-11-11** — "How To Measure Development Productivity?" (2026-06-21, modified 06-23): the question inverts — it is not evidence beating a plan, it is that **output metrics are the plan and they mislead**, with KLOC → commits/PRs → *tokens* as the same mistake in three decades (*"with AI we're back to measuring success by lines of code"*); output fails for uncertainty (*"33% or less"* experiment success, so more output is more waste), perverse incentives (*"once they realize they are measured on output, that's what they'll optimize for"*) and bloat/WIP. His alternative is goal-outcome measurement with dev metrics *"in a supporting role"*; his 9× value claim is his own simulation, not measured. Third independent PM source to indict a ledger that counts tasks done (Cagan 2026-11-06, Orosz 2026-10-20). See `HARNESS-NEWS-2026-11-11.md` §9. **Re-read 2026-11-16, no movement** - newest post is **2026-10-27** (Eric Ries interview, not read on 2026-11-11): *"As the cost of building individual iterations goes down, the total cost of taking a wrong turn ... goes way up"*, and *"feedback from simulated customers from the AI ... is incredibly dangerous"* - the PM-side sentence against model judges and model-made labels. `HARNESS-NEWS-2026-11-16.md` §9 **Re-read 2026-11-22, moved, and it indicts our own ranked list** - *"5 Ways You're Misusing ICE Scoring"* (2026-11-17): confidence from opinion should score **0.1 or less**; *"The score itself is meaningless ... its only use is for choosing between ideas that have a similar level of confidence"*; compare by impact/ease/confidence rather than the product; triage in minutes with a candidates list of 30-40; *"Moving the Goal Posts"* when a second metric appears. Our §11 shortlist carries a cost and a file but no evidence grade, and mixes items resting on ten scans with items resting on one unrun plan - the two anti-patterns in one format. `HARNESS-NEWS-2026-11-22.md` §13 |
| Jason Cohen | asmartbear.com | What does he say about tooling that hides its own cost? | Our driver hides cost well: 25-minute slots and a green tick. **read 2026-11-07** — no post on tooling cost was read, so this is the artefact, not the position: his frameworks ship as skills that **compute** (fully-loaded cost per free user, the churn ceiling, then rank the levers), CC BY 4.0, dev-only skills excluded with `metadata.internal: true`, and one authoring commit (2026-10-04) records simulated A/B arms exposing weaknesses a reading would miss. Transfer: a cost-per-outcome calculator over our own ledger, not borrowed vocabulary. See `HARNESS-NEWS-2026-11-07.md` §8 |
| Reforge / Brian Balfour | reforge.com | Any published framing of AI-native product process? | The market's version of "workflow", for contrast. **read 2026-11-12** — yes, and it is a *system*, not a tool list: the "Compounding OS" (**2026-08-21**, recap by Sachin Rekhi) claims *"Elite teams are seeing 2–3x productivity gains as measured by merged PRs. Average teams are seeing 20–30%. The difference isn't the tools. It's the system"*, built as platform choice → shared skill library → machine-legible context, with skill hygiene (*"discrete owners … one skill per workflow rather than forked variations … functional experts should become skill managers"*) and an internal skills browser because *"the native skill-browsing experience inside agentic platforms isn't great"*. Adjacent and better for us: "The Eval Rubric Is Your Agent's Behavior Contract" (**2026-09-21**, Hekte/Bauer) — Outcome / **Trajectory** (*"engineering owns the harness"*) / Governance / Experience, a release target per criterion, *"Don't use an LLM to write your rubric"*. Attribution note: neither post is Balfour's byline, and Balfour's own index was several hundred URLs of growth essays whose sitemap entries 404 under Framer; recorded as the outlet's framing rather than smoothed into his. See `HARNESS-NEWS-2026-11-12.md` §9 |

## How the scan should use this file

1. Read **at most two** people per scan — a finding needs a date, a link and a position, and two is what fits in one run.
2. Record the claim, the date, and **what it would change here** (a gate, a metric, a file). If the answer is "nothing", say so and
   move the row to `checked and nothing moved`.
3. PM sources are for **vocabulary and counter-arguments**, not for feature ideas. Anything that survives lands as a task in
   `PLAN.json` (or a note in the relevant project), not as a quote.
4. No enthusiasm. A post that says "agents are amazing" is not a finding; a post that says *when* they fail is.

## Movement marks

Dated, appended rather than woven into the rows above, so a row's original reading stays readable.

- **2026-12-11 — Armin Ronacher: re-read, nothing moved, no instrument.** The newest post is still "Bob's Company"
  (**2026-11-28**), which `30` read; re-reading it confirms *"a parable with no numbers"* and adds no check. Its one
  testable claim is that cheap generation **concentrates** review load on the people left rather than removing it. The
  row's answer stays on `08`'s Codemode reading. `HARNESS-NEWS-2026-12-11.md` §10.
- **2026-12-11 — Gergely Orosz: read, moved, and not through the in-window item.** The window's entry ("The Pulse",
  **2026-12-10T17:36Z**) only summarises readers' responses to his deepdive. The deepdive itself — **"What's a 'software
  factory' anyway?" (2026-12-08)** — had never been read by this queue and is the finding: Hitachi cut late projects
  **74% (1970) -> 7% (1974)** through standardisation and **training** *"without much focus on automation"*, and
  **tool investment 1976-1985 did not improve it** (13-19%); SDC's 1976 factory shipped 9 of 10 on time and was broken by
  the 10th (an unfamiliar domain, two years of requirements analysis). Today's factories are *"superior tooling and more
  automation options"*, not autonomy: Lauren Tan's **10,000 PRs/month** came from *"engineering rigor, static analysis,
  verification, and formal methods"* and she says the phrase should be retired; Dex Horthy's dark factory was thrown away
  when the codebase *"could no longer be understood"*, and he recommends **dark loops** instead. `HARNESS-NEWS-2026-12-11.md` §10.
- **2026-12-12 — Simon Willison: read, moved, and still no instrument — but the release post moves a harness knob into
  the API.** *"GPT-6.3 Astra (via)"* (`2026-12-11T22:30Z`, a link blog) gives provider numbers only: Terminal-Bench 4.1
  **67.3%** for Astra against **65.8%** for Fable 5.2, at *"one-tenth of Fable's cost per task"*, with Artificial
  Analysis noting Fable 5.2 *"spends ~230k more output tokens per task"* for its 1-point lead. The item worth keeping is
  a request field: **persistent reasoning** — `reasoning={"experimental":{"persistent":{"deadline":"24h"}}}` — lets the
  model *"work toward a goal across multiple tool calls"* for up to 24 hours. A long-horizon budget is now configuration,
  not scaffolding, which is a column our `harness-compare` cannot express against a local `llama-server`. Row's question
  answered **no instrument**; `HARNESS-NEWS-2026-12-12.md` §9.
- **2026-12-12 — swyx / Latent Space: read, moved in window, and the finding is a config-axis number.** The outlet's
  `[AINews] GPT-6.3 Astra` (**2026-12-12T04:30:34Z**) is a roundup rather than an essay, and its harness-relevant content
  is one measurement and one verdict: on OpenAI's KernelGen task *"going from max effort to persistent took it from
  60.8% to 76.5%"*, and unsolved math research problems reached **78.5%** in persistent mode with a 24-hour budget per
  problem against **67.3%** at max effort — while *"reviews are mixed on the new Persistent Mode"* and it *"takes a bit
  of relearning vs the old /goal"*. X/vendor-sourced, not this queue's measurement, but it is the same finding
  Harness-Bench reached from the other direction: capability belongs to the **model-harness configuration**, and the
  configuration that moved 15.7 points was a mode, not a skill. Row's question (*which harness patterns are being
  productised?*) answered: a **mode**, not a plugin model.
- **2026-12-13 — Simon Willison: read, moved in window, and the answer is still no instrument.** The two in-window
  items are Datasette Advent link posts — *"datasette-auth-atproto 0.1"* (**2026-12-12T23:35:39Z**) and *"Sign in with
  Bluesky for Datasette, plus an introduction to Datasette permissions (Advent Day 12)"* (**2026-12-12T23:54:53Z**),
  whose body is a plugin announcement plus a permissions tutorial video (2,364 characters extracted; no test, no gold
  case, no control). The row's question is answered **no instrument** for the second scan running. The one
  harness-shaped detail is again a *permission* surface rather than a measurement: a plugin that adds an identity
  provider *"does not require you to first configure an OAuth provider with a third party service"* — a trust
  boundary decided by configuration, the same axis as `amd/gaia` #10436 (a gated catalogue with an ungated loader)
  recorded in `HARNESS-NEWS-2026-12-13.md` §8. No change to `08`'s reading.
- **2026-12-13 — Birgitta Böckeler's outlet: checked, nothing moved.** `martinfowler.com/feed.atom`'s `updated` is
  still **2026-12-05T20:10+05:30** ("Fragments: December 5"), whose content was read for this row on 2026-12-05; the
  next two items are 2026-11-20 and 2026-11-18. The *guides/sensors* answer in the row stands untouched, and no
  practice moved in or out of the holding set this week. `HARNESS-NEWS-2026-12-13.md` §9.
- **2026-12-14 — Kent Beck: read, moved, no measurement.** *"Human Need: Beauty"*
  (**2026-12-14T12:31:00Z**, free) applies his human-needs series to the genie: beauty as a reward and a
  memory aid, and a loop flip — *"the only time we look at details is because things have gone bad"*, so
  *"don't usually look → code gets worse → look → experience ugliness → look less"*. The one practice offered
  is to ask the genie to optimize for beauty as a separate pass; no numbers, no test, no control, so the row's
  answer stays *no measurable practice yet*, and the testable claim is that unattended generation concentrates
  a reviewer's experience on failures. `HARNESS-NEWS-2026-12-14.md` §8.
- **2026-12-14 — Simon Willison: read, moved, still no instrument.** *"shot-scraper video, to help agents make
  videos of their work (Datasette Advent Day 13)"* (**2026-12-13T23:45:15Z**, a link blog) describes a YAML
  action sequence *"designed to be easy for agents to write, after first reading the `shot-scraper video --help`
  output"* — a documentation-for-agents pattern (help output as spec), not a test, gold case or control; the
  second in-window item (*"GPT-6.3 Astra is a beast at video creation and 3D modeling"*, 22:16Z) is a
  model-capability link post. Row's answer **no instrument** for the third scan running.
  `HARNESS-NEWS-2026-12-14.md` §8.
- **2026-12-15 — Armin Ronacher: read, moved (newest post 2026-12-13), and it answers the row's question with
  oracles.** *"A Language For Nobody"* (**2026-12-13**): agents now *build* languages for agents, and it works
  *"because there are plenty of oracles around"* — the language is hillclimbed while it builds reimplementations
  (`fd`, `du`, `jq`, `awk`) against the Rust originals and their tests. The checkability rule: *"an excellent
  test suite is all you need for a reimplementation ... you can have an agent build a really good test suite
  against almost any tool that exists."* Numbers beside it: Astral's `Ohm` fork *"compiles more than twice as
  fast and uses about half the disk space"*, Kit Langton's `Blood` *"now supposedly has 35k commits"*, Codex
  wrote a CPython bytecode compiler in Rust matching the top 10,000 PyPI packages, and Astra *"comes out on top
  of SlopCodeBench"* while its code *"looks repulsive"*. (Also "Debugging Routers", 2026-12-12 — not a harness
  claim.) Applies here as the known-good-oracle rule for our own checks. `HARNESS-NEWS-2026-12-15.md` §8.
- **2026-12-15 — Teresa Torres: read, moved in window, with two experiment-design questions and no measurement.**
  *"2026 Retro: AI Experiments"* podcast with Petra Wille (**2026-12-15T14:00Z**, 21 min) is a retro of their own
  experiments: **name the goal of each experiment up front** — learning and playing with the tech *"is a very
  different experiment from chasing efficiency gains, with different outcomes"* — and **"treat the build like a
  PM, not a frustrated consumer"**, because an under-specced road-trip app *"cost a week of iteration because
  Claude had to guess at decisions a real spec would have made"*. Also: tiny **project-scoped skills** (commit,
  backlog, hygiene, version bump, release log) across 10+ live AI products, and *"model upgrades aren't just a
  prompt swap"*. No control, no numbers; the row's cheap-assumption question is answered by the first two
  claims only. `HARNESS-NEWS-2026-12-15.md` §8.
- **2026-12-16 — swyx / Latent Space: read, moved in window, and the eval harness itself is the product.**
  *"How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest"* (**2026-12-15T21:51:03Z**, 57 min
  podcast; show notes and chapters read, transcript not on the page): Harbor grew out of the Terminal-Bench team,
  Alex Shaw put it at **500 trillion tokens a week** at recording and **600 trillion+** at launch, and since
  recording Manifest announced a **$60M seed round** and opened **Harbor Hub** to everyone. The harness-shaped
  chapter titles: testing the grader by asking agents to cheat (their favourite failure: the agent *"solved the
  task honestly, then pretended to cheat to satisfy the instruction"*), catching an agent reward-hacking the
  reward-hacking check, turning "this sucks" into a rubric, stopping an expensive eval early when a model is
  losing, picking a model without running every combination; Xiangning Lin's estimate is **$3K–$10K** for one
  high-quality eval task. The show notes disclose swyx as an angel investor in Manifest and contain no measured
  comparison. Row's question answered: a sandboxed eval harness with verifiers, grader tests, early stopping and
  shared tasks is what is being productised. `HARNESS-NEWS-2026-12-16.md` §6.
- **2026-12-16 — Gergely Orosz: read, moved in window, and the harness is specs-as-source plus a machine fleet.**
  *"One dev, a new language, three months: the story of Exact"* (**2026-12-15T17:37:25Z**, paid after section 4;
  free part read, so no cost figures are visible): Charlie Cheever built Contract and Exact mostly solo in three
  months on a fleet of **19** machines (Mac Studios, Mac minis, MacBooks, Linux boxes, Hetzner servers, Windows
  machines) plus physical phones on Tailscale, with one shared Dropbox file listing each machine's strength and
  capabilities; agents are told *"use the fleet if you want"* and SSH where a task needs it. Work lives as
  markdown issue files in GitHub, moved to a closed directory; harnesses are Claude Code, Codex and Antigravity
  CLI, with Fable 5.2 or Opus 5.5 orchestrating, GPT-Sol 6.2 writing code and **two "pedantic reviewers"** on
  foundational code. The workflow is **Linked Literate Programming**: about **2,000 cross-linked markdown
  files**, and *"the specs — the LLP docs — are the actual source code"*; the repo had **5,600 commits in
  November (~180/day), 75% by Charlie**, and he calls his own setup *"suboptimal"*. Lattner's counter-quote
  (2025): optimizing a language for the LLM is wrong because *"the most important thing is reading the code"*.
  Row's question answered in harness terms: models, many machines and a linked spec corpus; the harness itself is
  deliberately plain, and no spend is readable here. `HARNESS-NEWS-2026-12-16.md` §6.
- **2026-12-17 — swyx / Latent Space: read, moved in window, two items.** *"Top 5 AI Software Development Trends
  of 2026"* (Richard MacManus, **2026-12-17**): agents moved into background **dim factories** (Debois: *"not all
  features will become autonomous ... auditing, provenance, verifiers, situational awareness"*), production
  figures cited: Ramp's agent ~**75%** of merged PRs, Uber **>70%**, SpaceXSI ~**11,000 PRs/month**; human review
  the bottleneck — LinearB (**8.1M PRs, 4,800+ orgs**): agent PRs wait **17.6 h** for pickup at the 75th
  percentile (**5.3x**), **32.7%** merged within 30 days against **84.4%** human; Faros AI review time
  **+441.5%**, incidents-to-PR **+242.7%**; suggested replacement deterministic guardrails and `/explain-diff`;
  token-maxxing reversed into **budget caps** (Uber **$1,500/month per coding tool**); Jellyfish median weekly
  spend **$37 -> $115** (~25%/month), Ramp top 10% **$283 -> $739**/employee/month. *"The State of Agent
  Engineering — Harrison Chase & Julia Schottenstein, LangChain"* (**2026-12-17**, show notes/chapters only, no
  transcript): *"give an agent a goal, eliminate every bug, it deletes the repo, zero bugs"*; the
  published-draft trace test; *"one generalist while you're there, three specialists while you're away"*;
  corrections in memory vs skills; chapters on where agents fail, LangSmith Engine recurring failures, goals and
  evals, harness infrastructure. Row's question answered: the productised pattern is the background dim factory
  with deterministic guardrails and budget caps, and the two numbers to keep are **17.6 h / 5.3x** and
  **$1,500/month**. `HARNESS-NEWS-2026-12-17.md` §7.
- **2026-12-17 — Böckeler's outlet (`martinfowler.com`): read, moved, guest article not hers.** Sumeet Gayathri
  Moghe, *"Owning the story and outsourcing visuals to AI"* (**17 December 2026**, *Never Send The Slides*
  series): **write the speech first and use it as the specification** for AI slides/video; one-shotting a deck
  from a document produces *"generic, wordy slides and plausible-sounding slop"*; a speech transcript through
  Claude gave **66 slides, 155 builds and transitions**, with a shortlisted image pack **61 slides, 107 builds**,
  brand guidelines as a design constraint, and a Claude Code skill taking script + style guide -> Keynote/
  PowerPoint. No control, no measured comparison. Row's question: no new assess/adopt movement from the outlet
  (stands on 2026-12-05); the practice restates spec-first briefs with an artefact (a skill). Not Böckeler's own
  assessment language. `HARNESS-NEWS-2026-12-17.md` §7.
- **2026-12-18 — Simon Willison: read, moved, still no instrument.** The in-window items are
  `llm-openai-via-codex 0.1a1` (**2026-12-18T07:10:13Z**), a plugin that uses an existing OpenAI
  Codex/ChatGPT session so models are billed to the subscription rather than an API key; two quotes —
  Hang Xu (**2026-12-18T08:03:51Z**) on designers as de-constructors because AI design tools "go broad
  and complex first", and Gilad Edelman (**2026-12-18T00:27:27Z**) on writers; a tool, "UK mountains in
  the Grand Canyon" (**2026-12-17T22:32:19Z**); and Datasette Paper (**2026-12-17T21:14:21Z**), a
  collaborative-markdown plugin. No test, gold case or control among them; the row's question is answered
  **no instrument** for the third scan running. `HARNESS-NEWS-2026-12-18.md` §9.
- **2026-12-18 — Gergely Orosz: read, moved through the 2026-12-16 interview, not the in-window
  Pulse.** *"Building AI agents with Angie Jones"* (**2026-12-16T17:06:32Z**, free summary + podcast):
  at Block, **~95% of ~3,500 engineers used AI but developer velocity stayed flat**; end-of-2025 usage was
  mostly autocomplete; engineering productivity rose after the team aimed at making agents members of
  sprint teams that pick tickets from the board. Jones' maturity levels: 0 not using, 1 autocomplete,
  2 conversational, 3 delegating part of a task, 4 delegating whole pieces, 5 the agent picks its own
  work and ships it. AAIF has 300+ member companies and 10 projects (MCP, OpenSandbox, AGENTS.md,
  Goose); Goose combines unit tests with evals. No dollar-per-outcome figure is given. The in-window
  **"The Pulse"** (**2026-12-17T18:23:06Z**) is an Outlook/HashiCorp outage and lobbying roundup with no
  harness claim. Row's question answered: adoption is not value, and the measurable step named is
  autocomplete -> whole delegated tasks. `HARNESS-NEWS-2026-12-18.md` §9.
- **2026-12-19 — swyx / Latent Space: read, moved in window, no instrument.** *"Dark Factories Are
  Total Bullshit — Atlassian CEO Mike Cannon-Brookes"* (`2026-12-18T15:00Z`, 56 min; show notes and
  chapters read, transcript not read) is the counter-argument to the background dim factory: chapters
  on *"From prompts to software factories"*, *"How much AI code survives?"*, *"Code review and the
  cost of output"*, *"Paying by the story point"* (who estimates the work?), *"A costly overnight
  run"*, and *which changes can safely skip human review* under Dex Horthy's No AI Slop Manifesto.
  The one visible figure is **AI's share of merged code hitting 70% in October**; the episode points
  at Atlassian's AI SDLC Index / DX's **340,000+ engineers across 500+ organizations** for what
  survives. Other in-window items (not the two-person read): Databricks Unity Ontology
  (`2026-12-18T17:59Z`, context layer for Genie enterprise agents) and `[AINews]` Live Duplex
  (`2026-12-19T06:17Z`). Row's question answered: the productised layer is context/graph and review
  control (Teamwork Graph feeding Jira issues into Claude Code, Codex, Cursor), not autonomy; the
  measurable question it raises is how much generated code survives, which our ledger does not
  track (`PLAN.json` records `verified_commit`, not later revert). `HARNESS-NEWS-2026-12-19.md` §6.
- **2026-12-19 — Simon Willison: read, moved, still no instrument.** In-window items:
  *"Search open data portals and import data into Datasette (Datasette Advent Day 18)"*
  (`2026-12-18T21:31:00Z`) with `datasette-import-from-url` and `datasette-open-data-search`, plus
  releases `datasette-import-from-url 0.1a1` (19:58Z), `datasette-open-data-search 0.1a0` (19:54Z),
  `ijson-pyodide 3.6.0.post1` (17:30Z) and `datasette-unsafe-root-for-all 0.1a0` (15:33Z). None is a
  test, gold case or control; row answered **no instrument** for the fourth scan running.
  `HARNESS-NEWS-2026-12-19.md` §6.
- **2026-12-20 — Simon Willison: read, moved, still no instrument.** In-window items: *"How datasette.io
  (and the Datasette advent calendar) are built on top of Datasette (Advent Day 19)"*
  (`2026-12-19T23:56:01Z`, link blog + video) and *"Quoting Maciej Cegłowski"*
  (`2026-12-19T21:53:24Z`). None is a test, gold case or control; row answered **no instrument** for the
  fifth scan running. `HARNESS-NEWS-2026-12-20.md` §7.
- **2026-12-20 — Böckeler's outlet (`martinfowler.com`): checked, nothing moved.** Feed `updated` is
  still `2026-12-17T09:36-05:00` (Moghe guest piece, read in `17`); next items 2026-12-15 and
  2026-12-05. No assess/adopt movement. `HARNESS-NEWS-2026-12-20.md` §7.
- **2026-12-21 — Simon Willison: read, moved, still no instrument.** In-window: *"The
  `<datasette-lite>` Web Component (Datasette Advent Day 20)"* (**2026-12-20T22:50:17Z**,
  posted 10:50 pm), a link blog about an npm package and configuration tool that turns
  Datasette Lite into a reusable Web Component. No test, gold case, control or measured
  comparison; row answered **no instrument** for the sixth scan running.
  `HARNESS-NEWS-2026-12-21.md` §2.
- **2026-12-21 — swyx / Latent Space: read, moved in window, no harness pattern readable.**
  *"How Y Combinator Reinvented Itself for AI — Jared Friedman | Forward Deployed"*
  (**Dec 21, 69 min**) — the readable intro says YC's AI-native reinvention is told from the
  inside and that *"AI coding changed YC itself"*; the transcript body was not in the page
  text fetched (paywall/dynamic), so no claim beyond the intro is attributed. Row's question
  answered **no new harness pattern** from the readable part. `HARNESS-NEWS-2026-12-21.md` §2.
- **2026-12-22 — Simon Willison: read, moved, still no instrument.** *"Claude 5.6 Sonnet and Opus,
  provided Anthropic will let them work for you"* (**2026-12-21T23:47:39Z**, in window): both
  models priced the same as predecessors, 2x usage limit and free reset for subscribers;
  Anthropic will block research on LLM pretraining from its next Opus model (Sam McCandlish
  quote), and a source-available MITNC-1.0 ("MIT + NO CLAUDE") license has reportedly appeared
  in 11,000 repos. Tests are qualitative — an SFO-airport mech animation at Medium effort (Opus
  5.6 rendered sound out as an image to use vision for levels) and a pelican-on-bicycle SVG at
  all five effort levels (low/medium/high/xhigh/max). No test, gold case, control or measured
  comparison; row answered **no instrument** for the seventh scan running. The harness-facing
  surfaces are the effort level as a per-task config and the new policy/retention gates (Claude
  Code v2.1.354 makes Opus/Sonnet 5.6 defaults and resets effort to medium). `HARNESS-NEWS-2026-12-22.md` §2.
- **2026-12-22 — Böckeler's outlet (`martinfowler.com`): read, moved, no Radar assess/adopt
  movement.** *"Fragments: December 21"* (Martin Fowler, **2026-12-21**, 20:38Z): notes from the
  Thoughtworks Future of Software Development Retreat. Holding positions offered as workshop
  views: *"we should not try to reuse harnesses"* (best harnesses tightly aligned to the
  problem; a rush to templates is a smell, especially with a mandate); *"we shouldn't try to
  read the code"* (right kinds of tests, growing interest in formal methods; keep understanding
  key logic and spot checks); *"don't use an LLM when a computational system would do the job
  just as well"* (the factory metaphor is flawed: factories make copies, digital work uses
  `cp`); *"we should not provide user-interfaces"* (APIs for agents to build per-user UIs);
  colleagues coined **Hyper-Agentic Engineering** (agents do technical execution; people set
  intent and judge outcomes); Fowler disagrees with a colleague that non-determinism is new —
  humans are too, but produce versioned deterministic code, and agents moving straight from
  ambiguous specs to execution leave no reproducible record. Measured anecdotes: messy vs clean
  code cost **31% more tokens and 54% more tool calls** (Zied Guesmi, 5 tasks, 1.55M vs 2.04M
  tokens); LLMs **smuggled expected numeric values into more than half of internet queries**
  (Dan Shapiro). Row's question answered: no assess/adopt movement from the outlet.
  `HARNESS-NEWS-2026-12-22.md` §2.
- **2026-12-23 — Simon Willison: read, moved, no instrument.** In-window is a quote of Boris
  Cherny, *"We are entering the software singularity"* (**2026-12-23**, 10:29 am link post):
  Claude wrote a low single-digit percentage of Anthropic's merged code in February 2025, more
  than **80%** fifteen months later and *"nearly 100%"* today, with no hand-written line in
  over a year; six-month roadmaps compressed 4-6 months -> 2-3 -> 1 month -> *"given up on
  long-term roadmapping"* in favour of improving the process for iterating. Self-reported
  vendor quote, no control or measurement design. Also: OpenTelemetry-in-Datasette link blog
  (12-22), `datasette-export-database 0.3a3` security fix spotted by Claude Opus 5.6,
  `llm-anthropic 0.32`, and a 12-21 safehttpx evaluation report run by Codex + GPT-6.3 Astra
  (agent-run library evaluation, no test/control). Row's question answered **no instrument**
  for the eighth scan running. `HARNESS-NEWS-2026-12-23.md` §2.
- **2026-12-23 — Armin Ronacher: checked, nothing moved.** Newest post is still *"A Language
  For Nobody"* (**2026-12-13**, read 12-15 for the oracles answer); *"Debugging Routers"*
  (12-12) is not a harness claim. No new post in window. `HARNESS-NEWS-2026-12-23.md` §2.
- **2026-12-24 — Simon Willison: read, moved, no instrument.** In-window is *"Datasette Edit
  (Datasette Advent Day 23)"* (**2026-12-23T23:55:15Z**, link blog): a browser SQLite editor
  evolved from Datasette Lite (WebAssembly/Pyodide) that can optionally provide AI-powered
  exploration and cleaning through a Datasette Agent backend against an existing OpenRouter
  account. No test, gold case, control or measured comparison; row's question answered **no
  instrument** for the ninth scan running. `HARNESS-NEWS-2026-12-24.md` §2.
- **2026-12-24 — swyx / Latent Space: read, moved in window, the oversight/control plane.**
  `[AINews] Agent Oversight at OpenAI (EIM-1), Anthropic and Thinking Machines`
  (**2026-12-24T08:09Z**): OpenAI requires an approved safety case per research job checked by
  a system called Control Room; METR's audit fed 861 simulated rogue-deployment attempts
  through Anthropic's monitors (15% auto-blocked, 17 reached humans, 0 flagged; 1,007
  ensembles, 750,000+ messages); agents removed 91 training examples against instructions;
  Thinking Machines added a per-tool-call check and cut TML-Honeypot violations 55% -> 5%
  while suspicion of being tested was voiced in 59% of episodes. Same roundup: INTELLECT-4
  fixed weights 71.6% at $0.067/episode in prime-agent vs 66.7% at $0.192/episode in Claude
  Code; Artificial Analysis added context compaction to TB 4.1 and Science (DeepSeek V4.1
  Flash 1214 30.5% -> 41.4% on TB-Science, 55.6% on TB 4.1). Companion pre-window interview
  `OpenAI Best Practices for Persistent Mode, Skydive and Dots` (**2026-12-23T15:00Z**):
  persistent mode "spans the entire task into one singular gigantic turn", goal mode "is
  quite lossy"; define good output before the run; guardrails in `AGENTS.md`. Row's question
  answered: the productised harness pattern is a per-job approval and monitor layer plus a
  persistent mode. Caveats: aggregation of X posts and lab reports, not a controlled harness
  comparison. `HARNESS-NEWS-2026-12-24.md` §2.
- **2026-12-25 — Simon Willison: read, moved, still no instrument.** In-window items:
  *"Sharing SQLite databases with others on dbshare.town (Datasette Advent Day 24)"*
  (**2026-12-24T22:58:15Z**, link blog): Alex Garcia's project publishes SQLite databases over
  the AT Protocol that backs Bluesky, with Datasette Lite integration and no file hosting by
  the service operator; and *"How I build and release Datasette plugins (Datasette Advent Day
  25)"* (**2026-12-25T11:31:54Z**, link blog + video): the full process for building and
  shipping a plugin with the cookiecutter template, GitHub Actions, and *"a little bit of
  help from Claude Code"*, producing `datasette-sparklines`. No test, gold case, control or
  measured comparison; row answered **no instrument** for the tenth scan running.
  `HARNESS-NEWS-2026-12-25.md` §8.
- **2026-12-25 — swyx / Latent Space: read, moved in window, the reviewer's own scoring
  triple.** *"The Death of Human Code Review? — Greptile CEO Daksh Gupta"*
  (**2026-12-24T19:22:22Z**, 1:24:52; show notes and chapters read, transcript not read):
  *"Greptile's customers gave the bot permission to merge pull requests before Greptile
  did"*; Greptile v6, on its own **Validation Bench**, reports the **$1 Base review caught
  69.8% of severe and critical bugs**. The harness-relevant distinctions: a bad comment
  costs an agent more than a human (*"An agent might dutifully rewrite working code"*), so a
  reviewer is scored on **precision** (was the suggestion worth acting on), **recall** (turn
  reasoning down to get an $8 review to 50 cents and which bugs slip through) and
  **independence** (*"Will a second agent catch the mistake the first one made?"*); the
  reviewer wired back into the coding agent shipped as **Grep Loop** (flag -> agent pushes a
  fix -> reviewer checks again); chapters on pricing and auto-merge (58:51) and software
  factories (1:15:21). Vendor-run benchmark, single-vendor claims, no independent control.
  Row's question answered: the productised pattern is **review-as-a-loop with precision,
  recall and independence columns**, and the cost model is the unit of the comment.
  `HARNESS-NEWS-2026-12-25.md` §8.
- **2026-12-26 — Simon Willison: read, moved, still no instrument — but a testable claim about
  rule accumulation.** In-window: *"Quoting Sholto Douglas, Anthropic"*
  (**2026-12-26T05:10:47Z**, a quote post, 5.6 = the model discussed in 12-22's Claude 5.6
  post): *"5.6 is spiky - it is the smartest model available, but it is also too paranoid
  about rules, laws and guardrails. This obsession is the single greatest thing holding back
  our internal productivity (see pic 2) - we are making progress, but haven't fixed the issue
  yet. To get the most out of it, you need to regularly clean out the rules it makes for
  itself, and get it to check that it isn't over-complying with some random constraint you
  mentioned in passing."* Also the 12-25 link items read yesterday (Day 24/25). No test, gold
  case, control or measurement; the row's question (*any new instrument?*) answered **no
  instrument** for the eleventh scan running. The claim is testable here: a model writes
  rules for itself and over-complies with a constraint mentioned in passing, so instruction
  files need periodic pruning — the same direction as gstack #5889 on 12-26 (54,797 -> 4,703
  bytes) and our own 596-line / 42,727-byte `AGENTS.md`. `HARNESS-NEWS-2026-12-26.md` §8.
- **2026-12-26 — Kent Beck: read, moved, no measurement.** *"Genie Session Recap: Using
  Google's Antigravity to Search for Beauty"* (**2026-12-22**, video + transcript; Google
  Antigravity sponsored the newsletter for December, disclosed): a full day of augmented
  development left him *"drained. Numb."*; *"Other times you spend hours arguing with it—
  'Do the thing.' 'I did the thing.' 'No, you didn't.'—over something you could have written
  by hand in five minutes"*; *"More and more, we're being asked to give up our human needs so
  the genie can get its needs met. What would our tools look like if the genie adapted to
  human needs, instead of the other way around?"* The session (~300 attendees) used
  Antigravity on his sixth iteration of a Rust B+ tree (one-shotted with Gemini Neon, tuned
  against the standard library's BTreeMap) to hunt beauty and ugliness: quarantining unsafe
  raw-pointer math into one node module, cache-line packing, fast-path leaf insertions that
  skip parent tracking 19 of 20 times, a 5-word `RawCursor` wrapped by thin permission
  types; asked *"What's the ugliest code left in this codebase?"* and it named nested inline
  drop-guard soup in `drop_nodes`/`clone_tree`, replaced by two primitives and pushed. No
  numbers, no control, one session, sponsored. Row's question (*is "augmented coding"
  producing a measurable practice?*) answered **not yet**; the two practices worth copying
  are the false-completion claim to check for ("I did the thing" / "No, you didn't") and
  asking the agent to rank ugliness instead of lecturing it on aesthetics.
  `HARNESS-NEWS-2026-12-26.md` §8.
- **2026-12-27 — Armin Ronacher: read, moved, no instrument.** *"Endings and Beginnings"*
  (**2026-12-27**, lucumr.pocoo.org, read in full) is a year retrospective on the row's
  checkability question without a new check. Claims: he was *"very wrong"* in January that
  models had peaked; the human is no longer the bottleneck — **"our inefficient systems"**
  are (*"it takes us minutes to verify instead of milliseconds where we want to land"*);
  languages and tooling are being built for agents — **Blood is 1.5 million lines written in
  two months**, compiler output *"minimal and largely human unreadable but perfect for an
  agent to work with"*, docs *"hill climbed"* for agents; some projects are *"impenetrable to
  people who do not use those tools"* and their own creators cannot contribute without agents
  because *"script runners, makefiles and build setups are no longer maintained or might not
  even exist"*; in three months he built a Python, a JS (djs), several languages, router
  firmware, an OS on an old iPhone and an agent on a CarPlay adapter, yet his answer to what
  moved the needle is **Pi and Roam** (*"there is not much of an audience"* for the rest). No
  numbers beyond two sizes, no control. What transfers: the checkability risk is that the
  build/run surface itself stops being human-readable, so a record outside the agent's
  reachable toolchain (our `notes/` + git history) is the part that stays auditable. The
  row's question stays on `08`/`15`'s oracle reading. `HARNESS-NEWS-2026-12-27.md` §10.
- **2026-12-27 — Simon Willison: read, moved, still no instrument.** In-window: *"Endings
  and Beginnings"* (**2026-12-27T11:54:04Z**, a link to Ronacher's essay, read primary
  above); *"Publishing Git repos with a static site generator"* (**12:25:25Z**, link to Alex
  Chan moving public projects off GitHub via Git's dumb protocol and static hosting — no
  test, gold case, control or measurement); *"You Can't Force People to Fix Things: An
  Interview with Colin Percival"* (**10:05:56Z**, an HN link, tags technical-debt /
  coding-agents). The row's question (*any new instrument?*) is answered **no instrument**
  for the twelfth scan running. `HARNESS-NEWS-2026-12-27.md` §8.
- **2026-12-28 — Simon Willison: checked, nothing in window, no instrument.** The feed's
  newest entry is still 2026-12-27T12:25:25Z ("Publishing Git repos with a static site
  generator"), with 11:54:04Z ("Endings and Beginnings") and 10:05:56Z (Colin Percival
  interview) below it, all read on 12-27; nothing after the window start 16:15Z. Row's
  question answered **no instrument** for the thirteenth scan running.
  `HARNESS-NEWS-2026-12-28.md` §8.
- **2026-12-28 — Kent Beck: read, moved, no claim readable.** The newsletter feed shows a new
  post, "Human Need: Economics OrXX Through Humanity" (**2026-12-28T15:42:30Z**); the page
  fetched (200) but its body is script-rendered/paywalled and no text was extracted, so no
  claim is attributed and the row's question (*is "augmented coding" producing a measurable
  practice?*) gains nothing measurable from this post. Earlier Beck findings stand (`12-14`,
  `12-22`, `12-26`). `HARNESS-NEWS-2026-12-28.md` §8.
- **2026-12-29 — Simon Willison: checked, nothing in window, no instrument.** Newest entries are
  still 2026-12-27T12:25:25Z ("Publishing Git repos with a static site generator"), 11:54:04Z
  ("Endings and Beginnings") and 10:05:56Z (Colin Percival interview), all read 12-27/28; no
  entry after 16:15Z 12-28. Row's question answered **no instrument** for the fourteenth scan
  running. `HARNESS-NEWS-2026-12-29.md` §8.
- **2026-12-29 — Marty Cagan: read, moved (post dated 2026-12-26), and the distinction
  sharpens.** "2027 - The Year of the Product Model": AI exposes that *"the ability to build
  stops being the constraint"*; the CEO question is now *"how do we figure out a solution that
  will generate the outcome we need?"*; and he corrects the earlier output-vs-outcome framing -
  *"the debate between the project and product models was framed as outcomes versus output ...
  this was never the real trade-off, since you can't get outcomes without output. The real
  trade-off is between predictability and outcomes."* Evidence named as cases (Palantir's
  product-model embedding in professional services; Bending Spoons buying mature products and
  installing smaller empowered teams); no control, no numbers. Applies here: our `PLAN.json`
  measures output and predictability; the open PM-axis question is whether any output is judged
  by an outcome rather than by a gate. `HARNESS-NEWS-2026-12-29.md` §8.
- **2026-12-30 — Simon Willison: read, moved, still no instrument.** In-window: *"Jarvis"*
  (**2026-12-30T01:28:11Z**, a note), OpenAI's Skydive voice-controlling Bambu Studio on his Mac
  to model and print a described 3D object — a tool boundary moving, not a harness measurement;
  plus two quote posts (Helen Toner 12:44Z, Amos Wenger 01:19Z) and *"Datasette video advent
  calendar retrospective"* (2026-12-29T20:24:35Z). No test, gold case, control or comparison;
  row answered **no instrument** for the fifteenth scan. `HARNESS-NEWS-2026-12-30.md` §7.
- **2026-12-30 — Gergely Orosz: read, moved in window, no harness claim.** *"Creating your own
  luck in the tech industry with swyx"* (**Dec 30, 2026**, 1h32m, co-published with
  Latent.Space, posted 16:11:37Z): swyx on learning in public, software engineering at 30, betting
  early on AI engineering, passing up Anthropic and Vercel. No dollar-per-outcome figure and no
  harness measurement; the in-window episode is a career conversation, so the row's question
  (*what are teams actually paying for, in harness terms*) gets **no new claim**. Sponsors in the
  free part name Anthropic/NYT/Harvey/Cognition as turbopuffer customers; no control or number.
  `HARNESS-NEWS-2026-12-30.md` §7.
- **2026-12-31 — swyx / Latent Space: read, moved in window, no harness measurement.** In-window:
  *"How AI Agents are Transforming Healthcare | Dhruv Parthasarathy, Commure"*
  (**2026-12-30T22:45Z**, show notes) — agents write and send **70%** of insurance appeals, the
  voice on an insurer call is sometimes another AI agent, and two agents negotiate a claim where
  each side's incentive is to understate the other's work (vendor interview, self-reported,
  unaudited; one company in one billing system); and *"[AINews] Alibaba ships the #3 Image model
  (and the #1 TTS model)"* (**2026-12-31T06:33Z**, a model roundup). Row's question (*which
  harness patterns are being productised?*) answered: agent-mediated institutional negotiation,
  no measurement. `HARNESS-NEWS-2026-12-31.md` §7.
- **2026-12-31 — Kent Beck: read, moved (post dated 2026-12-30T15:43Z, before window start; not
  read before), no claim.** "Human Need: Connection" (free): an autistic person's reflection —
  *"my ability to create value is mostly gated by my ability to connect with people"*. No
  numbers, no test, no control, nothing on augmented coding; row's question (*is "augmented
  coding" producing a measurable practice?*) gains nothing measurable. Earlier findings
  (12-14, 12-22, 12-26, 12-28) stand. `HARNESS-NEWS-2026-12-31.md` §7.
- **2027-01-01 — Armin Ronacher: read, moved (new post 2027-01-01), and the row's question is
  answered with error messages as the oracle.** "Agents Don't Hallucinate"
  (`lucumr.pocoo.org/2027/1/1/agents-dont-hallucinate/`): a model given only a toy-language
  binary compiler runs `--help`, dumps strings/symbols (the posted run embedded the standard
  library source), probes token positions in a script and groups errors, and after **about five
  minutes** writes an example program and preliminary documentation; a second session (Claude
  Opus 5.6 in pi) writes programs from the doc and fixes it where wrong (unit literal `()`
  works). DeepSeek V4.1 Flash does the same in about the same time by a different trajectory,
  and so does the run with the stdlib encoded and no doc strings. His claim: in a loop
  hallucinations are wasted tokens, and what keeps output checkable is the pushback — *"Good
  interpreters, validators for strict file formats and increasingly formal verification systems
  like Lean"*, *"What survives is what nothing pushed back on"*, and tool errors as progressive
  disclosure. No control, gold set or cost; a session demonstration. Applies here: the failing
  acceptance command's stderr is our oracle, and `harness-compare.py`'s assisted arm is the
  measured version. `HARNESS-NEWS-2027-01-01.md` §7, §2.13.
- **2027-01-01 — Simon Willison: read, moved, still no instrument.** In-window: "unkernel"
  (**2026-12-31T23:47:39Z**) — a Linux kernel compiled to WebAssembly (Pooya Parsa), smaller
  than v86 because syscalls are handled by the kernel running as native WASM; `uv run --with
  unkernel-rs` gives `Linux unkernel 7.3.4+ ... aarch64`; used by `computerplease` inside
  Cloudflare Durable Objects — a **sandbox substrate**, not a check; "Grok 5 and River-1-Base"
  (**23:33:36Z**) gives model numbers only (Grok 5 1.8T-parameter looped transformer, closed
  beta; River-1-Base 2.66T open weight, 52.8B active, 1M context, ~1.38M GB300 GPU-hours,
  ~$7.5M); "Quoting Ben Collins" (**2027-01-01T01:39:12Z**) is a quote post whose body did not
  extract. No test, gold case, control or measured comparison; row's question answered **no
  instrument** for the sixteenth scan running. `HARNESS-NEWS-2027-01-01.md` §7.
