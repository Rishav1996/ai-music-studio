"""Combo 07 (Music Director V2): Caravaggio Chiaroscuro Living Oil Painting & OpenCV Relighting.

Theme 07: Track 06 FLUX Cover Art 2.5D Multi-Plane Camera Rig, Dynamic Relighting, Rain & Embers.
Output: outputs_v2_director/07_Director_25D_Chiaroscuro_OilPainting_30s.mp4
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
COVER_PATH = SHARED_DIR / "cover_plate.png"
AUDIO_WAV = SHARED_DIR / "audio_30s.wav"
W, H, FPS = 1920, 1080, 60


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Load and prepare oversized 2.5D Cover Plate (sharp + bokeh-blurred version for rack focus)
    cover_bgr = cv2.imread(str(COVER_PATH))
    big_w, big_h = 2300, 1300
    cover_sharp = cv2.resize(cover_bgr, (big_w, big_h), interpolation=cv2.INTER_CUBIC)
    cover_bokeh = cv2.GaussianBlur(cover_sharp, (31, 31), 0)

    # Precompute diagonal cathedral god-ray mask for Shot 5 & 7
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    beam_dist = np.abs((xx * 0.65 - yy) - 180.0) / 380.0
    god_ray_mask = np.clip(1.0 - beam_dist, 0.0, 1.0) ** 2.2

    try:
        font_title = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 32)
        font_sub = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 17)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 40)
        font_hero = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 122)
    except Exception:
        font_title = ImageFont.load_default()
        font_sub = font_title
        font_lyric = font_title
        font_hero = font_title

    silent_mp4 = OUT_DIR / "_silent_07.mp4"
    final_mp4 = OUT_DIR / "07_Director_25D_Chiaroscuro_OilPainting_30s.mp4"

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
    months = data["geometry"]["months"]
    surv_strepto = data["geometry"]["surv_strepto"]
    surv_ctrl = data["geometry"]["surv_control"]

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

        # 2.5D Ken Burns Camera Pan + Beat Zoom
        cx_off = int((big_w - W) * (0.5 + 0.38 * math.sin(t * 0.35)))
        cy_off = int((big_h - H) * (0.5 + 0.38 * math.cos(t * 0.28)))
        crop_s = cover_sharp[cy_off : cy_off + H, cx_off : cx_off + W]
        crop_b = cover_bokeh[cy_off : cy_off + H, cx_off : cx_off + W]

        # Rack focus blend based on shot vocal_ratio
        bokeh_weight = 0.55 if sid in (3, 4, 6) else 0.25
        frame_bgr = cv2.addWeighted(crop_s, 1.0 - bokeh_weight, crop_b, bokeh_weight, 0)

        # Dynamic Chiaroscuro Color Grading per Shot
        f_float = frame_bgr.astype(np.float32)
        if sid in (1, 2):
            # Warm Golden-Hour Oil Glaze
            f_float[:, :, 2] *= 1.12
            f_float[:, :, 1] *= 0.96
            f_float[:, :, 0] *= 0.78
        elif sid in (3, 4):
            # Cold Sanitarium Moonlight + Crimson Under-glow
            f_float[:, :, 0] *= 1.18
            f_float[:, :, 1] *= 0.68
            f_float[:, :, 2] *= 0.82
        elif sid == 5:
            # Cathedral Sunbeam God-Ray!
            ray = god_ray_mask * (95.0 + beat_pulse * 55.0)
            f_float[:, :, 2] += ray * 1.2
            f_float[:, :, 1] += ray * 0.95
            f_float[:, :, 0] += ray * 0.35
        elif sid == 7:
            # Emerald & Gold Concert Chiaroscuro
            ray = god_ray_mask * (55.0 + bass * 45.0)
            f_float[:, :, 1] += ray * 1.1
            f_float[:, :, 2] += ray * 0.75

        # Darken slightly so foreground oil-painted vectors & calligraphy shine
        f_float *= 0.68
        bgr_u8 = np.clip(f_float, 0, 255).astype(np.uint8)
        a_ch = np.full((H, W, 1), 255, dtype=np.uint8)
        bgra = np.ascontiguousarray(np.concatenate([bgr_u8, a_ch], axis=2))

        surface = cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_ARGB32, W, H, W * 4)
        ctx = cairo.Context(surface)

        # Atmospheric Rain (Shots 3-4) or Rising Golden Embers (Shots 1, 2, 5, 7)
        for p_i in range(45):
            seed = p_i * 73.19
            if sid in (3, 4):
                rx = (seed * 29.0 - t * 220) % W
                ry = (seed * 43.0 + t * 680) % H
                ctx.move_to(rx, ry)
                ctx.line_to(rx - 14, ry + 42)
                ctx.set_source_rgba(0.65, 0.82, 0.98, 0.32)
                ctx.set_line_width(1.6)
                ctx.stroke()
            else:
                ex = (seed * 31.0 + math.sin(t + p_i) * 40) % W
                ey = (seed * 53.0 - t * (55 + (p_i % 5) * 18)) % H
                ctx.arc(ex, ey, 2.2 + (p_i % 3) * 1.5, 0, math.pi * 2)
                ctx.set_source_rgba(0.98, 0.82, 0.32, 0.38)
                ctx.fill()

        ctx.save()
        ctx.translate(W * 0.5, H * 0.45)

        if sid in (1, 2):
            yaw = math.sin(t * 0.8) * 0.38 + 0.25
            for idx_l, ln in enumerate(biplane_lines):
                x1 = (ln[0] * math.cos(yaw) - ln[2] * math.sin(yaw)) * 340
                y1 = ln[1] * 340
                x2 = (ln[3] * math.cos(yaw) - ln[5] * math.sin(yaw)) * 340
                y2 = ln[4] * 340
                ctx.set_source_rgba(0.98, 0.82, 0.35, 0.88)
                ctx.set_line_width(3.0 if idx_l < 8 else 1.8)
                ctx.move_to(x1, y1)
                ctx.line_to(x2, y2)
                ctx.stroke()
        elif sid in (3, 4):
            for i, seg in enumerate(lung_segs):
                is_tb = seg["depth"] >= 3 and (i + int(t * 3)) % 3 == 0
                ctx.set_source_rgba(0.98, 0.25, 0.35 if is_tb else 0.88, 0.85)
                ctx.set_line_width(max(1.8, (6 - seg["depth"]) * 2.0))
                ctx.move_to(seg["x1"] * 390, seg["y1"] * 350)
                ctx.line_to(seg["x2"] * 390, seg["y2"] * 350)
                ctx.stroke()
        elif sid == 7:
            # 1948 Streptomycin vs Bed-Rest Kaplan-Meier Survival Ribbons over Chiaroscuro Canvas!
            ctx.translate(-480, 175)
            ctx.move_to(0, 0)
            ctx.line_to(960, 0)
            ctx.set_source_rgba(0.95, 0.85, 0.55, 0.65)
            ctx.set_line_width(2.5)
            ctx.stroke()

            # Control Bed-Rest Curve
            for idx_m, m_val in enumerate(months):
                px = (m_val / 12.0) * 960
                py = -surv_ctrl[idx_m] * 320
                if idx_m == 0:
                    ctx.move_to(px, py)
                else:
                    ctx.line_to(px, py)
            ctx.set_source_rgba(0.98, 0.32, 0.38, 0.92)
            ctx.set_line_width(4.5)
            ctx.stroke()

            # Streptomycin Survival Curve (93% Survival!)
            for idx_m, m_val in enumerate(months):
                px = (m_val / 12.0) * 960
                py = -surv_strepto[idx_m] * 320
                if idx_m == 0:
                    ctx.move_to(px, py)
                else:
                    ctx.line_to(px, py)
            ctx.set_source_rgba(0.18, 0.95, 0.68, 0.98)
            ctx.set_line_width(5.5)
            ctx.stroke()

        ctx.restore()
        surface.flush()

        rgba = bgra[:, :, [2, 1, 0, 3]]
        pil_img = Image.fromarray(rgba, mode="RGBA")
        draw = ImageDraw.Draw(pil_img)

        draw.rounded_rectangle([54, 36, W - 54, 118], radius=12, fill=(14, 10, 8, 210), outline=(217, 119, 6, 220), width=2)
        draw.text((82, 46), f"07 · CARAVAGGIO CHIAROSCURO LIVING OIL PAINTING · {shot['bars']}", font=font_sub, fill=(251, 191, 36, 255))
        draw.text((82, 70), shot["title"], font=font_title, fill=(254, 243, 199, 255))
        draw.text((W - 650, 62), shot["math_badge"], font=font_sub, fill=(253, 224, 71, 255))

        if sid == 5:
            bbox = draw.textbbox((0, 0), "I SURVIVED.", font=font_hero)
            draw.text(((W - (bbox[2] - bbox[0])) // 2, 430), "I SURVIVED.", font=font_hero, fill=(254, 240, 138, 255))

        active_seg = None
        for seg in data["segments"]:
            if seg["start"] - 0.15 <= t <= seg["end"] + 0.35:
                active_seg = seg
                break

        if active_seg and sid != 5:
            draw.rounded_rectangle([140, H - 148, W - 140, H - 54], radius=16, fill=(14, 10, 8, 222), outline=(251, 191, 36, 220), width=2)
            words = active_seg["words"]
            total_txt = " ".join(w["word"] for w in words)
            tb = draw.textbbox((0, 0), total_txt, font=font_lyric)
            cur_x = (W - (tb[2] - tb[0])) // 2
            for w in words:
                is_cur = w["start"] <= t <= w["end"] + 0.12
                is_past = t > w["end"] + 0.12
                col = (253, 224, 71, 255) if is_cur else ((254, 243, 199, 255) if is_past else (168, 152, 132, 185))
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

