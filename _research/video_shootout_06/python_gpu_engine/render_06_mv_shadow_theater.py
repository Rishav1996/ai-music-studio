"""Round 3 — 06_MV_ShadowPuppet_Theater_30s.mp4
Ori / Limbo / Lotte Reiniger Backlit Shadow-Puppet Cinema Music Video (PyCairo + OpenCV Volumetric God-Rays).
- Articulated black silhouette characters with glowing stained-glass eyes, goggles, internal lungs & heart lanterns,
  volumetric god-rays, foreground theatrical archways/foliage, and drifting firefly spores.
- ZERO HUD bars, ZERO subtitle boxes.
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
import time
from pathlib import Path

import cairo
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ENGINE_DIR = Path(__file__).resolve().parent
SHOOTOUT_DIR = ENGINE_DIR.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
OUT_DIR = SHOOTOUT_DIR / "outputs_v3_character_mv"
sys.path.insert(0, str(SHARED_DIR))

from character_world_rig import render_character_world_frame

TELEMETRY_PATH = SHARED_DIR / "director_telemetry_30s.json"
AUDIO_WAV = SHARED_DIR / "audio_30s.wav"
W, H, FPS = 1920, 1080, 60


def draw_shadow_theater_proscenium_and_fireflies(rgba: np.ndarray, shot_id: int, t: float, kick: float) -> np.ndarray:
    """Add backlit Lotte Reiniger proscenium foliage/archway silhouette & glowing firefly lanterns."""
    bgra = rgba[:, :, [2, 1, 0, 3]].copy()
    surface = cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_ARGB32, W, H, W * 4)
    ctx = cairo.Context(surface)

    # Volumetric diagonal god-ray shafts from upper sky
    ctx.save()
    for r_i in range(5):
        rx = 280 + r_i * 340 + math.sin(t * 0.8 + r_i) * 45
        ctx.move_to(rx - 65, 0)
        ctx.line_to(rx + 65, 0)
        ctx.line_to(rx + 240, H)
        ctx.line_to(rx - 140, H)
        ctx.close_path()
        if shot_id in (3, 4):
            ctx.set_source_rgba(1.0, 0.25, 0.42, 0.07 + kick * 0.05)
        else:
            ctx.set_source_rgba(1.0, 0.94, 0.55, 0.08 + kick * 0.06)
        ctx.fill()
    ctx.restore()

    # Drifting Glowing Firefly / Soul Lanterns
    for f_i in range(28):
        fx = ((f_i * 193 + t * (65 + (f_i % 5) * 18)) % (W + 80)) - 40
        fy = ((f_i * 139 - t * (48 + (f_i % 4) * 15)) % (H + 80)) - 40
        rad = 3.5 + (f_i % 3) * 2.0 + kick * 3.5
        ctx.arc(fx, fy, rad, 0, math.pi * 2)
        if shot_id in (3, 4):
            ctx.set_source_rgba(1.0, 0.35, 0.52, 0.78)
        else:
            ctx.set_source_rgba(1.0, 0.95, 0.55, 0.82)
        ctx.fill()

    # Ornate Theatrical Shadow-Play Proscenium Arch Silhouette at Left/Right Edges
    ctx.set_source_rgb(0.02, 0.02, 0.04)
    # Left & Right Gothic Tree / Archway Pillars
    ctx.rectangle(0, 0, 58, H)
    ctx.rectangle(W - 58, 0, 58, H)
    ctx.fill()
    # Top arched canopy
    ctx.move_to(0, 0)
    ctx.line_to(W, 0)
    ctx.line_to(W, 135)
    ctx.curve_to(W * 0.72, 35, W * 0.28, 35, 0, 135)
    ctx.close_path()
    ctx.fill()

    rgba[:] = bgra[:, :, [2, 1, 0, 3]]
    return rgba


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    spec_24 = data["frames_60fps"]["spectrum_24"]

    try:
        font_hero = ImageFont.truetype("C:/Windows/Fonts/georgawab.ttf", 112)
    except Exception:
        try:
            font_hero = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 112)
        except Exception:
            font_hero = ImageFont.load_default()

    try:
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", 46)
    except Exception:
        font_lyric = font_hero

    silent_mp4 = OUT_DIR / "_silent_06_mv.mp4"
    final_mp4 = OUT_DIR / "06_MV_ShadowPuppet_Theater_30s.mp4"

    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{W}x{H}",
        "-pix_fmt", "rgba",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        str(silent_mp4),
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

    for frame in range(1800):
        t = frame / FPS
        kick = float(data["frames_60fps"]["kick_env"][frame])
        snare = float(data["frames_60fps"]["snare_env"][frame])
        rms = float(data["frames_60fps"]["rms"][frame])

        shot = data["shots"][0]
        for s in data["shots"]:
            if s["start_sec"] <= t <= s["end_sec"]:
                shot = s
                break
        s_id = shot["id"]

        rgba = render_character_world_frame(
            shot_id=s_id,
            frame=frame,
            t=t,
            kick=kick,
            snare=snare,
            rms=rms,
            spectrum_24=spec_24,
            theme="shadow_puppet",
            draw_bg=True,
        )
        draw_shadow_theater_proscenium_and_fireflies(rgba, s_id, t, kick)

        active_seg = ""
        for seg in data["segments"]:
            if seg["start"] <= t <= seg["end"]:
                active_seg = seg["text"]
                break

        pil_img = Image.fromarray(rgba)
        draw = ImageDraw.Draw(pil_img)
        if s_id == 5:
            txt = "I SURVIVED."
            bbox = draw.textbbox((0, 0), txt, font=font_hero)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.77 - kick * 14)
            draw.text((tx + 4, ty + 4), txt, font=font_hero, fill=(10, 6, 4, 240))
            draw.text((tx, ty), txt, font=font_hero, fill=(255, 245, 175, 255))
        elif active_seg:
            bbox = draw.textbbox((0, 0), active_seg, font=font_lyric)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.86 - kick * 8)
            for ox, oy in [(-2, 0), (2, 0), (0, -2), (0, 2), (0, 3)]:
                draw.text((tx + ox, ty + oy), active_seg, font=font_lyric, fill=(6, 6, 12, 235))
            draw.text((tx, ty), active_seg, font=font_lyric, fill=(255, 244, 195, 250))

        proc.stdin.write(np.array(pil_img, dtype=np.uint8).tobytes())
        if frame % 300 == 0 and frame > 0:
            print(f"  [06 Shadow Puppet MV] {frame}/1800 frames ({frame / (time.time() - t0):.1f} fps)", flush=True)

    proc.stdin.close()
    proc.wait()

    subprocess.run(
        [
            "ffmpeg", "-y",
            "-i", str(silent_mp4),
            "-i", str(AUDIO_WAV),
            "-c:v", "copy",
            "-c:a", "aac",
            "-b:a", "320k",
            "-shortest",
            str(final_mp4),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    silent_mp4.unlink(missing_ok=True)
    print(f"[DONE] 06_MV_ShadowPuppet_Theater_30s.mp4 rendered in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()

