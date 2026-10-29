"""
Extract key QA verification frames across all 8 Acts from the 3 V6 video editions,
and copy them directly to the conversation artifact directory for visual certification.
"""

import os
import shutil
import cv2

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06"
OUT_DIR = os.path.join(BASE_DIR, "outputs_v6_metaphorical_lyric_videos")
QA_DIR = os.path.join(BASE_DIR, "qa_frames_v6")
ARTIFACT_DIR = r"C:\Users\risha\.gemini\antigravity\brain\8e7e0b74-9850-4df8-8e12-b1a2f4b56760"

os.makedirs(QA_DIR, exist_ok=True)

VIDEOS = [
    ("v6_01_Chromatic", "01_FULL_Chromatic_Gold_Emerald_Lyric_Video.mp4"),
    ("v6_02_Monochrome", "02_FULL_Monochrome_Noir_Chiaroscuro_Lyric_Video.mp4"),
    ("v6_03_CrimsonEclipse", "03_FULL_DirectorTheme_Crimson_Eclipse_Lyric_Video.mp4"),
]

TIMESTAMPS = [
    (5.0, "t005_act01_flight_horizon"),
    (13.5, "t013_act01_sanatorium_gloom"),
    (16.8, "t016_act01_survived_kintsugi"),
    (34.0, "t034_act02_biased_scales"),
    (48.0, "t048_act03_sealed_envelopes"),
    (62.0, "t062_act04_chorus_clear_noise"),
    (98.0, "t098_act05_tobacco_war_map"),
    (112.0, "t112_act05_shield_of_evidence"),
    (135.0, "t135_act06_chorus_global_highway"),
    (158.0, "t158_act07_nine_beacons_bridge"),
    (175.0, "t175_act08_outro_stilled_waters"),
]


def main():
    print("Extracting QA verification frames from final V6 videos...")
    extracted_paths = []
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
                local_path = os.path.join(QA_DIR, out_name)
                art_path = os.path.join(ARTIFACT_DIR, out_name)
                cv2.imwrite(local_path, frame)
                shutil.copy2(local_path, art_path)
                extracted_paths.append(art_path)
                print(f"  Extracted: {out_name}")
            else:
                print(f"  FAILED to read frame at {sec}s in {fname}")
        cap.release()

    print(f"\nExtracted {len(extracted_paths)} verification frames successfully.")


if __name__ == "__main__":
    main()

