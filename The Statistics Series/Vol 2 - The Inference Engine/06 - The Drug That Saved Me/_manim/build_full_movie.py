"""Build and render the full Manim animated music video for 'The Drug That Saved Me'.
Renders scenes 1-9 at mandatory 1080p60 (Full HD), concatenates clips, and muxes with The Drug That Saved Me.mp3.
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT_DIR = HERE.parent
SCENES_DIR = HERE / "scenes"
MEDIA_DIR = PROJECT_DIR.parent.parent / "_manim_build" / "the_drug_that_saved_me"
MEDIA_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR = MEDIA_DIR / "videos"
AUDIO_PATH = PROJECT_DIR / "The Drug That Saved Me.mp3"

SCENE_MODULES = [
    ("scene_01_intro.py", "Scene01Intro", 24.50),
    ("scene_02_verse1.py", "Scene02Verse1", 16.00),
    ("scene_03_verse1b.py", "Scene03Verse1B", 15.92),
    ("scene_04_chorus1.py", "Scene04Chorus1", 31.08),
    ("scene_05_verse2a.py", "Scene05Verse2A", 17.00),
    ("scene_06_verse2b.py", "Scene06Verse2B", 16.00),
    ("scene_07_chorus2.py", "Scene07Chorus2", 29.50),
    ("scene_08_bridge.py", "Scene08Bridge", 17.00),
    ("scene_09_outro.py", "Scene09Outro", 14.91),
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


def render_scenes(quality="high", only_scene=None, start_scene=1):
    python_exe = sys.executable
    q_flag = QUALITY_FLAGS.get(quality, "-pqh")

    for i, (script_name, class_name, dur) in enumerate(SCENE_MODULES, 1):
        if only_scene is not None and only_scene != i:
            continue
        if start_scene is not None and i < start_scene:
            print(f"[build] Skipping Scene {i:02d}: {class_name} (already rendered)")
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


def concatenate_and_mux(quality="high", output_name="The Drug That Saved Me (Manim Video).mp4"):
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
        "-metadata:g", 'title=The Drug That Saved Me (Official Manim Math Video)',
        "-metadata:g", 'artist=Rishav Saigal',
        "-metadata:g", 'album_artist=Rishav Saigal',
        "-metadata:g", 'album=The Statistics Series — Vol 2: The Inference Engine',
        "-metadata:g", 'genre=Pop-Rock / Soul / Mathematical',
        "-metadata:g", 'date=2026',
        "-metadata:g", 'copyright=2026 Rishav Saigal. All rights reserved.',
        "-metadata:g", 'comment=Algorhythm Chronicles — Track 06: Sir Austin Bradford Hill & The Randomized Controlled Trial',
    ]

    run_cmd([
        "ffmpeg", "-y",
        "-i", str(silent_video_path),
        "-i", str(AUDIO_PATH),
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "320k",
        "-shortest",
        *metadata_args,
        str(final_output_path)
    ])

    print(f"\n[build] SUCCESS! Master 1080p60 Video rendered and muxed to:")
    print(f"        {final_output_path}")


def main():
    parser = argparse.ArgumentParser(description="Render and build full Manim video for 'The Drug That Saved Me'")
    parser.add_argument("--quality", choices=["low", "medium", "high"], default="high",
                        help="Render quality (default: high = 1080p60)")
    parser.add_argument("--only-scene", type=int, default=None,
                        help="Render only a single scene number (1-9)")
    parser.add_argument("--start-scene", type=int, default=1,
                        help="Start rendering from scene number (default: 1)")
    parser.add_argument("--skip-render", action="store_true",
                        help="Skip scene rendering and jump directly to concat/mux")
    args = parser.parse_args()

    if not args.skip_render:
        render_scenes(quality=args.quality, only_scene=args.only_scene, start_scene=args.start_scene)

    if args.only_scene is None:
        concatenate_and_mux(quality=args.quality)


if __name__ == "__main__":
    main()
