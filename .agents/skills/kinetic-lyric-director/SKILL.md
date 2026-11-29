---
name: kinetic-lyric-director
description: Master framework and mathematical choreography engine for creating pure Kinetic Typography Lyrical Videos with complex text-and-object movements (Word-Block Puzzle Lockups, 90-degree Vertical Flanks & Spines, Micro-Text Inside Giant Letter Stems, Negative-Space Object Silhouette Cutouts, Giant Symbol Monuments, 3D Extruded Isometric Type on Blueprint Grids with 3D Objects, Hinged Word-Collisions, and 2.5x Ghost Background Parallax).
---

# Kinetic Lyric Director — Complex Text & Object Choreography Skill

Use this skill whenever designing, storyboarding, or rendering **Kinetic Typography Lyrical Videos** in the AI Music Studio. Unlike static lower-third subtitles or floating text lines, a true **Kinetic Lyrical Video** treats words and graphic objects as **interlocking physical architecture** where every syllable drives layout packing, 2.5D camera rotations, object-silhouette cutouts, and 3D depth.

---

## 0. Mandatory 3-Layer Lyric-First & Beat-Synced Pipeline

Never mix and match disconnected reference styles or generic props onto a song. Every kinetic lyric video must be built from the inside out across three sequential layers:

1. **Layer 1 — Deep Lyrical & Emotional Deconstruction:** Read the song's `LYRICS.md` and `audio_timeline.json` first. Map the exact story conflict, protagonist, antagonist, and emotional arc.
2. **Layer 2 — Unified Visual Theme & Native Story Objects:** Design **one cohesive visual universe and color palette** that belongs to the song's meaning. Every silhouette, 3D primitive, and graphic container must be native to the lyrics (e.g., a *Resume/Dossier*, *Regression Line*, and *Confusion Matrix* for an algorithmic scoring song — never unrelated props).
3. **Layer 3 — Beat-Linked Kinetic Choreography (`librosa` + `audio_timeline.json`):**
   - Extract **60fps acoustic telemetry** directly from the audio using `librosa`: beat/downbeat impulses (`librosa.beat.beat_track`), percussion/vocal onset strength (`librosa.onset.onset_strength`), and RMS loudness (`librosa.feature.rms`).
   - Sync every word entrance to `audio_timeline.json` word timestamps and couple camera pulses, object scans, matrix flashes, and 3D impacts directly to the real musical beats.

---

## 1. Canonical Pure Kinetic Lyrical Video Benchmarks

Always ground kinetic typography design in these verified pure kinetic lyric video references:

1. **Ref 1 — 3D Extruded Type + Blueprint Grid + 3D Primitive Objects:**
   - *Video:* [Claude Built Kinetic Typography: Every Word on the Beat (`_6zIiuEbEmo`)](https://www.youtube.com/shorts/_6zIiuEbEmo) by Phil Franco (`@ai.withphil`)
   - *Hallmarks:* 3D isometric block extrusion (`#E61973` face + `#3B0926` 3D depth blocks), perspective floor/wall grid, target reticles, measurement callouts (`47.2 M`), contrasting brush-script with underline loops, sticky notes, and 3D shaded spheres, striped toruses, cubes, and stars.
2. **Ref 2 — Neon Dutch-Angle Word-Lockup + $90^\circ$ Vertical Flank + $2.5\times$ Ghost Parallax:**
   - *Video:* [Kinetic Typography – Reminder / The Weeknd (`dP8-ll3cpCM`)](https://www.youtube.com/shorts/dP8-ll3cpCM) by `himal_palli`
   - *Hallmarks:* Interlocking neon-glow word stacks tilted at $\pm 12^\circ$, $90^\circ$ counter-clockwise rotated side-flank words (`"who I am"`, `"I'll"`), minimalist vector icons (stylized eye), solid color anchor blocks, and a $2.5\times$ darkened/blurred ghost replica moving in background parallax.
3. **Ref 3 — Classic After Effects Word-Block Puzzle & Giant Symbol Wrapping:**
   - *Video:* [Bruno Mars – 24K Magic Kinetic Typography (`2WaZlFZoyWA`)](https://www.youtube.com/watch?v=2WaZlFZoyWA) by Mirco Cavallarin
   - *Hallmarks:* Zero-gap rectangular masonry word lockups (`"HIGHER / I TAKE TO JUST YOU WANT / TONIGHT"`), tall stretched pillar letters (`I`, `T`), vertical spine letter spelling (`K-A-R-A-T`), giant `?` / `!` punctuation monuments wrapped by lyrics, and bold color-flip canvases (`#F5A623` Gold $\leftrightarrow$ `#0A0A0A` Black).
4. **Ref 4 — Negative-Space Object Silhouette Cutouts + Inside-Letter Stem Zoom-Out + Hinged Collisions:**
   - *Video:* [You Against Yourself – Kinetic Typography Music Video (`iP7VqzQwndU`)](https://www.youtube.com/shorts/iP7VqzQwndU) by Miguel Ponce de Leon
   - *Hallmarks:* Micro-text (`"BROUGHT IT UPON"`) nested inside the black stem of a giant `700pt` `"IM"` followed by an exponential camera zoom-out; negative-space stencil lyrics (`"I'M ROOTING FOR"`) carved inside a tilted glowing bottle silhouette while `"BUT YOU'RE NOT..."` cascades outside; and hinged word collisions (`"WAYS ARE"`) with directional motion blur.
5. **Additional Pure Kinetic Lyric Benchmarks:**
   - ["Weird Al" Yankovic – *Word Crimes* (`8Gv0H-vPoDc`)](https://www.youtube.com/watch?v=8Gv0H-vPoDc) (Jarrett Heather — 2.5D camera rig & morphing typographic diagrams)
   - [Jonathan Coulton – *Shop Vac* (`y4sOfO8Ei1g`)](https://www.youtube.com/watch?v=y4sOfO8Ei1g) (Jarrett Heather — isometric vector rooms built from lyrics)
   - [CeeLo Green – *Fuck You* Official Lyric Video (`bKxodgpyGec`)](https://www.youtube.com/watch?v=bKxodgpyGec) (Megaforce — 2D world-canvas camera whip-pans & $90^\circ$ turns)
   - [Ed Sheeran – *Shape of You* Official Lyric Video (`_dK2tDK9grQ`)](https://www.youtube.com/watch?v=_dK2tDK9grQ) (WatchTheDeer — typography riding pendulums, turntables & vector props)

---

## 2. The 8 Signature Complex Moves of Text & Objects

### Move 1: Interlocking "Word-Block Puzzle" Masonry (`2WaZlFZoyWA`)
- Pack all words of a phrase into a single flush rectangular footprint $(W_{\text{block}}, H_{\text{block}})$:
  - **Ceiling Bar Word:** Full-width bold uppercase word spanning $W_{\text{block}}$.
  - **Vertical Pillar Letter:** A single word/pronoun (`I`, `A`, `1`) stretched vertically across multiple rows on the left edge.
  - **Pocket Sub-Stack:** 2–3 small connector words stacked tightly in the middle pocket next to a 2-row Hero Pair on the right.
  - **Rule & Base Anchor:** A solid horizontal rule bar (`6px–10px`) separating the bottom anchor word.

### Move 2: $90^\circ$ Rotated Side-Flanks & Vertical Letter Spines (`dP8-ll3cpCM` & `2WaZlFZoyWA`)
- **Left-Flank $90^\circ$ Rotation:** Rotate setup phrases (`"when they doubt"`, `"who I am"`) by $+90^\circ$ CCW (vertical reading bottom-to-top) with a vertical rule bar and lock them flush against the left edge of the horizontal Hero Word stack.
- **Vertical Spine Spelling:** Stack a key thematic word (`B-A-Y-E-S`, `K-A-R-A-T`, `T-R-U-T-H`) letter-by-letter down a vertical right-hand column while horizontal words butt against its left edge.

### Move 3: Micro-Text Nested Inside Giant Letter Stems + Exponential Pull-Back (`iP7VqzQwndU`)
- Render a gigantic word (`650pt–750pt`, e.g., `"MIND"`, `"IM"`, `"PROOF"`) in solid dark ink on a light canvas.
- Place 1–2 lines of contrasting light micro-text (`24pt–32pt`, e.g., `"LOCKED INSIDE / A SINGLE DOUBT"`) directly inside the thick vertical stem of the giant letter (`M`, `I`, `P`).
- Start the virtual camera zoomed in at $S_0 = 6.5\times$ centered on the micro-text inside the stem so the screen appears dark; on the beat drop, zoom out exponentially:
  $$S(t) = 1.0 + (S_0 - 1.0)\,e^{-4.8(t - t_{\text{drop}})}$$
  revealing the giant outer word as subsequent words slam in below!

### Move 4: Negative-Space Stencil Lyrics Carved Inside Object Silhouettes (`iP7VqzQwndU`)
- Render a bold, tilted **Vector Object Silhouette** ($\theta_{\text{obj}} \in [-20^\circ, -12^\circ]$)—such as an Hourglass, Bottle, Balance Scale, Playing Card, Keyhole, or Giant Bubble—in bright cream/gold on a dark canvas.
- Carve Phrase Part A (`"START / WITH / NOTHING"`) out of the interior of the object silhouette using an alpha/stencil subtraction mask rotated to the exact same angle $\theta_{\text{obj}}$.
- Cascade Phrase Part B (`"ON / THE / SCALE"`) down the dark space outside the right contour of the object.

### Move 5: Giant Punctuation (`?` / `!`) & Vector Icons as Structural Monuments (`2WaZlFZoyWA` & `dP8-ll3cpCM`)
- Place a `400pt–480pt` symbol (`?`, `!`, `&`, `=`) or minimalist vector icon (Stylized Eye, Balance Scale, Crown, Dice) as a central rigid obstacle; pack left-hand lyrics flush against its left contour and right-hand lyrics down its right base.

### Move 6: 3D Extruded Isometric Typography + Blueprint Grid + 3D Primitive Objects (`_6zIiuEbEmo`)
- Render Hero Words with multi-layer 3D isometric depth extrusion $(\Delta x, \Delta y) = (-1, +1.4)\text{ px/layer}$ over a 3D perspective floor/wall grid with concentric target reticles and monospace telemetry labels (`47.2 M`, `P(A|B)`).
- Contrast heavy 3D block capitals with flowing brush-script/italic typography + animated loop underlines, sticky notes, and **3D shaded geometric primitives** (glossy spheres, striped torus rings, cubes, and cones).

### Move 7: Hinged Word-Collision Physics & Directional Motion Blur (`iP7VqzQwndU`)
- When a bottom word slams into a vertical word stack, apply a directional motion-blur trail along its velocity vector and impart an angular impulse that knocks the neighboring words askew ($\theta_1 = -14^\circ$, $\theta_2 = +18^\circ$) around their inner corners.

### Move 8: $2.5\times$ Ghosted Background Canvas Parallax + Dutch-Angle Camera Drift (`dP8-ll3cpCM` & `_6zIiuEbEmo`)
- Render the active foreground kinetic canvas a second time behind the main layer at **$2.3\times–2.6\times$ scale**, darkened to $16\%–22\%$ brightness and Gaussian-blurred ($\sigma = 6\text{px}$), drifting in counter-parallax while the foreground virtual camera rolls smoothly between $-12^\circ$ and $+12^\circ$.

