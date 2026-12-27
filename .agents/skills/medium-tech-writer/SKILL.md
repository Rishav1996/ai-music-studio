---
name: medium-tech-writer
description: >-
  Framework for writing hands-on, Boost-ready Medium AI engineering articles
  strictly compliant with Towards AI's official Medium submission guidelines
  (pub.towardsai.net). Enforces real runnable code, empirical failure logs,
  low self-promotion ratios, engineering diagrams/plots (no AI abstract heroes),
  and Medium AI-policy compliance.
---

# Medium AI Engineering Writer (`medium-tech-writer` v2)

> Calibrated strictly to **Towards AI's official editorial guidelines** (`pub.towardsai.net/submit-your-medium-story-to-towards-ai-a4fa7e8b141d` & `towardsai.com`) and **Medium Boost Quality Guidelines**, incorporating real lessons from Towards AI editorial reviews.

## Pipeline Position & Handoff

- **Phase:** Open-Source Distribution & Technical Evangelism (Post-Release / Companion to `Phase 9`).
- **Entry Gate:** Verified open-source repository release on `main` (`v1.0.0-oss`), real runnable code modules in `_tools/` and `.agents/`, and empirical failure logs/metrics.
- **Exit Gate:** `docs/MEDIUM_ARTICLE.md` passing `.agents/skills/medium-editorial-gate/SKILL.md` (**Stage 1:** `_tools/qa/audit_medium_article.py` `0 FAILED, 0 WARN` across all 10 anti-decline pillars **AND** **Stage 2:** Independent Towards AI Gatekeeper & Boost Curator `VERDICT: BOOST READY (PASS)` with `>= 8.8/10` on every pillar).
- **Next Phase Handoff:** Author completes a personal voice edit + Grammarly check, confirms Medium profile completeness (real name, photo, bio), and submits as a fresh **unpublished Medium draft** to **Towards AI**.

---

## 1. Non-Negotiable Towards AI Anti-Decline Rules (Learned From Real Rejections)

1. **AI Engineering Substance Over Teaser Brochures (Real Code Is Mandatory):**
   - **Never** write a high-level "overview" that withholds implementation details to funnel readers to GitHub or YouTube. Towards AI editors immediately decline teaser brochures as lacking technical depth.
   - Include **2–4 real, verified, runnable code blocks (`30–85` total code lines)** extracted directly from the live repository (Python, GLSL/JS, YAML/Markdown skill contracts, CLI verification output) with clear explanations of *why* the naive version fails and *how* the production code fixes it.
   - Format every code snippet cleanly for Medium's native code blocks (`Ctrl+Alt+6` / `Cmd+Option+6`) — never screenshots of code.
2. **Strict Anti-Promotion & Outbound-Link Ceiling ("Give More Than You Get"):**
   - Towards AI rejects articles that read like **YouTube channel funnels, album catalogs, or covert product/project PR**.
   - **Hard cap:** Maximum **`4` total author/project self-links** in the entire body (e.g., `1` GitHub repo link, `1` Zenodo DOI link, at most `1` YouTube link as a brief example of rendered output, and optionally `1` GitHub Discussions/README link). **Never** add a multi-link `"Watch Track 1 / 2 / 3 / 4"` showcase section or repeat the same repo/YouTube link 3+ times.
   - Lead with transferable **AI engineering patterns** (agent contracts, ASR ground-truth alignment, deterministic simulation/rendering math, adversarial LLM-as-a-Judge QA) — keep project/music context concise and strictly in service of the engineering lesson.
3. **Engineering Visuals Only (No AI-Generated Abstract Hero Art or Album Collages):**
   - Putting an **AI-generated abstract illustration** at the top of a Medium draft triggers instant AI-slop suspicion from human editors before they read sentence 1.
   - Use **author-built technical diagrams, quantitative plots, and QA evaluation charts** (`docs/images/`, width `>= 1200 px`, inspected via `read_file`) — **zero raw ```` ```mermaid ```` blocks**.
   - Every visual MUST have a descriptive **Alt Text** (`>= 30` chars) and an immediately following `*Image by author (...): ...*` caption.
4. **Grounded Engineering Title & Subtitle (Zero Clickbait Bro-Copy):**
   - H1 Title: **`<= 78` characters**, concrete and technical, no ALL-CAPS non-acronyms, no trailing period, and **no LinkedIn/clickbait imperative formulas** (`"Stop Prompting..."`, `"You're Using AI Wrong"`, `"This Changes Everything"`).
   - H2 Subtitle: **`<= 125` characters**, explaining the concrete engineering takeaway — **never** mention `"YouTube releases"` or promotional counts in the subtitle.
5. **Authentic Practitioner Voice (Anti-AI Cadence & Zero Slop):**
   - Em-dash ceiling: **`<= 4` per 1,000 words**; zero banned LLM clichés (`"delve"`, `"unapologetically"`, `"tapestry"`, `"game-changer"`, `"seamless"`, `"payoff compounds"`).
   - Avoid robotic LLM structural symmetry: no consecutive staccato 1-line dramatic declarations, no repeated `"Instead of X, I built Y"` / `"On paper... In reality..."` antithesis loops, and no uniform template paragraphs.
   - Ground claims in concrete production evidence: exact failure strings, real numerical deltas (`193 kbps -> 320 kbps`, `6.8/10 -> 9.5/10`, `116/116`), real file paths, and honest engineering limitations.
6. **Towards AI Length, Citations & Medium Paste Safety:**
   - Target **`1,250–1,850` body prose words** (`6–9 min` read — comfortably clearing Towards AI's `>= 850`-word / `5+ min` floor with enough depth for real code walkthroughs).
   - Every inline `[N]` citation maps 1:1 to a descriptive link in `## References` (`< 10%` quoted text).
   - **Medium Paste Hygiene:** Never put backticks inside Markdown link labels (e.g., `` [`v1.0.0-oss`] `` breaks on Medium paste) and avoid Markdown tables in the article body (Medium does not render Markdown tables natively!).
7. **Medium & Towards AI Policy Compliance:**
   - Zero financial/crypto/NFT/stock-trading topics; zero profanity.
   - **Unpublished Medium draft only** (never reposted from a personal blog).
   - **Author Profile Gate:** Medium profile MUST have real full name, profile picture, and completed bio.
   - **AI Disclosure & Paywall Rule:** Unedited AI-generated prose is **barred from the Medium Partner Program paywall** and declined by Towards AI. Author MUST edit/personalize the draft in their own voice (and run Grammarly); if any AI-drafted text remains directly in the submission, disclose it explicitly within the **first two paragraphs** and keep Partner Program metering **OFF**.

---

## 2. Standard Towards AI Engineering Article Structure

1. **Publishing Metadata Pack (HTML Comment — Do Not Paste Into Medium Body):** Lead Title + 3 Technical Alternates, Subtitle, SEO Title (`<= 60` chars), SEO Meta Description (`135–160` chars), `5` Exact Medium Tags, Image Upload Pack (paths, captions, Alt Text), **Medium Formatting & Profile Pre-Flight Checklist** (Title/Subtitle styles, native code blocks, Grammarly check, AI disclosure/paywall check, contributor form check).
2. **Article Body (Medium-Paste-Ready):**
   - **H1 Title** + **H2 Subtitle**
   - **Hero Visual:** Clean programmatic **Engineering Architecture Diagram** (`docs/images/02_architecture_9phase_pipeline.png`)
   - **Context-First Engineering Problem Statement** (concrete failure mode & why naive LLM orchestration fails in production — zero lists/code in first 2 paragraphs)
   - **Pattern 1 — Skill-First Execution Hard Gate** (real `SKILL.md` / rule contract structure + why 4-part contracts beat long system prompts)
   - **Pattern 2 — Ground-Truth ASR Alignment & Monotonic Audio-Phase Integration** (real Whisper failure quotes + real Python `np.cumsum()` phase-integral code + quantitative engineering plot comparing broken `t * energy` vs. monotonic integral + real GLSL 32-bit PCG hash)
   - **Pattern 3 — Adversarial LLM-as-a-Judge Director + Deterministic 8-Pillar Verification** (real Python `check_moov_front` / pixel-gate snippet + empirical Round 1 `6.8/10` → Round 2 `9.5/10` visual diagram + `116/116` audit breakdown)
   - **Honest Trade-Offs & When Not to Use This Architecture** (concrete engineering costs & failure boundaries)
   - **Reproducibility & Open-Source Reference** (restrained, non-promotional closing with `1` GitHub link, `1` Zenodo DOI citation, and at most `1` YouTube link)
   - **References (`[1]`–`[N]`)**
