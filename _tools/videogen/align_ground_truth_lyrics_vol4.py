"""
Ground-Truth Lyrics Alignment & Audio Timeline Regenerator for Volume 4 ("The Bayesian Mind").

Replaces Faster-Whisper phonetic corruptions and non-vocal filler fragments (e.g. "Music")
with verbatim lines from LYRICS.md, preserving acoustic metadata and explicit is_chorus /
is_hero flags for kinetic typography styling.
"""

import json
import os
import re

BASE_VOL4 = r"The Statistics Series/Vol 4 - The Bayesian Mind"

# Each entry: (start_sec, end_sec, canonical_text, is_chorus, is_hero)
TRACK_01_SEGMENTS = [
    (16.80, 20.02, "Candlelight on quiet stone", False, False),
    (20.02, 23.96, "Doubt is knocking at my door", False, False),
    (23.96, 27.94, "Can we trust what we can't see?", False, False),
    (27.94, 31.68, "Or is faith just memory?", False, False),
    (31.68, 37.24, "I don't need the whole truth now", False, False),
    (37.24, 43.02, "Just a way to learn somehow", False, False),
    (43.02, 46.86, "Shift the weight, let the truth break through", True, False),
    (46.86, 50.42, "Old belief meets something new", True, False),
    (50.42, 53.34, "Watch the shadows start to glow", True, False),
    (53.34, 57.34, "Update what you think you know!", True, False),
    (62.34, 64.52, "Update... update...", True, True),
    (64.52, 69.98, "Update... update...", True, False),
    (69.98, 72.20, "Let it glow!", True, True),
    (72.20, 76.08, "One white ball across the felt", False, False),
    (76.08, 79.02, "Tracing where the second fell", False, False),
    (79.02, 84.02, "I wrote down the secret line", False, False),
    (88.34, 93.00, "Locked the pages out of time", False, False),
    (93.00, 96.02, "Not for battles, not for fame", False, False),
    (96.94, 99.48, "Left a spark without a name", False, False),
    (99.48, 102.84, "Shift the weight, let the truth break through", True, False),
    (102.84, 106.42, "Old belief meets something new", True, False),
    (106.42, 109.38, "Watch the shadows start to glow", True, False),
    (109.38, 113.42, "Update what you think you know!", True, False),
    (128.56, 132.62, "Start with what you felt before", False, False),
    (132.62, 136.84, "Add the signal at your door", False, False),
    (136.84, 140.84, "Every step, the picture clears", False, False),
    (140.84, 143.98, "Future minds will lose their fears", False, False),
    (146.36, 150.86, "Shift the weight, let the truth break through", True, False),
    (150.86, 154.54, "Old belief meets something new", True, False),
    (154.54, 156.44, "Watch the shadows start to glow", True, False),
    (156.44, 160.80, "Update what you think you know!", True, False),
    (160.80, 165.02, "In the drawer, the pages wait", False, False),
    (165.02, 169.88, "Tomorrow won't arrive too late", False, False),
]

TRACK_MAP = {
    1: ("01 - What the Minister Didn't Publish", TRACK_01_SEGMENTS),
}


def build_proportional_words(text: str, start: float, end: float) -> list[dict]:
    """Generates character-weighted per-word timestamps inside [start, end]."""
    raw_words = text.split()
    if not raw_words:
        return []

    total_duration = max(0.2, end - start)
    weights = [max(1, len(re.sub(r"[^\w]", "", w))) for w in raw_words]
    total_weight = sum(weights)

    words = []
    curr_t = start
    for w, wt in zip(raw_words, weights):
        w_dur = (wt / total_weight) * total_duration
        words.append({
            "word": w,
            "start": round(curr_t, 3),
            "end": round(curr_t + w_dur, 3),
            "probability": 1.0,
        })
        curr_t += w_dur
    return words


def align_and_update_track(track_num: int):
    folder_name, segments_def = TRACK_MAP[track_num]
    tl_path = os.path.join(BASE_VOL4, folder_name, "audio_timeline.json")

    with open(tl_path, "r", encoding="utf-8") as f:
        tl = json.load(f)

    new_segments = []
    for s_id, (s_start, s_end, s_text, is_chorus, is_hero) in enumerate(segments_def, 1):
        words = build_proportional_words(s_text, s_start, s_end)
        new_segments.append({
            "id": s_id,
            "seek": int(s_start * 100),
            "start": round(s_start, 2),
            "end": round(s_end, 2),
            "text": s_text,
            "is_chorus": bool(is_chorus),
            "is_hero": bool(is_hero),
            "tokens": [],
            "temperature": 0.0,
            "avg_logprob": 0.0,
            "compression_ratio": 1.0,
            "no_speech_prob": 0.0,
            "words": words,
        })

    tl["segments"] = new_segments
    tl["whisper_segments"] = [
        {"id": s["id"], "start": s["start"], "end": s["end"], "text": s["text"]}
        for s in new_segments
    ]

    with open(tl_path, "w", encoding="utf-8") as f:
        json.dump(tl, f, indent=2, ensure_ascii=False)

    assert len(new_segments) == 33
    assert all(s["text"].strip().lower() != "music" and len(s["words"]) > 0 for s in new_segments)
    print(f"[SUCCESS] Track {track_num:02d} ({folder_name}) aligned cleanly: {len(new_segments)} canonical segments.")


def main():
    for track_num in sorted(TRACK_MAP):
        align_and_update_track(track_num)


if __name__ == "__main__":
    main()
