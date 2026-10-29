"""Round 3 — 08_MV_Arena_RockStar_Concert_30s.mp4
Coldplay / Imagine Dragons Stadium Rock & EDM Concert Tour Music Video (PyCairo + OpenCV Laser Bloom).
- Animated Lead Singer & Electric Guitarist performing live on an arena stage,
- Cheering silhouette stadium crowd of fans waving glowing LED wristbands in the foreground,
- Massive 100-foot Holographic Stage Screen projecting the 1916 Biplane, X-Ray Lungs, Golden Phoenix & Waves,
- Sweeping volumetric truss laser beams & reflective concert stage floor.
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


def draw_concert_stage_singer_and_crowd(rgba: np.ndarray, shot_id: int, t: float, kick: float, snare: float) -> np.ndarray:
    """Draw sweeping stage lasers, the live Lead Singer & Guitarist on stage, and the cheering wristband crowd."""
    bgra = rgba[:, :, [2, 1, 0, 3]].copy()
    surface = cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_ARGB32, W, H, W * 4)
    ctx = cairo.Context(surface)

    beat_omega = t * 12.532
    bob = math.sin(beat_omega) * (8.0 + kick * 12.0)

    # 1. Sweeping Arena Truss Laser Beams from Top Rig
    for l_i in range(7):
        lx = 240 + l_i * 240
        angle = math.sin(t * 2.2 + l_i * 0.9) * 0.42
        ctx.save()
        ctx.translate(lx, 0)
        ctx.rotate(angle)
        ctx.move_to(-12, 0)
        ctx.line_to(12, 0)
        ctx.line_to(140, H)
        ctx.line_to(-140, H)
        ctx.close_path()
        if shot_id in (3, 4):
            ctx.set_source_rgba(1.0, 0.18, 0.38, 0.11 + kick * 0.08)
        elif shot_id == 5:
            ctx.set_source_rgba(1.0, 0.92, 0.32, 0.14 + kick * 0.10)
        else:
            if l_i % 2 == 0:
                ctx.set_source_rgba(0.08, 0.92, 0.65, 0.11 + kick * 0.08)
            else:
                ctx.set_source_rgba(0.22, 0.78, 1.0, 0.11 + kick * 0.08)
        ctx.fill()
        ctx.restore()

    # 2. Reflective Dark Arena Stage Deck (y = 780..1080)
    ctx.rectangle(0, 790, W, 290)
    ctx.set_source_rgba(0.03, 0.05, 0.10, 0.86)
    ctx.fill()
    ctx.move_to(0, 790)
    ctx.line_to(W, 790)
    ctx.set_source_rgb(0.22, 0.85, 0.98 if shot_id != 5 else 0.98)
    ctx.set_line_width(5.0 + kick * 4.0)
    ctx.stroke()

    # 3. Animated Lead Singer at Center Mic Stand & Electric Guitarist on Stage Left!
    # Lead Singer at (620, 740)
    ctx.save()
    ctx.translate(620, 745 + bob * 0.5)
    # Mic stand
    ctx.move_to(55, -135)
    ctx.line_to(85, 65)
    ctx.set_source_rgb(0.75, 0.85, 0.95)
    ctx.set_line_width(5.0)
    ctx.stroke()
    # Singer silhouette with glowing neon rim
    ctx.move_to(-32, 65)
    ctx.line_to(-26, -75)
    ctx.line_to(26, -75)
    ctx.line_to(32, 65)
    ctx.close_path()
    ctx.set_source_rgb(0.06, 0.09, 0.16)
    ctx.fill_preserve()
    ctx.set_source_rgb(0.98, 0.85, 0.32)
    ctx.set_line_width(4.0)
    ctx.stroke()
    # Singer head & arm holding mic
    ctx.arc(0, -110, 28, 0, math.pi * 2)
    ctx.set_source_rgb(0.06, 0.09, 0.16)
    ctx.fill_preserve()
    ctx.set_source_rgb(0.98, 0.85, 0.32)
    ctx.stroke()
    ctx.move_to(18, -65)
    ctx.line_to(55, -125)
    ctx.set_line_width(14.0)
    ctx.stroke()
    ctx.restore()

    # Electric Guitarist at (1300, 745) strumming on the beat
    ctx.save()
    ctx.translate(1300, 745 + bob * 0.6)
    ctx.move_to(-32, 65)
    ctx.line_to(-26, -75)
    ctx.line_to(26, -75)
    ctx.line_to(32, 65)
    ctx.close_path()
    ctx.set_source_rgb(0.06, 0.09, 0.16)
    ctx.fill_preserve()
    ctx.set_source_rgb(0.22, 0.85, 0.98)
    ctx.set_line_width(4.0)
    ctx.stroke()
    ctx.arc(0, -110, 28, 0, math.pi * 2)
    ctx.fill_preserve()
    ctx.stroke()
    # Electric Guitar body & neck
    ctx.save()
    ctx.rotate(-0.35 + math.sin(beat_omega) * 0.08)
    ctx.arc(-10, -25, 32, 0, math.pi * 2)
    ctx.set_source_rgb(0.95, 0.22, 0.38)
    ctx.fill()
    ctx.move_to(10, -30)
    ctx.line_to(95, -55)
    ctx.set_source_rgb(0.98, 0.92, 0.55)
    ctx.set_line_width(8.0)
    ctx.stroke()
    ctx.restore()
    ctx.restore()

    # 4. Cheering Stadium Crowd in Bottom Foreground Waving Glowing LED Wristbands!
    for c_i in range(38):
        cx_fan = 35 + c_i * 50 + math.sin(c_i * 3.1) * 8
        jump = abs(math.sin(beat_omega + c_i * 0.45)) * (18.0 + kick * 22.0)
        cy_fan = 985 - jump
        # Fan head & shoulders silhouette
        ctx.arc(cx_fan, cy_fan - 42, 20, 0, math.pi * 2)
        ctx.set_source_rgb(0.02, 0.03, 0.06)
        ctx.fill()
        ctx.arc(cx_fan, cy_fan + 15, 34, math.pi, math.pi * 2)
        ctx.fill()
        # Raised arm with glowing Coldplay-style Xyloband LED wristband!
        if c_i % 2 == 0:
            hand_x = cx_fan + math.sin(t * 6.0 + c_i) * 18.0
            hand_y = cy_fan - 88 - kick * 18.0
            ctx.move_to(cx_fan + 12, cy_fan - 20)
            ctx.line_to(hand_x, hand_y)
            ctx.set_source_rgb(0.03, 0.04, 0.08)
            ctx.set_line_width(9.0)
            ctx.stroke()
            # Glowing LED wristband
            ctx.arc(hand_x, hand_y, 7.0 + kick * 4.0, 0, math.pi * 2)
            if shot_id in (3, 4):
                ctx.set_source_rgb(1.0, 0.22, 0.42)
            elif shot_id == 5:
                ctx.set_source_rgb(1.0, 0.94, 0.35)
            else:
                ctx.set_source_rgb(*( (0.12, 0.95, 0.68) if (c_i % 4 == 0) else (0.25, 0.82, 1.0) ))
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
        font_hero = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 112)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 44)
    except Exception:
        font_hero = ImageFont.load_default()
        font_lyric = font_hero

    silent_mp4 = OUT_DIR / "_silent_08_mv.mp4"
    final_mp4 = OUT_DIR / "08_MV_Arena_RockStar_Concert_30s.mp4"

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

        # Render Giant Arena Holographic Screen Content
        rgba = render_character_world_frame(
            shot_id=s_id,
            frame=frame,
            t=t,
            kick=kick,
            snare=snare,
            rms=rms,
            spectrum_24=spec_24,
            theme="concert_stage",
            draw_bg=True,
        )
        draw_concert_stage_singer_and_crowd(rgba, s_id, t, kick, snare)

        # Arena optical bloom on stage lights
        rgb = rgba[:, :, :3]
        small = cv2.resize(rgb, (W // 4, H // 4))
        bloom = cv2.GaussianBlur(small, (21, 21), 6.0)
        bloom_up = cv2.resize(bloom, (W, H))
        glow_rgb = cv2.addWeighted(rgb, 0.84, bloom_up, 0.34, 0)

        active_seg = ""
        for seg in data["segments"]:
            if seg["start"] <= t <= seg["end"]:
                active_seg = seg["text"]
                break

        pil_img = Image.fromarray(glow_rgb).convert("RGBA")
        draw = ImageDraw.Draw(pil_img)
        if s_id == 5:
            txt = "I SURVIVED!"
            bbox = draw.textbbox((0, 0), txt, font=font_hero)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.68 - kick * 16)
            draw.text((tx + 4, ty + 4), txt, font=font_hero, fill=(8, 10, 18, 240))
            draw.text((tx, ty), txt, font=font_hero, fill=(255, 242, 110, 255))
        elif active_seg:
            bbox = draw.textbbox((0, 0), active_seg, font=font_lyric)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.74 - kick * 8)
            for ox, oy in [(-2, 0), (2, 0), (0, -2), (0, 2), (0, 3)]:
                draw.text((tx + ox, ty + oy), active_seg, font=font_lyric, fill=(4, 8, 16, 235))
            draw.text((tx, ty), active_seg, font=font_lyric, fill=(240, 252, 255, 250))

        proc.stdin.write(np.array(pil_img, dtype=np.uint8).tobytes())
        if frame % 300 == 0 and frame > 0:
            print(f"  [08 Arena Concert MV] {frame}/1800 frames ({frame / (time.time() - t0):.1f} fps)", flush=True)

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
    print(f"[DONE] 08_MV_Arena_RockStar_Concert_30s.mp4 rendered in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()

