"""Round 3 — 12_MV_PixelArt_HD2D_Odyssey_30s.mp4
Octopath Traveler HD-2D / Daft Punk Retro-Modern Pixel-Cinema Music Video (Librosa 12-Tone Chromagram + OpenCV HD-2D Water Reflections & Bokeh).
- Quantizes the articulated character & world into crisp 16-bit Pixel-Art Sprite Graphics (320x180 nearest-neighbor),
- Renders a 12-Tone Chromagram Aurora Sky (C through B pitch classes),
- Adds animated 3D Water Reflections in the foreground lake and HD-2D Tilt-Shift Optical Bloom!
- ZERO HUD bars, ZERO subtitle boxes.
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
import time
from pathlib import Path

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
PW, PH = 320, 180  # Authentic 16:9 16-bit pixel-art resolution


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    spec_24 = data["frames_60fps"]["spectrum_24"]
    chroma_12 = data["frames_60fps"]["chroma"]

    try:
        font_hero = ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", 104)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", 42)
    except Exception:
        font_hero = ImageFont.load_default()
        font_lyric = font_hero

    silent_mp4 = OUT_DIR / "_silent_12_mv.mp4"
    final_mp4 = OUT_DIR / "12_MV_PixelArt_HD2D_Odyssey_30s.mp4"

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

    # Precompute water ripple X-coordinates
    water_h = 200
    yy_w, xx_w = np.mgrid[0:water_h, 0:W].astype(np.float32)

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

        # Render full scene then quantize to 320x180 16-bit Pixel Art with Nearest-Neighbor upscaling!
        rgba = render_character_world_frame(
            shot_id=s_id,
            frame=frame,
            t=t,
            kick=kick,
            snare=snare,
            rms=rms,
            spectrum_24=spec_24,
            theme="pixel_hd2d",
            draw_bg=True,
        )
        rgb = rgba[:, :, :3]

        # Add 12-Tone Chromagram Aurora Pillars in Upper Sky before pixelation
        col_w = W // 12
        for c_idx in range(12):
            c_val = float(chroma_12[c_idx][frame])
            bar_h = int(c_val * 220 + kick * 45)
            x0 = c_idx * col_w + 18
            x1 = (c_idx + 1) * col_w - 18
            hue_r = int(120 + 115 * math.sin(c_idx * 0.52))
            hue_g = int(140 + 110 * math.sin(c_idx * 0.52 + 2.1))
            hue_b = int(150 + 100 * math.sin(c_idx * 0.52 + 4.2))
            rgb[0:bar_h, x0:x1, 0] = np.clip(rgb[0:bar_h, x0:x1, 0].astype(np.int32) + int(hue_r * 0.35), 0, 255).astype(np.uint8)
            rgb[0:bar_h, x0:x1, 1] = np.clip(rgb[0:bar_h, x0:x1, 1].astype(np.int32) + int(hue_g * 0.35), 0, 255).astype(np.uint8)
            rgb[0:bar_h, x0:x1, 2] = np.clip(rgb[0:bar_h, x0:x1, 2].astype(np.int32) + int(hue_b * 0.35), 0, 255).astype(np.uint8)

        # Quantize colors (16-bit palette feel) and pixelate (320x180 -> 1920x1080 INTER_NEAREST)
        small_px = cv2.resize(rgb, (PW, PH), interpolation=cv2.INTER_AREA)
        small_px = (small_px // 16) * 16 + 8
        pixel_up = cv2.resize(small_px, (W, H), interpolation=cv2.INTER_NEAREST)

        # HD-2D Reflective Water Lake in Bottom 200px (y = 880..1080)
        above_water = pixel_up[H - water_h * 2:H - water_h][::-1]
        ripple_dx = (np.sin(yy_w * 0.25 + t * 9.0) * (6.0 + kick * 10.0)).astype(np.float32)
        map_x = np.clip(xx_w + ripple_dx, 0, W - 1)
        map_y = yy_w
        water_refl = cv2.remap(above_water, map_x, map_y, cv2.INTER_NEAREST)
        pixel_up[H - water_h:H] = (water_refl.astype(np.float32) * np.array([0.55, 0.72, 0.88])).astype(np.uint8)

        # HD-2D Optical Bloom & Tilt-Shift Depth Glow
        bloom = cv2.GaussianBlur(small_px, (15, 15), 4.0)
        bloom_up = cv2.resize(bloom, (W, H), interpolation=cv2.INTER_LINEAR)
        hd2d_rgb = cv2.addWeighted(pixel_up, 0.82, bloom_up, 0.35, 0)

        active_seg = ""
        for seg in data["segments"]:
            if seg["start"] <= t <= seg["end"]:
                active_seg = seg["text"]
                break

        pil_img = Image.fromarray(hd2d_rgb).convert("RGBA")
        draw = ImageDraw.Draw(pil_img)
        if s_id == 5:
            txt = "I SURVIVED!"
            bbox = draw.textbbox((0, 0), txt, font=font_hero)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.74 - kick * 14)
            draw.text((tx + 5, ty + 5), txt, font=font_hero, fill=(12, 8, 18, 255))
            draw.text((tx, ty), txt, font=font_hero, fill=(255, 240, 95, 255))
        elif active_seg:
            bbox = draw.textbbox((0, 0), active_seg, font=font_lyric)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.84 - kick * 8)
            for ox, oy in [(-3, 0), (3, 0), (0, -3), (0, 3), (3, 3)]:
                draw.text((tx + ox, ty + oy), active_seg, font=font_lyric, fill=(8, 12, 24, 245))
            draw.text((tx, ty), active_seg, font=font_lyric, fill=(255, 248, 165, 255))

        proc.stdin.write(np.array(pil_img, dtype=np.uint8).tobytes())
        if frame % 300 == 0 and frame > 0:
            print(f"  [12 PixelArt HD-2D MV] {frame}/1800 frames ({frame / (time.time() - t0):.1f} fps)", flush=True)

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
    print(f"[DONE] 12_MV_PixelArt_HD2D_Odyssey_30s.mp4 rendered in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()

