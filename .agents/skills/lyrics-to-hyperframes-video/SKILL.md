---
name: lyrics-to-hyperframes-video
description: >-
  Analyze song lyrics and optional Whisper/audio timelines to design a
  multi-level narrative storyboard and generate deterministic programmatic
  music videos using HeyGen HyperFrames (HTML, CSS, SVG, Canvas 2D, Three.js,
  GLSL, GSAP). Use when the user asks to turn lyrics into a storyboard, design
  a music video from lyrics or audio timestamps, or build a HyperFrames music
  video composition.
---

# Lyrics to HyperFrames Video

## Pipeline Position & Handoff

- **Phase:** `Phase 4` (Multi-Level Narrative Storyboard & Scene Manifest — Steps 1–4) and `Phase 6` (HyperFrames Video Composition, Director QA & Master Render — Step 5) of the 9-Phase Sequential Volume Production Pipeline (`.agents/AGENTS.md`).
- **Entry Gate:**
  - *Phase 4A (Optional Pre-Audio Provisional Draft):* `Phase 1` `LYRICS.md` alone (estimated bar counts, `provisional: true` in `scenes.json`).
  - *Phase 4B (Frame-Locked Storyboard):* `Phase 1` `LYRICS.md` + `Phase 3` `audio_timeline.json` (`100%` verbatim `LYRICS.md`, `0` hallucinations, word-level timestamps & BPM) → produces `STORYBOARD.md` + `scenes.json` (`provisional: false`).
  - *Phase 6 (Video Render):* Frame-locked `STORYBOARD.md` + `scenes.json` + `audio_timeline.json` + master `.mp3`/`.wav` + `assets/audio_features.json`.
- **Exit Gate:**
  - *Phase 4:* `STORYBOARD.md` (Storyboard Grid Table) + machine-readable `scenes.json` covering `0.00s` to track end.
  - *Phase 6:* `npx hyperframes lint` (`0` errors) → `npx hyperframes check` (`0` errors) → `npx hyperframes snapshot` + Independent Video Director Review (`VERDICT: TOP CLASS (PASS)`) → `1080p60` master `.mp4` + `[Web 320kbps].mp4` (`+faststart`) + `qa_frames_hf/` stills verified via `ffprobe`.
- **Next Phase Handoff:** After `Phase 4`, advance to `Phase 5` [`point-cloud-cover-artist`](../point-cloud-cover-artist/SKILL.md) (which aligns 4K cover art to the hero motif & palette in `STORYBOARD.md` / `scenes.json`); after `Phase 6`, advance to `Phase 7` [`youtube-optimizer`](../youtube-optimizer/SKILL.md) + `_tools/qa/audit_volume.py`.
- **Studio Windows / WebGL2 Render Reference:** See [`references/studio-render-guide.md`](./references/studio-render-guide.md) for Windows headless Chrome flags, monotonic audio-phase integration, 1M-dot `gl_VertexID` + 6-DOF 3D camera patterns, and the Independent Video Director Review Gate.

---

Transform song lyrics and timing data into a multi-level story design, a frame-locked visual storyboard, and runnable HeyGen HyperFrames HTML compositions for deterministic MP4 rendering.

## When to Use

- The user provides song lyrics (with or without Whisper JSON, BPM, or audio timestamps) and wants a music video storyboard.
- The user wants multi-level lyric story design (macro arc, section beats, and word-level micro-triggers).
- The user wants to generate or scaffold a deterministic, beat-synced music video using HyperFrames (`heygen-com/hyperframes`).

## Steps

### 1. Ingest Lyrics and Timing Data

Extract the musical structure and timing grid before designing visuals:

- Parse song metadata: title, genre, mood, BPM, total duration, and target FPS (default `30 FPS` for draft, `60 FPS` for final).
- If a word-level transcript JSON (such as Whisper output / `audio_timeline.json`) is provided, compute exact frame ranges (`frame = round(seconds * fps)`), beat duration (`60 / bpm`), instrumental pockets (gaps between segments), and special flags (such as `is_chorus` or `is_hero`).
- If no audio timeline is provided, estimate bar counts from the lyric sections and mark timestamps as provisional (`provisional: true`) until audio is supplied.

### 2. Build Multi-Level Lyrics Story Design

Analyze the lyrics across three nested levels so the video has narrative cohesion rather than random visualizer effects:

- **Level 1 - Macro Narrative Arc:** Define one continuous visual metaphor or spatial anchor (such as a fixed horizon line, evolving mathematical curve, or camera journey) that carries the entire song from intro to outro.
- **Level 2 - Section Story Beats:** Map each musical section (`Intro`, `Verse`, `Pre-Chorus`, `Chorus`, `Drop`, `Bridge`, `Outro`) to a distinct visual state, palette shift, and camera/motion energy that mirrors the song's dynamics.
- **Level 3 - Micro Word and Beat Triggers:** Attach concrete deterministic events to key lyric words, beat boundaries, and hero cues (for example, shockwaves on hook words, opacity ramps on risers, or impact shakes on key phrases). Normalize word animations by each word's actual duration so fast lines never clip.

### 3. Enforce HyperFrames Visual Feasibility

Default to 100% pure-code deterministic visuals unless the user explicitly provides or requests static illustrated backplates:

- Design every scene using web-native primitives that HyperFrames renders cleanly in headless Chromium: SVG paths and typography, Canvas 2D physics/plots, Three.js geometries and `InstancedMesh`, GLSL fragment/vertex shaders, CSS 3D transforms, and GSAP timelines.
- Avoid designing painterly characters, complex human anatomy, or photorealistic environments as pure-code scenes. If the user wants painterly art, explicitly switch to a hybrid workflow (static image backplates in `assets/` layered with code-driven motion graphics).

### 4. Output the Storyboard Blueprint and Scene Manifest

Present the directorial plan in two forms:

- **Storyboard Grid Table (`STORYBOARD.md`):** A panel-by-panel breakdown (such as a 4×3 grid for 12 scenes) listing `Panel ID`, `Section`, `Timecode`, `Frame Range`, `Visual Composition`, `Deterministic Tech Stack`, and `Word/Beat Micro-Triggers`.
- **Machine-Readable `scenes.json`:** A JSON manifest containing `fps`, `bpm`, `beat_duration_sec`, `total_frames`, `provisional`, shared layout anchors, and an array of `scenes` objects with `start`, `end`, `mode`, `palette`, and `hero_cues`.

### 5. Generate HyperFrames Compositions

Reference the storyboard and `scenes.json` to scaffold a modular HyperFrames project:

- Create a root `index.html` with `data-composition-id` and timed child elements using `class="clip"` and `data-composition-src="compositions/scene-XX.html"` (paths resolve from the project root).
- Keep every animation deterministic: drive all Three.js, Canvas, and GSAP updates from HyperFrames' virtual timeline clock rather than `Date.now()` or unseeded `Math.random()`.
- For audio-reactive drops or equalizers, provide a short Python (`librosa`) preprocessing script to bake per-frame RMS and FFT bands into `assets/audio_features.json`, because headless frame-stepping cannot rely on real-time Web Audio `AnalyserNode`.
- Provide and run the exact local CLI commands to validate, inspect, and render:
  ```bash
  npx hyperframes lint
  npx hyperframes check
  npx hyperframes preview
  npx hyperframes render
  ```

## Gotchas

- Never use `Date.now()` or unseeded `Math.random()` inside compositions; headless frame-stepping will produce jitter or non-deterministic renders.
- Always bundle or resolve local assets relative to the project root (or via `window.__hyperframes.assetUrl()` inside nested compositions) so renders do not stall on external CDNs.
- Long `60 FPS` Three.js/WebGL renders can take significant time locally; iterate at `30 FPS` first and switch to `60 FPS` only for the final export.
- Do not repeat painterly illustrations in storyboard prompts when the target is pure-code HyperFrames; match the storyboard aesthetic to vector, Canvas, and WebGL graphics.
