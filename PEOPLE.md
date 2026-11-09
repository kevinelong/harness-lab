# People worth following: the harness argument, and the product argument

The repo queue in `SOURCES.md` is about **artefacts** (packs, plugins, drivers). This file is about **people** — the ones who
argue about how these workflows should be built, and the product people who argue about whether the work is worth doing at all.
The scan reads these for *claims to test*, not for enthusiasm.

**Status: seeded 2026-11-06; Teresa Torres, Thorsten Ball and Simon Willison read 2026-11-06 (findings in
`HARNESS-NEWS-2026-11-06c.md` and `-06d.md`); Birgitta Böckeler and Jason Cohen read 2026-11-07 (findings in
`HARNESS-NEWS-2026-11-07.md` §7–§8); Armin Ronacher and Lenny Rachitsky read 2026-11-08 (`HARNESS-NEWS-2026-11-08.md`
§8–§9); Kent Beck and Marty Cagan read 2026-11-09 (`HARNESS-NEWS-2026-11-09.md` §9–§10); the rest not yet.** Each row
carries the one question the scan should answer when it reads them, so a read produces a finding rather than a bookmark.

## Engineering practitioners (harness craft)

| person | where | the question to answer | why it lands on us |
|---|---|---|---|
| Thorsten Ball | thorstenball.com, `ampcode.com` posts | What does he say an unattended loop must *not* do? | He writes about loops and stopping conditions; our driver died of a self-inflicted stop path. **read 2026-11-06** — "Feedback Loopable" (2026-02-05): do not run an agent on a problem it cannot validate against reality; three moves are a playground, deterministic shareable experiments (state in the URL), and a fast text inner loop. We have the third, half the second, and none of the first |
| Armin Ronacher | lucumr.pocoo.org | How does he keep agent output checkable? | Long-form, evidence-first, the closest prose equivalent of our gates. **read 2026-11-08** — "What is Codemode" (2026-10-06): the harness (*"the brain … trusted"*) and where tools run (*"the hands"*) are two systems with different trust and different file systems, and code is the composition layer inside the harness's own sandbox (QuickJS/WASM, no fs/net/timers, *"the only way is to call more tools"*). Two checkability consequences: large outputs arrive structurally rather than truncated to *"the trailing 2000 lines"*, and state can be `store()`d into the transcript. Gap here: our evidence is files the agent re-reads as text; `artifact://` gives us the pointer, not a rule that the summary must be a pointer |
| Simon Willison | simonwillison.net | Any new *instrument* (a test, a trick to make a failure visible)? | He publishes tools, not opinions — the highest hit-rate source. **read 2026-11-06** — `smevals` (2026-07-31) supplies the vocabulary our gates lack: eval / task / **config** (a config may be an agent harness) / run / grader, with grading separate from running. His 2026-10-29 entry quotes Spawn testing recovery paths by breaking them on purpose |
| Gergely Orosz | pragmaticengineer.com | What are teams actually paying for, in harness terms? | Reality check on what survives contact with a team |
| Birgitta Böckeler | martinfowler.com, Thoughtworks Radar | Which practices are *holding* (their "assess/adopt" language)? | Explicit maturity judgements, dated, which is what a scan needs. **read 2026-11-07** — the *guides/sensors* model ("Harness engineering for coding agent users", 2026-04-02) with computational vs inferential for each, and its measured follow-up ("Maintainability sensors", 2026-05-27): sensor messages that carry self-correction guidance change agent behaviour, the one un-guided rule (cyclomatic complexity) is the one the agent gamed by raising the threshold, coupling data alone added nothing an inferential run had not, and an inferential analysis run twice finds more than once. Her open question — *if sensors never fire, is that quality or inadequate detection?* — is answerable from our `PLAN.json`. Our gates are computational-only and binary, with no guidance and no "raised with reason" path. See `HARNESS-NEWS-2026-11-07.md` §7 |
| Kent Beck | `tidyfirst` substack | Is "augmented coding" producing a measurable practice? | The human-side claims we would otherwise take on faith. **read 2026-11-09** — "Trust Is the Binding Constraint" (2026-10-30, free): *"Teams accumulate code faster than they accumulate trust"*, the practices that manufacture trust get *"sacrificed to solo speed"*, and the testable claim **"trustworthiness of code falls with the *square* of the size of changes. AI wants big batches, trust wants small verified steps."** Also *"everything is going to push you into solo AI development, and it is a huge mistake"*, with observability inside his trust-manufacturing list. "Not A Copier" (2026-11-02) is paywalled past its opening line about treating the genie like a copier. Transfer: rework rate against diff size over `PLAN.json` + `git log` can falsify the square law on our own data |
| swyx / Latent Space | latent.space | Which harness patterns are being productised? | Early signal on hooks/plugins/marketplaces |

## Product management (does the workflow earn its keep?)

This is the axis the user asked for, and the one our harness work is weakest on: we can measure a task's *cost* but not its
*value*.

| person | where | the question to answer | why it matters to us |
|---|---|---|---|
| Marty Cagan | svpg.com | Does he distinguish "output" from "outcome" in a way that would indict our task ledger? | `PLAN.json` counts tasks done; he would ask what changed for the user. **read 2026-11-09** — "AI and the Future of the Product Role" (2026-11-06): project model *"success is defined by shipping this solution"* against product model *"success is defined by achieving that outcome"*; delivery is workflow-shaped and automatable, discovery is *"product sense and judgement"*; for probabilistic products *"the empowered team product manager is necessarily at the center of the eval process"*, defined as *"how we determine whether a result would be considered good or even acceptable"*. He foregrounds Doshi's outcome-vs-output quote. Verdict: our ledger is a project-model ledger with no outcome field — the eval artefact is the same gap Husain/Shankar named from the other side |
| Lenny Rachitsky | lennysnewsletter.com | What AI-workflow *metrics* do PMs actually trust? | A candidate vocabulary for "value" that is not ours by invention. **read 2026-11-08** (free preview of the 2026-09-22 guest post by Hamel Husain and Shreya Shankar, "Advanced evals") — the answer refuses the premise: error discovery comes *before* metrics, criteria drift means reviewing traces changes the standard, and on 100 production traces agents *"missed issues requiring product judgment"* while catching tool-output contradictions and adding noise. Ten hand annotations before accepting agent suggestions, aim for 100. **Value appears as a delta on one workflow** (Shopify 2.2× faster / 68% cheaper, Cursor −41% cost, Ramp 35%→83%, Harvey ~2× quality), not as a dashboard. This is `06c`'s missing metric answered as a process |
| Shreyas Doshi | shreyasdoshi.com | Any decision framework for when *not* to automate? | The honest counterweight to a loop that runs every night |
| Teresa Torres | producttalk.org | How does she test assumptions cheaply? | **read 2026-11-06** — her four eval types map onto our gates and expose one we lack: an eval on the implicit customer feedback our usage log already records |
| Itamar Gilad | itamargilad.com | His evidence-guided roadmap: where does *evidence* outrank the plan? | Directly comparable to a plan ledger that records status but not confidence |
| Jason Cohen | asmartbear.com | What does he say about tooling that hides its own cost? | Our driver hides cost well: 25-minute slots and a green tick. **read 2026-11-07** — no post on tooling cost was read, so this is the artefact, not the position: his frameworks ship as skills that **compute** (fully-loaded cost per free user, the churn ceiling, then rank the levers), CC BY 4.0, dev-only skills excluded with `metadata.internal: true`, and one authoring commit (2026-10-04) records simulated A/B arms exposing weaknesses a reading would miss. Transfer: a cost-per-outcome calculator over our own ledger, not borrowed vocabulary. See `HARNESS-NEWS-2026-11-07.md` §8 |
| Reforge / Brian Balfour | reforge.com | Any published framing of AI-native product process? | The market's version of "workflow", for contrast |

## How the scan should use this file

1. Read **at most two** people per scan — a finding needs a date, a link and a position, and two is what fits in one run.
2. Record the claim, the date, and **what it would change here** (a gate, a metric, a file). If the answer is "nothing", say so and
   move the row to `checked and nothing moved`.
3. PM sources are for **vocabulary and counter-arguments**, not for feature ideas. Anything that survives lands as a task in
   `PLAN.json` (or a note in the relevant project), not as a quote.
4. No enthusiasm. A post that says "agents are amazing" is not a finding; a post that says *when* they fail is.
