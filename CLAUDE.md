# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this workspace is

**AI Music Studio** is a content-production workspace (not a software project) for the
**Algorhythm Chronicles** brand (YouTube + LinkedIn newsletter). Each "track" is an
AI-generated song that tells the first-person biographical story of a mathematician /
scientist while teaching their concept. Deliverables per track: lyrics, cover art, two
music-video MP4s, a YouTube upload package, a LinkedIn post, and a newsletter article.
All work is credited to **Rishav Saigal**.

### Production Stack

| Tool | Role |
|------|------|
| **Google Flow Music** | AI music generation from lyric scripts |
| **Faster-Whisper & Librosa** | Audio transcription (word/sentence millisecond timestamps), tempo BPM tracking, 4/4 beat grid, RMS loudness, and acoustic analytics (`audio_timeline.json`) |
| **Hugging Face** (FLUX.2-klein-4B / FLUX.1 Krea [dev]) | AI master cover art and visual theme anchor (1920x1080 16:9 widescreen, strictly faceless) |
| **Python Manim** (Community Edition 0.21.0) | Production mathematical and narrative animation engine (modular scenes, LaTeX formula derivations, dynamic parameter sweeps, frame-accurate synchronization) |
| **Wan 2.2 FLF2V** (Hugging Face ZeroGPU) | Optional AI scene video clip generation (first+last frame conditioning) |
| **FFmpeg 8.1.2** | Local audio-to-video concatenation, lossless PCM / 320kbps AAC encoding, and global metadata tagging |
| **YouTube** | Primary video distribution platform (Individual track uploads + Volume playlists) |
| **LinkedIn** | Professional promotional channel (Volume-level deep-dive newsletter articles + launch posts) |

> **Historical note:** Nano Banana (Gemini) generated cover art for tracks 01-05. Phase 4
> now generates cover art via Hugging Face going forward — this is forward-looking only;
> released tracks' existing cover art is not regenerated (Rule 1).

### Channel Identity

| Platform | Channel Name | Handle |
|---|---|---|
| **YouTube** | Algorhythm Chronicles | `@AlgorhythmChronicles` |
| **LinkedIn** | Algorhythm Chronicles | Newsletter companion to releases |

### Brand Assets (`_brand/`)
| File | Description |
|------|-------------|
| `_brand/banner.png` | Channel banner (YouTube / LinkedIn) |
| `_brand/newsletter_logo.png` | Algorhythm Chronicles newsletter logo |
| `_brand/profile_picture.png` | Channel profile picture |
| `_brand/watermark.png` | Video watermark overlay |

### Archived Reference Release (`Archive/Machine Minds Ignite/`)
The original prototype release, kept as the style/format reference for the pipeline: master `.wav`, lossless `.mp4`, 320kbps `.mp4`, standard `.mp4`, cover `.png`, `.m4a`, and `.mp3` — one file per format in the quality hierarchy below. Its lyric script, cover-art style ("gritty industrial laboratory core"), FFmpeg commands, and YouTube/LinkedIn copy are the canonical worked examples in `.agents/AGENTS.md` for each phase.

## Authoritative Rules — Read These First

The full operating manual lives in [.agents/AGENTS.md](.agents/AGENTS.md). It defines:
- 7-phase per-track production pipeline (detailed below)
- File-naming conventions and asset hierarchy
- FFmpeg encoding commands and metadata blocks
- Behavioral rules and consent requirements

Three workspace Skills expand specific phases — apply them **in full** before writing deliverables:
- [.agents/skills/lyrics-creator/SKILL.md](.agents/skills/lyrics-creator/SKILL.md) — Phase 1 lyric scripts
- [.agents/skills/youtube-optimizer/SKILL.md](.agents/skills/youtube-optimizer/SKILL.md) — Phase 5 YouTube packages
- [.agents/skills/article-writer/SKILL.md](.agents/skills/article-writer/SKILL.md) — Phase 7 newsletter articles

## 7-Phase Per-Track Production Pipeline

When a user requests a new track, follow these phases in order. **Key rule:** Never start a new phase without explicit user consent.

### Phase 1 — Lyric Script Writing (Agent Task)
- **Trigger:** User provides topic, emotion/tone, or requests a specific track from a SERIES_PLAN.
- **Skill:** Apply [.agents/skills/lyrics-creator/SKILL.md](.agents/skills/lyrics-creator/SKILL.md) in full before writing.
- **Dynamic Adaptation:** Search the target track in its `SERIES_PLAN.md` and tailor lyrics to its genre blend, emotional arc, and verified biography. Never invent facts.
- **Output:** Lyric script with `[Intro]`, `[Verse]`, `[Pre-Chorus]`, `[Chorus]`, `[Drop]`, `[Dance Break]`, `[Bridge]`, `[Outro]` tags and vocal guides in `(parentheses)` for Flow Music compatibility.
- **Header block fields, exact order:** `Inventor / Album / Statistics Topics (or series topics) / Genre / Theme`, followed by a `## NARRATIVE STRUCTURE` table (`Section | Story Beat`) before the lyrics.
- **New-Generation Musical-First Standard (From Vol 4 Onward):** Prioritize musicality, groove, and danceability over dense word count — target 5–9 syllables per line, 4–6 lines per verse, zero spoken-word prose intros, and mandatory `[Drop]` / `[Dance Break]` instrumental breathing room. Chorus text repeats verbatim as an infectious hook with open vowels; Verse 3 uses tight "Groove-to-Flow" math as feeling; Bridge is a half-time tonal/instrumental pivot; Outro fades on a hypnotic groove. Apply only the approved 5-genre palette expressed through modern, future-facing danceable sub-styles (Melodic House, Future Bass, Nu-Disco, Synth-Pop, Future R&B, Pop-Country groove).
- **Format:** See AGENTS.md Phase 1 for the full script template and the Machine Minds Ignite reference example.

### Phase 2 — Music Generation (User Task via Flow Music)
- **User Action:** Paste agent-generated lyric script into Flow Music and generate audio.
- **Output:** `.wav` lossless master audio file.
- **File naming:** `[Track Name] (Unified V[N]).wav` (e.g., `Gauss Epicenter (Unified V1).wav`)

### Phase 3 — Cover Art Generation (Agent Task — Hugging Face)
- **Generate:** FLUX.1 Krea [dev] (`black-forest-labs/FLUX.1-Krea-dev`, text-to-image) — **the same
  model Phase 4 uses for scene keyframes**, per explicit user instruction (2026-07-29), so the cover
  and every downstream keyframe are generated by the identical model. This image also becomes
  keyframe 0 / scene 1's start frame in Phase 4. **Verified working 2026-07-29** on *The Gambler's
  Proof* via the live MCP-listed Space `mcp-tools/FLUX.1-Krea-dev`.
- **Access order (identical to Phase 4, same rule, same shared `_tools/hf_client.py`):** Hugging Face
  MCP first (`dynamic_space` tool — its `invoke` op can be disabled by host config, in which case
  this step fails immediately) → `_tools/coverart/generate_cover.py` (same Space via `gradio_client` +
  `HUGGING_FACE_TOKEN`, confirmed-working fallback path as of 2026-07-29) → one paid Inference
  Providers call → **stop and wait**. No silent degradation to a lesser method.
- **License note:** FLUX.1 Krea [dev] is under Black Forest Labs' non-commercial license; accepted
  deliberately for this monetized channel in favor of quality (confirmed 2026-07-29) — see
  CHANGELOG.md. `FLUX.1-schnell` (Apache-2.0) is the documented fallback if that changes.
- **Historical note:** Tracks 01-05 used Nano Banana (Gemini); not retroactively regenerated (Rule 1).
- **Initial output:** 1:1 square (1024×1024).
- **Critical step:** Convert to 16:9 widescreen (1920×1080) using PIL center-crop-and-scale before
  video encoding — built into `generate_cover.py`'s `to_16x9()` step. This prevents YouTube from
  classifying the video as a Short.
- **File naming:** `[Track Name] ([Version]) - Cover.png`

### Phase 4 — AI Video Generation & Encoding (Agent Task — Hugging Face + FFmpeg)
The video is a chain of short AI-generated scene clips aligned to the track's own lyric structure,
where each scene's last frame is exactly the next scene's first frame (a continuous shot). Tooling
lives in `_tools/videogen/` (mirrors `_tools/coverart/`'s pattern).

**Redesigned 2026-07-29 into a per-action, human-gated flow** (per explicit user instruction: "in
each and every step there should be human intervention... before it starts to exhaust GPU the
configurations and specs to be verified and explained very well to the user before he gives a go
ahead"). This is now four steps, each with its own halt — the agent must show the listed spec and
get explicit go-ahead before spending any ZeroGPU quota. **Never skip or merge these halts, even
under time pressure or an eager user — this rule exists specifically to prevent unattended quota
spend.**

- **Step 1 — Model Selection (ONE halt, full spec, before anything else).** Agent presents every
  candidate video model and the image/keyframe model with full technical spec (Space ID, max clip
  duration, ZeroGPU duration ceiling, resolution, negative-prompt support, integration status) and
  waits for the user to pick. Candidates (from `_tools/MODEL_RESEARCH.md` §1.1a, superseded for the
  currently-wired models by the 2026-07-31 switch below):
  - **Current production video model: `r3gm/wan2-2-fp8da-aoti-preview-2c`** (`/generate_video`) —
    switched 2026-07-31 from `multimodalart/wan-2-2-first-last-frame`, per explicit user-supplied,
    tested call signature. **10.0s/clip ceiling** (up from 5.1s — roughly halves the scenes/keyframes
    a track needs at the same chunk size; re-run `plan_scenes.py` with a larger `--chunk-seconds` to
    take advantage), real `negative_prompt` support, **32fps** (`frame_multiplier`, up from the old
    Space's fixed 16fps — pass this as an **int**, not a string; a string value fails
    `gradio_client`'s strict choice-membership check even for a valid value, found 2026-07-31). Real
    signature: `predict(input_image, last_image, prompt, steps, negative_prompt, duration_seconds,
    guidance_scale, guidance_scale_2, seed, randomize_seed, quality, scheduler, flow_shift,
    frame_multiplier, safe_mode, video_component)`. Per-call ZeroGPU duration **not yet
    independently confirmed** for this Space — re-probe with `--probe-api` before trusting old cost
    estimates.
  - **Current production keyframe model: `black-forest-labs/FLUX.2-klein-4B`** (`/infer`) — switched
    2026-07-31 from FLUX.1 Kontext [dev], per explicit user-supplied, tested call signature. Real
    signature: `predict(prompt, input_images, mode_choice, seed, randomize_seed, width, height,
    num_inference_steps, guidance_scale, prompt_upsampling)`. `input_images` is a **Gallery**
    component (`[{"image": handle_file(...), "caption": None}]`, not a bare file list) — pass an
    **empty list** for a `fresh` (pure text-to-image, no reference) call, one entry for a `generate`
    (edit-chain) call. `width`/`height` are **fixed request values** (1024×576, still 16:9) — unlike
    FLUX.1 Kontext, output is NOT derived from the reference image's own size, so `crop_to_16x9()`
    is doing real resizing work again, not just a safety net. `mode_choice="Distilled (4 steps)"`,
    `prompt_upsampling=True` per the supplied example (a deliberate departure from FLUX.1 Kontext's
    upsampling-off setup — worth watching for prompt drift). ZeroGPU cost is an **estimate (~60s),
    not confirmed** for this Space.
  - **`generate_keyframes.py` now supports a `fresh` mode** (added 2026-07-31) alongside `generate`
    (edit-chain) and `hold` (file copy) — a section-opening tableau with no reference image, needed
    by the Approach A visual redesign (see `gamblers-proof-visual-redesign.md` memory /
    `VISUAL_REDESIGN_DESIGN.md`). Previously authored into `keyframe_prompts.md` but not wired into
    the script; the mode dispatch in `generate_keyframes.py`'s `main()` now branches on `fresh` the
    same way it already did on `hold`, before the reference-dependent logic runs.
  - **HunyuanVideo-1.5** — **confirmed invalid for this pipeline (not just "not yet integrated"),
    live-probed 2026-07-29:** its real API is single-image conditioning only
    (`predict(input_image, prompt, length, steps, shift, seed, guidance, do_rewrite, ...)`), no
    end-frame parameter on any mirror checked — it structurally cannot do the first+last-frame
    chaining this pipeline's continuity design depends on, regardless of integration work. Do not
    present it as a live Step 1 option; it's excluded on capability grounds, not cost or maturity.
  - **LTX-2.3** — real first+last-frame conditioning exists, but **only via a third-party
    community Space, not Lightricks' official one**: `linoyts/LTX-2-3-First-Last-Frame`
    (`predict(first_image, last_image, input_audio, prompt, duration, enhance_prompt, seed,
    randomize_seed, height, width)`, confirmed 1.0–10.0s duration range, fixed 75s ZeroGPU
    ceiling) — the official `Lightricks/LTX-2-3` Space has no end-frame parameter at all.
    **Tested 2026-07-30 on *The Gambler's Proof*: failed twice** (a silently null video output,
    `(None, seed)`, no exception either time — first with `input_audio=None`, then again with a
    real silent WAV, ruling that theory out too). Not disqualified outright — a third-party Space
    having a bad night doesn't prove it's always broken — but this is a real reliability data
    point, not just an integration gap; note it plainly if a future Step 1 considers LTX-2.3
    again, and consider a fresh diagnostic pass before trusting it for a full track.
  - **Cost estimates above pre-date the 2026-07-31 model switch and are stale** — the old ~4.98
    PRO-quota-day estimate was built on Wan's 5.1s ceiling and the old keyframe Space's confirmed
    65s; both changed. Re-run `plan_scenes.estimate_cost` against the new 10.0s ceiling and treat
    per-call ZeroGPU durations for both new Spaces as unconfirmed until a real batch has run — say
    this plainly at Step 1 rather than repeating the old number.
- **Step 2 — Scene Breakdown (ONE halt, full spec, before any generation).** Chunk-size menu is
  bounded by Step 1's chosen model's real ceiling (`plan_scenes.VIDEO_MODEL_CEILINGS`); the chosen
  chunk size re-runs the day-cost estimate live (`plan_scenes.estimate_cost`, same formula as
  `MODEL_RESEARCH.md` §2.3) since finer chunking directly increases total spend. Agent, acting as a
  music-video director tracking current visual trends, authors **two separate things per scene**
  into JSON files passed to `plan_scenes.py`: `--visual-beats <file>` (a static,
  object/environment-only visual composition per section — never raw `beat_text`, which is a
  sentence about a *person* and reliably produces a human figure regardless of any faceless
  disclaimer, discovered 2026-07-29 on *The Gambler's Proof*) and `--scene-actions <file>` (what
  *happens* between this keyframe and the next — becomes Step 4's motion prompt, distinct from the
  keyframe's static composition). Run `plan_scenes.py`, show the full scene-by-scene table (section
  → lyric excerpt → visual → transition action → duration → cost estimate) and ask explicitly
  whether each visual matches the lyric at that point. Nothing generates until confirmed.
- **Step 3 — Sequential Edit-Chain Keyframes (a halt before EACH keyframe, not a batch).**
  `generate_keyframes.py` now generates exactly **one** keyframe per invocation via
  FLUX.2-klein-4B (switched 2026-07-31, see Step 1), editing the *previous* keyframe (its
  `input_images` reference) rather than generating independently — keyframe N+1 depends on N, so
  a bad keyframe must be caught before it propagates. A `fresh` keyframe (section-opening
  tableau, no reference) skips this dependency and gets its own halt like any other.
  For every keyframe: run `--spec-only` (prints the exact edit prompt, reference image, resolution,
  steps/guidance, estimated ZeroGPU-seconds — no API call), show it to the user, get go-ahead, run
  for real with `--only-index N`, show the resulting image, **then halt again before N+1.** No
  `--workers`/concurrency here anymore — this replaced the pre-2026-07-29 concurrent-independent
  design specifically to get real image-conditioned continuity instead of a text-only style-lock.
  Once every keyframe is done, halt once more for the user to review the full set before Step 4.
- **Step 4 — Parallel Video Clip Generation (ONE halt, full batch spec, before the whole batch).**
  Every keyframe already exists and clips are independent of each other, so this halt covers the
  *entire* batch, not one clip at a time. Run `generate_scenes.py --spec-only` (prints every clip's
  start/end keyframe pair, motion prompt — now each scene's `transition_action`, not the
  destination keyframe's static prompt — duration, and the aggregate estimated ZeroGPU cost, no API
  calls), show it, get one go-ahead, then run for real: `r3gm/wan2-2-fp8da-aoti-preview-2c` per
  scene (switched 2026-07-31, see Step 1; 10.0s ceiling, 32fps), `--workers` default 4 (clips are
  independent, concurrency is safe here), concatenation strictly ordered after all clips finish,
  duration reconciled against the real audio length, scaled to 1920×1080 → mux with the `.wav` via
  the FFmpeg pipelines below.
- **Access order underneath every step (unchanged):**
  1. **Hugging Face MCP first** (`mcp__claude_ai_Hugging_Face__*`, agent-level — requires the user's
     one-time OAuth; an MCP call isn't reachable from a plain Python subprocess, so scripts never
     attempt it themselves).
  2. **Token-based script fallback** — `_tools/videogen/` scripts call the same public ZeroGPU Spaces
     via `gradio_client` + `HUGGING_FACE_TOKEN` (env var, `HUGGING_FACE_TOKEN.txt` at repo root, or
     `.env` — mirrors `GEMINI_API_KEY`'s loading pattern; never print the token).
  3. **Paid Inference Providers — opt-in only, off by default:** a script can't know/cap the real
     dollar cost of a paid call, so the only way to guarantee a spend limit is to not spend by
     default. `--allow-paid-fallback` must be passed explicitly to permit it. **This is a separate
     gate from the per-step halts above** — even with explicit per-step go-ahead, paid fallback
     still needs its own separate authorization (see the memory rule: always check ZeroGPU
     exhaustion and stop to ask before any paid HF fallback, never auto-proceed).
  4. **Stop and wait** — no silent degradation. If ZeroGPU is exhausted mid-step, tell the user
     plainly and wait for quota reset or explicit paid authorization. Expect this mid-track — see
     Step 1's real cost numbers above; one track's video may legitimately span multiple days. This
     is expected, not an error.
  - **Transient "GPU busy right now" errors auto-retry** (3x, exponential backoff 15s/30s/60s)
    instead of being treated as exhaustion — `hf_client.resolve_or_stop` tells these apart from real
    quota exhaustion by error message. A genuine app error is not retried and propagates immediately.
- **Faceless Images — hard constraint, not a style preference** (added 2026-07-29 per explicit
  user instruction): every generated image — cover art and every scene keyframe — must never
  contain a human face or close-up portrait, ever; the video is faceless as a direct consequence
  since it's built entirely from these images. **Enforcement is asymmetric:** FLUX.2-klein-4B
  (images, like the rest of the FLUX family) has no negative-prompt parameter at all — the positive
  prompt is the only lever, and a repeated "no face"-style prohibition list actually produced faces
  anyway (a known diffusion-model pitfall — negated tokens still get attention); the sequential-edit
  prompt template stays short and mostly-affirmative. `r3gm/wan2-2-fp8da-aoti-preview-2c` (video)
  does support a real `negative_prompt`, which explicitly lists face/person/portrait terms as a
  second defense layer. If a generated frame still contains a visible face, discard and regenerate
  it (Step 3's per-keyframe halt is exactly the point where this should be caught, before it
  propagates forward).
- **Pipeline summary (see Steps 1–4 above for the full halt-by-halt detail):** model selection →
  scene/keyframe planning (`plan_scenes.py`) → sequential edit-chain keyframes
  (`generate_keyframes.py`, one at a time via FLUX.2-klein-4B, `fresh`/`generate`/`hold` modes) →
  parallel scene clips (`generate_scenes.py`, one batch via `r3gm/wan2-2-fp8da-aoti-preview-2c` or
  whichever model was chosen and integrated) → concatenate/reconcile duration/scale to 1920×1080 →
  mux with the `.wav` via the FFmpeg pipelines below.
- **Compile automatically:** Proactively run both FFmpeg mux commands in the background (async
  execution) once the silent video exists, provided `ffmpeg` is on PATH.
- **Pipelines:** Two MP4 formats (silent AI video + audio, metadata embedded).
  - **Pipeline A (Lossless):** `-c:a copy` (RAW WAV stream, highest quality archive).
  - **Pipeline B (320kbps):** `-c:a aac -b:a 320k` (AAC compressed, universal compatibility).
- **Video codec:** `-c:v libx264 -pix_fmt yuv420p` (all videos; no `-shortest`/`-loop` needed since
  `generate_scenes.py` already matches the video to the audio's exact duration).
- **Metadata block** (customize per track, use `-metadata:g` global flag for Windows Details-tab compatibility):
  ```
  -metadata:g title="[Track Title]"
  -metadata:g artist="Rishav Saigal"
  -metadata:g author="Rishav Saigal"
  -metadata:g copyright="2026 Rishav Saigal"
  -metadata:g genre="[Genre String]"
  -metadata:g date="2026"
  -metadata:g encoder="Rishav Saigal"
  -metadata:g comment="[Short description. Flow Music link: https://...]"
  ```
- **Command template:** Run both via `cmd /c` with escaped quotes; see AGENTS.md Phase 4 for full
  reference commands (Machine Minds Ignite is the historical pre-AI-video worked example — a static
  loop, kept as-is per Rule 1, not retroactively regenerated).
- **File naming:** `[Track Name] ([Version]) Video Lossless.mp4`, `[Track Name] ([Version]) Video 320kbps.mp4`
- **Critical:** Never overwrite source `.wav`; write to new output paths.
- **Scope:** forward-only, like Rules 9-10 — does not retroactively regenerate already-released tracks' videos.

### Phase 5 — YouTube Upload Package (Agent Task)
- **Skill:** Apply [.agents/skills/youtube-optimizer/SKILL.md](.agents/skills/youtube-optimizer/SKILL.md).
- **Title format:** `[Track Name] – [Subtitle / Theme Tagline] (Official [Genre Label])`
- **Description template:**
  ```
  🚀 [Hook sentence — what is this track about, what feeling does it evoke?]

  [2–3 sentence expanded description of the theme and journey.]

  ---
  🎵 Listen / Stream the Original Track:
  [Flow Music URL]

  ---
  🛠️ CREDITS & PRODUCTION:
  • Composed & Produced by: Rishav Saigal
  • Production Platforms: Google Flow Music & Hugging Face
  • Genre: [Genre String]

  © 2026 Rishav Saigal. All rights reserved.

  [10–15 relevant hashtags]
  ```
- **Upload attributes:** Category = Music; Made for Kids = No; uncheck "TV Screens" ad device.
- **Tags:** Track name, artist name, "Flow Music", genre keywords, AI/tech keywords (AI Music, Generative AI, Machine Learning), motivational keywords.
- **Important:** No angled brackets `<` or `>` in descriptions (YouTube rejects as unsafe HTML). Use "at least" instead of `>=`.
- **No empty link placeholders:** Before completing, verify all URLs (YouTube, Flow Music) are provided; if missing, ask the user.

### Phase 6 — LinkedIn Promotional Post (Agent Task)
- **No tech-stack references:** Focus on human story, math concepts, creative release. Do not mention Flow Music, Hugging Face, Nano Banana, Google, Gemini, etc. in the post itself.
- **SEO optimization:**
  - Front-load primary keyword + hook in first 140 chars (before "...see more" cutoff).
  - Use exactly **3–5 hashtags** (not 15+; LinkedIn penalizes hashtag stuffing) — mix of B2B tech, statistics/math, and professional tags.
  - Conclude with an open-ended, thought-provoking question to drive comment replies (LinkedIn's strongest ranking signal).
- **Scannable structure:** 1–2 sentence paragraphs, clean line breaks for readability (dwell time).
- **Template:**
  ```
  [Hook line containing primary concept keyword — under 140 characters]

  [What you made — track name + emotional-mathematical theme. 🚀🔥 emojis okay.]

  [Core narrative — scannable bullet points: the math concept + historical human connection.]

  Check out the quick video breakdown here: [YouTube Video Link]

  [Open-ended question to drive comment replies]

  #[PrimaryConceptKeyword] #[ProfessionalTopicTag] #[IndustryTag] #[CreativeReleaseTag]
  ```
- **File:** Create or update `LINKEDIN_POST.md` in track folder.

### Phase 7 — LinkedIn Newsletter Article (Agent Task)
- **Skill:** Apply [.agents/skills/article-writer/SKILL.md](.agents/skills/article-writer/SKILL.md) in full.
- **Structure:** Headline + video embed | hook | biography | concept explanation (no formulas) | creative rationale + lyrics.
- **File:** `ARTICLE.md` in track folder.

---

## Repository Structure

### Series & Track Organization
- **`The <Topic> Series/`** — 12 topic series (Statistics, ML, Deep Learning, NLP, Optimization, etc.).
  - Each series contains `SERIES_PLAN.md` (source of truth for all tracks in the series).
  - Volume folders: `Vol N - <Name>/` — **the exact name is whatever `SERIES_PLAN.md` and `STATUS.md` already use** (e.g. `Vol 1 - The Foundation/`, not an inferred/paraphrased variant). **Always `Glob`/`Read` the series folder and cross-check `STATUS.md`/`SERIES_PLAN.md` before writing a new path — never guess a volume or track folder name.**
  - Track folders: `NN - <Track Name>/` (two-digit zero-padded number, space-hyphen-space, exact title with apostrophes preserved — e.g. `04 - The Reverend's Secret/`).

### Per-Track Folder Contents (Post-Release)
After all 7 phases, a track folder contains:
- `LYRICS.md` — Lyric script with tags and vocal guides.
- `<Track Name> (Unified V[N]).wav` — Lossless master audio.
- `<Track Name> ([Version]) - Cover.png` — 16:9 cover art.
- `<Track Name> ([Version]) Video Lossless.mp4` — Lossless archive video (Pipeline A).
- `<Track Name> ([Version]) Video 320kbps.mp4` — Compressed distribution video (Pipeline B).
- `YOUTUBE_METADATA.md` — YouTube upload package (title, description, tags).
- `LINKEDIN_POST.md` — LinkedIn promotional post copy.
- `ARTICLE.md` — LinkedIn Newsletter article.

### Project-Level Files
- **`SERIES_PLAN.md`** (per series) — **Single source of truth** for each track's verified biography, concept, genre blend, emotional arc, and real-life scenario. Includes **Validated Fact Corrections** table.
  - *Golden rule:* Draw all story beats from here; never invent historical facts.
- **`STATUS.md`** — Launch dashboard: every released track, its release date, YouTube URL, and LinkedIn URL.
- **`CHANGELOG.md`** — Keep-a-Changelog log; **all significant asset/config changes must be logged here** with date, type (Added/Changed/Fixed), and description.
- **`_brand/`** — Banner, logo, profile picture, watermark.
- **`_tools/analytics/`** — Python analytics toolkit (CSV import, performance analysis, content planning).
- **`Archive/`** — Reference release "Machine Minds Ignite" (original prototype).

## File Naming & Asset Hierarchy

### Naming Convention
All production assets follow: `[Track Name] ([Version]) [Variant].[ext]` — the same `[Version]`
tag across every variant of one track (audio, cover, both videos).
- Examples:
  - `Gauss Epicenter (Unified V2).wav` (lossless master)
  - `Gauss Epicenter (Unified V2) - Cover.png` (artwork)
  - `Gauss Epicenter (Unified V2) Video Lossless.mp4` (video archive)
  - `Gauss Epicenter (Unified V2) Video 320kbps.mp4` (video distribution)
- **Known drift (documented, not corrected — released assets, Rule 1):** Tracks 01–03 use a
  different `[Version]` tag for the cover than for the audio/video: `01 - Poor Man's Prince`
  (cover `V1`, audio/video `Extended`), `02 - The Weight of Everything` (cover `V1`, audio/video
  `Operatic V2`), `03 - Sleep Fifteen More Minutes` (cover `V1`, audio/video `Alt Take`). Tracks
  04 onward are consistent. Flagged 2026-07-29 during a structure-optimization pass; left as-is
  since these are already-released, YouTube-linked binary assets — do not rename them without
  explicit user confirmation.

### Audio Quality Hierarchy (Respect This Order)
1. `.wav` — Lossless master (highest quality, source of truth).
2. Lossless `.mp4` — Lossless video + audio container.
3. `320kbps .mp4` — High-quality compressed video.
4. `.m4a` — AAC compressed audio standalone.
5. `.mp3` — Standard distribution audio (lossy).

### FFmpeg Encoding Reference

Both pipelines use: `-c:v libx264 -tune stillimage -pix_fmt yuv420p -shortest` for video, with input: 16:9 cover PNG (1920×1080) looped over source WAV.

**Pipeline A (Lossless Archive):**
```bash
ffmpeg -loop 1 -i "[Cover PNG]" -i "[WAV]" -c:v libx264 -tune stillimage -c:a copy -pix_fmt yuv420p [METADATA] -shortest "[Output] Video Lossless.mp4"
```

**Pipeline B (320kbps Distribution):**
```bash
ffmpeg -loop 1 -i "[Cover PNG]" -i "[WAV]" -c:v libx264 -tune stillimage -c:a aac -b:a 320k -pix_fmt yuv420p [METADATA] -shortest "[Output] Video 320kbps.mp4"
```

See AGENTS.md Phase 4 for full metadata block template and reference commands.

### Critical Cover Art Rule
- `generate_image` outputs 1:1 (1024×1024).
- **Must convert to 16:9 (1920×1080)** via PIL center-crop-and-scale before video encoding.
- Reason: YouTube classifies short videos with square images as Shorts; 16:9 prevents this.
- Convert using Python one-liner or command in Phase 3 above.

## Non-Negotiable Behavioral Rules

### 1. Data-Loss Prevention
- Treat every `.wav`, `.mp4`, `.mp3`, `.m4a`, `.png` as **read-only production assets**.
- **Never delete, overwrite, or modify** audio/video/image files without explicit user confirmation.
- Always write FFmpeg outputs to **new paths**; never overwrite source `.wav`.

### 2. Explicit User Consent Per Track
- **Never generate lyrics, cover art, YouTube packages, or other deliverables for a new track unless the user explicitly requests it.**
- Stay focused on the current active track until directed otherwise.
- Rule ensures AGENTS.md Phase 7 requirement: *"Confirm with the user before generating the actual song."*

### 3. No Empty Link Placeholders
- **Never ship `[YouTube Video Link]`, `[Flow Music URL]`, `TBD`, or similar placeholders** in final output.
- Before finalizing any phase output containing URLs, verify each link is available:
  - If provided in conversation → use it.
  - If missing → **stop and ask the user to provide it** before continuing.
- Applies to: YouTube video URLs, Flow Music track URLs, LinkedIn post URLs, and other external references.

### 4. Historical Fidelity
- **Draw all story beats and biographical facts only from the track's `SERIES_PLAN.md` and its Validated Fact Corrections table.**
- Do not invent, assume, or hallucinate historical facts.
- Example: If a mathematician's life is described in SERIES_PLAN, use that; if you need dates or details not in SERIES_PLAN, ask the user.

### 5. Changelog Discipline
- **Log all significant changes to project assets or configuration in `CHANGELOG.md`.**
- Use Keep-a-Changelog format: date, change type (Added/Changed/Fixed/Removed), and description.
- Include AI generation tool, model, and prompt (if available) for new AI-generated assets.
- Examples: "Added [Track Name] cover art (Nano Banana, prompt: [...])", "Added Phase 4 video encoding (FFmpeg, Lossless + 320kbps pipelines)".

### 6. AI Generation Tracking
- When new AI-generated assets are created, log the tool, model, and prompt in CHANGELOG.md.

### 7. No YouTube Shorts Classification
- Always use **16:9 cover art (1920×1080)** in FFmpeg commands to force YouTube to classify videos as standard horizontal content, not Shorts.
- Convert 1:1 images to 16:9 before encoding (see Phase 3 above).

### 8. Code & Script Standards
- Any scripts generated for audio/video processing should use **Python** (preferred) or **Bash**.
- Do not generate scripts that modify original files in-place; always write to a new output path.
- Document all FFmpeg or audio-processing commands used.

### 9. Approved Genre Palette (All Future Track Production)
- **All new/future tracks must be composed using only these five genre categories: Electronic Dance Music (EDM), Pop, Rock, R&B and Soul, and Country.** A track's genre blend may combine two or more of these five, but must not draw on genres outside this list (e.g. Baroque, Gothic, Industrial, Classical, Choir, Metal — even if the track's prior analytics performance favored one of these).
- **This overrides the `Genre Blend` field in `SERIES_PLAN.md` for any track not yet produced.** When applying the Dynamic Adaptation Principle (Phase 1) or the `lyrics-creator` skill, translate the track's emotional arc/theme into a blend of these five genres rather than whatever SERIES_PLAN.md lists.
- **Scope:** Forward-looking only. Does **not** retroactively re-record or re-encode already-released tracks unless explicitly requested (Rule 1).
- **Do not bulk-edit all 12 series' `SERIES_PLAN.md` files** to match this palette without being explicitly asked — that's a 180-track scope change. Apply the palette at the point of lyric/production instead.

### 10. Storytelling Lyric Standard (All Future Lyrics)
Every lyric must follow these four confirmed principles (full detail in `.agents/skills/lyrics-creator/SKILL.md` Section 5):
1. **Clear chronological arc** — beginning→middle→end the listener can follow like a short film; always clear where they are in the subject's life. No fragmented timeline unless the user asks.
2. **Vivid but clear language** — concrete images in everyday words, understandable on first listen; rewrite any line that needs re-reading to parse.
3. **Math kept, but as feeling** — teach the concept through the subject's emotion and story (Formula-to-Flow), never as a lecture; translate the equation into a felt human metaphor. Avoid textbook framings ("Let us write down the math of…").
4. **One clear emotional spine** — a single human dilemma (e.g. faith vs. reason) stated plainly in the chorus hook so it recurs as the song's central question.

Canonical worked example: `The Statistics Series/Vol 1 - The Foundation/05 - The Night of Fire/LYRICS.md`.

### 11. AI Image/Video Generation — Access, Budget, and Models (Phases 3 & 4)
- **Token:** `HUGGING_FACE_TOKEN`, read from the env var, `HUGGING_FACE_TOKEN.txt` at the repo root, or `.env` (shared loader: `_tools/hf_client.py`, used by both `_tools/coverart/` and `_tools/videogen/`). **Never print or log it.**
- **Access order, always in this sequence, for both Phase 3 (cover art) and Phase 4 (keyframes + scene video):** (1) Hugging Face MCP (`mcp__claude_ai_Hugging_Face__*`, agent-level, needs the user's one-time OAuth) → (2) the relevant `_tools/` script via `gradio_client` + the token → (3) one paid Inference Providers call as a last resort → (4) **stop and wait**. No silent fallback to a lesser method at any point. **This access order is layered underneath Phase 4's four per-step human-gated halts (see Phase 4 above) — it governs how a single already-approved call resolves, not whether to ask before making it.**
- **Models — cover art and scene keyframes are now DIFFERENT models (changed 2026-07-29, reversing the prior "identical model/Space for both" decision):** Phase 3 cover art can stay on FLUX.1 Krea [dev] (`black-forest-labs/FLUX.1-Krea-dev`, live MCP Space `mcp-tools/FLUX.1-Krea-dev`, non-commercial license) or whatever Step 1 confirms; Phase 4 scene keyframes use **FLUX.2-klein-4B** (`black-forest-labs/FLUX.2-klein-4B`) specifically for its reference-image (`input_images`) conditioning, which pure-T2I Krea-dev doesn't have — per explicit user instruction 2026-07-29, keyframe continuity must come from a real sequential **edit-chain** (each keyframe generated by editing the previous one, changing only the delta), not a shared text style-lock alone. **Switched to FLUX.2-klein-4B on 2026-07-31** (from FLUX.1 Kontext [dev], which itself replaced FLUX.2-dev on 2026-07-30 after FLUX.2-dev's public Space failed 3/3 real calls with a persistent `AcceleratorError`), per explicit user-supplied, tested call signature: `predict(prompt, input_images, mode_choice, seed, randomize_seed, width, height, num_inference_steps, guidance_scale, prompt_upsampling)`. `input_images` is a **Gallery** component (`[{"image": handle_file(...), "caption": None}]`) — an empty list drives the newly-added `fresh` (pure T2I) mode, one entry drives `generate` (edit-chain). `width`/`height` are **fixed request values** (1024×576, 16:9) — unlike FLUX.1 Kontext, output is NOT derived from the reference image's own resolution, so `crop_to_16x9()` does real resizing again. `mode_choice="Distilled (4 steps)"`, `prompt_upsampling=True`. No negative-prompt parameter (same FLUX-family limitation). ZeroGPU duration is an **estimate (~60s), not confirmed** for this Space. `r3gm/wan2-2-fp8da-aoti-preview-2c` (switched 2026-07-31 from `multimodalart/wan-2-2-first-last-frame`) remains the default scene-clip model (first+last-frame conditioning via `input_image`/`last_image`, confirmed ceiling **10.0s per scene** at **32fps** — `frame_multiplier` must be passed as an int, not a string, or `gradio_client`'s choice-membership check rejects it even for a valid value) — currently the only production-ready option after HunyuanVideo-1.5 was confirmed incapable of FLF2V conditioning at all and LTX-2.3's community FLF2V Space failed twice in a real 2026-07-30 test; see Phase 4 Step 1 for the full model menu and honest cost/reliability comparison. Cost estimates predating 2026-07-31 are stale (built on the old 5.1s ceiling and old keyframe Space's confirmed 65s) — re-derive before quoting a day-cost figure.
- **License note:** FLUX.1 Krea [dev] (if still used for cover art) is under Black Forest Labs' non-commercial license — accepted deliberately for this monetized channel in favor of quality (confirmed 2026-07-29). FLUX.2-klein-4B is also FLUX-family (same non-commercial-ish license category already accepted on this channel; not independently re-confirmed against Black Forest Labs' current terms as of the 2026-07-31 switch — verify before treating this as settled if it matters for a release). `FLUX.1-schnell` (Apache-2.0) remains the documented fallback if either license needs revisiting.
- **Faceless Images — hard constraint, not a style preference** (added 2026-07-29 per explicit user instruction): every generated image — cover art and every scene keyframe — must never contain a human face or close-up portrait, ever; the video is faceless as a direct consequence since it's built entirely from these images. **Enforcement is asymmetric:** FLUX.2-klein-4B (images, like the rest of the FLUX family) has no negative-prompt parameter at all — a repeated "no face"-style prohibition list actually produced faces anyway (a known diffusion-model pitfall), so the prompt stays short and mostly-affirmative. `r3gm/wan2-2-fp8da-aoti-preview-2c` (video) does support a real `negative_prompt`, which explicitly lists face/person/portrait terms as a second defense layer. If a generated frame still contains a visible face, discard and regenerate it — Phase 4 Step 3's per-keyframe halt is exactly where this should be caught, before a bad frame propagates forward through the edit-chain. **Also observed 2026-07-30 (a related but distinct failure mode, applies to any edit-chain model):** a real edit-chain call silently dropped two unmentioned background objects (playing cards, one of three dice) instead of a face — single-reference editing preserves overall style but not every object the prompt didn't explicitly re-affirm; worth re-stating "keep X, Y, Z unchanged" explicitly in edit prompts, not just the delta.
- **Per-step human intervention — hard constraint, not a suggestion** (added 2026-07-29 per explicit user instruction, see Phase 4 above for the full four-step breakdown): every action that is about to consume ZeroGPU quota halts first, shows the full technical spec (model/Space ID, resolution, guidance scale, steps, negative prompt, duration, estimated ZeroGPU-seconds/day-cost), and waits for explicit go-ahead. Never assume a step doesn't need confirmation, and never batch multiple GPU-consuming actions behind a single go-ahead beyond what Phase 4 explicitly allows (Step 4's single batch halt is the one deliberate exception, justified because clips are independent of each other — keyframes in Step 3 are not, and get a halt each).
- **Scope:** Forward-looking only, like Rules 9-10. Does not retroactively regenerate already-released tracks' cover art or videos.

### 12. Token/Budget Exhaustion Status Checks
When the user asks for the status of token/quota/budget exhaustion (Hugging Face or Claude), report on **both**, since they're separate systems:
- **Hugging Face:** Call `mcp__claude_ai_Hugging_Face__hf_whoami` to confirm which account is authenticated. Neither this MCP nor `_tools/hf_client.py` can query an actual remaining-quota number — Hugging Face doesn't expose one via API (confirmed while researching Rule 11/12). So also report: whether the MCP's `invoke` operation is currently enabled or disabled for this session (`gradio=none` disables it — observed disabled on 2026-07-29), and any quota-exhaustion errors actually hit this session by `_tools/coverart/` or `_tools/videogen/` runs (their `hf_client.resolve_or_stop` failure messages are the ground truth for "exhausted right now"). Point the user to https://huggingface.co/settings/billing for the authoritative live number — do not guess or estimate one.
- **Claude:** The agent cannot query its own token usage/cost. Tell the user to run the built-in `/cost` slash command in the Claude Code CLI, which reports the current session's token usage, cost, and duration directly from the harness.
- Do not present either as a single combined "budget" figure — they are unrelated systems with unrelated reset schedules; report them as two separate answers.

### 13. Git Branching Strategy & Sequential Merge Pipeline (`research` ➔ `release` ➔ `main`)
- **`release` Branch:**
  - **Role:** Production and release engineering only — authoring lyrics, master audio transcription/profiling, 1080p60 Manim videos, YouTube packages, LinkedIn newsletter articles, volume launches, and updating `STATUS.md`.
  - **Constraint:** Strictly **no experimental research** or exploratory prototyping on this branch.
- **`research` Branch:**
  - **Role:** R&D, pipeline optimization, and creative experimentation — optimizing video generation workflows, testing new image/video/audio AI models, benchmarking ZeroGPU efficiency, exploring novel storylines, prompts, faceless visual styles, and music generation techniques.
- **Sequential Promotion Pipeline & Non-Negotiable Gates:**
  1. **`research` ➔ `release`:** Merged **only when research is finalized and validated** (the new model, workflow, script, or optimization has been tested end-to-end, verified stable, and confirmed to enhance production).
  2. **`release` ➔ `main`:** Merged **only when one whole volume is complete** (all tracks in the volume have finished all 7 phases, all videos are live on YouTube, volume master LinkedIn article/post are authored, and dashboards are synchronized).
- Details in [.agents/rules/branching-strategy.md](.agents/rules/branching-strategy.md).

## Windows Shell & Terminal Commands

The environment is Windows with PowerShell. Terminal execution rules:

### Command Format
- **Always use `cmd /c "..."`** for terminal commands — never chain with PowerShell `&&`.
  - ✅ Correct: `cmd /c "git add . && git commit -m ""msg"" && git push"`
  - ❌ Avoid: PowerShell `&&` chaining (fails silently or errors due to execution policy).

### Quote Escaping
- **Escape inner double quotes by doubling them:** `""`  (not backslash `\"`).
  - ✅ Correct: `cmd /c "ffmpeg -y -i ""path\to\video.mp4"" ..."`
  - ❌ Avoid: `cmd /c "ffmpeg -y -i \"path\to\video.mp4\" ..."` (backslash breaks in PowerShell).

### Apostrophe Handling
- **Do NOT wrap the outer command in single quotes** if a path contains an apostrophe.
  - ❌ Avoid: `cmd /c '"Poor Man\'s Prince.wav"'` (causes parser error).
  - ✅ Correct: `cmd /c "ffmpeg -i ""Poor Man's Prince.wav"" ..."` (use double quotes + doubling).

### Silent Noise
- Silently ignore incidental shell warnings (e.g., `profile.ps1` security notice) when the underlying command succeeded.

### Session Tools
This session's own tools (Bash, PowerShell) default to Git Bash / PowerShell as described in the harness environment. The `cmd /c` convention above is the project's rule for commands documented here and for the user to reuse.

---

## Analytics Toolkit (`_tools/analytics/`)

A Python-based analytics pipeline ingests YouTube Studio CSV exports, correlates performance metrics against track metadata (genre blend, concept, emotional arc), and generates data-driven content plans and lyrics briefs.

### Setup
- Environment: `uv` (Python package manager, self-contained venv inside `_tools/analytics/`).
- Dependencies: `pandas`, `google-api-python-client` (legacy, not currently used).
- `.gitignore`: Ignores `.venv/`, `exports/`, `raw/`, `reports/`, `__pycache__/`, `*.pyc`.

### Workflow
1. **Import CSV:** Export per-video and traffic-source CSVs from YouTube Studio (Advanced mode) → drop into `exports/` → run `import_csv.py`.
   - Outputs: `raw/<date>/videos.csv`, `raw/<date>/traffic_sources.json`, `raw/<date>/manifest.json`.
2. **Analyze:** Run `analyze.py` → reads latest `raw/<date>/` → correlates performance against genre elements, top/bottom tracks, traffic sources.
   - Outputs: `reports/<date>_analytics.md` (human-readable), `reports/<date>_findings.json` (machine-readable).
3. **Plan:** Run `plan.py` → ranks unreleased tracks by genre fit, generates content plan and lyrics brief for top-ranked track.
   - Outputs: `reports/<date>_content_plan.md`, `reports/<date>_lyrics_brief.md`.

### Key Modules
- **`config.py`** — Paths, channel handle, seed metadata (STATUS.md parsing, SERIES_PLAN parsing).
- **`metadata.py`** — Parses STATUS.md video→track mapping, SERIES_PLAN creative metadata (genre_blend, emotional_arc, inventor, concept).
- **`import_csv.py`** — Reads YouTube Studio CSVs, detects richest per-video table, joins to metadata, outputs CSV + JSON.
- **`analyze.py`** — Correlates performance metrics against genres, derives findings (top performers, winning genres, traffic drivers).
- **`plan.py`** — Ranks planned tracks by genre fit, generates ranked content plan and lyrics brief for next track.

### Running Commands
```bash
cd _tools\analytics
uv run python import_csv.py    # reads exports/, writes raw/<date>/
uv run python analyze.py       # reads raw/<date>/, writes reports/<date>_*.md/json
uv run python plan.py          # reads latest reports/*_findings.json, writes content plan + lyrics brief
```

---

## Per-Track Workflow Checklist

When a user requests a new track, work through these phases sequentially:

- [ ] **Phase 1 — Lyric Script:** Apply `lyrics-creator` skill in full. Write script with narrative structure, AI tags, vocal guides. Verify historical facts from SERIES_PLAN.
- [ ] **Phase 2 — Music Generation:** User pastes script into Flow Music, generates `.wav` master, downloads to track folder.
- [ ] **Phase 3 — Cover Art:** Generate via Hugging Face (MCP → `_tools/coverart/generate_cover.py` → paid fallback → stop and wait), converts to 16:9 (1920×1080) automatically, saves as `[Track] ([Version]) - Cover.png`.
- [ ] **Phase 4 — AI Video Generation & Encoding:** Plan scenes (`plan_scenes.py`), generate keyframes + scene clips via Hugging Face (MCP → script → paid fallback → stop and wait), assemble the silent video, then run FFmpeg Pipeline A (Lossless) and Pipeline B (320kbps) with metadata blocks. Write to new paths.
- [ ] **Phase 5 — YouTube Package:** Apply `youtube-optimizer` skill. Create title, description (no `<>` characters), tags, upload settings. Verify all URLs are real (no placeholders).
- [ ] **Phase 6 — LinkedIn Post:** Create scannable copy with 3–5 hashtags, open-ended question. No tech-stack references. Save to `LINKEDIN_POST.md`.
- [ ] **Phase 7 — Newsletter Article:** Apply `article-writer` skill in full. Create `ARTICLE.md` with headline, hook, biography, concept explanation, creative rationale + lyrics.
- [ ] **Logging:** Update `CHANGELOG.md` with all new assets, generation tools/models/prompts, and any configuration changes.

---

## Reference Commands & Links

- **Flow Music:** https://www.flowmusic.app
- **Hugging Face:** https://huggingface.co (FLUX.1 Krea [dev] for cover art, FLUX.2-klein-4B for keyframes, `r3gm/wan2-2-fp8da-aoti-preview-2c` for scene video — Phases 3 & 4)
- **Nano Banana:** https://nanobanana.ai (historical — tracks 01-05 only)
- **YouTube Studio Analytics:** studio.youtube.com → Analytics → Advanced mode
- **FFmpeg on Windows:** Ensure `ffmpeg` is in system PATH; run via `cmd /c`.
- **Python/uv:** Python 3.10+ required; `uv` auto-manages venv.

## Project Goals (Aspirational, Not Yet Built)

- Expand the AI Music Studio with additional AI-generated tracks across all 12 series.
- Set up an automated distribution pipeline for music platforms.
- Create a web-based showcase/portfolio for AI music.
- Explore integration with other music generation APIs (Suno, Udio, etc.).
