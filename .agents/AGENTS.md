# AI Music Studio — Agent Rules & Guidelines

> Workspace-scoped rules for AI agents working on this project.
> Last updated: 2026-11-30

---

## Project Overview

**AI Music Studio** is a music production workspace containing AI-generated and AI-assisted music tracks, cover art, and accompanying video content. All tracks are composed and produced by **Rishav Saigal** using AI-powered creative tools.

### Production Stack

| Tool | Role |
|------|------|
| **Google Flow Music** | AI music generation from lyric scripts (Phase 2) |
| **Faster-Whisper & Librosa** | Audio transcription, ground-truth `LYRICS.md` alignment, BPM tracking, 4/4 beat grid, RMS loudness (`audio_timeline.json`, Phase 3) |
| **Python ModernGL + Numba (1-Million Dot Engine)** | Pure monochrome binary (`#FFFFFF` / `#000000`) 3D sculpture covers (`3840x2160`, `3000x3000`, `2400x3400`), Volume banners (`1920x1080`), and `1080p60` kinetic lyric music videos (Phases 4–6, 9A) |
| **FFmpeg 8.1.2 (NVENC)** | Hardware-accelerated `1080p60` H.264 master encoding, `[Web 320kbps].mp4` (`+faststart`) transcoding, 320kbps AAC 48kHz muxing, and global metadata tagging (Phase 6) |
| **Volume Sanity Auditor (`_tools/qa/audit_volume.py`)** | Automated 8-pillar pre-upload QA gate checking audio, lyrics, storyboards, videos, 16-frame pixel integrity, 4K binary covers, YouTube dry-run, and git hygiene (Phase 7B) |
| **YouTube Data API v3 (`_tools/youtube/`)** | Channel audit, resumable OAuth video upload, 4K thumbnail attachment, and separate Volume playlist publishing on `@AlgorhythmChronicles` (Phase 8) |
| **LinkedIn Newsletter (`article-writer`)** | Volume-level deep-dive newsletter articles (`ARTICLE.md`) + launch posts (`LINKEDIN_POST.md`) + unified Volume banner (Phase 9) |

> **Historical note:** Tracks 01–05 (Vol 1) used Nano Banana (Gemini) for cover art, early Vol 2 tracks used Hugging Face FLUX (`generate_cover.py`), Python Manim, and optional Wan 2.2 FLF2V clips. Those legacy tools are retired for new production; released tracks' existing assets are never retroactively overwritten (Rule 1).

### Channel Branding & Identity

| Platform | Channel Name | Handle | Brand Concept |
|---|---|---|---|
| **YouTube** | Algorhythm Chronicles | `@AlgorhythmChronicles` | Master video channel for biographical and concept AI music |
| **LinkedIn** | Algorhythm Chronicles | N/A (Newsletter) | Accompanying deep-dive newsletter matching each release |

### Brand Assets

**Folder:** `_brand/`

| File | Description |
|------|-------------|
| `_brand/banner.png` | Channel banner (YouTube / LinkedIn) |
| `_brand/newsletter_logo.png` | Algorhythm Chronicles newsletter logo |
| `_brand/profile_picture.png` | Channel profile picture |
| `_brand/watermark.png` | Video watermark overlay |

### Archived Assets

**Folder:** `Archive/Machine Minds Ignite/`

| File | Format | Description |
|------|--------|-------------|
| `Archive/Machine Minds Ignite/Machine Minds Ignite (Unified V2).wav` | WAV (Lossless) | Master audio — primary lossless source |
| `Archive/Machine Minds Ignite/Machine Minds Ignite (Unified V2) Video Lossless.mp4` | MP4 (Lossless video) | Full lossless music video |
| `Archive/Machine Minds Ignite/Machine Minds Ignite (Unified V2) Video 320kbps.mp4` | MP4 (320 kbps audio) | Compressed music video for distribution |
| `Archive/Machine Minds Ignite/Machine Minds Ignite (Unified V2).mp4` | MP4 | Standard quality music video |
| `Archive/Machine Minds Ignite/Machine Minds Ignite (Unified V2) - Cover.png` | PNG | Album/track cover art |
| `Archive/Machine Minds Ignite/Machine Minds Ignite.m4a` | M4A | AAC encoded audio |
| `Archive/Machine Minds Ignite/Machine Minds Ignite.mp3` | MP3 | Standard MP3 distribution copy |

---

## End-to-End 9-Phase Sequential Volume Production Pipeline

This section documents the **strict, repeatable 9-phase pipeline** (proven on Volumes 3 & 4) used to create every track and launch entire volumes in the AI Music Studio. **Do not skip phases or deviate from the order below** — every phase has an explicit entry gate, active skill, and exit gate before advancing to the next phase.

| Phase | Name | Active Skill | Primary Output / Gate |
|---|---|---|---|
| **0** | Analytics & Volume Brief *(optional)* | `analytics-planner` | `_tools/analytics/output/` brief |
| **1** | Script & Lyrics Writing | `lyrics-creator` | `LYRICS.md` (5-genre palette, musical-first) |
| **2** | Music Generation *(User)* | *(Google Flow Music)* | `[Track Title].mp3` / `.wav` + Flow URL |
| **3** | Audio Transcription & Ground-Truth Alignment | `point-cloud-video-director` | `audio_timeline.json` (100% verbatim `LYRICS.md`, 0 hallucinations) |
| **4** | 30-Sculpture Storyboard Planning | `point-cloud-video-director` | `point_cloud_story_analysis.json` (`0` non-chorus repeats) |
| **5** | 4K Binary Cover Art & Posters | `point-cloud-cover-artist` | 16:9 4K (`<= 2 MB`), 1:1 `3000x3000`, 2:3 `2400x3400` (`[0, 255]` pure B&W) |
| **6** | 1M-Dot Video Render, Web Copy & 16-Frame QA | `point-cloud-video-director` | `(Official Video 1080p60).mp4`, `[Web 320kbps].mp4`, 16 QA PNGs inspected |
| **7** | YouTube Metadata & 8-Pillar Sanity Audit | `youtube-optimizer` + `youtube-uploader` | `YOUTUBE_METADATA.md` + `_tools/qa/audit_volume.py` 100% PASS (`--dry-run`) |
| **8** | YouTube Upload & Separate Volume Playlist | `youtube-uploader` | All tracks live & `public` in Volume's own playlist |
| **9** | Volume Banner, LinkedIn Editorial & Git Closeout | `point-cloud-cover-artist` + `article-writer` | Volume `Article Banner` + `ARTICLE.md` + `LINKEDIN_POST.md` + `STATUS.md`/`CHANGELOG.md` commit |

---

### Phase 0 — Analytics & Volume Brief (Optional Pre-Production)

**Skill:** [`analytics-planner`](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/analytics-planner/SKILL.md)

**Agent Responsibilities:**
1. When YouTube Studio CSV exports are available, run the `_tools/analytics/` Python pipeline to correlate track performance against creative metadata in `SERIES_PLAN.md`.
2. Generate a data-driven lyrics and genre brief to feed into Phase 1.

---

### Phase 1 — Script Writing (Agent Task)

**Trigger:** User provides a **topic** and an **emotion/tone** for the track, or requests a specific track from a planned series/volume.

**Agent Responsibilities:**
1. **Apply the `lyrics-creator` Skill**: Read the instructions in [.agents/skills/lyrics-creator/SKILL.md](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/lyrics-creator/SKILL.md) in full before writing any lyrics.
2. **Apply the Dynamic Adaptation Principle**: Search for the target track in the master plan (e.g., [SERIES_PLAN.md](file:///e:/Workspace/AI%20Music%20Studio/The%20Statistics%20Series/SERIES_PLAN.md)). Tailor the structure, rhythm/cadence, and AI tags dynamically to favor the track's target **Genre Blend**, **Emotional Arc**, and **Verified Biography** using only the approved 5-genre palette (EDM, Pop, Rock, R&B/Soul, Country).
3. **Advanced Songwriting & Rhythm (New-Generation Musical-First Standard)**: Prioritize musicality, groove, and danceability over dense word count — target 5–9 syllables per line, 4–6 lines per verse, zero spoken-word prose intros, and mandatory `[Drop]` / `[Dance Break]` instrumental breathing room. Apply syllable matching, slant/family rhyming, and open-vowel chorus endings.
4. **Groove-to-Flow Pedagogical Writing**: Translate statistical concepts in the application verse through felt human metaphor in 4–6 tight rhythmic lines rather than textbook lectures.
5. **AI Tagging**: Format the script with appropriate bracket tags `[Intro]`, `[Verse]`, `[Pre-Chorus]`, `[Chorus: style]`, `[Drop]`, `[Dance Break]`, `[Bridge]`, and vocal guides in `(parentheses)` for Google Flow Music/Suno/Udio compatibility.

**Script Format Template:**
```markdown
# [Song Title]
**Inventor:** [Name] ([Birth]–[Death])
**Album:** [Album Name]
**Statistics Topics:** [Topic 1] · [Topic 2]
**Genre:** [Genre Description]
**Theme:** [One-sentence summary]

---

## NARRATIVE STRUCTURE
[Table mapping Song Sections to Narrative Beats]

---

[Intro]
(Tone: ...)
[lines]

[Verse 1: Backstory]
(Tone: ...)
[lines]

[Pre-Chorus] (Optional)
(Tone: ...)
[lines]

[Chorus]
(Tone: ...)
[lines]

[Post-Chorus] (Optional)
(Tone: ...)
[lines]

[Verse 2: Discovery]
(Tone: ...)
[lines]

[Pre-Chorus] (Optional)
(Tone: ...)
[lines]

[Chorus]
(Tone: ...)
[lines]

[Post-Chorus] (Optional)
(Tone: ...)
[lines]

[Verse 3: Application / Formula-to-Flow Proof]
(Tone: ...)
[lines]

[Chorus]
(Tone: ...)
[lines]

[Bridge]
(Tone: ...)
[lines]

[Outro]
(Tone: ...)
[lines]
```

---

### Phase 2 — Music Generation (User Task via Flow Music)

**User Action:** Paste the agent-generated lyric script into **Google Flow Music** and generate the audio track.

**Output:** A downloadable `.wav` (lossless master) or high-bitrate `.mp3` audio file placed in the track directory.

**File naming convention:**
```
[Track Name] (Unified V[N]).wav  OR  [Track Name].mp3 / .wav
Example: The Brewery Theorem.wav  OR  Six Grains.mp3
```

---

### Phase 3 — Audio Transcription & Ground-Truth Lyric Alignment (Agent Task)

**Skill:** [`point-cloud-video-director`](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/point-cloud-video-director/SKILL.md)

Before designing storyboards or rendering visuals, extract millisecond-accurate timing and lock every spoken/sung line verbatim to `LYRICS.md`.

**Agent Responsibilities:**
1. **Transcribe with Faster-Whisper & Profile with Librosa**: Extract word-level timestamps, global BPM tempo, 4/4 beat grid (`bar_seconds = 240 / BPM`), RMS energy envelope, and spectral centroid.
2. **Ground-Truth Alignment**: Align all transcribed segments against `LYRICS.md` to eliminate Whisper hallucinations, fix dropped/misheard words, enforce monotonically increasing timestamps within track duration, and populate `words[]`, `is_chorus`, and `is_hero` flags.
3. **Exit Gate**: `audio_timeline.json` exists for every track with `0` hallucinations, `100%` verbatim `LYRICS.md` text fidelity, and monotonic timestamps.

---

### Phase 4 — 30-Sculpture Storyboard Planning (Agent Task)

**Skill:** [`point-cloud-video-director`](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/point-cloud-video-director/SKILL.md)

**Agent Responsibilities:**
1. Build or verify the volume's 30-sculpture 3D point-cloud atlas (e.g., `_tools/videogen/point_cloud_atlas_vol4.py`) with 30 distinct mathematical/biographical motifs.
2. Generate `point_cloud_story_analysis.json` mapping every lyric slot (`slot_start`..`slot_end`) continuously from `0.00s` to track end, beat-quantized to BPM.
3. **Strict Non-Repetition Rule**: Chorus lines reprise the track's signature chorus motif (`is_chorus_motif: true`); non-chorus slots MUST have `non_chorus_repeat_count == 0`.
4. **Exit Gate**: `point_cloud_story_analysis.json` covers `0.00s`..track end with `0` non-chorus repeats and every `shape_id` present in the atlas.

---

### Phase 5 — 4K Binary Cover Art & Posters (Agent Task)

**Skill:** [`point-cloud-cover-artist`](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/point-cloud-cover-artist/SKILL.md)

Cover art and posters are generated using the **1-Million Dot Pure Black & White (Monochrome Binary) Engine** so every track's visual identity matches its music video.

**Agent Responsibilities:**
1. Generate 3 standard PNG formats per track via `_tools/coverart/generate_point_cloud_cover.py` (or the volume's cover generator):
   - **Landscape 4K Master (YouTube Thumbnail):** `[Track Title] - Cover (16x9 4K).png` — `3840×2160`, strictly `<= 2 MB` (2,097,152 bytes) for YouTube Data API v3 thumbnail upload.
   - **Square Album Master:** `[Track Title] - Cover (1x1 Square).png` — `3000×3000`.
   - **Vertical Fine-Art Poster:** `[Track Title] - Poster (Vertical Fine Art).png` — `2400×3400`.
2. **Strict Binary Palette**: Pure Solid White (`#FFFFFF`) canvas and Pure Solid Black (`#000000`) dots and typography (`unique pixel values subset of {0, 255}`). Strictly zero grayscale, zero color tints.
3. **Dynamic Typographic Shielding**: Text bounding boxes deflect particles, ensuring 100% legibility and zero character collision.
4. **Exit Gate**: All 3 formats per track exist, pass exact dimensions and `{0, 255}` binary pixel check, and 16:9 4K thumbnail is `<= 2 MB`.

---

### Phase 6 — 1M-Dot Video Rendering, Web Copy & 16-Frame QA Gate (Agent Task)

**Skill:** [`point-cloud-video-director`](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/point-cloud-video-director/SKILL.md)

**Agent Responsibilities:**
1. **Render 1080p60 Master**: Execute the ModernGL + Numba 1-million dot renderer (`_tools/videogen/render_point_cloud_video.py`) piped to FFmpeg NVENC H.264 (`1920×1080`, `60/1` fps, `yuv420p`, `>= 35 Mbps`) + `320kbps` AAC `48kHz` stereo audio with global metadata tags (`title`, `artist="Rishav Saigal"`, `album`, `copyright="2026 Rishav Saigal"`):
   - Output: `[Track Title] (Official Video 1080p60).mp4`
2. **Transcode Web Distribution Copy**: Transcode to H.264 Main Profile (`9–16 Mbps`), `320kbps` AAC, `-movflags +faststart` (`moov` atom before `mdat`), preserving global metadata tags:
   - Output: `[Track Title] (Official Video 1080p60) [Web 320kbps].mp4`
3. **Mandatory 16-Frame Post-Generation QA Gate (Rule 15)**: Extract 16 evenly-spaced stills from the final `.mp4` into `qa_frames_1m_v2/` and visually inspect + verify pixel monochrome integrity (zero color tint, zero blank frames, zero typography overlap).
4. **Exit Gate**: Both `.mp4` files pass FFprobe spec + A/V duration sync (`<= 0.15s` delta) and all 16 QA frames pass visual and pixel inspection.

---

### Phase 7 — YouTube Metadata & 8-Pillar Pre-Upload Sanity Audit (Agent Task)

**Skills:** [`youtube-optimizer`](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/youtube-optimizer/SKILL.md) (7A) + [`youtube-uploader`](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/youtube-uploader/SKILL.md) (7B)

> [!IMPORTANT]
> **No Angled Brackets & Empty Link Policy (Rule 9):** YouTube descriptions do not allow angled brackets (`<` or `>`). Never leave placeholder URLs (`[Flow Music URL]`, `TBD`) in `YOUTUBE_METADATA.md` — ask the user for real Flow Music links first or omit the section cleanly until provided.

**Agent Responsibilities:**
1. **Phase 7A (`youtube-optimizer`)**: Create `YOUTUBE_METADATA.md` per track with `## VIDEO TITLE` (`<= 100` chars), `## VIDEO DESCRIPTION` (with monotonically increasing `0:00` chapters, Flow Music link, credits, hashtags), and `## TAGS` (`<= 500` effective chars, volume-specific tag present, prior-volume tags excluded).
2. **Phase 7B (`_tools/qa/audit_volume.py`)**: Run the automated 8-pillar Volume Sanity Auditor across all tracks (Audio & Lyrics, Storyboard, 1080p60 Master, Web 320kbps Copy, 16 QA Stills, 4K Binary Covers, YouTube Metadata + `upload_youtube.py --dry-run`, and Git Secret Hygiene):
   ```powershell
   cmd /c """_tools\videogen\.venv\Scripts\python.exe"" _tools\qa\audit_volume.py --vol-dir ""<Volume Folder>"" --playlist-title ""Statistics | Vol N - <Title>"" --vol-tag <VolumeTag>"
   ```
3. **Exit Gate**: `audit_volume.py` exits `0` with `0 FAILED` across all 8 pillars before any live YouTube API write is attempted.

---

### Phase 8 — YouTube Upload & Separate Volume Playlist (Agent Task)

**Skill:** [`youtube-uploader`](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/youtube-uploader/SKILL.md)

**Agent Responsibilities:**
1. Audit `@algorythmchronicles` with `python _tools\youtube\audit_channel.py` to confirm existing playlists and prevent duplicate uploads.
2. Upload each track using `python _tools\youtube\upload_youtube.py --track-dir "<dir>" --playlist-title "Statistics | Vol N - <Title>" --privacy public` (or `--privacy unlisted` if user requests private staging first).
   - **Strict Playlist Separation**: Every volume MUST have its own dedicated playlist (`Statistics | Vol N - <Title>`). Never append new volume tracks into a previous volume's playlist.
3. Attach each track's 4K 16:9 thumbnail (`<= 2 MB`), verify live status/privacy/playlist membership via `audit_channel.py`, and record all live YouTube URLs and playlist URL.
4. **Exit Gate**: All tracks are live with confirmed URLs, custom 4K thumbnails, and verified placement in the Volume's own playlist.

---

### Phase 9 — Volume Banner, LinkedIn Editorial & Git Closeout (Agent Task)

**Skills:** [`point-cloud-cover-artist`](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/point-cloud-cover-artist/SKILL.md) (9A) + [`article-writer`](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/article-writer/SKILL.md) (9B)

**Agent Responsibilities:**
1. **Phase 9A — Unified Volume Cover & Article Banner**: Generate the unified pure B&W Volume artwork (`Vol N - <Title> - Article Banner (16x9).png` `1920×1080` and `Vol N - <Title> - Cover (1x1 Square).png` `3000×3000`) uniting the volume's signature motifs.
2. **Phase 9B — LinkedIn Newsletter & Launch Post (`article-writer`)**:
   - Write `ARTICLE.md` (LinkedIn Newsletter *"Algorhythm Chronicles"*) embedding the real YouTube playlist and track URLs, concise human story, accessible non-formula statistical intuition, and creative connection.
   - Write `LINKEDIN_POST.md` (short punchy launch post with playlist link and newsletter link).
3. **Phase 9C — Registry & Git Closeout**:
   - Once the user shares the published LinkedIn Newsletter and Launch Post URLs, record all YouTube + LinkedIn URLs in `STATUS.md` and log the release in `CHANGELOG.md`.
   - Commit all tracked assets on `release` (verifying zero `.mp4`, OAuth secrets, or tokens are staged).

---

## Agent Behavioral Rules

### 1. Data Loss Prevention
- **NEVER delete, overwrite, or modify any audio/video/image asset** without explicit user confirmation.
- Always treat `.wav`, `.mp4`, `.mp3`, `.m4a`, `.png` files as **read-only production assets**.
- Follow the `accidental-data-loss-prevention` skill for any irreversible operations.

### 2. File Naming Conventions
- Use the format: `[Track Name] ([Version]) [Variant].[ext]`
  - Example: `Machine Minds Ignite (Unified V2) Video 320kbps.mp4`
- Version tags go in parentheses: `(V1)`, `(V2)`, `(Unified V2)`, etc.
- Variant descriptors (e.g., `Lossless`, `320kbps`) follow the version tag.

### 3. Audio Quality Hierarchy
When working with audio assets, respect this quality hierarchy:
1. `.wav` — Lossless master (highest quality, source of truth)
2. Lossless `.mp4` — Lossless video + audio
3. `320kbps .mp4` — High-quality compressed video
4. `.m4a` — AAC compressed audio
5. `.mp3` — Standard distribution audio (lossy)

### 4. Changelog Discipline
- **All significant changes** to project assets or configuration must be logged in `CHANGELOG.md`.
- Use the format defined in `CHANGELOG.md` (Keep a Changelog style).
- Log entries must include: date, type of change, and description.

### 5. Code & Script Standards
- Any scripts generated for audio processing should use **Python** (preferred) or **Bash**.
- Do not generate scripts that modify original files in-place; always write to a new output path.
- Document all FFmpeg or audio processing commands used.

### 6. AI Generation Tracking
- When new AI-generated assets are added, note the generation tool, model, and prompt (if available) in `CHANGELOG.md`.

### 7. Explicit User Consent for Song Generation
- **NEVER generate lyrics, cover art, YouTube packages, or other final assets for a new song/track unless the user has explicitly requested it.**
- Focus production on the current active song/track until the user gives prior permission to move to the next.

### 8. Terminal / Shell Command Standards
- **Always use `cmd /c "..."` for terminal commands** — never chain commands with PowerShell `&&`. PowerShell has an execution policy restriction on this machine that causes `&&` chaining to fail silently or error.
  - ✅ Correct (using doubled double quotes): `cmd /c "git add . && git commit -m ""msg"" && git push"`
  - ❌ Avoid (backslash escaping can break in PowerShell): `cmd /c "git add . && git commit -m \"msg\" && git push"`
- **Never surface incidental shell warnings** in responses if the underlying command succeeded. Warnings like the `profile.ps1` security notice are environment noise and should be silently ignored — do not call them out to the user.
- **PowerShell String Escaping Rules**:
  - When passing arguments containing spaces, parentheses (e.g., `(V1)`), or special symbols to `cmd /c` via `run_command` (which uses PowerShell under the hood):
    - Wrap the entire `CommandLine` string in double quotes `"..."`.
    - Escape all inner double quotes by **doubling them** (`""`).
    - **Do NOT wrap the outer command in single quotes `'...'`** if any parameter contains an apostrophe (like `de Moivre's` or `Poor Man's Prince`), as this will cause parser errors due to early string termination.
    - **Do NOT use backslash escaping `\"`** for inner quotes, as PowerShell interprets it literally and throws parsing errors.
    - Example of correct escaping for path with spaces, parentheses, and apostrophes:
      `cmd /c "ffmpeg -y -i ""E:\path (V1)\de Moivre's track.wav"" ..."`

### 9. Empty Link Policy
- **NEVER leave a link placeholder** (e.g., `[YouTube Video Link]`, `[Flow Music URL]`, `TBD`) in any final output without first asking the user for the real URL.
- Before generating any phase output that contains a link (YouTube descriptions, LinkedIn posts, newsletter articles), **check if each required link is available**:
  - If a link is provided in the conversation → use it.
  - If a link is missing or not yet shared → **stop and ask the user to provide it** before completing the output.
- This applies to all link types: YouTube video URLs, Flow Music track URLs, LinkedIn post URLs, and any other external references.

### 11. Storytelling & New-Generation Musical-First Standard (All Future Lyrics)
Every lyric must follow these five confirmed principles (full detail in the `lyrics-creator`
skill, Sections 5 & 6):
1. **Clear chronological arc** — a beginning→middle→end the listener can follow like a short
   film; always clear *where they are* in the subject's life.
2. **Vivid but clear language** — concrete images in everyday words, understandable on first
   listen; no line the listener has to re-read. Rewrite anything that needs decoding.
3. **Math kept, but as feeling** — teach the concept through the subject's emotion and story
   (Groove-to-Flow), never as a lecture. Translate the equation into a felt metaphor.
4. **One clear emotional spine** — a single human dilemma (e.g. faith vs. reason), stated
   plainly in the chorus hook so it recurs as the song's central question.
5. **New-Generation Musical-First & Danceable (From Vol 4 Onward):**
   - **Less lyrics, more music:** 4–6 short lines per verse (5–9 syllables/line), 4-line hooks, zero prose intros, and mandatory `[Drop]` / `[Dance Break]` instrumental breathing space.
   - **Future-focused modern groove:** Express the 5-genre palette through modern, danceable sub-styles (Melodic House, Future Bass, Nu-Disco, Synth-Pop, Future R&B, Pop-Country groove) with explicit BPM and beat-pocket cues.

Canonical worked example: `The Statistics Series/Vol 1 - The Foundation/05 - The Night of Fire/LYRICS.md`.

### 10. Approved Genre Palette (All Future Track Production)
- **All new/future tracks must be composed using only these five genre categories:
  Electronic Dance Music (EDM), Pop, Rock, R&B and Soul, and Country.** A track's genre
  blend may combine two or more of these five, but must not draw on genres outside this
  list (e.g. Baroque, Gothic, Industrial, Classical, Choir, Metal).
- **This overrides the `Genre Blend` field in `SERIES_PLAN.md` for any track not yet
  produced.** When applying the Dynamic Adaptation Principle (Phase 1) or the
  `lyrics-creator` skill, translate the track's *emotional arc* and *theme* into a blend
  of these five genres rather than the genre listed in SERIES_PLAN.md.
- **Scope:** Applies going forward to new production only. Does **not** retroactively
  re-record or re-encode already-released tracks unless the user explicitly requests it
  (per Rule 1, Data Loss Prevention).
- **SERIES_PLAN.md text is not rewritten automatically** — the Genre Blend fields there
  remain historical planning notes; do not bulk-edit all 12 series' SERIES_PLAN.md files
  to match this rule without the user explicitly asking, since that is a large-scope
  change (180 tracks). Apply the palette at the point of lyric/production, not by
  silently editing the series plans.

### 12. AI Image/Video Generation — Access, Budget, and Models (Phases 3 & 4)
- **Token:** `HUGGING_FACE_TOKEN`, read from the env var, `HUGGING_FACE_TOKEN.txt` at the
  repo root, or the `.env` file (shared loader: `_tools/hf_client.py`, used by both
  `_tools/coverart/` and `_tools/videogen/`). **Never print or log the token.**
- **Access order, always in this sequence, for both Phase 3 (cover art) and Phase 4
  (keyframes + scene video):** (1) Hugging Face MCP (`mcp__claude_ai_Hugging_Face__*`,
  agent-level, requires the user's one-time OAuth) → (2) the relevant `_tools/` script
  calling the public ZeroGPU Space directly via `gradio_client` + the token → (3) one paid
  Inference Providers call as a last resort → (4) **stop and wait**. There is no silent
  fallback to a lesser method at any point in this chain — if step 4 is reached, tell the
  user plainly and wait for quota reset or added billing rather than degrading the output.
- **Models — cover art and scene keyframes are DIFFERENT models:** Phase 3 cover art uses FLUX.1 Krea [dev] (`black-forest-labs/FLUX.1-Krea-dev`, live MCP Space `mcp-tools/FLUX.1-Krea-dev`, non-commercial license) or whatever Step 1 confirms; Phase 4 scene keyframes use **FLUX.2-klein-4B** (`black-forest-labs/FLUX.2-klein-4B`) specifically for its reference-image (`input_images`) conditioning via a sequential edit-chain (each keyframe generated by editing the previous one). `input_images` is a Gallery component (`[{"image": handle_file(...), "caption": None}]`) — empty list drives `fresh` (pure T2I) mode, one entry drives `generate` (edit-chain). Width/height are fixed at 1024×576 (16:9). `r3gm/wan2-2-fp8da-aoti-preview-2c` is the default scene-clip model (first+last-frame conditioning via `input_image`/`last_image`, 10.0s ceiling per scene, 32fps `frame_multiplier` passed as integer).
- **License note:** FLUX.1 Krea [dev] and FLUX.2-klein-4B are under Black Forest Labs' non-commercial license terms — accepted for this channel in favor of quality. `FLUX.1-schnell` (Apache-2.0) remains the documented fallback if license terms are revisited.
- **Faceless Images — hard constraint, not a style preference.** Every generated image — cover art and every scene keyframe — must never contain a human face or close-up portrait, ever; the video is faceless as a direct consequence since it's built entirely from these images.
  **Enforcement is asymmetric:** FLUX.2-klein-4B (images) has no negative-prompt parameter at all — the prompt stays short and mostly-affirmative. `r3gm/wan2-2-fp8da-aoti-preview-2c` (video) *does* support a real `negative_prompt`, which explicitly lists face/person/portrait terms as a second defense layer. If a generated frame still contains a visible face, discard and regenerate it — never ship it.
- **Per-step human intervention — hard constraint, not a suggestion:** every action that is about to consume ZeroGPU quota halts first, shows the full technical spec (model/Space ID, resolution, guidance scale, steps, negative prompt, duration, estimated ZeroGPU-seconds/day-cost), and waits for explicit go-ahead. Never assume a step doesn't need confirmation.
- **Scope:** applies going forward to new tracks reaching Phase 3/4. Does not retroactively regenerate any already-released track's cover art or video (per Rule 1, Data Loss Prevention, and the same forward-only precedent as Rules 9-10).

### 13. Token/Budget Exhaustion Status Checks
When the user asks for the status of token/quota/budget exhaustion (Hugging Face or
Claude), report on **both**, since they're separate systems:
- **Hugging Face:** Call `mcp__claude_ai_Hugging_Face__hf_whoami` to confirm which account
  is authenticated. Neither this MCP nor `_tools/hf_client.py` can query an actual
  remaining-quota number — Hugging Face doesn't expose one via API (confirmed while
  researching Rule 12). So also report: whether the MCP's `invoke` operation is currently
  enabled or disabled for this session (`gradio=none` disables it — observed disabled on
  2026-07-29), and any quota-exhaustion errors actually hit this session by
  `_tools/coverart/` or `_tools/videogen/` runs (their `hf_client.resolve_or_stop` failure
  messages are the ground truth for "exhausted right now"). Point the user to
  https://huggingface.co/settings/billing for the authoritative live number — do not guess
  or estimate one.
- **Claude:** The agent cannot query its own token usage/cost. Tell the user to run the
  built-in `/cost` slash command in the Claude Code CLI, which reports the current
  session's token usage, cost, and duration directly from the harness.
- Do not present either as a single combined "budget" figure — they are unrelated systems
  with unrelated reset schedules; report them as two separate answers.

### 14. Video Production Quality Standard (Mandatory 1K / 1080p60)
- **Mandatory 1K / 1080p60 Master Standard:** Every final production video master must be rendered at Full HD 1080p60 (1920×1080 @ 60fps, Manim flag `-pqh` or `--quality high`).
- **Lower resolutions strictly prohibited for releases:** 480p (`-pql`) and 720p (`-pqm`) are strictly restricted to rapid local prototyping, scene framing tests, and timing verification during development. They must never be muxed or delivered as final release assets.
- **Default script configurations:** All `build_full_movie.py` scripts across all tracks must default to `--quality high` (`1080p60`).
- **Scope:** Applies across the entire workspace to all current and future track animations and video builds.

### 15. Post-Generation Video QA & Typography Test Criteria (Zero-Overlap Standard)
- **Mandatory Frame Extraction & Inspection Gate:** Video production is **never complete upon rendering/muxing**. Before any track is considered finished or published to YouTube, the agent must extract verification frames across all scenes directly from the final `.mp4` file and visually verify that there are zero character collisions, zero touching glyphs, and zero card bounding box overflows.
- **Root Cause & Typography Standard (High-DPI CleanText):**
  - Manim CE divides `font_size` by $4.8$ before invoking Pango. For small body/callout fonts ($9.5\text{pt} \dots 15\text{pt}$), Pango receives $1.9\text{pt} \dots 3.1\text{pt}$, causing Cairo/Pango on Windows to round fractional character advances down to integer pixels, leading to character collisions (e.g. `se`, `ct`, `is`, `ff`, `ca`, `co`, `rn`).
  - **Requirement:** Always use the `CleanText` pattern in `theme.py`, rendering text at high base DPI (`BASE_RENDER_FONT_SIZE = 48.0` or `64.0`) and scaling down via vector scaling (`self.scale(target_size / BASE_RENDER_FONT_SIZE)`).
  - Never use Pango `<span letter_spacing="...">` markup on small font sizes.
- **Container & Clearance Standard:** All cards, badges, and callout boxes must maintain $>0.5$ units of inner padding. Dynamic animations must maintain $>0.25$ units buffer clearance from neighboring elements to prevent motion overlap.
- **Verification Protocol:**
  ```bash
  cmd /c "ffmpeg -y -ss [timestamp] -i ""[Track Folder]/[Track Name] (Manim Video).mp4"" -vframes 1 ""[Track Folder]/_manim/verify_[scene_id].png"""
  ```
  Inspect each frame across: (1) early scene setups, (2) dense formula derivations/proofs, (3) graphs and parameter sweeps, (4) multi-card grids, and (5) outro text. A video is certified complete only after 100% of extracted frames pass inspection.

### 16. Git Branching Strategy & Sequential Merge Pipeline (`research` ➔ `release` ➔ `main`)
- **`release` Branch:**
  - **Role:** Dedicated exclusively to track and volume production — master Manim 1080p60 videos, acoustic transcription, official lyrics, YouTube upload packages, LinkedIn articles, volume launches, and dashboard tracking (`STATUS.md`).
  - **Hard Constraint:** Strictly **no experimental research**, unverified pipeline prototyping, or untested tooling on this branch. Only production-certified pipelines are run here.
- **`research` Branch:**
  - **Role:** Dedicated to R&D and pipeline optimization.
  - **Focus:** Optimizing video generation workflows, evaluating new AI video/image models (ZeroGPU quota efficiency, resolution, prompt fidelity), experimenting with storylines, creative lyric structures, faceless visual styles, and music generation methods.
- **Sequential Promotion Pipeline & Non-Negotiable HITL Gates:**
  1. **`research` ➔ `release` (Mandatory HITL Gate):** Merged **only when research is finalized, validated, AND explicitly approved by the user via Human-in-the-Loop (HITL) review**. After building R&D prototypes or trailers on `research`, the agent **MUST STOP**, present the results to the user, and wait for explicit user sign-off. **Nothing may be merged to `release` without explicit user approval.**
  2. **`release` ➔ `main` (Mandatory HITL Gate):** Merged **only when one whole volume is complete** (all tracks in the volume have finished all 7 phases, all videos are live on YouTube, volume master LinkedIn article/post are authored, and dashboards are synchronized) and approved by the user.
- Full guidelines codified in [.agents/rules/branching-strategy.md](file:///e:/Workspace/AI%20Music%20Studio/.agents/rules/branching-strategy.md).

---

## Analytics Toolkit (`_tools/analytics/`)

A Python-based analytics pipeline ingests YouTube Studio CSV exports, correlates performance metrics against track metadata (genre blend, concept, emotional arc), and generates data-driven content plans and lyrics briefs.

### Setup
- Environment: `uv` (Python package manager, self-contained venv inside `_tools/analytics/`).
- Dependencies: `pandas`, `google-api-python-client` (legacy).
- `.gitignore`: Ignores `.venv/`, `exports/`, `raw/`, `reports/`, `__pycache__/`, `*.pyc`.

### Workflow
1. **Import CSV:** Export per-video and traffic-source CSVs from YouTube Studio (Advanced mode) → drop into `exports/` → run `import_csv.py`.
   - Outputs: `raw/<date>/videos.csv`, `raw/<date>/traffic_sources.json`, `raw/<date>/manifest.json`.
2. **Analyze:** Run `analyze.py` → reads latest `raw/<date>/` → correlates performance against genre elements, top/bottom tracks, traffic sources.
   - Outputs: `reports/<date>_analytics.md` (human-readable), `reports/<date>_findings.json` (machine-readable).
3. **Plan:** Run `plan.py` → ranks unreleased tracks by genre fit, generates content plan and lyrics brief for top-ranked track.
   - Outputs: `reports/<date>_content_plan.md`, `reports/<date>_lyrics_brief.md`.

### Running Commands
```bash
cd _tools\analytics
uv run python import_csv.py    # reads exports/, writes raw/<date>/
uv run python analyze.py       # reads raw/<date>/, writes reports/<date>_*.md/json
uv run python plan.py          # reads latest reports/*_findings.json, writes content plan + lyrics brief
```

---

## Quick Workflow Checklist (Track & Volume Production)

When producing a track and releasing a volume, work through these steps in order:

- [ ] **Phase 1** — Write lyric script (agent writes based on biography, 5-genre palette, and formula-to-flow pedagogy)
- [ ] **Phase 2** — User generates music in Flow Music and downloads `.wav` / `.mp3`
- [ ] **Phase 3** — Transcribe audio (Faster-Whisper) & extract acoustic curves (Librosa) $\to$ `audio_timeline.json` & analysis report
- [ ] **Phase 4** — Generate cover art (16:9 widescreen, 100% faceless) via FLUX.2-klein-4B
- [ ] **Phase 5** — Build modular Python Manim video scenes, batch render at 1080p60, mux with FFmpeg (Lossless + 320kbps MP4), AND complete mandatory post-generation frame verification (Zero-Overlap & Glyph Integrity Standard)
- [ ] **Phase 6** — Provide YouTube upload packages (SEO title, tags, timestamps without angled brackets) for each track in the volume
- [ ] **Phase 7** — Volume-Level Unified Launch: Write Master LinkedIn Newsletter Deep-Dive Article (`ARTICLE.md` embedding all volume track video links) + Volume Launch LinkedIn Post (`LINKEDIN_POST.md`)
- [ ] Log all new assets and changes in `CHANGELOG.md`


---

## Project Goals

- [ ] Expand the AI Music Studio with additional AI-generated tracks
- [ ] Set up automated distribution pipeline for music platforms
- [ ] Create a web-based showcase/portfolio for AI music
- [ ] Explore integration with music generation APIs (Suno, Udio, etc.)

---

## References

- Changelog: [CHANGELOG.md](../CHANGELOG.md)
- Flow Music: https://www.flowmusic.app
- Nano Banana: https://nanobanana.ai
