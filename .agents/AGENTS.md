# AI Music Studio — Agent Rules & Guidelines

> Workspace-scoped operating manual for AI agents and contributors working in **AI Music Studio (*Algorhythm Chronicles*)**.

---

## Project Overview

**AI Music Studio** is an open-source multimedia production studio powering **Algorhythm Chronicles** ([YouTube `@algorythmchronicles`](https://www.youtube.com/@algorythmchronicles) & [LinkedIn Newsletter](https://www.linkedin.com/newsletters/algorhythm-chronicles-7215951838848143360/)). All tracks are conceived, composed, and produced by **Rishav Saigal**.

### Active Production Stack

| Tool | Role |
|---|---|
| **Google Flow Music** | AI music generation from biographical lyric scripts (Phase 2) |
| **Faster-Whisper & Librosa (`_tools/transcribe_and_profile.py`)** | Word-level transcription, ground-truth `LYRICS.md` alignment, BPM, 4/4 beat grid, RMS & 5-band FFT telemetry (`audio_timeline.json`, `assets/audio_features.json`, Phases 3 & 6) |
| **HeyGen HyperFrames (`_tools/hyperframes/`)** | Multi-level narrative storyboarding (`STORYBOARD.md` + `scenes.json`) and deterministic `1080p60` WebGL2 1M-dot + GSAP music videos (Phases 4 & 6) |
| **ModernGL + Numba (`_tools/coverart/`, `_tools/videogen/`)** | Pure monochrome binary (`#FFFFFF` / `#000000`) 1-million-dot 4K cover art (`3840x2160`, `3000x3000`, `2400x3400`), Volume banners, and Vol 3–4 30-sculpture GPU video renderers (Phases 5, 6 & 9A) |
| **FFmpeg 7+ (NVENC)** | `1080p60` master post-mux (`320kbps` AAC `48kHz` + global tags) and `[Web 320kbps].mp4` (`+faststart`) transcoding (Phase 6) |
| **Volume & Editorial Auditors (`_tools/qa/audit_volume.py`, `_tools/qa/audit_medium_article.py`)** | Automated 8-pillar pre-upload volume QA gate (`116` checks) and 8-pillar Medium Boost editorial linter (`26` checks) (Phase 7B & OSS) |
| **YouTube Data API v3 (`_tools/youtube/`)** | Channel audit, resumable OAuth video upload, 4K thumbnail attachment, and separate Volume playlists on `@algorythmchronicles` (Phase 8) |
| **LinkedIn Editorial (`article-writer`)** | Volume-level deep-dive newsletter (`ARTICLE.md`) + launch post (`LINKEDIN_POST.md`) (Phase 9B) |

### Brand Assets (`_brand/`)
- `_brand/banner.png` — Channel banner (YouTube / LinkedIn)
- `_brand/newsletter_logo.png` — Algorhythm Chronicles newsletter logo (`300×300`)
- `_brand/profile_picture.png` — Channel profile picture
- `_brand/watermark.png` — Video watermark overlay

---

## End-to-End 9-Phase Sequential Volume Production Pipeline

Every track and volume follows this strict sequential order. **Always read the matching `SKILL.md` in `.agents/skills/` before acting** (enforced by [`.agents/rules/skill-first-gate.md`](rules/skill-first-gate.md)).

| Phase | Name | Active Skill | Primary Output / Exit Gate |
|:---:|:---|:---|:---|
| **0** | Analytics & Volume Brief *(optional)* | [`analytics-planner`](skills/analytics-planner/SKILL.md) | `_tools/analytics/` data-driven brief |
| **1** | Script & Lyrics Writing | [`lyrics-creator`](skills/lyrics-creator/SKILL.md) | `LYRICS.md` (5-genre palette, musical-first) |
| **2** | Music Generation *(User)* | *(Google Flow Music)* | `[Track Title].mp3` / `.wav` + Flow Music URL |
| **3** | Audio Transcription & Alignment | [`audio-aligner`](skills/audio-aligner/SKILL.md) | `audio_timeline.json` (100% verbatim `LYRICS.md`, 0 hallucinations) |
| **4** | Narrative Storyboard & Manifest | [`lyrics-to-hyperframes-video`](skills/lyrics-to-hyperframes-video/SKILL.md) *(Steps 1–4)* | `STORYBOARD.md` (Grid Table) + `scenes.json` |
| **5** | 4K Binary Cover Art & Posters | [`point-cloud-cover-artist`](skills/point-cloud-cover-artist/SKILL.md) | `16x9 4K (<= 2 MB)`, `1x1 Square`, `Vertical Fine Art` (`{0, 255}` pure B&W) |
| **6** | HyperFrames Video, Director QA & Web Copy | [`lyrics-to-hyperframes-video`](skills/lyrics-to-hyperframes-video/SKILL.md) *(Step 5)* | `lint`/`check` PASS, Director `TOP CLASS`, `1080p60` master, `[Web 320kbps].mp4`, `qa_frames_hf/` |
| **7** | YouTube Metadata & 8-Pillar Audit | [`youtube-optimizer`](skills/youtube-optimizer/SKILL.md) + [`youtube-uploader`](skills/youtube-uploader/SKILL.md) | `YOUTUBE_METADATA.md` + `_tools/qa/audit_volume.py` `100%` PASS (`--dry-run`) |
| **8** | YouTube Upload & Separate Playlist | [`youtube-uploader`](skills/youtube-uploader/SKILL.md) | Live `public` videos + 4K thumbnails in Volume's own playlist |
| **9** | Volume Banner, Editorial & Release Closeout | [`point-cloud-cover-artist`](skills/point-cloud-cover-artist/SKILL.md) + [`article-writer`](skills/article-writer/SKILL.md) | Volume banner + `ARTICLE.md` + `LINKEDIN_POST.md` + `STATUS.md`/`CHANGELOG.md` |
| **OSS** | Medium Tech Evangelism, Boost Gate & Zenodo DOI | [`medium-tech-writer`](skills/medium-tech-writer/SKILL.md) + [`medium-editorial-gate`](skills/medium-editorial-gate/SKILL.md) + [`doi-research-publisher`](skills/doi-research-publisher/SKILL.md) | Boost-certified Towards AI Medium draft (`docs/MEDIUM_ARTICLE.md`) + `CITATION.cff` / `.zenodo.json` / DOI dossier |

### Phase Gate Summary
- **Phase 1 (`lyrics-creator`):** Approved 5-genre palette only (EDM, Pop, Rock, R&B/Soul, Country); 5–9 syllables/line, 4–6 lines/verse, zero prose intros, mandatory `[Drop]` / `[Dance Break]`, verified historical facts only.
- **Phase 3 (`audio-aligner`):** Millisecond word-level timestamps via `_tools/transcribe_and_profile.py`, 100% verbatim `LYRICS.md` alignment, monotonic timestamps, boolean `is_chorus`/`is_hero`, repo-relative `audio_path`.
- **Phase 4 (`lyrics-to-hyperframes-video` Steps 1–4):** 3-level story design (Macro Arc, Section Beats, Word-Duration Normalized Micro-Triggers) exported to `STORYBOARD.md` + `scenes.json` (`provisional: false` once audio is locked).
- **Phase 5 (`point-cloud-cover-artist`):** 1-million discrete `#000000` dots on `#FFFFFF` (`unique pixels subset of {0, 255}`), `3840×2160` (`<= 2,097,152` bytes), `3000×3000`, `2400×3400`, aligned to Phase 4's hero motif.
- **Phase 6 (`lyrics-to-hyperframes-video` Step 5 + `references/studio-render-guide.md`):** Bake `assets/audio_features.json` (`_tools/hyperframes/extract_audio_features.py`), pass `npx hyperframes lint` (`0` errors) and `npx hyperframes check --no-cache` (`0` errors, `0` warnings), certify `12+` `qa_frames_hf/` stills via Independent Video Director Review (`VERDICT: TOP CLASS (PASS)`), render `1080p60`, post-mux `320kbps` AAC `48kHz` + global metadata tags (`title`, `artist="Rishav Saigal"`, `album`, `copyright="2026 Rishav Saigal"`), and transcode `[Web 320kbps].mp4` (`Main` profile, `9–16 Mbps`, `+faststart`).
- **Phase 7–8 (`youtube-optimizer` + `youtube-uploader`):** Zero angled brackets (`<` or `>`) or placeholder URLs; pass `_tools/qa/audit_volume.py` with `0 FAILED` before live YouTube API upload; strict playlist separation per Volume.
- **Phase 9 (`point-cloud-cover-artist` + `article-writer`):** Unified Volume banner + zero-formula LinkedIn Newsletter (`ARTICLE.md`) + Launch Post (`LINKEDIN_POST.md`) + `STATUS.md` & `CHANGELOG.md` update.

---

## Non-Negotiable Behavioral Rules

1. **Data Loss Prevention:** Treat all `.wav`, `.mp4`, `.mp3`, `.m4a`, and `.png` production assets as **read-only**. Never delete or overwrite media assets without explicit user confirmation; always write FFmpeg/render outputs to new paths.
2. **File Naming Convention:** `[Track Name] ([Version]) [Variant].[ext]` (e.g., `What the Minister Didn't Publish (Official Video 1080p60) [Web 320kbps].mp4`).
3. **Audio Quality Hierarchy:** `.wav` (lossless master) > Lossless `.mp4` > `320kbps .mp4` > `.m4a` > `.mp3`.
4. **Changelog Discipline:** Log all significant asset, tooling, and release updates in `CHANGELOG.md` (Keep a Changelog format).
5. **Code & Script Standards:** Write automation scripts in Python or Node.js (ESM with `fileURLToPath` on Windows); never mutate source files in-place; never commit secrets, `.env`, OAuth credentials, or local machine paths.
6. **AI Generation Tracking:** Record generation tool, model, and prompt metadata in `CHANGELOG.md` for new releases.
7. **Explicit User Consent:** Never generate lyrics, covers, or release packages for a new track without explicit user request.
8. **Windows Shell Escaping:** On Windows PowerShell 5.1, run chained commands via `cmd /c "..."` using doubled inner double quotes `""` (never PowerShell `&&`, never backslash `\"`, never single-quoting paths containing apostrophes).
9. **Empty Link Policy:** Never ship link placeholders (`[YouTube Video Link]`, `[Flow Music Link]`, `TBD`) in final deliverables — verify or request the real URL first.
