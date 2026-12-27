# AI Music Studio — Algorhythm Chronicles

<p align="center">
  <img src="_brand/banner.png" alt="Algorhythm Chronicles Banner" width="100%">
</p>

<p align="center">
  <strong>Skill-gated agentic multimedia studio combining original music, deterministic 1-million-dot GPU/WebGL2 cinema, and automated quality gates across 24 live releases.</strong>
</p>

<p align="center">
  <a href="https://github.com/Rishav1996/ai-music-studio/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/Rishav1996/ai-music-studio/ci.yml?branch=main&style=for-the-badge&label=CI" alt="CI Status"></a>
  <a href="https://doi.org/10.5281/zenodo.25677525"><img src="https://zenodo.org/badge/github/1436371064.svg" alt="Zenodo DOI 10.5281/zenodo.25677525"></a>
  <a href="https://github.com/Rishav1996/ai-music-studio/releases"><img src="https://img.shields.io/badge/Published-24%20Tracks%20%C2%B7%204%20Volumes-success?style=for-the-badge" alt="Published Releases"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Code%20License-MIT-blue?style=for-the-badge" alt="MIT Code License"></a>
  <a href="CONTENT_LICENSE.md"><img src="https://img.shields.io/badge/Creative%20IP-All%20Rights%20Reserved-blueviolet?style=for-the-badge" alt="Creative IP License"></a>
</p>

<p align="center">
  <a href="https://www.youtube.com/@algorythmchronicles"><img src="https://img.shields.io/badge/YouTube-%40algorythmchronicles-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube Channel"></a>
  <a href="https://www.linkedin.com/newsletters/algorhythm-chronicles-7215951838848143360/"><img src="https://img.shields.io/badge/LinkedIn-Algorhythm%20Chronicles-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn Newsletter"></a>
  <a href="https://github.com/Rishav1996/ai-music-studio/discussions"><img src="https://img.shields.io/badge/GitHub-Discussions-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Discussions"></a>
  <a href="https://github.com/sponsors/Rishav1996/"><img src="https://img.shields.io/badge/Sponsor-GitHub%20Sponsors-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white" alt="GitHub Sponsors"></a>
</p>

<p align="center">
  <a href="#-about-the-studio">About</a> ·
  <a href="#-the-9-phase-skill-gated-pipeline">Pipeline</a> ·
  <a href="#-quickstart--cli-tools">Quickstart</a> ·
  <a href="#-repository-architecture">Architecture</a> ·
  <a href="#-published-discography-24-live-releases">Discography</a> ·
  <a href="#-research-citation--deep-dive">Citation</a> ·
  <a href="#-dual-licensing--intellectual-property">License</a>
</p>

---

## 📖 About The Studio

**AI Music Studio** is an open-source, skill-gated multi-agent production studio and deterministic GPU/WebGL2 rendering suite created, composed, and engineered by **Rishav Saigal**. It powers **Algorhythm Chronicles** across [YouTube (`@algorythmchronicles`)](https://www.youtube.com/@algorythmchronicles) and the [LinkedIn Newsletter](https://www.linkedin.com/newsletters/algorhythm-chronicles-7215951838848143360/).

Instead of chaining brittle mega-prompts, the studio enforces a **Skill-First Execution Hard Gate** ([`.agents/rules/skill-first-gate.md`](.agents/rules/skill-first-gate.md)):

- **11 Modular Agent Skills** (`8` core production phases + `3` open-source editorial, Boost-QA, and DOI archival skills) with strict Entry/Exit contracts.
- **Deterministic 1-Million-Dot Cinema:** ModernGL/Numba (`_tools/videogen/`) and HeyGen HyperFrames WebGL2 (`_tools/hyperframes/`) driven by 60 FPS monotonic audio-phase integrals and pure `{0, 255}` binary 4K cover synthesis (`_tools/coverart/`).
- **Adversarial & Automated Verification:** Independent AI Video Director & Towards AI Gatekeeper checks paired with deterministic auditors (`_tools/qa/audit_volume.py` — `116/116` checks; `_tools/qa/audit_medium_article.py` — `28/28` checks).
- **24 Live Published Releases & Permanent DOI:** Archived on Zenodo ([`10.5281/zenodo.25677525`](https://doi.org/10.5281/zenodo.25677525)) with `24/24` verified YouTube and Flow Music links.

> **Lightweight Git Repository Note:** Raw binary audio/video masters (`.wav`, `.mp3`, `.mp4`) are git-ignored to keep cloning fast. Every published track's `1080p60` music video and original audio can be streamed directly via the discography links below.

---

## 🚀 The 9-Phase Skill-Gated Pipeline

Every volume follows a strict, repeatable 9-phase engineering and creative pipeline codified in [`.agents/AGENTS.md`](.agents/AGENTS.md) and governed by [`.agents/rules/skill-first-gate.md`](.agents/rules/skill-first-gate.md):

<p align="center">
  <img src="docs/images/02_architecture_9phase_pipeline.png" alt="The 9-Phase Skill-Gated Generative Media Pipeline across 11 modular agent skills" width="100%">
</p>

| Phase | Stage | Active Skill / Tooling | Deliverable |
|:---:|:---|:---|:---|
| **0** | Analytics & Brief *(optional)* | [`analytics-planner`](.agents/skills/analytics-planner/SKILL.md) + `_tools/analytics/` | Data-driven genre & pacing brief |
| **1** | Biographical Lyrics | [`lyrics-creator`](.agents/skills/lyrics-creator/SKILL.md) | `LYRICS.md` (5-genre palette, musical-first) |
| **2** | Music Generation | Google Flow Music | Master `.wav` / `.mp3` audio |
| **3** | Transcription & Alignment | [`audio-aligner`](.agents/skills/audio-aligner/SKILL.md) + `_tools/transcribe_and_profile.py` | Verbatim `audio_timeline.json` (`0` hallucinations) |
| **4** | Narrative Storyboard | [`lyrics-to-hyperframes-video`](.agents/skills/lyrics-to-hyperframes-video/SKILL.md) *(Steps 1–4)* | `STORYBOARD.md` + `scenes.json` |
| **5** | 4K Binary Cover Art | [`point-cloud-cover-artist`](.agents/skills/point-cloud-cover-artist/SKILL.md) + `_tools/coverart/` | Pure `{0, 255}` B&W `16:9 4K (<= 2 MB)`, `1:1`, `2:3` |
| **6** | 1080p60 Video & Director QA | [`lyrics-to-hyperframes-video`](.agents/skills/lyrics-to-hyperframes-video/SKILL.md) *(Step 5)* + `_tools/hyperframes/` & `_tools/videogen/` | `1080p60` master + `[Web 320kbps].mp4` (`+faststart`) |
| **7** | YouTube SEO & 8-Pillar Audit | [`youtube-optimizer`](.agents/skills/youtube-optimizer/SKILL.md) + `_tools/qa/audit_volume.py` | `YOUTUBE_METADATA.md` + `100%` QA pass |
| **8** | YouTube Publishing | [`youtube-uploader`](.agents/skills/youtube-uploader/SKILL.md) + `_tools/youtube/` | Live `public` videos + separate Volume playlist |
| **9** | Volume Banner & Newsletter | [`point-cloud-cover-artist`](.agents/skills/point-cloud-cover-artist/SKILL.md) + [`article-writer`](.agents/skills/article-writer/SKILL.md) | Volume banner + `ARTICLE.md` + `LINKEDIN_POST.md` |
| **OSS** | Medium Boost Gate & Zenodo DOI | [`medium-tech-writer`](.agents/skills/medium-tech-writer/SKILL.md) + [`medium-editorial-gate`](.agents/skills/medium-editorial-gate/SKILL.md) + [`doi-research-publisher`](.agents/skills/doi-research-publisher/SKILL.md) | Certified `docs/MEDIUM_ARTICLE.md` + `CITATION.cff` / `.zenodo.json` |

### Four Volumes of Architectural Evolution

<p align="center">
  <img src="docs/images/03_four_volumes_evolution.png" alt="Four generations of visual and architectural evolution across The Statistics Series Volumes 1 to 4" width="100%">
</p>

*Read the full engineering story behind these four architectural leaps in [`docs/MEDIUM_ARTICLE.md`](docs/MEDIUM_ARTICLE.md).*

---

## 🛠️ Quickstart & CLI Tools

### Prerequisites
- **Python 3.11+** (OpenGL-capable GPU recommended for ModernGL 1M-dot rendering)
- **FFmpeg 7+** (`ffmpeg` and `ffprobe` on `PATH`)
- **Node.js 20+** (for the HeyGen HyperFrames WebGL2 engine in [`_tools/hyperframes/`](_tools/hyperframes/README.md))

### 1. Clone & Install Dependencies
```bash
git clone https://github.com/Rishav1996/ai-music-studio.git
cd ai-music-studio

# Python production environment
python -m venv .venv
# Windows: .venv\Scripts\activate  |  macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

# Optional: HyperFrames WebGL2 engine dependencies
cd _tools/hyperframes && npm install && cd ../..

# Optional: Environment variables for YouTube Data API v3 tools
cp .env.example .env
```

### 2. Run Studio Tools & Verification Gates
```bash
# Phase 3: Transcribe & profile audio (Faster-Whisper + Librosa)
python _tools/transcribe_and_profile.py "<path/to/track.mp3>"

# Phase 5: Render 1-Million Dot 4K Pure B&W Cover Art & Posters
python _tools/coverart/generate_point_cloud_cover.py --help

# Phase 6 (HyperFrames): Extract 60fps monotonic FFT audio telemetry
python _tools/hyperframes/extract_audio_features.py "<track.mp3>" assets/audio_features.json 180 60

# Phase 7: Run 8-Pillar Volume Sanity Auditor (116 checks)
python _tools/qa/audit_volume.py --vol-dir "The Statistics Series/Vol 4 - The Bayesian Mind" --playlist-title "Statistics | Vol 4 - The Bayesian Mind" --vol-tag TheBayesianMind

# Phase 8: Audit YouTube channel metadata (requires GOOGLE_CLOUD_API in .env)
python _tools/youtube/audit_channel.py

# OSS Distribution: Run 10-Pillar Towards AI Anti-Decline Gate & Python compile check
python _tools/qa/audit_medium_article.py docs/MEDIUM_ARTICLE.md
python -m compileall -q -x "(\.venv|node_modules)" _tools
```

---

## 📂 Repository Architecture

```text
ai-music-studio/
├── The Statistics Series/              # Published Volumes 1–4 (lyrics, timelines, covers, articles)
│   ├── Vol 1 - The Foundation/         # 6 released tracks
│   ├── Vol 2 - The Inference Engine/   # 6 released tracks (with Manim scenes)
│   ├── Vol 3 - The Pattern Seekers/    # 6 released tracks (1M-Dot monochrome)
│   ├── Vol 4 - The Bayesian Mind/      # 5 released tracks (30-sculpture 1M-Dot)
│   └── SERIES_PLAN.md                  # Verified historical biographies (Vols 1–4)
├── Archive/Machine Minds Ignite/       # Published standalone debut single cover
├── _brand/                             # Channel banners, logo, profile picture, watermark
├── _tools/                             # Open-source production engines & CLI tools (MIT)
│   ├── hyperframes/                    # WebGL2 1M-Dot 3D Story Engine + GSAP rig + QA verifier
│   ├── coverart/                       # 1-Million Dot Pure B&W 4K Cover & Poster Engine
│   ├── videogen/                       # ModernGL GPU Renderer, 30-Shape Atlases & Lyric Alignment
│   ├── qa/                             # 8-Pillar Volume & Medium Auditors (audit_volume.py, audit_medium_article.py)
│   ├── youtube/                        # YouTube Data API v3 Channel Auditor & Resumable Uploader
│   ├── analytics/                      # YouTube Studio CSV analytics & planning toolkit
│   └── transcribe_and_profile.py       # Faster-Whisper + Librosa acoustic pipeline
├── .agents/                            # Agent operating rules & 11 modular studio skills (MIT)
│   ├── AGENTS.md                       # 9-Phase Sequential Production Pipeline
│   ├── rules/                          # Skill-first hard gate & branching strategy
│   └── skills/                         # analytics-planner, lyrics-creator, audio-aligner,
│                                       # lyrics-to-hyperframes-video, point-cloud-cover-artist,
│                                       # youtube-optimizer, youtube-uploader, article-writer,
│                                       # medium-tech-writer, medium-editorial-gate, doi-research-publisher
├── docs/                               # Certified Medium architecture story, 4 custom PNG visuals & DOI dossier
├── CITATION.cff & .zenodo.json         # Machine-readable Zenodo DOI citation metadata (10.5281/zenodo.25677525)
├── STATUS.md & CHANGELOG.md            # Live 24-track release dashboard & Keep-a-Changelog history
└── LICENSE & CONTENT_LICENSE.md        # Dual license (MIT code + All Rights Reserved creative IP)
```

---

## 🎵 Published Discography (`24` Live Releases)

> For release dates, per-track LinkedIn essays, and platform status in a single table, see **[`STATUS.md`](STATUS.md)**.

<details open>
<summary><strong>Volume 4 — "The Bayesian Mind"</strong> <em>(5 Tracks · Released Nov 30, 2026)</em></summary>

*How a secret desk-drawer theorem taught humanity — and artificial intelligence — to update belief with new evidence.*
* 📺 **YouTube Playlist:** [Statistics | Vol 4 - The Bayesian Mind](https://www.youtube.com/playlist?list=PLBDjY_pE6Dxw)
* 📰 **LinkedIn Newsletter:** [Algorhythm Chronicles Vol 4: The Bayesian Mind](https://www.linkedin.com/pulse/algorhythm-chronicles-volume-4-bayesian-mind-rishav-saigal-emm5f/)

| Track | Title | Historical Subject | Core Statistical Concept | Official Music Video | Streaming Audio |
|:---:|:---|:---|:---|:---:|:---:|
| **01** | [**What the Minister Didn't Publish**](The%20Statistics%20Series/Vol%204%20-%20The%20Bayesian%20Mind/01%20-%20What%20the%20Minister%20Didn%27t%20Publish/LYRICS.md) | Thomas Bayes | Bayes' Theorem, Prior & Posterior Updating | [YouTube](https://youtu.be/lWm3rBysDyc) | [Flow Music](https://www.flowmusic.app/song/2e19b65a-09ba-491c-b951-baeccd5b5092) |
| **02** | [**The Friend Who Told the World**](The%20Statistics%20Series/Vol%204%20-%20The%20Bayesian%20Mind/02%20-%20The%20Friend%20Who%20Told%20the%20World/LYRICS.md) | Richard Price | Posthumous Publication, Inverse Probability | [YouTube](https://youtu.be/U4SNg1Trvuc) | [Flow Music](https://www.flowmusic.app/song/94bc8494-4b0f-48b1-9d6f-c0dc95cf8e11) |
| **03** | [**Napoleon's Mathematician**](The%20Statistics%20Series/Vol%204%20-%20The%20Bayesian%20Mind/03%20-%20Napoleon%27s%20Mathematician/LYRICS.md) | Pierre-Simon Laplace | Rule of Succession, Celestial Mechanics & Probability | [YouTube](https://youtu.be/5KQRa7K_ebs) | [Flow Music](https://www.flowmusic.app/song/07d58122-55cb-417f-bdbe-5cefcf4fe6f2) |
| **04** | [**Solitaire**](The%20Statistics%20Series/Vol%204%20-%20The%20Bayesian%20Mind/04%20-%20Solitaire/LYRICS.md) | Stanislaw Ulam & John von Neumann | Monte Carlo Simulation, Random Sampling | [YouTube](https://youtu.be/GE-tXyxMH0k) | [Flow Music](https://www.flowmusic.app/song/524b2b49-f42d-4b4b-9e6d-7c8153d60e21) |
| **05** | [**Ninety-Eight Years of Being Right**](The%20Statistics%20Series/Vol%204%20-%20The%20Bayesian%20Mind/05%20-%20Ninety-Eight%20Years%20of%20Being%20Right/LYRICS.md) | Harold Jeffreys | Objective Bayesianism, Jeffreys Prior | [YouTube](https://youtu.be/MkZYFHOcVLc) | [Flow Music](https://www.flowmusic.app/song/30eefabd-1bfb-419e-a02e-f41e4e0d32fa) |

</details>

<details>
<summary><strong>Volume 3 — "The Pattern Seekers"</strong> <em>(6 Tracks · Released Oct 31, 2026)</em></summary>

*The human drive to find order in overwhelming chaos, disease, and society.*
* 📺 **YouTube Playlist:** [Statistics | Vol 3 - The Pattern Seekers](https://www.youtube.com/playlist?list=PLRUVgOZPsbf8)
* 📰 **LinkedIn Newsletter:** [Algorhythm Chronicles Vol 3: The Pattern Seekers](https://www.linkedin.com/pulse/algorhythm-chronicles-volume-3-pattern-seekers-rishav-saigal-vbmof)

| Track | Title | Historical Subject | Core Statistical Concept | Official Music Video | Streaming Audio |
|:---:|:---|:---|:---|:---:|:---:|
| **01** | [**Regression to Mediocrity**](The%20Statistics%20Series/Vol%203%20-%20The%20Pattern%20Seekers/01%20-%20Regression%20to%20Mediocrity/LYRICS.md) | Francis Galton | Regression to the Mean, Hereditary Correlation | [YouTube](https://youtu.be/0_1EuFoy4CA) | [Flow Music](https://www.flowmusic.app/song/815f0248-be55-48e8-916d-6a8fa6719966) |
| **02** | [**The Average Body**](The%20Statistics%20Series/Vol%203%20-%20The%20Pattern%20Seekers/02%20-%20The%20Average%20Body/LYRICS.md) | Adolphe Quetelet | Normal Distribution in Society, *l'homme moyen*, BMI | [YouTube](https://youtu.be/h-4t1i0h-XI) | [Flow Music](https://www.flowmusic.app/song/a7da17cf-a333-4088-8521-c7d2ea2aa5ac) |
| **03** | [**The Lamp and the Graph**](The%20Statistics%20Series/Vol%203%20-%20The%20Pattern%20Seekers/03%20-%20The%20Lamp%20and%20the%20Graph/LYRICS.md) | Florence Nightingale | Polar Area Coxcomb Diagram, Crimean Mortality | [YouTube](https://youtu.be/fi1LBVM8YFk) | [Flow Music](https://www.flowmusic.app/song/2b1f7a56-a317-4283-9572-cf4f531a2751) |
| **04** | [**The Binary of Being**](The%20Statistics%20Series/Vol%203%20-%20The%20Pattern%20Seekers/04%20-%20The%20Binary%20of%20Being/LYRICS.md) | David Cox & Joseph Berkson | Logistic Regression, Log-Odds, Sigmoid Decision | [YouTube](https://youtu.be/FjOP3rywxVQ) | [Flow Music](https://www.flowmusic.app/song/3ac28117-6460-4c80-9721-848c39e58824) |
| **05** | [**Fisher's Son-in-Law**](The%20Statistics%20Series/Vol%203%20-%20The%20Pattern%20Seekers/05%20-%20Fisher%27s%20Son-in-Law/LYRICS.md) | George E. P. Box | Response Surface Methodology, Box-Cox Transform | [YouTube](https://youtu.be/ZPIPP1_OR-A) | [Flow Music](https://www.flowmusic.app/song/ebfea5f4-5d81-4fdb-9e13-a9d9853eab73) |
| **06** | [**Your Score**](The%20Statistics%20Series/Vol%203%20-%20The%20Pattern%20Seekers/06%20-%20Your%20Score/LYRICS.md) | The Algorithmic Subject | Predictive Risk Modeling, ROC / AUC, Confusion Matrix | [YouTube](https://youtu.be/Hl-kl_dAbCY) | [Flow Music](https://www.flowmusic.app/song/aeb33f8c-e4ec-48a4-8fc0-0fec1c434e9c) |

</details>

<details>
<summary><strong>Volume 2 — "The Inference Engine"</strong> <em>(6 Tracks · Released Aug–Sep 2026)</em></summary>

*The intellectual battles that forged modern science — ego, rivalry, and the rigor of statistical proof.*
* 📺 **YouTube Playlist:** [Statistics | Vol 2 - The Inference Engine](https://www.youtube.com/playlist?list=PLYWuAKp82teY)
* 📰 **LinkedIn Newsletter:** [Algorhythm Chronicles Vol 2: The Inference Engine](https://www.linkedin.com/pulse/algorhythm-chronicles-volume-2-inference-engine-rishav-saigal-iswif/?trackingId=61fJ8hBbSu%2BLSvDPO7AILg%3D%3D)

| Track | Title | Historical Subject | Core Statistical Concept | Official Music Video | Streaming Audio |
|:---:|:---|:---|:---|:---:|:---:|
| **01** | [**The Brewery Theorem**](The%20Statistics%20Series/Vol%202%20-%20The%20Inference%20Engine/01%20-%20The%20Brewery%20Theorem/LYRICS.md) | William Sealy Gosset ("Student") | Student's t-Test, Small-Sample Statistics | [YouTube](https://youtu.be/vZiW2oYnDOk) | [Flow Music](https://www.flowmusic.app/song/3b3b9e64-5c08-4a66-b722-3c514ccd2380) |
| **02** | [**The Angriest Genius**](The%20Statistics%20Series/Vol%202%20-%20The%20Inference%20Engine/02%20-%20The%20Angriest%20Genius/LYRICS.md) | Ronald Aylmer Fisher | ANOVA, Maximum Likelihood, Experimental Design | [YouTube](https://youtu.be/JglqJnr4oKE) | [Flow Music](https://www.flowmusic.app/song/083ab0c9-25b8-4d85-87e1-79151dec8811) |
| **03** | [**The Exile's Interval**](The%20Statistics%20Series/Vol%202%20-%20The%20Inference%20Engine/03%20-%20The%20Exile%27s%20Interval/LYRICS.md) | Jerzy Neyman | Confidence Intervals, Frequentist Estimation | [YouTube](https://youtu.be/UT8ZXKj3Jqw) | [Flow Music](https://www.flowmusic.app/song/0d50e6e0-18f1-40c5-89ca-c23017c65857) |
| **04** | [**The Son's Theorem**](The%20Statistics%20Series/Vol%202%20-%20The%20Inference%20Engine/04%20-%20The%20Son%27s%20Theorem/LYRICS.md) | Egon Sharpe Pearson | Neyman-Pearson Lemma, Type I & Type II Errors | [YouTube](https://youtu.be/PlJarbEp294) | [Flow Music](https://www.flowmusic.app/song/cda1596e-f108-491d-91e8-981ea98fec55) |
| **05** | [**Point Zero Five**](The%20Statistics%20Series/Vol%202%20-%20The%20Inference%20Engine/05%20-%20Point%20Zero%20Five/LYRICS.md) | The Wrongfully Convicted | False Positives, p-Value Pitfalls, Legal Misuse | [YouTube](https://youtu.be/ZrOzTVzbp0A) | [Flow Music](https://www.flowmusic.app/song/cc91fc8a-a56f-4889-babd-6095ae8bb517) |
| **06** | [**The Drug That Saved Me**](The%20Statistics%20Series/Vol%202%20-%20The%20Inference%20Engine/06%20-%20The%20Drug%20That%20Saved%20Me/LYRICS.md) | Austin Bradford Hill | Randomized Controlled Trials, Bradford Hill Criteria | [YouTube](https://youtu.be/XIMWVetxrzE) | [Flow Music](https://www.flowmusic.app/song/f7f87e56-46d3-47f2-b0e3-ad1520bad043) |

</details>

<details>
<summary><strong>Volume 1 — "The Foundation" &amp; Standalone Debut</strong> <em>(7 Tracks · Released Jul–Aug 2026)</em></summary>

*How mathematicians turned games of chance, star-tracking errors, and biometric puzzles into the laws of probability.*
* 📺 **YouTube Playlist:** [Statistics | Vol 1 - The Foundation](https://www.youtube.com/playlist?list=PLAqWZ4W7rmLA)

| Track | Title | Historical Subject | Core Statistical Concept | Official Music Video | Streaming Audio |
|:---:|:---|:---|:---|:---:|:---:|
| **01** | [**Poor Man's Prince**](The%20Statistics%20Series/Vol%201%20-%20The%20Foundation/01%20-%20Poor%20Man%27s%20Prince/LYRICS.md) | Carl Friedrich Gauss | Normal Distribution, Method of Least Squares | [YouTube](https://www.youtube.com/watch?v=550IwuUkNas) | [Flow Music](https://www.flowmusic.app/song/8f04e0da-1d60-4caf-a367-60e75ad06a00) |
| **02** | [**The Weight of Everything**](The%20Statistics%20Series/Vol%201%20-%20The%20Foundation/02%20-%20The%20Weight%20of%20Everything/LYRICS.md) | Francis Galton | Correlation ($r$), Percentiles, Standard Deviation | [YouTube](https://youtu.be/TYNfjfAtjaQ) | [Flow Music](https://www.flowmusic.app/song/f6860012-69f2-43db-99c7-8a39bf027b6e) |
| **03** | [**Sleep Fifteen More Minutes**](The%20Statistics%20Series/Vol%201%20-%20The%20Foundation/03%20-%20Sleep%20Fifteen%20More%20Minutes/LYRICS.md) | Abraham de Moivre | Central Limit Theorem, Normal Approximation | [YouTube](https://youtu.be/KpNMnBaFikI) | [Flow Music](https://www.flowmusic.app/song/81675c03-83a6-4bae-bb19-bab8c67ecea2) |
| **04** | [**The Reverend's Secret**](The%20Statistics%20Series/Vol%201%20-%20The%20Foundation/04%20-%20The%20Reverend%27s%20Secret/LYRICS.md) | Thomas Bayes & Richard Price | Bayes' Theorem, Prior & Posterior Probability | [YouTube](https://youtu.be/AW1OhE7kd4Q) | [Flow Music](https://www.flowmusic.app/song/0a277b70-a6cb-40dc-80f2-7bc3ab69d1df) |
| **05** | [**The Night of Fire**](The%20Statistics%20Series/Vol%201%20-%20The%20Foundation/05%20-%20The%20Night%20of%20Fire/LYRICS.md) | Blaise Pascal | Expected Value, Pascal's Wager, Decision Theory | [YouTube](https://youtu.be/s4sIe4m-_sg) | [Flow Music](https://www.flowmusic.app/song/228e1181-1b94-44de-857e-aba5a79fef9e) |
| **06** | [**The Gambler's Proof**](The%20Statistics%20Series/Vol%201%20-%20The%20Foundation/06%20-%20The%20Gambler%27s%20Proof/LYRICS.md) | Gerolamo Cardano | Foundations of Probability, Sample Space, Combinatorics | [YouTube](https://youtu.be/LgIuHmvKJc8) | [Flow Music](https://www.flowmusic.app/song/010b449a-3aee-4074-9fda-93bb9d52b4ae) |
| **00** | **Machine Minds Ignite** *(Debut Single)* | Origin single — the spark of AI | [Cover PNG](Archive/Machine%20Minds%20Ignite/Machine%20Minds%20Ignite%20%28Unified%20V2%29%20-%20Cover.png) | [YouTube](https://youtu.be/LI4Oh8Bt0lE) | [Flow Music](https://www.flowmusic.app/song/70bc97e8-10d8-4723-b392-dca5f838c46b) |

</details>

---

## 📚 Research Citation & Deep-Dive

- **Engineering Story (Towards AI / Medium Boost-Certified Draft):** [Skill-First Gates: Preventing Multi-Agent Drift in Production GenAI (`docs/MEDIUM_ARTICLE.md`)](docs/MEDIUM_ARTICLE.md)
- **Scholarly Software Dossier:** [Research Software DOI Dossier (`docs/RESEARCH_DOI_APPLICATION.md`)](docs/RESEARCH_DOI_APPLICATION.md)
- **Machine-Readable Metadata:** [`CITATION.cff`](CITATION.cff) (use GitHub's **"Cite this repository"** widget) & [`.zenodo.json`](.zenodo.json) — Zenodo DOI: [`10.5281/zenodo.25677525`](https://doi.org/10.5281/zenodo.25677525)

```bibtex
@software{saigal_2026_ai_music_studio,
  author       = {Saigal, Rishav},
  title        = {{AI Music Studio (Algorhythm Chronicles): A Skill-Gated Agentic Architecture for Deterministic Multimodal Generative Media Production}},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v1.0.0-oss},
  doi          = {10.5281/zenodo.25677525},
  url          = {https://doi.org/10.5281/zenodo.25677525}
}
```

---

## 🛡️ Dual Licensing & Intellectual Property

This project uses a clean **Dual License** so engineers can freely build with the code while protecting the artist's original creative catalog:

- **Code, GPU/WebGL2 Engines, QA/YouTube Tools & Agent Skills (`_tools/`, `.agents/`):** Licensed under the permissive **[MIT License](LICENSE)**.
- **Creative IP & Brand Assets (Lyrics `LYRICS.md`, Articles `ARTICLE.md`, Audio/Video Masters, 4K Artwork, and `_brand/` Algorhythm Chronicles identity):** **All Rights Reserved** — see **[CONTENT_LICENSE.md](CONTENT_LICENSE.md)** for listening, citation, and commercial licensing terms.

---

## 🤝 Contributing, Support & Credits

Contributions to GPU sculptures, WebGL2 shaders, QA auditors, and agent skills are welcome — see **[CONTRIBUTING.md](CONTRIBUTING.md)**, **[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)**, and **[SECURITY.md](SECURITY.md)**, or join the conversation in **[GitHub Discussions](https://github.com/Rishav1996/ai-music-studio/discussions)**.

- **Sponsor Independent Work:** [github.com/sponsors/Rishav1996](https://github.com/sponsors/Rishav1996/)
- **Concept, Composition, Production & Engineering:** **Rishav Saigal** ([GitHub](https://github.com/Rishav1996) · [LinkedIn](https://www.linkedin.com/in/rishavsaigal/))
- **YouTube:** [@algorythmchronicles](https://www.youtube.com/@algorythmchronicles)
