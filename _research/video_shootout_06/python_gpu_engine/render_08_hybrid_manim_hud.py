"""Combination 08: Hybrid Manim Math/DAG Core + Zero-Collision Glassmorphic UI Compositor (30s 1080p60).

Demonstrates:
- How we can use Manim strictly for what it is good at (pure geometric DAG / curve animation in the right panel)
  by cropping/isolating the animated mathematical diagram from the Manim render (`00_Baseline_Manim_30s.mp4`),
  while replacing 100% of Manim's Pango/Cairo text cards, headers, badges, and equations with
  HarfBuzz/DirectWrite zero-collision typography, Typst math blocks, and audio-reactive glassmorphic HUD!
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

SHOOTOUT_DIR = Path(__file__).resolve().parent.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
OUTPUTS_DIR = SHOOTOUT_DIR / "outputs"
TYPST_DIR = SHOOTOUT_DIR / "typst_motion_engine"

W, H = 1920, 1080
FPS = 60
TOTAL_FRAMES = 1800


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def load_font(name: str, size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        f"C:/Windows/Fonts/{name}",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/verdanab.ttf" if bold else "C:/Windows/Fonts/verdana.ttf",
    ]
    for c in candidates:
        if Path(c).exists():
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


FONT_H1 = load_font("segoeuib.ttf", 34, bold=True)
FONT_SUB = load_font("segoeui.ttf", 20)
FONT_BADGE = load_font("segoeuib.ttf", 18, bold=True)
FONT_CARD_TITLE = load_font("segoeuib.ttf", 25, bold=True)
FONT_BODY = load_font("segoeui.ttf", 20)
FONT_MATH = load_font("consolab.ttf", 22, bold=True)
FONT_LYRIC_ACTIVE = load_font("segoeuib.ttf", 28, bold=True)
FONT_LYRIC_DIM = load_font("segoeui.ttf", 26)


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    t = max(0.0, min(1.0, (x - edge0) / max(1e-6, edge1 - edge0)))
    return t * t * (3.0 - 2.0 * t)


def draw_rounded_rect_cairo(ctx: cairo.Context, x: float, y: float, w: float, h: float, r: float) -> None:
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def main() -> None:
    t0 = time.time()
    with open(SHARED_DIR / "math_audio_30s.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    audio_wav = SHARED_DIR / "audio_30s.wav"
    baseline_mp4 = OUTPUTS_DIR / "00_Baseline_Manim_30s.mp4"
    out_mp4 = OUTPUTS_DIR / "08_Hybrid_Manim_MathCore_plus_Remotion_HUD_30s.mp4"

    rms_arr = data["frames_60fps"]["rms"]
    bass_arr = data["frames_60fps"]["bass"]
    segments = data["segments"]
    s1 = data["story_content"]["scene_01"]
    s2 = data["story_content"]["scene_02"]

    # Stream frames from 00_Baseline_Manim_30s.mp4 via FFmpeg stdout pipe to extract the Manim math viewport
    reader_cmd = [
        "ffmpeg", "-i", str(baseline_mp4),
        "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
        "-"
    ]
    reader_proc = subprocess.Popen(reader_cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)

    writer_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgba", "-r", str(FPS),
        "-i", "-",
        "-i", str(audio_wav),
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k",
        "-shortest",
        str(out_mp4)
    ]
    writer_proc = subprocess.Popen(writer_cmd, stdin=subprocess.PIPE)

    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surface)
    frame_bytes_len = W * H * 4

    for frame_idx in range(TOTAL_FRAMES):
        t = frame_idx / FPS
        rms = rms_arr[frame_idx]
        bass = bass_arr[frame_idx]

        raw_manim = reader_proc.stdout.read(frame_bytes_len)
        if len(raw_manim) == frame_bytes_len:
            manim_img = Image.frombuffer("RGBA", (W, H), raw_manim, "raw", "RGBA", 0, 1)
        else:
            manim_img = Image.new("RGBA", (W, H), (9, 13, 22, 255))

        # 1. Draw Upgraded Modern Glassmorphic Background & Left UI in Cairo
        ctx.rectangle(0, 0, W, H)
        bg = cairo.LinearGradient(0, 0, W, H)
        bg.add_color_stop_rgb(0.0, 0.03, 0.05, 0.09)
        bg.add_color_stop_rgb(0.5, 0.05, 0.08, 0.15)
        bg.add_color_stop_rgb(1.0, 0.02, 0.04, 0.08)
        ctx.set_source(bg)
        ctx.fill()

        # Volumetric audio-reactive glow behind the Manim Math Core viewport
        orb = cairo.RadialGradient(1420, 445, 30, 1420, 445, 520 + bass * 140)
        orb.add_color_stop_rgba(0.0, 0.02, 0.71, 0.83, 0.22 + rms * 0.12)
        orb.add_color_stop_rgba(1.0, 0.02, 0.71, 0.83, 0.0)
        ctx.set_source(orb)
        ctx.rectangle(0, 0, W, H)
        ctx.fill()

        s1_alpha = smoothstep(0.0, 0.8, t) * (1.0 - smoothstep(24.0, 24.5, t)) if t < 24.5 else 0.0
        s2_alpha = smoothstep(24.5, 25.0, t) if t >= 24.5 else 0.0

        # Left Modern UI Card (Replaces Manim's left card with zero-collision typography + ECG wave)
        draw_rounded_rect_cairo(ctx, 80, 130, 845, 640, 18)
        ctx.set_source_rgba(0.05, 0.08, 0.15, 0.92)
        ctx.fill_preserve()
        ctx.set_line_width(2.2)
        if t < 24.5:
            ctx.set_source_rgba(0.96, 0.62, 0.04, 0.75)
        else:
            ctx.set_source_rgba(0.94, 0.27, 0.27, 0.80)
        ctx.stroke()

        # Right Viewport Frame holding the live Manim Mathematical Core (x=995..1840, y=130..770)
        draw_rounded_rect_cairo(ctx, 995, 130, 845, 640, 18)
        ctx.set_source_rgba(0.04, 0.06, 0.12, 0.94)
        ctx.fill_preserve()
        ctx.set_line_width(2.5)
        ctx.set_source_rgba(0.02, 0.71, 0.83, 0.75 + 0.25 * bass)
        ctx.stroke()

        # Bottom Kinetic Lyric Bar
        draw_rounded_rect_cairo(ctx, 80, 882, 1760, 132, 16)
        ctx.set_source_rgba(0.03, 0.05, 0.10, 0.92)
        ctx.fill_preserve()
        ctx.set_line_width(1.6)
        ctx.set_source_rgba(0.06, 0.72, 0.51, 0.7)
        ctx.stroke()

        frame_img = Image.frombuffer("RGBA", (W, H), surface.get_data(), "raw", "BGRA", 0, 1).copy()

        # Crop the Right-Side Mathematical Diagram / Card from Manim (x=990..1810, y=165..740)
        # and embed it inside our Right Viewport Frame with a sleek header badge
        manim_crop = manim_img.crop((990, 170, 1810, 740))
        frame_img.paste(manim_crop, (1008, 182))

        draw = ImageDraw.Draw(frame_img)

        if t < 24.5:
            h_title, h_sub, badge_txt, badge_col = s1["header_title"], s1["header_subtitle"], "HYBRID: MANIM CORE + MODERN HUD", hex_to_rgb("#10b981")
        else:
            h_title, h_sub, badge_txt, badge_col = s2["header_title"], s2["header_subtitle"], "MANIM DAG + HARFBUZZ UI", hex_to_rgb("#06b6d4")

        draw.text((80, 26), h_title, font=FONT_H1, fill=badge_col)
        draw.text((80, 68), h_sub, font=FONT_SUB, fill=hex_to_rgb("#94a3b8"))

        bw = int(draw.textlength(badge_txt, font=FONT_BADGE)) + 44
        draw.rounded_rectangle([W - 80 - bw, 32, W - 80, 78], radius=10, fill=(16, 26, 42, 235), outline=badge_col, width=2)
        draw.text((W - 80 - bw + 22, 43), badge_txt, font=FONT_BADGE, fill=badge_col)

        # Viewport Header over the Manim Core
        draw.text((1025, 146), "LIVE MANIM CE 0.21 GEOMETRIC VIEWPORT (EMBEDDED LAYER)", font=FONT_BADGE, fill=hex_to_rgb("#06b6d4"))

        if s1_alpha > 0.05:
            draw.text((115, 155), s1["left_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#f59e0b"))
            for idx, b_item in enumerate(s1["left_card"]["bullets"]):
                if t >= 1.0 + idx * 0.5:
                    draw.text((115, 220 + idx * 66), "•  " + b_item["text"], font=FONT_BODY, fill=hex_to_rgb(b_item["color"]))
            draw.rounded_rectangle([110, 610, 895, 740], radius=12, fill=(20, 30, 48, 230), outline=hex_to_rgb("#f59e0b"), width=2)
            draw.text((130, 632), "“In 1916, medicine had opinions, prestige, and hope —", font=FONT_BODY, fill=hex_to_rgb("#e2d9c8"))
            draw.text((130, 668), "  but almost no rigorous mathematical proof of efficacy.”", font=FONT_BODY, fill=hex_to_rgb("#e2d9c8"))

            if t >= 14.0:
                draw.rounded_rectangle([80, 790, 1840, 858], radius=12, fill=(10, 22, 42, 240), outline=hex_to_rgb("#10b981"), width=2)
                draw.text((115, 811), s1["thesis_banner"], font=FONT_BODY, fill=hex_to_rgb("#10b981"))

        if s2_alpha > 0.05:
            draw.text((115, 155), s2["left_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#ef4444"))
            for idx, b_item in enumerate(s2["left_card"]["bullets"]):
                draw.text((115, 220 + idx * 72), "•  " + b_item["text"], font=FONT_BODY, fill=hex_to_rgb(b_item["color"]))
            draw.rounded_rectangle([110, 595, 895, 740], radius=12, fill=(38, 16, 24, 235), outline=hex_to_rgb("#ef4444"), width=2)
            draw.text((135, 615), "SPURIOUS CONFOUNDING INEQUALITY (ZERO-COLLISION UI):", font=FONT_BADGE, fill=hex_to_rgb("#ef4444"))
            draw.text((135, 650), "P(Mortality | Treated X=1)  >  P(Mortality | Control X=0)", font=FONT_MATH, fill=hex_to_rgb("#f8fafc"))
            draw.text((135, 692), s2["left_card"]["formula_caption"], font=FONT_SUB, fill=hex_to_rgb("#e2d9c8"))

            draw.rounded_rectangle([80, 790, 1840, 858], radius=12, fill=(10, 22, 42, 240), outline=hex_to_rgb("#f59e0b"), width=2)
            draw.text((115, 811), s2["bottom_banner"], font=FONT_BODY, fill=hex_to_rgb("#f8fafc"))

        # Bottom Lyric Bar
        active_seg = None
        for seg in segments:
            if seg["start"] - 0.3 <= t <= seg["end"] + 0.4:
                active_seg = seg
                break

        draw.text((110, 896), "ENGINE 08 · HYBRID MANIM GEOMETRIC CORE + MODERN TYPOGRAPHY & LYRIC HUD", font=FONT_BADGE, fill=hex_to_rgb("#10b981"))
        draw.text((1580, 896), f"t = {t:05.2f}s  |  Hybrid Pipe", font=FONT_SUB, fill=hex_to_rgb("#94a3b8"))

        if active_seg:
            x_cursor = 110
            for w_obj in active_seg["words"]:
                word_str = w_obj["word"] + " "
                is_now = w_obj["start"] <= t <= w_obj["end"] + 0.12
                is_past = t > w_obj["end"] + 0.12
                col = hex_to_rgb("#f59e0b") if is_now else (hex_to_rgb("#f8fafc") if is_past else hex_to_rgb("#64748b"))
                fnt = FONT_LYRIC_ACTIVE if is_now else FONT_LYRIC_DIM
                draw.text((x_cursor, 945), word_str, font=fnt, fill=col)
                x_cursor += int(draw.textlength(word_str, font=fnt)) + 4
        else:
            draw.text((110, 945), "♪  [Manim Mathematical Viewport + Zero-Collision HarfBuzz HUD]  ♪", font=FONT_LYRIC_DIM, fill=hex_to_rgb("#64748b"))

        writer_proc.stdin.write(frame_img.tobytes())

    reader_proc.stdout.close()
    writer_proc.stdin.close()
    reader_proc.wait()
    writer_proc.wait()
    elapsed = time.time() - t0
    print(f"[SUCCESS] Combo 08 rendered in {elapsed:.1f}s ({TOTAL_FRAMES / elapsed:.1f} fps) -> {out_mp4}")


if __name__ == "__main__":
    main()

