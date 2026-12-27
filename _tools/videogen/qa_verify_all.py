"""
Automated Rule 15 Zero-Overlap Visual QA Frame Extractor:
Extracts test frames across key narrative sections from each Volume 3 video.
"""

import os
import subprocess

BASE_VOL3 = os.path.join("The Statistics Series", "Vol 3 - The Pattern Seekers")
QA_OUT_DIR = os.path.join(BASE_VOL3, "qa_frames_verify")
os.makedirs(QA_OUT_DIR, exist_ok=True)

VIDEOS = [
    ("Track01", os.path.join(BASE_VOL3, "01 - Regression to Mediocrity", "Regression to Mediocrity (Official Video 1080p60) [Web 320kbps].mp4"), [15.0, 50.0, 100.0, 155.0]),
    ("Track02", os.path.join(BASE_VOL3, "02 - The Average Body", "The Average Body (Official Video 1080p60) [Web 320kbps].mp4"), [15.0, 50.0, 100.0, 155.0]),
    ("Track03", os.path.join(BASE_VOL3, "03 - The Lamp and the Graph", "The Lamp and the Graph (Official Video 1080p60) [Web 320kbps].mp4"), [32.0, 60.0, 100.0, 155.0]),
    ("Track04", os.path.join(BASE_VOL3, "04 - The Binary of Being", "The Binary of Being (Official Video 1080p60) [Web 320kbps].mp4"), [15.0, 55.0, 100.0, 150.0]),
    ("Track05", os.path.join(BASE_VOL3, "05 - Fisher's Son-in-Law", "Fisher's Son-in-Law (Official Video 1080p60) [Web 320kbps].mp4"), [15.0, 55.0, 100.0, 148.0]),
    ("Track06", os.path.join(BASE_VOL3, "06 - Your Score", "Your Score (Official Video 1080p60) [Web 320kbps].mp4"), [25.0, 48.0, 104.0, 155.0]),
]


def extract_qa_frames(track_id: int = None):
    targets = [VIDEOS[track_id - 1]] if track_id else VIDEOS
    for name, v_path, times in targets:
        if not os.path.exists(v_path):
            print(f"Video not found yet: {v_path}")
            continue
        print(f"Extracting QA frames for {name} ({v_path})...")
        for t in times:
            out_img = os.path.join(QA_OUT_DIR, f"qa_{name}_t{int(t):03d}.png")
            cmd = [
                "ffmpeg", "-y", "-ss", f"{t:.3f}", "-i", v_path,
                "-frames:v", "1", "-update", "1", out_img
            ]
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"  -> Extracted: {out_img}")


if __name__ == "__main__":
    extract_qa_frames()

