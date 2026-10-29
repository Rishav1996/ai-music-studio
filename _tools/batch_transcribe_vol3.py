"""
Batch transcribe and profile all 6 tracks in Volume 3 ("The Pattern Seekers").
Uses Faster-Whisper (medium model) and Librosa to generate audio_timeline.json for each track.
"""

import sys
import time
from pathlib import Path
from transcribe_and_profile import analyze_audio_track

TRACKS = [
    {
        "id": "01",
        "title": "Regression to Mediocrity",
        "audio": Path(r"The Statistics Series/Vol 3 - The Pattern Seekers/01 - Regression to Mediocrity/Regression to Mediocrity.mp3"),
        "out": Path(r"The Statistics Series/Vol 3 - The Pattern Seekers/01 - Regression to Mediocrity/audio_timeline.json"),
    },
    {
        "id": "02",
        "title": "The Average Body",
        "audio": Path(r"The Statistics Series/Vol 3 - The Pattern Seekers/02 - The Average Body/The Average Body.mp3"),
        "out": Path(r"The Statistics Series/Vol 3 - The Pattern Seekers/02 - The Average Body/audio_timeline.json"),
    },
    {
        "id": "03",
        "title": "The Lamp and the Graph",
        "audio": Path(r"The Statistics Series/Vol 3 - The Pattern Seekers/03 - The Lamp and the Graph/The Lamp and the Graph.mp3"),
        "out": Path(r"The Statistics Series/Vol 3 - The Pattern Seekers/03 - The Lamp and the Graph/audio_timeline.json"),
    },
    {
        "id": "04",
        "title": "The Binary of Being",
        "audio": Path(r"The Statistics Series/Vol 3 - The Pattern Seekers/04 - The Binary of Being/The Binary of Being.mp3"),
        "out": Path(r"The Statistics Series/Vol 3 - The Pattern Seekers/04 - The Binary of Being/audio_timeline.json"),
    },
    {
        "id": "05",
        "title": "Fisher's Son-in-Law",
        "audio": Path(r"The Statistics Series/Vol 3 - The Pattern Seekers/05 - Fisher's Son-in-Law/Fisher's Son-in-Law (Acoustic).mp3"),
        "out": Path(r"The Statistics Series/Vol 3 - The Pattern Seekers/05 - Fisher's Son-in-Law/audio_timeline.json"),
    },
    {
        "id": "06",
        "title": "Your Score",
        "audio": Path(r"The Statistics Series/Vol 3 - The Pattern Seekers/06 - Your Score/Your Score.mp3"),
        "out": Path(r"The Statistics Series/Vol 3 - The Pattern Seekers/06 - Your Score/audio_timeline.json"),
    },
]


def main():
    print("=" * 80)
    print("VOLUME 3 ('THE PATTERN SEEKERS') — BATCH AUDIO TRANSCRIPTION & PROFILING")
    print("=" * 80)

    total_t0 = time.time()

    for idx, t in enumerate(TRACKS, 1):
        print(f"\n[{idx}/6] Processing Track {t['id']}: {t['title']}...")
        if not t["audio"].is_file():
            print(f"ERROR: Audio file not found: {t['audio']}")
            sys.exit(1)

        t0 = time.time()
        analyze_audio_track(t["audio"], t["out"], model_size="base.en", vad_filter=False)
        dt = time.time() - t0
        print(f"Finished Track {t['id']} in {dt:.2f}s.")

    total_dt = time.time() - total_t0
    print("\n" + "=" * 80)
    print(f"ALL 6 TRACKS TRANSCRIBED AND PROFILED IN {total_dt:.2f}s ({total_dt/60.0:.2f} min)")
    print("=" * 80)


if __name__ == "__main__":
    main()
