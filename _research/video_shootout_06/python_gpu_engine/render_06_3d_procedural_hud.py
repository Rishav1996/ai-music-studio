"""Combination 06: 3D Procedural Extruded Geometry, Volumetric Perspective Camera & Vector HUD (30s 1080p60).

Demonstrates:
- True 3D perspective camera projection (yaw/pitch orbital drift + beat-reactive dolly zoom) over a 3D clinical lattice.
- 3D volumetric DNA / Streptomycin molecular helix during Scene 01 (1916 Sanitarium & antibiotic discovery).
- 3D Extruded Causal Directed Acyclic Graph (DAG) in perspective space during Scene 02 (Z -> X, Z -> Y, X -> Y) with glowing pulses traveling in 3D coordinates.
- Composited with razor-sharp 2D clinical typography and glassmorphic HUD cards.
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
    ]
    for c in candidates:
        if Path(c).exists():
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


FONT_H1 = load_font("segoeuib.ttf", 34, bold=True)
FONT_SUB = load_font("segoeui.ttf", 20)
FONT_BADGE = load_font("segoeuib.ttf", 18, bold=True)
FONT_CARD_TITLE = load_font("segoeuib.ttf", 24, bold=True)
FONT_BODY = load_font("segoeui.ttf", 19)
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


def project_3d(pts: np.ndarray, yaw: float, pitch: float, cam_dist: float = 5.5, fov: float = 950.0, cx: float = 960.0, cy: float = 490.0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Projects (N, 3) 3D coordinates into 2D screen space with depth z."""
    cy_rot, sy_rot = math.cos(yaw), math.sin(yaw)
    cp_rot, sp_rot = math.cos(pitch), math.sin(pitch)

    x, y, z = pts[:, 0], pts[:, 1], pts[:, 2]
    # Rotate around Y
    x1 = x * cy_rot + z * sy_rot
    z1 = -x * sy_rot + z * cy_rot
    # Rotate around X
    y2 = y * cp_rot - z1 * sp_rot
    z2 = y * sp_rot + z1 * cp_rot + cam_dist

    z2 = np.maximum(z2, 0.5)
    sx = cx + (x1 / z2) * fov
    sy = cy - (y2 / z2) * fov
    return sx, sy, z2


def draw_3d_extruded_box(ctx: cairo.Context, center_3d: tuple[float, float, float], size_3d: tuple[float, float, float], yaw: float, pitch: float, color_hex: str, alpha: float, cx: float = 1415.0, cy: float = 445.0) -> tuple[float, float]:
    bx, by, bz = center_3d
    dx, dy, dz = size_3d[0] / 2, size_3d[1] / 2, size_3d[2] / 2
    corners = np.array([
        [bx - dx, by - dy, bz - dz],
        [bx + dx, by - dy, bz - dz],
        [bx + dx, by + dy, bz - dz],
        [bx - dx, by + dy, bz - dz],
        [bx - dx, by - dy, bz + dz],
        [bx + dx, by - dy, bz + dz],
        [bx + dx, by + dy, bz + dz],
        [bx - dx, by + dy, bz + dz],
    ])
    sx, sy, _ = project_3d(corners, yaw, pitch, cam_dist=5.2, fov=820.0, cx=cx, cy=cy)
    r, g, b = hex_to_float(color_hex)

    # Back face
    ctx.set_source_rgba(r * 0.2, g * 0.2, b * 0.2, 0.75 * alpha)
    ctx.move_to(sx[4], sy[4])
    for i in [5, 6, 7]:
        ctx.line_to(sx[i], sy[i])
    ctx.close_path()
    ctx.fill_preserve()
    ctx.set_line_width(1.2)
    ctx.set_source_rgba(r, g, b, 0.45 * alpha)
    ctx.stroke()

    # Connecting 3D extrusion edges
    for i in range(4):
        ctx.move_to(sx[i], sy[i])
        ctx.line_to(sx[i + 4], sy[i + 4])
    ctx.stroke()

    # Front face
    ctx.set_source_rgba(0.06, 0.10, 0.18, 0.92 * alpha)
    ctx.move_to(sx[0], sy[0])
    for i in [1, 2, 3]:
        ctx.line_to(sx[i], sy[i])
    ctx.close_path()
    ctx.fill_preserve()
    ctx.set_line_width(2.4)
    ctx.set_source_rgba(r, g, b, 0.95 * alpha)
    ctx.stroke()

    return float(np.mean(sx[:4])), float(np.mean(sy[:4]))


def main() -> None:
    t0 = time.time()
    with open(SHARED_DIR / "math_audio_30s.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    audio_wav = SHARED_DIR / "audio_30s.wav"
    out_mp4 = OUTPUTS_DIR / "06_Polyglot_3D_Procedural_Geometry_HUD_30s.mp4"

    rms_arr = data["frames_60fps"]["rms"]
    bass_arr = data["frames_60fps"]["bass"]
    segments = data["segments"]
    s1 = data["story_content"]["scene_01"]
    s2 = data["story_content"]["scene_02"]

    # Pre-build 3D floor grid points
    grid_lines = []
    for gx in np.linspace(-4.5, 4.5, 19):
        grid_lines.append(np.array([[gx, -1.65, -3.5], [gx, -1.65, 3.5]]))
    for gz in np.linspace(-3.5, 3.5, 15):
        grid_lines.append(np.array([[-4.5, -1.65, gz], [4.5, -1.65, gz]]))
    grid_pts = np.vstack(grid_lines)

    # 3D Molecular Double Helix points for Scene 01 Centerpiece
    theta_helix = np.linspace(0, 4 * math.pi, 44)
    helix_y = np.linspace(-1.2, 1.3, 44)
    helix_1 = np.column_stack([0.65 * np.cos(theta_helix), helix_y, 0.65 * np.sin(theta_helix)])
    helix_2 = np.column_stack([0.65 * np.cos(theta_helix + math.pi), helix_y, 0.65 * np.sin(theta_helix + math.pi)])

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

        # 1. Deep 3D Studio Background
        ctx.rectangle(0, 0, W, H)
        bg = cairo.LinearGradient(0, 0, 0, H)
        bg.add_color_stop_rgb(0.0, 0.02, 0.03, 0.06)
        bg.add_color_stop_rgb(0.6, 0.04, 0.07, 0.13)
        bg.add_color_stop_rgb(1.0, 0.02, 0.04, 0.08)
        ctx.set_source(bg)
        ctx.fill()

        # 2. Render 3D Perspective Floor Horizon Grid
        yaw_cam = math.sin(t * 0.35) * 0.28
        pitch_cam = 0.22 + math.cos(t * 0.25) * 0.05
        sx_g, sy_g, _ = project_3d(grid_pts, yaw_cam, pitch_cam, cam_dist=5.5 - bass * 0.25, fov=900.0, cx=960.0, cy=540.0)
        ctx.set_line_width(1.1)
        ctx.set_source_rgba(0.02, 0.71, 0.83, 0.16 + 0.12 * rms)
        for i in range(0, len(sx_g), 2):
            ctx.move_to(sx_g[i], sy_g[i])
            ctx.line_to(sx_g[i + 1], sy_g[i + 1])
        ctx.stroke()

        # Scene Crossfade
        s1_alpha = smoothstep(0.0, 0.8, t) * (1.0 - smoothstep(24.0, 24.5, t)) if t < 24.5 else 0.0
        s2_alpha = smoothstep(24.5, 25.0, t) if t >= 24.5 else 0.0

        # 3. Scene 01: 3D Rotating Streptomycin / Clinical Double Helix in Center + Flanking HUD Panels
        if s1_alpha > 0.01:
            # Left & Right Translucent 3D HUD Panels
            draw_rounded_rect_cairo(ctx, 70, 125, 690, 645, 16)
            ctx.set_source_rgba(0.05, 0.08, 0.15, 0.86 * s1_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.0)
            ctx.set_source_rgba(0.96, 0.62, 0.04, 0.65 * s1_alpha)
            ctx.stroke()

            draw_rounded_rect_cairo(ctx, 1160, 125, 690, 645, 16)
            ctx.set_source_rgba(0.05, 0.08, 0.15, 0.86 * s1_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.0)
            ctx.set_source_rgba(0.02, 0.71, 0.83, 0.65 * s1_alpha)
            ctx.stroke()

            # Center 3D Viewport Frame (x=785..1135)
            draw_rounded_rect_cairo(ctx, 785, 125, 350, 645, 16)
            ctx.set_source_rgba(0.03, 0.05, 0.10, 0.78 * s1_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(1.5)
            ctx.set_source_rgba(0.06, 0.72, 0.51, (0.45 + 0.35 * bass) * s1_alpha)
            ctx.stroke()

            # Project & Draw 3D Double Helix inside center viewport
            h_yaw = t * 1.15
            sx1, sy1, z1 = project_3d(helix_1, h_yaw, 0.15, cam_dist=3.6, fov=620.0, cx=960.0, cy=435.0)
            sx2, sy2, z2 = project_3d(helix_2, h_yaw, 0.15, cam_dist=3.6, fov=620.0, cx=960.0, cy=435.0)

            # Base-pair rungs
            ctx.set_line_width(1.5)
            for idx in range(0, len(sx1), 2):
                ctx.set_source_rgba(0.55, 0.36, 0.96, 0.45 * s1_alpha)
                ctx.move_to(sx1[idx], sy1[idx])
                ctx.line_to(sx2[idx], sy2[idx])
                ctx.stroke()

            # Helix strands with depth-sorted spheres
            for idx in range(len(sx1)):
                rad1 = max(2.0, (14.0 / z1[idx]) * (1.0 + 0.25 * bass))
                ctx.set_source_rgba(0.02, 0.71, 0.83, 0.9 * s1_alpha)
                ctx.arc(sx1[idx], sy1[idx], rad1, 0, 2 * math.pi)
                ctx.fill()

                rad2 = max(2.0, (14.0 / z2[idx]) * (1.0 + 0.25 * rms))
                ctx.set_source_rgba(0.96, 0.62, 0.04, 0.9 * s1_alpha)
                ctx.arc(sx2[idx], sy2[idx], rad2, 0, 2 * math.pi)
                ctx.fill()

            # Thesis Banner
            if t >= 14.0:
                draw_rounded_rect_cairo(ctx, 70, 792, 1780, 68, 14)
                ctx.set_source_rgba(0.04, 0.08, 0.15, 0.92 * s1_alpha)
                ctx.fill_preserve()
                ctx.set_line_width(2.0)
                ctx.set_source_rgba(0.06, 0.72, 0.51, 0.85 * s1_alpha)
                ctx.stroke()

        # 4. Scene 02: 3D Extruded Causal Confounder Triad in Perspective Space
        s2_node_screen = {}
        if s2_alpha > 0.01:
            # Left Card: Observational Trap
            draw_rounded_rect_cairo(ctx, 70, 125, 810, 645, 16)
            ctx.set_source_rgba(0.05, 0.08, 0.15, 0.88 * s2_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.2)
            ctx.set_source_rgba(0.94, 0.27, 0.27, 0.75 * s2_alpha)
            ctx.stroke()

            draw_rounded_rect_cairo(ctx, 100, 595, 750, 145, 12)
            ctx.set_source_rgba(0.14, 0.07, 0.11, 0.88 * s2_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(1.8)
            ctx.set_source_rgba(0.94, 0.27, 0.27, 0.85 * s2_alpha)
            ctx.stroke()

            # Right 3D Stage Container
            draw_rounded_rect_cairo(ctx, 910, 125, 940, 645, 16)
            ctx.set_source_rgba(0.04, 0.07, 0.13, 0.85 * s2_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.2)
            ctx.set_source_rgba(0.96, 0.62, 0.04, 0.75 * s2_alpha)
            ctx.stroke()

            # 3D Extruded Nodes for Z (Severity), X (Treatment), Y (Survival)
            dag_yaw = math.sin((t - 24.5) * 0.9) * 0.32
            dag_pitch = 0.18 + math.cos((t - 24.5) * 0.7) * 0.08

            pos_z = (0.0, 0.85, 0.0)
            pos_x = (-1.35, -0.55, 0.25)
            pos_y = (1.35, -0.55, -0.25)

            # Project centers first for 3D beam connections
            centers_3d = np.array([pos_z, pos_x, pos_y])
            csx, csy, _ = project_3d(centers_3d, dag_yaw, dag_pitch, cam_dist=5.2, fov=820.0, cx=1380.0, cy=435.0)

            # Draw 3D Glowing Energy Beams between nodes
            ctx.set_line_width(4.0 + bass * 3.0)
            ctx.set_source_rgba(0.94, 0.27, 0.27, 0.9 * s2_alpha)
            ctx.move_to(csx[0], csy[0])
            ctx.line_to(csx[1], csy[1])
            ctx.move_to(csx[0], csy[0])
            ctx.line_to(csx[2], csy[2])
            ctx.stroke()

            ctx.set_source_rgba(0.02, 0.71, 0.83, 0.9 * s2_alpha)
            ctx.move_to(csx[1], csy[1])
            ctx.line_to(csx[2], csy[2])
            ctx.stroke()

            # Traveling 3D Signal Photons along causal edges
            pulse_p = ((t - 24.5) * 1.4) % 1.0
            for idx_a, idx_b, pcol in [(0, 1, (0.94, 0.27, 0.27)), (0, 2, (0.94, 0.27, 0.27)), (1, 2, (0.02, 0.71, 0.83))]:
                px_s = csx[idx_a] + (csx[idx_b] - csx[idx_a]) * pulse_p
                py_s = csy[idx_a] + (csy[idx_b] - csy[idx_a]) * pulse_p
                ctx.set_source_rgba(pcol[0], pcol[1], pcol[2], 0.95 * s2_alpha)
                ctx.arc(px_s, py_s, 7.0 + bass * 4.0, 0, 2 * math.pi)
                ctx.fill()

            # Draw the 3D Extruded Boxes
            s2_node_screen["Z"] = draw_3d_extruded_box(ctx, pos_z, (1.55, 0.48, 0.35), dag_yaw, dag_pitch, "#f59e0b", s2_alpha, cx=1380.0, cy=435.0)
            s2_node_screen["X"] = draw_3d_extruded_box(ctx, pos_x, (1.45, 0.48, 0.35), dag_yaw, dag_pitch, "#06b6d4", s2_alpha, cx=1380.0, cy=435.0)
            s2_node_screen["Y"] = draw_3d_extruded_box(ctx, pos_y, (1.45, 0.48, 0.35), dag_yaw, dag_pitch, "#10b981", s2_alpha, cx=1380.0, cy=435.0)

            # Bottom Banner
            draw_rounded_rect_cairo(ctx, 70, 792, 1780, 68, 14)
            ctx.set_source_rgba(0.04, 0.08, 0.15, 0.92 * s2_alpha)
            ctx.fill_preserve()
            ctx.set_line_width(2.0)
            ctx.set_source_rgba(0.96, 0.62, 0.04, 0.85 * s2_alpha)
            ctx.stroke()

        # Bottom Lyric Container
        draw_rounded_rect_cairo(ctx, 70, 882, 1780, 132, 16)
        ctx.set_source_rgba(0.03, 0.05, 0.10, 0.90)
        ctx.fill_preserve()
        ctx.set_line_width(1.5)
        ctx.set_source_rgba(0.55, 0.36, 0.96, 0.65)
        ctx.stroke()

        # Convert to PIL for Typography Overlay
        buf = surface.get_data()
        img = Image.frombuffer("RGBA", (W, H), buf, "raw", "BGRA", 0, 1).copy()
        draw = ImageDraw.Draw(img)

        if t < 24.5:
            h_title, h_sub, badge_txt, badge_col = s1["header_title"], s1["header_subtitle"], "3D PROCEDURAL GEOMETRY + HUD", hex_to_rgb("#f59e0b")
        else:
            h_title, h_sub, badge_txt, badge_col = s2["header_title"], s2["header_subtitle"], "3D CAUSAL DAG TOPOLOGY", hex_to_rgb("#8b5cf6")

        draw.text((70, 26), h_title, font=FONT_H1, fill=badge_col)
        draw.text((70, 68), h_sub, font=FONT_SUB, fill=hex_to_rgb("#94a3b8"))

        bw = int(draw.textlength(badge_txt, font=FONT_BADGE)) + 44
        draw.rounded_rectangle([W - 70 - bw, 32, W - 70, 78], radius=10, fill=(20, 24, 42, 230), outline=badge_col, width=2)
        draw.text((W - 70 - bw + 22, 43), badge_txt, font=FONT_BADGE, fill=badge_col)

        if s1_alpha > 0.05:
            draw.text((100, 150), s1["left_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#f59e0b"))
            for idx, b_item in enumerate(s1["left_card"]["bullets"]):
                if t >= 1.2 + idx * 0.5:
                    draw.text((100, 210 + idx * 66), "• " + b_item["text"][:48], font=FONT_BODY, fill=hex_to_rgb(b_item["color"]))
            draw.text((100, 575), "“In 1916, medicine had opinions and prestige,", font=FONT_SUB, fill=hex_to_rgb("#e2d9c8"))
            draw.text((100, 605), " but zero mathematical proof of efficacy.”", font=FONT_SUB, fill=hex_to_rgb("#e2d9c8"))

            # Center 3D Viewport Label
            draw.text((815, 148), "3D STREPTOMYCIN HELIX", font=FONT_BADGE, fill=hex_to_rgb("#10b981"))
            draw.text((830, 715), f"3D Yaw: {h_yaw:.2f} rad", font=FONT_SUB, fill=hex_to_rgb("#94a3b8"))

            draw.text((1190, 150), s1["right_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#06b6d4"))
            for idx, b_item in enumerate(s1["right_card"]["bullets"]):
                if t >= 4.8 + idx * 0.5:
                    draw.text((1190, 210 + idx * 66), b_item["text"][:48], font=FONT_BODY, fill=hex_to_rgb(b_item["color"]))
            q_col = hex_to_rgb("#f59e0b") if t >= 11.0 else hex_to_rgb("#06b6d4")
            draw.text((1190, 575), "CORE QUESTION: How do we isolate true effect τ", font=FONT_BODY, fill=q_col)
            draw.text((1190, 605), "from selection bias & natural remission?", font=FONT_BODY, fill=q_col)

            if t >= 14.0:
                draw.text((105, 813), s1["thesis_banner"], font=FONT_BODY, fill=hex_to_rgb("#10b981"))

        if s2_alpha > 0.05:
            draw.text((100, 150), s2["left_card"]["title"], font=FONT_CARD_TITLE, fill=hex_to_rgb("#ef4444"))
            for idx, b_item in enumerate(s2["left_card"]["bullets"]):
                draw.text((100, 215 + idx * 72), "• " + b_item["text"], font=FONT_BODY, fill=hex_to_rgb(b_item["color"]))
            draw.text((120, 615), "SPURIOUS CONFOUNDING INEQUALITY:", font=FONT_BADGE, fill=hex_to_rgb("#ef4444"))
            draw.text((120, 650), "P(Mortality | X=1) > P(Mortality | X=0)", font=FONT_MATH, fill=hex_to_rgb("#f8fafc"))
            draw.text((120, 692), s2["left_card"]["formula_caption"], font=FONT_SUB, fill=hex_to_rgb("#e2d9c8"))

            draw.text((940, 150), "3D EXTRUDED CAUSAL CONFOUNDER TRIAD (X ← Z → Y)", font=FONT_CARD_TITLE, fill=hex_to_rgb("#f59e0b"))
            for nid, nlabel, ncol in [("Z", "Z: Severity", "#f59e0b"), ("X", "X: Treatment", "#06b6d4"), ("Y", "Y: Survival", "#10b981")]:
                if nid in s2_node_screen:
                    nx, ny = s2_node_screen[nid]
                    tw = draw.textlength(nlabel, font=FONT_BADGE)
                    draw.text((nx - tw / 2, ny - 11), nlabel, font=FONT_BADGE, fill=hex_to_rgb(ncol))

            draw.text((955, 655), "3D Backdoor Path X ← Z → Y biasses naive trials.", font=FONT_MATH, fill=hex_to_rgb("#f59e0b"))
            draw.text((955, 695), "Randomization P(X=1|Z)=0.5 severs Z → X in 3D space!", font=FONT_BODY, fill=hex_to_rgb("#10b981"))
            draw.text((105, 813), s2["bottom_banner"], font=FONT_BODY, fill=hex_to_rgb("#f8fafc"))

        # Bottom Lyric Bar
        active_seg = None
        for seg in segments:
            if seg["start"] - 0.3 <= t <= seg["end"] + 0.4:
                active_seg = seg
                break

        draw.text((100, 896), "ENGINE 06 · 3D PROCEDURAL EXTRUDED GEOMETRY & CAMERA + VECTOR HUD", font=FONT_BADGE, fill=hex_to_rgb("#8b5cf6"))
        draw.text((1580, 896), f"t = {t:05.2f}s  |  3D FOV 60fps", font=FONT_SUB, fill=hex_to_rgb("#94a3b8"))

        if active_seg:
            x_cursor = 100
            for w_obj in active_seg["words"]:
                word_str = w_obj["word"] + " "
                is_now = w_obj["start"] <= t <= w_obj["end"] + 0.12
                is_past = t > w_obj["end"] + 0.12
                col = hex_to_rgb("#f59e0b") if is_now else (hex_to_rgb("#f8fafc") if is_past else hex_to_rgb("#64748b"))
                fnt = FONT_LYRIC_ACTIVE if is_now else FONT_LYRIC_DIM
                draw.text((x_cursor, 945), word_str, font=fnt, fill=col)
                x_cursor += int(draw.textlength(word_str, font=fnt)) + 4
        else:
            draw.text((100, 945), "♪  [3D Perspective Telemetry — Royal Flying Corps 1916]  ♪", font=FONT_LYRIC_DIM, fill=hex_to_rgb("#64748b"))

        proc.stdin.write(img.tobytes())

    proc.stdin.close()
    proc.wait()
    elapsed = time.time() - t0
    print(f"[SUCCESS] Combo 06 rendered in {elapsed:.1f}s ({TOTAL_FRAMES / elapsed:.1f} fps) -> {out_mp4}")


if __name__ == "__main__":
    main()

