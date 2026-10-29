"""Phase 3 Audio Transcription & Acoustic Profiling Tool
Uses Faster-Whisper for word/segment timestamps and Librosa for acoustic analytics.
Outputs audio_timeline.json in the target track directory.
"""

from __future__ import annotations

import argparse
import json
import math
import re
from pathlib import Path

import librosa
import numpy as np
from faster_whisper import WhisperModel


def count_syllables(text: str) -> int:
    """Heuristic syllable counter based on vowel groups and silent e."""
    words = re.findall(r"[a-zA-Z]+", text.lower())
    total_syllables = 0
    vowels = "aeiouy"
    for word in words:
        if len(word) <= 3:
            total_syllables += 1
            continue
        word = word.rstrip("e")
        count = 0
        prev_is_vowel = False
        for char in word:
            is_vowel = char in vowels
            if is_vowel and not prev_is_vowel:
                count += 1
            prev_is_vowel = is_vowel
        total_syllables += max(1, count)
    return total_syllables


def analyze_audio_track(audio_path: Path, output_path: Path, model_size: str = "medium", vad_filter: bool = False):
    print(f"Loading audio: {audio_path}")
    y, sr = librosa.load(str(audio_path), sr=None, mono=True)
    duration_sec = float(librosa.get_duration(y=y, sr=sr))
    
    print(f"Duration: {duration_sec:.2f}s @ {sr}Hz")
    
    # Tempo and beat tracking
    tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr)
    tempo_bpm = float(np.asarray(tempo).item())
    total_beats = int(len(beat_frames))
    print(f"Tempo: {tempo_bpm:.2f} BPM, Total Beats: {total_beats}")
    
    # Transcribe with Faster-Whisper
    print(f"Loading Faster-Whisper model ({model_size}) on CPU (int8)...", flush=True)
    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    
    print(f"Transcribing audio with word timestamps (vad_filter={vad_filter})...", flush=True)
    segments_raw, info = model.transcribe(
        str(audio_path),
        beam_size=5,
        word_timestamps=True,
        vad_filter=vad_filter,
    )
    
    segments = []
    seg_id = 1
    
    # Pre-calculate full spectrogram for fast slice querying
    S = np.abs(librosa.stft(y))
    freqs = librosa.fft_frequencies(sr=sr)
    vocal_mask = (freqs >= 300.0) & (freqs <= 3400.0)
    
    for seg in segments_raw:
        seg_start = float(seg.start)
        seg_end = float(seg.end)
        seg_text = seg.text.strip()
        
        words = []
        if seg.words:
            for w in seg.words:
                words.append({
                    "word": w.word,
                    "start": round(float(w.start), 2),
                    "end": round(float(w.end), 2),
                    "probability": round(float(w.probability), 3) if hasattr(w, "probability") and w.probability is not None else 0.95
                })
        
        # Audio slice metrics
        start_sample = int(seg_start * sr)
        end_sample = min(len(y), int(seg_end * sr))
        y_slice = y[start_sample:end_sample]
        
        dur = max(0.01, seg_end - seg_start)
        w_count = len(words) if words else len(seg_text.split())
        wps = round(w_count / dur, 2)
        wpm = round(wps * 60.0, 1)
        syllables = count_syllables(seg_text)
        sps = round(syllables / dur, 2)
        
        if len(y_slice) > 0:
            rms = float(np.mean(librosa.feature.rms(y=y_slice)))
            cent = float(np.mean(librosa.feature.spectral_centroid(y=y_slice, sr=sr)))
            
            # Vocal band ratio
            stft_slice = np.abs(librosa.stft(y_slice))
            total_energy = np.sum(stft_slice) + 1e-9
            vocal_energy = np.sum(stft_slice[vocal_mask, :])
            vocal_ratio = float(vocal_energy / total_energy)
        else:
            rms = 0.0
            cent = 0.0
            vocal_ratio = 0.0
            
        metrics = {
            "duration_sec": round(dur, 2),
            "word_count": w_count,
            "words_per_sec": wps,
            "words_per_min": wpm,
            "syllables_approx": syllables,
            "syllables_per_sec": sps,
            "avg_rms_energy": round(rms, 4),
            "spectral_centroid_hz": round(cent, 1),
            "vocal_band_ratio": round(vocal_ratio, 3)
        }
        
        segments.append({
            "id": seg_id,
            "start": round(seg_start, 2),
            "end": round(seg_end, 2),
            "text": seg_text,
            "words": words,
            "metrics": metrics
        })
        seg_id += 1
        
    timeline_data = {
        "track_info": {
            "audio_path": str(audio_path),
            "duration_sec": round(duration_sec, 2),
            "tempo_bpm": round(tempo_bpm, 2),
            "total_beats": total_beats
        },
        "segments": segments
    }
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(timeline_data, f, indent=2, ensure_ascii=False)
        
    print(f"\n[SUCCESS] Timeline successfully saved to: {output_path}")
    print(f"Extracted {len(segments)} segments across {duration_sec:.2f}s.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transcribe and analyze track audio.")
    parser.add_argument("--audio", type=Path, required=True, help="Path to track MP3/WAV file")
    parser.add_argument("--out", type=Path, required=True, help="Path to output audio_timeline.json")
    parser.add_argument("--model", type=str, default="medium", help="Whisper model size (tiny, base, small, medium, large-v3)")
    parser.add_argument("--vad", action="store_true", help="Enable voice activity detection (VAD). Default is False for music tracks.")
    args = parser.parse_args()
    
    analyze_audio_track(args.audio, args.out, model_size=args.model, vad_filter=args.vad)
