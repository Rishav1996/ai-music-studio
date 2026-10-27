"""Measure a track's own audio before any scene/keyframe planning (AGENTS.md Phase 4,
music-video-director skill Section 2).

Detects real structural boundaries in the audio itself (novelty-based segmentation — a
verse dropping into a chorus is a real, detectable timbral/energy event in the mix), snaps
them to the track's own bar grid, and labels the resulting segments in order using
LYRICS.md's NARRATIVE STRUCTURE table. The lyric table supplies the *label* and *order* of
each section (the song's own narrative sequence); the audio supplies *where* each section
actually starts and ends. This is a deliberate correction from an earlier, weaker design
that used lyric-line-count proportions as the primary boundary source and audio only to
snap that guess to the nearest bar — per explicit user instruction, the audio must be what
decides where to break the scene.

Also computes four per-bar curves used by the skill's Sections 5-7 (shot size, pacing,
ambient-motion magnitude): RMS envelope, spectral centroid, vocal-band ratio, and
harmonic/percussive ratio — plus tier classifications (energy_tier, shot_size_hint,
delta_frequency_bars, ambient_magnitude) derived by ranking each section against the
*track's own* other sections (percentile-based, not fixed dB thresholds), so this works
consistently across tracks with different masters/loudness normalization.

Read-only against its inputs; makes no network calls; safe to re-run freely.

Usage:
  python analyze_audio.py --lyrics "path/LYRICS.md" --wav "path/track.wav" \
      --out "path/_video_gen/audio_analysis.json"
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np
import librosa

from plan_scenes import (
    parse_narrative_table,
    parse_body_section_line_counts,
    build_scene_plan,
    get_audio_duration,
)

EPS = 1e-9
CURVE_HOP = 512  # fine hop for the four per-bar curves (~11.6ms @44.1kHz)
CURVE_NFFT = 2048
VOCAL_BAND_HZ = (300.0, 3400.0)
SUB_BASS_HZ = (0.0, 200.0)

DELTA_FREQUENCY_BARS = {"high": 2, "medium": 4, "low": 8}
AMBIENT_MAGNITUDE = {"high": "churn", "medium": "drift", "low": "near_still"}
SHOT_SIZE_TIER = {"low": "wide", "medium": "medium", "high": "close"}


def zscore(a: np.ndarray, axis: int) -> np.ndarray:
    mean = a.mean(axis=axis, keepdims=True)
    std = a.std(axis=axis, keepdims=True)
    return (a - mean) / (std + EPS)


def detect_bpm_and_grid(y: np.ndarray, sr: int, beats_per_bar: int,
                         bpm_hint: float | None) -> tuple[float, float, float]:
    tempo, beat_frames = librosa.beat.beat_track(
        y=y, sr=sr, units="frames", start_bpm=bpm_hint or 120.0,
    )
    bpm = float(np.asarray(tempo).item())
    if bpm_hint:
        # Correct the classic half/double-tempo octave error: pick whichever octave of the
        # detected value actually lands closest to the hint, rather than trusting start_bpm
        # alone (it's only a soft prior for librosa's dynamic-programming beat tracker).
        candidates = [bpm, bpm * 2.0, bpm / 2.0]
        bpm = min(candidates, key=lambda c: abs(c - bpm_hint))
    beat_times = librosa.frames_to_time(beat_frames, sr=sr)
    beat0_offset = float(beat_times[0]) if len(beat_times) else 0.0
    bar_seconds = beats_per_bar * 60.0 / bpm
    return bpm, bar_seconds, beat0_offset


def checkerboard_kernel(k: int) -> np.ndarray:
    """Foote (2000) novelty kernel: +1 on the two same-side quadrants (before-before,
    after-after), -1 on the two cross quadrants (before-after) — high when the audio on
    either side of the center is self-similar but dissimilar across it. Gaussian-tapered
    to avoid ringing at the kernel's edges."""
    axis = np.arange(2 * k + 1) - k
    sign = np.sign(axis)
    checker = np.outer(sign, sign)
    sigma = max(k / 2.0, 1.0)
    gauss1d = np.exp(-0.5 * (axis / sigma) ** 2)
    taper = np.outer(gauss1d, gauss1d)
    return checker * taper


def foote_novelty(S: np.ndarray, k: int) -> np.ndarray:
    T = S.shape[0]
    kernel = checkerboard_kernel(k)
    size = kernel.shape[0]
    novelty = np.zeros(T)
    for t in range(T):
        lo, hi = t - k, t + k + 1
        slo, shi = max(0, lo), min(T, hi)
        klo, khi = slo - lo, size - (hi - shi)
        block = S[slo:shi, slo:shi]
        ker = kernel[klo:khi, klo:khi]
        novelty[t] = float(np.sum(block * ker))
    return novelty


def greedy_peak_pick(novelty: np.ndarray, count: int, min_spacing: int,
                      edge_margin: int) -> list[int]:
    """Top `count` local maxima of `novelty`, each at least `min_spacing` apart, excluding
    anything within `edge_margin` of the track's own start/end (a boundary there isn't an
    internal structural cut — it's already section 0's start or the last section's end)."""
    T = len(novelty)
    local_maxima = [
        i for i in range(1, T - 1)
        if novelty[i] >= novelty[i - 1] and novelty[i] >= novelty[i + 1]
        and edge_margin <= i <= T - 1 - edge_margin
    ]
    local_maxima.sort(key=lambda i: novelty[i], reverse=True)
    chosen: list[int] = []
    for i in local_maxima:
        if all(abs(i - c) >= min_spacing for c in chosen):
            chosen.append(i)
        if len(chosen) == count:
            break
    return sorted(chosen)


def detect_section_boundaries(y: np.ndarray, sr: int, table_rows: list[tuple[str, str]],
                               line_counts: list[int], audio_duration: float,
                               bar_seconds: float, beat0_offset: float,
                               kernel_bars: float, min_section_bars: float) -> tuple[list[int], str]:
    """Returns (bar_edges, detection_method). bar_edges has len(table_rows)+1 entries: the
    bar index each section starts at, plus a final entry for the track's own end."""
    needed = len(table_rows) - 1
    total_bars = math.ceil((audio_duration - beat0_offset) / bar_seconds)

    if needed > 0:
        struct_hop = max(1, int(round(bar_seconds / 2.0 * sr)))  # ~half-bar resolution
        chroma = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=struct_hop)
        mfcc = librosa.feature.mfcc(y=y, sr=sr, hop_length=struct_hop, n_mfcc=13)
        T = min(chroma.shape[1], mfcc.shape[1])
        feat = np.vstack([zscore(chroma[:, :T], 1), zscore(mfcc[:, :T], 1)])
        struct_times = librosa.frames_to_time(np.arange(T), sr=sr, hop_length=struct_hop)

        feat_n = feat / (np.linalg.norm(feat, axis=0, keepdims=True) + EPS)
        S = feat_n.T @ feat_n

        sec_per_struct_frame = struct_hop / sr
        k = max(2, int(round(kernel_bars * bar_seconds / sec_per_struct_frame)))
        min_spacing = max(1, int(round(min_section_bars * bar_seconds / sec_per_struct_frame)))
        edge_margin = min_spacing

        novelty = foote_novelty(S, k) if T > 2 * k + 1 else np.array([])
        peaks = (
            greedy_peak_pick(novelty, needed, min_spacing, edge_margin)
            if len(novelty) else []
        )
    else:
        peaks = []

    if needed > 0 and len(peaks) == needed:
        boundary_bars = sorted({int(round((struct_times[i] - beat0_offset) / bar_seconds)) for i in peaks})
        # Monotonicity guard: collapse any collision by nudging forward.
        fixed = []
        for b in boundary_bars:
            if fixed and b <= fixed[-1]:
                b = fixed[-1] + 1
                print(f"[videogen] Warning: two detected boundaries snapped to the same bar "
                      f"— nudged to bar {b}.", file=sys.stderr)
            fixed.append(b)
        if len(fixed) == needed and fixed[-1] < total_bars:
            return [0] + fixed + [total_bars], "novelty"
        print("[videogen] Warning: novelty detection produced degenerate/colliding "
              "boundaries — falling back to lyric-line-count-weighted section split.",
              file=sys.stderr)

    if needed > 0:
        print("[videogen] Warning: novelty detection did not find enough well-spaced "
              "structural boundaries — falling back to lyric-line-count-weighted section "
              "split (still bar-snapped).", file=sys.stderr)
    rough = build_scene_plan(
        table_rows, line_counts, audio_duration, chunk_seconds=audio_duration + 1.0,
        scene_actions={label: "" for label, _ in table_rows},
    )
    fixed = [0]
    for i in range(len(table_rows) - 1):
        boundary_time = rough[i]["end_seconds"]
        b = int(round((boundary_time - beat0_offset) / bar_seconds))
        if b <= fixed[-1]:
            b = fixed[-1] + 1
        fixed.append(b)
    fixed.append(max(total_bars, fixed[-1] + 1))
    return fixed, "lyric_weighted_fallback"


def compute_bar_curves(y: np.ndarray, sr: int, bar_seconds: float, beat0_offset: float,
                        total_bars: int, audio_duration: float) -> list[dict]:
    rms = librosa.feature.rms(y=y, frame_length=CURVE_NFFT, hop_length=CURVE_HOP)[0]
    centroid = librosa.feature.spectral_centroid(
        y=y, sr=sr, n_fft=CURVE_NFFT, hop_length=CURVE_HOP)[0]
    S_mag = np.abs(librosa.stft(y, n_fft=CURVE_NFFT, hop_length=CURVE_HOP))
    freqs = librosa.fft_frequencies(sr=sr, n_fft=CURVE_NFFT)
    vocal_mask = (freqs >= VOCAL_BAND_HZ[0]) & (freqs < VOCAL_BAND_HZ[1])
    bass_mask = (freqs >= SUB_BASS_HZ[0]) & (freqs < SUB_BASS_HZ[1])
    frame_times = librosa.frames_to_time(np.arange(S_mag.shape[1]), sr=sr, hop_length=CURVE_HOP)

    y_h, y_p = librosa.effects.hpss(y)

    bars = []
    for b in range(total_bars):
        bar_start = max(0.0, beat0_offset + b * bar_seconds) if b > 0 else 0.0
        bar_end = min(audio_duration, beat0_offset + (b + 1) * bar_seconds)
        if bar_end <= bar_start:
            bar_end = min(audio_duration, bar_start + bar_seconds)

        frame_mask = (frame_times >= bar_start) & (frame_times < bar_end)
        if frame_mask.any():
            rms_bar = float(np.sqrt(np.mean(rms[frame_mask] ** 2)))
            centroid_bar = float(np.mean(centroid[frame_mask]))
            vocal_energy = float(np.sum(S_mag[np.ix_(vocal_mask, frame_mask)] ** 2))
            bass_energy = float(np.sum(S_mag[np.ix_(bass_mask, frame_mask)] ** 2))
        else:
            rms_bar, centroid_bar, vocal_energy, bass_energy = 0.0, 0.0, 0.0, 0.0
        vocal_band_ratio = vocal_energy / (bass_energy + EPS)

        s0, s1 = int(bar_start * sr), int(bar_end * sr)
        h_rms = float(np.sqrt(np.mean(y_h[s0:s1] ** 2))) if s1 > s0 else 0.0
        p_rms = float(np.sqrt(np.mean(y_p[s0:s1] ** 2))) if s1 > s0 else 0.0
        hp_ratio = (h_rms ** 2) / (p_rms ** 2 + EPS)

        bars.append({
            "bar_index": b, "start_seconds": round(bar_start, 3), "end_seconds": round(bar_end, 3),
            "rms_db": round(20 * math.log10(rms_bar + EPS), 2),
            "spectral_centroid_hz": round(centroid_bar, 1),
            "vocal_band_ratio": round(vocal_band_ratio, 3),
            "harmonic_percussive_ratio": round(hp_ratio, 3),
        })
    return bars


def tier(value: float, all_values: list[float]) -> str:
    lo, hi = np.percentile(all_values, [33.33, 66.67])
    if value <= lo:
        return "low"
    if value >= hi:
        return "high"
    return "medium"


def build_sections(table_rows: list[tuple[str, str]], bar_edges: list[int],
                    bars: list[dict], bar_seconds: float, beat0_offset: float,
                    audio_duration: float) -> list[dict]:
    sections = []
    for i, (label, _beat) in enumerate(table_rows):
        bar_start, bar_end = bar_edges[i], bar_edges[i + 1]
        start_seconds = 0.0 if i == 0 else beat0_offset + bar_start * bar_seconds
        end_seconds = audio_duration if i == len(table_rows) - 1 else beat0_offset + bar_end * bar_seconds
        section_bars = bars[bar_start:bar_end] or [bars[min(bar_start, len(bars) - 1)]]
        means = {
            "rms_db_mean": float(np.mean([b["rms_db"] for b in section_bars])),
            "spectral_centroid_hz_mean": float(np.mean([b["spectral_centroid_hz"] for b in section_bars])),
            "vocal_band_ratio_mean": float(np.mean([b["vocal_band_ratio"] for b in section_bars])),
            "harmonic_percussive_ratio_mean": float(np.mean([b["harmonic_percussive_ratio"] for b in section_bars])),
        }
        sections.append({
            "section_label": label, "bar_start": bar_start, "bar_end": bar_end,
            "start_seconds": round(start_seconds, 2), "end_seconds": round(end_seconds, 2),
            **{k: round(v, 2) for k, v in means.items()},
            "bars": section_bars,
        })

    rms_means = [s["rms_db_mean"] for s in sections]
    vocal_means = [s["vocal_band_ratio_mean"] for s in sections]
    max_vocal_idx = int(np.argmax(vocal_means))
    for i, s in enumerate(sections):
        energy_tier = tier(s["rms_db_mean"], rms_means)
        s["energy_tier"] = energy_tier
        s["delta_frequency_bars"] = DELTA_FREQUENCY_BARS[energy_tier]
        s["ambient_magnitude"] = AMBIENT_MAGNITUDE[energy_tier]
        vocal_tier = tier(s["vocal_band_ratio_mean"], vocal_means)
        s["shot_size_hint"] = "extreme_close" if i == max_vocal_idx else SHOT_SIZE_TIER[vocal_tier]
    return sections


def main() -> int:
    ap = argparse.ArgumentParser(description="Measure a track's audio for Phase 4 scene planning.")
    ap.add_argument("--lyrics", type=Path, required=True, help="Path to the track's LYRICS.md")
    ap.add_argument("--wav", type=Path, required=True, help="Path to the track's master .wav")
    ap.add_argument("--out", type=Path, required=True, help="Where to write audio_analysis.json")
    ap.add_argument("--beats-per-bar", type=int, default=4)
    ap.add_argument("--bpm-hint", type=float, default=None,
                     help="Optional expected BPM — corrects the classic half/double-tempo "
                          "octave error in automatic tempo detection.")
    ap.add_argument("--kernel-bars", type=float, default=8.0,
                     help="Novelty-detection checkerboard kernel width, in bars.")
    ap.add_argument("--min-section-bars", type=float, default=4.0,
                     help="Minimum spacing enforced between two detected boundaries, in bars.")
    args = ap.parse_args()

    if not args.lyrics.exists():
        sys.exit(f"[videogen] LYRICS.md not found: {args.lyrics}")
    if not args.wav.exists():
        sys.exit(f"[videogen] .wav not found: {args.wav}")

    lyrics_text = args.lyrics.read_text(encoding="utf-8")
    import re
    track_name_match = re.match(r"^#\s*(.+)$", lyrics_text.strip())
    track_name = track_name_match.group(1).strip() if track_name_match else args.lyrics.parent.name

    audio_duration = get_audio_duration(args.wav)
    table_rows = parse_narrative_table(lyrics_text)
    line_counts = parse_body_section_line_counts(lyrics_text)

    print(f"[videogen] Loading {args.wav.name} and analyzing...", file=sys.stderr)
    y, sr = librosa.load(str(args.wav), sr=None, mono=True)

    bpm, bar_seconds, beat0_offset = detect_bpm_and_grid(y, sr, args.beats_per_bar, args.bpm_hint)
    total_bars = math.ceil((audio_duration - beat0_offset) / bar_seconds)

    bar_edges, detection_method = detect_section_boundaries(
        y, sr, table_rows, line_counts, audio_duration, bar_seconds, beat0_offset,
        args.kernel_bars, args.min_section_bars,
    )
    total_bars = max(total_bars, bar_edges[-1])

    bars = compute_bar_curves(y, sr, bar_seconds, beat0_offset, total_bars, audio_duration)
    sections = build_sections(table_rows, bar_edges, bars, bar_seconds, beat0_offset, audio_duration)

    result = {
        "track_name": track_name, "lyrics_path": str(args.lyrics), "audio_path": str(args.wav),
        "audio_duration_seconds": round(audio_duration, 2),
        "bpm": round(bpm, 2), "beats_per_bar": args.beats_per_bar,
        "bar_seconds": round(bar_seconds, 4), "beat0_offset_seconds": round(beat0_offset, 3),
        "total_bars": total_bars, "boundary_detection": detection_method,
        "sections": sections,
    }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print(f"[videogen] {track_name}: BPM ~{bpm:.1f}, bar={bar_seconds:.3f}s, {total_bars} bars, "
          f"boundaries={detection_method}")
    header = f"{'section':<22} {'bars':>6} {'rms_db':>8} {'centroid_hz':>12} {'vocal_ratio':>12} {'energy':>8} {'shot':>14} {'ambient':>10}"
    print(header)
    for s in sections:
        print(f"{s['section_label']:<22} {s['bar_end']-s['bar_start']:>6} {s['rms_db_mean']:>8.1f} "
              f"{s['spectral_centroid_hz_mean']:>12.0f} {s['vocal_band_ratio_mean']:>12.2f} "
              f"{s['energy_tier']:>8} {s['shot_size_hint']:>14} {s['ambient_magnitude']:>10}")
    print(f"[videogen] Wrote {args.out}")
    print("[videogen] This is a diagnostic/halt-review artifact for Section 2 of the "
          "music-video-director skill, not a generation step itself.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
