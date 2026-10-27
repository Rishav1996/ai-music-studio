"""Build and render the full Manim animated music video for 'The Brewery Theorem'.
Renders scenes 1-9, concatenates video clips, and muxes with Six Grains.mp3 audio.
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT_DIR = HERE.parent
SCENES_DIR = HERE / "scenes"
OUTPUT_DIR = HERE / "media" / "videos"
AUDIO_PATH = PROJECT_DIR / "Six Grains.mp3"

SCENE_MODULES = [
    ("scene_01_intro.py", "Scene01Intro", 15.07),
    ("scene_02_verse1.py", "Scene02Verse1", 32.39),
    ("scene_03_chorus1.py", "Scene03Chorus1", 22.40),
    ("scene_04_verse2.py", "Scene04Verse2", 24.28),
    ("scene_05_chorus2.py", "Scene05Chorus2", 18.54),
    ("scene_06_verse3_proof.py", "Scene06Verse3Proof", 14.60),
    ("scene_07_chorus3.py", "Scene07Chorus3", 26.24),
    ("scene_08_bridge.py", "Scene08Bridge", 13.96),
    ("scene_09_outro.py", "Scene09Outro", 12.91),
]

QUALITY_FLAGS = {
    "low": "-pql",       # 480p15
    "medium": "-pqm",    # 720p30
    "high": "-pqh",      # 1080p60
}

def run_cmd(cmd, cwd=None):
    print(f"[build] Running: {' '.join(cmd) if isinstance(cmd, list) else cmd}")
    res = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str))
    if res.returncode != 0:
        raise RuntimeError(f"Command failed with exit code {res.returncode}")

def render_scenes(quality="high", only_scene=None):
    python_exe = sys.executable
    q_flag = QUALITY_FLAGS.get(quality, "-pqh")

    rendered_files = []
    
    for i, (script_name, class_name, dur) in enumerate(SCENE_MODULES, 1):
        if only_scene is not None and only_scene != i:
            continue
            
        script_path = SCENES_DIR / script_name
        print(f"\n[build] Rendering Scene {i:02d}: {class_name} ({dur}s)...")
        
        cmd = [python_exe, "-m", "manim", q_flag, str(script_path), class_name, "--media_dir", str(HERE / "media")]
        run_cmd(cmd, cwd=HERE)

def find_rendered_video(class_name, quality="high"):
    res_dir = "1080p60" if quality == "high" else ("720p30" if quality == "medium" else "480p15")
    # Search under media/videos
    pattern = f"**/{res_dir}/{class_name}.mp4"
    matches = list(HERE.glob(f"media/videos/**/{res_dir}/{class_name}.mp4"))
    if matches:
        return matches[0]
    # Fallback search
    any_matches = list(HERE.glob(f"media/videos/**/{class_name}.mp4"))
    if any_matches:
        return any_matches[0]
    raise FileNotFoundError(f"Could not find rendered video for {class_name}")

def concatenate_and_mux(quality="high", output_name="The Brewery Theorem (Manim Video).mp4"):
    print("\n[build] Finding rendered scene clips...")
    clip_paths = []
    for script_name, class_name, _ in SCENE_MODULES:
        clip_p = find_rendered_video(class_name, quality)
        clip_paths.append(clip_p)
        print(f"  Found: {clip_p}")

    # Write FFmpeg concat list
    concat_list_path = HERE / "concat_list.txt"
    with open(concat_list_path, "w", encoding="utf-8") as f:
        for p in clip_paths:
            # Escape backslashes for FFmpeg
            escaped = str(p.resolve()).replace("\\", "/")
            f.write(f"file '{escaped}'\n")

    silent_video_path = HERE / "full_silent_movie.mp4"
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
        "-metadata:g", 'title=The Brewery Theorem (Official Manim Math Video)',
        "-metadata:g", 'artist=Rishav Saigal',
        "-metadata:g", 'author=Rishav Saigal',
        "-metadata:g", 'copyright=2026 Rishav Saigal',
        "-metadata:g", 'genre=Country-Rock / Mathematical Animation',
        "-metadata:g", 'date=2026',
        "-metadata:g", 'encoder=Antigravity Manim Studio',
        "-metadata:g", 'comment=Student\'s t-Distribution mathematical derivation and historical biography of William Sealy Gosset.'
    ]

    run_cmd([
        "ffmpeg", "-y",
        "-i", str(silent_video_path),
        "-i", str(AUDIO_PATH),
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "320k",
        "-pix_fmt", "yuv420p",
        *metadata_args,
        "-shortest",
        str(final_output_path)
    ])

    print(f"\n[build] FULL MANIM MOVIE SUCCESSFULLY BUILT!")
    print(f"[build] Output: {final_output_path}")

def main():
    parser = argparse.ArgumentParser(description="Render and build full Manim video for The Brewery Theorem.")
    parser.add_argument("--quality", choices=["low", "medium", "high"], default="high", help="Render quality (default: high 1080p60)")
    parser.add_argument("--only-scene", type=int, default=None, help="Render only scene index 1-9")
    parser.add_argument("--skip-render", action="store_true", help="Skip rendering, just concat and mux")
    args = parser.parse_args()

    if not args.skip_render:
        render_scenes(quality=args.quality, only_scene=args.only_scene)

    if args.only_scene is None:
        concatenate_and_mux(quality=args.quality)

if __name__ == "__main__":
    main()
