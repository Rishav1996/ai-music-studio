# Research Software DOI Application & Zenodo Archival Dossier

> **Software Title:** *AI Music Studio (Algorhythm Chronicles): A Skill-Gated Agentic Architecture for Deterministic Multimodal Generative Media Production*  
> **Author:** Rishav Saigal ([GitHub](https://github.com/Rishav1996) · [LinkedIn](https://www.linkedin.com/in/rishavsaigal/))  
> **Target Archive:** Zenodo (DataCite DOI · OpenAIRE · Google Scholar indexed)  
> **Minted DOI:** [![DOI](https://zenodo.org/badge/github/1436371064.svg)](https://doi.org/10.5281/zenodo.25677525) (`10.5281/zenodo.25677525`)  
> **Target Release Tag:** `v1.0.0-oss`  
> **Code License:** MIT (`LICENSE`) · **Creative Corpus License:** All Rights Reserved (`CONTENT_LICENSE.md`)

---

## 1. Structured Research Abstract

**AI Music Studio** is an open-source, skill-gated multi-agent production framework and deterministic GPU/WebGL2 rendering suite designed to solve reliability, synchronization, and verification failures in end-to-end generative media pipelines. Rather than orchestrating multimodal creative tasks through monolithic conversational prompts, the system enforces a **Skill-First Execution Hard Gate** across modular, contract-bound agent skills covering biographical lyric scripting, verbatim Faster-Whisper/Librosa ground-truth audio alignment, frame-locked multi-level storyboarding, pure 1-bit monochrome 4K binary cover synthesis, deterministic 1,000,000-dot 3D WebGL2/ModernGL video rendering, adversarial AI Director visual review, and automated 8-pillar release verification. Validated in production across **24 live public statistics-education music videos** (The Statistics Series Volumes 1–4 plus debut single on `@algorythmchronicles`), the framework demonstrates repeatable, hallucination-free, and pixel-verified multimodal output on consumer workstation hardware.

---

## 2. Statement of Need

Practitioners and researchers building multi-stage generative AI pipelines—combining LLMs, audio generation, speech-to-text alignment, procedural graphics, and automated publishing—consistently encounter four compounding failure modes:

1. **Agentic Workflow Drift:** Autonomous coding and creative agents improvise undocumented shortcuts across sessions, breaking reproducibility.
2. **Acoustic & Phonetic Hallucinations:** Raw ASR models corrupt domain terminology (e.g., proper historical names and statistical terms) and insert phantom lyrics during instrumental breaks.
3. **Non-Deterministic Frame Stepping:** Real-time audio analyzers (`AnalyserNode`), unseeded PRNGs, and naive `time * energy` shader modulation introduce frame jitter and backward temporal jumps during headless video capture.
4. **Silent Visual & Packaging Defects:** Subtle typography clipping, highlight blowout, non-faststart MP4 containers, and mismatched audio bitrates degrade published artifacts unless caught systematically before release.

**AI Music Studio** addresses all four challenges with a lightweight, inspectable, MIT-licensed architecture that bridges agentic orchestration and deterministic computer graphics.

---

## 3. Core Technical Contributions

1. **Skill-First Execution Hard Gate (`.agents/rules/skill-first-gate.md` & `.agents/skills/`):**
   A declarative routing invariant prohibiting agents from executing repeatable engineering or creative phases without an approved, contract-bound `SKILL.md` (explicit Entry Gate, Procedure, Exit Gate, and Handoff). Production pitfalls discovered during execution are persisted directly into skill references, creating a self-hardening agentic operating system.
2. **Monotonic Audio-Phase Integration & 1-Million-Dot Procedural Rendering (`_tools/hyperframes/`, `_tools/videogen/`, `_tools/coverart/`):**
   Bakes 60 FPS 5-band FFT telemetry (`sub_bass`, `low_mid`, `vocal_mid`, `high_shimmer`, `flux`) together with strictly monotonic cumulative phase integrals ($\Phi(t) = \sum (v_0 + k \cdot E_k)\,\Delta t$) into deterministic JSON. Drives 1,000,000 procedural 3D points via deterministic 32-bit PCG hashing (`gl_VertexID` in WebGL2 / `@njit` ModernGL) with true 6-DOF `mat4` camera choreography and pure binary `{0, 255}` 4K cover synthesis.
3. **Adversarial Independent AI Video Director QA Loop:**
   Decouples generation from critique by routing 16+ full-resolution scene snapshots and contact sheets to an independent Video Director Reviewer subagent scoring 5 explicit cinema pillars (`>= 8.5/10` required on every pillar before committing to a full `1080p60` render).
4. **Automated 8-Pillar Multimodal Release Auditor (`_tools/qa/audit_volume.py`):**
   Executes deterministic end-to-end validation across audio integrity, verbatim lyric fidelity, storyboard schema, `ffprobe` master/web bitrate & `+faststart` checks, pixel-level monochrome/luminous coverage checks, 4K binary cover constraints (`<= 2 MB`), YouTube API `--dry-run` parity, and Git secret hygiene.

---

## 4. Empirical Production Validation

- **Published Audiovisual Corpus:** 24 live public videos (`4` public YouTube playlists, `24/24` live-verified YouTube + Flow Music links) in `The Statistics Series` (Vols 1–4) and `Archive/Machine Minds Ignite/`.
- **Automated Volume Audit (`_tools/qa/audit_volume.py` on Volume 4):** `116 / 116 PASSED` (`0 FAILED`, `0 WARN`).
- **HyperFrames 1M-Dot End-to-End Validation:** `0 errors, 0 warnings, 0 layout issues, 7/7 WCAG AA contrast, 0 craft warnings` on `hyperframes check --no-cache`; Independent Video Director Round 1 (`NEEDS REVISION`, `6.8/10` typography) iterated to Round 2 **`TOP CLASS (PASS)`** (`9.3–9.6 / 10` across all 5 pillars); `10,489` frames rendered cleanly at `1080p60` (`63.92 Mbps` master / `14.88 Mbps` Web `+faststart`).

---

## 5. Five-Step Zenodo DOI Minting Runbook

> **Important Zenodo Rule:** Zenodo only mints DOIs for **new GitHub Releases published AFTER the repository is Public and enabled in Zenodo**. Never pre-reserve a DOI in `.zenodo.json`.

1. **Flip Repository to Public:** In GitHub → `Settings → General → Danger Zone`, change `Rishav1996/ai-music-studio` visibility to **Public**.
2. **Connect GitHub to Zenodo:** Log in to [zenodo.org](https://zenodo.org/) using your GitHub account (and link your **ORCID iD** under Zenodo Account Settings if you have one).
3. **Enable Repository Webhook:** Visit [`https://zenodo.org/account/settings/github/`](https://zenodo.org/account/settings/github/), click **Sync now**, and toggle **`Rishav1996/ai-music-studio`** to **ON**.
4. **Publish the GitHub Release (`v1.0.0-oss`):** Go to GitHub → **Releases → Draft a new release**, choose existing tag **`v1.0.0-oss`**, title it `AI Music Studio v1.0.0-oss — Open-Source Public Release`, and click **Publish release**. Within 1–3 minutes, Zenodo snapshots the repository, ingests `CITATION.cff` + `.zenodo.json`, and mints **both**:
   - **Concept DOI** (`10.5281/zenodo.XXXXXXX`) — *umbrella DOI always resolving to the latest version (use this everywhere so citations aggregate!)*
   - **Version DOI** (`10.5281/zenodo.YYYYYYY`) — *immutable DOI pinned to `v1.0.0-oss`.*
5. **Embed Live Concept DOI Badge:** Copy the minted **Concept DOI** from Zenodo and add it to:
   - `README.md` top badge strip (`[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)`)
   - `CITATION.cff` (`doi: 10.5281/zenodo.XXXXXXX`) for all future releases.

---

## 6. BibTeX Template (Populate Concept DOI After Step 4)

```bibtex
@software{saigal_2026_ai_music_studio,
  author       = {Saigal, Rishav},
  title        = {{AI Music Studio (Algorhythm Chronicles): A Skill-Gated Agentic Architecture for Deterministic Multimodal Generative Media Production}},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v1.0.0-oss},
  doi          = {10.5281/zenodo.XXXXXXX},
  url          = {https://github.com/Rishav1996/ai-music-studio}
}
```

### Optional Next-Step Academic Venues (After Zenodo DOI Mints)
- **JOSS (Journal of Open Source Software):** Short `~1,000`-word `paper.md` referencing this Zenodo DOI and automated test suite.
- **arXiv (`cs.SE` / `cs.MA` / `cs.SD`):** Architecture & empirical case-study preprint citing the Zenodo Concept DOI.
