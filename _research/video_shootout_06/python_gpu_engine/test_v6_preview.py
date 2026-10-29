"""Quick 120-frame (2s) test to verify shader compilation and particle execution."""
import os
import sys

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06\python_gpu_engine"
sys.path.insert(0, BASE_DIR)

import render_v6_metaphorical_lyric_videos as v6

# Patch total frames to 120
orig_main = v6.main

def test_main():
    import json
    with open(v6.TELEMETRY_PATH, "r", encoding="utf-8") as f:
        telem = json.load(f)
    f60 = telem["frames_60fps"]
    for k in f60:
        f60[k] = f60[k][:120]
    telem["segments"] = [s for s in telem["segments"] if s["start"] <= 2.5]
    
    # Save temp telem
    temp_telem = os.path.join(v6.BASE_DIR, "shared", "temp_test_telem.json")
    with open(temp_telem, "w", encoding="utf-8") as f:
        json.dump(telem, f)
    
    v6.TELEMETRY_PATH = temp_telem
    v6.OUT_MP4_CHROMATIC = os.path.join(v6.OUT_DIR, "test_chromatic.mp4")
    v6.OUT_MP4_MONOCHROME = os.path.join(v6.OUT_DIR, "test_monochrome.mp4")
    v6.OUT_MP4_CRIMSON = os.path.join(v6.OUT_DIR, "test_crimson.mp4")
    
    orig_main()
    
    if os.path.exists(temp_telem):
        os.remove(temp_telem)

if __name__ == "__main__":
    test_main()

