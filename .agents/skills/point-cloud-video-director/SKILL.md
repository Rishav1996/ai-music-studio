---
name: point-cloud-video-director
description: End-to-end framework and GPU execution pipeline for creating avant-garde 1-million dot pure black-and-white (monochrome binary) interactive lyrical music videos using Python Numba parallel JIT, ModernGL point sprites, kinetic typography repulsion, and hardware NVENC encoding.
---

# Point Cloud Video Director Framework (`point-cloud-video-director`)

The **Point Cloud Video Director** skill provides an end-to-end production framework and high-performance Python GPU pipeline for creating full-length, avant-garde, 1-million dot pure black-and-white interactive lyrical music videos.

Inspired by the visual masterworks of Max Cooper, Ryoji Ikeda, Universal Everything, and Radiohead's *House of Cards*, this system transforms acoustic telemetry and song lyrics into a living cosmos of 1,000,000 discrete black particles floating across a pure white canvas, morphing seamlessly into tangible 3D sculptures that react interactively to vocal transients and typography.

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
   - Smoothly morphs from one sculpture to the next across song sections using Hermite smoothstep interpolation and dynamic turbulence.

---

## 2. Mathematical 3D Particle Sampler Architecture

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

### Parametric 3D Object Formulas (`point_cloud_atlas_1m.py`)
Model tangible 3D objects using continuous mathematical coordinate transformations. Examples from production:

| Object Metaphor | Mathematical Formulation | Key Visual Features |
|---|---|---|
| **Aviation / Biplane** | Cylindrical fuselage $r(z)$, parabolic wing cambers $y = \pm c_0 - (z - z_0)^2$, rotating propeller disc $r \cdot e^{i \omega t}$, helical wingtip vortices $x \pm r_v \cos(4z - \omega t)$ | Fuselage, double wings, spinning propeller, wake vortices |
| **Anatomical Lungs** | Trachea cylinder + twin ellipsoidal bronchial lobes deformed by asymmetric sine ribbing and scaled by respiratory envelope $1.0 + 0.14 \sin(3.8t) + 0.22 \cdot \text{rms}$ | Realistic anatomical breathing, bronchial tree, cough mist |
| **Balance Scales to Normal Curve** | Central fulcrum column, crossbeam tilting with bias angle $\theta_b(t)$, dual hemispherical scale pans $\to$ Gaussian bell curve $y = A e^{-(x/\sigma)^2}$ | Tilting scales of bias resolving into mathematical proof |
| **Clinical Trial Envelopes & Dice** | Planar envelope cards with wax seal discs beside rotating 3D cubes $[x, y, z] \cdot R(\theta)$ splitting into Group S and Group C | Tangible randomization, clinical protocol, tumbling dice |
| **Starling Murmuration** | Torus attractor $x = (R + r \cos \phi)\cos \theta$, $y = (R + r \cos \phi)\sin \theta$, $z = r \sin \phi$ with turbulent velocity shear | 1,000,000-bird murmuration swooping on chorus drops |
| **Cigarette Smoke & Territory Map** | Dense horizontal cylinder (cigarette) + vertical logarithmic spiral $r(y) \propto \sqrt{y}$, $\theta(y) = 3y - \omega t$ with Perlin curl noise beside 3D boundary map | Smoldering cigarette tip, spiraling smoke plumes, geographic map |
| **Rotating Earth Globe** | Spherical coordinates $x = R \cos \phi \cos \theta$, $y = R \sin \phi$, $z = R \cos \phi \sin \theta$ with latitude rings and orbital transit chords | Revolving point-cloud Earth, global hospital highway |
| **Sacred Geometry Mandala** | 9 radial beacon monoliths $P_k = [R \cos \theta_k, y, R \sin \theta_k]$ connected by inter-node chords and pulsating focal nodes | Cathedral of causation, Bradford Hill criteria |
| **Time & Stilled Waters** | Cylindrical pocket watch bezel with ticking hands + razor-flat horizontal water line $y = -0.55 + 0.01 \sin(4x - 1.5t)$ dissolving into white silence | Mortality, quiet resolution, eternal peace |

---

## 3. Kinetic Typography & Negative-Space Shielding

### Zero-Collision Typography Shield (`lyric_atlas_builder.py`)
To prevent the dense particle cloud from obscuring lyrics, the renderer implements **real-time typographic negative-space shields**:

1. **Repulsion Pockets:**
   Every active lyric plate calculates a screen-space bounding box:
   - Spoken / Verses (Lower Third): `text_cy = -0.56`, `text_hh = 0.17`, `text_hw = 0.66`
   - Hero Centered Hooks (e.g. "I SURVIVED"): `text_cy = 0.0`, `text_hh = 0.16`, `text_hw = 0.48`
   - Radial Mandalas / Bridge: `text_cy = -0.64`, `text_hh = 0.15`, `text_hw = 0.66`
   When any particle falls inside this pocket, it is smoothly deflected outward to the nearest margin.

2. **Acoustic Word Ripple Pulses:**
   Word timestamps from Faster-Whisper trigger radial shockwaves centered on the active sung word:
   ```python
   # Active word ripple pulse in Numba solver
   if word_pulse > 0.01:
       w_dx = ndc_x - active_word_cx
       w_dy = ndc_y - active_word_cy
       w_dist = math.sqrt(w_dx * w_dx + w_dy * w_dy)
       if 0.001 < w_dist < 0.45:
           repel = (1.0 - w_dist / 0.45) * word_pulse * 0.12
           ndc_x += (w_dx / w_dist) * repel
           ndc_y += (w_dy / w_dist) * repel
   ```

3. **Font Sizing Standard for 1080p Pure Binary Videos:**
   - Spoken Main (Georgia Italic): `42pt`
   - Spoken Hero (Georgia Bold): `64pt`
   - Verse Main (Segoe UI Semi-Light): `40pt`
   - Chorus Hero (Bahnschrift Semi-Bold / Upper): `56pt`
   - Beacon Labels: `22pt`
   - *Act Header Badges:* Omitted entirely to maintain minimal, uncluttered cinematic focus.

---

## 4. High-Performance GPU Rendering & NVENC Pipeline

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
Pipe raw video frames directly into FFmpeg using NVIDIA NVENC hardware acceleration:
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
        "-metadata:g", 'genre=Avant-Garde Minimalist Monochrome Video',
        "-shortest", out_path
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
```
*Performance:* Hardware NVENC encodes 1080p60 at **15+ fps** with negligible CPU usage, allowing all CPU threads to run Numba particle physics at full capacity (a full 3-minute video completes in ~11–12 minutes).

---

## 5. End-to-End Production Checklist for a New Track

When assigned to produce a point-cloud monochrome video for a track:

1. **Acoustic Profiling:** Run Faster-Whisper to extract word-level timestamps and Librosa for BPM, 4/4 beat grid, and RMS energy envelope (`audio_telemetry.json`).
2. **Lyrical Metaphor Deconstruction:** Divide the song into 8–10 distinct narrative acts. Map each act to a concrete, tangible 3D physical object (e.g. instruments, vessels, mechanisms, natural phenomena, mathematical models).
3. **Parametric Sampler Implementation:** In `point_cloud_atlas_1m.py`, implement a Numba JIT sampling function for each object using `prand3(i)` integer hashing and 3D coordinate transformations.
4. **Kinetic Typography Plates:** In `lyric_atlas_builder.py`, pre-render all lyric segments to high-resolution RGBA plates with natural word kerning and negative-space repulsion bounding boxes.
5. **Preview Verification:** Render a 120–150 frame test clip (`test_preview.py`) and visually inspect the frame using `read_file` to certify zero lattice artifacts and zero typography collisions.
6. **Full-Length NVENC Render:** Run `render_1m_dot_monochrome_video.py` in the background with `h264_nvenc`.
7. **Rule 15 Visual QA Certification:** Extract 10 still frames across all acts directly from the final `.mp4` and certify:
   - Strictly binary `#000000` on `#FFFFFF` (zero gray shades).
   - Zero character collisions or clipping.
   - Distinct, recognizable 3D object silhouettes.
   - Perfect audio/video synchronization.
8. **Delivery:** Update `walkthrough.md`, changelog, and present deliverables to the user.

