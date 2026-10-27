"""Build a scene plan (scenes.json) for the AI video-generation pipeline (AGENTS.md Phase 4).

Parses a track's LYRICS.md NARRATIVE STRUCTURE table + body section blocks, probes the
real audio duration with ffprobe, and splits the song into scenes aligned to the lyric's
own sections (never blind uniform slicing), chunked to a duration the chosen video model
can actually produce in one clip. Makes no network calls — safe to re-run freely while
iterating on the plan.

Part of the per-action human-gated Phase 4 flow (redesigned 2026-07-29): this script's
output (scenes.json) is what Step 1's model-selection halt and Step 2's scene-breakdown
halt are built from — the agent shows this plan's day-cost estimate and scene table to the
user and waits for explicit go-ahead before any image/video generation call is made.

Usage:
  python plan_scenes.py --lyrics "path/LYRICS.md" --wav "path/track.wav" \
      --video-model wan-2.2-flf2v --chunk-seconds 5.1 \
      --out "path/_video_gen/scenes.json"
"""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path

# --- Video model registry -----------------------------------------------------------
# Real per-clip max duration and real ZeroGPU @spaces.GPU(duration=...) ceiling per call,
# confirmed via a live app.py fetch of each Space (see _tools/MODEL_RESEARCH.md Section
# 1.1a). "wan-2.2-flf2v" is the only one with a working generate_scenes.py call shape
# today; the other two are real menu options in Step 1 but need their own --probe-api
# pass + adapter before first real use (see generate_scenes.py).
VIDEO_MODEL_CEILINGS = {
    "wan2-2-fp8da-aoti": 10.0,  # r3gm/wan2-2-fp8da-aoti-preview-2c, 32fps (switched 2026-07-31,
                                 # replaces the retired multimodalart/wan-2-2-first-last-frame)
    "ltx-2.3": 20.0,          # Lightricks/LTX-2-3 (headline spec; not independently re-probed)
    "hunyuanvideo-1.5": 10.0,  # multimodalart/Hunyuan-Video-1-5 (upper end of 5-10s native)
}
VIDEO_MODEL_ZEROGPU_SECONDS = {
    "wan2-2-fp8da-aoti": 120,  # not independently confirmed for this Space yet — treat as
                                 # a placeholder ceiling until a real batch's actual duration is known
    "ltx-2.3": 75,
    "hunyuanvideo-1.5": 120,
}
DEFAULT_VIDEO_MODEL = "wan2-2-fp8da-aoti"

# --- Image/keyframe model -------------------------------------------------------------
# FLUX.2-klein-4B (switched 2026-07-31, replaces FLUX.1 Kontext [dev]): /infer takes
# `input_images` (a Gallery list — empty for pure text-to-image "fresh" mode, one entry for
# a reference-conditioned "generate" edit). ZeroGPU duration is an estimate (~60s), not
# independently confirmed for this Space yet.
IMAGE_MODEL = "flux2-klein-4b"
IMAGE_MODEL_ZEROGPU_SECONDS_PER_KEYFRAME = 60  # estimate, matches generate_keyframes.py's own

PRO_DAILY_QUOTA_SECONDS = 25 * 60  # 1,500s/day — see MODEL_RESEARCH.md Section 2.1

# Hard constraint (AGENTS.md Rule "Faceless Images"): no generated image may contain a
# human face or close-up portrait, ever. This is not a style preference.
#
# IMPORTANT: FLUX.2-dev (like the rest of the FLUX family) has no negative-prompt
# parameter (confirmed 2026-07-29 via --probe-api). This constraint is the only lever for
# images, and must work as a positive framing instruction, not a repeated prohibition
# list — diffusion models attend to mentioned tokens even when negated.
FACELESS_CONSTRAINT = (
    "Unpopulated still-life composition: only objects, hands, and environment are ever "
    "in frame — no person or face enters the shot. Documentary macro-photography style."
)

DEFAULT_STYLE_LOCK = (
    "Match the established album-cover visual style exactly: dark cinematic chiaroscuro "
    "lighting, warm candlelit or embered highlights against deep shadow, muted "
    "red-and-gold palette, gritty era-appropriate materials and textures, 50mm-lens "
    "shallow depth of field. This is one continuous visual world across every frame."
)

def _lookup_override(mapping: dict[str, str], section: str, sub_index: int) -> str | None:
    """Sub-clip-level override lookup: 'Section#N' (N = that scene's own sub_index within
    the section) takes priority over the flat 'Section' default. Added 2026-07-30 so a
    multi-clip section can give individual sub-clips distinct content instead of every
    sub-clip forcibly sharing one identical delta/action (which produced both visibly
    redundant keyframes and needless ZeroGPU spend — see keyframe_holds below for the
    other half of that fix)."""
    return mapping.get(f"{section}#{sub_index}", mapping.get(section))


SECTION_TAG_RE = re.compile(r"^\[([^\]]+)\]\s*$", re.MULTILINE)
TABLE_ROW_RE = re.compile(
    r"^\|\s*\*{0,2}([^|*]+?)\*{0,2}\s*\|\s*(.+?)\s*\|\s*$", re.MULTILINE
)


def get_audio_duration(wav_path: Path) -> float:
    try:
        out = subprocess.run(
            [
                "ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                "-of", "csv=p=0", str(wav_path),
            ],
            capture_output=True, text=True, check=True,
        )
        return float(out.stdout.strip())
    except (subprocess.CalledProcessError, FileNotFoundError, ValueError) as e:
        sys.exit(f"[videogen] Could not read duration of {wav_path} via ffprobe: {e}")


def parse_narrative_table(lyrics_text: str) -> list[tuple[str, str]]:
    """Return ordered (section_label, beat_text) rows from the NARRATIVE STRUCTURE table."""
    table_start = lyrics_text.find("## NARRATIVE STRUCTURE")
    if table_start == -1:
        sys.exit("[videogen] No '## NARRATIVE STRUCTURE' table found in LYRICS.md.")
    # Table ends at the next '---' after the table_start.
    table_end = lyrics_text.find("\n---", table_start)
    table_block = lyrics_text[table_start: table_end if table_end != -1 else None]

    rows = []
    for label, beat in TABLE_ROW_RE.findall(table_block):
        label_clean = label.strip()
        if label_clean.lower() in ("section", "---", ""):
            continue
        if set(label_clean) <= {"-", ":"}:
            continue
        rows.append((label_clean, beat.strip()))
    if not rows:
        sys.exit("[videogen] NARRATIVE STRUCTURE table parsed to zero rows.")
    return rows


def parse_body_section_line_counts(lyrics_text: str) -> list[int]:
    """Return the non-empty lyric-line count for each [Section] block, in order.

    Skips the leading "(Tone: ...)" production-note line, since that's a direction to
    the music engine, not a lyric line, and would bias the section's time weight.
    """
    tags = list(SECTION_TAG_RE.finditer(lyrics_text))
    if not tags:
        sys.exit("[videogen] No [Section] tags found in the LYRICS.md body.")

    counts = []
    for i, m in enumerate(tags):
        start = m.end()
        end = tags[i + 1].start() if i + 1 < len(tags) else len(lyrics_text)
        block = lyrics_text[start:end]
        lines = [
            ln.strip() for ln in block.splitlines()
            if ln.strip() and not ln.strip().startswith("(Tone") and ln.strip() != "---"
        ]
        counts.append(max(len(lines), 1))  # never zero-weight a section
    return counts


def build_scene_plan(table_rows: list[tuple[str, str]], line_counts: list[int],
                      audio_duration: float, chunk_seconds: float,
                      scene_actions: dict[str, str] | None = None) -> list[dict]:
    """Split the track into scenes no longer than `chunk_seconds` each.

    `chunk_seconds` is the Step-2 user choice (bounded by the Step-1 chosen video
    model's real ceiling — see VIDEO_MODEL_CEILINGS) — smaller values mean more, tighter
    scenes (denser keyframes, more visual control, more ZeroGPU calls); larger values
    mean fewer, longer scenes, up to the model's own maximum.

    Each scene also carries a `transition_action` — what happens/changes between this
    scene's start and end keyframe — sourced from `scene_actions` (section_label ->
    hand-authored description, same pattern as visual_beats). This is deliberately
    separate from the keyframes' own static visual descriptions: it's what drives the
    video model's *motion* prompt in Step 4, not what the keyframe images look like.
    """
    scene_actions = scene_actions or {}
    if len(table_rows) != len(line_counts):
        print(
            f"[videogen] Warning: NARRATIVE STRUCTURE has {len(table_rows)} rows but the "
            f"body has {len(line_counts)} [Section] blocks — falling back to an even time "
            "split across the table rows instead of a line-count-weighted one.",
            file=sys.stderr,
        )
        line_counts = [1] * len(table_rows)

    total_lines = sum(line_counts)
    scenes = []
    cursor = 0.0
    for idx, ((label, beat), lines) in enumerate(zip(table_rows, line_counts)):
        is_last_section = idx == len(table_rows) - 1
        section_seconds = audio_duration * (lines / total_lines)
        section_end = audio_duration if is_last_section else cursor + section_seconds
        section_seconds = section_end - cursor  # avoid drift from float rounding

        sub_count = max(1, math.ceil(section_seconds / chunk_seconds))
        sub_len = section_seconds / sub_count
        for sub_idx in range(sub_count):
            action = _lookup_override(scene_actions, label, sub_idx)
            if action is None:
                print(
                    f"[videogen] Warning: no scene_actions entry for section '{label}' "
                    f"(sub-clip {sub_idx}) — falling back to raw beat_text as the motion "
                    "prompt, which likely depicts a person despite the faceless constraint. "
                    "Consider adding a hand-authored entry via --scene-actions.",
                    file=sys.stderr,
                )
                action = beat
            start = cursor + sub_idx * sub_len
            end = cursor + section_seconds if sub_idx == sub_count - 1 else start + sub_len
            scenes.append({
                "index": len(scenes),
                "section_label": label,
                "beat_text": beat,
                "transition_action": action,
                "sub_index": sub_idx,
                "sub_count": sub_count,
                "start_seconds": round(start, 2),
                "end_seconds": round(end, 2),
                "target_seconds": round(end - start, 2),
            })
        cursor = section_end
    return scenes


def build_scene_plan_from_analysis(table_rows: list[tuple[str, str]],
                                    analysis_sections: list[dict], bar_seconds: float,
                                    video_model_ceiling: float,
                                    scene_actions: dict[str, str] | None = None) -> list[dict]:
    """Same shape/output as `build_scene_plan`, but section boundaries and sub-chunk pacing
    come from `analyze_audio.py`'s measured audio structure instead of lyric-line-count time-
    weighting (music-video-director skill Section 2/6). `analysis_sections` is a *positional*
    list aligned to `table_rows` by index, not a label-keyed dict — a NARRATIVE STRUCTURE
    table can (and does, e.g. *The Gambler's Proof*) repeat a label like "Chorus" on several
    rows, which a label-keyed lookup would silently collide on.

    Each section's sub-chunk length is a whole number of bars (never a fixed number of
    seconds — fixed-second chunks land generation seams at musically arbitrary points; bar-
    length chunks land them on musical seams for free), sized from that section's own
    `delta_frequency_bars` (2/4/8 bars by measured energy tier), clamped to the largest bar
    count that still fits under the chosen video model's real per-clip ceiling. Because every
    sub-chunk is bar-aligned and `sub_idx == 0` always starts exactly at the section's own
    (audio-detected) boundary, every section change gets a delta on its downbeat as a direct
    structural consequence, not a separate check (skill Section 6, non-negotiable).
    """
    scene_actions = scene_actions or {}
    if len(analysis_sections) != len(table_rows):
        sys.exit(
            "[videogen] --audio-analysis section list doesn't match this LYRICS.md's "
            "NARRATIVE STRUCTURE (stale analysis file, or a different LYRICS.md than "
            "analyze_audio.py used) — re-run analyze_audio.py."
        )
    for i, (label, _beat) in enumerate(table_rows):
        if analysis_sections[i]["section_label"] != label:
            sys.exit(
                "[videogen] --audio-analysis section list doesn't match this LYRICS.md's "
                "NARRATIVE STRUCTURE (stale analysis file, or a different LYRICS.md than "
                "analyze_audio.py used) — re-run analyze_audio.py."
            )

    scenes = []
    for idx, (label, beat) in enumerate(table_rows):
        sec = analysis_sections[idx]
        section_bars = sec["bar_end"] - sec["bar_start"]
        ideal_bars = sec["delta_frequency_bars"]
        bars_used = max(1, min(ideal_bars, math.floor(video_model_ceiling / bar_seconds)))
        sub_count = max(1, math.ceil(section_bars / bars_used))
        section_start = sec["start_seconds"]
        section_end = sec["end_seconds"]
        bars_list = sec.get("bars", [])
        for sub_idx in range(sub_count):
            start_bar_offset = sub_idx * bars_used
            end_bar_offset = min(section_bars, start_bar_offset + bars_used)
            start = section_start + start_bar_offset * bar_seconds
            end = section_end if sub_idx == sub_count - 1 else section_start + end_bar_offset * bar_seconds

            action = _lookup_override(scene_actions, label, sub_idx)
            if action is None:
                print(
                    f"[videogen] Warning: no scene_actions entry for section '{label}' "
                    f"(sub-clip {sub_idx}) — falling back to raw beat_text as the motion "
                    "prompt, which likely depicts a person despite the faceless constraint. "
                    "Consider adding a hand-authored entry via --scene-actions.",
                    file=sys.stderr,
                )
                action = beat

            bar_slice = bars_list[start_bar_offset:start_bar_offset + bars_used] or bars_list[:1] or [{}]
            def _mean(key):
                vals = [b[key] for b in bar_slice if key in b]
                return round(sum(vals) / len(vals), 3) if vals else sec.get(f"{key}_mean", 0.0)

            scenes.append({
                "index": len(scenes),
                "section_label": label,
                "beat_text": beat,
                "transition_action": action,
                "sub_index": sub_idx,
                "sub_count": sub_count,
                "start_seconds": round(start, 2),
                "end_seconds": round(end, 2),
                "target_seconds": round(end - start, 2),
                "bar_start": sec["bar_start"] + start_bar_offset,
                "bar_end": sec["bar_start"] + end_bar_offset,
                "rms_db": _mean("rms_db"),
                "spectral_centroid_hz": _mean("spectral_centroid_hz"),
                "vocal_band_ratio": _mean("vocal_band_ratio"),
                "harmonic_percussive_ratio": _mean("harmonic_percussive_ratio"),
                "energy_tier": sec["energy_tier"],
                "shot_size_hint": sec["shot_size_hint"],
                "ambient_magnitude": sec["ambient_magnitude"],
            })
    return scenes


def build_keyframe_plan(scenes: list[dict], style_lock: str,
                         visual_beats: dict[str, str] | None = None,
                         keyframe_holds: dict[str, list[int]] | None = None,
                         section_tableaus: dict[str, str] | None = None) -> list[dict]:
    """N scenes need N+1 keyframes; keyframe 0 is the existing cover art (not generated
    here). Keyframe j (j>=1) is the visual arrived at by the end of scene j-1, so its
    prompt is drawn from scene j's own beat if it exists, else (for the final keyframe)
    from the last scene's beat framed as a resolution/outro image.

    **Approach A (added 2026-07-31, music-video-director skill Section 3):** each lyric
    section gets exactly one `fresh` keyframe — a pure text-to-image establishing tableau,
    no reference image — at the moment its section actually begins, instead of every
    keyframe being an edit-chain continuation of the last. Keyframe 1 is always fresh (it's
    the first section's own scene; keyframe 0 is the pre-existing cover art, a different
    thing). After that, keyframe j is fresh whenever its section differs from the previous
    keyframe's section — i.e., a real section boundary. `section_tableaus` (keyed by
    section_label, same `_lookup_override` pattern as visual_beats/scene_actions) supplies
    that fresh prompt; falls back to a generic composition note with a warning if missing.
    Every other keyframe is the existing edit-chain `generate` mode, delta-driven from
    `visual_beats`. The clip whose END keyframe is `fresh` is a **hard cut** in the final
    video, not a generated clip (see `build_scene_plan`'s `hard_cut` flag below) — a fresh
    tableau is a new scene, not a continuation of the previous one, so animating between
    them would contradict the very reason it's fresh.

    Redesigned 2026-07-29: keyframes are now a **sequential edit-chain** via FLUX.1
    Kontext [dev] (reference-image conditioning), not independent text-to-image calls.
    Each keyframe j>=1 carries a `reference_index` (= j-1, the prior keyframe's file to
    feed as the reference image) and an edit-style `prompt` that explicitly states it's
    continuing a sequence and names only the delta that should change, per the
    scene's visual_beats entry — not a from-scratch composition. This is what makes
    consistency come from actual image conditioning instead of a shared text style-lock
    alone (the style_lock is kept as a belt-and-suspenders backup, not the primary lever).

    IMPORTANT: raw `beat_text` (from the NARRATIVE STRUCTURE table) is a biographical
    description of a *person's* life — feeding it straight into an image prompt reliably
    produces a human figure no matter what faceless disclaimer follows it, because the
    subject of the sentence is a person doing something. `visual_beats` (keyed by
    section_label, or 'section_label#sub_index' for a specific sub-clip — see
    _lookup_override) should map each section to a hand-authored, object/environment-only
    translation of that beat (see the cover-art prompt for the quality bar) — this is a
    creative-writing step, not something safe to auto-derive from beat_text. Falls back to
    raw beat_text with a warning if a section has no entry.

    `keyframe_holds` (added 2026-07-30, section_label -> list of sub_indices): marks a
    scene's *own* keyframe (the one scenes[j] would otherwise author) as a **hold** — a
    plain file copy of the previous keyframe instead of a fresh edit-chain generation.
    Real-world motivation from *The Gambler's Proof*'s first production run: a multi-clip
    section's `visual_beats` entry was identical across every sub-clip, so every keyframe
    after the first was a near-no-op edit of an already-satisfied image — pure wasted
    ZeroGPU spend, and the actual source of visible generation-loss (each redundant
    re-edit softened the image a little further, confirmed by direct comparison across
    keyframes 2-6). A live test confirmed Wan 2.2 FLF2V still renders real *ambient* motion
    (e.g. candle flicker) even with pixel-identical start/end keyframes, just not
    object-level motion (hands, dice) — so holds are only correct for sub-clips whose
    `scene_actions` override has been rewritten to an ambient-only description; pair every
    hold with a matching ambient action override, don't just add the hold alone.
    """
    visual_beats = visual_beats or {}
    keyframe_holds = keyframe_holds or {}
    section_tableaus = section_tableaus or {}
    hold_scenes = {
        (section, sub_idx) for section, indices in keyframe_holds.items() for sub_idx in indices
    }
    n = len(scenes)
    keyframes = [{"index": 0, "is_cover_art": True, "reference_index": None, "prompt": None,
                  "mode": "generate"}]
    prev_section = None
    for j in range(1, n + 1):
        preceding = scenes[j - 1]
        is_hold = (preceding["section_label"], preceding["sub_index"]) in hold_scenes
        if j < n:
            beat = scenes[j]["beat_text"]
            section = scenes[j]["section_label"]
            sub_index = scenes[j]["sub_index"]
        else:
            beat = scenes[-1]["beat_text"]
            section = scenes[-1]["section_label"] + " (resolution)"
            sub_index = scenes[-1]["sub_index"]
        lookup_section = section.replace(" (resolution)", "")
        # Compare on lookup_section (stripped), not the raw (possibly " (resolution)"-suffixed)
        # section string — the final keyframe's suffix would otherwise always look like a new
        # section and wrongly force it "fresh" even though it's meant to be a continuation of
        # the last real scene (found 2026-07-31: this bug would have hard-cut into a disconnected
        # image instead of animating the track's final beat).
        is_fresh = (not is_hold) and (j == 1 or lookup_section != prev_section)
        prev_section = lookup_section

        if is_hold:
            keyframes.append({
                "index": j, "is_cover_art": False, "reference_index": j - 1, "prompt": None,
                "mode": "hold",
            })
            continue

        if is_fresh:
            tableau = _lookup_override(section_tableaus, lookup_section, sub_index)
            if tableau is None:
                print(
                    f"[videogen] Warning: no section_tableaus entry for section "
                    f"'{lookup_section}' — falling back to raw beat_text for this fresh "
                    "establishing shot, which likely depicts a person despite the "
                    "faceless constraint. Consider adding a hand-authored entry via "
                    "--section-tableaus.",
                    file=sys.stderr,
                )
                tableau = beat
            prompt = f"{tableau} {style_lock} {FACELESS_CONSTRAINT}"
            keyframes.append({
                "index": j, "is_cover_art": False, "reference_index": None, "prompt": prompt,
                "mode": "fresh",
            })
            continue

        # The final keyframe (j == n) shares its sub_index with the real sub-clip right
        # before it (both derive from scenes[-1]), so a plain _lookup_override would give
        # them identical text — a "#resolution" key lets an author give the track's true
        # final image its own distinct content (e.g. a literal ending beat named in the
        # lyric) instead of silently duplicating the preceding keyframe's delta (found
        # 2026-07-31 while authoring The Gambler's Proof's Outro).
        scene_visual = (
            visual_beats.get(f"{lookup_section}#resolution") if j == n else None
        ) or _lookup_override(visual_beats, lookup_section, sub_index)
        if scene_visual is None:
            print(
                f"[videogen] Warning: no visual_beats entry for section '{lookup_section}' "
                f"(sub-clip {sub_index}) — falling back to raw beat_text, which likely "
                "depicts a person despite the faceless constraint. Consider adding a "
                "hand-authored entry via --visual-beats.",
                file=sys.stderr,
            )
            scene_visual = beat
        prompt = (
            f"Continuing directly from the reference image as the next moment in this "
            f"same continuous scene: change only this — {scene_visual}. Keep everything "
            f"else unchanged: palette, lighting, camera framing, and every unmentioned "
            f"object stay identical to the reference. {style_lock} {FACELESS_CONSTRAINT}"
        )
        keyframes.append({
            "index": j, "is_cover_art": False, "reference_index": j - 1, "prompt": prompt,
            "mode": "generate",
        })

    for i, scene in enumerate(scenes):
        scene["hard_cut"] = keyframes[i + 1]["mode"] == "fresh"
    return keyframes


def estimate_cost(scene_count: int, keyframe_count: int, video_model: str,
                   billable_keyframe_count: int | None = None,
                   billable_scene_count: int | None = None) -> dict:
    """Reuses the formulas from MODEL_RESEARCH.md Section 2.3 to give Step 1/2's halts a
    real number instead of a vague estimate. All figures are the declared ZeroGPU
    `duration=` ceiling per call (a conservative upper bound — actual quota consumption is
    real execution time, typically less, per MODEL_RESEARCH.md Section 6).

    `billable_keyframe_count` (added 2026-07-30, defaults to `keyframe_count` if omitted)
    excludes hold keyframes (plain file copies, $0/0s — see build_keyframe_plan) from the
    image-cost sum; `keyframe_count` itself still reports the true total for display.

    `billable_scene_count` (added 2026-07-31, defaults to `scene_count` if omitted)
    excludes hard-cut scenes (a static FFmpeg hold, $0/0s — see build_keyframe_plan's
    `hard_cut` flag) from the video-cost sum the same way."""
    if billable_keyframe_count is None:
        billable_keyframe_count = keyframe_count
    if billable_scene_count is None:
        billable_scene_count = scene_count
    video_seconds = billable_scene_count * VIDEO_MODEL_ZEROGPU_SECONDS[video_model]
    image_seconds = billable_keyframe_count * IMAGE_MODEL_ZEROGPU_SECONDS_PER_KEYFRAME
    total_seconds = video_seconds + image_seconds
    return {
        "video_zerogpu_seconds_max": video_seconds,
        "image_zerogpu_seconds_max": image_seconds,
        "total_zerogpu_seconds_max": total_seconds,
        "estimated_pro_quota_days": round(total_seconds / PRO_DAILY_QUOTA_SECONDS, 2),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Plan AI-video scenes for one track.")
    ap.add_argument("--lyrics", type=Path, required=True, help="Path to the track's LYRICS.md")
    ap.add_argument("--wav", type=Path, required=True, help="Path to the track's master .wav")
    ap.add_argument("--out", type=Path, required=True, help="Where to write scenes.json")
    ap.add_argument("--video-model", choices=sorted(VIDEO_MODEL_CEILINGS), default=DEFAULT_VIDEO_MODEL,
                     help="Step 1's chosen video model — sets the max chunk-seconds ceiling and "
                          "the ZeroGPU day-cost estimate. Only 'wan-2.2-flf2v' has a working "
                          "generate_scenes.py call today; the others need their own --probe-api "
                          "pass + adapter before first real use.")
    ap.add_argument("--chunk-seconds", type=float, default=None,
                     help="Step 2's chosen scene/keyframe spacing — how many seconds of video "
                          "each chained clip covers. Must not exceed --video-model's real ceiling. "
                          "Defaults to that ceiling (fewest scenes/keyframes) if omitted.")
    ap.add_argument("--style-note", type=str, default=DEFAULT_STYLE_LOCK,
                     help="Style-lock description matching this track's actual cover art prompt "
                          "(recommended: pass the real cover-art prompt text for tighter consistency).")
    ap.add_argument("--visual-beats", type=Path,
                     help="JSON file mapping section_label -> hand-authored, object/environment-only "
                          "visual description for that section's keyframe (see build_keyframe_plan).")
    ap.add_argument("--section-tableaus", type=Path,
                     help="JSON file mapping section_label -> hand-authored, faceless, pure-T2I "
                          "establishing-shot description for that section's own fresh keyframe "
                          "(Approach A, music-video-director skill Section 3). Distinct from "
                          "--visual-beats, which drives edit-chain deltas mid-section.")
    ap.add_argument("--scene-actions", type=Path,
                     help="JSON file mapping section_label -> hand-authored transition/action "
                          "description (what happens BETWEEN two keyframes) — becomes the video "
                          "model's motion prompt in Step 4. Distinct from --visual-beats. Both "
                          "files also accept a 'section_label#sub_index' key to override one "
                          "specific sub-clip instead of the whole section.")
    ap.add_argument("--keyframe-holds", type=Path,
                     help="JSON file mapping section_label -> list of sub_indices whose own "
                          "keyframe should be a $0 file copy of the previous keyframe instead of "
                          "a fresh generation (see build_keyframe_plan's docstring). Pair every "
                          "hold with an ambient-only --scene-actions override for that same "
                          "sub-clip — Wan still animates ambient motion like candle flicker "
                          "between identical keyframes, but not object motion.")
    ap.add_argument("--audio-analysis", type=Path, default=None,
                     help="Optional path to analyze_audio.py's output JSON. When provided, "
                          "section boundaries and sub-chunk pacing come from measured audio "
                          "structure/energy instead of lyric-line-count time-weighting, and "
                          "--chunk-seconds is ignored. Omit for byte-identical behavior to "
                          "before this flag existed.")
    args = ap.parse_args()

    ceiling = VIDEO_MODEL_CEILINGS[args.video_model]
    chunk_seconds = args.chunk_seconds if args.chunk_seconds is not None else ceiling
    if chunk_seconds > ceiling:
        sys.exit(
            f"[videogen] --chunk-seconds {chunk_seconds} exceeds {args.video_model}'s real "
            f"per-clip ceiling of {ceiling}s — pick a smaller value or a different --video-model."
        )

    visual_beats = json.loads(args.visual_beats.read_text(encoding="utf-8")) if args.visual_beats else {}
    scene_actions = json.loads(args.scene_actions.read_text(encoding="utf-8")) if args.scene_actions else {}
    keyframe_holds = (
        json.loads(args.keyframe_holds.read_text(encoding="utf-8")) if args.keyframe_holds else {}
    )
    section_tableaus = (
        json.loads(args.section_tableaus.read_text(encoding="utf-8")) if args.section_tableaus else {}
    )

    if not args.lyrics.exists():
        sys.exit(f"[videogen] LYRICS.md not found: {args.lyrics}")
    if not args.wav.exists():
        sys.exit(f"[videogen] .wav not found: {args.wav}")

    lyrics_text = args.lyrics.read_text(encoding="utf-8")
    track_name_match = re.match(r"^#\s*(.+)$", lyrics_text.strip())
    track_name = track_name_match.group(1).strip() if track_name_match else args.lyrics.parent.name

    duration = get_audio_duration(args.wav)
    table_rows = parse_narrative_table(lyrics_text)
    line_counts = parse_body_section_line_counts(lyrics_text)

    audio_analysis = None
    if args.audio_analysis:
        if args.chunk_seconds is not None:
            print("[videogen] Warning: --chunk-seconds is ignored when --audio-analysis is "
                  "given — pacing comes from each section's measured energy_tier instead.",
                  file=sys.stderr)
        audio_analysis = json.loads(args.audio_analysis.read_text(encoding="utf-8"))
        scenes = build_scene_plan_from_analysis(
            table_rows, audio_analysis["sections"], audio_analysis["bar_seconds"], ceiling,
            scene_actions,
        )
    else:
        scenes = build_scene_plan(table_rows, line_counts, duration, chunk_seconds, scene_actions)
    keyframes = build_keyframe_plan(scenes, args.style_note, visual_beats, keyframe_holds,
                                     section_tableaus)
    billable_keyframes = sum(1 for kf in keyframes if kf["mode"] != "hold")
    hold_count = len(keyframes) - billable_keyframes
    billable_scenes = sum(1 for sc in scenes if not sc.get("hard_cut"))
    hard_cut_count = len(scenes) - billable_scenes
    cost = estimate_cost(len(scenes), len(keyframes), args.video_model, billable_keyframes,
                          billable_scenes)

    plan = {
        "track_name": track_name,
        "lyrics_path": str(args.lyrics),
        "audio_path": str(args.wav),
        "audio_duration_seconds": round(duration, 2),
        "chunk_seconds": chunk_seconds,
        "faceless_constraint": FACELESS_CONSTRAINT,
        "style_note": args.style_note,
        "chosen_video_model": args.video_model,
        "chosen_image_model": IMAGE_MODEL,
        "cost_estimate": cost,
        "scene_count": len(scenes),
        "audio_analysis_path": str(args.audio_analysis) if args.audio_analysis else None,
        "bpm": audio_analysis["bpm"] if audio_analysis else None,
        "bar_seconds": audio_analysis["bar_seconds"] if audio_analysis else None,
        "boundary_detection": audio_analysis["boundary_detection"] if audio_analysis else None,
        "scenes": scenes,
        "keyframes": keyframes,
    }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(plan, indent=2), encoding="utf-8")
    print(
        f"[videogen] {track_name}: {duration:.1f}s audio -> {len(scenes)} scenes "
        f"({hard_cut_count} hard-cut, $0 static holds; {billable_scenes} billable), "
        f"{len(keyframes)} keyframes (incl. existing cover art), {hold_count} of which are "
        f"$0 file-copy holds ({billable_keyframes} billable), video model "
        f"'{args.video_model}' @ {chunk_seconds}s/clip. Estimated max ZeroGPU spend: "
        f"{cost['total_zerogpu_seconds_max']}s (~{cost['estimated_pro_quota_days']} PRO-quota "
        f"days). Wrote {args.out}"
    )
    print(
        "[videogen] This is Step 1/2's halt output — show this estimate and the scenes list "
        "to the user and wait for explicit go-ahead before running generate_keyframes.py.",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
