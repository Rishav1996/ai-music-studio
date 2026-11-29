---
name: origami-story-director
description: End-to-end directorial framework and acoustic/lyric analyzer for creating single-sheet monochrome origami lyrical music videos with dynamically derived story object counts, beat-budgeted elastic phrasing, unbroken crease continuity, and 100%-visible physically interacting typography.
---

# Origami Story Director (`origami-story-director`)

The **Origami Story Director** skill transforms song lyrics, vocal timing, and acoustic beat telemetry into **one unbroken monochrome origami paper narrative**. Every recognizable shape directly embodies the lyric meaning, folds causally along visible creases out of the previous shape (**Single-Paper Conservation**), hits transitions smoothly on the musical beat (`1.5–2.0 beats`), and dances actively on every beat inside each phrase's elastic time slot.

> **When to use this skill:** Whenever directing, choreographing, or rendering an origami music video (full track or 30-second promo/pilot) where the viewer must *feel the story* and see one continuous sheet of paper transform meaningfully in sync with the music and lyrics.

---

## Core Architecture: Dynamic Object Count (`N`) & Beat-Budgeted Elastic Flow

Before writing a single line of rendering code, every track or clip goes through a 3-step pacing pipeline:

1. **Dynamic Story-Driven Object Count (`N`, Never Hardcoded):**
   `N` is derived strictly from analyzing the clip's real semantic phrases, idioms, and instrumental breaks (`>= 2.5s` / `>= 5 beats`):
   - **Rule 1 — Semantic Units:** Collect every vocal phrase inside `[start, start + duration]` plus every instrumental drop or breathing break lasting `>= 2.5s`.
   - **Rule 2 — Dual-Idiom Split:** If a long phrase (`> 6.0s` / `>= 12 beats`) expresses two contrasting visual metaphors or idioms, split it at the internal beat/clause pause into 2 shapes.
   - **Rule 3 — Minimum-Readability Compound-Action Merge:** If any clause is `< 2.5s` (`< 5 beats`), there is not enough time for a `1.5–2 beat` causal fold *plus* beat-synced hero animation (`>= 3 beats`). Merge short adjacent clauses into **one compound-action origami object** that performs Beat Action A on clause 1 and Beat Action B on clause 2.
2. **Baseline Budget & Elastic Phrase-Warped Beat Snapping:**
   Calculate reference slot duration $T_{\text{avg}} = T_{\text{total}} / N$. Rather than slicing the song rigidly at uniform intervals, preserve each phrase/drop's natural **elastic duration** (typically within `±25–40%` of $T_{\text{avg}}$) and snap every internal boundary cleanly to the measured **Librosa beat / downbeat grid**.
3. **Consistent 3-Phase Beat-Synced Slot Cycle:**
   Inside every object's elastic slot `[slot_start, slot_end]`, maintain one readable cadence across the entire video:
   - **Anticipation Freeze (`0.14s` before `slot_start`):** Sudden 5% near-stillness lock right before the downbeat/snare hit so every transformation pops cleanly.
   - **Beat-Synced Transition-In (`1.5–2.0 beats`):** The *exact same paper* unfolds along existing creases out of Object `i-1` and snaps into Object `i` right on the beat (consistent speed across the whole track so the viewer watches the fold happen).
   - **Beat-Synced Hero Animation (`hero_anim_start → hero_anim_end`):** Settled Object `i` breathes, tips, splits, ripples, rotates, or wingbeats on every beat in `hero_beat_timestamps`, physically driven by accented lyric words.

---

## The 5-Phase Director's Workflow

### Phase 1 — Deep Lyric, Idiom & Story-Arc Extraction
1. Read `LYRICS.md` (emotional spine, inventor context, narrative table) and `audio_timeline.json` (word/phrase timestamps).
2. Restore canonical lyrics from `LYRICS.md` whenever Whisper transcription slightly mishears words (e.g., `"Shift away"` vs. `"Shift the weight"`).
3. Extract concrete nouns and action verbs (*sealed, truth, weight, door, break through, shadows, glow, update*) and sequence the emotional arc: **Containment → Inquiry → Weighing/Breakthrough → Convergence → Illumination → Orientation → Liberation**.
4. **Anti-Screensaver Rule:** Abstract polyhedra, arbitrary fractals, and unmotivated floating shards are strictly forbidden. Every object must read as a tangible story vessel within 1 second.

### Phase 2 — Acoustic Telemetry & Automated Story Analysis (`analyze_origami_story.py`)
Run the bundled analyzer CLI in `_tools/videogen/.venv`:

```cmd
cmd /c """e:\Workspace\AI Music Studio\_tools\videogen\.venv\Scripts\python.exe"" ""e:\Workspace\AI Music Studio\.agents\skills\origami-story-director\scripts\analyze_origami_story.py"" --audio ""PATH_TO_AUDIO"" --lyrics ""PATH_TO_LYRICS.md"" --timeline ""PATH_TO_audio_timeline.json"" --start 32.0 --duration 30.0 --out ""OUTPUT_DIR"""
```

- By default, omit `--target-objects` so `N` is **derived dynamically** from the real lyrics + acoustic drops. (Only pass `--target-objects N` as an explicit manual override.)
- Inspect both generated outputs before coding visuals:
  - `origami_story_analysis.json`: exact BPM, beat timestamps, downbeats, per-slot beat-snapped boundaries, `freeze_start`, `transition_in_start`, `transition_in_end`, `hero_anim_start`, `hero_anim_end`, `hero_beat_timestamps`, RMS tier, `<150 Hz` sub-bass peaks, and suggested shapes.
  - `origami_story_brief.md`: human-readable Director's Breakdown table.

### Phase 3 — Single-Sheet Causal Story Graph & Crease-Continuity Grammar
Before writing shader or mesh code, build a **Causal Storyboard Table** using [origami_shape_lexicon.md](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/origami-story-director/references/origami_shape_lexicon.md) enforcing **4 non-negotiable invariants**:

1. **Single-Paper Conservation:** ONE unbroken topological square paper sheet $(u, v) \in [-1, 1]^2$ persists across every frame (`0.0s → duration`). Hard cuts and prop swaps are prohibited.
2. **1-Second Silhouette Readability:** Each settled object must be immediately recognizable from its silhouette and floor shadow alone.
3. **Explicit Anchored-Crease + 2-Phase Unfold-Refold Continuity:** Never linearly lerp raw `pos_A → pos_B` (which causes self-intersecting flat mush). Route every transition through a staged **mid-sheet hinge waypoint** (`Anchored Region` stays grounded while `Active Creases` open and refold into Shape B), and accumulate **Crease Memory** so earlier folds remain visibly etched into the paper fibers of later shapes.
4. **Explicit "Because" Meaning Link:** Every transition must complete the causal statement:
   > *"The sheet folds from `[Object i-1]` into `[Object i]` on `[Beat Event]` **BECAUSE** the lyric/story shifts from `[Meaning A]` to `[Meaning B]`."*

### Phase 4 — Beat-Synced Motion & 100%-Visible Physical Lyric Choreography
- **Non-Linear Motion Physics:** Combine `0.14s` anticipation freezes, `whip_ease` fold snaps (`1 - (1 - x)^5`), damped spring overshoot recoils on landing, `720°` sweeping camera orbits during sustained drops, and per-beat (`hero_beat_timestamps`) micro-pulses.
- **Physical Lyric Interaction Mechanics:** Choose authentic word-to-paper physics for each slot:
  - *Crease-Unseal Pull* (lyric opens a locked flap),
  - *Weight-Drop Impact* (key noun lands on scale pan and tips beam),
  - *Threshold-Split Beam* (phrase parts center doors casting light across the floor),
  - *Prior→Posterior Compression* (contrast words lower old ridge and raise new peak),
  - *Beacon Breath* (glow words expand bellows lantern ribs radially),
  - *Compass Snap* (imperative words snap cardinal axis `45°` per beat),
  - *Wingbeat Resonance* (drop vocal chops pulse flying wings).
- **Lyrics-Only On-Screen Rule (No Scene Labels):** Display **ONLY the song's lyrics** as text inside the rendered video. NEVER render corner scene badges, shape-name labels (e.g., `01/07 · SEALED ENVELOPE`), fold-operation sub-captions (e.g., `UNSEAL FLAP 180`), chapter numbers, or technical debug tags on screen — the origami shapes and transitions must communicate the story purely through form and motion.
- **100% Visibility Guardrail:** Lyrics rendered in razor-sharp Charcoal Ink (`#0E0E10`) must NEVER clip off viewport edges and NEVER pass behind opaque white origami flaps. Keep typography in a clean, unobstructed lower architectural band (or synchronized depth lane) with warm-paper contrast backing while timing word slams, bounces, and emphasis directly to the paper's hinges and beats.

### Phase 5 — Monochrome Paper Standard & Dynamic `2 × N` Continuity QA Gate
- **Unified Architectural Museum Monochrome Palette (Strict Single-Color Rule):**
  - **Paper Front:** Matte Cotton White (`#F7F5F0`)
  - **Paper Back:** Warm Parchment Gray (`#DBD7CE`)
  - **Floor / Cyclorama Backdrop:** Light Gallery Stone (`#EAE7DF` → `#D5D1C7`)
  - **Typography & Crease Etching:** Deep Charcoal Ink (`#0E0E10`)
  - Zero multi-color gradients, zero rainbow themes, zero neon color swaps.
- **Render Standard:** `1920x1080` (`1080p60`), `h264_nvenc` (`-cq 18 -pix_fmt yuv420p`), `320kbps AAC`, verified via `ffprobe`.
- **Mandatory `2 × N` Continuity Visual QA Gate:** Extract and visually inspect with `read_file`:
  - Opening establish frame (`0.5s`),
  - All **`N` settled hero-shape midpoints** (proving silhouette readability, unobstructed lyrics, and **zero non-lyric scene labels/badges anywhere on screen**),
  - All **`N - 1` exact 50% mid-fold transition frames** (proving unbroken single-paper unfolding/refolding with zero tangled self-intersections, zero floating shards, and visible Crease Memory).
  - Fix any visual or textual flaw and re-inspect before certifying completion.
