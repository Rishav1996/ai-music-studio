import json
import os
import glob
from _tools.videogen.lyric_builder import build_segment_plate

tracks = sorted(glob.glob("The Statistics Series/Vol 3 - The Pattern Seekers/*/audio_timeline.json"))
for t in tracks:
    d = json.load(open(t, encoding="utf-8"))
    tname = os.path.basename(os.path.dirname(t))
    wide_segments = []
    for s in d.get("segments", []):
        plate, windows, box = build_segment_plate(s)
        max_line_w = (box[2] * 960.0 - 24.0) * 2.0
        left_margin = (1920.0 - max_line_w) * 0.5
        if left_margin < 80.0 or max_line_w > 1760.0:
            wide_segments.append((left_margin, max_line_w, s.get("text")))
    print(f"{tname}: {len(wide_segments)} wide segments (left_margin < 80px)")
    for ob in wide_segments[:5]:
        print(f"   margin: {ob[0]:.1f}px, width: {ob[1]:.1f}px | text: '{ob[2]}'")
print("Complete.")
