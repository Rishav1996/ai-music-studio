"""Quick 150-frame test of the 1-Million Dot Monochrome Engine with lyrics."""
import os
import sys
import json

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06\python_gpu_engine"
sys.path.insert(0, BASE_DIR)

import render_1m_dot_monochrome_video as r1m

orig_main = r1m.main

def test_main():
    with open(r1m.TELEMETRY_PATH, "r", encoding="utf-8") as f:
        telem = json.load(f)
    f60 = telem["frames_60fps"]
    # Slice 150 frames: from frame 240 (4.0s) to 390 (6.5s)
    for k in f60:
        f60[k] = f60[k][240:390]
    
    # Adjust segments to match local time window so segment 1 is active
    telem["segments"] = [s for s in telem["segments"] if 4.0 <= s["start"] <= 7.0]
    for s in telem["segments"]:
        s["start"] -= 4.0
        s["end"] -= 4.0
        for w in s.get("words", []):
            w["start"] -= 4.0
            w["end"] -= 4.0

    temp_telem = os.path.join(r1m.BASE_DIR, "shared", "temp_1m_test_telem.json")
    with open(temp_telem, "w", encoding="utf-8") as f:
        json.dump(telem, f)

    r1m.TELEMETRY_PATH = temp_telem
    r1m.OUT_MP4 = os.path.join(r1m.OUT_DIR, "test_1m_preview.mp4")

    orig_main()

    if os.path.exists(temp_telem):
        os.remove(temp_telem)

if __name__ == "__main__":
    test_main()
