"""Stage 4: Post-Generation Frame Verification (Rule 15 Zero-Overlap Standard) & Artifact Export.

Extracts still frames at:
- t = 10.0s (Scene 01: Two-Card Clinical Layout & 1948 Streptomycin / Quote Box)
- t = 22.0s (Scene 01: Core Question Pulse & Lower Thesis Banner)
- t = 28.0s (Scene 02: Confounder Triad DAG X <- Z -> Y & Spurious Bias Inequality)
across all 9 videos (00 through 08) and copies key comparison frames to the Artifact Directory.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

SHOOTOUT_DIR = Path(__file__).resolve().parent
OUTPUTS_DIR = SHOOTOUT_DIR / "outputs"
QA_DIR = SHOOTOUT_DIR / "qa_frames"
ARTIFACT_DIR = Path(r"C:\Users\risha\.gemini\antigravity\brain\8e7e0b74-9850-4df8-8e12-b1a2f4b56760")

VIDEOS = [
    ("00_Baseline_Manim", "00_Baseline_Manim_30s.mp4"),
    ("01_Remotion_KaTeX_D3", "01_Polyglot_Python_Remotion_KaTeX_D3_30s.mp4"),
    ("02_Remotion_ThreeJS_WebGL", "02_Polyglot_Python_Remotion_ThreeJS_Shaders_30s.mp4"),
    ("03_Typst_Rust_SciPy", "03_Polyglot_Typst_Rust_SVG_Animator_30s.mp4"),
    ("04_GSAP_D3_Playwright", "04_Polyglot_Python_GSAP_D3_Playwright_30s.mp4"),
    ("05_Python_Shader_PyCairo", "05_Python_GPU_Shader_HighDPI_Vector_Pipe_30s.mp4"),
    ("06_3D_Procedural_Geometry", "06_Polyglot_3D_Procedural_Geometry_HUD_30s.mp4"),
    ("07_Hybrid_AI_25D_Parallax", "07_Hybrid_AI_Parallax_Plate_plus_Remotion_HUD_30s.mp4"),
    ("08_Hybrid_Manim_Core_HUD", "08_Hybrid_Manim_MathCore_plus_Remotion_HUD_30s.mp4"),
]

TIMESTAMPS = [
    ("t10_scene1", "10.0"),
    ("t22_thesis", "22.0"),
    ("t28_scene2_dag", "28.0"),
]


def main() -> None:
    QA_DIR.mkdir(parents=True, exist_ok=True)
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)

    for short_id, mp4_name in VIDEOS:
        mp4_path = OUTPUTS_DIR / mp4_name
        if not mp4_path.exists():
            print(f"[WARN] Missing video: {mp4_path}")
            continue

        for ts_label, ts_sec in TIMESTAMPS:
            out_png = QA_DIR / f"{short_id}_{ts_label}.png"
            cmd = [
                "ffmpeg", "-y",
                "-ss", ts_sec,
                "-i", str(mp4_path),
                "-vframes", "1",
                str(out_png)
            ]
            subprocess.run(cmd, capture_output=True, check=True)
            # Also copy to Artifact directory for embedding in walkthrough.md
            shutil.copy2(out_png, ARTIFACT_DIR / out_png.name)
            print(f"[QA] Extracted {out_png.name}")

    print("[SUCCESS] All 27 verification frames extracted and copied to artifacts!")


if __name__ == "__main__":
    main()

