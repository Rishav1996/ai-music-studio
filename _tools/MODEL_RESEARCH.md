# Model Research — Video & Image Generation Candidates

Persistent research/comparison doc for `_tools/coverart/` and `_tools/videogen/`. Distinct from
[`MODELS_USED.md`](MODELS_USED.md) (a running record of what's *actually wired into* the
pipeline) — this file is candidate research: what else exists, how it compares, and why we did
or didn't pick it. No model in this file has been swapped into the pipeline as a result of this
research — it's reference material for a future decision, not a change log.

**Last updated:** 2026-07-29 (expanded via leaderboard-driven search + direct HF repo scanning,
plus a ZeroGPU quota-consumption pass) · **Window researched:** last ~6 months of Hub activity
(Feb–Jul 2026), plus a 2026-07-29 web-research pass for watermark/16:9 checks, plus a same-day
second pass that searched **top-accuracy leaderboards first** (VBench blind-vote rankings,
Artificial Analysis Video/Image Arena, LMArena Text-to-Image, GenEval, DPG-Bench) rather than
only Hub recency/popularity, to make sure the highest-accuracy models weren't missed. Every new
candidate surfaced that way was then cross-checked directly against the Hugging Face Hub API
(`hub_repo_details`/`hub_repo_search`) rather than taken on a blog's word — see Section 1.3 and
3.1 for a case where that scan directly contradicted a leaderboard claim. **A third same-day pass
fetched each Space's own `app.py`** to read its `@spaces.GPU(duration=...)` declaration — the
actual mechanism behind ZeroGPU quota consumption, which matters more than the paid-fallback $
figures for day-to-day use, since ZeroGPU is the pipeline's default, $0 access path (Section 1.1a/
1.2a). **A fourth pass (Section 1.4)** live-probed every video model's real API signature
specifically for first+last-frame conditioning support — the hard technical requirement this
pipeline's scene-chaining design depends on — which corrected an earlier verdict (LTX-2.3 was
initially marked invalid from probing the wrong Space) and surfaced a working community
alternative. **Section 1.5** captures a subsequent architecture brainstorm comparing seven
market/research consistency patterns before finalizing the pipeline design.

**How this document is organized:**
1. **Final Standardized Results** — the answer, up front: one table per video model, one for
   image models, both computed on the same standardized basis, plus each model's actual ZeroGPU
   quota consumption (1.1a/1.2a — arguably more relevant day-to-day than the paid-fallback $
   figures, since ZeroGPU is the pipeline's default path), a leaderboard-accuracy scan, a live
   FLF2V-capability verification pass (1.4), and an architecture brainstorm (1.5).
2. **Standardization Methodology & Formulas** — the exact formulas and source rates used.
3. **Step-by-Step Calculations (Audit Trail)** — every model's arithmetic shown individually, so
   each number in the final tables can be independently checked.
4. **Reference: Full Spec Comparison Tables** — the wider, non-costing spec tables (license,
   resolution, benchmarks, etc.) for models covered in this research.
5. **Methodology & Limitations** — sourcing caveats, what wasn't independently verified.

---

## 1. Final Standardized Results

**Standard basis for every number below:** a generic **180-second (3-minute) track** — the
workspace's typical target length, not any one specific track's real runtime — priced at each
model's own published per-unit rate. Formulas and full arithmetic are in Sections 2–3; this is
the output.

**Decision sequence — video first, then image:** image count isn't an independent choice — it's
`scene_count + 1` of whichever video model gets picked (Section 2.3's formula). So this document
always calculates in that order: **Step 1** ranks video models and lands on one (1.1), **Step 2**
takes that model's keyframe count as a fixed input and ranks image models against it (1.2). Image
model choice never happens first, and never happens independently of a video model decision.

### 1.1 Step 1 — Video Models @ 180s (decide this first)

| Video Model | Max Clip Duration | Scenes | Keyframes | Video $ | Image $ (Qwen-Image proxy) | **Combined $** | API Calls |
|---|---|---|---|---|---|---|---|
| **Wan 2.2 FLF2V** *(current pipeline)* | 5.1s | 36 | 37 | $9.00 | $0.74 | **$9.74** | 73 |
| **CogVideoX1.5-5B** *(new, this pass)* | 6s | 30 | 31 | not found | $0.62 | **not computable** | 61 |
| **HunyuanVideo-1.5** | 10s (native max) | 18 | 19 | $7.20 | $0.38 | **$7.58** | 37 |
| **Mochi-1** *(new, this pass)* | 5.4s | 34 | 35 | not found | $0.70 | **not computable** | 69 |
| **LTX-2.3** | ~20s | 9 | 10 | $10.80 | $0.20 | **$11.00** | 19 |
| **Open-Sora** (v2-class) | ~15s (unverified) | 12 | 13 | not found | $0.26 | **not computable** | 25 |
| **Krea Realtime Video 14B** | N/A (continuous streaming) | N/A | N/A | no per-clip billing model exists | N/A | N/A | N/A |

**Reading this table:**
- **Cheapest with a confirmed $ (if paid fallback were ever used): HunyuanVideo-1.5 ($7.58)** —
  not because its clips are longest, but because its $0.40/clip rate is *flat*, not per-second, so
  it doesn't scale with clip duration the way Wan's and LTX's per-second rates do. Ships with a
  real quality caveat (VBench-2.0 flagged it weaker on dynamic-attribute changes) and no
  first+last-frame conditioning.
- **Fewest calls / fewest continuity seams: LTX-2.3 (19 calls, 9 seams)** vs. Wan's 73 calls / 36
  seams — a 74% reduction, but LTX-2.3 costs *more* in $ despite fewer clips, since its $0.06/sec
  rate beats Wan's $0.05/sec by more than the call-count savings offset (see Section 3.2 for the
  exact math).
- **Current pipeline (Wan 2.2 FLF2V, $9.74)** sits in the middle — not cheapest, not fewest calls,
  but the only model here built for first+last-frame conditioning, which is the actual continuity
  mechanism the chained-scene design depends on.
- **Mochi-1 and CogVideoX1.5-5B are new this pass, sourced by chasing benchmark/adoption
  leaderboards rather than Hub recency** (see Section 1.3) — both are confirmed real, Apache-2.0-
  family, well-adopted (Mochi-1: 390.8K downloads/1,338 likes; CogVideoX1.5-5B: 186.8K
  downloads/71 likes, confirmed via direct HF `hub_repo_details` calls). **Neither has confirmed
  first+last-frame conditioning** (Mochi-1 is T2V-first; CogVideoX1.5-5B's I2V variant is
  single-image, not start+end-frame) — same continuity gap as HunyuanVideo-1.5 — and **neither has
  a confirmed fal.ai $ rate**, so their $ columns are honestly left uncomputable rather than
  guessed. They're documented for benchmark/adoption completeness, not proposed as a swap-in.
- **Open-Sora and Krea Realtime are not decision-ready** — Open-Sora has no published $ rate and
  unverified specs; Krea Realtime's continuous-streaming architecture doesn't map to the
  per-clip formula at all. Both need a direct API test before they could be compared on $.

**Step 1 output → input to Step 2:** this document carries forward **Wan 2.2 FLF2V's keyframe
count (37 images)** into Section 1.2, because it's the pipeline's current, already-in-use video
model — its first+last-frame conditioning is a real continuity capability, not just a cost line,
so HunyuanVideo-1.5's lower $ in the table above doesn't automatically override it. **If a
different video model from 1.1 is adopted instead, Section 1.2's every cost must be recalculated
against that model's own keyframe count** (e.g. LTX-2.3 → 10 images, not 37) using the same
`keyframe_count × image_rate` formula from Section 2.3 — the image ranking below is not
model-agnostic, it's conditioned on the Step 1 choice.

### 1.1a ZeroGPU Quota Consumption — Step 1 (the pipeline's actual default cost)

The $ figures above are paid-fallback *exposure*, not what the pipeline spends by default — the
default path is ZeroGPU, which is free but quota-limited (PRO: 25 min/day = 1,500 GPU-seconds/day;
Free: ~3–5 min/day). **Quota is charged for actual execution time, not the declared `duration=`
value** — the declared duration is a scheduling ceiling/ok-to-queue check, confirmed via Hugging
Face's own ZeroGPU quota documentation. This pass fetched each Space's live `app.py` to read that
declared ceiling directly, since it's the best available upper-bound proxy where real median
execution-time telemetry isn't published:

| Video Model | Space | Declared `duration=` Ceiling/Call | Max ZeroGPU-sec for 180s Track | Equivalent PRO-quota days (video only, 25 min/day) |
|---|---|---|---|---|
| **Wan 2.2 FLF2V** *(current pipeline)* | `multimodalart/wan-2-2-first-last-frame` | **120s** (confirmed via live `app.py` fetch) | `120 × 36 scenes = 4,320s` (72.0 min) | **2.9 days** |
| **HunyuanVideo-1.5** | `multimodalart/Hunyuan-Video-1-5` | **120s** (confirmed via live `app.py` fetch) | `120 × 18 scenes = 2,160s` (36.0 min) | **1.4 days** |
| **LTX-2.3** | `Lightricks/LTX-2-3` | **75s** (confirmed via live `app.py` fetch) | `75 × 9 scenes = 675s` (11.25 min) | **0.45 days** |
| **Mochi-1, CogVideoX1.5-5B, Open-Sora** | — | Not confirmed this pass — `app.py` not fetched for these | Not computable | Not computable |
| **Krea Realtime Video 14B** | `multimodalart/krea-realtime-video` | **N/A — not a ZeroGPU Space at all.** A live fetch of its `app.py` found a FastAPI app that proxies over WebSocket to the **paid fal.ai API**, not a `@spaces.GPU`-decorated function. This corrects the earlier "ZeroGPU/Space Access: Yes" note for this model (Section 4.1) — using it doesn't draw from *your* ZeroGPU quota at all, it goes through fal.ai's paid infrastructure regardless. | N/A | N/A |

**Reading this table:** at the declared-ceiling upper bound, generating one 180-second track's
video with the **current pipeline model (Wan 2.2 FLF2V) alone would need ~2.9 days** of a PRO
account's full daily ZeroGPU quota, spent on nothing else — this is the concrete number behind
`AGENTS.md`'s existing "one track's video may span multiple days, this is expected" note (Rule
11), not just a qualitative hypothesis anymore. LTX-2.3's 9-scene chunking would cut that to
under half a day, on top of the dollar-cost trade-off already covered in Section 1.1. **Actual
consumption is typically below the ceiling** (real inference time, not the declared max), so
these are conservative worst-case figures, not measured averages — no real per-call telemetry
from this workspace's own runs exists to tighten them further (see Section 6).

### 1.2 Step 2 — Image Models (downstream of the Step 1 choice)

Filtered to models with **confirmed** native non-square output (a real `width`/`height` or
`aspect_ratio` parameter — not a "generate square, crop after" workaround). Costed for the
**37-image set fixed by Step 1** (cover art + 36 keyframes, Wan 2.2 FLF2V's own chunking from
Section 1.1) — not an independently chosen basket size.

| Image Model | Confirmed 16:9 Resolution | Rate | Cost (37 images) | License | Confirmed Benchmark |
|---|---|---|---|---|---|
| **HiDream-O1-Image** *(new, this pass)* | **2048×1152** (highest of any candidate here) | not found | **not computable** | **MIT** | **GenEval 0.90, DPG-Bench 89.83** — both beat every other model in this document, including this table's prior #1 (see note below) |
| **Qwen-Image** | 1664×928 | $0.02/MP | **$0.74** | Apache 2.0 | DPG-Bench 88.32 (beats FLUX.1's 83.84), #1 AI Arena |
| **FLUX.2 [dev]** | ~1536×896 | $0.03/MP (pro tier) | **$1.11** | "Other" (gated, non-commercial-ish) | None confirmed |
| **FLUX.1 Krea [dev]** *(current pipeline)* | Not yet requested (crops from 1024×1024 today; `width`/`height` params confirmed present) | $0.06/image (fal Krea proxy) | **$2.22** | Non-commercial (BFL dev license) | None confirmed |
| **Sana** *(new, this pass)* | 2688×1536 (2K variant) | not found | **not computable** | "Other" — HF-confirmed ambiguous (reports of NSCL v2-custom / CC BY-NC-SA 4.0 depending on variant) | Vendor claims beat PixArt-Σ on GenEval/DPG-Bench; no independently-confirmed number found |
| **Z-Image** | 1600×896 | Not priced (no fal.ai rate found) | not computable | Apache 2.0 | None confirmed |

**Recommendation, updated this pass: HiDream-O1-Image.** It beats every other model in this
document on the two benchmarks this document already treats as authoritative (GenEval, DPG-Bench —
Qwen-Image's own case for being "the strongest overall pick" rested on a DPG-Bench win), carries
the most permissive license found anywhere in this file (MIT — no revenue cap, more permissive
even than Apache 2.0), and has the highest confirmed native-16:9 resolution of any candidate
(2048×1152, vs. Qwen-Image's 1664×928). Confirmed real via direct HF lookup: `HiDream-ai/HiDream-O1-Image`
(62.0K downloads, 514 likes, MIT license tag) with a live official Space
(`HiDream-ai/HiDream-O1-Image`, 140 likes). **The one open gap:** no fal.ai paid-fallback $ rate
was found for it in this research, unlike Qwen-Image's clean, confirmed $0.02/MP. Since ZeroGPU
is the $0 default access path for *every* model in this document anyway, that gap only matters if
paid fallback is ever actually needed — for that specific scenario, **Qwen-Image remains the
safer pick** (confirmed price, confirmed benchmark, Apache 2.0). Both are worth keeping live as
candidates rather than picking one and dropping the other.

**Separate, no-switch-required finding:** the current model, FLUX.1 Krea [dev], already exposes
`width`/`height` as real parameters on its `/infer` endpoint (confirmed via our own `--probe-api`
run, recorded in `MODELS_USED.md`). The pipeline currently requests 1024×1024 and PIL-crops to
16:9 afterward (`to_16x9()` in `generate_cover.py` / `generate_keyframes.py`). Requesting e.g.
1664×936 directly — without switching models — may make that crop step unnecessary. Not
independently re-tested this pass; flagged as a free, low-risk thing to verify with one live call
before touching anything else.

### 1.2a ZeroGPU Quota Consumption — Step 2 (the pipeline's actual default cost)

Same method as 1.1a, applied to the Step-1-fixed 37-image basket:

| Image Model | Space | Declared `duration=` Ceiling/Call | Max ZeroGPU-sec for 37 Images | Equivalent PRO-quota days (images only, 25 min/day) |
|---|---|---|---|---|
| **FLUX.1 Krea [dev]** *(current pipeline)* | `mcp-tools/FLUX.1-Krea-dev` | **25s** (confirmed via live `app.py` fetch) | `25 × 37 = 925s` (15.4 min) | **0.62 days** |
| **Qwen-Image** | `mcp-tools/Qwen-Image` | **40s** (confirmed via live `app.py` fetch) | `40 × 37 = 1,480s` (24.7 min) | **0.99 days — nearly an entire day's PRO quota for cover art + keyframes alone** |
| **PixArt-Sigma** | `PixArt-alpha/PixArt-Sigma` | **120s** (confirmed via live `app.py` fetch) | `120 × 37 = 4,440s` (74.0 min) | **2.96 days** — on top of its already-flagged degraded fal-ai paid availability and unconfirmed 16:9 support |
| **Z-Image** | `mcp-tools/Z-Image-Turbo` | `@spaces.GPU` present with **no explicit `duration=`** — likely a platform default (commonly ~60s, not independently confirmed this pass) | ~`60 × 37 = 2,220s` (37.0 min, **estimated, not confirmed**) | ~**1.48 days (estimated)** |
| **HiDream-O1-Image** | `HiDream-ai/HiDream-O1-Image` | **Unclear.** A live `app.py` fetch found a Gradio UI that "communicates with an external API" rather than a `@spaces.GPU`-decorated local inference function — meaning this specific Space **may not draw from your own ZeroGPU quota the way the others do**, or may itself be routing to a paid backend. Not resolved this pass — verify directly before relying on it as a free-tier option. | Not computable | Not computable |
| **FLUX.2 [dev], Sana** | — | Not confirmed this pass — `app.py` not fetched for these | Not computable | Not computable |

**Combined total for the current pipeline** (Wan 2.2 FLF2V video + FLUX.1 Krea-dev images, both
confirmed real `@spaces.GPU` functions this pass): `4,320s + 925s = 5,245s` (**87.4 minutes**) at
the declared-ceiling upper bound for one 180-second track — **about 3.5 days of a PRO account's
full daily ZeroGPU quota**, spent on nothing else. This is the single most concrete number in
this document for "how long will one track actually take," and it directly explains why
`AGENTS.md` Rule 11 already treats multi-day generation as expected rather than an error.

**Important caveat on HiDream-O1-Image specifically:** the strong benchmark/license case for it
in Section 1.2 assumed it would be as free-by-default as every other candidate via ZeroGPU. This
pass's `app.py` fetch complicates that assumption — its official Space doesn't show the same
`@spaces.GPU` pattern the other Spaces do. Before treating HiDream-O1-Image as a real ZeroGPU-free
alternative to Qwen-Image or Krea-dev, this needs a direct resolution (e.g. checking whether a
different, community-mirrored Space wraps it in a standard `@spaces.GPU` function instead).

### 1.3 Top-Accuracy Leaderboard Scan (context — none of these are viable for this pipeline)

This pass specifically searched blind-vote/benchmark leaderboards first (rather than only Hub
recency) to make sure the *highest-accuracy* models weren't being missed by only looking at what's
already on Hugging Face. Reading the actual leaderboards surfaces a hard pattern: **the very top
of both leaderboards is dominated by closed, proprietary, API-only products that never expose
downloadable weights** — none of them fit this pipeline's Rule 11 access order (HF MCP → token
script fallback → one paid Inference Providers call → stop and wait), because there is no
self-hostable or ZeroGPU-hostable path for any of them at all, only a metered proprietary API with
no free tier resembling ZeroGPU's daily quota. They're documented here for accuracy-context only.

**Video — closed, not viable:**
| Model | Publisher | Reported Score | Source | Why not viable here |
|---|---|---|---|---|
| **Kling 3.0 / Kling v3** | Kuaishou | Reported inconsistently across sources — 1934 Elo on one VBench-derived blind-vote leaderboard, 1247 Elo on another differently-scaled one; **flagged as a scale inconsistency, not resolved in this pass** | llm-stats.com VBench-derived leaderboard | Closed API only, no downloadable weights, no free/self-host tier |
| **Seedance 2.0** (ByteDance/Dreamina) | ByteDance | ~1268–1346 Elo depending on config (with/without audio, resolution); "suspended global launch" per one source | Artificial Analysis Video Arena | Closed API only, no downloadable weights |
| **Gemini Omni Flash** (Google) | Google | Leads AA arena without audio: Elo 1325–1375 depending on snapshot | Artificial Analysis Video Arena | Closed Google API only, no downloadable weights |

**Image — closed, not viable:**
| Model | Publisher | Reported Score | Source | Why not viable here |
|---|---|---|---|---|
| **GPT Image 2 (high/medium)** | OpenAI | #1 on both AA and LMArena Text-to-Image arenas: Elo 1339–1360 | Artificial Analysis / LMArena Image Arena | Closed, ChatGPT/API-only, no downloadable weights |
| **Nano Banana Pro** | Google (Gemini) | Cited as a top-tier alternative alongside FLUX.2/Midjourney | Artificial Analysis Image Arena coverage | Closed Google API only — note: this workspace's own tracks 01–05 used the *prior* "Nano Banana" (Gemini) for cover art, per `CLAUDE.md`'s historical note, before moving to open-weight Hugging Face models |
| **Midjourney V8.1** | Midjourney | Cited among top alternatives | Artificial Analysis Image Arena coverage | Closed, Discord/web-only, no traditional API at all |
| **Reve 2.1** | Reve | Elo 1301 | LMArena Text-to-Image | Closed, hosted-only product, no open weights found |
| **MAI-Image-2.5** | Microsoft | Elo 1270 | LMArena Text-to-Image | Closed Microsoft product |

**A case study in why "expand the search" needs HF-repo cross-checking, not just leaderboard
text:** the video leaderboard scan's #1-or-#2 result on multiple sources was **HappyHorse-1.0**
(Alibaba), reported at Elo 1361 (T2V)/1398 (I2V) on one VBench-derived leaderboard and Elo
1286–1357 on Artificial Analysis, with blog coverage claiming "Apache 2.0, open-source." A direct
Hugging Face lookup this pass (`hub_repo_details` on `happyhorse-ai/happyhorse-1.0`) returned
**"Could not find repo... as model, dataset, or space"** — the repo doesn't exist on the Hub as of
2026-07-29, matching several third-party blog posts' own conclusion that the weights aren't
actually publicly downloadable despite the "open-source" framing. Top leaderboard placement is
not the same claim as viability — this document only promotes a model past this section once its
HF presence (license tag, downloads, a real Space) is independently confirmed, not just claimed.

### 1.4 FLF2V-Capability Live Verification Pass (2026-07-29, continued session)

Every video model's actual conditioning capability was live-probed (`gradio_client.view_api()`
against the real Space, not secondary-source claims) specifically to check first+last-frame
support — the hard technical requirement this pipeline's scene-chaining design depends on
(scene N's clip must end on exactly the pixels scene N+1's clip starts from). This is a stricter,
more decisive filter than cost or "not yet integrated" — a model without this capability can't
deliver the continuity guarantee at all, regardless of how cheap or well-adopted it is.

**Confirmed valid (real first+last-frame conditioning, live Space, tested API):**
- **Wan 2.2 FLF2V** (`multimodalart/wan-2-2-first-last-frame`) — `predict(start_image_pil,
  end_image_pil, ...)`. Production-tested in this pipeline already.
- **LTX-2.3 — but only via a specific community Space, not the official one.**
  `Lightricks/LTX-2-3` (the official demo) has **no** end-frame parameter — its real
  `/generate_video` signature is `predict(input_image, prompt, duration, ...)`, single image only.
  **`linoyts/LTX-2-3-First-Last-Frame`** (a third-party community port) does have it, confirmed via
  live probe: `predict(first_image, last_image, input_audio, prompt, duration, enhance_prompt,
  seed, randomize_seed, height, width, api_name="/generate_video")`. Further confirmed via a live
  `app.py` fetch: duration range **1.0–10.0s** (`gr.Slider(minimum=1.0, maximum=10.0, step=0.1)`),
  `@spaces.GPU(duration=75)` — a **fixed** 75s ceiling, not dynamic like FLUX.2-dev's — and
  `input_audio` is optional despite `view_api()` listing it as required (the app code handles
  `None` fine, video-only generation works). **No `negative_prompt` parameter on this endpoint** —
  unlike Wan, this loses the second-layer faceless-enforcement defense if used for video. Caveat:
  third-party/community-maintained, not Lightricks' own — no production history in this pipeline
  yet, unlike Wan's Space. **Not yet actually generation-tested end-to-end** — spec was prepared
  (reusing *The Gambler's Proof*'s existing `keyframe_00.png`/`keyframe_01.png` and scene 0's real
  prompt/duration for a controlled comparison against the already-existing Wan clip) but the real
  call is pending explicit go-ahead, per this workspace's per-action GPU-spend rule.

**Confirmed invalid or unresolved (checked this pass, not just assumed):**
- **HunyuanVideo-1.5** (`multimodalart/Hunyuan-Video-1-5`) — confirmed single-image only:
  `predict(input_image, prompt, length, steps, shift, seed, guidance, do_rewrite, ...)`. No
  end-frame parameter found on this or any other community mirror checked.
- **Mochi-1** — no live public Space found (`AI-Platform/Mochi_1_Video` → `RUNTIME_ERROR`); moot
  anyway since Mochi-1 is T2V-first with no FLF2V support regardless.
- **CogVideoX1.5-5B** — no live public Space found (`orderlymirror/ttv` → `RUNTIME_ERROR`).
- **Open-Sora** — `kadirnar/Open-Sora` loads but its API schema fetch fails
  (`Internal Server Error`) — unusable/unverifiable as a Space.
- **Wan2.1-VACE** (`Wan-AI/Wan2.1-VACE-14B`/`-1.3B`) — genuinely interesting, **not a clean
  yes/no**. Confirmed via live probe of `fffiloni/Wan2.1-VACE-1.3B`: real support for **three**
  reference images at once (`src_ref_image_1`, `src_ref_image_2`, `src_ref_image_3` — actual
  multiple-image conditioning, beyond just start+end). But the same endpoint also requires
  `src_video` and `src_mask` as **required** parameters — this Space is built as a
  video-*editing* tool (VACE's reference-to-video is one of several composited tasks: R2V,
  video-to-video editing, masked editing), not a pure "N images → new video" generator. Unclear
  whether it can be coerced into working without a real pre-existing source video/mask. Flagged as
  a genuine architecture option (see Section 1.5) but not validated as directly usable yet.
- **LTX-2's raw model goes further than any Space exposes:** the underlying `diffusers` pipeline
  (`LTX2ConditionPipeline`) supports genuine **multi-keyframe** conditioning at arbitrary frame
  indices via `VideoConditionByKeyframeIndex` (pin visual state at several points across one
  continuous generation, not just start+end) — confirmed via Lightricks' own
  `ltx-core-api-guide.md`. **No Gradio Space found exposes this** — it's only reachable by writing
  custom Python against `diffusers` directly, which means self-hosting inference (a much bigger
  engineering lift than this workspace's ZeroGPU-Space-first pattern) rather than a `--probe-api`
  call away. Documented here as a real capability that exists, not a viable near-term option.

### 1.5 Architecture Brainstorm (2026-07-29, continued session)

Per explicit user request, before finalizing the pipeline architecture, seven known market/
research patterns for consistent AI-generated video were surveyed and compared against what's
confirmed available above: (1) **keyframe-chaining** (this pipeline's current design — FLF2V
models fill gaps between shared-pixel keyframes), (2) **multi-keyframe single-pass conditioning**
(one continuous generation pinned at several timestamps — LTX-2's raw `diffusers` capability above
is this, unreachable via any Space), (3) **IP-Adapter/LoRA subject-and-style locking** (a trained
embedding replaces image-conditioning for consistency, enabling parallel generation again — no
proven-good adapter found yet for this workspace's faceless aesthetic), (4) **motion-module
approaches** (AnimateDiff-style — cheap, but motion range is typically too subtle for narrative
scene changes), (5) **audio-reactive generation** (motion timing driven by the track's own beat/
energy — Wan-Dancer-14B and LTX-2's native audio-video joint generation are the researched
examples; complementary to, not a replacement for, a consistency architecture), (6) **video-to-
video restyle over a driving video** (Wan2.1-VACE's video-to-video mode is this — needs a driving
video we don't have a tool to produce yet), (7) **frame interpolation as a separate final step**
(RIFE/FILM between approved keyframes — zero hallucination risk, but no real generated motion).

**User's stated constraint, verbatim:** visual quality (physics/graphics fidelity) is
non-negotiable; reduced motion is an acceptable trade-off, quality degradation is not. Confirmed
fallback order when a generated clip shows a defect: **regenerate with a new seed first, pure
frame-interpolation (RIFE/FILM) as the last resort** — not the reverse, and not skipped.

Three finalist architectures proposed, decision pending user confirmation:
- **Approach A** — single model (Wan 2.2 FLF2V only), quality-gated per-clip review, regenerate→
  interpolate fallback. Lowest new-engineering surface, reuses only production-tested components.
- **Approach B** — same quality gate, but Step 1 can pick Wan *or* LTX-2.3 (via the community FLF2V
  Space above) per track. Cheaper/faster when LTX is chosen, at the cost of trusting a
  less-proven, third-party Space and losing the negative-prompt defense layer.
- **Approach C** — invert the default: every scene starts as pure interpolation (safe baseline),
  FLF2V generation becomes an opt-in per-scene upgrade compared against that baseline. Most
  quality-maximalist reading of the constraint, but the largest new-plumbing bill (interpolation
  becomes a first-class pipeline stage, not just an emergency fallback).

Recommendation given: **Approach A**, with B as a natural low-risk extension once A's quality gate
is proven out, and C held in reserve if A's real output quality (once tested) turns out to need it.

---

## 2. Standardization Methodology & Formulas

### 2.1 Two cost systems (don't conflate them)
- **ZeroGPU** (what the pipeline actually uses, via `_tools/hf_client.py`'s ZeroGPU-first access
  order): free, quota-based, not $-denominated. Free HF tier: ~3–5 min/day GPU time. PRO
  ($9/month): 25 min/day. $0 as long as `--allow-paid-fallback` is never passed.
- **Paid Inference Providers** (`--allow-paid-fallback`, disabled by default since 2026-07-29):
  real dollars, billed by the underlying provider (fal-ai, replicate, together, wavespeed — HF is
  a pass-through, no markup). Included monthly credit: Free tier $0.10/month, PRO $2.00/month,
  Team/Enterprise $2/seat. Everything below is **this** paid-fallback exposure, not what the
  pipeline spends by default.

### 2.2 Source rates (fal.ai, 2026 — HF's most common routing provider for these models)

| Model | Rate | Basis |
|---|---|---|
| Wan-family (Wan 2.5 proxy — no 2.2-specific rate published) | $0.05/second | Per second of output video |
| General fal.ai video endpoint (1080p) | $0.10/second | Per second of output video |
| LTX-2.3 | $0.06/sec (1080p) · $0.12/sec (1440p) · $0.24/sec (4K) | Per second, scales with resolution |
| HunyuanVideo | $0.40/video | **Flat per clip**, regardless of length up to its native 5–10s |
| Qwen-Image | $0.02/megapixel | Per image (≈1024×1024 = 1MP) |
| FLUX.2 [pro] | $0.03/megapixel | Per image |
| FLUX Kontext [pro] | $0.04/image | Flat per image |
| Krea (fal's own listing) | $0.06/image | Flat per image — fal's own Krea offering; not confirmed identical to our `mcp-tools/FLUX.1-Krea-dev` route |

*(Z-Image, Open-Sora, Mochi-1, CogVideoX1.5-5B, HiDream-O1-Image, Sana: no fal.ai $/unit rate
found in this research, even where fal.ai is listed as a live Inference Provider — left unpriced
rather than guessed. A "live" provider badge confirms a route exists, not what it charges.)*

### 2.3 Formulas

```
scene_count      = ceil(track_duration_sec ÷ max_clip_duration_sec)
keyframe_count   = scene_count + 1                    (cover art + one keyframe per scene boundary)

video_$          = track_duration_sec × rate_per_sec          [per-second-priced models]
                  = scene_count × rate_per_clip                [flat-per-clip-priced models, e.g. HunyuanVideo]

image_$          = keyframe_count × image_rate_per_unit
                    (Qwen-Image's $0.02/MP used as the cross-model comparability proxy in
                    Section 1.1/3.2, since each keyframe is ≈1MP — swapped for each model's own
                    rate in Section 1.2/3.3 when costing image models directly)

combined_$       = video_$ + image_$
total_api_calls  = scene_count + keyframe_count
```

`track_duration_sec` is fixed at **180** throughout this document (Section 1's standard). Every
number in Section 1 traces back to one of these four formulas — Section 3 shows the arithmetic
per model so each result can be checked by hand.

---

## 3. Step-by-Step Calculations (Audit Trail)

### 3.1 Video models excluded before costing (documented, not silently dropped)
- **Wan-Dancer-14B** — fundamentally generates human dancers; conflicts with the Faceless Images
  hard constraint (Rule 11/12) unless every prompt is art-directed around silhouette/back-of-figure
  framing, which undercuts the model's actual strength (beat-synced human motion). Not costed.
- **NVIDIA Cosmos3 Super-Image2Video** — built for robotics/physical-world simulation realism, not
  stylized narrative music-video content; wrong use-case fit regardless of price. Not costed.
- **Kling 3.0, Seedance 2.0, Gemini Omni Flash** *(new this pass, from the leaderboard scan)* —
  all lead accuracy leaderboards (Section 1.3) but are closed, API-only products with no
  downloadable weights and no free/ZeroGPU-equivalent tier — structurally incompatible with Rule
  11's access order, which requires a self-hostable/free fallback path. Not costed.
- **HappyHorse-1.0** *(new this pass)* — leaderboard-leading, but a direct HF `hub_repo_details`
  lookup on `happyhorse-ai/happyhorse-1.0` returned "could not find repo" on 2026-07-29 — the
  claimed Apache-2.0 open release isn't actually present on the Hub. Not costed; see Section 1.3
  for the full case study.

### 3.2 Step 1 arithmetic — video models (each row of Section 1.1)

*(Lettered sub-steps (a)–(f) below are arithmetic steps within one model's calculation — not to
be confused with the document-level "Step 1 / Step 2" video-then-image decision sequence from
Section 1.)*

**Wan 2.2 FLF2V** *(current pipeline)*
- Given: `max_clip_duration = 5.1s` (confirmed on the exact Space we use), `rate = $0.05/sec`
- (a) scenes: `ceil(180 ÷ 5.1) = ceil(35.294) = 36`
- (b) keyframes: `36 + 1 = 37`
- (c) video $: `180 × $0.05 = $9.00`
- (d) image $: `37 × $0.02 = $0.74`
- (e) combined $: `$9.00 + $0.74 = $9.74`
- (f) API calls: `36 + 37 = 73`

**CogVideoX1.5-5B** (zai-org/THUDM) *— new candidate, sourced from the leaderboard/adoption scan,
confirmed real via HF `hub_repo_details` (186.8K downloads, 71 likes, `license:other` — the
weights carry a separate CogVideoX license even though the surrounding code is Apache 2.0, the
same code-vs-weights license pattern already flagged for LTX-2.3)*
- Given: `max_clip_duration = 6s` (720×480, per public documentation), **no fal.ai $ rate found**
- (a) scenes: `ceil(180 ÷ 6) = ceil(30.0) = 30`
- (b) keyframes: `30 + 1 = 31`
- (c) video $: **not computable** — no source rate exists to multiply
- (d) image $: `31 × $0.02 = $0.62`
- (e) combined $: **not computable** (blocked by step (c))
- (f) API calls: `30 + 31 = 61`

**HunyuanVideo-1.5**
- Given: `max_clip_duration = 10s` (using the upper end of its documented 5–10s native range —
  the model's max, matching the same convention used for every other row), `rate = $0.40/clip`
  (flat, **not** per-second — this changes which formula variant applies)
- (a) scenes: `ceil(180 ÷ 10) = ceil(18.0) = 18`
- (b) keyframes: `18 + 1 = 19`
- (c) video $ (flat-per-clip formula): `18 × $0.40 = $7.20`
- (d) image $: `19 × $0.02 = $0.38`
- (e) combined $: `$7.20 + $0.38 = $7.58`
- (f) API calls: `18 + 19 = 37`

**Mochi-1** (Genmo) *— new candidate, sourced from the leaderboard/adoption scan, confirmed real
via HF `hub_repo_details` (390.8K downloads, 1,338 likes — the highest like-count of any new
candidate this pass — `license:apache-2.0`, fal-ai listed as a live Inference Provider)*
- Given: `max_clip_duration = 5.4s` (30fps, per Genmo's own release notes), **no fal.ai $/sec rate
  found despite fal-ai being a live provider** — "live" confirms a route exists, not its price
- (a) scenes: `ceil(180 ÷ 5.4) = ceil(33.33) = 34`
- (b) keyframes: `34 + 1 = 35`
- (c) video $: **not computable**
- (d) image $: `35 × $0.02 = $0.70`
- (e) combined $: **not computable** (blocked by step (c))
- (f) API calls: `34 + 35 = 69`

**LTX-2.3**
- Given: `max_clip_duration ≈ 20s` (Lightricks' headline spec; exact enforced ceiling not
  independently confirmed via `--probe-api`), `rate = $0.06/sec` (1080p tier)
- (a) scenes: `ceil(180 ÷ 20) = ceil(9.0) = 9`
- (b) keyframes: `9 + 1 = 10`
- (c) video $: `180 × $0.06 = $10.80`
- (d) image $: `10 × $0.02 = $0.20`
- (e) combined $: `$10.80 + $0.20 = $11.00`
- (f) API calls: `9 + 10 = 19`

**Open-Sora** (hpcai-tech, v2-class) — *least-verified row in this document*
- Given: `max_clip_duration ≈ 15s` (per public reporting only; not confirmed via model
  card/`--probe-api`), **no fal.ai/Inference-Provider $ rate found**
- (a) scenes: `ceil(180 ÷ 15) = ceil(12.0) = 12`
- (b) keyframes: `12 + 1 = 13`
- (c) video $: **not computable** — no source rate exists to multiply
- (d) image $: `13 × $0.02 = $0.26`
- (e) combined $: **not computable** (blocked by step (c))
- (f) API calls: `12 + 13 = 25`

**Krea Realtime Video 14B**
- Given: continuous/streaming autoregressive architecture — it does not generate discrete
  first+last-frame clips, so there is no `max_clip_duration` to chunk 180s against
- (a)–(f): **formula does not apply.** This isn't a missing data point, it's a structural
  mismatch between this model's architecture and the scene-chaining pipeline design. No fal.ai
  rate was found for it either, so even a rough $ estimate isn't available. **Also corrected this
  pass (see 1.1a):** its public Space isn't a ZeroGPU function at all, it's a paid-fal.ai proxy —
  so even the "free ZeroGPU access" framing this model previously got in Section 4.1 was wrong.

### 3.3 Step 2 arithmetic — image models, 16:9 filter and costing (each row of Section 1.2)

*Input carried over from Step 1 (Section 3.2, Wan 2.2 FLF2V row): 37 images.*

**(a) Filter to confirmed native 16:9 support**, i.e. a real `width`/`height` or `aspect_ratio`
parameter documented for the model, not "generate 1:1 and crop":

| Model | 16:9-native? | Source |
|---|---|---|
| HiDream-O1-Image *(new this pass)* | **Pass** — confirmed preset, **2048×1152**, alongside 1:1/3:4/4:3/9:16; the highest-resolution confirmed 16:9 of any candidate | Public docs + arXiv 2605.11061 |
| Qwen-Image | **Pass** — documented preset, 1664×928, no 64-multiple rounding needed | Public docs / GitHub issue thread |
| Z-Image | **Pass** — documented preset, 1600×896; also 1:1, 9:16, 4:3, 3:4 | Public docs |
| FLUX.2 [dev] | **Pass** — documented `aspect_ratio` presets incl. 16:9, ~1536×896 at its ~1.4MP cap | Public docs |
| FLUX.1 Krea [dev] *(current)* | **Pass, but unused** — our own `--probe-api` confirms `width`/`height` params exist on `/infer`; pipeline just doesn't request 16:9 today | `MODELS_USED.md` (this workspace's own prior probe) |
| Sana *(new this pass)* | **Pass** — documented preset, **2688×1536** (2K variant), the highest raw pixel count of any candidate; smaller 1K/4K variants also list 16:9 presets | HF model card |
| Everything else in Section 4.2's table | **Not confirmed** either way this pass (FLUX.1 Kontext-dev, FLUX.1-schnell, Krea-2-Raw, SD3.5, HiDream-I1-Full, Qwen-Image-Edit, PixArt-Sigma) | — |

Only "Pass" rows are carried into costing — an unconfirmed model isn't necessarily square-only,
it just wasn't verified in this pass, so it's excluded from ranking rather than marked as failing.
**PixArt-Sigma was checked this pass** (confirmed real, `license:openrail++`, 490.8K downloads via
`hub_repo_details`) but no explicit 16:9 preset was found in the sources reviewed, only general
"1024px/2K/4K" resolution claims — it stays in Section 4.2's reference table, not Section 1.2's
costed ranking.

**(b) Cost each passing model for the Step-1-fixed 37-image set** (37, not an independently
chosen number — see the "Step 1 output → input to Step 2" note in Section 1.1):
- HiDream-O1-Image: **not computable** — no fal.ai/Inference-Provider $ rate found
- Qwen-Image: `37 × $0.02/MP = $0.74`
- FLUX.2 [dev]: `37 × $0.03/MP = $1.11`
- FLUX.1 Krea [dev]: `37 × $0.06/image = $2.22` (fal's own Krea listing used as rate proxy — see
  Section 2.2 caveat)
- Sana: **not computable** — no fal.ai $/MP rate found despite fal-ai being a live provider
- Z-Image: no rate found → not computable

**(c) Rank by confirmed benchmark, then license, then cost:**
1. **HiDream-O1-Image** — best confirmed benchmark of any candidate in this document (GenEval
   0.90, DPG-Bench 89.83, both vendor-reported in arXiv 2605.11061 and not independently
   reproduced here), most permissive license found anywhere in this file (MIT), highest-resolution
   confirmed 16:9. Ranked #1 despite the unpriced $ gap because benchmark + license + resolution
   all lead simultaneously — see the "one open gap" caveat under Section 1.2's recommendation.
2. **Qwen-Image** — best *priced* option, Apache 2.0 (no revenue cap), confirmed DPG-Bench win
   over FLUX.1. The safer pick specifically when paid-fallback cost certainty matters.
3. **FLUX.2 [dev]** — next cheapest priced option, but "Other" gated/non-commercial-ish license
   needs its own check.
4. **FLUX.1 Krea [dev]** — most expensive of the priced options, non-commercial license (accepted
   deliberately for quality, see CHANGELOG), but **already in use** — the only one of these where
   hitting 16:9 costs zero migration effort.
5. **Sana** — highest raw 16:9 resolution of any candidate, but license is HF-confirmed ambiguous
   ("other," reports of NSCL v2-custom / CC BY-NC-SA 4.0 depending on variant — likely
   non-commercial), no priced rate, and its benchmark claims are vendor-only (no independently
   confirmed number found this pass). Weakest evidence tier of the "Pass" group.
6. **Z-Image** — Apache 2.0 and confirmed 16:9, but no priced rate and no benchmark to rank it
   against the others.

---

## 4. Reference: Full Spec Comparison Tables

These are the wider, non-costing spec tables — license, resolution, benchmark notes, feature
support — for every model touched by this research. Section 1's final tables are the costing
answer; this section is where those input facts (max duration, license, etc.) come from.

### 4.1 Video Models

| Model | Publisher | Released | Params | Type | Max Ref. Images | Max Duration | Resolution (native → max) | FPS | Native Audio | Music-Video Fit | Realism / Benchmark Notes | License | ZeroGPU/Space Access | HF Popularity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Wan 2.2 FLF2V** *(current pipeline)* | Wan-AI / Alibaba | Apr 2025 (14B); TI2V-5B Aug 2025 | 14B (5B TI2V) | **First+Last-Frame → Video** (only model here built for it) | 2 (start+end frame) | ~3.4s (81 frames @ 24fps, confirmed 5.1s/16fps on the specific Space we use) | 480p practical → 720p max | 16–24 | No | Good — it's why we picked it; but shortest clips here mean most chaining overhead | **Wan 2.2 leads VBench with an 84.7% aggregate score** (confirmed this pass, per public VBench-derived reporting); Wan 2.1 scores ~85.2 on VBench v2, near Sora's ~85.4 reference | Apache 2.0 | Yes — `multimodalart/wan-2-2-first-last-frame` (in active use) | 102K–128K downloads/model, 700+ likes |
| **Mochi-1** (Genmo) *(new, this pass)* | Genmo | Oct 2024 (outside 6mo window; included because it's a leaderboard-surfaced, well-adopted Apache-2.0 candidate) | 10.0B | Text-to-video (T2V-first; I2V support less mature) | Not built for start+end-frame conditioning | 5.4s @ 30fps | Native resolution not confirmed this pass | 30 | No | Unconfirmed for this use case — no FLF2V, continuity would need the same style-lock-only approach as HunyuanVideo | **VBench score 80.2** (per public reporting; first open-weight model to challenge Sora on release, "a new SOTA in open text-to-video" per Genmo's own announcement) | **Apache 2.0** (confirmed via HF `hub_repo_details`) | Yes — multiple community Spaces (e.g. `AI-Platform/Mochi_1_Video`); fal-ai listed live but no $ rate found | **390.8K downloads, 1,338 likes** (confirmed via HF `hub_repo_details`) — highest like-count of any new candidate this pass |
| **HunyuanVideo-1.5** | Tencent | 25 Dec 2025 (arXiv Nov 2025) | 8.3B | Text/Image → Video | 1 (I2V) | 5–10s native, upscaled after | 768×512 native @ 24fps → **1080p** via built-in 2-stage super-res | 24 | No | Moderate — good human fidelity/motion, but VBench-2.0 (Mar 2026) found it weaker than peers on "dynamic attribute changes" (8-29% range) | Runs on a single consumer RTX 4090 in ~75s — cheapest to self-host of the frontier models | Apache 2.0 (confirmed 2026-07-29) | Yes — `multimodalart/Hunyuan-Video-1-5` and others | 805K downloads, 1,023 likes |
| **CogVideoX1.5-5B** (zai-org, formerly THUDM) *(new, this pass)* | Zhipu / zai-org | ~Nov 2024 (1.5 line) | 5.6B | Text/Image → Video (separate I2V checkpoint: `CogVideoX1.5-5B-I2V`, single-image conditioning, not start+end-frame) | 1 (I2V variant) | 6s @ 720×480 | 720×480 | Not confirmed this pass | No | Unconfirmed for this use case — no FLF2V | No numeric VBench score found this pass; included on Hub-adoption + leaderboard-mention grounds | **`license:other`** (HF-confirmed) — a separate CogVideoX weights license, even though the surrounding pipeline code is Apache 2.0; same code-vs-weights license split pattern already flagged for LTX-2.3 | Yes — several community Spaces (e.g. `orderlymirror/ttv`) | 186.8K downloads, 71 likes (confirmed via HF `hub_repo_details`) |
| **LTX-2.3** | Lightricks | 5 Mar 2026 | 22B (DiT) | Text/Image/Video → Video **+ Audio** (omni: T2V, I2V, V2V, image-text-to-video, plus audio-to-video/text-to-audio/video-to-audio/audio-to-audio) | Multiple (image-text-to-video conditioning; supports reference/style LoRAs) | **Up to 20s** (Lightricks says cap will relax further) | Native lower, **up to 4K @ 50fps** output | 50 | **Yes — joint audio+video from one model**, HiFi-GAN vocoder | **Best-suited of all models researched** — native audio sync means video could follow the actual track's rhythm/beat rather than us inferring timing from lyrics alone | Extremely popular (9.6M downloads, 1,704 likes, 100+ derivative Spaces) — strong community signal; no VBench score found | **LTX-2 Community License** — NOT Apache 2.0 (re-confirmed 2026-07-29 via the model's actual `LICENSE` file on Hugging Face; several third-party blogs describe it as "Apache 2.0" but appear to conflate the code/tooling license with the weights license); free commercial use only under $10M annual revenue (fine for us), redistribution-restricted, self-host IP indemnification is zero | Yes — official `Lightricks/LTX-2-3` Space + 90+ community mirrors | 9.6M downloads (most popular model in this table) |
| **Wan-Dancer-14B** *(excluded — see 3.1)* | Tongyi Lab / Alibaba (community repack: SwinliQ-AIs) | 13 Jul 2026 | 14B | **Music → Dance Video** (I2V, specialized) | 1 start image + full audio track | **60+ seconds continuous** (breaks the usual ~5s diffusion ceiling via 2-stage global-keyframe-then-refine architecture) | 720p | 30 | Consumes audio as *input* (beat-alignment), doesn't generate it | Purpose-built for music video motion, but faceless-rule conflict | Novel architecture, no VBench number found, very new | Apache 2.0 | Not yet seen as a public ZeroGPU Space | New — only 1 like at time of research |
| **Krea Realtime Video 14B** | Krea (finetune of Wan2.1-T2V-14B) | 20 Oct 2025 | 14B | Text/Video → Video, **real-time autoregressive** | N/A (continuous streaming, not frame-pair conditioned) | Effectively unbounded (streaming/chunked) — doesn't fit the scene-chaining cost model, see 3.2 | **320×576 native** (low) | 11 (at 4 inference steps on a B200) | No | Low — resolution is a real step down from what we ship; better suited to live/interactive previews than final YouTube masters | Not benchmarked in this research; speed-optimized at the cost of resolution | Apache 2.0 (model weights only) | **Corrected this pass:** `multimodalart/krea-realtime-video`'s live `app.py` is a FastAPI proxy to the **paid fal.ai API**, not a `@spaces.GPU` ZeroGPU function — it does not draw from a user's free ZeroGPU quota at all, despite living on a Space. See 1.1a. | 8.6K downloads, 287 likes |
| **NVIDIA Cosmos3 Super-Image2Video** *(excluded — see 3.1)* | NVIDIA | 21 May 2026 (4-step distilled variant 7 Jul 2026) | Not disclosed in card | Image → Video, **world-model** (physics/robotics-grounded) | 1 | Not specified | Not specified | Not specified | No | Weak — robotics/autonomy fit, not artistic | 6.6K downloads on base, 881 on the fast 4-step variant | "Other" (NVIDIA custom license) | Yes — appears in Hub demo listings | 6.6K downloads |
| **Open-Sora** (hpcai-tech, v2-class) *(least-verified — see 3.2)* | hpcai-tech | Ongoing project, v2 line | Not confirmed | Text/Image → Video; v1.2.0+ line added start+end-frame (transition) conditioning per public reporting | 2 (start+end, transition variant) | ~2–15s per public reporting; not independently verified | Up to 720p per public reporting | Not confirmed | Not confirmed | Not evaluated — too little confirmed data | No confirmed benchmark found | Apache 2.0 (GitHub `hpcaitech/Open-Sora`) | Community Spaces exist (e.g. `kadirnar/Open-Sora`); no fal.ai/paid rate found | Not measured |
| **Kling 3.0, Seedance 2.0, Gemini Omni Flash** *(closed, not viable — see 1.3)* | Kuaishou / ByteDance / Google | 2026 | Undisclosed | Text/Image → Video | N/A | Undisclosed | Undisclosed | Varies | Varies (Seedance has an audio variant) | Leaderboard-leading but not evaluated for pipeline fit | Top Elo on VBench-derived and Artificial Analysis leaderboards (see 1.3 for exact numbers and source inconsistency) | Closed, proprietary | **No** — API-only, no weights, no free/ZeroGPU-equivalent tier | N/A (not Hub-hosted) |
| **HappyHorse-1.0** *(claimed open, not actually present on the Hub — see 1.3)* | Alibaba (claimed) | Claimed Apr 2026 | 15B (claimed) | Claimed native audio+video, single-pass | Claimed | Claimed | Claimed | Claimed | Claimed native | Leaderboard-leading on multiple sources | Elo 1361 (T2V)/1398 (I2V) on one source; inconsistent with other sources — **not independently verifiable, since the repo doesn't exist on the Hub** | Claimed Apache 2.0, **unverifiable** | **No** — `hub_repo_details` on `happyhorse-ai/happyhorse-1.0` returned "could not find repo" 2026-07-29 | N/A |

**Additional feature columns:**

| Model | Camera Control | LoRA/Style Adapter Support | Portrait (9:16) Native | Distilled/Fast Variant Available |
|---|---|---|---|---|
| Wan 2.2 FLF2V | Via community LoRAs only | Yes (`Wan2.2_I2V_LightX2V_Slow-Mo_Fix` etc.) | No | `wan2.2-fp8da-aoti-faster` (community) |
| Mochi-1 | Not found | Community LoRAs exist | Not confirmed | N/A |
| LTX-2.3 | **Yes, native** (`ltx-crossview-camera-control` Space) | Yes, official LoRA trainer Space | **Yes, native** | Yes (`ltx-2.3-ingredients-distilled`, `LTX-2.3-turbo`) |
| HunyuanVideo-1.5 | Not found | Community LoRAs exist | Not confirmed | GGUF quantized variants (community) |
| CogVideoX1.5-5B | Not found | Community LoRAs exist | Not confirmed | N/A |
| Wan-Dancer-14B | N/A (motion-speed control instead) | Too new — none found yet | Not confirmed | Not yet |
| Krea Realtime | N/A (real-time streaming) | Not found | Not confirmed | N/A — already the fast variant |
| Cosmos3 | Sibling model tag only, not confirmed on this variant | Not found | Not confirmed | Yes, official 4-step distilled |

**Benchmark coverage caveat:** no single up-to-date leaderboard covers all these models with
matching methodology. VBench-2.0 (Mar 2026) only directly scored HunyuanVideo, CogVideoX-1.5,
Sora 480p, and Kling 1.6. RBench (Jul 2026) has one data point: HunyuanVideo-1.5 scored 0.460 vs.
0.620 for `robbyant/lingbot-video-moe-30b-a3b` ("LingBot-Video"), a model spotted but not deeply
researched here — a candidate for a follow-up pass. This pass's blind-vote Elo numbers (Section
1.3, and Wan 2.2's 84.7% VBench figure above) come from a *different* methodology than VBench's
per-dimension scoring — the two aren't directly comparable to each other, only within their own
leaderboard. Hub popularity remains a reasonable **proxy** for community-validated quality where
no benchmark exists, not a rigorous accuracy metric; a real side-by-side would require generating
the same test scene through each candidate.

**Faceless-rule compatibility flag:** per Rule 11/12 (Faceless Images, hard constraint),
Wan-Dancer-14B fundamentally generates human dancers — using it would need either an explicit
rule exception or art-directing every prompt toward silhouette/back-of-figure framing, which
undercuts the model's core strength. Flagged as a policy call, not decided here.

### 4.2 Image Models

| Model | Publisher | Released | Params | Type | Negative Prompt | Multi-Reference / Multi-Image | Resolution | Native 16:9 (see 3.3) | Text Rendering | License | ZeroGPU/Space Access | HF Popularity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **HiDream-O1-Image** *(new, this pass — new #1 recommendation)* | HiDream-ai | ~Jun 2026 (arXiv 2605.11061) | 8.8B | Natively unified text-to-image, editing, and subject-driven personalization (pixel-level unified transformer, no external VAE) | Not confirmed this pass | Subject-driven personalization support (unified token space, not a separate reference-image param count) | **Native up to 2048×2048** | **Pass** — 2048×1152, see 3.3 | Not confirmed this pass | **MIT** — most permissive license in this entire document (confirmed via HF `hub_repo_details`) | Yes — official `HiDream-ai/HiDream-O1-Image` Space (140 likes), plus a `-Dev` variant and 20+ community mirrors | 62.0K downloads, 514 likes (confirmed via HF `hub_repo_details`) |
| **HiDream-O1-Image-Dev** *(new, this pass — smaller sibling)* | HiDream-ai | ~Jun 2026 | 8.8B | Same architecture as base, presumed lighter-weight variant | Not confirmed | Not confirmed | Same class as base | Not separately re-confirmed | Not confirmed | **MIT** (confirmed via HF `hub_repo_details`) | Yes — official `HiDream-ai/HiDream-O1-Image-Dev` Space (74 likes) | 12.5K downloads, 124 likes |
| **FLUX.1 Krea [dev]** *(current pipeline)* | Black Forest Labs | 31 Jul 2025 | 11.9B | Text-to-image | **No** (confirmed via `--probe-api`: `/infer` has no negative_prompt param) | No (single image out) | Generated at 1024×1024 today (crop to 16:9 after) | **Pass, unused** — see 3.3 | Not a strength — general FLUX weakness vs. Qwen | Non-commercial (BFL dev license); accepted deliberately for quality (see CHANGELOG) | Yes — `mcp-tools/FLUX.1-Krea-dev` (in active use) | 431K downloads, 885 likes |
| **FLUX.1 Kontext [dev]** *(historical — superseded 2026-07-29)* | Black Forest Labs | ~mid-2025 (updated 1 Jan 2026) | 11.9B | **Image-editing** (image + text → image) | Not confirmed, likely also no | Single image input, edit-in-place | Same as source image | Not confirmed | N/A | Non-commercial (same family) | Yes — `mcp-tools/FLUX.1-Kontext-Dev` | 3.1M downloads, 2,742 likes |
| **FLUX.2 [dev]** | Black Forest Labs | 25 Nov 2025 (klein variant Jan 2026) | 32.2B | Text/Image → Image, **multi-reference** | **No** — BFL's own prompt guide says FLUX.2 doesn't support negative prompts "in the usual way" | **Yes — up to 10 reference images at once** | **Up to 4 megapixels** | **Pass** — see 3.3 | Reworked/improved — better typography, infographics, UI mockups | "Other" (gated, non-commercial-ish, needs its own license check) | Yes — official `black-forest-labs/FLUX.2-dev` Space | 3.7M downloads, 1,956 likes |
| **Qwen-Image** | Alibaba / Qwen | 18 Aug 2025 (2.0: ~Jun 2026, 3.0: 21 Jul 2026) | 20.4B | Text-to-image; unified generation + editing | Not confirmed either way | Not confirmed for base model | **Native 2K (2048×2048)**, no upscaling | **Pass** — see 3.3 | **Strong** — #1 AI Arena, PPT/infographics/posters/comics, legible text at 10px | **Apache 2.0** — no revenue cap | Yes — `mcp-tools/Qwen-Image`, official `Qwen/Qwen-Image` | 2.5M downloads, 2,555 likes |
| **Qwen-Image-Edit** | Alibaba / Qwen | 25 Aug 2025 | 20.4B | **Image-editing** | Not confirmed | Dedicated Inpaint/Outpaint/ControlNet Spaces | Same class as Qwen-Image | Not separately re-confirmed | Same strengths as base model | Apache 2.0 | Yes — official `Qwen/Qwen-Image-Edit` | 1.3M downloads, 2,464 likes |
| **Sana** (Efficient-Large-Model / NVIDIA-affiliated) *(new, this pass)* | NVIDIA-affiliated (MIT Han Lab collab) | ~2024, 1024px/2K/4K variants ongoing | 1.6B (2K variant) | Text-to-image, throughput-optimized | Not confirmed this pass | Not confirmed | **Up to 4K** (4Kpx variant); 2K variant tested this pass | **Pass** — 2688×1536, see 3.3 | Not confirmed this pass | **`license:other`** (HF-confirmed) — reports of NSCL v2-custom or CC BY-NC-SA 4.0 depending on variant; **likely non-commercial**, needs its own legal check before any use | Yes — several community Spaces (e.g. `gen6scp/sana-zero`); fal-ai live provider, no $ rate found | 67.4K downloads, 223 likes (confirmed via HF `hub_repo_details`) |
| **PixArt-Sigma** *(new, this pass)* | PixArt-alpha (community) | ~Mar 2024 | 610.9M (smallest frontier-adjacent model in this document) | Text-to-image, pure-transformer, direct 1024px/2K/4K | Not confirmed | Not confirmed | 1024px/2K/4K claimed | **Not confirmed this pass** — general resolution claims found, no explicit 16:9 preset documented | Not confirmed | **`license:openrail++`** (HF-confirmed) — CreativeML Open RAIL++-M, research-oriented with use-based restrictions; commercial rights need their own check | Yes — official `PixArt-alpha/PixArt-Sigma` Space (490.8K downloads on the base model — highest of any new candidate this pass); **paid Inference Provider (fal-ai) shows error status**, same degraded-availability pattern as SD3.5/HiDream-I1-Full | 490.8K downloads, 104 likes |
| **FLUX.1-schnell** | Black Forest Labs | Aug 2024 (outside 6mo window, kept as license fallback) | 11.9B | Text-to-image, distilled/fast | Not confirmed, likely no | No | 1024×1024 class | Not confirmed | Weaker than dev-tier FLUX | **Apache 2.0** | Yes — 5 live paid Inference Providers | **21.8M downloads (most-downloaded in this report)**, 5,437 likes |
| **Krea-2-Raw** | Krea | ~Jun–Jul 2026 | 12.8B | Text-to-image | Not confirmed | Not confirmed | Not confirmed | Not confirmed | Not confirmed | "Other" (gated) | Yes — `krea/Krea-2` | 195K downloads, 394 likes |
| **Z-Image** | Tongyi-MAI (Alibaba) | 28 Jan 2026 | 6.2B (smallest here) | Text-to-image | Not confirmed | Not confirmed | Not confirmed | **Pass** — see 3.3 | Not confirmed | **Apache 2.0** | Yes — `mcp-tools/Z-Image-Turbo` | 268K downloads, 1,191 likes |
| **Stable Diffusion 3.5 Large** | Stability AI | Oct 2024 (outside window, kept for reference) | 8.1B | Text-to-image | Yes — SD-family natively supports it (unlike FLUX) | No | Standard SD3.5 class | Not confirmed | Weaker than Qwen/FLUX.2 | Non-commercial ("other") | Space exists, but paid Providers (fal-ai, replicate) both show error status | 2.4M downloads, 3,606 likes |
| **HiDream-I1-Full** *(prior HiDream generation — distinct from the new HiDream-O1-Image above)* | HiDream-ai | 17 Jul 2025 (outside window, only MIT-licensed frontier model found in the original pass) | 17.1B | Text-to-image | Not confirmed | Not confirmed | Not confirmed | Not confirmed | Not confirmed | **MIT** | Space exists, but fal-ai Provider shows error status | 1.2M downloads, 997 likes |

**Closed, not viable (context only — see 1.3 for full detail):** GPT Image 2 (OpenAI, top Elo on
both major arenas), Nano Banana Pro (Google), Midjourney V8.1, Reve 2.1, MAI-Image-2.5
(Microsoft) — all lead accuracy leaderboards but have no downloadable weights and no
free/ZeroGPU-equivalent access tier.

**Why this matters beyond the 16:9 question:**
1. **The negative-prompt gap that caused the "faces kept appearing" bug is FLUX-family-wide, not
   Krea-dev-specific** — Krea-dev, Kontext-dev, and FLUX.2-dev all lack real negative-prompt
   support. If the same problem recurs on a different concept, the fix is the same
   positive-prompt-engineering approach already in use — a negative-prompt parameter isn't coming
   to this model family.
2. **FLUX.2-dev's 10-reference-image support is the most direct technical answer to the
   `visual_beats.json` design compromise** made after moving off Kontext — instead of a shared
   style-lock *description*, FLUX.2 could take the cover art plus prior keyframes as literal
   reference images. Worth a follow-up test if keyframe consistency ever becomes a visible problem.
3. **HiDream-O1-Image's benchmark lead (new this pass) is large enough to warrant a direct
   side-by-side test**, not just a table update — GenEval 0.90 and DPG-Bench 89.83 both beat every
   other model in this document, including Qwen-Image, which this file previously called "the
   strongest overall pick." Both figures are vendor-reported (HiDream-ai's own arXiv paper), so
   independent reproduction before any pipeline change is warranted — but the license (MIT) and
   16:9 support (confirmed, highest resolution here) are independently verifiable today.

---

## 5. Cost × Quality Matrix (contextual, not the costing source of truth)

Two axes, two separate matrices — video and image models sit on different quality scales and
serve different pipeline steps, so a combined grid would blur more than it clarifies. This
section restates the license/quality picture qualitatively; Section 1 is the quantitative answer.

**Cost tier definitions** (from Section 2.2's rates; ZeroGPU/self-host is $0 regardless of tier —
this measures exposure *if* paid fallback were ever used):
- Video — Low: ≤$0.05/sec · Medium: $0.06–0.15/sec or ~$0.40/video flat · High: >$0.15/sec or unpriced
- Image — Low: ≤$0.03/MP or /image · Medium: $0.04–0.06/image · High: >$0.06/image or unpriced

**Quality tier definitions** (confirmed benchmark where one exists; otherwise Hub adoption, plus
fit for stylized/artistic content over photorealism/robotics):
- High: top-tier benchmark and/or 1M+ downloads or 1,000+ likes, clear fit for stylized output
- Medium: solid adoption/capability but a confirmed weakness or too new for adoption signal
- Low: confirmed capability compromise or weak fit for this creative use case

### Video Models

| | **Low Cost** (≤$0.05/sec) | **Medium Cost** ($0.06–0.15/sec, ~$0.40/video) | **High Cost / Unpriced** |
|---|---|---|---|
| **High Quality** | *(none confirmed here)* | **LTX-2.3** — native audio, 4K, 20s clips, priced accordingly | **Kling 3.0, Seedance 2.0, Gemini Omni Flash** *(closed, not viable — 1.3)* |
| **Medium Quality** | **Wan 2.2 FLF2V** *(current)*, **Wan-Dancer-14B** *(excluded)* | **HunyuanVideo-1.5** — VBench-2.0 confirmed weakness on dynamic attributes | **Mochi-1, CogVideoX1.5-5B** *(new — Apache/well-adopted but unpriced, no FLF2V)* |
| **Low Quality** | **Krea Realtime Video** — 320×576 native | — | **Cosmos3** *(excluded)* — unpriced, wrong use case |

### Image Models

| | **Low Cost** (≤$0.03/MP or /image) | **Medium Cost** ($0.04–0.06/image) | **High Cost / Unpriced** |
|---|---|---|---|
| **High Quality** | **Qwen-Image**, **Qwen-Image-Edit** — cheapest priced *and* benchmark-confirmed best of the priced options | **FLUX.2-dev** — 10-reference support, pricier [pro] tier | **HiDream-O1-Image** *(new — best benchmark in the whole document, MIT, but no priced rate)*, **GPT Image 2, Nano Banana Pro, Midjourney V8.1** *(closed, not viable — 1.3)* |
| **Medium Quality** | **FLUX.1-Krea-dev** *(current)*, **FLUX.1-schnell**, **Z-Image** | **FLUX.1-Kontext-dev** *(historical)*, **Krea-2-Raw** | **Sana** *(new — highest raw 16:9 resolution, but ambiguous non-commercial-leaning license, unpriced, vendor-only benchmark claims)* |
| **Low Quality** | — | — | **SD3.5-Large**, **HiDream-I1-Full**, **PixArt-Sigma** *(new — high adoption but openrail++ license and degraded fal-ai availability)* — all degraded live paid-inference availability |

---

## 6. Methodology & Limitations

- All Hub data pulled via the Hugging Face MCP's `hub_repo_search`/`hub_repo_details` (no
  generation/inference calls) plus a 2026-07-29 general web-research pass (model cards, official
  docs, third-party summaries) added specifically to check watermark status and native-16:9
  support, dimensions the original Hub-API-only pass didn't cover.
- **This pass's search strategy changed from "what's on the Hub" to "what leads the accuracy
  leaderboards, then verify it's on the Hub."** Sources consulted: VBench's own blind-vote-derived
  leaderboard reporting (via llm-stats.com and similar aggregators), the Artificial Analysis Video
  Arena and Image Arena (Elo, blind human comparisons), LMArena's Text-to-Image leaderboard, and
  the GenEval/DPG-Bench compositional-generation benchmarks. Every model that surfaced this way
  and looked like a real candidate was then run through `hub_repo_details` directly — this is what
  caught HappyHorse-1.0's non-existent repo (Section 1.3) and confirmed HiDream-O1-Image's,
  Sana's, PixArt-Sigma's, Mochi-1's, and CogVideoX1.5-5B's license tags and popularity numbers as
  Hub-verified fact rather than blog claims.
- **Web sources are noisier than the Hub API.** Several third-party blog posts were found to
  conflate a model's *code*/tooling license with its *weights* license — e.g. multiple posts
  described LTX-2.3 as "Apache 2.0," but the model's actual `LICENSE` file on Hugging Face
  (fetched directly, 2026-07-29) is the `ltx-2-community-license-agreement`; the same pattern
  recurred for CogVideoX1.5-5B (Apache-licensed code, `license:other`-tagged weights). Every
  web-sourced claim in this document is flagged with its confidence level rather than stated as
  fact.
- **Leaderboard Elo scores are not directly comparable across leaderboards or even across
  snapshots of the same leaderboard** — Kling 3.0 was reported at Elo 1934 on one source and 1247
  on another within the same research pass, almost certainly different scales/methodologies
  rather than a real 700-point swing. This document reports what was found and flags the
  inconsistency rather than picking one number to state as fact.
- **Watermark finding:** no evidence was found of any *open-weights* model in this document
  adding a forced watermark to its own output. Watermarking only turned up on hosted SaaS
  products' free tiers (e.g. LTX Studio's paid-vs-free UI) — a different thing from the open HF
  Spaces this pipeline actually calls. Worth re-checking if a future candidate is a hosted
  product rather than an open-weights model.
- "Last 6 months" was interpreted loosely: a few foundational models (FLUX.1-schnell, SD3.5,
  HiDream-I1-Full, Wan2.1-FLF2V, Mochi-1, PixArt-Sigma) fall slightly outside the window but were
  kept because they're either the current pipeline's actual dependency, the documented license
  fallback, or surfaced directly by this pass's leaderboard/adoption-driven search.
- Benchmark/accuracy claims are only as good as what's publicly published — several models
  (Wan-Dancer, Krea-2-Raw, Z-Image, HiDream-I1-Full, Open-Sora, CogVideoX1.5-5B, Sana) had no
  independently-confirmed third-party benchmark numbers surfaced. HiDream-O1-Image's GenEval/
  DPG-Bench figures are vendor-reported in its own arXiv paper, not independently reproduced here.
  Downloads/likes/derivative-Space counts are a popularity **proxy**, not a quality metric.
- **ZeroGPU quota figures (Sections 1.1a/1.2a) come from live `app.py` fetches of each Space**,
  reading the `@spaces.GPU(duration=...)` decorator directly — this is the actual mechanism
  documented in Hugging Face's own ZeroGPU quota reference: the declared duration is a scheduling
  ceiling, and real quota consumption equals actual execution time up to that ceiling, so these
  figures are conservative upper bounds, not measured averages. This same fetch is what caught
  Krea Realtime Video's Space actually being a paid-fal.ai proxy rather than a ZeroGPU function
  (Section 1.1a, 4.1), and flagged HiDream-O1-Image's Space architecture as unresolved (1.2a) —
  both corrections a `hub_repo_details`/web-search-only pass would have missed, since license
  tags and download counts say nothing about what a Space's code actually does at request time.
  Not every model in this document got this treatment — only those with an easily fetchable
  `app.py` at a stable Space path; the rest are marked "not confirmed this pass" rather than
  guessed.
- **Costing figures use fal.ai's published rates as a proxy**, since Hugging Face Inference
  Providers doesn't publish a fixed per-model $ price itself — it bills "compute time × the
  underlying hardware's cost," which varies by provider and isn't practical to predict per-call
  from client code (this is also why `hf_client.py` can't do a true pre-flight budget check — see
  Rule 12, "Token/Budget Exhaustion Status Checks"). Treat every $ figure in this document as
  order-of-magnitude, not an exact quote. **A model showing "fal-ai: live" as an Inference
  Provider does not mean a rate was found for it** (true of Mochi-1, Sana, CogVideoX1.5-5B this
  pass) — provider presence and published per-unit pricing are two different things.
- **Open-Sora is still the least-verified video model in this document** — its duration and
  conditioning claims come from third-party summaries, not a direct `--probe-api` check against a
  live Space. Treat it as a lead worth testing, not a confirmed candidate.
- **HappyHorse-1.0 is documented as a specific negative case** (Section 1.3, 3.1, 4.1): it leads
  multiple accuracy leaderboards but does not exist as a real Hub repo as of 2026-07-29 despite
  "open-source, Apache 2.0" claims in its own marketing and several blog posts. Re-check before
  ever citing it as available — leaderboard placement was not, in this instance, evidence of
  actual availability.
- This document's own prior version (before the 2026-07-29 reorganization) priced things against
  *The Gambler's Proof*'s actual one-off numbers (41 images / 40 scenes / 183.2s). Section 1 now
  uses a standardized 180s track instead, so today's numbers describe any future track, not one
  past run — if you're looking for what that specific track actually cost, it isn't in this file.
