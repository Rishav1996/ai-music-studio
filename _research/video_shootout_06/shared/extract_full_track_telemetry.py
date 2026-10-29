"""
Stage 1 (V5 Full-Length Lyric Video Suite):
Extracts full-track (181.91s, 10,915 frames @ 60fps) acoustic envelopes (kick, snare, rms,
low, mid, high) and maps all 47 segments to their exact canonical lines in LYRICS.md
while preserving millisecond word-level timing synchronization.
"""

import json
import os
import librosa
import numpy as np
import scipy.ndimage as ndimage

FPS = 60
BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06"
TRACK_DIR = r"e:\Workspace\AI Music Studio\The Statistics Series\Vol 2 - The Inference Engine\06 - The Drug That Saved Me"
AUDIO_SRC = os.path.join(TRACK_DIR, "The Drug That Saved Me.mp3")
TIMELINE_SRC = os.path.join(TRACK_DIR, "audio_timeline.json")
OUT_JSON = os.path.join(BASE_DIR, "shared", "full_track_telemetry_182s.json")

# Complete 47-segment canonical lyric map from LYRICS.md (eliminates all Whisper phonetic mishearings)
CANONICAL_BY_ID = {
    1: "In 1916, I flew for the Royal Flying Corps.",
    2: "Then tuberculosis took my lungs.",
    3: "The doctors told me I had months to live.",
    4: "I spent years in bed, listening to the coughing in the ward.",
    5: "I survived.",
    6: "And I realized: medicine was guessing.",
    7: "We needed a design to find the truth.",
    8: "I left the Flying Corps with damaged chest,",
    9: "To study Pearson's math and find a better test.",
    10: "In medicine, the doctors picked who got the pill,",
    11: "Unknowing that their bias helped to heal or kill.",
    12: "In forty-eight we drew the randomized design —",
    13: "The streptomycin trial was our landmark line.",
    14: "We sealed the envelopes, we let the numbers choose,",
    15: "So neither doctor nor patient had a clue to lose.",
    16: "We randomize the trial!",
    17: "We clear away the noise!",
    18: "We save a million lives",
    19: "with statistical poise!",
    20: "Out of the dark illness,",
    21: "the pure numbers rise —",
    22: "to bring the truth of healing",
    23: "under open skies!",
    24: "With Richard Doll we turned to face the rising smoke,",
    25: "The lung disease that made a generation choke.",
    26: "We tracked the doctors' habits, gathered up the files,",
    27: "And proved causation spanned across the British Isles.",
    28: "Fisher rose in anger, called our methods blind —",
    29: "He swore a hidden gene was what we'd really find.",
    30: "We held the line of evidence against his name,",
    31: "and proved the cigarette was carrying the blame!",
    32: "We randomize the trial!",
    33: "We clear away the noise!",
    34: "We save a million lives",
    35: "with statistical poise!",
    36: "Out of the dark illness,",
    37: "the pure numbers rise —",
    38: "to bring the truth of healing",
    39: "under open skies!",
    40: "Strength, Consistency, Specificity, Temporality, Gradient,",
    41: "Plausibility, Coherence, Experiment, Analogy — nine principles to move",
    42: "from correlation to clinical proof. Because of them, we know the cigarette kills.",
    43: "Because of them, we know which drugs save.",
    44: "Nineteen ninety-one — I am ninety-three years old.",
    45: "My lungs are tired now.",
    46: "But the trials we designed run in every hospital in the world...",
    47: "and the coughing is stopping.",
}


def normalize_curve(arr: np.ndarray, length: int, p_hi_pct: float = 98.5) -> list[float]:
    x_old = np.linspace(0.0, 1.0, len(arr))
    x_new = np.linspace(0.0, 1.0, length)
    interp = np.interp(x_new, x_old, arr)
    p_hi = max(float(np.percentile(interp, p_hi_pct)), 1e-6)
    p_lo = float(np.percentile(interp, 2.0))
    normed = np.clip((interp - p_lo) / max(p_hi - p_lo, 1e-6), 0.0, 1.0)
    return [round(float(v), 4) for v in normed]


def get_act_info(t: float) -> tuple[int, str, str]:
    if t < 8.0:
        return 1, "ACT I", "1916 · ROYAL FLYING CORPS"
    elif t < 16.2:
        return 2, "ACT II", "THE SILENT WARD · 100 SOULS"
    elif t < 24.5:
        return 3, "ACT III", "SURVIVAL & THE ARCHITECTURE OF TRUTH"
    elif t < 40.5:
        return 4, "ACT IV", "THE BIASED SCALES OF MEDICINE"
    elif t < 56.42:
        return 5, "ACT V", "1948 · THE SEALED ENVELOPES"
    elif t < 87.5:
        return 6, "ACT VI", "WE RANDOMIZE THE TRIAL"
    elif t < 120.5:
        return 7, "ACT VII", "1950 · THROUGH THE RISING SMOKE"
    elif t < 150.0:
        return 8, "ACT VIII", "DOUBLE-BLIND HARMONY"
    elif t < 167.0:
        return 9, "ACT IX", "THE NINE BEACONS OF CAUSATION"
    else:
        return 10, "ACT X", "1991 · THE STILLED WATERS"


def align_canonical_words(canon_text: str, whisper_words: list[dict], seg_start: float, seg_end: float) -> list[dict]:
    c_tokens = [w for w in canon_text.split() if w.strip()]
    n_c = len(c_tokens)
    n_w = len(whisper_words)
    if n_c == 0:
        return []
    out = []
    if n_w == n_c:
        for i, tok in enumerate(c_tokens):
            out.append({
                "word": tok,
                "start": round(float(whisper_words[i]["start"]), 3),
                "end": round(float(whisper_words[i]["end"]), 3),
            })
    elif n_w > 0:
        # Map canonical words proportionally across the Whisper word timing anchors
        for i, tok in enumerate(c_tokens):
            u0 = i / n_c
            u1 = (i + 1) / n_c
            w_i0 = min(n_w - 1, int(u0 * n_w))
            w_i1 = min(n_w - 1, max(w_i0, int(u1 * n_w) - 1))
            s_t = float(whisper_words[w_i0]["start"])
            e_t = max(s_t + 0.08, float(whisper_words[w_i1]["end"]))
            out.append({"word": tok, "start": round(s_t, 3), "end": round(e_t, 3)})
    else:
        dur = max(0.2, seg_end - seg_start)
        for i, tok in enumerate(c_tokens):
            out.append({
                "word": tok,
                "start": round(seg_start + (i / n_c) * dur, 3),
                "end": round(seg_start + ((i + 1) / n_c) * dur, 3),
            })
    return out


def main():
    with open(TIMELINE_SRC, "r", encoding="utf-8") as f:
        timeline = json.load(f)

    duration_sec = float(timeline["track_info"]["duration_sec"])
    total_frames = int(round(duration_sec * FPS))
    print(f"Loading full audio ({duration_sec:.2f}s -> {total_frames} frames @ {FPS}fps)...")

    y, sr = librosa.load(AUDIO_SRC, sr=22050, mono=True)
    hop_length = int(sr / FPS)

    rms_raw = librosa.feature.rms(y=y, frame_length=1024, hop_length=hop_length)[0]
    stft = np.abs(librosa.stft(y, n_fft=1024, hop_length=hop_length))
    freqs = librosa.fft_frequencies(sr=sr, n_fft=1024)

    kick_mask = (freqs >= 30) & (freqs <= 125)
    low_mask = (freqs >= 25) & (freqs <= 200)
    vocal_mask = (freqs >= 280) & (freqs <= 3200)
    snare_mask = (freqs >= 1200) & (freqs <= 4800)
    high_mask = (freqs >= 3000)

    kick_raw = np.mean(stft[kick_mask, :], axis=0)
    kick_diff = np.maximum(0.0, np.diff(kick_raw, prepend=kick_raw[0]))
    kick_env_raw = ndimage.gaussian_filter1d(kick_raw * 0.55 + kick_diff * 1.45, sigma=1.2)

    snare_raw = np.mean(stft[snare_mask, :], axis=0)
    snare_diff = np.maximum(0.0, np.diff(snare_raw, prepend=snare_raw[0]))
    snare_env_raw = ndimage.gaussian_filter1d(snare_raw * 0.4 + snare_diff * 1.6, sigma=1.2)

    low_raw = ndimage.gaussian_filter1d(np.mean(stft[low_mask, :], axis=0), sigma=1.5)
    mid_raw = ndimage.gaussian_filter1d(np.mean(stft[vocal_mask, :], axis=0), sigma=1.5)
    high_raw = ndimage.gaussian_filter1d(np.mean(stft[high_mask, :], axis=0), sigma=1.5)

    rms_60 = normalize_curve(rms_raw, total_frames)
    kick_60 = normalize_curve(kick_env_raw, total_frames, 97.5)
    snare_60 = normalize_curve(snare_env_raw, total_frames, 98.0)
    low_60 = normalize_curve(low_raw, total_frames)
    mid_60 = normalize_curve(mid_raw, total_frames)
    high_60 = normalize_curve(high_raw, total_frames)

    segments_out = []
    for seg in timeline["segments"]:
        sid = int(seg["id"])
        text = CANONICAL_BY_ID.get(sid, seg["text"].strip())
        start_s = round(float(seg["start"]), 3)
        end_s = round(float(seg["end"]), 3)
        act_id, act_roman, act_title = get_act_info(start_s)

        is_chorus = sid in (16, 17, 18, 19, 20, 21, 22, 23, 32, 33, 34, 35, 36, 37, 38, 39)
        if act_id in (1, 2, 3, 10):
            style = "spoken"
        elif act_id == 9:
            style = "bridge_beacon"
        elif is_chorus:
            style = "chorus"
        else:
            style = "verse"

        words_out = align_canonical_words(text, seg.get("words", []), start_s, end_s)

        segments_out.append({
            "id": sid,
            "start": start_s,
            "end": end_s,
            "text": text,
            "act_id": act_id,
            "act_roman": act_roman,
            "act_title": act_title,
            "style": style,
            "words": words_out,
        })

    payload = {
        "meta": {
            "track_title": "The Drug That Saved Me",
            "inventor": "Sir Austin Bradford Hill (1897–1991)",
            "duration_sec": duration_sec,
            "fps": FPS,
            "total_frames": total_frames,
            "bpm": 119.68,
        },
        "frames_60fps": {
            "rms": rms_60,
            "kick_env": kick_60,
            "snare_env": snare_60,
            "low": low_60,
            "mid": mid_60,
            "high": high_60,
        },
        "segments": segments_out,
    }

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(f"Saved {OUT_JSON} with {len(segments_out)} canonical lyric segments.")


if __name__ == "__main__":
    main()
