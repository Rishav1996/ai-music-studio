"""
Batch Web Optimizer for Volume 3 Videos:
Transcodes all 6 full 1080p60 master videos to lightweight 320kbps web masters (~240 MB)
using hardware NVENC at 95+ fps.
"""

import argparse
import os
import subprocess
import time

BASE_VOL3 = r"The Statistics Series/Vol 3 - The Pattern Seekers"

VIDEOS = [
    ("Track 01", os.path.join(BASE_VOL3, "01 - Regression to Mediocrity"), "Regression to Mediocrity (Official Video 1080p60).mp4"),
    ("Track 02", os.path.join(BASE_VOL3, "02 - The Average Body"), "The Average Body (Official Video 1080p60).mp4"),
    ("Track 03", os.path.join(BASE_VOL3, "03 - The Lamp and the Graph"), "The Lamp and the Graph (Official Video 1080p60).mp4"),
    ("Track 04", os.path.join(BASE_VOL3, "04 - The Binary of Being"), "The Binary of Being (Official Video 1080p60).mp4"),
    ("Track 05", os.path.join(BASE_VOL3, "05 - Fisher's Son-in-Law"), "Fisher's Son-in-Law (Official Video 1080p60).mp4"),
    ("Track 06", os.path.join(BASE_VOL3, "06 - Your Score"), "Your Score (Official Video 1080p60).mp4"),
]


def optimize(track_filter=None):
    print("=" * 80)
    print("BATCH WEB-OPTIMIZING VOLUME 3 VIDEOS TO ~240 MB (1080p60 @ 8 Mbps)")
    print("=" * 80)
    t_start = time.time()

    to_process = VIDEOS
    if track_filter:
        to_process = [VIDEOS[track_filter - 1]]

    for label, folder, fname in to_process:
        in_path = os.path.join(folder, fname)
        out_fname = fname.replace(".mp4", " [Web 320kbps].mp4")
        out_path = os.path.join(folder, out_fname)

        if not os.path.exists(in_path):
            print(f"Skipping {label}: {in_path} not found.")
            continue

        in_size_mb = os.path.getsize(in_path) / (1024 * 1024)
        print(f"\n[{label}] Compressing {fname} ({in_size_mb:.1f} MB) -> {out_fname}...")
        t0 = time.time()

        cmd = [
            "ffmpeg", "-y",
            "-i", in_path,
            "-c:v", "h264_nvenc",
            "-preset", "p4",
            "-rc:v", "cbr",
            "-b:v", "8M",
            "-maxrate", "8M",
            "-bufsize", "8M",
            "-pix_fmt", "yuv420p",
            "-c:a", "copy",
            out_path
        ]
        res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if res.returncode == 0:
            out_size_mb = os.path.getsize(out_path) / (1024 * 1024)
            dur = time.time() - t0
            reduction = (1.0 - (out_size_mb / in_size_mb)) * 100.0
            print(f"[{label}] SUCCESS in {dur:.1f}s: {in_size_mb:.1f} MB -> {out_size_mb:.1f} MB ({reduction:.1f}% reduction)")
        else:
            print(f"[{label}] FAILED with returncode {res.returncode}")

    total_dur = time.time() - t_start
    print("=" * 80)
    print(f"WEB-OPTIMIZATION COMPLETED IN {total_dur / 60:.2f} MIN ({total_dur:.1f}s)")
    print("=" * 80)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--track", type=int, choices=[1, 2, 3, 4, 5, 6], default=None)
    args = parser.parse_args()
    optimize(args.track)

