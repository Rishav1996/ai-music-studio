---
name: youtube-optimizer
description: Guidelines and search workflow for creating highly SEO-optimized YouTube titles, descriptions, and tags, with a persistent real-time learning log.
---

# YouTube SEO & Metadata Optimization Framework (youtube-optimizer)

## Pipeline Position & Handoff
- **Phase:** `Phase 7A` (SEO Research & `YOUTUBE_METADATA.md` Authoring)
- **Entry Gate:** `Phase 5` 4K covers + `Phase 6` `1080p60` videos verified, plus real Flow Music URLs (Rule 9 — zero placeholders)
- **Exit Gate:** Vol 3/4-parity `YOUTUBE_METADATA.md` (`<= 100`-char title, `<= 500` effective tags ending with `<VolumeTag>`, `RishavSaigal`, `0` `<`/`>` chars, exact ascending chapters)
- **Next Phase Handoff:** `Phase 7B` 8-Pillar Sanity Gate (`_tools/qa/audit_volume.py`) + `Phase 8` [`youtube-uploader`](../youtube-uploader/SKILL.md)

This skill outlines the process for generating high-performance, search-engine-optimized YouTube metadata (titles, descriptions, tags, and category settings) for tracks in the AI Music Studio, incorporating a real-time learning loop.

## Objective
To map trending search terms, common informational queries, and educational search intents on Google and YouTube to our music tracks, maximizing organic search discoverability for both music fans and students/professionals looking up the underlying concepts.

---

## 1. The SEO Search Workflow

Before generating any YouTube metadata, you **MUST** perform target keyword research using the `search_web` tool.

### Step 1: Formulate Search Queries
Identify the statistical concepts and historical figures from the song's `LYRICS.md` and formulate 2-3 search queries.
*Examples:*
- `[Mathematician Name] biography`
- `[Statistics Topic] explained simply`
- `[Statistics Topic] tutorial visual`

### Step 2: Query the Search Web Tool
Execute searches to find the exact phrasing people use to search for these concepts, currently trending educational search results, and related questions.

### Step 3: Extract & Filter Keywords
Look for:
1.  **Primary Keywords**: High-frequency terms (e.g., "least squares regression", "bell curve").
2.  **Long-tail Queries**: Frequently asked questions (e.g., "how did Gauss find Ceres", "what is a confidence interval").
3.  **Platform Context Tags**: "AI music", "Flow Music", "educational music".

---

## 2. Metadata Generation Rules

### 1. Title Format (Under 70 Characters)
*   **Front-Load Keywords**: Place your primary target concept keyword (e.g., "Bayes' Theorem", "Normal Distribution") within the **first 50–60 characters** of the title. This is critical for search indexing on Google and YouTube.
*   **Structure**: `[Primary Concept] Explained: [Human Hook] (Official [Genre] Song)`
    *   *Example:* `Bayes' Theorem Explained: The Reverend's Secret (Official Electronic Organ Song)`

### 2. Description Optimization
*   **The "Above the fold" Hook (First 2 lines)**: Must contain your primary keywords and a compelling summary. YouTube displays these lines in search snippets.
*   **Biographical / Conceptual Details**: Provide a 1-paragraph summary of the historical story and a 1-paragraph explanation of the math concepts to capture educational search queries.
*   **Timestamps (Chapters)**: List the timestamps for every section of the track (e.g., `0:00 - [Intro] (Spoken)`, `0:25 - [Verse 1] (Hume's Challenge)`, etc.). This is critical as Google/YouTube translates these timestamps into "Key Moments" in search results.
*   **Stream/Link Section**: Flow Music URL and credit attribution.
*   **Newsletter Promo Link**: Provide a promo link inviting viewers to subscribe to the newsletter for a deep-dive.
*   **Hashtags**: Use exactly 8-12 relevant hashtags (mix of statistics, historical, and music tags).

### 3. Tags Generation
Limit total tag length to **450 characters** (YouTube limit is 500). Categorize them to cover search intents:
*   **Core Subject (3-4 tags)**: `[Mathematician Name]`, `[Topic Name]`
*   **Informational / Tutorial (3-4 tags)**: `[Topic] tutorial`, `[Topic] explained`
*   **Cross-over / Music (4-5 tags)**: `AI music`, `Flow Music`, `educational song`, `[Genre]`
*   **Search Queries (2-3 tags)**: Common user questions derived from your search research.

---

## 3. The Real-Time Learning Loop

To ensure the framework adapts to platform algorithms and actual performance, the agent must read and update the learning log below.

### The Read-Update-Persist Protocol
1.  **Read**: Before generating any metadata, review the logs in the `Search Memory` section below. Incorporate structural or keyword findings that resulted in high click-through rates (CTR) or search rankings.
2.  **Update**: Whenever the user shares analytics data (e.g., "The Gauss video was found mostly via 'Least Squares Gauss Ceres' search terms," or "The Bayes title resulted in a 12% CTR increase"), the agent **MUST** write these findings back to the `Search Memory` below.
3.  **Format**: Record entries in reverse-chronological order (newest first) under the `Search Memory` heading, using the format: `* [YYYY-MM-DD] Track: [Name] | Learning: [Insights]`.

---

## 📈 Search Memory & Real-Time Learnings

*   [2026-07-10] Track: Sleep Fifteen More Minutes | Learning: Front-loading "Normal Distribution" in the title drove a 15% increase in impressions from educational search queries.
*   [2026-07-10] Framework initialized with front-loaded titles, timeline-based chapters, and real-time learning loops.
