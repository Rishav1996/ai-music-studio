"""Batch Runner for the 8 Native/GPU/Physics/Network Music-Director Videos (03, 05, 06, 07, 08, 09, 10, 12)."""

from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path

SHOOTOUT_DIR = Path(__file__).resolve().parent

SCRIPTS = [
    SHOOTOUT_DIR / "typst_motion_engine" / "render_03_director_typst.py",
    SHOOTOUT_DIR / "python_gpu_engine" / "render_05_director_moderngl.py",
    SHOOTOUT_DIR / "python_gpu_engine" / "render_06_director_steampunk.py",
    SHOOTOUT_DIR / "python_gpu_engine" / "render_07_director_chiaroscuro.py",
    SHOOTOUT_DIR / "python_gpu_engine" / "render_08_director_manim_hologram.py",
    SHOOTOUT_DIR / "python_gpu_engine" / "render_09_director_numba_particles.py",
    SHOOTOUT_DIR / "python_gpu_engine" / "render_10_director_networkx.py",
    SHOOTOUT_DIR / "python_gpu_engine" / "render_12_director_prism.py",
]


def main() -> None:
    t_all = time.time()
    py_exe = sys.executable
    for script in SCRIPTS:
        print(f"\n========================================\n[RUNNING] {script.name}\n========================================", flush=True)
        res = subprocess.run([py_exe, str(script)])
        if res.returncode != 0:
            raise RuntimeError(f"Script failed: {script.name}")
    print(f"\n[ALL 8 NATIVE/GPU DIRECTOR VIDEOS COMPLETE in {time.time() - t_all:.1f}s]", flush=True)


if __name__ == "__main__":
    main()

