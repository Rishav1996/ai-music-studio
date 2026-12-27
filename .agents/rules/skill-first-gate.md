---
description: Mandatory skill-routing map and hard gate requiring an active workspace skill before executing any studio workflow task.
---

# Skill-First Execution & Missing-Skill Hard Gate

> **Authoritative Workspace Rule**
> Applies to: All AI agents operating in `AI Music Studio`.

---

## 1. Mandatory Skill Routing Map (When to Use What Skill)

Before starting any studio production, creative, QA, publishing, or editorial task, match the request to the authoritative workspace skill in `.agents/skills/` and read its `SKILL.md` in full before taking action:

| Task / Pipeline Phase | Required Workspace Skill | Trigger / When to Use |
|---|---|---|
| **Phase 0 — Analytics & Volume Brief** | `analytics-planner` | Ingesting YouTube Studio CSVs, analyzing track performance vs `SERIES_PLAN.md`, or generating a data-driven volume brief. |
| **Phase 1 — Lyrics & Script Writing** | `lyrics-creator` | Writing or revising `LYRICS.md` for any track or volume (5-genre palette, musical-first rhythm, verified biography). |
| **Phase 3 — Audio Transcription & Ground-Truth Alignment** | `audio-aligner` | Running Faster-Whisper + Librosa profiling and aligning `audio_timeline.json` 100% verbatim to `LYRICS.md` with zero hallucinations. |
| **Phase 4 — Storyboard & Scene Manifest** | `lyrics-to-hyperframes-video` *(Steps 1–4)* | Turning `LYRICS.md` (with or without `audio_timeline.json`) into a 3-level narrative design, `STORYBOARD.md`, and `scenes.json`. |
| **Phase 5 & 9A — 4K Binary Covers, Posters & Volume Banners** | `point-cloud-cover-artist` | Generating track covers (`16x9 4K <= 2 MB`, `1x1 Square`, `Vertical Fine Art`) or unified Volume banners/posters. |
| **Phase 6 — Music Video Composition, Director QA & Render** | `lyrics-to-hyperframes-video` *(Step 5)* | Baking `assets/audio_features.json`, scaffolding HyperFrames compositions, running `lint`/`check`/`snapshot` + Director QA, and rendering `1080p60` / `[Web 320kbps].mp4`. |
| **Phase 7A — YouTube SEO & Metadata** | `youtube-optimizer` | Keyword research and authoring `YOUTUBE_METADATA.md` (title, description, chapters, tags). |
| **Phase 7B & 8 — Pre-Upload Audit & YouTube Publishing** | `youtube-uploader` | Auditing `@AlgorhythmChronicles`, running `_tools/qa/audit_volume.py` / `--dry-run`, uploading videos + 4K thumbnails, and managing separate Volume playlists. |
| **Phase 9B — LinkedIn Newsletter & Launch Post** | `article-writer` | Writing `ARTICLE.md` (*Algorhythm Chronicles* newsletter) and `LINKEDIN_POST.md`. |
| **Distribution — Medium Architecture Articles (Towards AI)** | `medium-tech-writer` | Drafting Towards AI / Medium Boost-ready engineering articles on Agentic Skills, GenAI pipelines, and open-source architecture. |
| **Distribution QA — Famous Medium Article Skill Gate** | `medium-editorial-gate` | Running `_tools/qa/audit_medium_article.py` (8 pillars) + Independent Boost Curator adversarial review (`>= 8.5/10` on all 6 pillars) before certifying any Medium article ready to publish. |
| **Research — Zenodo & GitHub Software DOI Packaging** | `doi-research-publisher` | Authoring `CITATION.cff`, `.zenodo.json`, scholarly software dossiers (`RESEARCH_DOI_APPLICATION.md`), and Zenodo DOI release archival. |

---

## 2. Non-Negotiable Behavioral Invariants

1. **Always Use the Matching Skill:** Never improvise, freestyle, or bypass an active skill's procedure, templates, or exit gates. Always read `.agents/skills/<skill-name>/SKILL.md` before executing its phase.
2. **Hard Stop — No Skill, Do Not Proceed:**
   - If the user requests any production, creative, technical-pipeline, or repeatable workflow task that **does NOT have a matching skill** in `.agents/skills/`:
     1. **STOP immediately** — do **not** write production artifacts, scripts, or outputs ad-hoc.
     2. **Raise the concern explicitly to the user**, stating that no workspace skill currently covers that task.
     3. **Propose creating the missing skill first** (drafting its `SKILL.md` under `.agents/skills/<new-skill>/` via `/learn` or user approval).
     4. **Do NOT proceed with executing the underlying task** until the skill has been created and approved.
3. **Scope of the Gate (Sensible Boundaries):**
   - Applies strictly to all studio production phases, creative asset generation, pipeline automation, QA/auditing, publishing, and repeatable engineering workflows.
   - Pure read-only Q&A, status checks, or standard git hygiene (`git status`, `git commit`, `git push`, branch switches) do not require a dedicated skill.
