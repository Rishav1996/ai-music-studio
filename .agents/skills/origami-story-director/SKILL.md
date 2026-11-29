---
name: origami-story-director
description: End-to-end directorial framework and acoustic/lyric analyzer for creating single-sheet monochrome origami lyrical music videos synced to lyric-completion word timestamps, acoustic energy shifts, strict non-repetition (chorus-only motif reprise) across 30 shapes, unbroken crease continuity, and 100%-visible physically interacting typography.
---

# Origami Story Director

> **Purpose:** Transform an audio track + `LYRICS.md` + `audio_timeline.json` into a causally connected, **lyrics-only** single-sheet monochrome origami motion picture synchronized to **exact lyric-phrase completion** and **Librosa beat/energy shifts**, with **zero non-chorus shape repetition**.

---

## Core Architecture — Four Unbreakable Laws

1. **Pure Lyric-Completion & Musical Energy-Shift Timing (Zero Equal Splitting):**
   - **NEVER** divide durations by `T_avg`, `T_total / N`, `dur / n_chunks`, or `dur * 0.5`.
   - **Vocal Phrases:** Every vocal slot starts on the phrase onset beat and ends at the **exact spoken completion of that lyric line** (`audio_timeline.json` `words[-1].end`), snapped gently (`<= 0.35s`) to the nearest Librosa beat/downbeat. Multi-line Whisper segments split strictly at the exact inter-word boundary matching each canonical line in `LYRICS.md`.
   - **Instrumental Breaks (`Intro`, `Drop`, `Dance Break`, `Outro`):** Hold **one continuous evolving origami movement** across the entire break, splitting ONLY at a real measured **Librosa 4-bar downbeat energy shift** (`>= 30%` RMS step change or `>= 0.25` normalized sub-bass shift, leaving `>= 4 bars` per sub-movement and total break length `>= 7.5 * bar_sec`).
2. **Strict Non-Repetition Rule (Chorus-Only Motif Reprise across `30` Shapes):**
   - Partition every track's visual lexicon (`30` single-sheet shapes in [origami_shape_lexicon.md](references/origami_shape_lexicon.md)) into **two strictly disjoint sets**:
     - **`[Chorus]` Signature Set:** Bound 1-to-1 to the Chorus's canonical lines (`Line k -> Signature Shape k`) and **intentionally reprised identically** across Chorus 1, Chorus 2, and Chorus 3 so viewers build motif memory with the hook.
     - **Non-Chorus Unique Pool (`Intro`, `Verse 1–3`, `Pre-Chorus 1–2`, `Drop`, `Dance Break`, `Bridge`, `Outro`):** **Zero shape may repeat anywhere outside `[Chorus]`**, and **zero non-chorus shape may overlap with the Chorus Signature Set** (`non_chorus_repeat_count == 0`).
3. **Unbroken Single-Sheet & Crease Memory:**
   - Every frame evaluates a single parametric square surface $(u, v) \in [-1, 1]^2$.
   - The sheet never teleports, cuts, or dissolves. Past folds leave faint diagonal **crease scars** (`u_crease_memory`) across later objects.
   - Front face Cotton Paper (`#F7F5F0`), reverse parchment (`#DBD7CE`), gallery floor (`#EAE7DF`), obsidian crisp ink/shadow (`#0E0E10`), and pure monochrome shadow depth.
4. **Lyrics-Only On-Screen + Physical Typography + QA Gate:**
   - **ONLY canonical lyrics** from `LYRICS.md` appear inside floating translucent typography ribbons. **ZERO** scene badges, beat counters, shape labels, or fold sub-captions may ever be rendered. During silent instrumental gaps (`lyric == ""`), zero HUD text appears.
   - All typography sits anchored cleanly near safe upper/lower bands (`>= 12px` outer margin, `<= 14°` fold tilt, **zero clipping** and **zero intersection** with the 3D paper silhouette).

---

## Execution Pipeline

### Phase 1 — Dual Telemetry & Canonical Alignment
1. Require the track's audio (`.mp3` / `.wav`), canonical `LYRICS.md`, and `audio_timeline.json` (containing Whisper `words[]` with `end` timestamps).
2. Run [analyze_origami_story.py](scripts/analyze_origami_story.py) with `--start 0.0` (omit `--duration` for full-track builds):
   - Extracts Librosa BPM, beat grid, downbeats, 4-bar RMS energy steps, spectral centroid, and `30–140 Hz` sub-bass envelope.
   - Matches Whisper vocal phrases against `LYRICS.md` line boundaries using word-level `end` timestamps (never splitting proportionally or mid-duration).

### Phase 2 — Lyric-Completion & Musical Energy-Shift Segmentation
1. Each vocal lyric phrase owns `[beat_snapped_onset, beat_snapped_lyric_completion]`. Short couplets below `min_slot_sec` (`2.5s`) merge into adjacent phrasing inside the same section, and if the non-chorus line count exceeds the remaining unique shape capacity (`30 - len(chorus_signature_shapes)`), only the shortest adjacent non-chorus couplet in the same verse merges so every non-chorus slot gets a strictly unique shape.
2. Each `[Drop]`, `[Intro]`, `[Dance Break]`, or `[Outro]` remains one continuous movement unless Librosa finds a verified `>= 30%` RMS or `>= 0.25` sub-bass 4-bar downbeat regime shift.
3. All boundaries snap `<= 0.35s` to Librosa beats while enforcing causal fold transitions (`transition_in_start` -> `transition_in_end`) anchored on beats.

### Phase 3 — Disjoint Shape Assignment & Causal `"Because"` Linking
1. Pre-compute `chorus_signature_map` from unique canonical `[Chorus]` lines first, locking in distinct thematic motifs from the 30-shape lexicon.
2. Remove all `chorus_signature_map` shape IDs from the available pool, then greedily score and assign remaining shapes to non-chorus slots **without replacement** (`non_chorus_repeat_count == 0`).
3. Output `origami_story_analysis.json` (without `T_avg` / `elastic_ratio_vs_avg` fields) and `origami_story_brief.md` with explicit causal fold rationales linking shape `k-1` to shape `k`.

### Phase 4 — GPU Rendering (`1080p60`) & Mandatory Frame QA Gate
1. Render via `_tools/origami_video/render_origami_video.py` using `_tools/origami_video/origami_sheet_engine.py` (`30` continuous single-sheet morphologies) at `1920x1080 @ 60fps` (`h264_nvenc` + `320kbps AAC`).
2. Certify stream integrity via `ffprobe`, extract **16 PNG QA frames** (hero keyframes across new unique shapes + chorus reprises + mid-fold transitions + silent instrumental frames), and visually inspect every extracted frame via `read_file` to guarantee clean geometry (`y >= 0.05` above floor, sunlit front faces), zero shape repetition outside `[Chorus]`, and strict Lyrics-Only zero-overlap compliance.
