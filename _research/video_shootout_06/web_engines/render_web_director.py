"""Render the 4 Web/GPU DOM/WebGL Music-Director Videos (01, 02, 04, 11) at 1080p60."""

from __future__ import annotations

import subprocess
import time
from pathlib import Path

WEB_DIR = Path(__file__).resolve().parent
SHOOTOUT_DIR = WEB_DIR.parent
AUDIO_WAV = SHOOTOUT_DIR / "shared" / "audio_30s.wav"
OUT_DIR = SHOOTOUT_DIR / "outputs_v3_character_mv"

JOBS = [
    ("Director01", "01_MV_Anime_SkyCinema_30s.mp4"),
    ("Director02", "02_MV_ThreeJS_3D_ToonWorld_30s.mp4"),
    ("Director04", "04_MV_GSAP_Kurzgesagt_Cartoon_30s.mp4"),
    ("Director11", "11_MV_Remotion_Flipbook_Doodle_Hero_30s.mp4"),
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for comp_id, out_name in JOBS:
        t0 = time.time()
        silent_mp4 = OUT_DIR / f"_silent_{comp_id}.mp4"
        final_mp4 = OUT_DIR / out_name

        cmd_render = [
            "npx.cmd",
            "remotion",
            "render",
            "src/index.tsx",
            comp_id,
            str(silent_mp4),
            "--concurrency=6",
            "--image-format=jpeg",
            "--jpeg-quality=92",
            "--overwrite",
        ]
        print(f"\n[Remotion] Rendering {comp_id} -> {out_name} ...")
        res = subprocess.run(cmd_render, cwd=str(WEB_DIR))
        if res.returncode != 0:
            raise RuntimeError(f"Remotion render failed for {comp_id}")

        cmd_mux = [
            "ffmpeg",
            "-y",
            "-i",
            str(silent_mp4),
            "-i",
            str(AUDIO_WAV),
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "320k",
            "-shortest",
            str(final_mp4),
        ]
        subprocess.run(cmd_mux, check=True, capture_output=True)
        if silent_mp4.exists():
            silent_mp4.unlink()
        dt = time.time() - t0
        print(f"[DONE] {out_name} in {dt:.1f}s ({1800 / dt:.1f} fps)")


if __name__ == "__main__":
    main()

