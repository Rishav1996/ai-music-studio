"""Combo 09 (Music Director V2 - NEW): Numba LLVM JIT 25,000-Particle Bioluminescent Starling Flock.

Theme 09: Refik Anadol Generative Particle Sculpture & Curl-Noise Morphing (Numba 0.66 + OpenCV Bloom).
Output: outputs_v2_director/09_Director_Numba_25k_Particle_Flock_30s.mp4
"""

from __future__ import annotations

import json
import math
import subprocess
import time
from pathlib import Path

import cv2
from numba import njit
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ENGINE_DIR = Path(__file__).resolve().parent
SHOOTOUT_DIR = ENGINE_DIR.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
OUT_DIR = SHOOTOUT_DIR / "outputs_v2_director"

TELEMETRY_PATH = SHARED_DIR / "director_telemetry_30s.json"
AUDIO_WAV = SHARED_DIR / "audio_30s.wav"
W, H, FPS = 1920, 1080, 60
N_PARTICLES = 25000


@njit(fastmath=True)
def step_and_splat_particles(
    px: np.ndarray,
    py: np.ndarray,
    vx: np.ndarray,
    vy: np.ndarray,
    tx: np.ndarray,
    ty: np.ndarray,
    colors: np.ndarray,
    canvas: np.ndarray,
    t: float,
    spring_k: float,
    noise_amp: float,
    beat_kick: float,
) -> None:
    cx = W * 0.5
    cy = H * 0.46
    for i in range(px.shape[0]):
        x = px[i]
        y = py[i]
        # Spring attraction toward target shape
        dx = tx[i] - x
        dy = ty[i] - y

        # Curl-like harmonic flow field
        ang = math.sin(x * 0.0045 + t * 1.8) * math.cos(y * 0.0045 - t * 1.4) * 6.28318
        fx = math.cos(ang) * noise_amp
        fy = math.sin(ang) * noise_amp

        # Radial beat impulse from center
        rx = x - cx
        ry = y - cy
        dist = math.sqrt(rx * rx + ry * ry) + 1.0
        bx = (rx / dist) * beat_kick
        by = (ry / dist) * beat_kick

        nvx = (vx[i] + dx * spring_k + fx + bx) * 0.84
        nvy = (vy[i] + dy * spring_k + fy + by) * 0.84
        nx = x + nvx
        ny = y + nvy

        px[i] = nx
        py[i] = ny
        vx[i] = nvx
        vy[i] = nvy

        ix = int(nx)
        iy = int(ny)
        if 2 <= ix < W - 2 and 2 <= iy < H - 2:
            r = colors[i, 0]
            g = colors[i, 1]
            b = colors[i, 2]
            for dy_k in range(-1, 2):
                for dx_k in range(-1, 2):
                    w_k = 1.0 if (dx_k == 0 and dy_k == 0) else 0.45
                    vy_idx = iy + dy_k
                    vx_idx = ix + dx_k
                    canvas[vy_idx, vx_idx, 0] = min(255.0, canvas[vy_idx, vx_idx, 0] + r * w_k)
                    canvas[vy_idx, vx_idx, 1] = min(255.0, canvas[vy_idx, vx_idx, 1] + g * w_k)
                    canvas[vy_idx, vx_idx, 2] = min(255.0, canvas[vy_idx, vx_idx, 2] + b * w_k)


def build_target_clouds(data: dict) -> dict[int, tuple[np.ndarray, np.ndarray, np.ndarray]]:
    rng = np.random.default_rng(1948)
    cx, cy = W * 0.5, H * 0.46
    targets: dict[int, tuple[np.ndarray, np.ndarray, np.ndarray]] = {}

    # Shot 1 & 2: 1916 Biplane Wings & Compass Streams
    biplane_lines = data["geometry"]["biplane"]["lines"]
    tx1 = np.zeros(N_PARTICLES, dtype=np.float32)
    ty1 = np.zeros(N_PARTICLES, dtype=np.float32)
    col1 = np.zeros((N_PARTICLES, 3), dtype=np.float32)
    for i in range(N_PARTICLES):
        if i < N_PARTICLES * 0.65:
            ln = biplane_lines[i % len(biplane_lines)]
            u = rng.random()
            x3 = ln[0] + (ln[3] - ln[0]) * u
            y3 = ln[1] + (ln[4] - ln[1]) * u
            z3 = ln[2] + (ln[5] - ln[2]) * u
            yaw = 0.38
            rx = x3 * math.cos(yaw) - z3 * math.sin(yaw)
            ry = y3 + z3 * 0.22
            tx1[i] = cx + rx * 480 + rng.normal(0, 6)
            ty1[i] = cy + ry * 480 + rng.normal(0, 6)
            col1[i] = [95, 72, 18] if (i % 2 == 0) else [25, 75, 98]
        else:
            ang = rng.uniform(0, math.pi * 2)
            rad = rng.choice([290.0, 350.0]) + rng.normal(0, 8)
            tx1[i] = cx + math.cos(ang) * rad
            ty1[i] = cy + math.sin(ang) * rad
            col1[i] = [85, 65, 20]
    targets[1] = (tx1, ty1, col1)
    targets[2] = (tx1, ty1, col1)

    # Shot 3 & 4: Fractal Bronchial Lungs & Alveoli
    lung_segs = data["geometry"]["lungs"]
    tx3 = np.zeros(N_PARTICLES, dtype=np.float32)
    ty3 = np.zeros(N_PARTICLES, dtype=np.float32)
    col3 = np.zeros((N_PARTICLES, 3), dtype=np.float32)
    for i in range(N_PARTICLES):
        seg = lung_segs[i % len(lung_segs)]
        u = rng.random()
        spread = 5.0 + seg["depth"] * 3.5
        tx3[i] = cx + (seg["x1"] + (seg["x2"] - seg["x1"]) * u) * 490 + rng.normal(0, spread)
        ty3[i] = cy + (seg["y1"] + (seg["y2"] - seg["y1"]) * u) * 430 + rng.normal(0, spread)
        if seg["depth"] >= 3 and (i % 3 == 0):
            col3[i] = [105, 18, 42]  # Crimson TB embers
        else:
            col3[i] = [12, 85, 98]   # Bioluminescent cyan bronchi
    targets[3] = (tx3, ty3, col3)
    targets[4] = (tx3, ty3, col3)

    # Shot 5: Golden Sunburst Ring ("I SURVIVED.")
    tx5 = np.zeros(N_PARTICLES, dtype=np.float32)
    ty5 = np.zeros(N_PARTICLES, dtype=np.float32)
    col5 = np.zeros((N_PARTICLES, 3), dtype=np.float32)
    for i in range(N_PARTICLES):
        ang = (i % 36) * (math.pi * 2 / 36) + rng.normal(0, 0.03)
        rad = rng.uniform(90, 440)
        tx5[i] = cx + math.cos(ang) * rad
        ty5[i] = cy + math.sin(ang) * rad
        col5[i] = [110, 88, 22]
    targets[5] = (tx5, ty5, col5)

    # Shot 6: Randomized Clinical Trial Blueprint Lattice
    tx6 = np.zeros(N_PARTICLES, dtype=np.float32)
    ty6 = np.zeros(N_PARTICLES, dtype=np.float32)
    col6 = np.zeros((N_PARTICLES, 3), dtype=np.float32)
    for i in range(N_PARTICLES):
        cell = i % 16
        gx = ((cell % 4) - 1.5) * 260
        gy = (cell // 4 - 1.5) * 145
        # Outline of square cell
        edge = rng.integers(0, 4)
        u = rng.uniform(-65, 65)
        if edge == 0:
            ox, oy = u, -65.0
        elif edge == 1:
            ox, oy = u, 65.0
        elif edge == 2:
            ox, oy = -65.0, u
        else:
            ox, oy = 65.0, u
        tx6[i] = cx + gx + ox + rng.normal(0, 3)
        ty6[i] = cy + gy + oy + rng.normal(0, 3)
        col6[i] = [15, 95, 68] if (cell % 2 == 0) else [85, 35, 105]
    targets[6] = (tx6, ty6, col6)

    # Shot 7: Twin Karl Pearson Gaussian Bell-Curve Galaxies
    tx7 = np.zeros(N_PARTICLES, dtype=np.float32)
    ty7 = np.zeros(N_PARTICLES, dtype=np.float32)
    col7 = np.zeros((N_PARTICLES, 3), dtype=np.float32)
    for i in range(N_PARTICLES):
        xv = rng.uniform(-3.4, 3.4)
        px = cx + (xv / 3.4) * 720
        if i % 2 == 0:
            # Streptomycin Treated Curve
            pdf = math.exp(-0.5 * ((xv + 1.1) / 0.85) ** 2)
            py = cy + 210 - pdf * 420 + rng.normal(0, 14)
            col7[i] = [14, 105, 72]
        else:
            # Control Curve
            pdf = math.exp(-0.5 * ((xv - 0.9) / 0.95) ** 2)
            py = cy + 210 - pdf * 360 + rng.normal(0, 14)
            col7[i] = [20, 78, 108]
        tx7[i] = px
        ty7[i] = py
    targets[7] = (tx7, ty7, col7)
    return targets


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    targets = build_target_clouds(data)
    rng = np.random.default_rng(1916)
    px = rng.uniform(200, W - 200, N_PARTICLES).astype(np.float32)
    py = rng.uniform(150, H - 150, N_PARTICLES).astype(np.float32)
    vx = np.zeros(N_PARTICLES, dtype=np.float32)
    vy = np.zeros(N_PARTICLES, dtype=np.float32)
    canvas = np.zeros((H, W, 3), dtype=np.float32)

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

    silent_mp4 = OUT_DIR / "_silent_09.mp4"
    final_mp4 = OUT_DIR / "09_Director_Numba_25k_Particle_Flock_30s.mp4"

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
        onset = data["frames_60fps"]["onset"][frame]
        beat_sec = data["meta"]["beat_sec"]
        beat_pulse = math.exp(-((t % beat_sec) / beat_sec) * 5.0)

        shot = data["shots"][-1]
        for s in data["shots"]:
            if s["start_sec"] <= t < s["end_sec"]:
                shot = s
                break
        sid = shot["id"]
        s_prog = max(0.0, min(1.0, (t - shot["start_sec"]) / max(0.01, shot["end_sec"] - shot["start_sec"])))

        tx, ty, cols = targets[sid]

        # Motion trail decay (0.76 persistence)
        canvas *= 0.74

        # In Shot 6 first half ("guessing"), high curl-noise turbulence; second half ("design"), strong lattice lock
        if sid == 6 and s_prog < 0.42:
            spring_k = 0.012
            noise_amp = 4.2
        elif sid == 4:
            spring_k = 0.045
            noise_amp = 1.8 + onset * 3.5
        else:
            spring_k = 0.065
            noise_amp = 0.95 + rms * 1.2

        beat_kick = beat_pulse * (2.8 if sid in (5, 7) else 0.9)

        step_and_splat_particles(px, py, vx, vy, tx, ty, cols, canvas, float(t), float(spring_k), float(noise_amp), float(beat_kick))

        # Fast OpenCV Bioluminescent Bloom
        img_u8 = np.clip(canvas, 0, 255).astype(np.uint8)
        small = cv2.resize(img_u8, (W // 4, H // 4))
        blur = cv2.GaussianBlur(small, (15, 15), 0)
        bloom = cv2.resize(blur, (W, H))
        comp_rgb = cv2.addWeighted(img_u8, 1.0, bloom, 0.85, 6.0)

        alpha_ch = np.full((H, W, 1), 255, dtype=np.uint8)
        rgba = np.concatenate([comp_rgb, alpha_ch], axis=2)
        pil_img = Image.fromarray(rgba, mode="RGBA")
        draw = ImageDraw.Draw(pil_img)

        draw.rounded_rectangle([48, 36, W - 48, 118], radius=12, fill=(4, 8, 18, 205), outline=(56, 189, 248, 200), width=2)
        draw.text((76, 46), f"09 · NUMBA JIT 25,000-PARTICLE BIOLUMINESCENT FLOCK · {shot['bars']}", font=font_sub, fill=(56, 189, 248, 255))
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
            draw.rounded_rectangle([140, H - 148, W - 140, H - 54], radius=16, fill=(4, 8, 18, 215), outline=(16, 185, 129, 220), width=2)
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

