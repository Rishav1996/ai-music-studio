---
name: medium-editorial-gate
description: >-
  Two-stage adversarial quality gate for certifying high-impact, Boost-ready
  Medium and Towards AI engineering articles. Combines an automated 8-pillar
  deterministic linter (_tools/qa/audit_medium_article.py) with an Independent
  Medium Boost Curator subagent review requiring >= 8.5/10 across 6 editorial
  pillars before an article is approved for submission.
---

# Famous Medium Article Editorial & Boost Gate (`medium-editorial-gate`)

> Mirrors AI Music Studio's **Independent AI Video Director QA Gate** (`TOP CLASS`) and **8-Pillar Volume Sanity Auditor**, applied to technical writing so no generic, stale, or AI-sounding Medium draft ever ships.

## Pipeline Position & Handoff

- **Phase:** Open-Source Distribution Quality Gate (Mandatory immediately after `medium-tech-writer`, before user submission to Medium / Towards AI).
- **Entry Gate:** Draft article (`docs/MEDIUM_ARTICLE.md`) + all referenced visuals (`docs/images/*.png`) authored via `medium-tech-writer`.
- **Exit Gate:**
  1. `_tools/qa/audit_medium_article.py` returns **`0 FAILED, 0 WARN`** across all **8 automated pillars**.
  2. An **Independent Medium Boost Curator / Towards AI Senior Editor** subagent inspects the article and all embedded images via `read_file` and awards **`VERDICT: BOOST READY (PASS)`** with **`>= 8.5/10`** on every one of the **6 Boost Pillars**.
- **Next Phase Handoff:** User reviews/personalizes voice and submits as a fresh, unpublished Medium draft to **Towards AI**.

---

## Stage 1 — Deterministic 8-Pillar Linter Gate

Run the zero-dependency Python auditor against the target draft:

```bash
python _tools/qa/audit_medium_article.py docs/MEDIUM_ARTICLE.md
```

### The 8 Mandatory Automated Pillars
1. **Word Count & Read-Time Sweet Spot:** Strips HTML comment blocks and code fences; requires `850 <= body_words <= 1550` (~4.5–7.5 min read) and checks that the Publishing Pack word-count estimate matches actual body words within `±15%`.
2. **Title, Subtitle, SEO & Tag Hygiene:** H1 title present with zero non-acronym ALL-CAPS words and no trailing period; H2 subtitle present; SEO Title `<= 60` chars; SEO Meta Description `135–160` chars; exact `5` Medium tags.
3. **Visual & Zero-Mermaid Integrity:** `0` raw ```` ```mermaid ```` blocks; every Markdown image resolves on disk with width `>= 1200 px`, descriptive Alt Text (`>= 30` chars), and an immediately following `*Image by author...*` caption (with explicit AI disclosure for any AI-generated visual).
4. **Context-First Opening & Skimmability:** First 2 body paragraphs contain zero bullet lists or code fences; average prose paragraph length `<= 65` words; total code block lines `<= 15`.
5. **Anti-AI-Slop & Boost-Killer Detector:** Hard-fails on em-dash density `> 6` per 1,000 body words, banned LLM cliché phrases (e.g., `"delve"`, `"unapologetically"`, `"tapestry"`, `"game-changer"`, `"revolutionize"`, `"in conclusion"`, `"let's dive in"`, `"payoff compounds dramatically"`), and quoted-text ratio `>= 10%`.
6. **Live Repo & Catalog Parity:** Verifies all 4 published volumes (`Vol 1`–`Vol 4`) are referenced with live YouTube URLs, checks that the live minted Zenodo DOI from `CITATION.cff` appears in both prose/CTA and References, bans `"click here"` / bare prose URLs, and verifies claimed skill counts match `.agents/skills/*/SKILL.md`.
7. **Citation & Reference Integrity:** Every inline `[N]` citation maps 1:1 to a numbered `## References` item with a descriptive Markdown link.
8. **Towards AI Policy & Publishing Pack:** Zero banned topics (crypto/NFT/trading/profanity), unpublished-draft warning, AI-disclosure reminder, and 5-step submission checklist present in the Publishing Pack.

**Gate Rule:** Do **not** proceed to Stage 2 until Stage 1 exits `0` with **`0 FAILED`** and **`0 WARN`**.

---

## Stage 2 — Adversarial Independent Medium Boost Curator Gate

Spawn a fresh, independent subagent (`define_subagent` / `invoke_subagent`) acting as a **Senior Medium Boost Curator & Towards AI Editorial Reviewer**. Pass it **only**:
- The article file path (`docs/MEDIUM_ARTICLE.md`)
- The image file paths (`docs/images/*.png`) to inspect visually via `read_file`
- The 6-pillar scoring rubric below

Do **not** bias the reviewer with drafting history or excuses.

### The 6 Famous-Article Boost Pillars (`>= 8.5/10` Required on EVERY Pillar)

| Pillar | What Makes It Famous / Boost-Worthy | Auto-Rejection Red Flags |
|---|---|---|
| **A. Scroll-Stopping Hook & Title CTR** | Specific practitioner stakes in lines 1–3; genuine curiosity gap backed by real proof; compelling, concrete H1 + H2. | Generic AI opening ("AI is transforming..."), vague title, clickbait not backed by the body. |
| **B. Anti-AI Human Voice & Originality** | Firsthand lived friction, crisp sentence variety, concrete anecdotes, zero robotic symmetry. | Em-dash spam, triad-sentence repetition, stock LLM transitions ("On paper... In reality..."), puffery. |
| **C. Architectural Signal & Stealable Value** | Clear mental model + crisp failure→fix metrics engineers can borrow today, without turning into a 200-line tutorial dump. | Hand-wavy claims without metrics, or dense boilerplate code walls. |
| **D. Visual Storytelling & Pacing** | Every PNG inspected via `read_file`: clean typography, zero overlaps/typos, distinct visual purpose per section, mobile-friendly paragraph rhythm. | Raw Mermaid, redundant graphics, cluttered labels, 100+ word wall-of-text paragraphs. |
| **E. Credibility, Honesty & Repo Parity** | Verified live numbers (track math, skill counts, real Round 1 failures, honest trade-offs, live Zenodo DOI & Vol 1–4 links). | Inflated claims, arithmetic slips, broken CTAs, missing limitations. |
| **F. Discovery & Conversion Flywheel** | Natural, irresistible curiosity pull to star the GitHub repo, cite the DOI, and watch the YouTube catalog — zero pushy marketing tone. | Salesy CTA, generic "check out my repo", dead links. |

### Verdict Protocol
- **`VERDICT: BOOST READY (PASS)`** — Every pillar scores `>= 8.5/10` and `audit_medium_article.py` is `100% PASS`. Article is certified ready for Medium / Towards AI submission.
- **`VERDICT: NEEDS REVISION`** — Any single pillar scores `< 8.5/10`. Reviewer must return exact line-level defects and surgical rewrites. Author fixes all items, re-runs Stage 1 (`audit_medium_article.py`), and submits Round 2 to the reviewer until **`BOOST READY (PASS)`** is earned.
