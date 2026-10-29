"""
Extract 5 key metaphorical act QA frames from all 5 V4 videos and copy them to the artifact directory.
Timestamps:
- t04_act1_icarus.png      (t = 4.0s: Act I - Icarus Weightlessness / Golden Clouds & Origami Silk)
- t13_act2_abyss_ember.png (t = 13.5s: Act II - The Abyss, 99 Extinguishing Lanterns & Claustrophobic Frame)
- t16_act3_kintsugi.png    (t = 16.8s: Act III - "I SURVIVED" Kintsugi Molten Gold Supernova)
- t23_act4_cathedral.png   (t = 23.0s: Act IV - Coherent Laser Cathedral of Harp Strings)
- t27_act5_twin_rivers.png (t = 27.5s: Act V - [BEAT DROP] Twin Intertwined Rivers of Light & Cymatic Ocean)
"""

import os
import shutil
import cv2

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06"
OUT_DIR = os.path.join(BASE_DIR, "outputs_v4_metaphor")
QA_DIR = os.path.join(BASE_DIR, "qa_frames_v4")
ARTIFACT_DIR = r"C:\Users\risha\.gemini\antigravity\brain\8e7e0b74-9850-4df8-8e12-b1a2f4b56760"

os.makedirs(QA_DIR, exist_ok=True)

VIDEOS = [
    ("v4_00_MASTER", "00_MASTER_Metaphorical_Music_Video_30s.mp4"),
    ("v4_01_MaxCooper", "01_MaxCooper_GLSL_Raymarched_Cinema_30s.mp4"),
    ("v4_02_RefikAnadol", "02_RefikAnadol_150k_Fluid_Bioluminescence_30s.mp4"),
    ("v4_03_Woodkid", "03_Woodkid_Monolithic_3D_Shader_Odyssey_30s.mp4"),
    ("v4_04_PorterRobinson", "04_PorterRobinson_Painterly_Anamorphic_Poetics_30s.mp4"),
]

TIMESTAMPS = [
    (4.0, "t04_act1_icarus"),
    (13.5, "t13_act2_abyss"),
    (16.8, "t16_act3_kintsugi"),
    (23.0, "t23_act4_cathedral"),
    (27.5, "t27_act5_twin_rivers"),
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

