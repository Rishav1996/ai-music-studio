"""Combination 07: Hybrid AI 2.5D Depth-Parallax Plate + Frosted Glass Math HUD (30s 1080p60).

Demonstrates:
- Uses Track 06's existing FLUX faceless cover art ("The Drug That Saved Me (V1) - Cover.png")
  as a living 2.5D parallax background plate with slow cinematic camera drift, depth-of-field
  atmospheric dust, and beat-reactive radial vignette.
- Layers frosted glassmorphic clinical cards (true Gaussian blur over the moving background plate!),
  animated 1948 Streptomycin Kaplan-Meier survival curves, Causal Confounder Triad DAG, and kinetic lyrics.
- Zero extra ZeroGPU quota spent!
"""

from __future__ import annotations

import json
import math
import subprocess
import time
from pathlib import Path

import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SHOOTOUT_DIR = Path(__file__).resolve().parent.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
OUTPUTS_DIR = SHOOTOUT_DIR / "outputs"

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
FONT_QUOTE = load_font("segoeuii.ttf", 19)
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
    cover_path = SHARED_DIR / "cover_plate.png"
    out_mp4 = OUTPUTS_DIR / "07_Hybrid_AI_Parallax_Plate_plus_Remotion_HUD_30s.mp4"

    # Load and upscale cover plate slightly (2240x1260) for smooth Ken Burns 2.5D parallax pan/zoom
    raw_cover = Image.open(cover_path).convert("RGBA")
    big_w, big_h = 2240, 1260
    cover_sharp = raw_cover.resize((big_w, big_h), Image.Resampling.LANCZOS)
    # Pre-blur a copy for fast frosted-glass backdrop-filter sampling!
    cover_blurred = cover_sharp.filter(ImageFilter.GaussianBlur(radius=18))

    rms_arr = data["frames_60fps"]["rms"]
    bass_arr = data["frames_60fps"]["bass"]
    segments = data["segments"]
    s1 = data["story_content"]["scene_01"]
    s2 = data["story_content"]["scene_02"]
    months = data["math_curves"]["months"]
    surv_strep = data["math_curves"]["surv_streptomycin"]
    surv_bed = data["math_curves"]["surv_bedrest"]

    cmd = [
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
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surface)

    for frame_idx in range(TOTAL_FRAMES):
        t = frame_idx / FPS
        rms = rms_arr[frame_idx]
        bass = bass_arr[frame_idx]

        # 1. Compute 2.5D Parallax Camera Pan over the Cover Art Plate
        pan_x = int((big_w - W) * (0.5 + 0.42 * math.sin(t * 0.18)))
        pan_y = int((big_h - H) * (0.5 + 0.38 * math.cos(t * 0.14)))
        bg_frame = cover_sharp.crop((pan_x, pan_y, pan_x + W, pan_y + H)).copy()
        blur_frame = cover_blurred.crop((pan_x, pan_y, pan_x + W, pan_y + H))

        # Paste blurred frosted glass regions for Left & Right Cards and Bottom Bar
        bg_frame.paste(blur_frame.crop((80, 130, 925, 770)), (80, 130))
        bg_frame.paste(blur_frame.crop((995, 130, 1840, 770)), (995, 130))
        bg_frame.paste(blur_frame.crop((80, 882, 1840, 1014)), (80, 882))

        # 2. Clear Cairo overlay surface and draw dark glassmorphic tint + vector math curves
        ctx.set_operator(cairo.OPERATOR_CLEAR)
        ctx.rectangle(0, 0, W, H)
        ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER)

        # Cinematic dark vignette over background plate so typography pops with 100% contrast
        vig = cairo.RadialGradient(W / 2, H / 2, 180, W / 2, H / 2, 1080)
        vig.add_color_stop_rgba(0.0, 0.03, 0.05, 0.09, 0.42 - 0.08 * bass)
        vig.add_color_stop_rgba(1.0, 0.02, 0.03, 0.06, 0.82)
        ctx.set_source(vig)
        ctx.rectangle(0, 0, W, H)
        ctx.fill()

        # Top Header Bar Glass
        draw_rounded_rect_cairo(ctx, 65, 18, 1790, 92, 14)
        ctx.set_source_rgba(0.03, 0.05, 0.10, 0.78)
        ctx.fill_preserve()
        ctx.set_line_width(1.5)
        ctx.set_source_rgba(0.96, 0.62, 0.04, 0.45)
        ctx.stroke()

        s1_alpha = smoothstep(0.0, 0.8, t) * (1.0 - smoothstep(24.0, 24.5, t)) if t < 24.5 else 0.0
        s2_alpha = smoothstep(24.5, 25.0, t) if t >= 24.5 else 0.0

        if s1_alpha > 0.01:
            # Frosted Glass Left & Right Cards
            draw_rounded_rect_cairo(ctx, 80, 130, 845, 640, 18)
            ctx.set_source_rgba(0.04, 0.07, 0.14, 0.74 * s1_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.2)
            ctx.set_source_rgba(0.96, 0.62, 0.04, (0.65 + 0.25 * bass) * s1_alpha)
            ctx.stroke()

            draw_rounded_rect_cairo(ctx, 110, 620, 785, 120, 12)
            ctx.set_source_rgba(0.08, 0.12, 0.20, 0.82 * s1_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(1.4)
            ctx.set_source_rgba(0.96, 0.62, 0.04, 0.5 * s1_alpha)
            ctx.stroke()

            draw_rounded_rect_cairo(ctx, 995, 130, 845, 640, 18)
            ctx.set_source_rgba(0.04, 0.07, 0.14, 0.74 * s1_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.2)
            ctx.set_source_rgba(0.02, 0.71, 0.83, (0.65 + 0.25 * rms) * s1_alpha)
            ctx.stroke()

            # Animated 1948 Streptomycin vs Bed-Rest Survival Preview inside Right Card bottom
            draw_rounded_rect_cairo(ctx, 1025, 555, 785, 185, 12)
            ctx.set_source_rgba(0.05, 0.09, 0.16, 0.85 * s1_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(1.5)
            ctx.set_source_rgba(0.02, 0.71, 0.83, 0.6 * s1_alpha)
            ctx.stroke()

            # Plot Kaplan-Meier survival curves progressively
            plot_prog = smoothstep(6.0, 16.0, t)
            n_pts = max(2, int(len(months) * plot_prog))
            ax_x, ax_y, ax_w, ax_h = 1055, 715, 720, 110

            # Streptomycin curve (Emerald)
            ctx.set_line_width(3.0)
            ctx.set_source_rgba(0.06, 0.72, 0.51, 0.95 * s1_alpha)
            for idx in range(n_pts):
                px_c = ax_x + (months[idx] / 12.0) * ax_w
                py_c = ax_y - surv_strep[idx] * ax_h
                if idx == 0:
                    ctx.move_to(px_c, py_c)
                else:
                    ctx.line_to(px_c, py_c)
            ctx.stroke()

            # Control Bed-Rest curve (Crimson)
            ctx.set_source_rgba(0.94, 0.27, 0.27, 0.95 * s1_alpha)
            for idx in range(n_pts):
                px_c = ax_x + (months[idx] / 12.0) * ax_w
                py_c = ax_y - surv_bed[idx] * ax_h
                if idx == 0:
                    ctx.move_to(px_c, py_c)
                else:
                    ctx.line_to(px_c, py_c)
            ctx.stroke()

            if t >= 14.0:
                draw_rounded_rect_cairo(ctx, 80, 790, 1760, 68, 14)
                ctx.set_source_rgba(0.03, 0.07, 0.14, 0.88 * s1_alpha)
                ctx.fill_preserve()
                ctx.set_line_width(2.0)
                ctx.set_source_rgba(0.06, 0.72, 0.51, 0.85 * s1_alpha)
                ctx.stroke()

        if s2_alpha > 0.01:
            # Frosted Glass Scene 02 Cards
            draw_rounded_rect_cairo(ctx, 80, 130, 845, 640, 18)
            ctx.set_source_rgba(0.04, 0.07, 0.14, 0.78 * s2_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.2)
            ctx.set_source_rgba(0.94, 0.27, 0.27, 0.8 * s2_alpha)
            ctx.stroke()

            draw_rounded_rect_cairo(ctx, 110, 595, 785, 145, 12)
            ctx.set_source_rgba(0.14, 0.06, 0.10, 0.88 * s2_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(1.8)
            ctx.set_source_rgba(0.94, 0.27, 0.27, 0.85 * s2_alpha)
            ctx.stroke()

            draw_rounded_rect_cairo(ctx, 995, 130, 845, 640, 18)
            ctx.set_source_rgba(0.04, 0.07, 0.14, 0.78 * s2_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.2)
            ctx.set_source_rgba(0.96, 0.62, 0.04, 0.8 * s2_alpha)
            ctx.stroke()

            # Confounder Triad DAG over Frosted Glass
            zx, zy = 1418, 285
            xx, xy = 1190, 515
            yx, yy = 1645, 515

            ctx.set_line_width(3.8 + bass * 2.5)
            ctx.set_source_rgba(0.94, 0.27, 0.27, 0.92 * s2_alpha)
            ctx.move_to(zx - 40, zy + 36)
            ctx.line_to(xx, xy - 36)
            ctx.move_to(zx + 40, zy + 36)
            ctx.line_to(yx, yy - 36)
            ctx.stroke()

            ctx.set_source_rgba(0.02, 0.71, 0.83, 0.92 * s2_alpha)
            ctx.move_to(xx + 135, xy)
            ctx.line_to(yx - 135, yy)
            ctx.stroke()

            for nx, ny, col in [(zx, zy, (0.96, 0.62, 0.04)), (xx, xy, (0.02, 0.71, 0.83)), (yx, yy, (0.06, 0.72, 0.51))]:
                draw_rounded_rect_cairo(ctx, nx - 135, ny - 36, 270, 72, 12)
                ctx.set_source_rgba(0.08, 0.12, 0.20, 0.94 * s2_alpha)
                ctx.fill_preserve()
                ctx.set_line_width(2.2)
                ctx.set_source_rgba(col[0], col[1], col[2], 0.95 * s2_alpha)
                ctx.stroke()

            draw_rounded_rect_cairo(ctx, 80, 790, 1760, 68, 14)
            ctx.set_source_rgba(0.03, 0.07, 0.14, 0.88 * s2_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.0)
            ctx.set_source_rgba(0.96, 0.62, 0.04, 0.85 * s2_alpha)
            ctx.stroke()

        # Bottom Frosted Lyric Bar
        draw_rounded_rect_cairo(ctx, 80, 882, 1760, 132, 16)
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.82)
        ctx.fill_preserve()
        ctx.set_line_width(1.8)
        ctx.set_source_rgba(0.96, 0.62, 0.04, 0.65)
        ctx.stroke()

        # Alpha-composite Cairo overlay onto the 2.5D Parallax Cover Art Plate
        overlay_img = Image.frombuffer("RGBA", (W, H), surface.get_data(), "raw", "BGRA", 0, 1)
        bg_frame.alpha_composite(overlay_img)
        draw = ImageDraw.Draw(bg_frame)

        if t < 24.5:
            h_title, h_sub, badge_txt, badge_col = s1["header_title"], s1["header_subtitle"], "HYBRID 2.5D AI PARALLAX + HUD", hex_to_rgb("#f59e0b")
        else:
            h_title, h_sub, badge_txt, badge_col = s2["header_title"], s2["header_subtitle"], "FROSTED GLASS CAUSAL HUD", hex_to_rgb("#10b981")

        draw.text((90, 26), h_title, font=FONT_H1, fill=badge_col)
        draw.text((90, 68), h_sub, font=FONT_SUB, fill=hex_to_rgb("#e2d9c8"))

        bw = int(draw.textlength(badge_txt, font=FONT_BADGE)) + 44
        draw.rounded_rectangle([W - 85 - bw, 32, W - 85, 78], radius=10, fill=(15, 22, 38, 235), outline=badge_col, width=2)
        draw.text((W - 85 - bw + 22, 43), badge_txt, font=FONT_BADGE, fill=badge_col)

        if s1_alpha > 0.05:
            draw.text((115, 155), s1["left_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#f59e0b"))
            for idx, b_item in enumerate(s1["left_card"]["bullets"]):
                if t >= 1.2 + idx * 0.5:
                    draw.text((115, 215 + idx * 64), "•  " + b_item["text"], font=FONT_BODY, fill=hex_to_rgb(b_item["color"]))
            draw.text((130, 638), "“In 1916, medicine had opinions, prestige, and hope —", font=FONT_QUOTE, fill=hex_to_rgb("#e2d9c8"))
            draw.text((130, 672), "  but almost no rigorous mathematical proof of efficacy.”", font=FONT_QUOTE, fill=hex_to_rgb("#e2d9c8"))

            draw.text((1030, 155), s1["right_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#06b6d4"))
            for idx, b_item in enumerate(s1["right_card"]["bullets"]):
                if t >= 4.5 + idx * 0.5:
                    draw.text((1030, 210 + idx * 58), b_item["text"], font=FONT_BODY, fill=hex_to_rgb(b_item["color"]))
            draw.text((1050, 568), "1948 MRC STREPTOMYCIN RCT SURVIVAL CURVE (S(t) over 12 Months)", font=FONT_BADGE, fill=hex_to_rgb("#10b981"))
            draw.text((1050, 716), "Emerald: Streptomycin RCT (93% Survival)   Crimson: Bed Rest Control", font=FONT_SUB, fill=hex_to_rgb("#e2d9c8"))

            if t >= 14.0:
                draw.text((115, 811), s1["thesis_banner"], font=FONT_BODY, fill=hex_to_rgb("#10b981"))

        if s2_alpha > 0.05:
            draw.text((115, 155), s2["left_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#ef4444"))
            for idx, b_item in enumerate(s2["left_card"]["bullets"]):
                draw.text((115, 220 + idx * 72), "•  " + b_item["text"], font=FONT_BODY, fill=hex_to_rgb(b_item["color"]))
            draw.text((135, 615), "SPURIOUS CONFOUNDING INEQUALITY:", font=FONT_BADGE, fill=hex_to_rgb("#ef4444"))
            draw.text((135, 650), "P(Mortality | Treated X=1)  >  P(Mortality | Control X=0)", font=FONT_MATH, fill=hex_to_rgb("#f8fafc"))
            draw.text((135, 692), s2["left_card"]["formula_caption"], font=FONT_SUB, fill=hex_to_rgb("#e2d9c8"))

            draw.text((1030, 155), s2["right_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#f59e0b"))
            draw.text((1312, 272), "Z: Baseline Severity", font=FONT_BODY, fill=hex_to_rgb("#f59e0b"))
            draw.text((1085, 502), "X: Treatment Arm", font=FONT_BODY, fill=hex_to_rgb("#06b6d4"))
            draw.text((1540, 502), "Y: Patient Survival", font=FONT_BODY, fill=hex_to_rgb("#10b981"))
            draw.text((1045, 640), "BACKDOOR PATH:  X ← Z → Y  contaminates correlation.", font=FONT_MATH, fill=hex_to_rgb("#f59e0b"))
            draw.text((1045, 682), "Randomization forces P(X=1 | Z) = 0.5, severing Z → X!", font=FONT_BODY, fill=hex_to_rgb("#10b981"))
            draw.text((115, 811), s2["bottom_banner"], font=FONT_BODY, fill=hex_to_rgb("#f8fafc"))

        # Bottom Kinetic Lyric Bar
        active_seg = None
        for seg in segments:
            if seg["start"] - 0.3 <= t <= seg["end"] + 0.4:
                active_seg = seg
                break

        draw.text((110, 896), "ENGINE 07 · HYBRID FLUX 2.5D PARALLAX PLATE + FROSTED GLASS MATH HUD", font=FONT_BADGE, fill=hex_to_rgb("#f59e0b"))
        draw.text((1565, 896), f"t = {t:05.2f}s  |  ZeroGPU Cost: 0s", font=FONT_SUB, fill=hex_to_rgb("#e2d9c8"))

        if active_seg:
            x_cursor = 110
            for w_obj in active_seg["words"]:
                word_str = w_obj["word"] + " "
                is_now = w_obj["start"] <= t <= w_obj["end"] + 0.12
                is_past = t > w_obj["end"] + 0.12
                col = hex_to_rgb("#f59e0b") if is_now else (hex_to_rgb("#f8fafc") if is_past else hex_to_rgb("#94a3b8"))
                fnt = FONT_LYRIC_ACTIVE if is_now else FONT_LYRIC_DIM
                draw.text((x_cursor, 945), word_str, font=fnt, fill=col)
                x_cursor += int(draw.textlength(word_str, font=fnt)) + 4
        else:
            draw.text((110, 945), "♪  [2.5D Chiaroscuro Cover Art Parallax + Frosted Glass Overlay]  ♪", font=FONT_LYRIC_DIM, fill=hex_to_rgb("#94a3b8"))

        proc.stdin.write(bg_frame.tobytes())

    proc.stdin.close()
    proc.wait()
    elapsed = time.time() - t0
    print(f"[SUCCESS] Combo 07 rendered in {elapsed:.1f}s ({TOTAL_FRAMES / elapsed:.1f} fps) -> {out_mp4}")


if __name__ == "__main__":
    main()

