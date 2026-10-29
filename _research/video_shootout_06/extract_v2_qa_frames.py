"""Extract 48 QA Still Frames across all 12 Music-Director Videos at 4 Narrative Beats."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

SHOOTOUT_DIR = Path(__file__).resolve().parent
OUT_DIR = SHOOTOUT_DIR / "outputs_v2_director"
QA_DIR = SHOOTOUT_DIR / "qa_frames_v2"
ARTIFACT_DIR = Path(r"C:\Users\risha\.gemini\antigravity\brain\8e7e0b74-9850-4df8-8e12-b1a2f4b56760")

VIDEOS = [
    ("01_Anamorphic_Cinema", "01_Director_Remotion_Anamorphic_Cinema_30s.mp4"),
    ("02_ThreeJS_CyberOdyssey", "02_Director_ThreeJS_3D_CyberOdyssey_30s.mp4"),
    ("03_Typst_RoyalSociety", "03_Director_Typst_RoyalSociety_Parchment_30s.mp4"),
    ("04_GSAP_NeoBrutalist", "04_Director_GSAP_NeoBrutalist_PopRock_30s.mp4"),
    ("05_ModernGL_Synthwave", "05_Director_ModernGL_Raymarched_Synthwave_30s.mp4"),
    ("06_Steampunk_Astrolabe", "06_Director_3D_Steampunk_Astrolabe_30s.mp4"),
    ("07_Chiaroscuro_Oil", "07_Director_25D_Chiaroscuro_OilPainting_30s.mp4"),
    ("08_Manim_Hologram", "08_Director_Manim_Hologram_ConcertStage_30s.mp4"),
    ("09_Numba_25k_Particles", "09_Director_Numba_25k_Particle_Flock_30s.mp4"),
    ("10_NetworkX_Constellation", "10_Director_NetworkX_Contagion_Constellation_30s.mp4"),
    ("11_Sketchbook_InkPop", "11_Director_Remotion_Sketchbook_InkPop_30s.mp4"),
    ("12_Chromagram_Prism", "12_Director_Chromagram_Prism_Cymatics_30s.mp4"),
]

TIMESTAMPS = [
    ("t06_biplane", "6.0"),
    ("t11_lungs", "11.5"),
    ("t16_survived", "16.6"),
    ("t27_drop_math", "27.5"),
]


def main() -> None:
    QA_DIR.mkdir(parents=True, exist_ok=True)
    for tag, mp4_name in VIDEOS:
        mp4_path = OUT_DIR / mp4_name
        if not mp4_path.exists():
            print(f"[MISSING] {mp4_name}")
            continue
        for ts_tag, ts_sec in TIMESTAMPS:
            out_png = QA_DIR / f"v2_{tag}_{ts_tag}.png"
            subprocess.run(
                [
                    "ffmpeg", "-y",
                    "-ss", ts_sec,
                    "-i", str(mp4_path),
                    "-frames:v", "1",
                    "-q:v", "2",
                    str(out_png),
                ],
                check=True,
                capture_output=True,
            )
            if ARTIFACT_DIR.exists():
                shutil.copy2(out_png, ARTIFACT_DIR / out_png.name)
        print(f"[EXTRACTED] 4 frames for {mp4_name}")


if __name__ == "__main__":
    main()

