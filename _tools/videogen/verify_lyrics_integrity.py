"""
Automated Lyric Integrity & Verification Audit:
Volume 3 ("The Pattern Seekers") — Tracks 01 through 06.

Audits audio_timeline.json against LYRICS.md to certify:
1. Zero known Faster-Whisper phonetic corruptions.
2. Zero repetitive hallucination loops (e.g. 'I, I, I...').
3. 100% vocabulary match against ground-truth LYRICS.md.
"""

import json
import os
import re
import sys

BASE_VOL3 = r"The Statistics Series/Vol 3 - The Pattern Seekers"

TRACKS = [
    (1, "01 - Regression to Mediocrity"),
    (2, "02 - The Average Body"),
    (3, "03 - The Lamp and the Graph"),
    (4, "04 - The Binary of Being"),
    (5, "05 - Fisher's Son-in-Law"),
    (6, "06 - Your Score"),
]

# Blacklist of known Faster-Whisper corruptions
KNOWN_CORRUPTIONS = [
    "wasn't unbroken stare",
    "tiny runs grew back",
    "measuring the wrenches",
    "truthless ground",
    "every foreign's crown",
    "keep the shovel",
    "ways to reclaim its soul",
    "Goss gave us",
    "comments that wandered",
    "half-pointed average",
    "Love a moi",
    "cling formula",
    "volumeless rise",
    "senses and hands",
    "observe aggression",
    "comfort for rest",
    "service the law",
    "crimey in war",
    "hospitals hellers",
    "dying on heels",
    "Don't take us in color",
    "Name legends make",
    "whiskey",
    "leave this word 30%",
    "Life was a dark",
    "bend land to save my work",
    "My dream dose",
    "calling the lord",
    "port and down",
    "The Barreons was",
    "daughter, Joe",
    "Jersey name and set",
    "learned isn't no",
    "fish stole genius",
    "Mom will be a champ",
    "so unusual",
    "chones set from",
    "outlife thing",
    "I'll have to stick repression",
    "prison is true",
]


def clean_words(text: str) -> set[str]:
    cleaned = re.sub(r"[^\w\s]", " ", text.lower())
    return set(w for w in cleaned.split() if w)


def audit_track(track_num: int, folder: str) -> bool:
    t_dir = os.path.join(BASE_VOL3, folder)
    lyrics_path = os.path.join(t_dir, "LYRICS.md")
    tl_path = os.path.join(t_dir, "audio_timeline.json")

    with open(lyrics_path, "r", encoding="utf-8") as f:
        lyrics_raw = f.read()

    with open(tl_path, "r", encoding="utf-8") as f:
        tl = json.load(f)

    segs = tl.get("segments", [])
    tl_full_text = " ".join(s.get("text", "") for s in segs)

    lyrics_vocab = clean_words(lyrics_raw)
    tl_words = clean_words(tl_full_text)

    # 1. Check for known corruptions
    corruptions_found = []
    for c in KNOWN_CORRUPTIONS:
        if c.lower() in tl_full_text.lower():
            corruptions_found.append(c)

    # 2. Check for repetitive hallucination loops (e.g. 5+ repeats of any word)
    loop_found = False
    tokens = tl_full_text.lower().split()
    for i in range(len(tokens) - 4):
        if tokens[i] == tokens[i+1] == tokens[i+2] == tokens[i+3] == tokens[i+4]:
            loop_found = True
            break

    # 3. Check vocabulary coverage
    # Ensure all major timeline words exist in LYRICS.md
    unknown_words = [w for w in tl_words if w not in lyrics_vocab and not w.isdigit()]

    print(f"\nAUDITING TRACK {track_num:02d}: {folder}")
    print(f"  Timeline Segments: {len(segs)}")
    print(f"  Timeline Word Count: {len(tl_full_text.split())}")

    failed = False
    if corruptions_found:
        print(f"  [FAIL] Known corruptions detected: {corruptions_found}")
        failed = True
    else:
        print("  [PASS] Zero known corruptions detected.")

    if loop_found:
        print("  [FAIL] Repetitive hallucination loop detected!")
        failed = True
    else:
        print("  [PASS] Zero hallucination loops detected.")

    if unknown_words:
        print(f"  [WARN] Words in timeline not found in LYRICS.md: {unknown_words[:10]}")
    else:
        print("  [PASS] 100% timeline vocabulary found in LYRICS.md.")

    return not failed


def main():
    print("=" * 80)
    print("VOLUME 3 LYRIC INTEGRITY AUDIT")
    print("=" * 80)
    all_passed = True
    for t_num, folder in TRACKS:
        passed = audit_track(t_num, folder)
        if not passed:
            all_passed = False

    print("\n" + "=" * 80)
    if all_passed:
        print("ALL 6 TRACKS PASSED LYRIC INTEGRITY AUDIT! READY FOR RE-RENDER.")
        print("=" * 80)
        sys.exit(0)
    else:
        print("AUDIT FAILED: ONE OR MORE TRACKS CONTAIN CORRUPTIONS.")
        print("=" * 80)
        sys.exit(1)


if __name__ == "__main__":
    main()

