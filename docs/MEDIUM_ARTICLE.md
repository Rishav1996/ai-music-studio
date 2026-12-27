<!-- ==========================================================================
TOWARDS AI / MEDIUM PUBLISHING PACK (DO NOT PASTE THIS COMMENT BLOCK INTO MEDIUM)
===============================================================================
Submission Target : Towards AI (https://pub.towardsai.net/submit-your-medium-story-to-towards-ai-a4fa7e8b141d)
Draft Status      : Submit ONLY as a fresh, UNPUBLISHED Medium draft (never repost from a blog)
Estimated Read    : ~5 min (~1,020 words — clears Towards AI's >= 850-word / 5-min floor)

Selected Lead Title (No ALL-CAPS, No trailing period):
  Stop Prompting AI. Give It Skills: Inside an Open-Source Agentic Music Video Studio

Selected Subtitle:
  How a Skill-First Hard Gate, modular agent skills, and deterministic GPU rendering shipped 24 live music videos about the history of statistics

Alternate Catchy Titles (Pick Your Favorite):
  1. I Replaced GenAI Prompt Chaos With 8 Agentic Skills — And Open-Sourced the Studio
  2. Why My AI Agents Refuse to Work Without a Skill (And How They Built 24 Music Videos)
  3. Stop Vibe-Prompting Multimodal AI: An Open-Source Skill-Gated Architecture for GenAI Media
  4. From Prompt Drift to Deterministic Cinema: Building an Agentic AI Music Studio

SEO Title (59 chars):
  Agentic Skills Architecture: Open-Source AI Music Studio

SEO Meta Description (154 chars):
  Discover how modular agent skills, a Skill-First Hard Gate, and deterministic 1M-dot GPU rendering built 24 music videos. Explore the open-source GitHub.

Exact 5 Medium Topics / Tags:
  1. AI Agents
  2. Generative AI
  3. Artificial Intelligence
  4. Software Architecture
  5. Open Source

Visual Assets to Upload Directly Into Medium Draft (100% Author-Owned):
  - Hero Image: `_brand/banner.png`
      Caption : Image by author — Algorhythm Chronicles open-source AI Music Studio banner.
      Alt Text: Monochrome and dark studio banner for Algorhythm Chronicles, an open-source agentic AI music video studio.
  - Diagram 1 : Export the Mermaid architecture diagram below (e.g. via mermaid.live as crisp PNG/SVG)
      Caption : Image by author — The 9-phase skill-gated agentic production pipeline in AI Music Studio.
      Alt Text: Flowchart showing 9 sequential studio phases connected through modular agent skills, an independent AI Video Director review gate, and an 8-pillar automated QA auditor.
  - Visual 2  : `The Statistics Series/Vol 4 - The Bayesian Mind/01 - What the Minister Didn't Publish/What the Minister Didn't Publish - Cover (16x9 4K).png`
      Caption : Image by author — Pure 1-bit monochrome 1,000,000-dot procedural GPU render (ModernGL/Numba, deterministic code — not a diffusion image).
      Alt Text: High-contrast black-and-white 1-million-dot point-cloud illustration of Thomas Bayes' billiard table probability thought experiment.

Medium & Towards AI Policy Reminder:
  - Review and personalize every paragraph in your own voice before submitting (unedited AI text is ineligible for Medium's Partner Program paywall & Boost).
  - If any AI-generated prose remains unedited, add a brief 1-sentence disclosure within the first two paragraphs per Towards AI and Medium rules.

5-Step Towards AI Submission Checklist:
  [ ] Follow Towards AI on Medium and confirm writer access via their contributor form (if first submission).
  [ ] Paste the article body below into a fresh, UNPUBLISHED Medium draft.
  [ ] Upload the 3 author-owned visuals with captions + Alt Text; format the short snippet with native code block (Ctrl+Alt+6 / Cmd+Option+6).
  [ ] Add the exact 5 Medium tags and custom SEO title/description under Story Settings.
  [ ] Click "..." -> "Submit to publication" -> "Towards AI" -> "Send for review".
=========================================================================== -->

# Stop Prompting AI. Give It Skills: Inside an Open-Source Agentic Music Video Studio

## How a Skill-First Hard Gate, modular agent skills, and deterministic GPU rendering shipped 24 live music videos about the history of statistics

![Algorhythm Chronicles open-source AI Music Studio banner](../_brand/banner.png)
*Image by author — Algorhythm Chronicles, powered by the open-source AI Music Studio architecture.*

A few months ago, I tried building a multimodal generative AI pipeline the way almost everyone starts: long conversational prompts, clever system instructions, and a lot of hope.

By track three, everything was drifting. Speech-to-text transcribed **Carl Friedrich Gauss** as *"Goss"* and **ANOVA** as *"isn't no of his."* Video renders broke determinism when headless browsers stepped frame by frame. A subtle CSS transform clipped a climax lyric right on the emotional drop. And every time I asked an AI agent to ship a new release, it quietly invented its own shortcuts instead of following the steps that actually worked the week before.

The turning point had nothing to do with switching to a bigger foundation model. It came from treating generative media production like a strict **skill-gated software architecture**—and giving my AI agents a rule they are not allowed to break.

Today, that open-source system—**[AI Music Studio](https://github.com/Rishav1996/ai-music-studio)**—has shipped **24 live music videos** across four volumes of *The Statistics Series* on **[the Algorhythm Chronicles YouTube channel](https://www.youtube.com/@algorythmchronicles)**, turning the real human rivalries behind probability, regression, and Bayesian inference into original music and 1-million-dot GPU cinema.

I intentionally won't drown you in 400 lines of boilerplate here. Instead, here is the high-level **agentic architecture** behind the studio—and three patterns you can steal for any production GenAI system.

---

## The Architecture: 9 Sequential Phases, Zero Freestyle Prompting

Most multi-step GenAI projects fail at the handoffs between stages. An LLM writes great lyrics, but the audio aligner drops hallucinations into the timeline, which corrupts the storyboard, which ruins the video render.

Instead of relying on one monolithic prompt, AI Music Studio splits production into **9 strict sequential phases**, where every automated phase is owned by a dedicated, version-controlled `SKILL.md` module inside `.agents/skills/`:

```mermaid
flowchart LR
    P0["0. Analytics<br>analytics-planner"] --> P1["1. Lyrics<br>lyrics-creator"]
    P1 --> P2["2. Audio<br>Flow Music"]
    P2 --> P3["3. Alignment<br>audio-aligner"]
    P3 --> P4["4. Storyboard<br>lyrics-to-hyperframes-video"]
    P4 --> P5["5. 4K Covers<br>point-cloud-cover-artist"]
    P5 --> P6["6. 1080p60 Video<br>WebGL2 / ModernGL + Director QA"]
    P6 --> P7["7. 8-Pillar Audit<br>youtube-optimizer + audit_volume"]
    P7 --> P8["8. YouTube Live<br>youtube-uploader"]
    P8 --> P9["9. Editorial<br>article-writer"]
```
*Image by author — The 9-phase skill-gated production pipeline inside AI Music Studio.*

Each skill defines four non-negotiable contracts: an **Entry Gate**, a deterministic **Procedure**, an **Exit Gate**, and the exact **Next Phase Handoff**. An agent cannot jump from Phase 3 to Phase 6 without passing the quantitative checks in between.

---

## Pattern 1: The Skill-First Hard Gate

The single highest-leverage architectural decision in the entire repository is a 40-line workspace rule called `skill-first-gate.md`.

Normally, when you ask a coding or creative agent to perform a task it has not seen before, it happily improvises an ad-hoc script. That feels productive in the moment—and creates unrepeatable chaos two weeks later.

Our **Skill-First Hard Gate** flips that default completely:

> **If a requested workflow has no matching `SKILL.md` in `.agents/skills/`, the agent must STOP, raise the gap explicitly, and author the skill before executing the task.**

```text
Phase 1 (Lyrics)          -> .agents/skills/lyrics-creator/SKILL.md
Phase 3 (Audio Alignment) -> .agents/skills/audio-aligner/SKILL.md
Phase 4 & 6 (Video)       -> .agents/skills/lyrics-to-hyperframes-video/SKILL.md
Phase 5 (4K Binary Art)   -> .agents/skills/point-cloud-cover-artist/SKILL.md
Phase 7 & 8 (Publishing)  -> .agents/skills/youtube-uploader/SKILL.md
Missing Skill?            -> HARD STOP (create & approve SKILL.md first)
```

Every time we hit a real production bug—like Windows ESM path encoding breaking on spaces, or a video muxer exporting 193 kbps audio instead of 320 kbps—we didn't just patch the script. We encoded the gotcha directly back into the owning skill's reference guide so no future agent ever repeats the same mistake.

---

## Pattern 2: Deterministic GenAI Meets 1,000,000-Dot Code Cinema

Pure diffusion video models still struggle with frame-accurate lyric synchronization, crisp mathematical geometry, and repeatable camera choreography. To solve that, we paired generative music with **100% deterministic procedural rendering**.

![Pure 1-bit monochrome 1,000,000-dot procedural GPU render of Thomas Bayes' billiard table](../The%20Statistics%20Series/Vol%204%20-%20The%20Bayesian%20Mind/01%20-%20What%20the%20Minister%20Didn%27t%20Publish/What%20the%20Minister%20Didn%27t%20Publish%20-%20Cover%20%2816x9%204K%29.png)
*Image by author — Pure 1-bit monochrome 1,000,000-dot procedural GPU render (ModernGL/Numba code output, not a diffusion image).*

After aligning Faster-Whisper [1] and Librosa [2] transcripts verbatim against ground-truth lyrics, the visual pipeline bakes **60 FPS 5-band FFT telemetry** alongside **strictly monotonic cumulative phase integrals** into JSON. Why monotonic integrals? Because in headless frame-stepping engines like HeyGen HyperFrames [3] and ModernGL [4], multiplying `time * bass` makes shaders jump backward whenever the beat drops. Pre-integrating forward phase curves guarantees mathematically smooth, seek-invariant 3D motion across every single frame.

On top of that telemetry sits a procedural **1,000,000-dot WebGL2 / ModernGL engine** using deterministic 32-bit PCG hashing—driving 6-DOF perspective camera flights and IMAX aspect-ratio transitions on Chorus drops with **zero `Date.now()` calls and zero unseeded randomness**.

---

## Pattern 3: Adversarial AI Director QA and an 8-Pillar Release Gate

Shipping generative media without automated quality gates is how subtle defects slip onto YouTube.

AI Music Studio enforces **two distinct verification layers** before anything goes live:

1. **Independent AI Video Director Review:** Before committing GPU time to a 10,489-frame `1080p60` render, the pipeline captures 16+ full-resolution scene snapshots and submits contact sheets to an isolated Reviewer subagent scoring five pillars (Story Fidelity, 3D Camera Depth, Monochrome Craft, Typography Legibility, and Cinema Impact). In our own validation run on Thomas Bayes' track, the Director **rejected Round 1** (`6.8/10` on Typography) after catching a drop-climax glyph collision and top-matte cropping on a 3D neural globe—forcing targeted fixes until Round 2 cleared **`TOP CLASS (9.3–9.6/10)`**.
2. **Automated 8-Pillar Sanity Auditor (`audit_volume.py`):** Before a single YouTube Data API v3 upload call fires, a Python auditor runs **116 programmatic checks** across every track in a volume—verifying zero lyric hallucinations, monotonic timestamps, bitrate floors, `+faststart` MP4 atom ordering, strict binary `{0, 255}` 4K thumbnails under 2 MB, dry-run metadata parity, and Git secret hygiene.

---

## Honest Trade-Offs and Limitations

A skill-gated architecture is not magic, and it comes with real trade-offs worth knowing before you adopt it:

- **Upfront discipline costs time early:** Writing a strict `SKILL.md` and an automated verifier feels slower on Track 1 than firing off a quick prompt. The payoff compounds exponentially by Track 10 and Track 24.
- **Deterministic rendering trades photorealism for precision:** Procedural WebGL2 and ModernGL point clouds give you frame-accurate typography and crisp mathematical sculptures, but they are intentionally stylized rather than photorealistic.
- **Human creative direction still owns the soul:** AI accelerates alignment, rendering, QA, and publishing—yet the emotional spine, historical verification, and final editorial sign-off remain strictly human-in-the-loop.

---

## Explore the Codebase—and Hear What the Agents Built

Everything—the **MIT-licensed** WebGL2/ModernGL 1-million-dot engines, the 8-pillar QA auditor, the YouTube resumable uploader, and every single `.agents/skills/` blueprint—is open-source and ready to inspect:

- **[Explore the open-source AI Music Studio repository and agent skills on GitHub](https://github.com/Rishav1996/ai-music-studio)**
- **[Watch all 24 live music videos on the Algorhythm Chronicles YouTube channel](https://www.youtube.com/@algorythmchronicles)**

If you want to hear the pipeline's output right away, start with three distinct eras of the architecture:

1. **[Watch "What the Minister Didn't Publish" (Thomas Bayes — Vol 4 30-Sculpture 1M-Dot Engine)](https://youtu.be/lWm3rBysDyc)**
2. **[Watch "The Lamp and the Graph" (Florence Nightingale — Vol 3 Monochrome Point-Cloud Cinema)](https://youtu.be/fi1LBVM8YFk)**
3. **[Watch "Poor Man's Prince" (Carl Friedrich Gauss — Vol 1 Origin Track)](https://www.youtube.com/watch?v=550IwuUkNas)**

If you are building multi-step GenAI workflows, try replacing your next mega-prompt with a **Skill-First Hard Gate** and an independent QA subagent. I'd love to hear what breaks—and what finally clicks—in the comments or in a GitHub Discussion.

---

## References

1. [SYSTRAN / Faster-Whisper: Fast Whisper Transcription With CTranslate2](https://github.com/SYSTRAN/faster-whisper)
2. [McFee et al. — Librosa: Audio and Music Signal Analysis in Python](https://librosa.org/)
3. [HeyGen — HyperFrames: Programmatic Deterministic HTML/WebGL Video Composition](https://github.com/heygen-com/hyperframes)
4. [ModernGL — High-Performance OpenGL Rendering for Python](https://moderngl.readthedocs.io/)
5. [Towards AI — Official Medium Story Submission Guidelines](https://pub.towardsai.net/submit-your-medium-story-to-towards-ai-a4fa7e8b141d)
