"""Round 3 Re-Imagined 09 (V2): 70,000-Particle 3D Volumetric Boids, Starling Murmuration & Character Avatar MV.

Combines:
1. High-precision 3D Character & Creature Point-Cloud Sampling from `character_world_rig.py` silhouettes
   (50,000 particles forming the unmistakable 3D Pilot, Sopwith Biplane, X-Ray Lungs + Hooded Plague Reaper,
   Rainy Ward Patient, Golden Phoenix Hero on "I SURVIVED", Scientist Sorcerer, and Beat-Drop Runner).
2. 20,000 Free-Flying 3D Boids & Audio-Reactive Particle Ocean (Starling murmuration flock, spiraling
   wingtip vortices, crimson contagion swarms, supernova embers, and a 3D FFT particle ocean floor).
3. Controlled additive luminescence + bioluminescent rim-glow so character features (goggles, scarf,
   wings, heart, lungs, reaper eyes) never white-out and always read with crystal clarity!
Output: outputs_v3_character_mv/09_MV_Numba_80k_3D_Particle_Avatar_30s.mp4
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
import time
from pathlib import Path

import cv2
from numba import njit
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
N_CHAR_PARTICLES = 48000
N_FLOCK_PARTICLES = 22000
N_PARTICLES = N_CHAR_PARTICLES + N_FLOCK_PARTICLES  # 70,000 3D particles


@njit(fastmath=True)
def step_and_splat_70k_particles(
    px: np.ndarray,
    py: np.ndarray,
    pz: np.ndarray,
    vx: np.ndarray,
    vy: np.ndarray,
    vz: np.ndarray,
    tx: np.ndarray,
    ty: np.ndarray,
    tz: np.ndarray,
    col: np.ndarray,
    target_col: np.ndarray,
    is_flock: np.ndarray,
    canvas: np.ndarray,
    t: float,
    shot_id: int,
    kick: float,
    snare: float,
    cam_yaw: float,
    cam_pitch: float,
    cam_zoom: float,
    spec_low: float,
    spec_mid: float,
    spec_high: float,
) -> None:
    cos_y = math.cos(cam_yaw)
    sin_y = math.sin(cam_yaw)
    cos_p = math.cos(cam_pitch)
    sin_p = math.sin(cam_pitch)
    fov = 1849.0 * cam_zoom
    cx = W * 0.5
    cy = H * 0.50

    for i in range(px.shape[0]):
        x = px[i]
        y = py[i]
        z = pz[i]
        flock_flag = is_flock[i]

        gx = tx[i]
        gy = ty[i]
        gz = tz[i]

        if flock_flag == 0:
            # Character / Creature Silhouette Particle: tight spring + subtle breathing shimmer
            breath = math.sin(t * 4.2 + y * 3.0) * 0.012
            if shot_id == 2:
                # Banking biplane roll in 3D
                roll = math.sin(t * 2.1) * 0.14
                ry_b = gy * math.cos(roll) - gx * math.sin(roll) * 0.25
                gy = ry_b
            elif shot_id == 5:
                # Flapping Golden Phoenix Wings on "I SURVIVED"
                if abs(gx) > 0.22:
                    gz = gz - abs(gx) * math.sin(t * 11.0) * 0.22
            elif shot_id == 7:
                # Beat-drop runner bounce
                gy = gy - abs(math.sin(t * 12.532)) * 0.045 - kick * 0.03

            gx = gx + math.sin(t * 6.0 + i * 0.1) * 0.004
            gy = gy + breath

            # Gentle curl shimmer so silhouette stays razor-sharp!
            ang = math.sin(x * 8.0 + t * 3.5) * math.cos(y * 8.0 - t * 2.8) * 6.28318
            fx = math.cos(ang) * (0.0012 + kick * 0.0018)
            fy = math.sin(ang) * (0.0012 + kick * 0.0018)
            fz = math.sin(ang * 0.7) * 0.0012
            spring_k = 0.16
            damp = 0.76
        else:
            # Free-Flying 3D Boids, Wingtip Vortices, Contagion Swarms & Particle Ocean!
            if shot_id in (1, 2):
                # Swirling 3D Starling Murmuration & Biplane Wingtip Vortex Ribbons
                u_f = ((i * 0.00045 + t * 0.48) % 1.0)
                ang_f = u_f * 6.28318 * 2.0 - t * 2.5
                side = 1.0 if (i % 2 == 0) else -1.0
                gx = (u_f - 0.5) * 2.8 + math.cos(ang_f) * 0.28
                gy = -0.25 + side * 0.22 + math.sin(ang_f * 1.5) * 0.26
                gz = 0.15 + math.sin(ang_f) * 0.45
            elif shot_id in (3, 4):
                # Turbulent 3D Crimson Contagion Boid Swarm & Expanding Cough Shockwaves
                sw_a = (i * 0.015) + t * 3.8
                sw_r = 0.35 + ((t * 0.85 + (i % 7) * 0.14) % 1.0) * (0.95 + kick * 0.35)
                gx = math.cos(sw_a) * sw_r * 1.35
                gy = math.sin(sw_a * 1.3) * sw_r * 0.85
                gz = math.sin(sw_a) * 0.45
            elif shot_id == 5:
                # Blinding Supernova Rising Golden Embers & Feathers
                u_e = ((i * 0.0007 + t * 0.75) % 1.0)
                ang_e = i * 0.08 + t * 2.2
                rad_e = 0.25 + u_e * 1.45
                gx = math.cos(ang_e) * rad_e * 1.25
                gy = 0.65 - u_e * 1.65
                gz = math.sin(ang_e) * 0.55
            else:
                # Shot 6 & 7: Colossal 3D Audio-Reactive Particle Ocean Floor & Aurora Waves
                gx = ((i % 220) / 220.0 - 0.5) * 3.2
                gz = (((i // 220) / 100.0 - t * 0.85) % 1.8) - 0.7
                wave_h = math.sin(gx * 3.8 + t * 5.5) * math.cos(gz * 4.2 - t * 4.5) * (0.12 + spec_low * 0.24 + kick * 0.14)
                gy = 0.56 + wave_h

            ang = math.sin(x * 3.2 + t * 2.4) * math.cos(y * 3.2 - t * 1.9) * 6.28318
            fx = math.cos(ang) * (0.0045 + spec_mid * 0.004)
            fy = math.sin(ang) * (0.0045 + spec_mid * 0.004)
            fz = math.cos(ang) * 0.0035
            spring_k = 0.075
            damp = 0.82

        col[i, 0] = col[i, 0] * 0.88 + target_col[i, 0] * 0.12
        col[i, 1] = col[i, 1] * 0.88 + target_col[i, 1] * 0.12
        col[i, 2] = col[i, 2] * 0.88 + target_col[i, 2] * 0.12

        nvx = (vx[i] + (gx - x) * spring_k + fx) * damp
        nvy = (vy[i] + (gy - y) * spring_k + fy) * damp
        nvz = (vz[i] + (gz - z) * spring_k + fz) * damp

        nx = x + nvx
        ny = y + nvy
        nz = z + nvz

        px[i] = nx
        py[i] = ny
        pz[i] = nz
        vx[i] = nvx
        vy[i] = nvy
        vz[i] = nvz

        # 3D Camera Projection
        rx = nx * cos_y - nz * sin_y
        rz1 = nx * sin_y + nz * cos_y
        ry = ny * cos_p - rz1 * sin_p
        rz = ny * sin_p + rz1 * cos_p + 2.15

        if rz > 0.25:
            inv_z = fov / rz
            sx = int(cx + rx * inv_z)
            sy = int(cy + ry * inv_z)
            if 2 <= sx < W - 2 and 2 <= sy < H - 2:
                atten = min(1.35, 2.0 / rz) * (1.0 + snare * 0.25)
                r_c = col[i, 0] * atten
                g_c = col[i, 1] * atten
                b_c = col[i, 2] * atten

                canvas[sy, sx, 0] = min(255.0, canvas[sy, sx, 0] + r_c)
                canvas[sy, sx, 1] = min(255.0, canvas[sy, sx, 1] + g_c)
                canvas[sy, sx, 2] = min(255.0, canvas[sy, sx, 2] + b_c)

                # Soft 3x3 glow splat
                for dy_k in (-1, 0, 1):
                    for dx_k in (-1, 0, 1):
                        if dx_k == 0 and dy_k == 0:
                            continue
                        w_k = 0.35 if (dx_k == 0 or dy_k == 0) else 0.18
                        vy_idx = sy + dy_k
                        vx_idx = sx + dx_k
                        canvas[vy_idx, vx_idx, 0] = min(255.0, canvas[vy_idx, vx_idx, 0] + r_c * w_k)
                        canvas[vy_idx, vx_idx, 1] = min(255.0, canvas[vy_idx, vx_idx, 1] + g_c * w_k)
                        canvas[vy_idx, vx_idx, 2] = min(255.0, canvas[vy_idx, vx_idx, 2] + b_c * w_k)


def build_silhouette_sampled_targets(spec_24: list[list[float]]) -> tuple[dict[int, tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]], dict[int, np.ndarray]]:
    """Sample 48,000 3D Character/Prop particles + 22,000 3D Flock particles per Shot from `character_world_rig`."""
    rng = np.random.default_rng(1948)
    targets: dict[int, tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = {}
    edge_holograms: dict[int, np.ndarray] = {}

    sample_times = {1: 2.0, 2: 6.0, 3: 11.5, 4: 14.5, 5: 16.6, 6: 21.0, 7: 27.5}

    for s_id, t_sample in sample_times.items():
        rgba = render_character_world_frame(
            shot_id=s_id,
            frame=int(t_sample * 60),
            t=t_sample,
            kick=0.35,
            snare=0.2,
            rms=0.5,
            spectrum_24=spec_24,
            theme="particle_mask",
            draw_bg=True,
        )
        rgb = rgba[:, :, :3]
        lum = np.max(rgb, axis=2)

        # Create a glowing bioluminescent edge-hologram base so character details (goggles, lungs, reaper, wings) pop!
        edges = cv2.Canny(rgb, 40, 120)
        edges_dil = cv2.dilate(edges, np.ones((3, 3), dtype=np.uint8))
        edge_col = np.zeros((H, W, 3), dtype=np.float32)
        for c in range(3):
            edge_col[:, :, c] = (rgb[:, :, c].astype(np.float32) * 0.28) + (edges_dil.astype(np.float32) * (rgb[:, :, c].astype(np.float32) / 255.0) * 0.55)
        edge_blur = cv2.GaussianBlur(edge_col, (9, 9), 2.5)
        edge_holograms[s_id] = edge_blur

        # Find all foreground character/prop pixels (preferring edges + filled silhouette)
        ys, xs = np.where(lum > 18)
        edge_ys, edge_xs = np.where(edges_dil > 0)

        tx = np.zeros(N_PARTICLES, dtype=np.float32)
        ty = np.zeros(N_PARTICLES, dtype=np.float32)
        tz = np.zeros(N_PARTICLES, dtype=np.float32)
        col = np.zeros((N_PARTICLES, 3), dtype=np.float32)

        # 55% of character particles on structural edges, 45% filling the volume
        n_edge = int(N_CHAR_PARTICLES * 0.55)
        if len(edge_xs) > 100:
            idx_e = rng.integers(0, len(edge_xs), n_edge)
            px_e = edge_xs[idx_e]
            py_e = edge_ys[idx_e]
        else:
            idx_e = rng.integers(0, len(xs), n_edge)
            px_e = xs[idx_e]
            py_e = ys[idx_e]

        n_fill = N_CHAR_PARTICLES - n_edge
        idx_f = rng.integers(0, len(xs), n_fill)
        px_f = xs[idx_f]
        py_f = ys[idx_f]

        all_px = np.concatenate([px_e, px_f])
        all_py = np.concatenate([py_e, py_f])

        # Convert pixel (0..1920, 0..1080) to 3D world space (-1.1..1.1, -0.62..0.62, z)
        tx[:N_CHAR_PARTICLES] = (all_px - W * 0.5) / 860.0 + rng.normal(0, 0.004, N_CHAR_PARTICLES)
        ty[:N_CHAR_PARTICLES] = (all_py - H * 0.5) / 860.0 + rng.normal(0, 0.004, N_CHAR_PARTICLES)
        # Depth relief from luminance
        sampled_rgb = rgb[all_py, all_px].astype(np.float32)
        tz[:N_CHAR_PARTICLES] = rng.normal(0, 0.06, N_CHAR_PARTICLES) - (np.max(sampled_rgb, axis=1) / 255.0) * 0.12

        # Scale per-particle intensity to 14..32 so colors stay rich and saturated without white-out!
        col[:N_CHAR_PARTICLES] = sampled_rgb * 0.125 + 3.0

        # Flock / Ocean particles (indices N_CHAR_PARTICLES .. N_PARTICLES)
        for i in range(N_CHAR_PARTICLES, N_PARTICLES):
            if s_id in (3, 4):
                col[i] = [34.0, 5.0, 12.0] if (i % 2 == 0) else [6.0, 26.0, 34.0]
            elif s_id == 5:
                col[i] = [38.0, 28.0, 6.0]
            else:
                col[i] = [6.0, 32.0, 24.0] if (i % 2 == 0) else [32.0, 24.0, 6.0]

        targets[s_id] = (tx, ty, tz, col)

    return targets, edge_holograms


def build_nebula_backdrops() -> dict[int, np.ndarray]:
    y_norm = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
    x_norm = np.linspace(-1.0, 1.0, W, dtype=np.float32)[None, :]
    radial = np.exp(-0.9 * (x_norm * x_norm + (y_norm - 0.48) ** 2))

    palettes = {
        1: ((5, 10, 24), (18, 28, 54), (58, 36, 14)),
        2: ((6, 16, 34), (18, 44, 72), (68, 48, 16)),
        3: ((16, 4, 12), (36, 8, 20), (68, 12, 26)),
        4: ((4, 8, 18), (10, 20, 38), (38, 14, 28)),
        5: ((18, 12, 4), (52, 34, 8), (95, 68, 16)),
        6: ((6, 12, 24), (14, 32, 54), (24, 68, 56)),
        7: ((4, 12, 24), (10, 38, 56), (22, 78, 62)),
    }
    backdrops: dict[int, np.ndarray] = {}
    for s_id, (top_c, bot_c, glow_c) in palettes.items():
        bg = np.zeros((H, W, 3), dtype=np.float32)
        for c in range(3):
            bg[:, :, c] = top_c[c] * (1.0 - y_norm) + bot_c[c] * y_norm + glow_c[c] * radial * 0.48
        backdrops[s_id] = bg
    return backdrops


def render_diegetic_world_text(
    rgb_u8: np.ndarray,
    shot_id: int,
    active_lyric: str,
    t: float,
    kick: float,
    font_hero: ImageFont.FreeTypeFont,
    font_lyric: ImageFont.FreeTypeFont,
    font_poetic: ImageFont.FreeTypeFont,
) -> np.ndarray:
    """Render diegetic music-video typography woven into the scene (ZERO HUD boxes or bars!)."""
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    if shot_id == 5:
        hero_txt = "I SURVIVED."
        bbox = draw.textbbox((0, 0), hero_txt, font=font_hero)
        tw = bbox[2] - bbox[0]
        tx = (W - tw) // 2
        ty = int(H * 0.78 - kick * 14)
        for ox, oy in [(-3, 0), (3, 0), (0, -3), (0, 3)]:
            draw.text((tx + ox, ty + oy), hero_txt, font=font_hero, fill=(18, 10, 4, 210))
        draw.text((tx, ty), hero_txt, font=font_hero, fill=(255, 238, 130, 245))
    elif active_lyric:
        bbox = draw.textbbox((0, 0), active_lyric, font=font_lyric)
        tw = bbox[2] - bbox[0]
        tx = (W - tw) // 2
        ty = int(H * 0.86 - kick * 8)
        for ox, oy in [(-2, 0), (2, 0), (0, -2), (0, 2), (0, 3)]:
            draw.text((tx + ox, ty + oy), active_lyric, font=font_lyric, fill=(4, 8, 18, 210))
        lyric_col = (255, 244, 200, 248) if shot_id in (1, 2, 5, 7) else (225, 245, 255, 245)
        draw.text((tx, ty), active_lyric, font=font_lyric, fill=lyric_col)

    if shot_id == 6 and t > 20.0:
        rune = "E[ Y(1) ]   vs.   E[ Y(0) ]   ·   RANDOMIZATION DESIGN"
        bbox = draw.textbbox((0, 0), rune, font=font_poetic)
        tw = bbox[2] - bbox[0]
        draw.text(((W - tw) // 2, int(H * 0.08)), rune, font=font_poetic, fill=(150, 248, 215, 195))
    elif shot_id == 7:
        rune = "τ̂  =  E[ Y(1) ]  −  E[ Y(0) ]   ·   PEARSON'S MATH"
        bbox = draw.textbbox((0, 0), rune, font=font_poetic)
        tw = bbox[2] - bbox[0]
        draw.text(((W - tw) // 2, int(H * 0.08 - kick * 6)), rune, font=font_poetic, fill=(255, 232, 135, 210))

    base_pil = Image.fromarray(rgb_u8).convert("RGBA")
    comp = Image.alpha_composite(base_pil, overlay)
    return np.array(comp, dtype=np.uint8)


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    spec_24 = data["frames_60fps"]["spectrum_24"]
    targets, edge_holograms = build_silhouette_sampled_targets(spec_24)
    backdrops = build_nebula_backdrops()

    is_flock = np.zeros(N_PARTICLES, dtype=np.int32)
    is_flock[N_CHAR_PARTICLES:] = 1

    px = targets[1][0].copy()
    py = targets[1][1].copy()
    pz = targets[1][2].copy()
    vx = np.zeros(N_PARTICLES, dtype=np.float32)
    vy = np.zeros(N_PARTICLES, dtype=np.float32)
    vz = np.zeros(N_PARTICLES, dtype=np.float32)
    col = targets[1][3].copy()
    canvas = np.zeros((H, W, 3), dtype=np.float32)

    try:
        font_hero = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 104)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 44)
        font_poetic = ImageFont.truetype("C:/Windows/Fonts/georgiai.ttf", 30)
    except Exception:
        font_hero = ImageFont.load_default()
        font_lyric = font_hero
        font_poetic = font_hero

    silent_mp4 = OUT_DIR / "_silent_09_mv.mp4"
    final_mp4 = OUT_DIR / "09_MV_Numba_80k_3D_Particle_Avatar_30s.mp4"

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

        spec_low = float(spec_24[2][frame] + spec_24[4][frame]) * 0.5
        spec_mid = float(spec_24[10][frame] + spec_24[12][frame]) * 0.5
        spec_high = float(spec_24[18][frame] + spec_24[21][frame]) * 0.5

        shot = data["shots"][0]
        for s in data["shots"]:
            if s["start_sec"] <= t <= s["end_sec"]:
                shot = s
                break
        s_id = shot["id"]

        tx, ty, tz, target_col = targets[s_id]

        # Silky comet-trail persistence
        canvas *= 0.72

        # Subtle 3D camera sway & beat-kick zoom so silhouettes stay centered and unmistakable
        cam_yaw = math.sin(t * 0.9) * 0.14
        cam_pitch = math.cos(t * 0.7) * 0.05
        cam_zoom = 1.0 + kick * (0.08 if s_id == 7 else 0.045) + (0.08 if s_id == 5 else 0.0)

        step_and_splat_70k_particles(
            px, py, pz, vx, vy, vz,
            tx, ty, tz, col, target_col, is_flock, canvas,
            t, s_id, kick, snare,
            cam_yaw, cam_pitch, cam_zoom,
            spec_low, spec_mid, spec_high,
        )

        # Combine nebula backdrop + subtle character edge-hologram + 70,000 glowing 3D particles!
        bg = backdrops[s_id] * (0.85 + 0.25 * kick)
        holo = edge_holograms[s_id] * (0.32 + 0.18 * kick)
        frame_f32 = np.clip(bg + holo + canvas, 0.0, 255.0).astype(np.uint8)

        # Lush optical bloom
        small = cv2.resize(frame_f32, (W // 4, H // 4))
        bloom_wide = cv2.GaussianBlur(small, (21, 21), 6.0)
        bloom_wide_up = cv2.resize(bloom_wide, (W, H))
        glow_frame = cv2.addWeighted(frame_f32, 0.82, bloom_wide_up, 0.42, 0)

        active_seg = ""
        for seg in data["segments"]:
            if seg["start"] <= t <= seg["end"]:
                active_seg = seg["text"]
                break

        rgba = render_diegetic_world_text(
            glow_frame, s_id, active_seg, t, kick,
            font_hero, font_lyric, font_poetic,
        )
        proc.stdin.write(rgba.tobytes())

        if frame % 300 == 0 and frame > 0:
            print(f"  [09 Particle Avatar V2] {frame}/1800 frames ({frame / (time.time() - t0):.1f} fps)", flush=True)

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
    print(f"[DONE] 09_MV_Numba_80k_3D_Particle_Avatar_30s.mp4 (V2) rendered in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
