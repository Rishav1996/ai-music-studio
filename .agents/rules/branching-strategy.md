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

---

## 4. Sequential Merge Pipeline: `research` ➔ `release` ➔ `main`

The repository enforces a strict, directional promotion hierarchy governed by two non-negotiable gates:

```mermaid
graph LR
    Research["research branch<br>(R&D & Flow Optimization)"] -->|Condition 1: Finalise Research| Release["release branch<br>(Track & Video Production)"]
    Release -->|Condition 2: Complete Whole Volume| Main["main branch<br>(Master Production Trunk)"]
```

### Gate 1: `research` ➔ `release` (Mandatory HITL Gate)
- **Promotion Condition:** **Merge ONLY when the research, optimization, or technique is finalized, validated, AND explicitly approved by the user via Human-in-the-Loop (HITL) review.**
- **Criteria Checklist:**
  1. The new tool, model, script, or generation flow has been tested end-to-end with verified outputs on `research`.
  2. Quota efficiency, cost, and stability are certified (no unstable dependencies or broken scripts).
  3. Visual/acoustic quality meets the channel's high standard (1080p60, zero text overlap, faceless constraint, approved genre palette).
  4. **Mandatory HITL Sign-Off:** The agent **MUST STOP** after generating R&D prototypes/trailers on `research`, present the outputs and QA frames to the user, and wait for explicit user approval. **Nothing may be merged into `release` without explicit HITL approval.**
- **Execution:** Only after explicit user approval, merge `research` into `release` so the production pipeline adopts the upgrade.

### Gate 2: `release` ➔ `main` (Mandatory HITL Gate)
- **Promotion Condition:** **Merge ONLY when an entire volume is completed AND approved by the user.**
- **Criteria Checklist:**
  1. Every single track in the volume (e.g., all tracks of the volume) has completed all 7 production phases.
  2. All videos are rendered, visual QA is certified, and all videos are live on YouTube.
  3. The master Volume-Level Launch Package is authored (`ARTICLE.md` and `LINKEDIN_POST.md` for the entire volume).
  4. Launch dashboards (`STATUS.md` and `CHANGELOG.md`) are completely synchronized.
  5. **Mandatory HITL Sign-Off:** Explicit user approval to merge `release` into `main`.
- **Execution:** Merge `release` into `main` and tag the volume milestone.

---

## 5. Operational Workflow for AI Agents

1. **For new track production, video builds, or release packages:** Work on `release`.
2. **For workflow optimization, model evaluation, and creative experiments:** Work on `research`.
3. **When research finishes:** **STOP and invoke HITL review.** Only merge from `research` to `release` after explicit user approval.
4. **When a volume finishes:** Merge from `release` to `main` upon user confirmation.
