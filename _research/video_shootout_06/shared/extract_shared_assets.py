"""Stage 1: Shared 30s Audio, Baseline Video & 60fps Math/Acoustic Preprocessor.

Extracts:
1. shared/audio_30s.wav & shared/audio_30s.mp3 (00:00.00 -> 00:30.00 of "06 - The Drug That Saved Me")
2. outputs/00_Baseline_Manim_30s.mp4 (00:00.00 -> 00:30.00 of "The Drug That Saved Me (Manim Video).mp4")
3. shared/cover_plate.png (Copy of Track 06 cover art)
4. shared/math_audio_30s.json (1,800-frame @ 60fps acoustic envelope, beat grid, word timestamps,
   and exact clinical/causal math data for all 8 candidate video engines).
"""

from __future__ import annotations

import json
import math
import shutil
import subprocess
from pathlib import Path

import librosa
import numpy as np
import scipy.stats as stats

ROOT_DIR = Path(__file__).resolve().parents[3]
TRACK_DIR = ROOT_DIR / "The Statistics Series" / "Vol 2 - The Inference Engine" / "06 - The Drug That Saved Me"
SHOOTOUT_DIR = Path(__file__).resolve().parent.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
OUTPUTS_DIR = SHOOTOUT_DIR / "outputs"

AUDIO_SRC = TRACK_DIR / "The Drug That Saved Me.mp3"
MANIM_VIDEO_SRC = TRACK_DIR / "The Drug That Saved Me (Manim Video).mp4"
COVER_SRC = TRACK_DIR / "The Drug That Saved Me (V1) - Cover.png"
TIMELINE_SRC = TRACK_DIR / "audio_timeline.json"

FPS = 60
DURATION_SEC = 30.0
TOTAL_FRAMES = int(FPS * DURATION_SEC)  # 1800 frames


def run_ffmpeg(args: list[str]) -> None:
    cmd = ["ffmpeg", "-y", *args]
    print(f"[ffmpeg] {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\n{res.stderr}")


def main() -> None:
    SHARED_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Extract 30s audio (WAV & MP3)
    audio_wav = SHARED_DIR / "audio_30s.wav"
    audio_mp3 = SHARED_DIR / "audio_30s.mp3"
    run_ffmpeg(["-ss", "0", "-t", "30", "-i", str(AUDIO_SRC), "-acodec", "pcm_s16le", "-ar", "48000", "-ac", "2", str(audio_wav)])
    run_ffmpeg(["-ss", "0", "-t", "30", "-i", str(AUDIO_SRC), "-c:a", "libmp3lame", "-b:a", "320k", str(audio_mp3)])

    # 2. Extract 30s Baseline Manim video
    baseline_mp4 = OUTPUTS_DIR / "00_Baseline_Manim_30s.mp4"
    run_ffmpeg([
        "-ss", "0", "-t", "30",
        "-i", str(MANIM_VIDEO_SRC),
        "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-c:a", "aac", "-b:a", "320k",
        str(baseline_mp4)
    ])

    # 3. Copy Cover Art plate
    cover_dst = SHARED_DIR / "cover_plate.png"
    shutil.copy2(COVER_SRC, cover_dst)

    # 4. Load audio_timeline.json and compute 60fps acoustic + mathematical curves
    with open(TIMELINE_SRC, "r", encoding="utf-8") as f:
        timeline = json.load(f)

    # Filter segments & words within 0.0 - 30.0s
    segments_30s = []
    words_30s = []
    for seg in timeline["segments"]:
        if seg["start"] >= DURATION_SEC:
            continue
        seg_copy = {
            "id": seg["id"],
            "start": seg["start"],
            "end": min(DURATION_SEC, seg["end"]),
            "text": seg["text"],
            "words": []
        }
        for w in seg.get("words", []):
            if w["start"] < DURATION_SEC:
                w_item = {
                    "word": w["word"].strip(),
                    "start": w["start"],
                    "end": min(DURATION_SEC, w["end"]),
                    "segment_id": seg["id"]
                }
                seg_copy["words"].append(w_item)
                words_30s.append(w_item)
        segments_30s.append(seg_copy)

    # Compute 60fps audio envelope via Librosa
    y, sr = librosa.load(str(audio_wav), sr=22050, mono=True)
    hop_length = int(sr / FPS)  # ~367 samples per frame at 60fps
    rms_raw = librosa.feature.rms(y=y, frame_length=1024, hop_length=hop_length)[0]
    centroid_raw = librosa.feature.spectral_centroid(y=y, sr=sr, n_fft=1024, hop_length=hop_length)[0]

    # Low-frequency (bass/kick) energy for beat-reactive shaders (20Hz - 180Hz)
    stft = np.abs(librosa.stft(y, n_fft=1024, hop_length=hop_length))
    freqs = librosa.fft_frequencies(sr=sr, n_fft=1024)
    bass_mask = (freqs >= 20) & (freqs <= 180)
    mid_mask = (freqs > 180) & (freqs <= 2500)
    high_mask = (freqs > 2500)

    bass_raw = np.mean(stft[bass_mask, :], axis=0)
    mid_raw = np.mean(stft[mid_mask, :], axis=0)
    high_raw = np.mean(stft[high_mask, :], axis=0)

    def normalize_curve(arr: np.ndarray, length: int) -> list[float]:
        x_old = np.linspace(0, 1, len(arr))
        x_new = np.linspace(0, 1, length)
        interp = np.interp(x_new, x_old, arr)
        p95 = max(float(np.percentile(interp, 98)), 1e-6)
        normed = np.clip(interp / p95, 0.0, 1.0)
        return [round(float(v), 4) for v in normed]

    rms_60fps = normalize_curve(rms_raw, TOTAL_FRAMES)
    bass_60fps = normalize_curve(bass_raw, TOTAL_FRAMES)
    mid_60fps = normalize_curve(mid_raw, TOTAL_FRAMES)
    high_60fps = normalize_curve(high_raw, TOTAL_FRAMES)
    centroid_60fps = normalize_curve(centroid_raw, TOTAL_FRAMES)

    # Pre-compute SciPy clinical survival curves & confounding distributions for mathematical plots
    x_grid = np.linspace(-3.5, 3.5, 120)
    # Confounded observational mortality distribution vs Randomized balanced distribution
    pdf_control = stats.norm.pdf(x_grid, loc=-0.45, scale=0.95)
    pdf_treated_confounded = stats.norm.pdf(x_grid, loc=0.55, scale=1.05)
    pdf_treated_rct = stats.norm.pdf(x_grid, loc=-1.15, scale=0.85)

    # Kaplan-Meier style 1948 Streptomycin survival curves (0 to 12 months)
    months = np.linspace(0, 12, 60)
    surv_streptomycin = 0.93 * np.exp(-0.022 * months) + 0.07
    surv_bedrest = 0.73 * np.exp(-0.085 * months) + 0.27 * np.exp(-0.35 * months)

    payload = {
        "meta": {
            "track_title": "The Drug That Saved Me",
            "inventor": "Sir Austin Bradford Hill (1897–1991)",
            "album": "The Statistics Series — Vol 2: The Inference Engine",
            "fps": FPS,
            "duration_sec": DURATION_SEC,
            "total_frames": TOTAL_FRAMES,
            "bpm": timeline["track_info"]["tempo_bpm"],
            "scene_transition_sec": 24.50,
            "scene_transition_frame": int(24.50 * FPS),
        },
        "theme": {
            "bg_dark": "#090d16",
            "bg_card": "#0f172a",
            "text_main": "#f8fafc",
            "text_muted": "#94a3b8",
            "amber_gold": "#f59e0b",
            "streptomycin_cyan": "#06b6d4",
            "clinical_emerald": "#10b981",
            "error_crimson": "#ef4444",
            "violet_causal": "#8b5cf6",
            "slate_border": "#334155",
            "warm_parchment": "#e2d9c8"
        },
        "story_content": {
            "scene_01": {
                "start_sec": 0.0,
                "end_sec": 24.5,
                "header_title": "1916: THE SANITARIUM WARD",
                "header_subtitle": "Austin Bradford Hill & The Crisis of Medical Evidence",
                "badge": "BIOGRAPHICAL PROLOGUE",
                "left_card": {
                    "title": "THE ROYAL FLYING CORPS (1916)",
                    "accent": "#f59e0b",
                    "bullets": [
                        {"text": "Flight Lieutenant in WWI, grounded by severe illness", "color": "#f8fafc"},
                        {"text": "Diagnosed with pulmonary tuberculosis at age 19", "color": "#f8fafc"},
                        {"text": "Confined to bed rest & artificial pneumothorax therapy", "color": "#f8fafc"},
                        {"text": "Prognosis: Physicians gave him less than 1 year to live", "color": "#ef4444"},
                        {"text": "Observed doctors guessing treatments based on prestige", "color": "#94a3b8"}
                    ],
                    "quote": "“In 1916, medicine had opinions, prestige, and hope — but almost no rigorous mathematical proof of efficacy.”"
                },
                "right_card": {
                    "title": "MEDICINE BEFORE STATISTICS",
                    "accent": "#06b6d4",
                    "bullets": [
                        {"text": "1. Anecdotal Authority: Cures claimed by clinical eminence", "color": "#f8fafc"},
                        {"text": "2. Post Hoc Fallacy: Assuming recovery followed treatment", "color": "#f8fafc"},
                        {"text": "3. No Control Groups: Untreated patients never measured", "color": "#ef4444"},
                        {"text": "4. Confounding by Indication: Sicker patients get drugs", "color": "#ef4444"},
                        {"text": "5. Natural Remission: Mild cases recover spontaneously", "color": "#94a3b8"}
                    ],
                    "core_question": "THE CORE QUESTION: How do we isolate the true drug effect τ from patient selection, doctor bias, and natural healing?"
                },
                "thesis_banner": "Surviving through self-study, Austin Bradford Hill mastered Pearson's mathematics to transform human medicine."
            },
            "scene_02": {
                "start_sec": 24.5,
                "end_sec": 30.0,
                "header_title": "THE PATHOLOGY OF SELECTION BIAS",
                "header_subtitle": "Why Observational Medicine Fails: Confounding by Indication",
                "badge": "EPIDEMIOLOGY 101",
                "left_card": {
                    "title": "THE OBSERVATIONAL TRAP",
                    "accent": "#ef4444",
                    "bullets": [
                        {"text": "Physicians allocate drugs based on baseline severity Z", "color": "#f8fafc"},
                        {"text": "Severe patients receive experimental therapy (X = 1)", "color": "#ef4444"},
                        {"text": "Mild patients receive standard bed rest (X = 0)", "color": "#10b981"},
                        {"text": "Flawed Conclusion: Treated group shows higher mortality!", "color": "#ef4444"}
                    ],
                    "formula_latex": r"P(\text{Mortality} \mid X=1) > P(\text{Mortality} \mid X=0)",
                    "formula_caption": "Spurious Bias: Backdoor path X ← Z → Y contaminates correlation."
                },
                "right_card": {
                    "title": "CONFOUNDER TRIAD DAG (OBSERVATIONAL vs RCT)",
                    "accent": "#f59e0b",
                    "nodes": [
                        {"id": "Z", "label": "Z: Baseline Severity", "x": 0.5, "y": 0.22, "color": "#f59e0b"},
                        {"id": "X", "label": "X: Treatment Arm", "x": 0.22, "y": 0.72, "color": "#06b6d4"},
                        {"id": "Y", "label": "Y: Patient Survival", "x": 0.78, "y": 0.72, "color": "#10b981"}
                    ],
                    "edges": [
                        {"from": "Z", "to": "X", "label": "Indication Bias", "color": "#ef4444"},
                        {"from": "Z", "to": "Y", "label": "Prognosis Risk", "color": "#ef4444"},
                        {"from": "X", "to": "Y", "label": "Causal Effect τ?", "color": "#f8fafc"}
                    ]
                },
                "bottom_banner": "Bradford Hill realized: Only randomization P(X=1|Z) = 0.5 severs the backdoor link between doctor preference and patient fate."
            }
        },
        "math_curves": {
            "x_grid": [round(float(v), 3) for v in x_grid],
            "pdf_control": [round(float(v), 4) for v in pdf_control],
            "pdf_treated_confounded": [round(float(v), 4) for v in pdf_treated_confounded],
            "pdf_treated_rct": [round(float(v), 4) for v in pdf_treated_rct],
            "months": [round(float(v), 2) for v in months],
            "surv_streptomycin": [round(float(v), 4) for v in surv_streptomycin],
            "surv_bedrest": [round(float(v), 4) for v in surv_bedrest],
        },
        "segments": segments_30s,
        "words": words_30s,
        "frames_60fps": {
            "rms": rms_60fps,
            "bass": bass_60fps,
            "mid": mid_60fps,
            "high": high_60fps,
            "centroid": centroid_60fps,
        }
    }

    out_json = SHARED_DIR / "math_audio_30s.json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    print(f"[SUCCESS] Stage 1 shared assets generated in {SHARED_DIR} and {baseline_mp4}")


if __name__ == "__main__":
    main()

