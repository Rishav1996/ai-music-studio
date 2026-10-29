"""Combo 03 (Music Director V2): Rust Typst 0.15 + PyCairo Royal Society Parchment & Gold Leaf.

Theme 03: 1916 Royal Society Parchment, Da Vinci Fountain-Pen Ink & Gold Leaf.
Output: outputs_v2_director/03_Director_Typst_RoyalSociety_Parchment_30s.mp4
"""

from __future__ import annotations

import io
import json
import math
import subprocess
import time
from pathlib import Path

import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import typst

ENGINE_DIR = Path(__file__).resolve().parent
SHOOTOUT_DIR = ENGINE_DIR.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
OUT_DIR = SHOOTOUT_DIR / "outputs_v2_director"

TELEMETRY_PATH = SHARED_DIR / "director_telemetry_30s.json"
AUDIO_WAV = SHARED_DIR / "audio_30s.wav"
W, H, FPS = 1920, 1080, 60


def compile_typst_math_plates(shots: list[dict], out_dir: Path) -> dict[int, Image.Image]:
    """Use Rust Typst 0.15 compiler to engrave a mathematical proof plate per shot."""
    out_dir.mkdir(parents=True, exist_ok=True)
    typst_formulas = {
        1: r'$omega_0 = (2 pi dot 119.68) / 60 approx 12.53 "rad/s" quad arrow.r.double quad "Royal Flying Corps (1916)"$',
        2: r'$arrow(F)_("lift") = 1/2 rho v^2 S C_L quad | quad h(t) = 12,400 "ft" quad ("Centroid" = 3258 "Hz")$',
        3: r'$S(t) = exp(-integral_0^t lambda(u) dif u) arrow.r 0 quad | quad EE[T_("TB")] < 6 "months"$',
        4: r'$dif I_t = beta S_t I_t dif t - gamma I_t dif t + sigma dif W_t quad ("Sanitarium Contagion")$',
        5: r'$PP(T > t_("ward") | "Pneumothorax") > 0 quad arrow.r.double quad "OUTLIER SURVIVAL (4347 Hz)"$',
        6: r'$PP(Y | X = 1) != PP(Y | "do"(X = 1)) quad "under Confounder" Z arrow.r (X, Y)$',
        7: r'$hat(tau)_("RCT") = EE[Y | X=1] - EE[Y | X=0] = EE[Y(1) - Y(0)] quad (R perp Z)$',
    }
    plates: dict[int, Image.Image] = {}
    for s in shots:
        sid = s["id"]
        f_str = typst_formulas.get(sid, typst_formulas[1])
        typ_src = f"""
#set page(width: 430pt, height: 42pt, margin: 4pt, fill: rgb("#1e160d"))
#set text(fill: rgb("#f5e6c8"), size: 12.5pt)
#align(center + horizon)[
  #box(stroke: 1.2pt + rgb("#d4af37"), inset: (x: 10pt, y: 6pt), radius: 5pt, fill: rgb("#271c10"))[
    {f_str}
  ]
]
"""
        typ_file = out_dir / f"shot_{sid}.typ"
        typ_file.write_text(typ_src, encoding="utf-8")
        png_bytes = typst.compile(str(typ_file), format="png", ppi=108.0)
        img = Image.open(io.BytesIO(png_bytes)).convert("RGBA")
        plates[sid] = img
    return plates


def make_parchment_background() -> np.ndarray:
    """Create a rich 1920x1080 aged Da Vinci parchment & dark walnut background (BGRA)."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (x - W * 0.5) / (W * 0.5)
    ny = (y - H * 0.5) / (H * 0.5)
    vignette = np.clip(1.0 - 0.42 * (nx * nx + ny * ny), 0.35, 1.0)

    # Subtle paper grain texture
    rng = np.random.default_rng(1916)
    grain = rng.normal(0.0, 4.5, (H, W)).astype(np.float32)

    r = np.clip(242 * vignette + grain, 35, 252).astype(np.uint8)
    g = np.clip(228 * vignette + grain * 0.9, 28, 242).astype(np.uint8)
    b = np.clip(198 * vignette + grain * 0.7, 18, 215).astype(np.uint8)
    a = np.full((H, W), 255, dtype=np.uint8)

    # PyCairo stores BGRA in memory on little-endian systems
    bgra = np.dstack([b, g, r, a])
    return np.ascontiguousarray(bgra)


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    plates = compile_typst_math_plates(data["shots"], ENGINE_DIR / "_typst_v2_cache")
    base_bgra = make_parchment_background()

    try:
        font_title = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 34)
        font_sub = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 18)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 40)
        font_hero = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 116)
    except Exception:
        font_title = ImageFont.load_default()
        font_sub = font_title
        font_lyric = font_title
        font_hero = font_title

    silent_mp4 = OUT_DIR / "_silent_03.mp4"
    final_mp4 = OUT_DIR / "03_Director_Typst_RoyalSociety_Parchment_30s.mp4"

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

        buf = base_bgra.copy()
        surface = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H, W * 4)
        ctx = cairo.Context(surface)

        # Ornate Royal Society Double Border Frame
        ctx.set_source_rgba(0.18, 0.12, 0.06, 0.85)
        ctx.set_line_width(4.0)
        ctx.rectangle(36, 36, W - 72, H - 72)
        ctx.stroke()

        ctx.set_source_rgba(0.75, 0.58, 0.16, 0.85)
        ctx.set_line_width(2.0)
        ctx.rectangle(46, 46, W - 92, H - 92)
        ctx.stroke()

        # Subtle Leonardo Vitruvian / Astrolabe Construction Lines
        ctx.save()
        ctx.translate(W * 0.5, H * 0.46)
        ctx.set_source_rgba(0.35, 0.24, 0.12, 0.18)
        ctx.set_line_width(1.2)
        ctx.arc(0, 0, 310, 0, math.pi * 2)
        ctx.stroke()
        ctx.arc(0, 0, 230, 0, math.pi * 2)
        ctx.stroke()

        # ==================== SHOTS 1 & 2: DA VINCI / RFC BIPLANE FOUNTAIN-PEN BLUEPRINT ====================
        if sid in (1, 2):
            yaw = 0.35 + math.sin(t * 0.9) * 0.35
            pitch = 0.22 + math.cos(t * 0.7) * 0.1
            # Rotating Brass Compass Ticks
            for k in range(36):
                ang = k * (math.pi / 18) + t * 0.25
                r1 = 295 if k % 3 == 0 else 302
                ctx.move_to(math.cos(ang) * r1, math.sin(ang) * r1)
                ctx.line_to(math.cos(ang) * 310, math.sin(ang) * 310)
            ctx.set_source_rgba(0.45, 0.30, 0.10, 0.55)
            ctx.set_line_width(2.0)
            ctx.stroke()

            # Fountain-Pen Biplane Lines
            for idx_l, ln in enumerate(biplane_lines):
                def proj(x: float, y: float, z: float) -> tuple[float, float]:
                    rx = x * math.cos(yaw) - z * math.sin(yaw)
                    rz = x * math.sin(yaw) + z * math.cos(yaw)
                    ry = y * math.cos(pitch) - rz * math.sin(pitch)
                    return rx * 370, ry * 370

                x1, y1 = proj(ln[0], ln[1], ln[2])
                x2, y2 = proj(ln[3], ln[4], ln[5])
                if idx_l < 8:
                    ctx.set_source_rgba(0.14, 0.09, 0.04, 0.92)
                    ctx.set_line_width(3.6)
                else:
                    ctx.set_source_rgba(0.58, 0.14, 0.12, 0.82)
                    ctx.set_line_width(2.2)
                ctx.move_to(x1, y1)
                ctx.line_to(x2, y2)
                ctx.stroke()

            # Spinning Propeller Sepia Arcs
            for p_idx in range(4):
                ang = t * 14.0 + p_idx * (math.pi * 0.5)
                ctx.arc(0, 10, 82, ang, ang + 0.45)
                ctx.set_source_rgba(0.72, 0.52, 0.12, 0.65)
                ctx.set_line_width(3.0)
                ctx.stroke()

        # ==================== SHOTS 3 & 4: ANATOMICAL BRONCHIAL PLATE & CRIMSON INK WASH ====================
        elif sid in (3, 4):
            for i, seg in enumerate(lung_segs):
                reveal = min(1.0, max(0.0, s_prog * 1.45 - seg["depth"] * 0.10))
                if reveal <= 0 and sid == 3:
                    continue
                if sid == 4:
                    reveal = 1.0
                x1, y1 = seg["x1"] * 430, seg["y1"] * 380
                x2 = (seg["x1"] + (seg["x2"] - seg["x1"]) * reveal) * 430
                y2 = (seg["y1"] + (seg["y2"] - seg["y1"]) * reveal) * 380
                is_tb = seg["depth"] >= 3 and (i + int(t * 3)) % 3 == 0
                if is_tb:
                    ctx.set_source_rgba(0.68, 0.11, 0.16, 0.88)
                else:
                    ctx.set_source_rgba(0.16, 0.11, 0.06, 0.88)
                ctx.set_line_width(max(1.8, (6 - seg["depth"]) * 2.1))
                ctx.move_to(x1, y1)
                ctx.line_to(x2, y2)
                ctx.stroke()

                if is_tb and reveal > 0.8:
                    ctx.arc(x2, y2, 5 + beat_pulse * 4, 0, math.pi * 2)
                    ctx.set_source_rgba(0.75, 0.12, 0.18, 0.45)
                    ctx.fill()

            if sid == 4:
                # Concentric Sepia/Crimson Shockwave Rings on "Coughing"
                for r_idx in range(6):
                    rad = ((t * 220 + r_idx * 85) % 520) + 30
                    alpha = max(0.0, 1.0 - rad / 520.0)
                    ctx.arc(0, 0, rad, 0, math.pi * 2)
                    ctx.set_source_rgba(0.68, 0.11, 0.16, alpha * 0.65)
                    ctx.set_line_width(2.5)
                    ctx.stroke()

        # ==================== SHOT 5: ILLUMINATED GOLD-LEAF ROSETTE ("I SURVIVED.") ====================
        elif sid == 5:
            for r_idx in range(36):
                ang = r_idx * (math.pi / 18) + t * 0.4
                length = 280 + (r_idx % 2) * 140 + beat_pulse * 90
                ctx.move_to(math.cos(ang) * 50, math.sin(ang) * 50)
                ctx.line_to(math.cos(ang) * length, math.sin(ang) * length)
                ctx.set_source_rgba(0.78, 0.58, 0.10, 0.72)
                ctx.set_line_width(3.5 if r_idx % 2 == 0 else 1.8)
                ctx.stroke()

        # ==================== SHOT 6: DICE OF GUESSING -> ROYAL CRIMSON WAX SEAL ====================
        elif sid == 6:
            lock = min(1.0, max(0.0, (s_prog - 0.35) / 0.38))
            for k in range(10):
                ang = k * 0.628 + t * 2.0
                cx = math.cos(ang) * 280
                cy = math.sin(ang * 1.3) * 185
                gx = ((k % 5) - 2) * 175
                gy = (k // 5 - 0.5) * 165
                x = cx * (1 - lock) + gx * lock
                y = cy * (1 - lock) + gy * lock
                ctx.save()
                ctx.translate(x, y)
                ctx.rotate((1 - lock) * (t * 2.5 + k))
                ctx.rectangle(-36, -36, 72, 72)
                ctx.set_source_rgba(0.18, 0.12, 0.06, 0.14)
                ctx.fill_preserve()
                ctx.set_source_rgba(0.55, 0.12, 0.14 if lock < 0.5 else 0.12, 0.85)
                ctx.set_line_width(2.8)
                ctx.stroke()
                ctx.restore()

            if s_prog > 0.42:
                # Crimson Wax Seal Stamp in Center
                ctx.arc(0, 0, 78 + beat_pulse * 8, 0, math.pi * 2)
                ctx.set_source_rgba(0.68, 0.10, 0.14, 0.92)
                ctx.fill_preserve()
                ctx.set_source_rgba(0.85, 0.68, 0.18, 0.95)
                ctx.set_line_width(4.0)
                ctx.stroke()

        # ==================== SHOT 7: KARL PEARSON'S BIOMETRIKA GOLD & EMERALD CURVES ====================
        elif sid == 7:
            ctx.translate(-520, 175)
            # Axes
            ctx.move_to(0, 0)
            ctx.line_to(1040, 0)
            ctx.set_source_rgba(0.15, 0.10, 0.05, 0.9)
            ctx.set_line_width(3.5)
            ctx.stroke()

            # Control Curve
            ctx.move_to(0, 0)
            for idx_x, xv in enumerate(x_grid):
                px = ((xv + 3.5) / 7.0) * 1040
                py = -pdf_ctrl[idx_x] * (640 + bass * 90)
                ctx.line_to(px, py)
            ctx.line_to(1040, 0)
            ctx.close_path()
            ctx.set_source_rgba(0.58, 0.14, 0.14, 0.25)
            ctx.fill_preserve()
            ctx.set_source_rgba(0.58, 0.14, 0.14, 0.92)
            ctx.set_line_width(3.5)
            ctx.stroke()

            # Streptomycin RCT Curve (Gold & Emerald Wash)
            ctx.move_to(0, 0)
            for idx_x, xv in enumerate(x_grid):
                px = ((xv + 3.5) / 7.0) * 1040
                py = -pdf_rct[idx_x] * (660 + rms * 110)
                ctx.line_to(px, py)
            ctx.line_to(1040, 0)
            ctx.close_path()
            ctx.set_source_rgba(0.08, 0.48, 0.32, 0.30)
            ctx.fill_preserve()
            ctx.set_source_rgba(0.06, 0.38, 0.24, 0.95)
            ctx.set_line_width(4.5)
            ctx.stroke()

        ctx.restore()
        surface.flush()

        # Convert BGRA -> RGBA for Pillow typography & Typst plate compositing
        rgba = buf[:, :, [2, 1, 0, 3]]
        pil_img = Image.fromarray(rgba, mode="RGBA")
        draw = ImageDraw.Draw(pil_img)

        # Header Archival Title
        draw.text(
            (72, 58),
            f"ROYAL SOCIETY ARCHIVE · PLATE 0{sid} ({shot['bars'].upper()})",
            font=font_sub,
            fill=(128, 32, 32, 255),
        )
        draw.text(
            (72, 84),
            shot["title"],
            font=font_title,
            fill=(28, 18, 10, 255),
        )

        # Paste Rust Typst Compiled Mathematical Plate at Top-Right
        plate = plates[sid]
        pil_img.paste(plate, (W - plate.width - 64, 54), plate)

        # Shot 5 Hero Text
        if sid == 5:
            bbox = draw.textbbox((0, 0), "I SURVIVED.", font=font_hero)
            tw = bbox[2] - bbox[0]
            draw.text(
                ((W - tw) // 2, 420),
                "I SURVIVED.",
                font=font_hero,
                fill=(142, 24, 28, 255),
            )

        # Active Lyric Calligraphy Banner at Bottom
        active_seg = None
        for seg in data["segments"]:
            if seg["start"] - 0.15 <= t <= seg["end"] + 0.35:
                active_seg = seg
                break

        if active_seg and sid != 5:
            draw.rounded_rectangle(
                [140, H - 155, W - 140, H - 62],
                radius=12,
                fill=(30, 22, 13, 232),
                outline=(212, 175, 55, 255),
                width=3,
            )
            words = active_seg["words"]
            total_txt = " ".join(w["word"] for w in words)
            tb = draw.textbbox((0, 0), total_txt, font=font_lyric)
            cur_x = (W - (tb[2] - tb[0])) // 2
            for w in words:
                is_cur = w["start"] <= t <= w["end"] + 0.12
                is_past = t > w["end"] + 0.12
                col = (253, 224, 71, 255) if is_cur else ((245, 230, 200, 255) if is_past else (148, 132, 110, 200))
                draw.text((cur_x, H - 132), w["word"], font=font_lyric, fill=col)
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
