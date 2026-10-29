"""Round 3 — 03_MV_GraphicNovel_MotionComic_30s.mp4
Spider-Verse / Linkin Park Living Graphic Novel & Motion-Comic Music Video (Rust Typst + PyCairo + OpenCV).
- Dynamic angled comic-book panel borders, Ben-Day halftone dots, anime action speed-lines,
  articulated ink-and-watercolor characters, and Rust Typst engraved mathematical emblems.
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
import typst

ENGINE_DIR = Path(__file__).resolve().parent
SHOOTOUT_DIR = ENGINE_DIR.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
OUT_DIR = SHOOTOUT_DIR / "outputs_v3_character_mv"
sys.path.insert(0, str(SHARED_DIR))

from character_world_rig import render_character_world_frame

TELEMETRY_PATH = SHARED_DIR / "director_telemetry_30s.json"
AUDIO_WAV = SHARED_DIR / "audio_30s.wav"
W, H, FPS = 1920, 1080, 60


def compile_typst_comic_emblem(out_png: Path) -> np.ndarray:
    """Compile a crisp mathematical emblem via Rust Typst compiler for Shots 6 & 7."""
    typ_code = """
#set page(width: 440pt, height: 48pt, margin: 4pt, fill: rgb("#fef08a"))
#set text(font: "Segoe UI", size: 15pt, fill: rgb("#090d16"), weight: "bold")
#align(center + horizon)[
  $ hat(tau)_("RCT") = E[Y(1)] - E[Y(0)] quad (R perp Z) $
]
"""
    typ_file = out_png.with_suffix(".typ")
    typ_file.write_text(typ_code, encoding="utf-8")
    typst.compile(str(typ_file), output=str(out_png), format="png", ppi=120.0)
    img = Image.open(out_png).convert("RGBA")
    return np.array(img, dtype=np.uint8)


def build_halftone_overlay() -> np.ndarray:
    """Create a subtle Spider-Verse Ben-Day halftone dot screen across the frame."""
    ht = np.zeros((H, W), dtype=np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    # Rotated 12px dot grid
    rx = xx * 0.866 - yy * 0.5
    ry = xx * 0.5 + yy * 0.866
    dots = (np.sin(rx * 0.45) * np.sin(ry * 0.45)) > 0.35
    ht[dots] = 1.0
    # Vignette mask so dots are strongest near corners
    vn = ((xx - W * 0.5) / (W * 0.5)) ** 2 + ((yy - H * 0.5) / (H * 0.5)) ** 2
    return (ht * np.clip(vn * 0.22, 0.03, 0.22)).astype(np.float32)


def draw_comic_speedlines_and_panels(rgba: np.ndarray, shot_id: int, t: float, kick: float, snare: float) -> np.ndarray:
    """Draw dynamic angled Spider-Verse comic panel frames and radial action speed-lines."""
    bgra = rgba[:, :, [2, 1, 0, 3]].copy()
    surface = cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_ARGB32, W, H, W * 4)
    ctx = cairo.Context(surface)

    # Radial Comic Speed-Lines on Beat Kick / Snare
    ctx.save()
    ctx.translate(W * 0.5, H * 0.5)
    n_lines = 36 if shot_id in (5, 7) else 24
    ctx.set_source_rgba(1.0, 0.96, 0.75, 0.22 + kick * 0.32)
    ctx.set_line_width(3.0 + kick * 4.0)
    for i in range(n_lines):
        ang = (i * math.pi * 2 / n_lines) + math.sin(t * 4.0 + i) * 0.03
        r_in = 520.0 - kick * 90.0 - (i % 3) * 45.0
        ctx.move_to(math.cos(ang) * r_in, math.sin(ang) * r_in)
        ctx.line_to(math.cos(ang) * 1150.0, math.sin(ang) * 1150.0)
        ctx.stroke()
    ctx.restore()

    # Dynamic Angled Comic Panel Outer Frame (vibrates on kick)
    jitter = kick * 8.0
    ctx.move_to(36 + jitter, 28)
    ctx.line_to(W - 28, 42 - jitter)
    ctx.line_to(W - 42 - jitter, H - 28)
    ctx.line_to(28, H - 38 + jitter)
    ctx.close_path()
    ctx.set_source_rgb(0.04, 0.06, 0.12)
    ctx.set_line_width(14.0)
    ctx.stroke_preserve()
    ctx.set_source_rgb(0.99, 0.88, 0.28 if shot_id not in (3, 4) else 0.38)
    ctx.set_line_width(5.0)
    ctx.stroke()

    rgba[:] = bgra[:, :, [2, 1, 0, 3]]
    return rgba


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    spec_24 = data["frames_60fps"]["spectrum_24"]
    halftone = build_halftone_overlay()
    emblem_rgba = compile_typst_comic_emblem(ENGINE_DIR / "_comic_emblem.png")
    eh, ew = emblem_rgba.shape[:2]

    try:
        font_hero = ImageFont.truetype("C:/Windows/Fonts/impact.ttf", 118)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 46)
    except Exception:
        font_hero = ImageFont.load_default()
        font_lyric = font_hero

    silent_mp4 = OUT_DIR / "_silent_03_mv.mp4"
    final_mp4 = OUT_DIR / "03_MV_GraphicNovel_MotionComic_30s.mp4"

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

        rgba = render_character_world_frame(
            shot_id=s_id,
            frame=frame,
            t=t,
            kick=kick,
            snare=snare,
            rms=rms,
            spectrum_24=spec_24,
            theme="graphic_novel",
            draw_bg=True,
        )

        # Apply Spider-Verse halftone dots
        for c in range(3):
            rgba[:, :, c] = np.clip(rgba[:, :, c].astype(np.float32) * (1.0 - halftone) + (255.0 if s_id == 5 else 15.0) * halftone, 0, 255).astype(np.uint8)

        draw_comic_speedlines_and_panels(rgba, s_id, t, kick, snare)

        # Stamp Rust Typst Comic Math Emblem in upper sky during Shot 6 & 7
        if s_id in (6, 7):
            ex = (W - ew) // 2
            ey = int(58 - kick * 6)
            alpha = emblem_rgba[:, :, 3:4].astype(np.float32) / 255.0
            rgba[ey:ey + eh, ex:ex + ew, :3] = (
                rgba[ey:ey + eh, ex:ex + ew, :3].astype(np.float32) * (1.0 - alpha)
                + emblem_rgba[:, :, :3].astype(np.float32) * alpha
            ).astype(np.uint8)

        active_seg = ""
        for seg in data["segments"]:
            if seg["start"] <= t <= seg["end"]:
                active_seg = seg["text"]
                break

        pil_img = Image.fromarray(rgba)
        draw = ImageDraw.Draw(pil_img)
        if s_id == 5:
            txt = "I SURVIVED!"
            bbox = draw.textbbox((0, 0), txt, font=font_hero)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.76 - kick * 16)
            draw.text((tx + 6, ty + 6), txt, font=font_hero, fill=(10, 14, 26, 255))
            draw.text((tx, ty), txt, font=font_hero, fill=(255, 238, 65, 255))
        elif active_seg:
            bbox = draw.textbbox((0, 0), active_seg, font=font_lyric)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.85 - kick * 8)
            for ox, oy in [(-3, 0), (3, 0), (0, -3), (0, 3), (4, 4)]:
                draw.text((tx + ox, ty + oy), active_seg, font=font_lyric, fill=(8, 12, 22, 245))
            draw.text((tx, ty), active_seg, font=font_lyric, fill=(255, 244, 120, 255))

        proc.stdin.write(np.array(pil_img, dtype=np.uint8).tobytes())
        if frame % 300 == 0 and frame > 0:
            print(f"  [03 Graphic Novel MV] {frame}/1800 frames ({frame / (time.time() - t0):.1f} fps)", flush=True)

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
    print(f"[DONE] 03_MV_GraphicNovel_MotionComic_30s.mp4 rendered in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()

