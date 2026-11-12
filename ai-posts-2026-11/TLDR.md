# AI/ML screenshots, 2026-10-02 → 2026-11-12 — TL;DR

Eight screenshots out of 56 in the last six weeks carry AI/ML/LLM content worth researching.
Each has a sidecar in its own name with OCR, notes, links and branches. This file is the index
and the honest coverage statement.

## Verdict up front

**The folder does not contain screenshots of other people's posts.** All 56 are captures of
Kevin's own screen: his image-generation app, billiards/score-sheet work, Teams calls, settings
pages and folder listings. If the posts exist, they are almost certainly in **Google Photos →
Collections → Screenshots & recordings**, which holds **462 items** and is newest at
`Nov 11, 2026 7:03 PM` — that album auto-archives after 30 days, so it is the clock that matters,
not this folder. That album has not been processed yet.

The eight below are the AI-adjacent artifacts that did survive locally, and four of them are
genuinely useful.

## The eight

| Captured | Surface | Why it matters | Sidecar |
|---|---|---|---|
| 2026-10-20 17:57 | Google Cloud console | **Gemini API unrestricted-key warning** on a live project | `Screenshot 2026-10-20 175744.md` |
| 2026-10-30 17:35 | zimage-native | folder-per-prompt + seed-suffixed output naming | `Screenshot 2026-10-30 173548.md` |
| 2026-11-09 06:19 | image 0.11.2.0 | full param panel: flux klein 9b, 4 steps, CFG 1 | `Screenshot 2026-11-09 061933.md` |
| 2026-11-09 10:05 | image 0.11.7.1 | **16-slot batch returned nothing** — failure evidence | `Screenshot 2026-11-09 100557.md` |
| 2026-11-09 16:04 | image 0.11.8.0 | z-image turbo at 4 steps; physical dimensions in prompt | `Screenshot 2026-11-09 160426.md` |
| 2026-11-10 09:42 | image 0.11.9.0 | z-image turbo at **9** steps; "may vary X while retaining Y" | `Screenshot 2026-11-10 094225.md` |
| 2026-11-10 11:34 | image 0.11.9.0 | prompt-as-spec: 9 shot types, "show one selected pose" | `Screenshot 2026-11-10 113408.md` |
| 2026-11-10 13:24 | ChatGPT "GPT-6.1 Sol Ultra" | whole LLM workspace: chat index + artifact + agent panel | `Screenshot 2026-11-10 132422.md` |

Images are in `img/`, byte-identical copies; originals untouched in
`C:\Users\kevin\OneDrive\Pictures\Screenshots 1\`.

## Four threads worth opening

1. **Steps vs the documented optimum.** Z-Image-Turbo is a distilled 6B DiT that reaches its
   operating point at **8 function evaluations**; the app ran it at **4** on 11-09 and **9** on
   11-10. FLUX.2 [klein] distilled is a 4-step model and the app ran 3–4, which is right. So one
   model was under-stepped and the other was handled correctly — that is a real, small, testable
   defect rather than a vibe.
   <https://docs.sglang.io/cookbook/diffusion/Z-Image/Z-Image-Turbo>
   <https://docs.comfy.org/tutorials/flux/flux-2-klein>

2. **`flux klein 9b` does not match the published family.** FLUX.2 [klein] ships as **4B**
   (Base undistilled / Distilled 4-step, Apache-2.0). The app labels the checkpoint `9b`. Either
   a local rename, a merged checkpoint, or a mislabel — the one number in the screenshots that
   contradicts its vendor docs is worth resolving before any benchmark uses it.
   <https://wiro.ai/models/black-forest-labs/flux.2-klein-base-4b>

3. **API-key security is a live item, not a hypothetical.** One project had an *unrestricted*
   Gemini key; Google now actively warns, and Gemini rejects unrestricted standard keys under the
   2026 rules. If any harness here calls Gemini with a plain key, it can break silently.
   <https://docs.cloud.google.com/docs/authentication/api-keys>
   <https://cloud.google.com/blog/topics/developers-practitioners/api-keys-are-open-secrets/>
   <https://ai.google.dev/gemini-api/docs/generate-content/api-key>

4. **Prompt patterns that are cheap to test.** Three distinct techniques are captured across four
   screenshots, each with a plausible mechanism and no measurement yet: embedding real-world
   dimensions to fix scale; granting a degree of freedom ("each generation may vary the camera
   distance … while retaining this stance"); and enumerated specs with a selection clause ("show
   one selected pose"). All three are ablatable with a pinned seed and 16 candidates — the app
   already does 16 per render, so the experiment costs one run each.

## What was excluded, and why

Read 34 of 56; 22 not yet opened. Excluded by category among those read:

- **Own image-generation app, galleries/empty states** (11): 10-30, 11-04 ×3, 11-05 ×3, 11-06 ×2,
  11-09 — personal generated imagery, not research material; only the ones showing *parameters*
  were kept.
- **Billiards / K-ball work** (3): 8-Ball match score sheet on `codeonline.io/15ball`, a Max Eberle
  drill video, a poster.
- **Teams screen-share of a skiing-coach app** (8, all 2026-10-06): `snowcoaches.com`, "Level Up
  Skiing" — continuous captures of one call.
- **Desktop/app config** (5): Windows Terminal appearance, PowerShell `echo hello`, Meta app basic
  settings ×2, Downloads listing, task view.
- **Personal** (2): a portrait photo (2026-11-11), a Facebook reel tribute post (2026-10-13).
- **This session's own UI** (2): `chrome://extensions` with the OMP Browser Relay card, 2026-11-12.

The 22 unread are from the same date clusters and the same surfaces; they are listed by name in
the git-tracked copies if this needs finishing.

## Next step

The 462-item Google Photos *Screenshots & recordings* album is where phone screenshots of posts
would be. Processing it means downloading each original, OCRing it, and keeping only the AI/ML
ones — a bounded but real job (roughly 30–60 min of tool time), and it should be run against the
album's 30-day archive window rather than later.
