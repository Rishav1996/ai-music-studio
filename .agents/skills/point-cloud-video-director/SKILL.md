---
name: point-cloud-video-director
description: End-to-end framework and GPU execution pipeline for creating avant-garde 1-million dot pure black-and-white (monochrome binary) interactive lyrical music videos synchronized to dynamic lyric-completion timing, beat-quantized object transitions/animations, strict non-repetition (chorus-only motif reprise) across 30 3D sculptures, Numba parallel JIT physics, and hardware NVENC encoding.
---

# Point Cloud Video Director Framework (`point-cloud-video-director`)

## Pipeline Position & Handoff
- **Phase:** `Phase 3` (Transcription & Ground-Truth Lyric Alignment) → `Phase 4` (30-Sculpture Storyboard) → `Phase 6` (`1080p60` Master Video, `[Web 320kbps].mp4` & 16-Frame QA)
- **Entry Gate:** `Phase 1` `LYRICS.md` + `Phase 2` master `.mp3`/`.wav` present in track directory
- **Exit Gate:** Verbatim aligned `audio_timeline.json`, `point_cloud_story_analysis.json` (`non_chorus_repeat_count == 0`, `<= 0.35s` beat snap), `ffprobe`-certified `1080p60` master & `[Web 320kbps].mp4`, and 16 visually verified stills in `qa_frames_1m_v2/`
- **Next Phase Handoff:** Between `Phase 4` and `Phase 6`, run `Phase 5` [`point-cloud-cover-artist`](../point-cloud-cover-artist/SKILL.md); after `Phase 6`, advance to `Phase 7` [`youtube-optimizer`](../youtube-optimizer/SKILL.md) + `_tools/qa/audit_volume.py`

The **Point Cloud Video Director** skill provides an end-to-end production framework and high-performance Python GPU pipeline for creating full-length, avant-garde, 1-million dot pure black-and-white interactive lyrical music videos.

Inspired by the visual masterworks of Max Cooper, Ryoji Ikeda, Universal Everything, and Radiohead's *House of Cards*, this system transforms acoustic telemetry and song lyrics into a living cosmos of 1,000,000 discrete black particles floating across a pure white canvas, morphing seamlessly on the beat into tangible 3D sculptures that embody the storyline and react interactively to vocal transients and typography.

---

## 1. Core Visual Philosophy & Constraints

### The Strict Binary Palette Standard
- **Canvas:** Strictly Pure Solid White (`#FFFFFF`, `vec3(1.0)`).
- **Points & Lyrics:** Strictly Pure Solid Black (`#000000`, `vec3(0.0)`).
- **Zero Grayscale / Zero Color Tints:** No 50% grays, no anti-aliased edge halos, no feathered borders, no color grading. Every pixel on screen is strictly binary 1-bit black or white.
- **Disc Point Sprites:** Points are rendered as hard mathematical circles. The fragment shader discards any pixel outside radius 0.5 (`length(gl_PointCoord - vec2(0.5)) > 0.5;`), producing crisp, unfeathered geometric discs.

### The 1,000,000-Point Budget Allocation
Every frame renders exactly 1,000,000 active 3D particles divided into two complementary systems:
1. **The Ambient Floating Swarm (300,000 points):**
   - Dispersed across the full 16:9 widescreen volume ($x \in [-3.25, 3.25]$, $y \in [-1.9, 1.9]$, $z \in [-2.0, 2.0]$).
   - Driven by gentle Brownian drift and harmonic wavetrains so the negative space is never static.
   - Breathes with global acoustic RMS loudness and tempo beat grids.
2. **Dense Volumetric 3D Sculptures (700,000 points):**
   - Clustered into high-density 3D physical metaphors that embody the lyrical narrative.
   - Morphs seamlessly from one sculpture to the next across storyline slots on measured beat cues using Hermite smoothstep interpolation and dynamic beat turbulence.

---

## 2. Dynamic Storyline Choreography, Beat-Synced Transitions & Non-Repetition Flow

### 2.1 Dynamic Object Count & Placement Thought Process (Never Fixed, Never Equal)
Before writing any particle sampler or rendering frame, analyze the full storyline across `LYRICS.md`, Faster-Whisper word-level timestamps (`audio_timeline.json`), and Librosa beat/downbeat/energy telemetry to determine **which 3D point-cloud sculptures are needed and how many total objects (`N`)** fit the song's narrative phrases, idioms, and instrumental breaks:

- **Read Storyline First ➔ Derive `N` Dynamically:** Every distinct lyrical phrase, idiom, or instrumental regime switch earns its own visual object. Never hardcode a scene count or arbitrary time bucket.
- **Illustrative 30-Second Thought Process (Example Only — Never a Fixed Rule):** Imagine a 30-second music clip whose lyrics and narrative beats call for roughly **8 distinct 3D objects**. Taking an average shows those 8 objects sit roughly ~3–4 seconds apart (`30 / 8`), **giving a mental sense of pacing scale — NOT equal spacing**. In execution, they are **never placed equally apart**: one fast lyrical idiom might hold for `2.6s` before folding into the next metaphor, while an expansive contemplative phrase holds for `5.1s`, and each transition launches in crisp alignment with the musical beats (`<= 0.35s` beat snap). Always derive object count and placement dynamically after understanding the actual lyrics and music.

### 2.2 Pure Lyric-Completion & Musical Energy-Shift Boundaries (Zero `T_avg` Splitting)
- **NEVER** divide time equally using `T_avg`, `T_total / N`, `dur / n_chunks`, or `dur * 0.5`.
- **Vocal Slots:** Start on the beat of a phrase onset and hold until the **exact spoken completion of that lyric phrase** (`audio_timeline.json` `words[-1].end`), snapping gently (`<= 0.35s`) to the nearest Librosa beat/downbeat. Multi-line Whisper segments split strictly at real punctuation/pause gaps (`>= 0.40s`) or exact canonical line word-completion boundaries (`words[k-1].end`).
- **Instrumental Sections (`Intro`, `Drop`, `Dance Break`, `Outro`):** Hold **one continuous evolving 3D point-cloud sculpture** across the entire instrumental section, splitting ONLY when Librosa detects a genuine **4-bar downbeat energy shift** (`>= 30%` RMS step change or `>= 0.25` normalized sub-bass shift over breaks `>= 7.5 * bar_sec`, leaving `>= 4 bars` per sub-movement).

### 2.3 Beat-Synced 3-Stage Micro-Choreography Inside Every Slot
Within every dynamic `[slot_start, slot_end]` window, both the transition and hero animation are locked directly to measured Librosa beats:
1. **Stage A — Beat-Synced Morph-In (`transition_in_start -> transition_in_end`, `1.5–2.0 beats`):** At `slot_start`, particles disperse gently with vortex curl (`sin(blend * pi) * (0.28 + kick * 0.35)`) and coalesce along Hermite easing into the new 3D sculpture on beat (`1.5 beats` for short hooks, `2.0 beats` for fuller phrases, capped `<= 42%` of slot duration).
2. **Stage B — Beat-Synced Hero Animation (`hero_anim_start -> hero_anim_end`):** While formed, every measured beat in `hero_beat_timestamps` plus `kick_env`, `rms`, and Faster-Whisper active word ripples drives physical pulsing, scale tilt, orbital drift, and particle breathing (`blend = 0.0`).
3. **Stage C — Pre-Boundary Settle (`freeze_start`) ➔ Beat-Synced Morph-Out:** Just as the final spoken word completes (`slot_end - 0.14s`), particle drift settles briefly before launching seamlessly on-beat into the next slot's Morph-In vortex.

### 2.4 Strict Non-Repetition Rule (Chorus-Only Motif Reprise across 30 Sculptures)
Select sculptures from the 30-object catalog in [point_cloud_shape_lexicon.md](references/point_cloud_shape_lexicon.md) using **two strictly disjoint sets**:
- **`[Chorus]` Signature Set:** Bound 1-to-1 to the Chorus's canonical lines (`Line k -> Signature Sculpture k`) and **intentionally reprised identically** across `Chorus 1`, `Chorus 2`, and `Chorus 3` so viewers form instant motif memory with the hook.
- **Non-Chorus Unique Pool (`Intro`, `Verse 1–3`, `Pre-Chorus 1–2`, `Drop`, `Dance Break`, `Bridge`, `Outro`):** **Zero 3D sculpture may repeat anywhere outside `[Chorus]`**, and zero non-chorus sculpture may overlap with the Chorus Signature Set (`non_chorus_repeat_count == 0`). If a track has more non-chorus lines than remaining catalog capacity (`30 - len(chorus_signature_shapes)`), merge only the shortest adjacent non-chorus couplet in the same verse so uniqueness holds 100%.

### 2.5 Strict Lyrics-Only On-Screen Standard
- Render **ONLY canonical lyrics** from `LYRICS.md` (with zero act header badges, zero shape labels, and zero fold captions anywhere on screen). Pure instrumental breaks display zero typography.

---

## 3. Mathematical 3D Particle Sampler Architecture

### The Bit-Avalanche Integer Hash Principle
When generating 1,000,000 points, floating-point modulo operations like `(i * 127.1) % 1.0` collapse into periodic patterns, creating visible moire lines and Kronecker lattices across the screen.

To guarantee a completely organic, uniform stardust distribution with **zero grid alignment**, all sampling functions MUST use a 32-bit bit-avalanche integer hash:

```python
from numba import njit, prange
import numpy as np

@njit(fastmath=True, inline="always")
def prand3(i):
    """Generates 3 uncorrelated uniform pseudo-random floats in [0, 1) in 4 CPU cycles."""
    n = (i ^ 61) ^ (i >> 16)
    n = (n + (n << 3)) & 0xFFFFFFFF
    n = n ^ (n >> 4)
    n = (n * 0x27d4eb2d) & 0xFFFFFFFF
    n = n ^ (n >> 15)
    sd1 = (n & 0x00FFFFFF) / 16777216.0
    n2 = (n * 1664525 + 1013904223) & 0xFFFFFFFF
    sd2 = (n2 & 0x00FFFFFF) / 16777216.0
    n3 = (n2 * 1664525 + 1013904223) & 0xFFFFFFFF
    sd3 = (n3 & 0x00FFFFFF) / 16777216.0
    return sd1, sd2, sd3
```

### Volumetric 30-Sculpture Catalog & Production Formulations
See [references/point_cloud_shape_lexicon.md](references/point_cloud_shape_lexicon.md) for the complete 30-sculpture catalog, parametric equations, and story triggers. Production formulations include:

| Object Metaphor | Mathematical Formulation | Key Visual Features |
|---|---|---|
| **Aviation / Biplane** | Cylindrical fuselage $r(z)$, parabolic wing cambers $y = \pm c_0 - (z - z_0)^2$, rotating propeller disc $r \cdot e^{i \omega t}$, helical wingtip vortices $x \pm r_v \cos(4z - \omega t)$ | Fuselage, double wings, spinning propeller, wake vortices |
| **Anatomical Lungs** | Trachea cylinder + twin ellipsoidal bronchial lobes deformed by asymmetric sine ribbing and scaled by respiratory envelope $1.0 + 0.14 \sin(3.8t) + 0.22 \cdot \text{rms}$ | Realistic anatomical breathing, bronchial tree, cough mist |
| **Balance Scales to Posterior Bell** | Central fulcrum column, crossbeam tilting with bias angle $\theta_b(t)$, dual hemispherical scale pans $\to$ Prior bell converging to sharp Posterior peak | Tilting scales resolving into updated probability density |
| **Bayes 1763 Billiard Table** | Tilted rectangular felt table with outer rails, primary white sphere + vertical partition line, and rolling trial spheres with motion arcs | Prior reference throw & iterative evidence balls |
| **Starling Murmuration** | Torus attractor $x = (R + r \cos \phi)\cos \theta$, $y = (R + r \cos \phi)\sin \theta$, $z = r \sin \phi$ with turbulent velocity shear | 700,000-bird murmuration swooping on chorus drops |
| **Rotating Earth Globe** | Spherical coordinates $x = R \cos \phi \cos \theta$, $y = R \sin \phi$, $z = R \cos \phi \sin \theta$ with latitude rings and orbital transit chords | Revolving point-cloud Earth, global transit arcs |
| **Sacred Geometry Mandala** | Radial beacon monoliths $P_k = [R \cos \theta_k, y, R \sin \theta_k]$ connected by inter-node chords and pulsating focal nodes | Architectural symmetry & causal harmony |

---

## 4. Kinetic Typography & Negative-Space Shielding

### Zero-Collision Typography Shield (`lyric_builder.py`)
To prevent the dense particle cloud from obscuring lyrics, the renderer implements **real-time typographic negative-space shields**:

1. **Repulsion Pockets:**
   Every active lyric plate calculates a screen-space bounding box (`bbox = (ndc_cx, ndc_cy, ndc_hw, ndc_hh)`):
   - Verses (Lower Third, `Segoe UI Semi-Light 38pt`): `is_chorus = False`
   - Chorus Hooks (Lower Third Uppercase, `Bahnschrift 52pt`): `is_chorus = True`
   - Centered Hero Drops (e.g. `LET IT GLOW!`, `Bahnschrift / Georgia Bold 60pt`): `is_hero = True`
   - *Act Header Badges:* Omitted completely (`0` badges on screen).
   When any particle falls inside this pocket, it is smoothly deflected outward to the nearest margin.

2. **Acoustic Word Ripple Pulses:**
   Word timestamps from Faster-Whisper / ground-truth alignment trigger radial shockwaves centered on the active sung word:
   ```python
   if word_pulse > 0.01:
       w_dx = ndc_x - active_word_cx
       w_dy = ndc_y - active_word_cy
       w_dist = math.sqrt(w_dx * w_dx + w_dy * w_dy)
       if 0.001 < w_dist < 0.45:
           repel = (1.0 - w_dist / 0.45) * word_pulse * 0.12
           ndc_x += (w_dx / w_dist) * repel
           ndc_y += (w_dy / w_dist) * repel
   ```

---

## 5. High-Performance GPU Rendering & NVENC Pipeline

### ModernGL GLSL Shaders
```glsl
// POINT VERTEX SHADER
#version 330
in vec2 in_pos;
in float in_size;
out float v_size;
void main() {
    gl_Position = vec4(in_pos, 0.0, 1.0);
    gl_PointSize = in_size;
    v_size = in_size;
}

// POINT FRAGMENT SHADER (Crisp Binary Discs)
#version 330
in float v_size;
out vec4 fragColor;
void main() {
    vec2 coord = gl_PointCoord - vec2(0.5);
    if (length(coord) > 0.5) discard;
    fragColor = vec4(0.0, 0.0, 0.0, 1.0); // PURE SOLID BLACK
}

// COMPOSITE FRAGMENT SHADER (1-Bit Binary Thresholding)
#version 330
in vec2 v_uv;
out vec4 fragColor;
uniform sampler2D u_dots_tex;
uniform sampler2D u_lyric_tex;
uniform float u_seg_alpha;
uniform float u_time;
void main() {
    vec4 dot_col = texture(u_dots_tex, v_uv);
    float canvas = dot_col.r; // 1.0 = White canvas, 0.0 = Black dot
    vec4 lyr = texture(u_lyric_tex, v_uv);
    if (u_seg_alpha > 0.05 && (lyr.r > 0.35 || lyr.a > 0.35)) {
        canvas = 0.0; // Burn typography glyphs and rules to pure black
    }
    float binary_val = (canvas > 0.5) ? 1.0 : 0.0;
    fragColor = vec4(vec3(binary_val), 1.0);
}
```

### Hardware NVENC Encoding Pipe
```python
def spawn_ffmpeg_encoder(out_path: str, audio_path: str, fps: int = 60, width: int = 1920, height: int = 1080):
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{width}x{height}", "-pix_fmt", "bgr24", "-r", str(fps),
        "-i", "-",
        "-i", audio_path,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "h264_nvenc", "-preset", "p4", "-cq", "18",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k",
        "-metadata:g", 'artist=Rishav Saigal',
        "-metadata:g", 'genre=Avant-Garde Monochrome Point Cloud Video',
        "-shortest", out_path
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
```

---

## 6. End-to-End Production Checklist for a New Track

When assigned to produce a 1-Million Dot Pure B&W point-cloud video for a track:

1. **Acoustic Profiling & Ground-Truth Alignment:** Run Faster-Whisper + Librosa (`audio_timeline.json`), then verify/align lines verbatim against canonical `LYRICS.md` with explicit `is_chorus` / `is_hero` flags.
2. **Dynamic Storyline & Beat-Synced Planning (`scripts/analyze_point_cloud_story.py`):**
   - Run `python .agents/skills/point-cloud-video-director/scripts/analyze_point_cloud_story.py --audio <mp3> --lyrics LYRICS.md --timeline audio_timeline.json --start 0.0 --out <track_dir>`.
   - Inspect generated `point_cloud_story_analysis.json` and `point_cloud_story_brief.md` to certify:
     - Zero `T_avg` / `dur / n_chunks` / `dur * 0.5` splits (every vocal boundary snapped `<= 0.35s` to beat on exact lyric completion; instrumental breaks kept whole unless `>= 30%` 4-bar RMS or `>= 0.25` sub-bass shift occurs).
     - `non_chorus_repeat_count == 0` and disjoint `[Chorus]` Signature Set across all Chorus repeats.
     - Beat-quantized morph windows (`1.5–2.0 beats`) and beat-synced hero pulses across every slot.
3. **Volumetric 3D Sampler Implementation:** Map each assigned sculpture ID in `point_cloud_story_analysis.json` to a Numba JIT `@njit(fastmath=True, parallel=True)` sampler using `prand3(i)` (`300k` ambient + `700k` sculpture).
4. **Kinetic Typography Plates (`lyric_builder.py`):** Pre-render all canonical lyric segments to 1080p RGBA plates with negative-space repulsion pockets and zero act header badges.
5. **150-Frame Binary Preview Verification:** Render a 150-frame smoke test, assert strict binary `{0, 255}` raw framebuffer values, and inspect the preview PNG via `read_file`.
6. **Full-Length `1080p60` NVENC Render:** Render all frames in the background with `h264_nvenc` + `320kbps AAC`.
7. **Rule 15 Visual QA Certification:** Extract at least 10 still PNGs across all sections/transitions directly from the final `.mp4` and visually inspect every frame via `read_file` to certify strict `#000000` on `#FFFFFF`, crisp recognizable 3D silhouettes, beat-synced continuity, zero moire, and zero typography collisions.
8. **Delivery:** Update `walkthrough.md` and `CHANGELOG.md`, commit cleanly on `release`, and present deliverables to the user.
