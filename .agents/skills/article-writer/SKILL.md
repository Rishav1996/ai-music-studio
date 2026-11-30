---
name: article-writer
description: Framework for writing short, concise, SEO-optimized LinkedIn Newsletter articles for Algorhythm Chronicles with a persistent engagement learning log.
---

# LinkedIn Newsletter Article Writing Framework (article-writer)

## Pipeline Position & Handoff
- **Phase:** `Phase 9B` (Volume-Level LinkedIn Newsletter, Launch Post & Release Closeout)
- **Entry Gate:** `Phase 8` all volume tracks live on YouTube (real `https://youtu.be/...` URLs + separate playlist URL) + `Phase 9A` Volume `Article Banner (16x9 1080p).png` verified
- **Exit Gate:** `ARTICLE.md` (YAML SEO header, all live YouTube links at top, zero formulas) + `LINKEDIN_POST.md` + updated `STATUS.md` & `CHANGELOG.md` committed on `release`
- **Next Phase Handoff:** Volume complete — return to `Phase 0` [`analytics-planner`](../analytics-planner/SKILL.md) or `Phase 1` [`lyrics-creator`](../lyrics-creator/SKILL.md) for the next volume

This skill outlines the process and templates for generating short, high-engagement, story-driven educational newsletter articles for **Algorhythm Chronicles** on LinkedIn, incorporating a real-time learning loop.

## Objective
To write concise, narrative-driven historical stories that teach complex statistical concepts, utilizing dramatic hooks, human conflicts, and mathematical paradoxes to capture B2B reader interest and drive plays of our music videos.

---

## 1. SEO & Metadata Rules

LinkedIn Newsletter articles are indexed by search engines. To maximize discoverability:

### YAML SEO Header
Every `ARTICLE.md` must begin with a YAML metadata header block containing the dedicated SEO metadata for copy-pasting into LinkedIn's SEO settings panel:
*   **SEO Title (Under 60 Characters)**: A search-optimized title that front-loads the primary concept keyword (e.g., `seo_title: "Normal Distribution Explained: Carl Friedrich Gauss"`).
*   **SEO Description (140–160 Characters)**: A concise meta-description summarizing the historical story, the mathematical concept, and concluding with a clear Call to Action (CTA).### Semantic Content Structure
*   **Headline & Multi-Video Embeds (Always First)**: The official YouTube video links for all tracks in the released volume must be placed at the absolute top of the article, directly under the main title. This encourages readers to explore the entire volume and generates rich media embeds.
*   **Heading Hierarchy**: Break up text using logical headings (e.g., `#` for the main title, `###` for sub-sections). This helps search engine crawlers scan and index the article.
*   **Readability & Paragraph Length**: Keep paragraphs short (2-3 sentences max) to optimize for mobile reading and lower bounce rates.
*   **Image Alt Text**: For every graphic or cover art embedded in the article, include a descriptive `alt` attribute (e.g., `alt="Algorhythm Chronicles - The Statistics Series Volume 2 Banner"`).

---

## 2. Core Narrative Guidelines

To make the newsletter highly engaging, the article must incorporate the following storytelling elements:

1.  **The Dramatic Tension Hook (Opening)**:
    *   Begin with a "Curiosity Gap" or dramatic story-driven hook in the first 2-3 sentences. Link the collective historical conflict, human struggle, or modern AI paradox to the volume's mathematical breakthroughs.
    *   *Avoid:* Dry, textbook definitions as openers.
2.  **Historical Friction & Fun Facts (Multi-Bulleted)**:
    *   Provide dedicated sections detailing the human quirks and scientific clashes behind the mathematics across the volume.
    *   Cover at least two of the following categories:
        *   *Mathematician Quirks*: Personal eccentricities (e.g., Gosset publishing as "Student" to keep trade secrets, Cardano casting horoscopes, de Moivre calculating sleep death).
        *   *Academic Rivalries*: Historical disputes and feuds (e.g., Fisher refusing to acknowledge Neyman-Pearson, Pearson dismissing Gosset's sample sizes).
        *   *Mind-Bending Paradoxes*: Counterintuitive applications of the concept (e.g., small sample variance traps, false discovery rates, p-hacking).
3.  **The Musical Metaphor (Creative Connection)**:
    *   Explain *why* the specific genre blend and instrumentation represent the mathematical concepts or the creators' emotional states across the volume.
    *   **Do not include full lyric scripts.** Instead, pull out exactly **1-2 lines** of each song's most powerful lyrics as blockquotes to tease the writing style.
4.  **No Mathematical Formulas/Equations (Critical Constraint)**:
    *   **Do NOT use mathematical formulas, algebraic equations, or formal notations** (such as LaTeX expressions, summation symbols, variables, or raw mathematical calculations) anywhere in the article.
    *   Explain all mathematical and statistical concepts purely through intuitive analogies, narrative metaphors, and high-level conceptual summaries. Keep the prose accessible to general professional readers.
5.  **Algorithmic Engagement Prompt (Outro)**:
    *   Conclude with a specific, thought-provoking question designed to start professional debates in the comments, driving LinkedIn's organic visibility.

---

## 3. Volume-Level Article Template

```markdown
---
seo_title: "[Volume Theme / Concept] Explained: [Human Hook] (Under 60 chars)"
seo_description: "[Short summary of volume story + mathematical breakthroughs + CTA. 140-160 chars]"
---

# Algorhythm Chronicles: Volume [N] — [Volume Title]
**The Complete Music Video Series:**
* 👉 Track 1: [Watch "[Track 1 Title]" on YouTube]([URL 1]) — *[1-line concept]*
* 👉 Track 2: [Watch "[Track 2 Title]" on YouTube]([URL 2]) — *[1-line concept]*
* 👉 Track 3: [Watch "[Track 3 Title]" on YouTube]([URL 3]) — *[1-line concept]*
* 👉 Track 4: [Watch "[Track 4 Title]" on YouTube]([URL 4]) — *[1-line concept]*
* 👉 Track 5: [Watch "[Track 5 Title]" on YouTube]([URL 5]) — *[1-line concept]*

---

### [Dramatic / Curiosity Hook Headline]
*[1-line description of the historical struggle and mathematical paradigm shift]*

[Brief 2-3 sentence introductory hook introducing the volume's grand theme and linking the history to modern machine learning and data science.]

---

### The Human Stories: The Minds Behind the Machines

[Short narrative paragraphs detailing the biographical struggles, obstacles, and breakthroughs of the inventors featured in this volume.]

---

### The Discoveries: How the Paradigm Shifted

[A bulleted list explaining the key statistics/math concepts discovered across the volume in intuitive, plain-English terms. Note: DO NOT use formulas, equations, or mathematical symbols/notation.]
1. **[Concept 1 (Track 1)]**: [Short, simple explanation]
2. **[Concept 2 (Track 2)]**: [Short, simple explanation]
3. **[Concept 3 (Track 3)]**: [Short, simple explanation]

---

### Historical Friction & Fun Facts

*   **[Historical Quirk / Quirky Habit]**: [1-2 sentences explaining a personal eccentricity of one of the mathematicians.]
*   **[Scientific Clash / Academic Feud]**: [1-2 sentences detailing a conflict or rivalry between the inventors.]
*   **[Statistical Paradox / Edge Case]**: [1-2 sentences illustrating a counterintuitive mathematical scenario.]

---

### Creative Connection: The Musical Metaphors

[Paragraphs explaining how each track's genre blend, dynamic transitions, and instruments connect metaphorically to the mathematics and the historical human journey.]

> Track 1 Quote: *"[Insert 1-2 lines of Track 1 lyrics]"*  
> Track 2 Quote: *"[Insert 1-2 lines of Track 2 lyrics]"*  

***

*[Provocative, open-ended question to drive comment replies]*
```

---

## 4. The Real-Time Engagement Loop

To ensure the articles adapt to reader preferences and LinkedIn's algorithm, the agent must read and update the engagement log below.

### The Read-Update-Persist Protocol
1.  **Read**: Before writing any article, review the logs in the `Engagement Memory` section below. Incorporate hook styles or structures that drove high newsletter subscription rates or click-through rates.
2.  **Update**: Whenever the user shares analytics data, the agent **MUST** write these findings back to the `Engagement Memory` below.
3.  **Format**: Record entries in reverse-chronological order (newest first) under the `Engagement Memory` heading, using the format: `* [YYYY-MM-DD] Issue: [Number] | Learning: [Insights]`.

---

## 📈 Engagement Memory & Real-Time Learnings

*   [2026-08-24] Adopted Volume-Level Unified Publishing: All tracks in a volume are produced and published simultaneously; master LinkedIn Newsletter articles embed links to every track in the volume with a cohesive multi-inventor narrative.
*   [2026-07-10] Updated guidelines to strictly prohibit mathematical formulas and equations in the article, keeping the focus entirely on conceptual and narrative-driven explanations.
*   [2026-07-10] Removed full lyrics from template to keep articles snackable and drive direct song listens.
*   [2026-07-10] Framework initialized with dedicated YAML SEO titles/descriptions, semantic styling rules, and real-time engagement learning loops.
