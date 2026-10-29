"""Combo 08 (Music Director V2): IMAX Dark-Stage Laser & Hologram Concert Projection.

Theme 08: Arena Tour Laser Beams, Glossy Stage Floor Reflection, Chromatic Aberration & Hologram Core.
Output: outputs_v2_director/08_Director_Manim_Hologram_ConcertStage_30s.mp4
"""

from __future__ import annotations

import json
import math
import subprocess
import time
from pathlib import Path

import cairo
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ENGINE_DIR = Path(__file__).resolve().parent
SHOOTOUT_DIR = ENGINE_DIR.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
OUT_DIR = SHOOTOUT_DIR / "outputs_v2_director"

TELEMETRY_PATH = SHARED_DIR / "director_telemetry_30s.json"
AUDIO_WAV = SHARED_DIR / "audio_30s.wav"
W, H, FPS = 1920, 1080, 60


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    try:
        font_title = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 32)
        font_sub = ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", 17)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 40)
        font_hero = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 124)
    except Exception:
        font_title = ImageFont.load_default()
        font_sub = font_title
        font_lyric = font_title
        font_hero = font_title

    silent_mp4 = OUT_DIR / "_silent_08.mp4"
    final_mp4 = OUT_DIR / "08_Director_Manim_Hologram_ConcertStage_30s.mp4"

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

    biplane_lines = data["geometry"]["biplane"]["lines"]
    lung_segs = data["geometry"]["lungs"]
    x_grid = data["geometry"]["x_grid"]
    pdf_ctrl = data["geometry"]["pdf_control"]
    pdf_rct = data["geometry"]["pdf_rct_treated"]

    for frame in range(1800):
        t = frame / FPS
        rms = data["frames_60fps"]["rms"][frame]
        bass = data["frames_60fps"]["bass"][frame]
        beat_sec = data["meta"]["beat_sec"]
        beat_pulse = math.exp(-((t % beat_sec) / beat_sec) * 5.0)

        shot = data["shots"][-1]
        for s in data["shots"]:
            if s["start_sec"] <= t < s["end_sec"]:
                shot = s
                break
        sid = shot["id"]
        s_prog = max(0.0, min(1.0, (t - shot["start_sec"]) / max(0.01, shot["end_sec"] - shot["start_sec"])))

        # Render Upper Hologram Stage (720px height) in PyCairo
        bgra = np.zeros((H, W, 4), dtype=np.uint8)
        bgra[:, :, 3] = 255
        surface = cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_ARGB32, W, H, W * 4)
        ctx = cairo.Context(surface)

        # Overhead Arena Concert Laser Cones
        for l_idx in range(7):
            lx = 260 + l_idx * 230
            sway = math.sin(t * 1.8 + l_idx * 0.9) * 180
            ctx.move_to(lx, 0)
            ctx.line_to(lx + sway - 95, 720)
            ctx.line_to(lx + sway + 95, 720)
            ctx.close_path()
            if sid in (3, 4):
                ctx.set_source_rgba(0.95, 0.15, 0.35, 0.06 + rms * 0.06)
            elif sid == 7:
                ctx.set_source_rgba(0.05, 0.95, 0.65, 0.07 + bass * 0.08)
            else:
                ctx.set_source_rgba(0.15, 0.75, 0.98, 0.06 + rms * 0.06)
            ctx.fill()

        ctx.save()
        ctx.translate(W * 0.5, 410)

        # Holographic Base Emitter Rings on Stage Floor
        ctx.save()
        ctx.translate(0, 290)
        ctx.scale(1.0, 0.22)
        for r_i in range(3):
            ctx.arc(0, 0, 260 + r_i * 110 + beat_pulse * 25, 0, math.pi * 2)
            ctx.set_source_rgba(0.0, 0.95, 0.85, 0.55 - r_i * 0.14)
            ctx.set_line_width(4.0)
            ctx.stroke()
        ctx.restore()

        # Central Manim-Style Geometric Hologram Sculpture per Shot
        if sid in (1, 2):
            yaw = t * 0.9
            for idx_l, ln in enumerate(biplane_lines):
                x1 = (ln[0] * math.cos(yaw) - ln[2] * math.sin(yaw)) * 340
                y1 = ln[1] * 320
                x2 = (ln[3] * math.cos(yaw) - ln[5] * math.sin(yaw)) * 340
                y2 = ln[4] * 320
                ctx.set_source_rgba(0.0, 0.98, 0.92 if idx_l >= 8 else 1.0, 0.95)
                ctx.set_line_width(3.5)
                ctx.move_to(x1, y1)
                ctx.line_to(x2, y2)
                ctx.stroke()
        elif sid in (3, 4):
            for i, seg in enumerate(lung_segs):
                is_tb = seg["depth"] >= 3 and (i + int(t * 4)) % 3 == 0
                ctx.set_source_rgba(1.0, 0.18, 0.42, 0.95) if is_tb else ctx.set_source_rgba(0.0, 0.95, 0.98, 0.92)
                ctx.set_line_width(max(2.0, (6 - seg["depth"]) * 2.2))
                ctx.move_to(seg["x1"] * 380, seg["y1"] * 310)
                ctx.line_to(seg["x2"] * 380, seg["y2"] * 310)
                ctx.stroke()
        elif sid == 5:
            for k in range(28):
                ang = k * (math.pi * 2 / 28) + t * 0.8
                ctx.move_to(0, 0)
                ctx.line_to(math.cos(ang) * 320, math.sin(ang) * 280)
                ctx.set_source_rgba(1.0, 0.88, 0.22, 0.85)
                ctx.set_line_width(3.5)
                ctx.stroke()
        elif sid == 6:
            # Holographic Causal Triad DAG (Z -> X, Y) with Severed Confounder Path
            nodes_dag = [(0, -180, "Z"), (-280, 120, "X"), (280, 120, "Y")]
            ctx.move_to(0, -180)
            ctx.line_to(-280, 120)
            ctx.move_to(0, -180)
            ctx.line_to(280, 120)
            ctx.set_source_rgba(1.0, 0.22, 0.42, 0.85 if s_prog < 0.5 else 0.25)
            ctx.set_line_width(4.0)
            ctx.stroke()

            ctx.move_to(-280, 120)
            ctx.line_to(280, 120)
            ctx.set_source_rgba(0.0, 0.98, 0.75, 0.95)
            ctx.set_line_width(6.0)
            ctx.stroke()
            for nx_d, ny_d, _ in nodes_dag:
                ctx.arc(nx_d, ny_d, 42 + beat_pulse * 8, 0, math.pi * 2)
                ctx.set_source_rgba(0.05, 0.95, 0.88, 0.95)
                ctx.stroke()
        else:
            # Shot 7: Holographic Twin Gaussian Laser Waves
            ctx.translate(-500, 180)
            for curve, col in [(pdf_ctrl, (0.0, 0.78, 1.0, 0.95)), (pdf_rct, (0.05, 0.98, 0.65, 0.98))]:
                for idx_x, xv in enumerate(x_grid):
                    px = ((xv + 3.5) / 7.0) * 1000
                    py = -curve[idx_x] * (560 + bass * 110)
                    if idx_x == 0:
                        ctx.move_to(px, py)
                    else:
                        ctx.line_to(px, py)
                ctx.set_source_rgba(*col)
                ctx.set_line_width(5.0)
                ctx.stroke()

        ctx.restore()
        surface.flush()

        # Glossy Concert Stage Floor Mirror Reflection (y = 700..1080 mirrors y = 320..700!)
        bgr = bgra[:, :, :3].copy()
        upper_strip = bgr[320:700, :, :][::-1, :, :]
        refl_blurred = cv2.GaussianBlur(upper_strip, (25, 9), 0)
        bgr[700:1080, :, :] = (refl_blurred * 0.42).astype(np.uint8)

        # OpenCV Optical Laser Bloom + Subtle Bass RGB Chromatic Shift
        small = cv2.resize(bgr, (W // 4, H // 4))
        bloom = cv2.resize(cv2.GaussianBlur(small, (17, 17), 0), (W, H))
        bgr = cv2.addWeighted(bgr, 1.0, bloom, 0.95, 4.0)

        shift = int(2 + bass * 5)
        bgr[:, shift:, 2] = bgr[:, :-shift, 2]  # Red channel shift for concert lens feel

        rgba = np.dstack([bgr[:, :, ::-1], np.full((H, W), 255, dtype=np.uint8)])
        pil_img = Image.fromarray(rgba, mode="RGBA")
        draw = ImageDraw.Draw(pil_img)

        draw.rounded_rectangle([48, 36, W - 48, 118], radius=12, fill=(4, 8, 18, 210), outline=(0, 245, 212, 210), width=2)
        draw.text((76, 46), f"08 · IMAX DARK-STAGE LASER & HOLOGRAM CONCERT STAGE · {shot['bars']}", font=font_sub, fill=(0, 245, 212, 255))
        draw.text((76, 70), shot["title"], font=font_title, fill=(248, 250, 252, 255))
        draw.text((W - 650, 62), shot["math_badge"], font=font_sub, fill=(253, 224, 71, 255))

        if sid == 5:
            bbox = draw.textbbox((0, 0), "I SURVIVED.", font=font_hero)
            draw.text(((W - (bbox[2] - bbox[0])) // 2, 405), "I SURVIVED.", font=font_hero, fill=(254, 240, 138, 255))

        active_seg = None
        for seg in data["segments"]:
            if seg["start"] - 0.15 <= t <= seg["end"] + 0.35:
                active_seg = seg
                break

        if active_seg and sid != 5:
            draw.rounded_rectangle([140, H - 148, W - 140, H - 54], radius=16, fill=(4, 8, 18, 225), outline=(0, 245, 212, 220), width=2)
            words = active_seg["words"]
            total_txt = " ".join(w["word"] for w in words)
            tb = draw.textbbox((0, 0), total_txt, font=font_lyric)
            cur_x = (W - (tb[2] - tb[0])) // 2
            for w in words:
                is_cur = w["start"] <= t <= w["end"] + 0.12
                is_past = t > w["end"] + 0.12
                col = (0, 245, 212, 255) if is_cur else ((248, 250, 252, 255) if is_past else (148, 163, 184, 180))
                draw.text((cur_x, H - 124), w["word"], font=font_lyric, fill=col)
                wb = draw.textbbox((0, 0), w["word"] + " ", font=font_lyric)
                cur_x += wb[2] - wb[0]

        proc.stdin.write(pil_img.tobytes())

    proc.stdin.close()
    proc.wait()

    subprocess.run(
        [
            "ffmpeg", "-y",
            "-i", str(silent_mp4),
            "-i", str(AUDIO_WAV),
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "320k",
            "-shortest",
            str(final_mp4),
        ],
        check=True,
        capture_output=True,
    )
    if silent_mp4.exists():
        silent_mp4.unlink()
    dt = time.time() - t0
    print(f"[DONE] {final_mp4.name} in {dt:.1f}s ({1800 / dt:.1f} fps)")


if __name__ == "__main__":
    main()

