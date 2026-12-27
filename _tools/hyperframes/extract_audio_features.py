"""
Extracts 60fps 5-band FFT envelopes, spectral flux, and strictly monotonic
cumulative phase integrals from an audio file for deterministic WebGL2 shaders.
"""

import json
import sys
from pathlib import Path

import librosa
import numpy as np


def smooth_ar(x: np.ndarray, attack: float = 0.75, release: float = 0.18) -> np.ndarray:
    out = np.zeros_like(x, dtype=np.float64)
    cur = 0.0
    for i, val in enumerate(x):
        if val > cur:
            cur = cur + attack * (val - cur)
        else:
            cur = cur + release * (val - cur)
        out[i] = cur
    return out


def norm_p95(x: np.ndarray) -> np.ndarray:
    p95 = float(np.percentile(x, 95))
    if p95 <= 1e-8:
        return np.zeros_like(x, dtype=np.float64)
    return np.clip(x / p95, 0.0, 1.0)


def main() -> int:
    if len(sys.argv) < 3:
        print("Usage: extract_cinematic_telemetry.py <audio_path> <out_json> [duration_sec] [fps]")
        return 1

    audio_path = Path(sys.argv[1])
    out_json = Path(sys.argv[2])
    duration_sec = float(sys.argv[3]) if len(sys.argv) > 3 else 45.0
    fps = int(sys.argv[4]) if len(sys.argv) > 4 else 60
    n_frames = int(round(duration_sec * fps))

    y, sr = librosa.load(str(audio_path), sr=48000, mono=True, duration=duration_sec)
    n_fft = 2048
    hop = 256
    S = np.abs(librosa.stft(y, n_fft=n_fft, hop_length=hop))
    freqs = librosa.fft_frequencies(sr=sr, n_fft=n_fft)
    stft_times = librosa.frames_to_time(np.arange(S.shape[1]), sr=sr, hop_length=hop)

    def band_energy(f_lo: float, f_hi: float) -> np.ndarray:
        mask = (freqs >= f_lo) & (freqs < f_hi)
        if not np.any(mask):
            return np.zeros(S.shape[1], dtype=np.float64)
        return np.sqrt(np.mean(S[mask, :] ** 2, axis=0))

    raw_rms = librosa.feature.rms(S=S, frame_length=n_fft, hop_length=hop)[0]
    raw_sub = band_energy(20.0, 85.0)
    raw_low_mid = band_energy(85.0, 320.0)
    raw_vocal = band_energy(320.0, 3400.0)
    raw_high = band_energy(3400.0, 12000.0)

    # Half-wave rectified spectral flux for transient hits
    diff = np.diff(S, axis=1, prepend=S[:, :1])
    raw_flux = np.sum(np.maximum(diff, 0.0), axis=0)

    target_times = np.linspace(0.0, duration_sec, n_frames, endpoint=False)

    def resample_env(arr: np.ndarray, atk: float = 0.75, rel: float = 0.18) -> np.ndarray:
        interp = np.interp(target_times, stft_times, arr)
        return smooth_ar(norm_p95(interp), attack=atk, release=rel)

    rms = resample_env(raw_rms, 0.65, 0.20)
    sub_bass = resample_env(raw_sub, 0.85, 0.22)
    low_mid = resample_env(raw_low_mid, 0.65, 0.18)
    vocal_mid = resample_env(raw_vocal, 0.60, 0.20)
    high_shimmer = resample_env(raw_high, 0.80, 0.25)
    flux = resample_env(raw_flux, 0.95, 0.35)

    dt = 1.0 / fps
    phase_world = np.cumsum((0.35 + 2.2 * rms + 1.8 * sub_bass) * dt)
    phase_fast = np.cumsum((0.25 + 3.8 * sub_bass + 1.4 * high_shimmer) * dt)

    def q(arr: np.ndarray, decimals: int = 3) -> list[float]:
        return [round(float(v), decimals) for v in arr]

    payload = {
        "fps": fps,
        "duration": duration_sec,
        "n_frames": n_frames,
        "rms": q(rms),
        "sub_bass": q(sub_bass),
        "low_mid": q(low_mid),
        "vocal_mid": q(vocal_mid),
        "high_shimmer": q(high_shimmer),
        "flux": q(flux),
        "phase_world": q(phase_world, 4),
        "phase_fast": q(phase_fast, 4),
    }

    out_json.write_text(json.dumps(payload), encoding="utf-8")
    print(
        f"Extracted {n_frames} frames @ {fps}fps | "
        f"phase_world: {payload['phase_world'][0]} -> {payload['phase_world'][-1]} | "
        f"phase_fast: {payload['phase_fast'][0]} -> {payload['phase_fast'][-1]}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
