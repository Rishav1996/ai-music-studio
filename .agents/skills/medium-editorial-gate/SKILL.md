---
name: medium-editorial-gate
description: >-
  Two-stage adversarial anti-decline quality gate for certifying Boost-ready
  Medium and Towards AI engineering articles. Combines an automated 10-pillar
  deterministic linter (_tools/qa/audit_medium_article.py) with a ruthless
  Independent Towards AI Gatekeeper & Boost Curator subagent requiring >= 8.8/10
  across 7 strict engineering and anti-decline pillars.
---

# Famous Medium Article & Towards AI Anti-Decline Gate (`medium-editorial-gate` v2)

> Engineered directly from real Towards AI editorial decline triggers so no teaser brochure, YouTube promo funnel, code-free overview, or AI-smelling draft ever reaches submission.

## Pipeline Position & Handoff

- **Phase:** Open-Source Distribution Quality Gate (Mandatory immediately after `medium-tech-writer`, before user submission to Medium / Towards AI).
- **Entry Gate:** Draft article (`docs/MEDIUM_ARTICLE.md`) + all referenced technical diagrams/plots (`docs/images/*.png`) authored via `medium-tech-writer`.
- **Exit Gate:**
  1. `_tools/qa/audit_medium_article.py` returns **`0 FAILED, 0 WARN`** across all **10 automated anti-decline pillars**.
  2. An **Independent Towards AI Gatekeeper & Boost Curator** subagent inspects the article and all embedded images via `read_file` with a **default-decline mindset** and awards **`VERDICT: BOOST READY (PASS)`** with **`>= 8.8/10`** on every one of the **7 Pillars**.
- **Next Phase Handoff:** Author performs personal voice review + Grammarly pass, verifies Medium profile completeness & AI-policy/paywall compliance, and submits as a fresh unpublished draft to **Towards AI**.

---

## Stage 1 — Deterministic 10-Pillar Anti-Decline Linter

```bash
python _tools/qa/audit_medium_article.py docs/MEDIUM_ARTICLE.md
```

### The 10 Mandatory Automated Pillars
1. **Word Count & Engineering Depth:** Strips HTML comment pack & code fences; enforces `1,000 <= body_words <= 2,100` (~5–10 min read) and checks Publishing Pack word-count accuracy (`±15%`).
2. **Title, Subtitle, SEO & Tags (Anti-Clickbait):** H1 title `<= 78` chars, zero non-acronym ALL-CAPS, no trailing period, **bans clickbait bro-titles** (`"Stop Prompting..."`, `"You're Doing..."`, `"This Changes Everything"`). H2 subtitle `<= 125` chars with **zero `"YouTube"` promo words**. SEO Title `<= 60` chars, SEO Description `135–160` chars, exact `5` Medium tags.
3. **Engineering Visuals Only (Zero Raw Mermaid & No AI-Abstract Hero):** `0` raw ```` ```mermaid ```` blocks; every image resolves on disk (`width >= 1200 px`), has Alt Text (`>= 30` chars) and `*Image by author...*` caption; **hard-fails if Image #1 (Hero) is an AI-generated abstract illustration** (must be an engineering architecture diagram or technical plot).
4. **Real Executable Code Depth:** **Hard-fails** if the article contains `< 2` real code blocks or `< 25` total lines of real code (`python`, `glsl`, `javascript`, `yaml`, `json`, `bash`) — never allow pure `text` arrow diagrams to masquerade as code! Upper cap `<= 120` lines so the post stays readable.
5. **Anti-Promotion & Outbound-Link Ceiling:** **Hard-fails** if total author/project self-links (`github.com/Rishav1996`, `youtube.com/@algorythmchronicles`, `youtu.be/`, `youtube.com/watch`, `doi.org/10.5281/zenodo.25677525`) exceed **`4`** in the article body, OR if YouTube links exceed **`1`** in the article body (eliminating YouTube channel-funnel rejections).
6. **Context-First Opening, Skimmability & Medium Paste Safety:** Zero lists or code in first 2 body paragraphs; average prose paragraph `<= 75` words; **zero Markdown tables in body** (Medium strips/breaks Markdown tables!); **zero backticks inside Markdown link labels** (breaks on Medium paste).
7. **Anti-AI-Slop & Syntactic Cadence Detector:** Em-dash density `<= 4.0` per 1,000 words; zero banned LLM clichés; bans repeated `"Instead of ... I ..."` antithesis crutches (`<= 1` occurrence); quoted-text ratio `< 10%`.
8. **Live Repo, DOI & Skill Parity:** Verifies minted Zenodo DOI from `CITATION.cff` appears in both body and References, verifies claimed workspace skill counts match `.agents/skills/*/SKILL.md`, bans `"click here"` / bare URLs in prose.
9. **1:1 Inline Citation Integrity:** Every `[N]` maps 1:1 to a descriptive link in `## References` (`>= 4` external technical references).
10. **Towards AI Policy & Pre-Flight Pack:** Zero prohibited topics (crypto/NFT/trading/profanity); Publishing Pack includes unpublished-draft rule, Medium profile check (real name/photo/bio), Grammarly check, AI disclosure/paywall rule, and 6-step submission checklist.

---

## Stage 2 — Ruthless Independent Towards AI Gatekeeper & Boost Curator

Spawn a fresh subagent instructed to adopt the mindset of a **Towards AI Senior Managing Editor who declines ~70% of submissions daily**. It MUST inspect the full article AND every referenced PNG via `read_file` and score **7 Pillars (`0.0–10.0`, floor `>= 8.8/10` on EVERY pillar)**:

1. **A. Towards AI Scope & Technical Substance** (Does an AI engineer learn concrete, copy-pasteable engineering techniques, or is this a thinly veiled project showcase?)
2. **B. Executable Code & Reproducibility** (Are the Python/GLSL/contract snippets real, bug-free, clearly explained, and directly tied to real failure modes?)
3. **C. Anti-Promotion & Reader Trust** (Zero YouTube-funnel feel, zero salesy CTAs, `"give more than you get"` tone?)
4. **D. Authentic Human Voice & Zero AI Smell** (Would a skeptical editor suspect an unedited LLM draft? Check rhythm, cadence, specificity, and concrete debugging details.)
5. **E. Engineering Visuals & Medium Formatting** (All PNGs inspected via `read_file`; zero AI-abstract hero, zero album-promo collage, crisp plots/diagrams, Medium-paste-safe Markdown.)
6. **F. Title, Hook & Credibility Parity** (Grounded non-clickbait engineering title, strong practitioner hook, honest limitations, exact repo/DOI/metric parity.)
7. **G. Boost & Bookmark Worthiness** (Would a senior ML/AI engineer bookmark this and share it with their team on Slack?)

- **ANY pillar `< 8.8/10` → `VERDICT: DECLINED / NEEDS REVISION`** with exact rejection reasons and surgical rewrites.
- **ALL 7 pillars `>= 8.8/10` AND Stage 1 `0 FAILED, 0 WARN` → `VERDICT: BOOST READY (PASS)`**.
