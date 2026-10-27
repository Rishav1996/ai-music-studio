"""Build and render the full Manim animated music video for 'Point Zero Five'.
Renders scenes 1-9 at mandatory 1080p60 (Full HD), concatenates clips, and muxes with Point Zero Five.mp3.
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT_DIR = HERE.parent
SCENES_DIR = HERE / "scenes"
MEDIA_DIR = PROJECT_DIR.parent.parent / "_manim_build" / "point_zero_five"
MEDIA_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR = MEDIA_DIR / "videos"
AUDIO_PATH = PROJECT_DIR / "Point Zero Five.mp3"

SCENE_MODULES = [
    ("scene_01_intro.py", "Scene01Intro", 11.70),
    ("scene_02_verse1.py", "Scene02Verse1", 24.12),
    ("scene_03_verse2.py", "Scene03Verse2", 13.88),
    ("scene_04_chorus1.py", "Scene04Chorus1", 22.16),
    ("scene_05_solo.py", "Scene05Solo", 23.76),
    ("scene_06_verse3_proof.py", "Scene06Verse3Proof", 26.08),
    ("scene_07_chorus2.py", "Scene07Chorus2", 22.32),
    ("scene_08_interlude.py", "Scene08Interlude", 11.50),
    ("scene_09_outro.py", "Scene09Outro", 21.38),
]

QUALITY_FLAGS = {
    "low": "-pql",       # 480p15 (preview only)
    "medium": "-pqm",    # 720p30 (preview only)
    "high": "-pqh",      # 1080p60 (Mandatory 1K Standard)
}


def run_cmd(cmd, cwd=None):
    print(f"[build] Running: {' '.join(cmd) if isinstance(cmd, list) else cmd}")
    res = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str))
    if res.returncode != 0:
        raise RuntimeError(f"Command failed with exit code {res.returncode}")


def render_scenes(quality="high", only_scene=None):
    python_exe = sys.executable
    q_flag = QUALITY_FLAGS.get(quality, "-pqh")

    for i, (script_name, class_name, dur) in enumerate(SCENE_MODULES, 1):
        if only_scene is not None and only_scene != i:
            continue
            
        script_path = SCENES_DIR / script_name
        print(f"\n[build] Rendering Scene {i:02d}: {class_name} ({dur}s)...")
        
        cmd = [python_exe, "-m", "manim", q_flag, str(script_path), class_name, "--media_dir", str(MEDIA_DIR)]
        run_cmd(cmd, cwd=HERE)


def find_rendered_video(class_name, quality="high"):
    res_dir = "1080p60" if quality == "high" else ("720p30" if quality == "medium" else "480p15")
    matches = list(MEDIA_DIR.glob(f"videos/**/{res_dir}/{class_name}.mp4"))
    if matches:
        return matches[0]
    any_matches = list(MEDIA_DIR.glob(f"videos/**/{class_name}.mp4"))
    if any_matches:
        return any_matches[0]
    raise FileNotFoundError(f"Could not find rendered video for {class_name}")


def concatenate_and_mux(quality="high", output_name="Point Zero Five (Manim Video).mp4"):
    print("\n[build] Finding rendered scene clips...")
    clip_paths = []
    for script_name, class_name, _ in SCENE_MODULES:
        clip_p = find_rendered_video(class_name, quality)
        clip_paths.append(clip_p)
        print(f"  Found: {clip_p}")

    concat_list_path = MEDIA_DIR / "concat_list.txt"
    with open(concat_list_path, "w", encoding="utf-8") as f:
        for p in clip_paths:
            escaped = str(p.resolve()).replace("\\", "/")
            f.write(f"file '{escaped}'\n")

    silent_video_path = MEDIA_DIR / "full_silent_movie.mp4"
    print(f"\n[build] Concatenating {len(clip_paths)} scenes -> {silent_video_path}...")
    run_cmd([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0",
        "-i", str(concat_list_path),
        "-c", "copy",
        str(silent_video_path)
    ])

    final_output_path = PROJECT_DIR / output_name
    print(f"\n[build] Muxing audio ({AUDIO_PATH.name}) + video -> {final_output_path}...")
    
    metadata_args = [
        "-metadata:g", 'title=Point Zero Five (Official Manim Math Video)',
        "-metadata:g", 'artist=Rishav Saigal',
        "-metadata:g", 'album_artist=Rishav Saigal',
        "-metadata:g", 'composer=Rishav Saigal',
        "-metadata:g", 'album=The Statistics Series — Vol 2: The Inference Engine',
        "-metadata:g", 'genre=R&B / Neo-Soul / Pop',
        "-metadata:g", 'year=2026',
        "-metadata:g", 'date=2026',
        "-metadata:g", 'copyright=2026 Rishav Saigal',
        "-metadata:g", 'comment=Algorhythm Chronicles | Official Video | https://www.flowmusic.app/song/cc91fc8a-a56f-4889-babd-6095ae8bb517'
    ]

    mux_cmd = [
        "ffmpeg", "-y",
        "-i", str(silent_video_path),
        "-i", str(AUDIO_PATH),
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "320k",
        "-ar", "48000",
        *metadata_args,
        "-shortest",
        str(final_output_path)
    ]
    run_cmd(mux_cmd)
    print(f"\n[SUCCESS] Master Video Created: {final_output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render and build full Manim video for Point Zero Five.")
    parser.add_argument("--quality", choices=["low", "medium", "high"], default="high", help="Render quality (default: high 1080p60)")
    parser.add_argument("--scene", type=int, default=None, help="Render only specific scene number (1-9)")
    parser.add_argument("--mux-only", action="store_true", help="Skip rendering, only concat & mux")
    args = parser.parse_args()

    if not args.mux_only:
        render_scenes(quality=args.quality, only_scene=args.scene)

    if args.scene is None:
        concatenate_and_mux(quality=args.quality)
