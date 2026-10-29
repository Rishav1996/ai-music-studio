"""Phase 1: Music-Director Acoustic Telemetry & Visual Metaphor Preprocessor.

Generates:
- shared/director_telemetry_30s.json
- web_engines/src/director_telemetry_30s.json

Includes:
- 1,800 frames (60fps x 30s) of RMS, Bass, Mid, High, Spectral Centroid,
  Harmonic/Percussive energy, Onset transient pulse, and 12-pitch Chromagram.
- 7-Shot Music Director Storyboard State Machine (bound to 119.68 BPM bar grid).
- Procedural geometric primitives (1916 Sopwith biplane wireframe, fractal bronchial
  lung tree, hourglass & ECG waveform, confounding dice/scales -> blueprint grid,
  and Karl Pearson Gaussian / Galton / RCT prism coordinates).
"""

from __future__ import annotations

import json
import math
import shutil
from pathlib import Path

import librosa
import numpy as np
import scipy.stats as stats

SHOOTOUT_DIR = Path(__file__).resolve().parent.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
WEB_SRC_DIR = SHOOTOUT_DIR / "web_engines" / "src"
OUTPUTS_V2_DIR = SHOOTOUT_DIR / "outputs_v2_director"
OUTPUTS_V3_DIR = SHOOTOUT_DIR / "outputs_v3_character_mv"

ROOT_DIR = Path(__file__).resolve().parents[3]
TRACK_DIR = ROOT_DIR / "The Statistics Series" / "Vol 2 - The Inference Engine" / "06 - The Drug That Saved Me"
TIMELINE_SRC = TRACK_DIR / "audio_timeline.json"
AUDIO_WAV = SHARED_DIR / "audio_30s.wav"

FPS = 60
DURATION_SEC = 30.0
TOTAL_FRAMES = int(FPS * DURATION_SEC)  # 1800 frames
BPM = 119.68
BEAT_SEC = 60.0 / BPM        # ~0.5013s
BAR_SEC = 240.0 / BPM        # ~2.0053s


def normalize_curve(arr: np.ndarray, length: int, percentile: float = 98.0) -> list[float]:
    x_old = np.linspace(0.0, 1.0, len(arr))
    x_new = np.linspace(0.0, 1.0, length)
    interp = np.interp(x_new, x_old, arr)
    p_hi = max(float(np.percentile(interp, percentile)), 1e-6)
    p_lo = float(np.percentile(interp, 2.0))
    normed = np.clip((interp - p_lo) / max(p_hi - p_lo, 1e-6), 0.0, 1.0)
    return [round(float(v), 4) for v in normed]


def build_fractal_lungs() -> list[dict]:
    """Generate a symmetric fractal bronchial lung tree (normalized -1..1 coords)."""
    segments: list[dict] = []

    # Trachea (top stem)
    segments.append({"x1": 0.0, "y1": -0.68, "x2": 0.0, "y2": -0.32, "depth": 0, "side": 0})

    def branch(x: float, y: float, angle: float, length: float, depth: int, side: int) -> None:
        if depth > 5:
            return
        x2 = x + math.cos(angle) * length
        y2 = y + math.sin(angle) * length
        segments.append({
            "x1": round(x, 4),
            "y1": round(y, 4),
            "x2": round(x2, 4),
            "y2": round(y2, 4),
            "depth": depth,
            "side": side,
        })
        spread = 0.42 - depth * 0.035
        branch(x2, y2, angle - spread, length * 0.72, depth + 1, side)
        branch(x2, y2, angle + spread, length * 0.72, depth + 1, side)

    # Left and right main bronchi
    branch(0.0, -0.32, math.pi * 0.72, 0.26, 1, -1)
    branch(0.0, -0.32, math.pi * 0.28, 0.26, 1, 1)
    return segments


def build_biplane_wireframe() -> dict:
    """Generate 3D/2D wireframe lines for a 1916 Royal Flying Corps Sopwith biplane."""
    lines = [
        # Upper wing (swept span)
        [-0.85, -0.18, 0.12, 0.85, -0.18, 0.12],
        [-0.85, -0.06, -0.08, 0.85, -0.06, -0.08],
        [-0.85, -0.18, 0.12, -0.85, -0.06, -0.08],
        [0.85, -0.18, 0.12, 0.85, -0.06, -0.08],
        # Lower wing
        [-0.78, 0.16, 0.10, 0.78, 0.16, 0.10],
        [-0.78, 0.26, -0.10, 0.78, 0.26, -0.10],
        [-0.78, 0.16, 0.10, -0.78, 0.26, -0.10],
        [0.78, 0.16, 0.10, 0.78, 0.26, -0.10],
        # Wing struts
        [-0.55, -0.18, 0.10, -0.55, 0.16, 0.10],
        [0.55, -0.18, 0.10, 0.55, 0.16, 0.10],
        [-0.22, -0.18, 0.10, -0.22, 0.16, 0.10],
        [0.22, -0.18, 0.10, 0.22, 0.16, 0.10],
        # Cross rigging X-wires
        [-0.55, -0.18, 0.10, -0.22, 0.16, 0.10],
        [-0.55, 0.16, 0.10, -0.22, -0.18, 0.10],
        [0.22, -0.18, 0.10, 0.55, 0.16, 0.10],
        [0.22, 0.16, 0.10, 0.55, -0.18, 0.10],
        # Fuselage body
        [0.0, 0.02, 0.38, 0.0, 0.04, -0.75],
        [-0.11, -0.03, 0.32, 0.0, 0.02, -0.75],
        [0.11, -0.03, 0.32, 0.0, 0.02, -0.75],
        [-0.11, 0.12, 0.32, 0.0, 0.08, -0.75],
        [0.11, 0.12, 0.32, 0.0, 0.08, -0.75],
        # Tail fin & stabilizer
        [0.0, 0.02, -0.75, 0.0, -0.22, -0.82],
        [-0.28, 0.04, -0.72, 0.28, 0.04, -0.72],
        # Landing gear struts
        [-0.14, 0.12, 0.22, -0.18, 0.36, 0.26],
        [0.14, 0.12, 0.22, 0.18, 0.36, 0.26],
        [-0.18, 0.36, 0.26, 0.18, 0.36, 0.26],
    ]
    return {"lines": lines}


def main() -> None:
    SHARED_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUTS_V2_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUTS_V3_DIR.mkdir(parents=True, exist_ok=True)

    # Copy baseline 00 video into outputs_v2_director and outputs_v3_character_mv for easy reference
    old_baseline = SHOOTOUT_DIR / "outputs" / "00_Baseline_Manim_30s.mp4"
    if old_baseline.exists():
        shutil.copy2(old_baseline, OUTPUTS_V2_DIR / "00_Baseline_Manim_30s.mp4")
        shutil.copy2(old_baseline, OUTPUTS_V3_DIR / "00_Baseline_Manim_30s.mp4")

    with open(TIMELINE_SRC, "r", encoding="utf-8") as f:
        timeline = json.load(f)

    # Extract segments & words in 0..30s
    segments_30s = []
    words_30s = []
    for seg in timeline["segments"]:
        if seg["start"] >= DURATION_SEC:
            continue
        seg_copy = {
            "id": seg["id"],
            "start": round(float(seg["start"]), 3),
            "end": round(min(DURATION_SEC, float(seg["end"])), 3),
            "text": seg["text"].strip(),
            "metrics": seg.get("metrics", {}),
            "words": [],
        }
        # Fix Whisper transcription typos in segments
        seg_copy["text"] = (
            seg_copy["text"]
            .replace("coffin and the war", "coughing in the ward")
            .replace("damaged chests", "damaged chest,")
        )
        if seg["id"] == 2 and seg_copy["text"].startswith("The tuberculosis"):
            seg_copy["text"] = "Then tuberculosis took my lungs."
        for w in seg.get("words", []):
            if w["start"] < DURATION_SEC:
                word_txt = w["word"].strip()
                if seg["id"] == 4 and word_txt.lower() == "coffin":
                    word_txt = "coughing"
                elif seg["id"] == 4 and word_txt.lower() == "and":
                    word_txt = "in"
                elif seg["id"] == 4 and word_txt.lower().startswith("war"):
                    word_txt = "ward."
                elif seg["id"] == 2 and word_txt == "The" and w["start"] < 8.3:
                    word_txt = "Then"
                elif seg["id"] == 8 and word_txt.lower() == "chests":
                    word_txt = "chest,"
                w_item = {
                    "word": word_txt,
                    "start": round(float(w["start"]), 3),
                    "end": round(min(DURATION_SEC, float(w["end"])), 3),
                    "segment_id": seg["id"],
                }
                seg_copy["words"].append(w_item)
                words_30s.append(w_item)
        segments_30s.append(seg_copy)

    # Load audio and compute rich acoustic telemetry
    y, sr = librosa.load(str(AUDIO_WAV), sr=22050, mono=True)
    hop_length = int(sr / FPS)  # ~367 samples

    rms_raw = librosa.feature.rms(y=y, frame_length=1024, hop_length=hop_length)[0]
    centroid_raw = librosa.feature.spectral_centroid(y=y, sr=sr, n_fft=1024, hop_length=hop_length)[0]

    # Harmonic / Percussive source separation
    y_harm, y_perc = librosa.effects.hpss(y)
    harm_rms = librosa.feature.rms(y=y_harm, frame_length=1024, hop_length=hop_length)[0]
    perc_rms = librosa.feature.rms(y=y_perc, frame_length=1024, hop_length=hop_length)[0]

    # Onset strength envelope
    onset_env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop_length)

    # STFT frequency bands
    stft = np.abs(librosa.stft(y, n_fft=1024, hop_length=hop_length))
    freqs = librosa.fft_frequencies(sr=sr, n_fft=1024)
    bass_raw = np.mean(stft[(freqs >= 20) & (freqs <= 160), :], axis=0)
    mid_raw = np.mean(stft[(freqs > 160) & (freqs <= 2400), :], axis=0)
    high_raw = np.mean(stft[freqs > 2400, :], axis=0)

    # 12-pitch-class Chromagram (C, C#, D, ..., B)
    chroma_raw = librosa.feature.chroma_stft(y=y_harm, sr=sr, n_fft=1024, hop_length=hop_length)
    chroma_12 = [normalize_curve(chroma_raw[i], TOTAL_FRAMES, 96.0) for i in range(12)]

    rms_60 = normalize_curve(rms_raw, TOTAL_FRAMES)
    bass_60 = normalize_curve(bass_raw, TOTAL_FRAMES)
    mid_60 = normalize_curve(mid_raw, TOTAL_FRAMES)
    high_60 = normalize_curve(high_raw, TOTAL_FRAMES)
    centroid_60 = normalize_curve(centroid_raw, TOTAL_FRAMES)
    harm_60 = normalize_curve(harm_rms, TOTAL_FRAMES)
    perc_60 = normalize_curve(perc_rms, TOTAL_FRAMES)
    onset_60 = normalize_curve(onset_env, TOTAL_FRAMES, 97.0)

    # 24-band log-spaced Mel/FFT spectrum for synesthetic world ripples & equalizers
    mel_spec = librosa.feature.melspectrogram(y=y, sr=sr, n_fft=1024, hop_length=hop_length, n_mels=24, fmin=30, fmax=8000)
    mel_db = librosa.power_to_db(mel_spec, ref=np.max)
    spectrum_24 = [normalize_curve(mel_db[b], TOTAL_FRAMES, 96.0) for b in range(24)]

    # Beat-phase, Bar-phase, Kick-punch envelope, and Snare-flash envelope (119.68 BPM)
    beat_phase_60 = []
    bar_phase_60 = []
    kick_env_60 = []
    snare_env_60 = []
    for f_idx in range(TOTAL_FRAMES):
        t_sec = f_idx / FPS
        bp = (t_sec / BEAT_SEC) % 1.0
        brp = (t_sec / BAR_SEC) % 1.0
        beat_phase_60.append(round(bp, 4))
        bar_phase_60.append(round(brp, 4))
        # Exponential kick decay on every beat modulated by bass + onset
        beat_pulse = math.exp(-5.2 * bp)
        drop_mult = 1.25 if t_sec >= 24.45 else 0.85
        k_val = min(1.0, beat_pulse * (0.42 + 0.58 * bass_60[f_idx]) * drop_mult + onset_60[f_idx] * 0.25)
        s_val = min(1.0, onset_60[f_idx] * 0.65 + perc_60[f_idx] * 0.45)
        kick_env_60.append(round(k_val, 4))
        snare_env_60.append(round(s_val, 4))

    # Define the 7 Music Director Shots
    shots = [
        {
            "id": 1,
            "start_sec": 0.00,
            "end_sec": 4.26,
            "bars": "Bars 1–2",
            "title": "DAWN HORIZON & AVIATION PULSE",
            "subtitle": "1916 · Royal Flying Corps Prologue",
            "shot_size": "WIDE_ESTABLISHING",
            "metaphor": "PROPELLER_COMPASS",
            "lyric_hero": "1916 · ROYAL FLYING CORPS",
            "math_badge": "f₀ = 119.68 BPM · Δt = 2.005s/bar",
            "math_latex": r"\omega_0 = \frac{2\pi \cdot \text{BPM}}{60} \approx 12.53\,\text{rad/s}",
            "vocal_ratio": 0.25,
            "centroid_hz": 2400.0,
            "mood_palette": ["#f59e0b", "#38bdf8", "#0f172a"],
        },
        {
            "id": 2,
            "start_sec": 4.26,
            "end_sec": 8.04,
            "bars": "Bars 3–4",
            "title": "ABOVE THE CLOUDS",
            "subtitle": "Flight Lt. Austin Bradford Hill · WWI Aerial Reconnaissance",
            "shot_size": "MEDIUM_AERIAL_TRACKING",
            "metaphor": "BIPLANE_ALTIMETER",
            "lyric_hero": "IN 1916, I FLEW FOR THE ROYAL FLYING CORPS",
            "math_badge": "ALTITUDE h(t) = 12,400 FT · CENTROID 3258 Hz",
            "math_latex": r"\vec{F}_{\text{lift}} = \frac{1}{2}\rho v^2 S C_L \quad (t = 1916)",
            "vocal_ratio": 0.494,
            "centroid_hz": 3257.7,
            "mood_palette": ["#fbbf24", "#60a5fa", "#1e293b"],
        },
        {
            "id": 3,
            "start_sec": 8.04,
            "end_sec": 13.00,
            "bars": "Bars 5–6",
            "title": "THE BRONCHIAL FRACTURE",
            "subtitle": "Pulmonary Tuberculosis & The Six-Month Prognosis",
            "shot_size": "CLOSE_UP_XRAY",
            "metaphor": "BRONCHIAL_LUNGS_HOURGLASS",
            "lyric_hero": "TUBERCULOSIS TOOK MY LUNGS — MONTHS TO LIVE",
            "math_badge": "SURVIVAL HAZARD h(t) · E[T] < 1 YEAR",
            "math_latex": r"S(t) = \exp\!\left(-\int_0^t \lambda(u)\,du\right) \to 0",
            "vocal_ratio": 0.557,
            "centroid_hz": 2913.7,
            "mood_palette": ["#ef4444", "#06b6d4", "#090d16"],
        },
        {
            "id": 4,
            "start_sec": 13.00,
            "end_sec": 16.20,
            "bars": "Bars 7–8",
            "title": "SHADOWS OF THE WARD",
            "subtitle": "Years in Bed · Acoustic Shockwaves of Contagion",
            "shot_size": "CHIAROSCURO_WARD",
            "metaphor": "RAIN_WARD_SHOCKWAVE",
            "lyric_hero": "YEARS IN BED · LISTENING TO THE COUGHING IN THE WARD",
            "math_badge": "WARD TRANSMISSION PROCESS N(t)",
            "math_latex": r"dI_t = \beta S_t I_t\,dt - \gamma I_t\,dt + \sigma\,dW_t",
            "vocal_ratio": 0.538,
            "centroid_hz": 2861.7,
            "mood_palette": ["#64748b", "#f43f5e", "#020617"],
        },
        {
            "id": 5,
            "start_sec": 16.20,
            "end_sec": 17.90,
            "bars": "Bar 9",
            "title": "THE SURVIVOR'S SUNBURST",
            "subtitle": "Defying the Mortality Curve · Spectral Peak 4347 Hz",
            "shot_size": "MACRO_HERO_IMPACT",
            "metaphor": "GOLDEN_SUNBURST_ECG",
            "lyric_hero": "I SURVIVED.",
            "math_badge": "CENTROID PEAK 4347 Hz · REMISSION OUTLIER",
            "math_latex": r"P(T > t_{\text{ward}} \mid \text{Pneumothorax}) > 0",
            "vocal_ratio": 0.436,
            "centroid_hz": 4347.3,
            "mood_palette": ["#fde047", "#f59e0b", "#10b981"],
        },
        {
            "id": 6,
            "start_sec": 17.90,
            "end_sec": 24.50,
            "bars": "Bars 10–12",
            "title": "FROM GUESSING TO GOLDEN BLUEPRINT",
            "subtitle": "Confounding Chaos vs. The Architecture of Truth",
            "shot_size": "EXTREME_MACRO_BLUEPRINT",
            "metaphor": "DICE_SCALES_TO_SEALED_ENVELOPE",
            "lyric_hero": "MEDICINE WAS GUESSING → WE NEEDED A DESIGN TO FIND THE TRUTH",
            "math_badge": "VOCAL RATIO PEAK 0.693 · CONFOUNDER Z → {X, Y}",
            "math_latex": r"P(Y \mid X) \neq P(Y \mid \text{do}(X)) \quad [X \leftarrow Z \to Y]",
            "vocal_ratio": 0.693,
            "centroid_hz": 1964.7,
            "mood_palette": ["#a855f7", "#f59e0b", "#06b6d4"],
        },
        {
            "id": 7,
            "start_sec": 24.50,
            "end_sec": 30.00,
            "bars": "Bars 13–15 [BEAT DROP]",
            "title": "PEARSON'S MATH & THE RANDOMIZATION PRISM",
            "subtitle": "1948 MRC Streptomycin Trial · Severing Selection Bias",
            "shot_size": "WIDE_KINETIC_FLYTHROUGH",
            "metaphor": "PEARSON_GALTON_RCT_PRISM",
            "lyric_hero": "LEFT THE FLYING CORPS WITH DAMAGED CHEST → STUDY PEARSON'S MATH!",
            "math_badge": "R ⊥ Z · RANDOMIZATION SEVERS BACKDOOR BIAS",
            "math_latex": r"\hat{\tau}_{\text{RCT}} = \mathbb{E}[Y \mid X=1] - \mathbb{E}[Y \mid X=0] = \mathbb{E}[Y(1) - Y(0)]",
            "vocal_ratio": 0.354,
            "centroid_hz": 3956.9,
            "mood_palette": ["#10b981", "#06b6d4", "#f59e0b"],
        },
    ]

    # Pre-compute mathematical curves
    x_grid = np.linspace(-3.5, 3.5, 120)
    pdf_control = stats.norm.pdf(x_grid, loc=-0.55, scale=0.90)
    pdf_confounded = stats.norm.pdf(x_grid, loc=0.65, scale=1.05)
    pdf_rct_treated = stats.norm.pdf(x_grid, loc=-1.25, scale=0.80)

    months = np.linspace(0, 12, 60)
    surv_strepto = 0.93 * np.exp(-0.022 * months) + 0.07
    surv_control = 0.73 * np.exp(-0.085 * months) + 0.27 * np.exp(-0.35 * months)

    payload = {
        "meta": {
            "track_title": "The Drug That Saved Me",
            "inventor": "Sir Austin Bradford Hill (1897–1991)",
            "album": "The Statistics Series — Vol 2: The Inference Engine",
            "fps": FPS,
            "duration_sec": DURATION_SEC,
            "total_frames": TOTAL_FRAMES,
            "bpm": BPM,
            "beat_sec": round(BEAT_SEC, 4),
            "bar_sec": round(BAR_SEC, 4),
            "drop_sec": 24.50,
            "drop_frame": int(24.50 * FPS),
        },
        "shots": shots,
        "segments": segments_30s,
        "words": words_30s,
        "geometry": {
            "biplane": build_biplane_wireframe(),
            "lungs": build_fractal_lungs(),
            "x_grid": [round(float(v), 3) for v in x_grid],
            "pdf_control": [round(float(v), 4) for v in pdf_control],
            "pdf_confounded": [round(float(v), 4) for v in pdf_confounded],
            "pdf_rct_treated": [round(float(v), 4) for v in pdf_rct_treated],
            "months": [round(float(v), 2) for v in months],
            "surv_strepto": [round(float(v), 4) for v in surv_strepto],
            "surv_control": [round(float(v), 4) for v in surv_control],
        },
        "frames_60fps": {
            "rms": rms_60,
            "bass": bass_60,
            "mid": mid_60,
            "high": high_60,
            "centroid": centroid_60,
            "harmonic": harm_60,
            "percussive": perc_60,
            "onset": onset_60,
            "chroma": chroma_12,
            "spectrum_24": spectrum_24,
            "beat_phase": beat_phase_60,
            "bar_phase": bar_phase_60,
            "kick_env": kick_env_60,
            "snare_env": snare_env_60,
        },
    }

    out_shared = SHARED_DIR / "director_telemetry_30s.json"
    with open(out_shared, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    if WEB_SRC_DIR.exists():
        shutil.copy2(out_shared, WEB_SRC_DIR / "director_telemetry_30s.json")

    print(f"[SUCCESS] Director telemetry written to {out_shared} ({out_shared.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()

