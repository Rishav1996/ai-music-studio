---
name: point-cloud-cover-artist
description: Specialized framework and GPU execution pipeline for creating high-resolution 1-million dot pure black-and-white (monochrome binary) cover art, YouTube thumbnails, and multi-format fine-art posters using Python Numba, ModernGL point sprites, and kinetic negative-space typography shielding.
---

# Point Cloud Cover Artist Framework (`point-cloud-cover-artist`)

## Pipeline Position & Handoff
- **Phase:** `Phase 5` (Per-Track 4K Cover Art & Posters) & `Phase 9A` (Volume-Level Article Banner & Unified Posters)
- **Entry Gate:** `Phase 4` storyboard complete (distinct sculpture motif selected per track from the 30-sculpture atlas)
- **Exit Gate:** Strictly binary `[0, 255]` `Cover (16x9 4K).png` (`3840x2160`, `<= 2 MB`), `Cover (1x1 Square).png` (`3000x3000`), and `Poster (Vertical Fine Art).png` (`2400x3400`) visually verified via `read_file`
- **Next Phase Handoff:** After `Phase 5` → `Phase 6` [`point-cloud-video-director`](../point-cloud-video-director/SKILL.md); after `Phase 9A` → `Phase 9B` [`article-writer`](../article-writer/SKILL.md)

The **Point Cloud Cover Artist** skill provides a production framework and high-performance Python GPU pipeline for creating high-resolution, master-grade, 1-million dot pure black-and-white cover art, YouTube thumbnails, streaming album artwork, and fine-art posters.

This visual identity unifies all track releases and album volumes with the avant-garde mathematical aesthetic established in the `point-cloud-video-director` music video engine.

---

## 1. Core Visual Philosophy & Constraints

### The Strict Binary Palette Standard
- **Canvas / Background:** Strictly Pure Solid White (`#FFFFFF`, RGB `255, 255, 255`, GLSL `vec3(1.0)`).
- **Points & Typography:** Strictly Pure Solid Black (`#000000`, RGB `0, 0, 0`, GLSL `vec3(0.0)`).
- **Zero Grayscale / Zero Color Tints:** No 50% grays, no anti-aliased edge halos, no feathered borders, no color grading. Every pixel on the final exported canvas is strictly binary 1-bit black or white.
- **Disc Point Sprites:** Points are rendered as hard mathematical circles. The fragment shader discards any fragment outside radius 0.5 (`if (length(gl_PointCoord - vec2(0.5)) > 0.5) discard;`), producing crisp, unfeathered geometric discs.

### The 1,000,000-Point Budget Allocation
Every cover and poster renders exactly 1,000,000 active 3D particles:
1. **The Ambient Floating Swarm (300,000 points):**
   - Dispersed across the 3D volume with gentle harmonic wavetrain density modulation.
   - Provides organic cosmic atmosphere and mathematical negative space.
2. **Dense Volumetric 3D Sculpture (700,000 points):**
   - Clustered into high-density 3D physical metaphors embodying the track's core narrative and mathematical discovery (e.g., lungs, scales, murmuration, globe, coxcomb rose, sigmoid curve, etc.).

---

## 2. Multi-Format Canvas Standard

Every track release produces three standardized output formats from a single execution:

| Format Variant | Dimensions | Aspect Ratio | Primary Distribution Use Case |
|---|---|---|---|
| **Landscape Master** | **3840×2160** (4K UHD) / **1920×1080** | **16:9** | YouTube Video Cover, Master Video Thumbnail, Desktop Wallpaper |
| **Square Album Master** | **3000×3000** | **1:1** | Spotify / Apple Music Cover, Vinyl/CD Album Art, Instagram Feed |
| **Vertical Fine-Art Poster** | **2400×3400** | **~1:1.41 (A-Series / Poster)** | Fine Art Print, LinkedIn Portrait Carousel, Mobile Wallpaper |

---

## 3. Typographic Hierarchy & Negative-Space Shielding

### Font Hierarchy & Typography Standards
To preserve elegance, typography employs high-contrast serif and geometric sans-serif fonts:
- **Track Title:** Classic High-Contrast Serif (e.g. *Georgia Bold*, *Didot*, *Bodoni MT*), sized prominently.
- **Subtitle / Conceptual Tag:** Clean Modern Sans-Serif (e.g. *Segoe UI Semibold*, *Bahnschrift*, *Arial*), tracking expanded (+150 kerning).
- **Artist & Series Metadata:**
  - `COMPOSED & PRODUCED BY RISHAV SAIGAL`
  - `ALGORHYTHM CHRONICLES · THE STATISTICS SERIES`
  - Mathematical formula callout or central lyrical spine quote.

### Zero-Collision Negative-Space Shielding
To guarantee 100% legibility without particle clutter:
1. **Geometric Repulsion Pockets:**
   Every text plate calculates its normalized screen-space bounding box `[x_min, x_max, y_min, y_max]` plus a safety margin ($\Delta = 0.04$). Any 3D point projecting inside this zone is deflected outward to the margin.
2. **Hard Binary Compositing:**
   Typography plates are composited onto the offscreen framebuffer with strict 1-bit thresholding (`threshold = 128`), ensuring absolute zero gray halos.

---

## 4. Parametric 3D Object Motifs

The cover generator draws from an extensive mathematical library of 3D parametric shapes:

| Motif Key | Mathematical Formulation | Iconic Track Association |
|---|---|---|
| `biplane` | Cylindrical fuselage, parabolic wings, spinning propeller, wingtip vortices | Vol 2 Track 6 (*The Drug That Saved Me* - Act 1) |
| `lungs` | Trachea cylinder + twin ellipsoidal bronchial lobes deformed by asymmetric sine ribbing | Vol 2 Track 6 (*The Drug That Saved Me* - Act 2) |
| `scales` | Central fulcrum column, tilting crossbeam, dual hemispherical scale pans $\to$ Gaussian curve | Vol 2 Track 6 (*The Drug That Saved Me* - Act 4) |
| `envelopes_dice` | Planar envelope cards with wax seal discs beside rotating 3D cubes $[x, y, z] \cdot R(\theta)$ | Vol 2 Track 6 (*The Drug That Saved Me* - Act 5) |
| `murmuration` | Torus attractor $x = (R + r \cos \phi)\cos \theta$, $y = (R + r \cos \phi)\sin \theta$, $z = r \sin \phi$ | Vol 2 Track 6 (*The Drug That Saved Me* - Act 6) |
| `globe` | Spherical shell $x = R \cos \phi \cos \theta$, latitude rings, and orbital transit chords | Vol 2 Track 6 (*The Drug That Saved Me* - Act 8) |
| `mandala` | 9 radial beacon monoliths $P_k = [R \cos \theta_k, y, R \sin \theta_k]$ connected by inter-node chords | Vol 2 Track 6 (*The Drug That Saved Me* - Act 9) |
| `pocket_watch` | Cylindrical pocket watch bezel with ticking hands + horizontal stilled water line | Vol 2 Track 6 (*The Drug That Saved Me* - Act 10) |
| `scatter_tether` | Elliptical father-son scatter cloud with slope $< 1$ regression line and vertical tether springs | Vol 3 Track 1 (*Regression to Mediocrity*) |
| `homme_moyen` | Vitruvian proportions bounded by Gaussian astronomical error shells and scale rings | Vol 3 Track 2 (*The Average Body*) |
| `coxcomb_rose` | 12 monthly polar sectors with radius scaled by square root of mortality rate ($r = \sqrt{\text{Rate}}$) | Vol 3 Track 3 (*The Lamp and the Graph*) |
| `sigmoid_curve` | 3D logistic sigmoid ribbon $z = 1 / (1 + e^{-y})$ bounded between zero and one planes | Vol 3 Track 4 (*The Binary of Being*) |
| `response_surface` | Hyperbolic paraboloid / saddle response surface with contour optimization rings | Vol 3 Track 5 (*Fisher's Son-in-Law*) |
| `confusion_matrix` | $2\times 2$ volumetric decision matrix with floating true/false classifications and cutoff plane | Vol 3 Track 6 (*Your Score*) |

---

## 5. Production Tooling & CLI Runbook

### Generator Tool Location
`_tools/coverart/generate_point_cloud_cover.py`

### Standard Commands

#### 1. Generate All Three Formats for a Track (16:9, 1:1, Vertical Poster):
```bash
python _tools/coverart/generate_point_cloud_cover.py \
    --motif lungs \
    --title "The Drug That Saved Me" \
    --subtitle "Streptomycin, Bradford Hill & The Randomized Trial" \
    --quote "A coin toss in the shadows between the living and the lost" \
    --format all \
    --out-dir "The Statistics Series/Vol 2 - The Inference Engine/06 - The Drug That Saved Me"
```

#### 2. Generate Single 16:9 4K UHD YouTube Master Cover:
```bash
python _tools/coverart/generate_point_cloud_cover.py \
    --motif coxcomb_rose \
    --title "The Lamp and the Graph" \
    --subtitle "Florence Nightingale & The Polar Area Diagram" \
    --format 16x9 \
    --res 4k \
    --out "The Statistics Series/Vol 3 - The Pattern Seekers/03 - The Lamp and the Graph/The Lamp and the Graph (V1) - Cover.png"
```

#### 3. Custom Camera Orientation & Zoom:
```bash
python _tools/coverart/generate_point_cloud_cover.py \
    --motif scatter_tether \
    --title "Regression to Mediocrity" \
    --subtitle "Francis Galton & The Line of Best Fit" \
    --format 1x1 \
    --camera-elev 20.0 \
    --camera-azim 35.0 \
    --zoom 1.15 \
    --out "The Statistics Series/Vol 3 - The Pattern Seekers/01 - Regression to Mediocrity/cover_1x1.png"
```

---

## 6. Mandatory Quality Assurance Checklist

Before finalizing any cover art or poster, execute the automated binary check:
- [ ] **100% Binary Palette Check:** Assert that the image array contains strictly values of `0` or `255` across all color channels. Zero intermediate grays allowed.
- [ ] **Zero-Overlap Typography Check:** Verify that no black particles intrude into the character bounding boxes of the title, subtitle, or metadata.
- [ ] **Exact Dimensional Match:**
  - 16:9 Landscape: exactly 1920×1080 or 3840×2160.
  - 1:1 Square: exactly 3000×3000.
  - Vertical Poster: exactly 2400×3400.

