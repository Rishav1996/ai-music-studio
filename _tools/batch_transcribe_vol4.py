"""Batch transcribe and profile Volume 4 Tracks 03-05 ("The Bayesian Mind").

Generates audio_timeline.json via Faster-Whisper (medium) and Librosa for tracks
03, 04, and 05 (Tracks 01 and 02 already have certified timelines).
"""

import time
from pathlib import Path
from transcribe_and_profile import analyze_audio_track


REPO_ROOT = Path(__file__).resolve().parents[1]
BASE = REPO_ROOT / "The Statistics Series" / "Vol 4 - The Bayesian Mind"

TRACKS = [
    {
        "id": "03",
        "title": "Napoleon's Mathematician",
        "audio": BASE / "03 - Napoleon's Mathematician" / "Napoleon's Mathematician.mp3",
        "out": BASE / "03 - Napoleon's Mathematician" / "audio_timeline.json",
    },
    {
        "id": "04",
        "title": "Solitaire",
        "audio": BASE / "04 - Solitaire" / "Solitaire.mp3",
        "out": BASE / "04 - Solitaire" / "audio_timeline.json",
    },
    {
        "id": "05",
        "title": "Ninety-Eight Years of Being Right",
        "audio": BASE / "05 - Ninety-Eight Years of Being Right" / "Ninety-Eight Years of Being Right.mp3",
        "out": BASE / "05 - Ninety-Eight Years of Being Right" / "audio_timeline.json",
    },
]


def main():
    t0 = time.time()
    for idx, t in enumerate(TRACKS, 1):
        print(f"\n[{idx}/{len(TRACKS)}] Transcribing Track {t['id']}: {t['title']}...", flush=True)
        analyze_audio_track(t["audio"], t["out"], model_size="medium", vad_filter=False)
        print(f"[OK] Saved {t['out']}", flush=True)
    print(f"\n[DONE] Vol 4 Tracks 03-05 transcribed in {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
