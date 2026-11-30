# AI Music Studio — Algorhythm Chronicles

<p align="center">
  <img src="_brand/banner.png" alt="Algorhythm Chronicles Banner" width="100%">
</p>

<p align="center">
  <strong>Where historical mathematics and data science meet original music, mathematical animation, and human storytelling.</strong>
</p>

<p align="center">
  <a href="https://www.youtube.com/@AlgorhythmChronicles"><img src="https://img.shields.io/badge/YouTube-%40AlgorhythmChronicles-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube Channel"></a>
  <a href="https://www.linkedin.com/newsletters/algorhythm-chronicles-7215951838848143360/"><img src="https://img.shields.io/badge/LinkedIn-Algorhythm%20Chronicles-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn Newsletter"></a>
  <a href="https://github.com/Rishav1996/ai-music-studio/releases/tag/vol4-the-bayesian-mind"><img src="https://img.shields.io/badge/Release-Vol%204%20Live-success?style=for-the-badge" alt="Latest Release"></a>
  <img src="https://img.shields.io/badge/Released%20Tracks-23%20%2F%20180-blue?style=for-the-badge" alt="Tracks Released">
  <a href="LICENSE.md"><img src="https://img.shields.io/badge/License-Multi--Tier%20Studio-blueviolet?style=for-the-badge" alt="License"></a>
</p>

---

## 📖 About The Studio

**AI Music Studio** is an end-to-end creative and technical multimedia production studio founded, composed, and engineered by **Rishav Saigal**. 

The studio powers the **Algorhythm Chronicles** brand—an educational and artistic ecosystem on **YouTube** and **LinkedIn Newsletter**. Each release uncovers the deeply human struggles, bitter rivalries, and philosophical breakthroughs behind the mathematical algorithms that shape artificial intelligence and modern science.

Every track is an original musical piece anchored in historical biography, accompanied by frame-accurate mathematical animations, avant-garde point-cloud visual art, and rigorous conceptual deep-dives.

---

## 🚀 The 9-Phase Sequential Production Pipeline

Every track and volume produced in the studio follows a strict, repeatable 9-phase engineering and creative pipeline codified in [`.agents/AGENTS.md`](.agents/AGENTS.md) and chained across 7 modular studio skills:

```mermaid
flowchart LR
    P0["0. Analytics<br><i>YouTube Brief</i>"] --> P1["1. Lyrics<br><i>Musical-First</i>"]
    P1 --> P2["2. Composition<br><i>Flow Music</i>"]
    P2 --> P3["3. Alignment<br><i>Whisper & Librosa</i>"]
    P3 --> P4["4. Storyboard<br><i>30 Sculptures</i>"]
    P4 --> P5["5. 4K Covers<br><i>1M-Dot Binary</i>"]
    P5 --> P6["6. 1080p60 Video<br><i>ModernGL + QA</i>"]
    P6 --> P7["7. SEO & Audit<br><i>8-Pillar Gate</i>"]
    P7 --> P8["8. YouTube Live<br><i>Volume Playlist</i>"]
    P8 --> P9["9. Editorial<br><i>LinkedIn & Git</i>"]
```

0. **Phase 0 — Analytics & Volume Brief *(Optional)*:** Ingests YouTube Studio metrics via `_tools/analytics/` to inform genre and pacing choices (`analytics-planner`).
1. **Phase 1 — Biographical Script Writing:** Translates historical lives and statistical intuition into danceable, musical-first lyrics using our **5-Genre Palette** (EDM, Pop, Rock, R&B/Soul, Country) and **Groove-to-Flow** storytelling (`lyrics-creator`).
2. **Phase 2 — AI Music Composition:** Master audio generated via **Google Flow Music**.
3. **Phase 3 — Audio Transcription & Ground-Truth Alignment:** Millisecond word-level transcription with **Faster-Whisper** and acoustic profiling with **Librosa** (BPM, 4/4 beat grid, RMS energy), locked 100% verbatim to `LYRICS.md` in `audio_timeline.json` (`point-cloud-video-director`).
4. **Phase 4 — 30-Sculpture Storyboard Planning:** Beat-quantized storyboard (`point_cloud_story_analysis.json`) mapping every lyric slot continuously across 30 distinct 3D point-cloud sculptures with `0` non-chorus repeats (`point-cloud-video-director`).
5. **Phase 5 — 4K Binary Cover Art & Posters:** GPU rendering of 1,000,000 discrete `#000000` dots on a `#FFFFFF` canvas (strictly `{0, 255}` binary, zero grayscale) in `3840×2160` (`<= 2 MB` YouTube thumbnail), `3000×3000` square, and `2400×3400` vertical poster formats (`point-cloud-cover-artist`).
6. **Phase 6 — 1M-Dot Video Render, Web Copy & 16-Frame QA:** Hardware-accelerated **ModernGL + Numba + FFmpeg NVENC** `1080p60` master (`>= 35 Mbps`), `[Web 320kbps].mp4` (`+faststart`) distribution copy, and mandatory 16-frame pixel & visual inspection (`point-cloud-video-director`).
7. **Phase 7 — YouTube Metadata & 8-Pillar Pre-Upload Audit:** High-CTR `YOUTUBE_METADATA.md` (`youtube-optimizer`) verified by [`_tools/qa/audit_volume.py`](_tools/qa/audit_volume.py) across all 8 pillars including `upload_youtube.py --dry-run` (`youtube-uploader`).
8. **Phase 8 — YouTube Upload & Separate Volume Playlist:** Resumable OAuth upload via YouTube Data API v3 (`_tools/youtube/upload_youtube.py`) with 4K thumbnails into each Volume's dedicated playlist (`youtube-uploader`).
9. **Phase 9 — Volume Banner, LinkedIn Editorial & Git Closeout:** Unified pure B&W Volume banner (`point-cloud-cover-artist`), *Algorhythm Chronicles* LinkedIn Newsletter (`ARTICLE.md`) + Launch Post (`LINKEDIN_POST.md`) (`article-writer`), and `STATUS.md` / `CHANGELOG.md` release commit.

---

## 🎵 Released Discography & Master Hubs

As of **November 2026**, **23 tracks across 4 volumes** are fully produced, QA-certified, and officially released:

### Volume 4: "The Bayesian Mind" *(Released: November 30, 2026)*
*How a secret desk-drawer theorem taught humanity—and artificial intelligence—to update its beliefs in the face of uncertainty.*
* 📺 **Master YouTube Playlist:** [Watch Volume 4 on YouTube](https://www.youtube.com/playlist?list=PLBDjY_pE6Dxw)
* 📰 **Master LinkedIn Article:** [Read "The Bayesian Mind" on LinkedIn](https://www.linkedin.com/pulse/algorhythm-chronicles-volume-4-bayesian-mind-rishav-saigal-emm5f/)

| Track | Title | Historical Subject | Core Statistical Concept | Official Music Video | Streaming Audio |
|:---:|:---|:---|:---|:---:|:---:|
| **01** | **What the Minister Didn't Publish** | Thomas Bayes | Bayes' Theorem, Prior & Posterior Updating | [Watch on YouTube](https://youtu.be/lWm3rBysDyc) | [Flow Music](https://www.flowmusic.app/song/2e19b65a-09ba-491c-b951-baeccd5b5092) |
| **02** | **The Friend Who Told the World** | Richard Price | Posthumous Publication, Inverse Probability | [Watch on YouTube](https://youtu.be/U4SNg1Trvuc) | [Flow Music](https://www.flowmusic.app/song/94bc8494-4b0f-48b1-9d6f-c0dc95cf8e11) |
| **03** | **Napoleon's Mathematician** | Pierre-Simon Laplace | Rule of Succession, Celestial Mechanics & Probability | [Watch on YouTube](https://youtu.be/5KQRa7K_ebs) | [Flow Music](https://www.flowmusic.app/song/07d58122-55cb-417f-bdbe-5cefcf4fe6f2) |
| **04** | **Solitaire** | Stanislaw Ulam & John von Neumann | Monte Carlo Simulation, Random Sampling | [Watch on YouTube](https://youtu.be/GE-tXyxMH0k) | [Flow Music](https://www.flowmusic.app/song/524b2b49-f42d-4b4b-9e6d-7c8153d60e21) |
| **05** | **Ninety-Eight Years of Being Right** | Dennis Lindley | Cromwell's Rule, Subjective Bayesian Inference | [Watch on YouTube](https://youtu.be/MkZYFHOcVLc) | [Flow Music](https://www.flowmusic.app/song/30eefabd-1bfb-419e-a02e-f41e4e0d32fa) |

---

### Volume 3: "The Pattern Seekers" *(Released: October 31, 2026)*
*The human drive to find order in overwhelming chaos, disease, and society.*
* 📺 **Master YouTube Playlist:** [Watch Volume 3 on YouTube](https://www.youtube.com/playlist?list=PLRUVgOZPsbf8)
* 📰 **Master LinkedIn Article:** [Read "The Pattern Seekers" on LinkedIn](https://www.linkedin.com/pulse/algorhythm-chronicles-volume-3-pattern-seekers-rishav-saigal-vbmof)

| Track | Title | Historical Subject | Core Statistical Concept | Official Music Video | Streaming Audio |
|:---:|:---|:---|:---|:---:|:---:|
| **01** | **Regression to Mediocrity** | Francis Galton | Regression to the Mean, Hereditary Correlation | [Watch on YouTube](https://youtu.be/0_1EuFoy4CA) | [Flow Music](https://www.flowmusic.app/song/815f0248-be55-48e8-916d-6a8fa6719966) |
| **02** | **The Average Body** | Adolphe Quetelet | Normal Distribution in Society, *l'homme moyen*, BMI | [Watch on YouTube](https://youtu.be/h-4t1i0h-XI) | [Flow Music](https://www.flowmusic.app/song/a7da17cf-a333-4088-8521-c7d2ea2aa5ac) |
| **03** | **The Lamp and the Graph** | Florence Nightingale | Polar Area Coxcomb Diagram, Crimean Mortality | [Watch on YouTube](https://youtu.be/fi1LBVM8YFk) | [Flow Music](https://www.flowmusic.app/song/2b1f7a56-a317-4283-9572-cf4f531a2751) |
| **04** | **The Binary of Being** | David Cox & Joseph Berkson | Logistic Regression, Log-Odds, Sigmoid Decision | [Watch on YouTube](https://youtu.be/FjOP3rywxVQ) | [Flow Music](https://www.flowmusic.app/song/3ac28117-6460-4c80-9721-848c39e58824) |
| **05** | **Fisher's Son-in-Law** | George E. P. Box | Response Surface Methodology, Box-Cox Transform | [Watch on YouTube](https://youtu.be/ZPIPP1_OR-A) | [Flow Music](https://www.flowmusic.app/song/ebfea5f4-5d81-4fdb-9e13-a9d9853eab73) |
| **06** | **Your Score** | The Algorithmic Subject | Predictive Risk Modeling, ROC / AUC, Confusion Matrix | [Watch on YouTube](https://youtu.be/Hl-kl_dAbCY) | [Flow Music](https://www.flowmusic.app/song/aeb33f8c-e4ec-48a4-8fc0-0fec1c434e9c) |

---

### Volume 2: "The Inference Engine" *(Released: September–October 2026)*
*The brutal intellectual battles that forged modern science — ego, betrayal, and the politics of truth.*
* 📰 **Master LinkedIn Article:** [Read "The Inference Engine" on LinkedIn](https://www.linkedin.com/pulse/algorhythm-chronicles-volume-2-inference-engine-rishav-saigal-iswif/?trackingId=61fJ8hBbSu%2BLSvDPO7AILg%3D%3D)

| Track | Title | Historical Subject | Core Statistical Concept | Official Music Video |
|:---:|:---|:---|:---|:---:|
| **01** | **The Brewery Theorem** | William Sealy Gosset ("Student") | Student's t-Test, Small-Sample Statistics | [Watch on YouTube](https://youtu.be/vZiW2oYnDOk) |
| **02** | **The Angriest Genius** | Ronald Aylmer Fisher | ANOVA, Maximum Likelihood, Experimental Design | [Watch on YouTube](https://youtu.be/JglqJnr4oKE) |
| **03** | **The Exile's Interval** | Jerzy Neyman | Confidence Intervals, Frequentist Estimation | [Watch on YouTube](https://youtu.be/UT8ZXKj3Jqw) |
| **04** | **The Son's Theorem** | Egon Sharpe Pearson | Neyman-Pearson Lemma, Type I & Type II Errors | [Watch on YouTube](https://youtu.be/PlJarbEp294) |
| **05** | **Point Zero Five** | The Wrongfully Convicted | False Positives, p-Value Pitfalls, Legal Misuse | [Watch on YouTube](https://youtu.be/ZrOzTVzbp0A) |
| **06** | **The Drug That Saved Me** | Austin Bradford Hill | Randomized Controlled Trials, Bradford Hill Criteria | [Watch on YouTube](https://youtu.be/XIMWVetxrzE) |

---

### Volume 1: "The Foundation" *(Released: July–August 2026)*
*How mathematicians turned games of chance, star-tracking errors, and plague tallies into the laws of probability.*

| Track | Title | Historical Subject | Core Statistical Concept | Official Music Video |
|:---:|:---|:---|:---|:---:|
| **01** | **Poor Man's Prince** | Carl Friedrich Gauss | Normal Distribution, Method of Least Squares | [Watch on YouTube](https://www.youtube.com/watch?v=550IwuUkNas) |
| **02** | **The Weight of Everything** | Abraham de Moivre | Central Limit Theorem, Bell Curve Discovery | [Watch on YouTube](https://youtu.be/TYNfjfAtjaQ) |
| **03** | **Sleep Fifteen More Minutes** | Siméon Denis Poisson | Poisson Distribution, Law of Small Numbers | [Watch on YouTube](https://youtu.be/KpNMnBaFikI) |
| **04** | **The Reverend's Secret** | Thomas Bayes & Richard Price | Bayes' Theorem, Prior & Posterior Probability | [Watch on YouTube](https://youtu.be/AW1OhE7kd4Q) |
| **05** | **The Night of Fire** | Blaise Pascal | Expected Value, Pascal's Wager, Decision Theory | [Watch on YouTube](https://youtu.be/s4sIe4m-_sg) |
| **06** | **The Gambler's Proof** | Jacob Bernoulli | Weak Law of Large Numbers, Golden Theorem | [Watch on YouTube](https://youtu.be/LgIuHmvKJc8) |

---

## 📚 Master Catalog Roadmap (12 Series, 180 Tracks)

The master catalog encompasses 12 dedicated historical series spanning 180 planned tracks:

| Series | Scope & Theme | Volumes | Tracks | Status |
|:---|:---|:---:|:---:|:---:|
| **1. The Statistics Series** | Probability, inference, patterns, Bayesian thought, time & dimensions | 6 | 33 | **23 Released**, 10 Planned |
| **2. The Causal Inference Series** | Confounding, counterfactuals, DAGs, instrumental variables, do-calculus | 4 | 10 | Planned |
| **3. The Computer Vision Series** | Biological vision, feature detection, CNNs, ViT, semantic segmentation | 4 | 10 | Planned |
| **4. The Deep Learning Series** | Perceptrons, backprop, vanishing gradients, autoencoders, scaling | 6 | 15 | Planned |
| **5. The Generative AI Series** | VAEs, GANs, Diffusion, Flow Matching, Autoregressive transformers | 6 | 15 | Planned |
| **6. The Machine Learning Series** | Decision trees, SVMs, boosting, kernel methods, dimensionality reduction | 6 | 18 | Planned |
| **7. The NLP Series** | N-grams, word embeddings, sequence-to-sequence, attention, RLHF | 5 | 16 | Planned |
| **8. The Network Science Series** | Small-world graphs, scale-free topologies, centrality, percolation | 4 | 12 | Planned |
| **9. The Optimisation Series** | Gradient descent, convexity, Lagrange multipliers, stochastic methods | 4 | 12 | Planned |
| **10. The Reinforcement Learning Series** | Bellman equations, Q-learning, policy gradients, actor-critic, MCTS | 5 | 15 | Planned |
| **11. The Survival Analysis Series** | Hazard rates, Kaplan-Meier curves, Cox proportional hazards | 3 | 9 | Planned |
| **12. The Time Series Forecasting Series** | Autoregression, ARIMA, state-space models, volatility modeling | 4 | 16 | Planned |

---

## 🛠️ Repository Architecture & Engineering Tools

```
AI Music Studio/
├── The Statistics Series/           # Lyric scripts, audio, covers, and launch packages
│   ├── Vol 1 - The Foundation/
│   ├── Vol 2 - The Inference Engine/
│   ├── Vol 3 - The Pattern Seekers/
│   ├── Vol 4 - The Bayesian Mind/
│   └── SERIES_PLAN.md               # Master production catalog for the series
├── _brand/                          # Channel visual assets (logos, banners, watermarks)
├── _tools/                          # Production engineering tools
│   ├── coverart/                    # 1-Million Dot Pure B&W Cover & Poster Engine
│   ├── videogen/                    # ModernGL GPU Video Renderer, 30-Shape Atlas & Alignment
│   ├── qa/                          # 8-Pillar Pre-Upload Volume Sanity Auditor (audit_volume.py)
│   ├── youtube/                     # YouTube Data API v3 Channel Auditor & Resumable Uploader
│   ├── analytics/                   # YouTube Studio metrics ingest & planning toolkit
│   └── transcribe_and_profile.py    # Faster-Whisper + Librosa acoustic pipeline
├── .agents/                         # Authoritative agent rules, skills, and guidelines
│   ├── AGENTS.md                    # 9-Phase Sequential Pipeline & operating manual
│   └── skills/                      # 7 chained production skills (Phase 0 -> Phase 9)
├── STATUS.md                        # Global release tracking dashboard
└── CHANGELOG.md                     # Keep-a-Changelog release history
```

### Git Branching Strategy & Promotion Pipeline
The repository follows a strict 3-tier promotion hierarchy:
* **`research`**: Experimental R&D, model benchmarks, shader exploration, and prototype tooling.
* **`release`**: Dedicated exclusively to active track and volume production.
* **`main`**: The certified production trunk. Promoted sequentially via:
  1. `research` ➔ `release`: Merged when new techniques are fully tested and certified.
  2. `release` ➔ `main`: Merged when an entire volume completes all 9 phases.

---

## 🛡️ Intellectual Property & Multi-Tier Licensing

This repository operates under a structured **Multi-Tier Studio Licensing Agreement** codified in [`LICENSE.md`](LICENSE.md):

| Tier | Category & Assets | License Model |
|:---:|:---|:---|
| **Tier 1: Creative IP & Brand** | Lossless audio (`.wav`, `.mp3`), lyric manuscripts (`LYRICS.md`), official videos (`.mp4`), 1M-Dot 4K artwork & posters, master 180-track catalog (`SERIES_PLAN.md`), and brand assets (`_brand/`). | **Strictly All Rights Reserved** (Proprietary). No commercial re-selling, streaming re-uploads (Spotify, Apple Music, YouTube), or unauthorized broadcasting. |
| **Tier 2: Research & GPU Engines** | 1-Million Dot Pure B&W ModernGL/Numba GPU video engine, 30-sculpture 3D atlases, 32-bit `prand3` hashing, laser-cut typographic shielding, and `_research/` benchmark shootouts. | **Source-Available Non-Commercial Research License**. Free for academic study, personal education, and inspection with attribution. Commercial production requires an express license or profit-sharing agreement. |
| **Tier 3: Custom Agent Skills** | Bespoke studio agent skills (`analytics-planner`, `lyrics-creator`, `point-cloud-video-director`, `point-cloud-cover-artist`, `youtube-optimizer`, `youtube-uploader`, `article-writer`). | **Studio Tradecraft**. Educational review permitted with attribution to Rishav Saigal / Algorhythm Chronicles. |
| **Tier 4: General Tools** | Baseline CLI utilities and analytics helpers in `_tools/analytics/`. | **MIT License** (Permissive Open Source). |

---

## ☕ Commercial Licensing, Profit-Sharing & Support (Future Scope)

* **Commercial Production & Engine Licensing:** If you or your organization wish to utilize the **1-Million Dot GPU video engine**, commission custom animated music video productions, or license the pedagogical discography for corporate training or commercial broadcasting, an agreed profit-sharing arrangement or commercial license must be established. Contact **Rishav Saigal** directly for commercial inquiries.
* **Community Support & Sponsorship:** Channels for community contributions via **Buy Me a Coffee** and **GitHub Sponsors** are pre-architected in the licensing framework and will be activated to support independent mathematical animation research, educational songwriting, and GPU compute costs.

---

## 👤 Credits & Brand Identity

* **Concept, Composition, Production & Engineering:** **Rishav Saigal**
* **Brand:** Algorhythm Chronicles
* **YouTube:** [@AlgorhythmChronicles](https://www.youtube.com/@AlgorhythmChronicles)
* **LinkedIn Newsletter:** [Algorhythm Chronicles](https://www.linkedin.com/newsletters/algorhythm-chronicles-7215951838848143360/)
* **Copyright:** © 2026 Rishav Saigal. All rights reserved.

