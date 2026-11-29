"""
Extracts 60fps acoustic telemetry (RMS, Kick envelope, Snare envelope)
and maps segment word timestamps from audio_timeline.json.
"""

import json
import os
import librosa
import numpy as np
import scipy.ndimage as ndimage

FPS = 60


def normalize_curve(arr: np.ndarray, length: int, p_hi_pct: float = 98.5) -> list[float]:
    x_old = np.linspace(0.0, 1.0, len(arr))
    x_new = np.linspace(0.0, 1.0, length)
    interp = np.interp(x_new, x_old, arr)
    p_hi = max(float(np.percentile(interp, p_hi_pct)), 1e-6)
    p_lo = float(np.percentile(interp, 2.0))
    normed = np.clip((interp - p_lo) / max(p_hi - p_lo, 1e-6), 0.0, 1.0)
    return [round(float(v), 4) for v in normed]


def extract_track_telemetry(audio_path: str, timeline_path: str) -> dict:
    with open(timeline_path, "r", encoding="utf-8") as f:
        timeline = json.load(f)

    duration_sec = float(timeline["track_info"]["duration_sec"])
    total_frames = int(round(duration_sec * FPS))
    print(f"Extracting telemetry: {duration_sec:.2f}s ({total_frames} frames @ {FPS}fps)...")

    y, sr = librosa.load(audio_path, sr=22050, mono=True)
    hop_length = int(sr / FPS)

    rms_raw = librosa.feature.rms(y=y, frame_length=1024, hop_length=hop_length)[0]
    stft = np.abs(librosa.stft(y, n_fft=1024, hop_length=hop_length))
    freqs = librosa.fft_frequencies(sr=sr, n_fft=1024)

    kick_mask = (freqs >= 30) & (freqs <= 125)
    snare_mask = (freqs >= 1200) & (freqs <= 4800)

    kick_raw = np.mean(stft[kick_mask, :], axis=0)
    kick_diff = np.maximum(0.0, np.diff(kick_raw, prepend=kick_raw[0]))
    kick_env_raw = ndimage.gaussian_filter1d(kick_raw * 0.55 + kick_diff * 1.45, sigma=1.2)

    snare_raw = np.mean(stft[snare_mask, :], axis=0)
    snare_diff = np.maximum(0.0, np.diff(snare_raw, prepend=snare_raw[0]))
    snare_env_raw = ndimage.gaussian_filter1d(snare_raw * 0.4 + snare_diff * 1.6, sigma=1.2)

    rms_60 = normalize_curve(rms_raw, total_frames)
    kick_60 = normalize_curve(kick_env_raw, total_frames, 97.5)
    snare_60 = normalize_curve(snare_env_raw, total_frames, 98.0)

    # Clean and validate segments from timeline
    segments = []
    for s in timeline.get("segments", []):
        words = s.get("words", [])
        clean_words = []
        for w in words:
            clean_words.append({
                "word": w.get("word", "").strip(),
                "start": float(w.get("start", s["start"])),
                "end": float(w.get("end", s["end"])),
            })
        seg_obj = {
            "id": s.get("id", len(segments) + 1),
            "start": float(s["start"]),
            "end": float(s["end"]),
            "text": s.get("text", "").strip(),
            "words": clean_words,
        }
        if "is_chorus" in s:
            seg_obj["is_chorus"] = bool(s["is_chorus"])
        if "is_hero" in s:
            seg_obj["is_hero"] = bool(s["is_hero"])
        segments.append(seg_obj)

    return {
        "meta": {
            "audio_path": audio_path,
            "duration_sec": duration_sec,
            "total_frames": total_frames,
            "fps": FPS,
            "tempo_bpm": timeline["track_info"].get("tempo_bpm", 120.0),
        },
        "frames_60fps": {
            "rms": rms_60,
            "kick_env": kick_60,
            "snare_env": snare_60,
        },
        "segments": segments,
    }


if __name__ == "__main__":
    test_audio = r"The Statistics Series/Vol 3 - The Pattern Seekers/01 - Regression to Mediocrity/Regression to Mediocrity.mp3"
    test_tl = r"The Statistics Series/Vol 3 - The Pattern Seekers/01 - Regression to Mediocrity/audio_timeline.json"
    telem = extract_track_telemetry(test_audio, test_tl)
    print("Test extraction success! Total frames:", len(telem["frames_60fps"]["rms"]))

