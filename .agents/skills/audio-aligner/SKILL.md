---
name: audio-aligner
description: >-
  Run Phase 3 audio transcription, BPM/4-bar acoustic profiling, and verbatim
  ground-truth LYRICS.md alignment using Faster-Whisper and Librosa to produce
  hallucination-free audio_timeline.json files. Use when transcribing a newly
  generated track or repairing phonetic drift/hallucinations in audio_timeline.json.
---

# Audio Aligner (Phase 3 — Transcription & Ground-Truth Alignment)

## Pipeline Position & Handoff

- **Phase:** `Phase 3` (Audio Transcription & Ground-Truth Lyric Alignment) of the 9-Phase Sequential Volume Production Pipeline (`.agents/AGENTS.md`).
- **Entry Gate:** `Phase 1` authoritative `LYRICS.md` + `Phase 2` generated master audio (`.wav` or `.mp3`) present in the track folder.
- **Exit Gate:** `audio_timeline.json` exists in the track folder with:
  - `0` Whisper hallucinations (no `"Music"`, looped vocal artifacts, or empty lines)
  - `100%` verbatim text match against `LYRICS.md`
  - Monotonically increasing timestamps (`start < end`, `end <= duration + 0.25s`, zero backward overlaps)
  - Populated `words[]`, `is_chorus` (`bool`), and `is_hero` (`bool`) fields on every segment
  - Repo-relative `"audio_path"` (never hardcoded local drive paths)
- **Next Phase Handoff:** Feeds directly into `Phase 4` [`lyrics-to-hyperframes-video`](../lyrics-to-hyperframes-video/SKILL.md) (Steps 1–4) for frame-locked `STORYBOARD.md` + `scenes.json` generation.

---

## Procedure

### 1. Transcribe & Profile Acoustics
Run `_tools/transcribe_and_profile.py` on the track's master audio file to extract raw Faster-Whisper word-level timestamps, global BPM tempo, 4/4 beat grid (`bar_seconds = 240 / BPM`), RMS loudness curve, and spectral centroid:

```bash
python _tools/transcribe_and_profile.py "<path/to/track.mp3>"
```

### 2. Align Ground-Truth Lyrics (`LYRICS.md`)
Raw speech-to-text models frequently mishear mathematical terms and historical names (e.g., `"Gauss"` → `"Goss"`, `"ANOVA"` → `"isn't no of his"`, `"l'homme moyen"` → `"love a moi"`) or hallucinate text during instrumental drops.

1. Parse every sung line from `LYRICS.md` (ignoring bracket section headers `[Verse 1]` and parenthetical production notes `(Tone: ...)`).
2. Map each verbatim line onto the extracted acoustic timestamps, redistributing per-word `start`/`end` spans proportionally across each segment's duration where phonetic drift occurred.
3. Strip all instrumental-break hallucinations (`"Music"`, repeated chorus echoes).
4. Set explicit boolean flags `is_chorus` and `is_hero` on every segment (marking drop/climax hook lines `is_hero: true`).
5. Store `"audio_path"` as a clean repo-relative path (`The Statistics Series/Vol N - .../NN - Title/Title.mp3`).

Reference alignment scripts: `_tools/videogen/align_ground_truth_lyrics.py`, `_tools/videogen/align_ground_truth_lyrics_vol4.py`, and `_tools/videogen/verify_lyrics_integrity.py`.

### 3. Verify Exit Gate
Confirm all Pillar 1 checks pass (`C1.1`–`C1.5` in `_tools/qa/audit_volume.py`):
- Zero hallucinations, monotonic timestamps, non-empty `words[]` with boolean `is_chorus`/`is_hero`, and `100%` verbatim `LYRICS.md` match.
