"""Round 3 — 07_MV_Painted_Arcane_Storybook_30s.mp4
Arcane / Painted Concept-Art Living Storybook Music Video (FLUX Oil Plate + OpenCV Painterly Filter + Articulated Character Rig).
- Multi-plane oil-painted chiaroscuro world with dynamic depth rack-focus, torchlight god-rays,
  weather physics (rain & golden embers), and oil-painted articulated characters.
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
ROOT_DIR = SHOOTOUT_DIR.parents[1]
TRACK_DIR = ROOT_DIR / "The Statistics Series" / "Vol 2 - The Inference Engine" / "06 - The Drug That Saved Me"
COVER_PNG = TRACK_DIR / "The Drug That Saved Me (V1) - Cover.png"
sys.path.insert(0, str(SHARED_DIR))

from character_world_rig import render_character_world_frame

TELEMETRY_PATH = SHARED_DIR / "director_telemetry_30s.json"
AUDIO_WAV = SHARED_DIR / "audio_30s.wav"
W, H, FPS = 1920, 1080, 60


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    spec_24 = data["frames_60fps"]["spectrum_24"]

    # Load and prepare painted master cover art plate
    cover_pil = Image.open(COVER_PNG).convert("RGB").resize((W + 240, H + 140), Image.Resampling.LANCZOS)
    cover_np = np.array(cover_pil, dtype=np.float32)
    cover_blur = cv2.GaussianBlur(cover_np, (31, 31), 9.0)

    try:
        font_hero = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 112)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", 46)
    except Exception:
        font_hero = ImageFont.load_default()
        font_lyric = font_hero

    silent_mp4 = OUT_DIR / "_silent_07_mv.mp4"
    final_mp4 = OUT_DIR / "07_MV_Painted_Arcane_Storybook_30s.mp4"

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

        # 2.5D Ken-Burns & Beat-Synced Camera Pan over Oil-Painted Backdrop
        ox = int(120 + math.sin(t * 0.45) * 90)
        oy = int(70 + math.cos(t * 0.35) * 50 - kick * 14)
        bg_sharp = cover_np[oy:oy + H, ox:ox + W]
        bg_bokeh = cover_blur[oy:oy + H, ox:ox + W]
        # Blend bokeh rack-focus so painted characters pop in the foreground
        bg_plate = bg_sharp * 0.45 + bg_bokeh * 0.55

        # Tint backdrop per shot mood
        if s_id in (3, 4):
            bg_plate[:, :, 0] *= 1.15
            bg_plate[:, :, 1] *= 0.65
            bg_plate[:, :, 2] *= 0.78
        elif s_id == 5:
            bg_plate[:, :, 0] *= 1.35
            bg_plate[:, :, 1] *= 1.18
            bg_plate[:, :, 2] *= 0.75
        elif s_id in (6, 7):
            bg_plate[:, :, 1] *= 1.15
            bg_plate[:, :, 2] *= 1.22

        # Render Articulated Storybook Character & Props Layer
        char_rgba = render_character_world_frame(
            shot_id=s_id,
            frame=frame,
            t=t,
            kick=kick,
            snare=snare,
            rms=rms,
            spectrum_24=spec_24,
            theme="painted_arcane",
            draw_bg=False,
        )
        char_rgb = char_rgba[:, :, :3].astype(np.float32)
        char_alpha = (char_rgba[:, :, 3:4].astype(np.float32) / 255.0)

        # Warm Arcane torchlight rim-glow around the character
        rim_glow = cv2.GaussianBlur(char_rgb, (21, 21), 6.0)
        comp = np.clip(
            bg_plate * (1.0 - char_alpha * 0.88)
            + char_rgb * (char_alpha * 0.92)
            + rim_glow * (0.28 + kick * 0.25),
            0, 255,
        ).astype(np.uint8)

        active_seg = ""
        for seg in data["segments"]:
            if seg["start"] <= t <= seg["end"]:
                active_seg = seg["text"]
                break

        pil_img = Image.fromarray(comp).convert("RGBA")
        draw = ImageDraw.Draw(pil_img)
        if s_id == 5:
            txt = "I SURVIVED."
            bbox = draw.textbbox((0, 0), txt, font=font_hero)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.77 - kick * 14)
            draw.text((tx + 4, ty + 4), txt, font=font_hero, fill=(14, 8, 4, 240))
            draw.text((tx, ty), txt, font=font_hero, fill=(255, 238, 155, 255))
        elif active_seg:
            bbox = draw.textbbox((0, 0), active_seg, font=font_lyric)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.86 - kick * 8)
            for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2), (0, 3)]:
                draw.text((tx + dx, ty + dy), active_seg, font=font_lyric, fill=(8, 6, 4, 235))
            draw.text((tx, ty), active_seg, font=font_lyric, fill=(255, 242, 195, 250))

        proc.stdin.write(np.array(pil_img, dtype=np.uint8).tobytes())
        if frame % 300 == 0 and frame > 0:
            print(f"  [07 Painted Arcane MV] {frame}/1800 frames ({frame / (time.time() - t0):.1f} fps)", flush=True)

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
    print(f"[DONE] 07_MV_Painted_Arcane_Storybook_30s.mp4 rendered in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()

