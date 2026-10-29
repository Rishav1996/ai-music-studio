"""Combo 10 (Music Director V2 - NEW): NetworkX Contagion Constellation & Topographic Contours.

Theme 10: Complex Systems Bio-Network Art & Topographic Probability Elevation Map.
Output: outputs_v2_director/10_Director_NetworkX_Contagion_Constellation_30s.mp4
"""

from __future__ import annotations

import json
import math
import subprocess
import time
from pathlib import Path

import cairo
import networkx as nx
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

    # Build a deterministic 110-node NetworkX geometric graph
    G = nx.random_geometric_graph(110, 0.24, seed=1948)
    pos_ward = nx.spring_layout(G, seed=1916, k=0.22)
    nodes = list(G.nodes())
    edges = list(G.edges())

    # Precompute node layouts for different story states:
    # 1. Sky Squadron / Biplane Constellation (Shots 1-2)
    # 2. Ward Contagion Network (Shots 3-5)
    # 3. Separated Twin RCT Island Clusters (Shot 7)
    pos_sky = {}
    pos_rct = {}
    for i, u in enumerate(nodes):
        wx, wy = pos_ward[u]
        # Wing V-formation for Shots 1-2
        side = -1 if i % 2 == 0 else 1
        span = (i / len(nodes)) * 680
        pos_sky[u] = (side * span, -160 + abs(span) * 0.42 + math.sin(i) * 45)
        # Twin RCT clusters for Shot 7
        arm = -1 if i % 2 == 0 else 1
        ang = (i * 2.39996)
        rad = 45 + (i % 11) * 18
        pos_rct[u] = (arm * 390 + math.cos(ang) * rad, math.sin(ang) * rad * 0.85)

    # Compute shortest-path distance from node 0 for contagion wave propagation
    lengths = nx.single_source_shortest_path_length(G, 0)
    max_hop = max(lengths.values()) if lengths else 1

    # Deep topographic slate background
    y_g, x_g = np.mgrid[0:H, 0:W].astype(np.float32)
    nx_g = (x_g - W * 0.5) / (W * 0.5)
    ny_g = (y_g - H * 0.5) / (H * 0.5)
    vig = np.clip(1.0 - 0.5 * (nx_g * nx_g + ny_g * ny_g), 0.2, 1.0)
    b_ch = (32 * vig).astype(np.uint8)
    g_ch = (18 * vig).astype(np.uint8)
    r_ch = (10 * vig).astype(np.uint8)
    a_ch = np.full((H, W), 255, dtype=np.uint8)
    base_bgra = np.ascontiguousarray(np.dstack([b_ch, g_ch, r_ch, a_ch]))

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

    silent_mp4 = OUT_DIR / "_silent_10.mp4"
    final_mp4 = OUT_DIR / "10_Director_NetworkX_Contagion_Constellation_30s.mp4"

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
        ctx.save()
        ctx.translate(W * 0.5, H * 0.46)

        # Draw Topographic Probability Elevation Contours
        for c_idx in range(1, 7):
            rad_x = c_idx * 95 + math.sin(t * 1.5 + c_idx) * 12
            rad_y = c_idx * 58 + math.cos(t * 1.3 + c_idx) * 10
            ctx.save()
            if sid == 7:
                # Twin topographic hills around the 2 RCT clusters
                for side in (-1, 1):
                    ctx.save()
                    ctx.translate(side * 390, 0)
                    ctx.scale(1.0, 0.78)
                    ctx.arc(0, 0, c_idx * 52, 0, math.pi * 2)
                    ctx.restore()
                    ctx.set_source_rgba(0.06, 0.72, 0.52 if side == -1 else 0.85, 0.22)
                    ctx.set_line_width(1.5)
                    ctx.stroke()
            else:
                ctx.scale(rad_x / 100.0, rad_y / 100.0)
                ctx.arc(0, 0, 100, 0, math.pi * 2)
                ctx.restore()
                ctx.set_source_rgba(0.15, 0.45, 0.68, 0.16)
                ctx.set_line_width(1.5)
                ctx.stroke()
                continue
            ctx.restore()

        # Compute current node positions
        cur_pos = {}
        for u in nodes:
            wx, wy = pos_ward[u][0] * 580, pos_ward[u][1] * 340
            sx, sy = pos_sky[u]
            rx, ry = pos_rct[u]
            if sid in (1, 2):
                x, y = sx, sy
            elif sid == 3:
                x = sx * (1 - s_prog) + wx * s_prog
                y = sy * (1 - s_prog) + wy * s_prog
            elif sid in (4, 5, 6):
                x, y = wx, wy
            else:
                # Shot 7: Separate into twin RCT clusters
                sep = min(1.0, s_prog * 2.2)
                x = wx * (1 - sep) + rx * sep
                y = wy * (1 - sep) + ry * sep
            # Subtle harmonic breathing
            x += math.sin(t * 2.2 + u * 0.7) * 6.0
            y += math.cos(t * 1.9 + u * 0.5) * 6.0
            cur_pos[u] = (x, y)

        # Draw Network Edges
        for u, v in edges:
            if sid == 7 and (u % 2 != v % 2) and s_prog > 0.35:
                # Cross-arm confounding links severed by Randomization!
                continue
            x1, y1 = cur_pos[u]
            x2, y2 = cur_pos[v]
            if sid in (3, 4):
                ctx.set_source_rgba(0.95, 0.22, 0.35, 0.28)
            elif sid == 5:
                ctx.set_source_rgba(0.98, 0.82, 0.22, 0.42)
            elif sid == 7:
                ctx.set_source_rgba(0.06, 0.85, 0.58 if u % 2 == 0 else 0.95, 0.35)
            else:
                ctx.set_source_rgba(0.22, 0.72, 0.95, 0.28)
            ctx.set_line_width(1.5)
            ctx.move_to(x1, y1)
            ctx.line_to(x2, y2)
            ctx.stroke()

        # Shot 6: Confounder Hub Z at top shooting biased red threads down, then severed by laser!
        if sid == 6:
            zx, zy = 0.0, -285.0
            lock = min(1.0, max(0.0, (s_prog - 0.42) / 0.35))
            for u in nodes[::3]:
                nx_u, ny_u = cur_pos[u]
                if lock < 0.8:
                    ctx.move_to(zx, zy)
                    ctx.line_to(nx_u, ny_u)
                    ctx.set_source_rgba(0.95, 0.2, 0.35, (1.0 - lock) * 0.45)
                    ctx.set_line_width(2.0)
                    ctx.stroke()
            # Laser Scalpel Line Severing Confounder Z
            if s_prog > 0.38:
                laser_x = -650 + min(1.0, (s_prog - 0.38) * 2.5) * 1300
                ctx.move_to(-650, -160)
                ctx.line_to(laser_x, -160)
                ctx.set_source_rgba(0.0, 0.98, 0.85, 0.95)
                ctx.set_line_width(5.0)
                ctx.stroke()

        # Draw Network Nodes
        for u in nodes:
            x, y = cur_pos[u]
            hop = lengths.get(u, 3) / max_hop
            if sid in (1, 2):
                col = (0.98, 0.78, 0.22, 0.9) if u % 3 == 0 else (0.22, 0.78, 0.98, 0.85)
                rad = 5.5
            elif sid in (3, 4):
                infected = (s_prog * 1.4 >= hop) or sid == 4
                col = (0.98, 0.18, 0.32, 0.95) if infected else (0.22, 0.82, 0.95, 0.85)
                rad = 7.0 + beat_pulse * 3.0 if infected else 5.0
            elif sid == 5:
                col = (0.99, 0.88, 0.25, 0.98)
                rad = 14.0 if u == 0 else 6.5 + beat_pulse * 2.5
            elif sid == 7:
                col = (0.06, 0.92, 0.62, 0.95) if u % 2 == 0 else (0.18, 0.75, 0.98, 0.95)
                rad = 6.5 + bass * 3.0
            else:
                col = (0.75, 0.35, 0.98, 0.9)
                rad = 6.0
            ctx.arc(x, y, rad, 0, math.pi * 2)
            ctx.set_source_rgba(*col)
            ctx.fill()

        ctx.restore()
        surface.flush()

        rgba = buf[:, :, [2, 1, 0, 3]]
        pil_img = Image.fromarray(rgba, mode="RGBA")
        draw = ImageDraw.Draw(pil_img)

        draw.rounded_rectangle([48, 36, W - 48, 118], radius=12, fill=(6, 12, 24, 215), outline=(56, 189, 248, 200), width=2)
        draw.text((76, 46), f"10 · NETWORKX CONTAGION CONSTELLATION & TOPOGRAPHIC MAP · {shot['bars']}", font=font_sub, fill=(56, 189, 248, 255))
        draw.text((76, 70), shot["title"], font=font_title, fill=(248, 250, 252, 255))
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
            draw.rounded_rectangle([140, H - 148, W - 140, H - 54], radius=16, fill=(6, 12, 24, 225), outline=(56, 189, 248, 220), width=2)
            words = active_seg["words"]
            total_txt = " ".join(w["word"] for w in words)
            tb = draw.textbbox((0, 0), total_txt, font=font_lyric)
            cur_x = (W - (tb[2] - tb[0])) // 2
            for w in words:
                is_cur = w["start"] <= t <= w["end"] + 0.12
                is_past = t > w["end"] + 0.12
                col = (253, 224, 71, 255) if is_cur else ((248, 250, 252, 255) if is_past else (148, 163, 184, 180))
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

