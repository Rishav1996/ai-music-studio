---
name: medium-tech-writer
description: >-
  Framework for writing high-curiosity, Boost-ready Medium engineering and
  architecture articles compliant with Towards AI's official Medium submission
  guidelines (pub.towardsai.net). Use when drafting technical Medium articles
  about Agentic AI, Generative AI pipelines, or open-source studio architecture
  designed to drive GitHub stars and YouTube channel discovery.
---

# Medium Technical & Architecture Writer (`medium-tech-writer`)

> Calibrated to **Towards AI's official Medium submission guidelines** (`pub.towardsai.net/submit-your-medium-story-to-towards-ai-a4fa7e8b141d`) and **Medium Boost quality criteria**.

## Pipeline Position & Handoff

- **Phase:** Open-Source Distribution & Technical Evangelism (Post-Release / Companion to `Phase 9`).
- **Entry Gate:** Verified open-source repository release on `main` (`v1.0.0-oss`), live YouTube showcase URLs (`@algorythmchronicles`), and real empirical engineering results/friction points from the codebase.
- **Exit Gate:** `docs/MEDIUM_ARTICLE.md` passing every Towards AI & Medium Boost gate (`>= 850` words / `5+ min` read, Title + Subtitle without ALL-CAPS or trailing periods, author-credited image captions + Alt Text, descriptive link labels, numbered `[1]`–`[N]` references, `< 10%` quoted text, `5` exact Medium tags, and AI-policy compliance checklist) **AND** passing `.agents/skills/medium-editorial-gate/SKILL.md` (`_tools/qa/audit_medium_article.py` `0 FAILED / 0 WARN` + Independent Boost Curator `VERDICT: BOOST READY (PASS)` with `>= 8.5/10` across all 6 pillars).
- **Next Phase Handoff:** Run `medium-editorial-gate` first; only after `BOOST READY (PASS)` does the user review/personalize voice and submit as an **unpublished Medium draft** to **Towards AI** (`... → Submit to publication → Towards AI`).

---

## 1. Medium Boost & Towards AI Core Invariants

1. **Firsthand Authority ("Anti-Write-Around" Rule):**
   - Never summarize generic docs or write "What is X?" primers.
   - Anchor every article in **real engineering friction you actually built and debugged** — concrete failure modes, rejected iterations, verified benchmarks, and trade-offs.
2. **Lean Intrigue + High Read Ratio (`950–1,200` words · `5 min` read):**
   - Clear Towards AI's **`>= 850`-word / `5-minute` read** floor so editors do not reject the piece as thin, while staying intentionally concise and architectural (zero 100-line code dumps) so readers click straight into the GitHub repository and YouTube channel to explore the full implementation.
   - Short `2–3` sentence paragraphs, bold key metrics, callout quotes, and crisp H2/H3 section rhythm for mobile & desktop skimmability.
3. **Title & Subtitle Discipline:**
   - Provide **1 selected Lead Title + Subtitle** plus **4 strong alternate titles**.
   - **No ALL-CAPS**, **no trailing period** on the title, **no misleading clickbait** — promise concrete engineering value backed by real artifacts.
4. **Context-First Opening (No Early Lists or Code):**
   - Never jump straight into bullet points or code. Open with a 2–3 paragraph practitioner story establishing the real-world pain point and stakes.
5. **Images, Captions & Accessibility (No Raw Mermaid Blocks!):**
   - **Never leave raw ```` ```mermaid ```` code blocks** inside a Medium article body (Medium does not render Mermaid natively). Render crisp high-DPI (`2400×1350`) programmatic PNG architecture diagrams and visual showcases into `docs/images/` and visually inspect every PNG via `read_file` before shipping to verify zero typos, zero clipped text, and gallery-grade spacing.
   - Use **author-owned visuals only** (programmatic Python diagrams, real published covers, or a text-free AI editorial hero) — never generic stock art.
   - Every visual MUST include:
     - **Caption with explicit credit** directly beneath (`Image by author (programmatic architecture diagram) — ...`; any AI-generated visual MUST be explicitly labeled `Image by author (AI-generated editorial illustration)` per Towards AI/Medium rules).
     - **Descriptive Alt Text** (`Alt text: ...`).
   - **Full Published Continuity:** When narrating the studio's evolution, accurately cover and link every published volume (`Vol 1`, `Vol 2`, `Vol 3`, `Vol 4`).
6. **Code, Citations & Descriptive Links:**
   - Include at most `0–1` tiny illustrative snippet (`<= 12` lines) formatted for Medium's native code block (`Ctrl+Alt+6` / `Cmd+Option+6`) — never screenshots of code.
   - Use **descriptive hyperlink labels** everywhere (never `"click here"` or raw URLs).
   - Cite factual claims and tools with **numbered inline bracket references (`[1]`, `[2]`, ...)** linked to a `## References` section (`< 10%` quoted text).
7. **Medium & Towards AI Content Policy:**
   - Zero profanity; zero crypto, NFT, stock-market, or trading topics.
   - **Unpublished Medium draft only:** Never publish the article on a personal blog before submitting to Towards AI.
   - **AI Disclosure Rule:** Unedited AI-generated prose is ineligible for Medium's Partner Program paywall and Boost distribution. The author should review and personalize the draft in their own voice; if AI-generated text remains directly in the published story, disclose it explicitly within the **first two paragraphs** per Medium/Towards AI rules.

---

## 2. Standard Article Structure

1. **Publishing Metadata Pack (Do Not Paste Into Medium Body):** Lead Title, Subtitle, 4 Alternate Titles, SEO Title (`<= 60` chars), SEO Description (`140–160` chars), `5` Exact Medium Tags, Hero Visual + Alt Text/Caption, AI-Policy Disclosure Note, and 5-Step Towards AI Submission Checklist.
2. **Article Body (Ready to Paste Into Medium Draft):**
   - **H1 Title** + **H2 Subtitle**
   - **Hero Visual** (`caption` + `alt text`)
   - **Context-First Hook** (real production pain point + stakes)
   - **High-Level Architecture Overview** + **Custom Visual Diagram** (`Image by author` + `alt text`)
   - **3 Stealable Agentic Architecture Patterns** (brief, concrete, showing real bugs solved & metrics — leaving code deep-dives for GitHub)
   - **See & Hear What the Pipeline Built** (dual curiosity CTA with descriptive links to GitHub repo & 2–3 curated YouTube releases on `@algorythmchronicles`)
   - **Short Nuanced Takeaway / Limitations** (Boost curators value honest trade-offs)
   - **References (`[1]`–`[N]`)**
