# Git Branching Strategy & Roles: Release vs Research

> **Authoritative Workspace Rule**
> Established: 2026-10-28
> Applies to: All AI agents and pair-programming sessions in `AI Music Studio`.

---

## 1. Overview & Branch Architecture

To ensure pristine production quality while allowing rapid experimentation, the repository maintains three dedicated branches:

| Branch | Role | Purpose & Permitted Activities |
|---|---|---|
| **`main`** | Source of Truth | Stable production baseline, certified volume releases, release documentation, and master branch. |
| **`release`** | Production & Releases | Creating new tracks, generating master videos, audio transcription/profiling, YouTube packages, and LinkedIn newsletter launches. |
| **`research`** | R&D & Flow Optimization | Researching and optimizing video generation flows, testing new AI models (video, image, music), experimenting with storytelling and prompting techniques. |

---

## 2. The `release` Branch

### Primary Role:
The `release` branch is dedicated exclusively to **track and volume production**.

### Permitted Activities:
- **Phase 1 (Lyrics):** Authoring final biographical lyrics and narrative structures using the established 5-genre palette.
- **Phase 2 & 3 (Audio & Transcription):** Ingesting master audio, running Faster-Whisper + Librosa acoustic profiling to generate `audio_timeline.json`.
- **Phase 4 (Cover Art):** Generating official 16:9 widescreen faceless cover art via the production-certified model (FLUX.2-klein-4B).
- **Phase 5 (Video Production):** Coding and rendering modular Python Manim mathematical animation scenes at 1080p60, muxing Lossless / 320kbps MP4s with FFmpeg, and executing mandatory zero-overlap visual QA.
- **Phase 6 & 7 (Launch Packages):** Generating YouTube metadata packages (`YOUTUBE_METADATA.md`), Volume-level LinkedIn Newsletter deep-dives (`ARTICLE.md`), and social posts (`LINKEDIN_POST.md`).
- **Dashboard Tracking:** Updating `STATUS.md` and `CHANGELOG.md`.

### Strict Constraints:
- ❌ **NO unverified experimental research** or exploratory pipeline tinkering on this branch.
- ❌ **NO untested third-party packages or prototype scripts**.
- Only stable, documented, and production-certified tools (`_manim/`, `_tools/coverart/`, `_tools/analytics/`, `_tools/transcribe_and_profile.py`) are executed here.

---

## 3. The `research` Branch

### Primary Role:
The `research` branch is dedicated to **optimizing pipelines, discovering new techniques, and pushing creative boundaries**.

### Permitted Activities:
- **Video Flow Optimization:** Testing new animation paradigms, rendering acceleration, Manim shader effects, camera maneuvers, and dynamic transitions.
- **AI Image & Video Model Research:** Benchmarking new video and image models (e.g. Wan 2.2 variants, LTX-Video, Hunyuan, FLUX variants, Qwen) for cost, ZeroGPU quota efficiency, resolution, and aesthetic fidelity.
- **Visual Aesthetics & Storylines:** Developing and testing new faceless chiaroscuro prompts, historical set designs, and visual continuity chains.
- **Musicality & Audio Exploration:** Experimenting with lyric meter variations, musical genre cross-fusions, stem separation, vocal isolation, and generative music prompt engineering.
- **Benchmarking & Tooling:** Authoring research documentation (such as `_tools/MODEL_RESEARCH.md`), testing prototype scripts, and measuring performance.

### Promotion & Merging:
- Experimental techniques, models, or scripts must be tested, reviewed, and validated for stability and cost-effectiveness on `research` before being merged into `main` and cherry-picked/merged into `release`.

---

## 4. Operational Workflow for AI Agents

1. **When tasked with creating a new track, producing a video, or publishing a release:**
   - Always ensure work is done on or targeted for the **`release`** branch.
2. **When tasked with testing a new model, optimizing video workflows, benchmarking, or experimenting with new storytelling/visual styles:**
   - Always work on the **`research`** branch.
3. Keep commit histories focused and descriptive.
