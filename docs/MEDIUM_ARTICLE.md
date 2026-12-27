<!-- ==========================================================================
TOWARDS AI / MEDIUM PUBLISHING PACK (DO NOT PASTE THIS COMMENT BLOCK INTO MEDIUM)
===============================================================================
Submission Target : Towards AI (https://pub.towardsai.net/submit-your-medium-story-to-towards-ai-a4fa7e8b141d)
Draft Status      : Submit ONLY as a fresh, UNPUBLISHED Medium draft (never repost from a blog)
Estimated Read    : ~7 min (~1,450 prose words + 4 executable code blocks)

Selected Lead Title (67 chars — grounded engineering title, no ALL-CAPS, no period):
  Skill-First Gates: Preventing Multi-Agent Drift in Production GenAI

Selected Subtitle (109 chars — engineering-focused, zero promotional buzzwords):
  Executable Python, GLSL, and adversarial QA patterns for locking down multi-stage LLM and rendering pipelines

Alternate Technical Titles:
  1. Eliminating Multi-Agent Workflow Drift With Skill Contracts and Adversarial QA
  2. Building Deterministic GenAI Media Pipelines: Skill Gates, ASR Alignment, and 60 FPS Phase Integrals
  3. Why Multi-Agent Pipelines Drift at Stage Boundaries (And How Contract-Gated Skills Fix Them)

SEO Title (59 chars):
  Skill-First Gates: Preventing Multi-Agent Drift in GenAI

SEO Meta Description (153 chars):
  Practical Python, GLSL, and adversarial QA patterns for eliminating multi-agent workflow drift, ASR hallucinations, and non-deterministic rendering bugs.

Exact 5 Medium Topics / Tags:
  1. AI Agents
  2. Generative AI
  3. Artificial Intelligence
  4. Software Engineering
  5. Machine Learning

All 3 Engineering Visuals in `docs/images/` (Zero Raw Mermaid, Zero AI-Abstract Hero):
  1. `docs/images/02_architecture_9phase_pipeline.png` (HERO — Engineering Architecture Diagram)
     Caption  : Image by author (programmatic architecture diagram): The 9-phase skill-gated pipeline and Skill-First Hard Gate across 11 modular agent skills.
     Alt Text : Dark editorial flowchart mapping Phases 0 through 9 to 11 modular .agents/skills/ contracts under a Skill-First Hard Gate.
  2. `docs/images/05_monotonic_phase_and_asr_diff.png` (TECHNICAL PLOT & DIFF)
     Caption  : Image by author (programmatic Python signal plot and diff): Left, naive t * energy backward phase jump vs. monotonic np.cumsum() integral; right, real Faster-Whisper vs. verbatim alignment diff.
     Alt Text : Two-panel engineering chart showing a backward phase discontinuity from naive time-energy multiplication compared against a strictly monotonic cumulative integral, paired with raw Whisper vs. ground-truth alignment diffs.
  3. `docs/images/04_director_qa_gate.png` (EMPIRICAL QA GOVERNANCE DIAGRAM)
     Caption  : Image by author (programmatic QA workflow diagram): Real Round 1 rejection (6.8/10) and Round 2 pass (9.5/10) from the adversarial AI Director alongside the 116-check 8-pillar auditor.
     Alt Text : Three-stage quality governance diagram showing deterministic WebGL2 build checks, Independent AI Director Round 1 rejection to Round 2 Top Class certification, and an 8-pillar 116-check automated auditor.

CRITICAL Medium & Towards AI Pre-Flight Policy Checks (DO NOT SKIP):
  - Medium Author Profile: Verify your Medium profile has your real full name, a clear profile photo, and a completed bio (blank or anonymous profiles are automatically declined).
  - Proofreading: Run the pasted draft through Grammarly (Towards AI explicitly requires grammar and readability checks).
  - Native Medium Formatting: Format Title with Large T, Subtitle with Small T immediately below Title (do NOT leave Subtitle as an H2 section heading), and paste all 4 code snippets inside Medium native code blocks (Ctrl+Alt+6 / Cmd+Option+6).
  - AI Content & Paywall Rule: Unedited AI-generated prose is barred from the Medium Partner Program paywall and routinely declined by Towards AI. Edit and personalize the voice in your own words; if any AI-drafted passages remain directly in the story, add a 1-sentence disclosure within the first two paragraphs and keep Partner Program metering OFF.

6-Step Towards AI Submission Checklist:
  [ ] Confirm Medium profile has real full name, profile picture, and bio.
  [ ] Follow Towards AI on Medium (and complete contribute.towardsai.net form if not yet an approved writer).
  [ ] Paste the article body below into a fresh, UNPUBLISHED Medium draft and run a Grammarly pass.
  [ ] Drag-and-drop the 3 PNGs from `docs/images/` (02, 05, 04), adding each exact caption and Alt Text.
  [ ] Convert all 4 fenced snippets into native Medium code blocks and verify Title/Subtitle styling.
  [ ] Set the 5 tags + SEO Title/Description, verify AI-policy/paywall setting, then submit to Towards AI.
=========================================================================== -->

# Skill-First Gates: Preventing Multi-Agent Drift in Production GenAI

## Executable Python, GLSL, and adversarial QA patterns for locking down multi-stage LLM and rendering pipelines

![Dark editorial flowchart mapping Phases 0 through 9 to 11 modular .agents/skills/ contracts under a Skill-First Hard Gate](images/02_architecture_9phase_pipeline.png)
*Image by author (programmatic architecture diagram): The 9-phase skill-gated pipeline and Skill-First Hard Gate across 11 modular agent skills.*

Multi-agent generative pipelines rarely fail inside a single model call. They fail quietly at the boundaries between stages.

Over the past six months, I built an open-source multimodal production pipeline called **AI Music Studio** to turn historical statistics stories into synchronized music videos across four major iterations: static covers, programmatic Manim animations [1], 1-million-dot ModernGL GPU shaders [4], and a deterministic WebGL2 engine built on HeyGen HyperFrames [5]. Each stage worked in isolation. Chaining them together with coding and creative agents broke almost immediately.

Faster-Whisper [2] transcribed *Gauss* as *"Goss"* (Vol 3 Track 02) and turned *ANOVA* into *"isn't no of his"* (Vol 3 Track 05), while hallucinating phantom tokens like *"Music"* during silent instrumental intros. Headless WebGL captures jumped backward whenever bass energy subsided. Worse, whenever I kicked off a new batch of tracks, the agent quietly invented undocumented shortcuts instead of repeating the exact verification steps that had worked the week before.

This post breaks down the four concrete engineering patterns that fixed those failure modes across 24 shipped tracks, complete with the exact Python, GLSL, and contract schemas you can lift into your own multi-agent pipelines.

---

## 1. Replace Ad-Hoc Prompts With a Skill-First Hard Gate

Long system prompts degrade across multi-turn agent sessions. An agent writes valid lyric scripts, skips acoustic validation, feeds drifted timestamps into a storyboard manifest, and renders a broken video without raising an error.

To eliminate freelancing, the repository splits production into 9 sequential phases backed by 11 modular agent skills inside `.agents/skills/` (8 core production-phase gates plus 3 editorial, QA, and archival skills). A single 44-line workspace rule (`skill-first-gate.md`) governs every session:

> **If a requested workflow has no matching `SKILL.md` in `.agents/skills/`, the agent must stop immediately, flag the missing capability, and author the skill contract before producing any output.**

Each `SKILL.md` acts as a four-part operational contract that makes stage transitions testable:

```markdown
---
name: audio-aligner
description: Faster-Whisper + Librosa profiling locked 100% verbatim to LYRICS.md.
---
## Entry Gate
- Master audio (.wav/.mp3) + approved LYRICS.md

## Procedure
1. Run _tools/transcribe_and_profile.py (vad_filter=False for sung vocals)
2. Replace phonetic drift and drop hallucinations using LYRICS.md ground truth
3. Normalize audio_path to a repo-relative POSIX path

## Exit Gate & Handoff
- 0 phonetic hallucinations, strictly monotonic start < end timestamps
- Boolean is_chorus / is_hero flags verified; hand off to lyrics-to-hyperframes-video
```

Every time a production bug surfaced, I codified the root cause permanently into the owning skill's `references/` playbook rather than fixing it in a throwaway chat turn. WebGL2 motion-blur ghosting, an internal muxer silently downsampling audio to `193 kbps` when our spec required `320 kbps`, Windows ESM URL path failures on spaces, and even a Zenodo `resource_type` schema rejection all became permanent guardrails. The workspace accumulates institutional memory across sessions so runs never start cold.

---

## 2. Lock ASR Output to Ground Truth and Bake Monotonic Phase Integrals

Two deterministic data bugs caused the majority of early visual failures: raw speech-to-text drift and non-monotonic audio-reactive math during headless Chromium frame-stepping.

On sung vocals with heavy instrumentation, running Faster-Whisper with default voice-activity filtering drops soft bridges, while disabling VAD lets Whisper invent tokens during loud instrumental passages. Passing the raw transcript downstream guarantees garbled on-screen text. Our Phase 3 alignment pass runs Faster-Whisper (`int8`, `word_timestamps=True`, `vad_filter=False`) alongside Librosa [3] STFT vocal-band ratios (`300–3,400 Hz`), then reconciles every segment verbatim against the canonical `LYRICS.md` script while stripping phantom tokens from instrumental pockets. Whenever a multi-word phonetic hallucination is replaced with canonical lyrics, `build_proportional_words` in `_tools/videogen/align_ground_truth_lyrics.py` redistributes per-word timestamps proportionally by character length across the segment span so kinetic typography stays beat-locked.

The subtler bug appeared when driving 60 FPS WebGL2 shaders from audio telemetry. Headless frame-stepping cannot rely on a real-time Web Audio `AnalyserNode`, so we pre-bake 5-band FFT envelopes into JSON before rendering. A common mistake in audio-reactive shaders is multiplying elapsed time by instantaneous beat energy:

`phase = t * (0.35 + 2.2 * rms + 1.8 * sub_bass)`

That formula looks fine on a static frame, but the instant a chorus drop ends and `sub_bass` falls from `0.95` to `0.10`, the product `t * energy` drops sharply. Your derivative `dPhase/dt` turns negative, snapping particles backward and causing violent frame jitter.

The mathematical fix is simple: integrate the instantaneous angular velocity forward with a cumulative sum (`np.cumsum`) at fixed timestep `dt = 1 / fps`. Below is the core smoothing, normalization, and integration logic from `_tools/hyperframes/extract_audio_features.py` wrapped as a runnable helper:

```python
import numpy as np

def smooth_ar(x: np.ndarray, attack: float = 0.75, release: float = 0.18) -> np.ndarray:
    out = np.zeros_like(x, dtype=np.float64)
    cur = 0.0
    for i, val in enumerate(x):
        coeff = attack if val > cur else release
        cur = cur + coeff * (val - cur)
        out[i] = cur
    return out

def norm_p95(x: np.ndarray) -> np.ndarray:
    p95 = float(np.percentile(x, 95))
    if p95 <= 1e-8:
        return np.zeros_like(x, dtype=np.float64)
    return np.clip(x / p95, 0.0, 1.0)

def integrate_phase(
    rms: np.ndarray, sub_bass: np.ndarray, high_shimmer: np.ndarray, fps: int = 60
) -> tuple[np.ndarray, np.ndarray]:
    dt = 1.0 / fps
    phase_world = np.cumsum((0.35 + 2.2 * rms + 1.8 * sub_bass) * dt)
    phase_fast = np.cumsum((0.25 + 3.8 * sub_bass + 1.4 * high_shimmer) * dt)
    return phase_world, phase_fast
```

Because `0.35 + 2.2 * rms + 1.8 * sub_bass` is strictly positive for all non-negative envelopes, `phase_world` accelerates smoothly into beat drops and coasts gently through breakdowns without ever stepping backward.

![Two-panel engineering chart showing a backward phase discontinuity from naive time-energy multiplication compared against a strictly monotonic cumulative integral, paired with raw Whisper vs. ground-truth alignment diffs](images/05_monotonic_phase_and_asr_diff.png)
*Image by author (programmatic Python signal plot and diff): Left, naive t * energy backward phase jump vs. monotonic np.cumsum() integral; right, real Faster-Whisper vs. verbatim alignment diff.*

To keep all 1,000,000 GPU particles bit-for-bit identical across headless Chromium workers, the WebGL2 vertex shader eliminates vertex buffer uploads and bans `Math.random()` or `Date.now()`. Every particle derives its coordinates deterministically from `gl_VertexID` through a 32-bit PCG hash inside `_tools/hyperframes/engine/bw_million_dot_engine.js`:

```glsl
uint pcg(uint v) {
  uint state = v * 747796405u + 2891336453u;
  uint word = ((state >> ((state >> 28u) + 4u)) ^ state) * 277803737u;
  return (word >> 22u) ^ word;
}

vec4 rand4(uint id) {
  uint h1 = pcg(id * 4u + 1u);
  uint h2 = pcg(id * 4u + 2u);
  uint h3 = pcg(id * 4u + 3u);
  uint h4 = pcg(id * 4u + 4u);
  return vec4(h1, h2, h3, h4) / 4294967295.0;
}
```

Combined with `preserveDrawingBuffer: true` and an explicit `gl.finish()` barrier before frame capture, seeking to frame `6,420` on two different machines produces identical pixel buffers every time.

---

## 3. Separate Generation From Critique: Adversarial QA + 8-Pillar Auditing

Deterministic code eliminates random jitter, yet it still lets layout collisions, cropped mattes, low-bitrate muxes, and broken MP4 atoms slip into production. Asking the same generating agent *"Does this look good?"* almost always produces a rubber-stamped approval.

We split verification into two independent gates that run before any GPU render or upload commits:

![Three-stage quality governance diagram showing deterministic WebGL2 build checks, Independent AI Director Round 1 rejection to Round 2 Top Class certification, and an 8-pillar 116-check automated auditor](images/04_director_qa_gate.png)
*Image by author (programmatic QA workflow diagram): Real Round 1 rejection (6.8/10) and Round 2 pass (9.5/10) from the adversarial AI Director alongside the 116-check 8-pillar auditor.*

First, an **Independent AI Video Director** subagent inspects 16+ full-resolution (`1920x1080`) snapshot stills blind, without seeing the drafting history, and scores five cinema pillars on a `0–10` scale (`>= 8.5/10` required on every pillar). During end-to-end validation of our dark-mode HyperFrames WebGL2 engine on the Thomas Bayes track, the Director rejected Round 1 (`6.8/10` on Typography) after catching a drop-climax glyph collision and top-matte cropping on a 3D neural globe. Tightening the hero stack and pulling the camera back 18% lifted Round 2 to `9.3–9.6/10` across all five pillars before we committed GPU time to render all `10,489` frames at `1080p60`.

Second, an automated **8-Pillar Sanity Auditor** (`_tools/qa/audit_volume.py`) executes 116 deterministic checks across an entire volume: verbatim transcript verification, continuous storyboard coverage, `ffprobe` bitrate verification (`>= 35 Mbps` master H.264, `320 kbps` AAC `48 kHz`), MP4 `+faststart` atom ordering, pixel-level monochrome integrity (`max_chroma_diff <= 10` across volume archives, and strict `== 0` in `_tools/hyperframes/verify_qa_stills.py`), 4K binary `{0, 255}` thumbnail size caps (`<= 2 MB`), upload `--dry-run` parity, and Git secret/path hygiene.

Here are the binary container check and pixel-coverage invariant distilled from `_tools/qa/audit_volume.py` and `_tools/hyperframes/verify_qa_stills.py`:

```python
from pathlib import Path
import numpy as np
from PIL import Image

def check_moov_front(mp4_path: Path) -> bool:
    """Verify MP4 'moov' atom precedes 'mdat' for instant web streaming (+faststart)."""
    with open(mp4_path, "rb") as f:
        head = f.read(1024 * 1024)
    moov_pos = head.find(b"moov")
    mdat_pos = head.find(b"mdat")
    return moov_pos != -1 and (mdat_pos == -1 or moov_pos < mdat_pos)

def check_monochrome_frame(png_path: Path) -> tuple[int, float]:
    """Return (max_chroma_diff, luminous_pct) to catch color leaks or blank renders."""
    arr = np.asarray(Image.open(png_path).convert("RGB"), dtype=np.int16)
    max_chroma = int(max(
        np.abs(arr[:, :, 0] - arr[:, :, 1]).max(),
        np.abs(arr[:, :, 1] - arr[:, :, 2]).max(),
    ))
    luminous_pct = float(np.mean(arr[:, :, 0] > 12) * 100.0)
    return max_chroma, luminous_pct
```

That tiny pair of deterministic checks caught three silent bugs that looked fine at a glance: an internal muxer shipping `193 kbps` audio below our `320 kbps` target, web distribution MP4s missing `-movflags +faststart`, and faint RGB anti-aliasing fringes violating our strict monochrome contract. Across our latest published volume, the auditor cleared `116 / 116` checks with zero warnings before upload.

---

## 4. Honest Trade-Offs: When This Architecture Is Overkill

Skill-gated orchestration and deterministic verification carry real overhead:

- **High Day-1 setup cost:** Authoring a `SKILL.md` contract, a telemetry baker, and an 8-pillar auditor takes far longer on your first artifact than running an interactive prompt. The engineering return only shows up once you run repeated batches (tracks 10 through 24) without regressions.
- **Stylized precision over photorealism:** Procedural ModernGL and WebGL2 point-cloud engines guarantee exact typography, zero flicker, and bit-for-bit reproducibility, but they deliberately give up photorealistic video diffusion.
- **Automated gates enforce floors, not creative taste:** Programmatic checks verify 116 invariants in seconds, yet human judgment is still required to scrap weak visual prototypes (we threw away an entire early origami sculpture concept) and rewrite dense technical lyrics into lines that actually groove.
- **Maintenance surface on skills:** If a tool CLI flag changes and you forget to update the owning `SKILL.md`, the hard gate faithfully reproduces the outdated command until you patch the contract.

---

## Reproducibility & Open-Source Code

All orchestration rules (`.agents/`), GPU/WebGL2 rendering engines (`_tools/`), and deterministic QA auditors are open-sourced under the MIT License in the [AI Music Studio repository on GitHub](https://github.com/Rishav1996/ai-music-studio) and archived for citation under [Zenodo DOI 10.5281/zenodo.25677525](https://doi.org/10.5281/zenodo.25677525) [6]. If you want to see how the rendered outputs evolved across the four pipeline generations, the 24 completed videos are public on [the Algorhythm Chronicles YouTube channel](https://www.youtube.com/@algorythmchronicles).

If your own multi-agent workflow keeps breaking between steps, start small: pick the single flakiest handoff in your pipeline, lock it behind a 40-line `SKILL.md` entry/exit contract, and put a blind reviewer or deterministic Python check in front of your next deploy.

---

## References

1. [Manim Community — Mathematical Animation Engine for Python](https://www.manim.community/)
2. [SYSTRAN / Faster-Whisper — Fast Whisper Transcription With CTranslate2](https://github.com/SYSTRAN/faster-whisper)
3. [McFee et al. — Librosa: Audio and Music Signal Analysis in Python](https://librosa.org/)
4. [ModernGL — High-Performance OpenGL Rendering for Python](https://moderngl.readthedocs.io/)
5. [HeyGen — HyperFrames: Programmatic Deterministic HTML/WebGL Video Composition](https://github.com/heygen-com/hyperframes)
6. [Saigal, R. — AI Music Studio (Algorhythm Chronicles) v1.0.0-oss Software Archive, Zenodo (DOI: 10.5281/zenodo.25677525)](https://doi.org/10.5281/zenodo.25677525)
