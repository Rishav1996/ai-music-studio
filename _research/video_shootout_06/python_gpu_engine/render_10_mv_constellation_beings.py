"""Round 3 — 10_MV_Celestial_Constellation_Beings_30s.mp4
Celestial Star-Atlas / Astral Projection Animated Music Video (NetworkX Graph + PyCairo + OpenCV Starlight Bloom).
- Living Constellation Characters (Winged Aviator, Crimson Hydra Plague Reaper, Golden Supernova Hero,
  and Astral Scientist) connected by glowing NetworkX star-bones & pulsing star vertices over a midnight mountain horizon.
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
import networkx as nx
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


def build_background_constellation_graph() -> tuple[nx.Graph, dict[int, tuple[float, float]]]:
    """Create a 90-star celestial background constellation network via NetworkX."""
    G = nx.random_geometric_graph(90, 0.16, seed=1916)
    pos = {n: (G.nodes[n]["pos"][0] * W, G.nodes[n]["pos"][1] * (H * 0.78)) for n in G.nodes()}
    return G, pos


def draw_celestial_constellation_overlay(
    rgba: np.ndarray,
    G: nx.Graph,
    pos: dict[int, tuple[float, float]],
    shot_id: int,
    t: float,
    kick: float,
) -> np.ndarray:
    """Draw NetworkX star-links, twinkling constellation vertices on the character, and midnight mountain horizon."""
    bgra = rgba[:, :, [2, 1, 0, 3]].copy()
    surface = cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_ARGB32, W, H, W * 4)
    ctx = cairo.Context(surface)

    # 1. Background NetworkX Constellation Web
    ctx.set_line_width(1.5)
    for u, v in G.edges():
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        drift1 = math.sin(t * 0.8 + u) * 8.0
        drift2 = math.cos(t * 0.8 + v) * 8.0
        if shot_id in (3, 4):
            ctx.set_source_rgba(1.0, 0.25, 0.45, 0.22)
        elif shot_id == 5:
            ctx.set_source_rgba(1.0, 0.92, 0.38, 0.28)
        else:
            ctx.set_source_rgba(0.35, 0.85, 1.0, 0.22)
        ctx.move_to(x1 + drift1, y1)
        ctx.line_to(x2 + drift2, y2)
        ctx.stroke()

    for n, (nx_p, ny_p) in pos.items():
        drift = math.sin(t * 0.8 + n) * 8.0
        r = 2.2 + (n % 3) * 1.4 + (kick * 3.0 if (n % 4 == 0) else 0.0)
        ctx.arc(nx_p + drift, ny_p, r, 0, math.pi * 2)
        ctx.set_source_rgba(1.0, 0.98, 0.85, 0.75)
        ctx.fill()

    # 2. Midnight Mountain Observatory Silhouette along Bottom Horizon
    ctx.move_to(0, H)
    ctx.line_to(0, 890)
    for mx, my in [(240, 810), (520, 865), (860, 830), (1220, 870), (1580, 795), (W, 880)]:
        ctx.line_to(mx, my)
    ctx.line_to(W, H)
    ctx.close_path()
    ctx.set_source_rgb(0.02, 0.03, 0.07)
    ctx.fill_preserve()
    ctx.set_source_rgba(0.25, 0.82, 0.98, 0.55)
    ctx.set_line_width(3.0)
    ctx.stroke()

    rgba[:] = bgra[:, :, [2, 1, 0, 3]]
    return rgba


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    spec_24 = data["frames_60fps"]["spectrum_24"]
    G, pos = build_background_constellation_graph()

    try:
        font_hero = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", 110)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", 46)
    except Exception:
        font_hero = ImageFont.load_default()
        font_lyric = font_hero

    silent_mp4 = OUT_DIR / "_silent_10_mv.mp4"
    final_mp4 = OUT_DIR / "10_MV_Celestial_Constellation_Beings_30s.mp4"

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
            theme="constellation",
            draw_bg=True,
        )
        draw_celestial_constellation_overlay(rgba, G, pos, s_id, t, kick)

        # Extract character silhouette edges and turn them into glowing astral star-lines!
        rgb = rgba[:, :, :3]
        edges = cv2.Canny(rgb, 50, 140)
        edges_dil = cv2.dilate(edges, np.ones((3, 3), dtype=np.uint8))
        star_glow = np.zeros_like(rgb)
        star_glow[edges_dil > 0] = (255, 245, 160) if s_id == 5 else (140, 240, 255)
        star_bloom = cv2.GaussianBlur(star_glow, (15, 15), 4.0)
        final_rgb = cv2.addWeighted(rgb, 0.82, star_bloom, 0.65, 0)

        active_seg = ""
        for seg in data["segments"]:
            if seg["start"] <= t <= seg["end"]:
                active_seg = seg["text"]
                break

        pil_img = Image.fromarray(final_rgb).convert("RGBA")
        draw = ImageDraw.Draw(pil_img)
        if s_id == 5:
            txt = "I SURVIVED."
            bbox = draw.textbbox((0, 0), txt, font=font_hero)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.76 - kick * 14)
            draw.text((tx, ty), txt, font=font_hero, fill=(255, 242, 150, 250))
        elif active_seg:
            bbox = draw.textbbox((0, 0), active_seg, font=font_lyric)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.85 - kick * 8)
            for ox, oy in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
                draw.text((tx + ox, ty + oy), active_seg, font=font_lyric, fill=(4, 8, 18, 235))
            draw.text((tx, ty), active_seg, font=font_lyric, fill=(220, 245, 255, 250))

        proc.stdin.write(np.array(pil_img, dtype=np.uint8).tobytes())
        if frame % 300 == 0 and frame > 0:
            print(f"  [10 Constellation Beings MV] {frame}/1800 frames ({frame / (time.time() - t0):.1f} fps)", flush=True)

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
    print(f"[DONE] 10_MV_Celestial_Constellation_Beings_30s.mp4 rendered in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()

