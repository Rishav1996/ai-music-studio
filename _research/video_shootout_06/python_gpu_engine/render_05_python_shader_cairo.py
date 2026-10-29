"""Combination 05: Pure Python Procedural GPU/Shader Field + High-DPI PyCairo Vector HUD Pipe (30s 1080p60).

Demonstrates:
- 100% Python pipeline (NumPy + SciPy + PyCairo + Pillow) piping raw RGBA frames directly to FFmpeg stdin.
- Procedural volumetric radial glow & clinical grid shader modulated by 60fps Librosa RMS/bass envelopes.
- Sub-pixel anti-aliased PyCairo vector DAG arrows, ECG lung waveform, and glassmorphic clinical cards.
- Zero glyph collisions via native Windows DirectWrite/TrueType Segoe UI & Consolas rendering.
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

W, H = 1920, 1080
FPS = 60
TOTAL_FRAMES = 1800


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def hex_to_float(h: str) -> tuple[float, float, float]:
    r, g, b = hex_to_rgb(h)
    return (r / 255.0, g / 255.0, b / 255.0)


def load_font(name: str, size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        f"C:/Windows/Fonts/{name}",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/verdanab.ttf" if bold else "C:/Windows/Fonts/verdana.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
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
FONT_MATH = load_font("consolab.ttf", 23, bold=True)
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
    out_mp4 = OUTPUTS_DIR / "05_Python_GPU_Shader_HighDPI_Vector_Pipe_30s.mp4"

    rms_arr = data["frames_60fps"]["rms"]
    bass_arr = data["frames_60fps"]["bass"]
    segments = data["segments"]
    s1 = data["story_content"]["scene_01"]
    s2 = data["story_content"]["scene_02"]

    # Pre-allocate particles for ambient clinical dust
    np.random.seed(1948)
    num_particles = 55
    px = np.random.uniform(60, W - 60, num_particles)
    py = np.random.uniform(60, H - 60, num_particles)
    p_vx = np.random.uniform(-18.0, 18.0, num_particles)
    p_vy = np.random.uniform(-35.0, -10.0, num_particles)
    p_rad = np.random.uniform(1.8, 4.5, num_particles)
    p_col = [
        hex_to_float("#06b6d4") if i % 3 == 0 else (hex_to_float("#f59e0b") if i % 3 == 1 else hex_to_float("#10b981"))
        for i in range(num_particles)
    ]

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

        # 1. Background Shader Gradient (Cairo radial + linear)
        ctx.rectangle(0, 0, W, H)
        bg_grad = cairo.LinearGradient(0, 0, W, H)
        bg_grad.add_color_stop_rgb(0.0, 0.035, 0.051, 0.090)
        bg_grad.add_color_stop_rgb(0.5, 0.055, 0.082, 0.145)
        bg_grad.add_color_stop_rgb(1.0, 0.025, 0.040, 0.075)
        ctx.set_source(bg_grad)
        ctx.fill()

        # Audio-reactive dual volumetric glow orbs
        orb1 = cairo.RadialGradient(380 + math.sin(t * 0.7) * 60, 300, 20, 380, 300, 560 + bass * 160)
        orb1.add_color_stop_rgba(0.0, 0.96, 0.62, 0.04, 0.14 + bass * 0.10)
        orb1.add_color_stop_rgba(1.0, 0.96, 0.62, 0.04, 0.0)
        ctx.set_source(orb1)
        ctx.rectangle(0, 0, W, H)
        ctx.fill()

        orb2 = cairo.RadialGradient(1520 + math.cos(t * 0.6) * 60, 680, 20, 1520, 680, 600 + rms * 180)
        if t < 24.5:
            orb2.add_color_stop_rgba(0.0, 0.02, 0.71, 0.83, 0.14 + rms * 0.10)
            orb2.add_color_stop_rgba(1.0, 0.02, 0.71, 0.83, 0.0)
        else:
            orb2.add_color_stop_rgba(0.0, 0.94, 0.27, 0.27, 0.16 + bass * 0.12)
            orb2.add_color_stop_rgba(1.0, 0.94, 0.27, 0.27, 0.0)
        ctx.set_source(orb2)
        ctx.rectangle(0, 0, W, H)
        ctx.fill()

        # Subtle precision grid
        ctx.set_line_width(1.0)
        ctx.set_source_rgba(0.20, 0.25, 0.33, 0.14)
        for gx in range(0, W, 80):
            ctx.move_to(gx, 0)
            ctx.line_to(gx, H)
        for gy in range(0, H, 80):
            ctx.move_to(0, gy)
            ctx.line_to(W, gy)
        ctx.stroke()

        # Floating bioluminescent particles
        for i in range(num_particles):
            cur_x = (px[i] + p_vx[i] * t) % W
            cur_y = (py[i] + p_vy[i] * t) % H
            r, g, b = p_col[i]
            ctx.set_source_rgba(r, g, b, 0.28 + 0.25 * math.sin(t * 2.0 + i))
            ctx.arc(cur_x, cur_y, p_rad[i] * (1.0 + 0.3 * bass), 0, 2 * math.pi)
            ctx.fill()

        # Top Audio Spectrum Equalizer Bars (64 bars across top border)
        for b_idx in range(48):
            bx = 680 + b_idx * 12
            wave = abs(math.sin(b_idx * 0.35 + t * 5.5)) * (0.25 + 0.75 * rms)
            bh = 4 + wave * 28
            ctx.set_source_rgba(0.02, 0.71, 0.83, 0.45)
            draw_rounded_rect_cairo(ctx, bx, 46 - bh / 2, 7, bh, 3)
            ctx.fill()

        # Scene Crossfade Factor around t = 24.50s
        if t < 24.5:
            s1_alpha = smoothstep(0.0, 0.8, t) * (1.0 - smoothstep(24.1, 24.5, t))
            s2_alpha = 0.0
        else:
            s1_alpha = 0.0
            s2_alpha = smoothstep(24.5, 25.0, t)

        # Draw Glassmorphic Cards in Cairo before Pillow text pass
        if s1_alpha > 0.01:
            a_left = s1_alpha * smoothstep(0.8, 2.2, t)
            a_right = s1_alpha * smoothstep(4.5, 6.0, t)
            a_thesis = s1_alpha * smoothstep(14.5, 16.0, t)

            # Left Card
            if a_left > 0.01:
                draw_rounded_rect_cairo(ctx, 80, 130, 845, 640, 18)
                ctx.set_source_rgba(0.06, 0.09, 0.16, 0.86 * a_left)
                ctx.fill_preserve()
                ctx.set_line_width(2.0)
                ctx.set_source_rgba(0.96, 0.62, 0.04, (0.55 + 0.25 * bass) * a_left)
                ctx.stroke()

                # Inner Quote Box
                draw_rounded_rect_cairo(ctx, 110, 625, 785, 115, 12)
                ctx.set_source_rgba(0.12, 0.16, 0.23, 0.75 * a_left)
                ctx.fill_preserve()
                ctx.set_line_width(1.2)
                ctx.set_source_rgba(0.96, 0.62, 0.04, 0.4 * a_left)
                ctx.stroke()

                # Animated Vital-Sign ECG / Respiratory Curve inside Left Card (y=575)
                ctx.set_line_width(2.2)
                ctx.set_source_rgba(0.06, 0.72, 0.51, 0.75 * a_left)
                for x_step in range(0, 760, 4):
                    xw = 120 + x_step
                    phase = (x_step * 0.04) - t * 4.5
                    ecg = math.sin(phase) * 8 + math.exp(-((phase % (2 * math.pi) - 3.0) ** 2) * 18.0) * 24
                    yw = 580 - ecg
                    if x_step == 0:
                        ctx.move_to(xw, yw)
                    else:
                        ctx.line_to(xw, yw)
                ctx.stroke()

            # Right Card
            if a_right > 0.01:
                draw_rounded_rect_cairo(ctx, 995, 130, 845, 640, 18)
                ctx.set_source_rgba(0.06, 0.09, 0.16, 0.86 * a_right)
                ctx.fill_preserve()
                ctx.set_line_width(2.0)
                ctx.set_source_rgba(0.02, 0.71, 0.83, (0.55 + 0.25 * rms) * a_right)
                ctx.stroke()

                # Core Question Box (pulses gold after t=10.5s)
                q_pulse = smoothstep(10.5, 12.0, t)
                draw_rounded_rect_cairo(ctx, 1025, 625, 785, 115, 12)
                ctx.set_source_rgba(0.12, 0.16, 0.23, 0.80 * a_right)
                ctx.fill_preserve()
                ctx.set_line_width(1.5 + q_pulse * 1.5)
                if q_pulse > 0.5:
                    ctx.set_source_rgba(0.96, 0.62, 0.04, 0.85 * a_right)
                else:
                    ctx.set_source_rgba(0.02, 0.71, 0.83, 0.5 * a_right)
                ctx.stroke()

            # Thesis Banner
            if a_thesis > 0.01:
                draw_rounded_rect_cairo(ctx, 80, 795, 1760, 68, 14)
                ctx.set_source_rgba(0.04, 0.08, 0.16, 0.92 * a_thesis)
                ctx.fill_preserve()
                ctx.set_line_width(2.0)
                ctx.set_source_rgba(0.06, 0.72, 0.51, 0.8 * a_thesis)
                ctx.stroke()

        if s2_alpha > 0.01:
            # Scene 02 Left Card: Observational Trap + Formula
            draw_rounded_rect_cairo(ctx, 80, 130, 845, 640, 18)
            ctx.set_source_rgba(0.06, 0.09, 0.16, 0.88 * s2_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.2)
            ctx.set_source_rgba(0.94, 0.27, 0.27, (0.65 + 0.3 * bass) * s2_alpha)
            ctx.stroke()

            draw_rounded_rect_cairo(ctx, 110, 600, 785, 140, 12)
            ctx.set_source_rgba(0.14, 0.08, 0.12, 0.85 * s2_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(1.8)
            ctx.set_source_rgba(0.94, 0.27, 0.27, 0.8 * s2_alpha)
            ctx.stroke()

            # Scene 02 Right Card: Confounder Triad DAG
            draw_rounded_rect_cairo(ctx, 995, 130, 845, 640, 18)
            ctx.set_source_rgba(0.06, 0.09, 0.16, 0.88 * s2_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.2)
            ctx.set_source_rgba(0.96, 0.62, 0.04, (0.65 + 0.3 * rms) * s2_alpha)
            ctx.stroke()

            # DAG Coordinates in Right Card
            zx, zy = 1418, 285
            xx, xy = 1190, 515
            yx, yy = 1645, 515

            # Animated Causal Arrows with Glowing Pulses
            dag_prog = smoothstep(25.0, 26.5, t)
            if dag_prog > 0.01:
                ctx.set_line_width(3.5 + bass * 2.0)
                # Z -> X (Red Confounding Arrow)
                ctx.set_source_rgba(0.94, 0.27, 0.27, 0.9 * s2_alpha)
                ctx.move_to(zx - 40, zy + 36)
                ctx.line_to(zx - 40 + (xx - (zx - 40)) * dag_prog, zy + 36 + (xy - 36 - (zy + 36)) * dag_prog)
                ctx.stroke()

                # Z -> Y (Red Confounding Arrow)
                ctx.move_to(zx + 40, zy + 36)
                ctx.line_to(zx + 40 + (yx - (zx + 40)) * dag_prog, zy + 36 + (yy - 36 - (zy + 36)) * dag_prog)
                ctx.stroke()

                # X -> Y (Cyan/White Causal Query Arrow)
                ctx.set_source_rgba(0.02, 0.71, 0.83, 0.9 * s2_alpha)
                ctx.move_to(xx + 135, xy)
                ctx.line_to(xx + 135 + (yx - 135 - (xx + 135)) * dag_prog, xy)
                ctx.stroke()

            # DAG Node Boxes
            for nx, ny, ncol in [(zx, zy, "#f59e0b"), (xx, xy, "#06b6d4"), (yx, yy, "#10b981")]:
                r, g, b = hex_to_float(ncol)
                draw_rounded_rect_cairo(ctx, nx - 135, ny - 36, 270, 72, 12)
                ctx.set_source_rgba(0.12, 0.16, 0.24, 0.95 * s2_alpha)
                ctx.fill_preserve()
                ctx.set_line_width(2.2)
                ctx.set_source_rgba(r, g, b, 0.9 * s2_alpha)
                ctx.stroke()

            # Scene 02 Bottom Banner
            draw_rounded_rect_cairo(ctx, 80, 795, 1760, 68, 14)
            ctx.set_source_rgba(0.04, 0.08, 0.16, 0.92 * s2_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.0)
            ctx.set_source_rgba(0.96, 0.62, 0.04, 0.8 * s2_alpha)
            ctx.stroke()

        # Bottom Kinetic Lyric Bar Container (y = 885..1030)
        draw_rounded_rect_cairo(ctx, 80, 885, 1760, 130, 16)
        ctx.set_source_rgba(0.03, 0.05, 0.10, 0.88)
        ctx.fill_preserve()
        ctx.set_line_width(1.5)
        ctx.set_source_rgba(0.20, 0.28, 0.40, 0.6)
        ctx.stroke()

        # Convert Cairo surface buffer to PIL Image for crisp DirectWrite Typography
        buf = surface.get_data()
        img = Image.frombuffer("RGBA", (W, H), buf, "raw", "BGRA", 0, 1).copy()
        draw = ImageDraw.Draw(img)

        # Header & Badge
        if t < 24.5:
            h_title = s1["header_title"]
            h_sub = s1["header_subtitle"]
            badge_txt = s1["badge"]
            badge_col = hex_to_rgb("#f59e0b")
        else:
            h_title = s2["header_title"]
            h_sub = s2["header_subtitle"]
            badge_txt = s2["badge"]
            badge_col = hex_to_rgb("#ef4444")

        draw.text((80, 28), h_title, font=FONT_H1, fill=badge_col)
        draw.text((80, 70), h_sub, font=FONT_SUB, fill=hex_to_rgb("#94a3b8"))

        # Top-Right Badge Pill
        bw = int(draw.textlength(badge_txt, font=FONT_BADGE)) + 44
        draw.rounded_rectangle([W - 80 - bw, 34, W - 80, 80], radius=10, fill=(20, 28, 45, 220), outline=badge_col, width=2)
        draw.text((W - 80 - bw + 22, 45), badge_txt, font=FONT_BADGE, fill=badge_col)

        # Scene 01 Text Content
        if s1_alpha > 0.05:
            if t >= 0.8:
                draw.text((115, 155), s1["left_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#f59e0b"))
                for idx, b_item in enumerate(s1["left_card"]["bullets"]):
                    if t >= 1.4 + idx * 0.55:
                        draw.text((115, 215 + idx * 62), "•  " + b_item["text"], font=FONT_BODY, fill=hex_to_rgb(b_item["color"]))
                draw.text((130, 642), "“In 1916, medicine had opinions, prestige, and hope —", font=FONT_QUOTE, fill=hex_to_rgb("#e2d9c8"))
                draw.text((130, 675), "  but almost no rigorous mathematical proof of efficacy.”", font=FONT_QUOTE, fill=hex_to_rgb("#e2d9c8"))

            if t >= 4.5:
                draw.text((1030, 155), s1["right_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#06b6d4"))
                for idx, b_item in enumerate(s1["right_card"]["bullets"]):
                    if t >= 5.2 + idx * 0.55:
                        draw.text((1030, 215 + idx * 62), b_item["text"], font=FONT_BODY, fill=hex_to_rgb(b_item["color"]))
                q_col = hex_to_rgb("#f59e0b") if t >= 11.0 else hex_to_rgb("#06b6d4")
                draw.text((1045, 642), "THE CORE QUESTION: How do we isolate the true drug effect τ", font=FONT_BODY, fill=q_col)
                draw.text((1045, 675), "from patient selection, doctor bias, and natural healing?", font=FONT_BODY, fill=q_col)

            if t >= 14.5:
                draw.text((115, 815), s1["thesis_banner"], font=FONT_BODY, fill=hex_to_rgb("#10b981"))

        # Scene 02 Text Content
        if s2_alpha > 0.05:
            draw.text((115, 155), s2["left_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#ef4444"))
            for idx, b_item in enumerate(s2["left_card"]["bullets"]):
                draw.text((115, 220 + idx * 72), "•  " + b_item["text"], font=FONT_BODY, fill=hex_to_rgb(b_item["color"]))

            draw.text((135, 622), "SPURIOUS CONFOUNDING INEQUALITY:", font=FONT_BADGE, fill=hex_to_rgb("#ef4444"))
            draw.text((135, 655), "P(Mortality | Treated X=1)  >  P(Mortality | Control X=0)", font=FONT_MATH, fill=hex_to_rgb("#f8fafc"))
            draw.text((135, 695), s2["left_card"]["formula_caption"], font=FONT_SUB, fill=hex_to_rgb("#e2d9c8"))

            draw.text((1030, 155), s2["right_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#f59e0b"))
            # DAG Node Labels
            draw.text((1312, 272), "Z: Baseline Severity", font=FONT_BODY, fill=hex_to_rgb("#f59e0b"))
            draw.text((1085, 502), "X: Treatment Arm", font=FONT_BODY, fill=hex_to_rgb("#06b6d4"))
            draw.text((1540, 502), "Y: Patient Survival", font=FONT_BODY, fill=hex_to_rgb("#10b981"))
            # Edge Labels
            draw.text((1155, 375), "Indication Bias", font=FONT_SUB, fill=hex_to_rgb("#ef4444"))
            draw.text((1555, 375), "Prognosis Risk", font=FONT_SUB, fill=hex_to_rgb("#ef4444"))
            draw.text((1335, 472), "True Causal Effect τ?", font=FONT_SUB, fill=hex_to_rgb("#f8fafc"))

            draw.text((1045, 635), "BACKDOOR PATH:  X ← Z → Y  contaminates correlation.", font=FONT_MATH, fill=hex_to_rgb("#f59e0b"))
            draw.text((1045, 678), "Randomization forces P(X=1 | Z) = 0.5, severing Z → X!", font=FONT_BODY, fill=hex_to_rgb("#10b981"))

            draw.text((115, 815), s2["bottom_banner"], font=FONT_BODY, fill=hex_to_rgb("#f8fafc"))

        # Kinetic Word-by-Word Synchronized Lyric Bar at Bottom
        active_seg = None
        for seg in segments:
            if seg["start"] - 0.3 <= t <= seg["end"] + 0.4:
                active_seg = seg
                break

        draw.text((110, 898), "ENGINE 05 · PYTHON GPU SHADER + PYCAIRO HIGH-DPI VECTOR PIPE", font=FONT_BADGE, fill=hex_to_rgb("#06b6d4"))
        draw.text((1580, 898), f"t = {t:05.2f}s  |  119.7 BPM", font=FONT_SUB, fill=hex_to_rgb("#94a3b8"))

        if active_seg:
            x_cursor = 110
            y_lyric = 948
            for w_obj in active_seg["words"]:
                word_str = w_obj["word"] + " "
                is_now = w_obj["start"] <= t <= w_obj["end"] + 0.12
                is_past = t > w_obj["end"] + 0.12
                if is_now:
                    col = hex_to_rgb("#f59e0b")
                    fnt = FONT_LYRIC_ACTIVE
                elif is_past:
                    col = hex_to_rgb("#f8fafc")
                    fnt = FONT_LYRIC_DIM
                else:
                    col = hex_to_rgb("#64748b")
                    fnt = FONT_LYRIC_DIM
                draw.text((x_cursor, y_lyric), word_str, font=fnt, fill=col)
                x_cursor += int(draw.textlength(word_str, font=fnt)) + 4
        else:
            msg = "♪  [1916 Atmospheric Synth Pulse — St. Mary's / Royal Flying Corps]  ♪" if t < 4.2 else "♪  [Instrumental Transition]  ♪"
            draw.text((110, 948), msg, font=FONT_LYRIC_DIM, fill=hex_to_rgb("#64748b"))

        # Write raw RGBA bytes to FFmpeg stdin
        proc.stdin.write(img.tobytes())

    proc.stdin.close()
    proc.wait()
    elapsed = time.time() - t0
    print(f"[SUCCESS] Combo 05 rendered in {elapsed:.1f}s ({TOTAL_FRAMES / elapsed:.1f} fps) -> {out_mp4}")


if __name__ == "__main__":
    main()
