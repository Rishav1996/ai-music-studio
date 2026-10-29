"""
Stage 3 (V5 Full-Length Lyric Video Suite):
Extracts QA frames across Acts I-X from all 3 full-length 1080p60 Lyric Videos
(Chromatic, Silver-Nitrate Monochrome, and Crimson Eclipse) and copies them to the artifact directory.
"""

import os
import shutil
import cv2

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06"
OUT_DIR = os.path.join(BASE_DIR, "outputs_v5_full_lyric_videos")
QA_DIR = os.path.join(BASE_DIR, "qa_frames_v5")
ARTIFACT_DIR = r"C:\Users\risha\.gemini\antigravity\brain\8e7e0b74-9850-4df8-8e12-b1a2f4b56760"

os.makedirs(QA_DIR, exist_ok=True)

VIDEOS = [
    ("v5_01_Chromatic", "01_FULL_Chromatic_Gold_Emerald_Lyric_Video.mp4"),
    ("v5_02_Monochrome", "02_FULL_Monochrome_Noir_Chiaroscuro_Lyric_Video.mp4"),
    ("v5_03_CrimsonEclipse", "03_FULL_DirectorTheme_Crimson_Eclipse_Lyric_Video.mp4"),
]

TIMESTAMPS = [
    (5.5,   "t005_act01_icarus"),
    (13.5,  "t013_act02_abyss"),
    (16.6,  "t016_act03_survived"),
    (34.0,  "t034_act04_biased_scales"),
    (48.5,  "t048_act05_octahedral_prism"),
    (62.0,  "t062_act06_chorus_twin_rivers"),
    (112.0, "t112_act07_shield_of_light"),
    (135.0, "t135_act08_celestial_astrolabe"),
    (158.0, "t158_act09_nine_beacons_bridge"),
    (173.0, "t173_act10_outro_stilled_waters"),
]


def main():
    for prefix, fname in VIDEOS:
        vpath = os.path.join(OUT_DIR, fname)
        if not os.path.exists(vpath):
            print(f"MISSING: {vpath}")
            continue
        cap = cv2.VideoCapture(vpath)
        fps = cap.get(cv2.CAP_PROP_FPS) or 60.0
        for sec, label in TIMESTAMPS:
            f_idx = int(sec * fps)
            cap.set(cv2.CAP_PROP_POS_FRAMES, f_idx)
            ok, frame = cap.read()
            if ok:
                out_name = f"{prefix}_{label}.png"
                qa_path = os.path.join(QA_DIR, out_name)
                art_path = os.path.join(ARTIFACT_DIR, out_name)
                cv2.imwrite(qa_path, frame)
                shutil.copy2(qa_path, art_path)
                print(f"Saved {out_name}")
        cap.release()


if __name__ == "__main__":
    main()

