"""Combo 06 (Music Director V2): Clockwork Brass Altimeter & Mechanical Galton Probability Engine.

Theme 06: 1916 Aviation Cockpit Gauge, Interlocking Brass Gears & Mechanical Galton Board.
Output: outputs_v2_director/06_Director_3D_Steampunk_Astrolabe_30s.mp4
"""

from __future__ import annotations

import json
import math
import subprocess
import time
from pathlib import Path

import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ENGINE_DIR = Path(__file__).resolve().parent
SHOOTOUT_DIR = ENGINE_DIR.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
OUT_DIR = SHOOTOUT_DIR / "outputs_v2_director"

TELEMETRY_PATH = SHARED_DIR / "director_telemetry_30s.json"
AUDIO_WAV = SHARED_DIR / "audio_30s.wav"
W, H, FPS = 1920, 1080, 60


def draw_brass_gear(ctx: cairo.Context, cx: float, cy: float, radius: float, teeth: int, angle: float, color: tuple[float, float, float, float]) -> None:
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(angle)
    ctx.set_source_rgba(*color)
    ctx.set_line_width(3.0)
    # Outer gear teeth ring
    for i in range(teeth):
        a1 = (i / teeth) * math.pi * 2
        a2 = ((i + 0.45) / teeth) * math.pi * 2
        a3 = ((i + 0.55) / teeth) * math.pi * 2
        a4 = ((i + 1.0) / teeth) * math.pi * 2
        r_in = radius * 0.88
        r_out = radius
        if i == 0:
            ctx.move_to(math.cos(a1) * r_in, math.sin(a1) * r_in)
        ctx.line_to(math.cos(a1) * r_out, math.sin(a1) * r_out)
        ctx.line_to(math.cos(a2) * r_out, math.sin(a2) * r_out)
        ctx.line_to(math.cos(a3) * r_in, math.sin(a3) * r_in)
        ctx.line_to(math.cos(a4) * r_in, math.sin(a4) * r_in)
    ctx.close_path()
    ctx.stroke()

    # Inner hub & spokes
    ctx.arc(0, 0, radius * 0.28, 0, math.pi * 2)
    ctx.stroke()
    for s in range(6):
        sa = s * (math.pi / 3)
        ctx.move_to(math.cos(sa) * radius * 0.28, math.sin(sa) * radius * 0.28)
        ctx.line_to(math.cos(sa) * radius * 0.88, math.sin(sa) * radius * 0.88)
    ctx.stroke()
    ctx.restore()


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Precompute dark burnished bronze background
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (x - W * 0.5) / (W * 0.5)
    ny = (y - H * 0.5) / (H * 0.5)
    vig = np.clip(1.0 - 0.55 * (nx * nx + ny * ny), 0.18, 1.0)
    b = (28 * vig).astype(np.uint8)
    g = (20 * vig).astype(np.uint8)
    r = (34 * vig).astype(np.uint8)
    a = np.full((H, W), 255, dtype=np.uint8)
    base_bgra = np.ascontiguousarray(np.dstack([b, g, r, a]))

    try:
        font_title = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 32)
        font_sub = ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", 17)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 40)
        font_hero = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 122)
    except Exception:
        font_title = ImageFont.load_default()
        font_sub = font_title
        font_lyric = font_title
        font_hero = font_title

    silent_mp4 = OUT_DIR / "_silent_06.mp4"
    final_mp4 = OUT_DIR / "06_Director_3D_Steampunk_Astrolabe_30s.mp4"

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

        buf = base_bgra.copy()
        surface = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H, W * 4)
        ctx = cairo.Context(surface)

        # Corner Interlocking Clockwork Brass Gears
        draw_brass_gear(ctx, 180, 220, 145, 24, t * 0.45, (0.85, 0.58, 0.14, 0.28))
        draw_brass_gear(ctx, 385, 315, 92, 16, -t * 0.68, (0.95, 0.75, 0.25, 0.25))
        draw_brass_gear(ctx, W - 180, 220, 145, 24, -t * 0.45, (0.85, 0.58, 0.14, 0.28))
        draw_brass_gear(ctx, W - 385, 315, 92, 16, t * 0.68, (0.95, 0.75, 0.25, 0.25))

        ctx.save()
        ctx.translate(W * 0.5, H * 0.46)

        # Central Astrolabe Gimbal Rings
        for r_idx, rad in enumerate([330, 285, 240]):
            ctx.save()
            ctx.rotate(t * (0.25 if r_idx % 2 == 0 else -0.35))
            ctx.arc(0, 0, rad, 0, math.pi * 2)
            ctx.set_source_rgba(0.92, 0.68, 0.18, 0.35 + (r_idx * 0.12))
            ctx.set_line_width(2.5 if r_idx == 0 else 1.5)
            ctx.stroke()
            ctx.restore()

        if sid in (1, 2):
            # 3D Brass Cockpit Altimeter & Wireframe Biplane
            yaw = t * 0.75
            pitch = 0.28 + math.sin(t * 1.1) * 0.12
            for idx_l, ln in enumerate(biplane_lines):
                rx1 = ln[0] * math.cos(yaw) - ln[2] * math.sin(yaw)
                rz1 = ln[0] * math.sin(yaw) + ln[2] * math.cos(yaw)
                ry1 = ln[1] * math.cos(pitch) - rz1 * math.sin(pitch)

                rx2 = ln[3] * math.cos(yaw) - ln[5] * math.sin(yaw)
                rz2 = ln[3] * math.sin(yaw) + ln[5] * math.cos(yaw)
                ry2 = ln[4] * math.cos(pitch) - rz2 * math.sin(pitch)

                ctx.set_source_rgba(0.98, 0.78, 0.22 if idx_l < 8 else 0.65, 0.92)
                ctx.set_line_width(3.2 if idx_l < 8 else 2.0)
                ctx.move_to(rx1 * 320, ry1 * 320)
                ctx.line_to(rx2 * 320, ry2 * 320)
                ctx.stroke()
            # Sweeping Altimeter Needle
            needle_ang = -math.pi * 0.5 + t * 1.4
            ctx.move_to(0, 0)
            ctx.line_to(math.cos(needle_ang) * 265, math.sin(needle_ang) * 265)
            ctx.set_source_rgba(0.95, 0.25, 0.25, 0.9)
            ctx.set_line_width(4.0)
            ctx.stroke()

        elif sid in (3, 4):
            # Mechanical Copper-Pipe Bronchial Tree & Pressure Valves
            for i, seg in enumerate(lung_segs):
                is_tb = seg["depth"] >= 3 and (i + int(t * 4)) % 3 == 0
                ctx.set_source_rgba(0.95, 0.22, 0.28, 0.9) if is_tb else ctx.set_source_rgba(0.88, 0.62, 0.20, 0.88)
                ctx.set_line_width(max(2.0, (6 - seg["depth"]) * 2.2))
                ctx.move_to(seg["x1"] * 380, seg["y1"] * 340)
                ctx.line_to(seg["x2"] * 380, seg["y2"] * 340)
                ctx.stroke()
            if sid == 4:
                for w in range(5):
                    rad = ((t * 210 + w * 90) % 450) + 40
                    ctx.arc(0, 0, rad, 0, math.pi * 2)
                    ctx.set_source_rgba(0.95, 0.35, 0.20, max(0.0, 1.0 - rad / 450.0) * 0.7)
                    ctx.set_line_width(2.5)
                    ctx.stroke()

        elif sid == 5:
            # Radiant Clockwork Sunburst
            draw_brass_gear(ctx, 0, 0, 260 + beat_pulse * 35, 32, t * 1.2, (0.98, 0.84, 0.25, 0.85))

        elif sid == 6:
            # Swinging Pendulum Scales of Guessing -> Locked Brass Blueprint
            lock = min(1.0, max(0.0, (s_prog - 0.35) / 0.38))
            tilt = (1.0 - lock) * math.sin(t * 5.0) * 0.45
            ctx.save()
            ctx.rotate(tilt)
            ctx.move_to(-280, 0)
            ctx.line_to(280, 0)
            ctx.set_source_rgba(0.96, 0.76, 0.22, 0.95)
            ctx.set_line_width(6.0)
            ctx.stroke()
            ctx.arc(-280, 60, 55, 0, math.pi)
            ctx.stroke()
            ctx.arc(280, 60, 55, 0, math.pi)
            ctx.stroke()
            ctx.restore()

        elif sid == 7:
            # Mechanical Galton Pin-Board & Cascading Golden Spheres!
            for row in range(8):
                for col in range(row + 1):
                    px = (col - row * 0.5) * 68
                    py = -210 + row * 42
                    ctx.arc(px, py, 6, 0, math.pi * 2)
                    ctx.set_source_rgba(0.95, 0.75, 0.22, 0.9)
                    ctx.fill()
            # Cascading Golden Spheres
            for b_idx in range(28):
                prog_b = ((t * 1.8 + b_idx * 0.17) % 1.0)
                spread = math.sin(b_idx * 17.3) * prog_b * 280
                by = -230 + prog_b * 360
                ctx.arc(spread, by, 7.5, 0, math.pi * 2)
                ctx.set_source_rgba(0.15, 0.92, 0.68 if b_idx % 2 == 0 else 0.98, 0.95)
                ctx.fill()
            # Resulting Gaussian Brass Curve at Bottom
            ctx.move_to(-450, 160)
            for idx_x, xv in enumerate(x_grid):
                px = (xv / 3.5) * 450
                py = 160 - pdf_rct[idx_x] * (420 + bass * 90)
                ctx.line_to(px, py)
            ctx.set_source_rgba(0.98, 0.82, 0.25, 0.95)
            ctx.set_line_width(4.5)
            ctx.stroke()

        ctx.restore()
        surface.flush()

        rgba = buf[:, :, [2, 1, 0, 3]]
        pil_img = Image.fromarray(rgba, mode="RGBA")
        draw = ImageDraw.Draw(pil_img)

        # Burnished Brass Header Plate
        draw.rounded_rectangle([54, 34, W - 54, 116], radius=10, fill=(28, 18, 10, 225), outline=(217, 119, 6, 255), width=3)
        draw.text((82, 44), f"06 · CLOCKWORK BRASS ALTIMETER & GALTON ENGINE · {shot['bars']}", font=font_sub, fill=(251, 191, 36, 255))
        draw.text((82, 68), shot["title"], font=font_title, fill=(254, 243, 199, 255))
        draw.text((W - 650, 60), shot["math_badge"], font=font_sub, fill=(56, 189, 248, 255))

        if sid == 5:
            bbox = draw.textbbox((0, 0), "I SURVIVED.", font=font_hero)
            draw.text(((W - (bbox[2] - bbox[0])) // 2, 425), "I SURVIVED.", font=font_hero, fill=(253, 224, 71, 255))

        active_seg = None
        for seg in data["segments"]:
            if seg["start"] - 0.15 <= t <= seg["end"] + 0.35:
                active_seg = seg
                break

        if active_seg and sid != 5:
            draw.rounded_rectangle([140, H - 148, W - 140, H - 54], radius=12, fill=(28, 18, 10, 232), outline=(251, 191, 36, 255), width=3)
            words = active_seg["words"]
            total_txt = " ".join(w["word"] for w in words)
            tb = draw.textbbox((0, 0), total_txt, font=font_lyric)
            cur_x = (W - (tb[2] - tb[0])) // 2
            for w in words:
                is_cur = w["start"] <= t <= w["end"] + 0.12
                is_past = t > w["end"] + 0.12
                col = (253, 224, 71, 255) if is_cur else ((254, 243, 199, 255) if is_past else (168, 142, 110, 190))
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

