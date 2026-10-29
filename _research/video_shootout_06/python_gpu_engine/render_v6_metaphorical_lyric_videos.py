"""
V6 Full-Length (3:02 @ 1080p60) Metaphorical Lyrical Music Video Suite:
Renders the complete 181.91s (10,915 frames @ 60fps) track "06 - The Drug That Saved Me"
across an 8-Act Non-Literal Metaphorical 3D Volumetric Shader + 120,000-Particle Fluid Odyssey,
with integrated Kinetic Typography, Word-Level Optical Focus-Pull, and 9-Beacon Constellation,
simultaneously outputting all 3 Visual Editions:
  1. 01_FULL_Chromatic_Gold_Emerald_Lyric_Video.mp4
  2. 02_FULL_Monochrome_Noir_Chiaroscuro_Lyric_Video.mp4
  3. 03_FULL_DirectorTheme_Crimson_Eclipse_Lyric_Video.mp4
"""

import json
import math
import os
import subprocess
import time
import cv2
import moderngl
import numpy as np
from numba import njit

from lyric_atlas_builder import build_segment_plate

WIDTH, HEIGHT = 1920, 1080
FPS = 60
N_PARTICLES = 120000

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06"
TELEMETRY_PATH = os.path.join(BASE_DIR, "shared", "full_track_telemetry_182s.json")
TRACK_DIR = r"e:\Workspace\AI Music Studio\The Statistics Series\Vol 2 - The Inference Engine\06 - The Drug That Saved Me"
AUDIO_PATH = os.path.join(TRACK_DIR, "The Drug That Saved Me.mp3")
COVER_PATH = os.path.join(TRACK_DIR, "The Drug That Saved Me (V1) - Cover.png")

OUT_DIR = os.path.join(BASE_DIR, "outputs_v6_metaphorical_lyric_videos")
os.makedirs(OUT_DIR, exist_ok=True)

OUT_MP4_CHROMATIC = os.path.join(OUT_DIR, "01_FULL_Chromatic_Gold_Emerald_Lyric_Video.mp4")
OUT_MP4_MONOCHROME = os.path.join(OUT_DIR, "02_FULL_Monochrome_Noir_Chiaroscuro_Lyric_Video.mp4")
OUT_MP4_CRIMSON = os.path.join(OUT_DIR, "03_FULL_DirectorTheme_Crimson_Eclipse_Lyric_Video.mp4")


# ==============================================================================
# NUMBA 120,000 SUB-PIXEL FLUID PARTICLE SOLVER ACROSS ALL 8 METAPHORICAL ACTS
# ==============================================================================
@njit(fastmath=True)
def init_particles(n):
    pos = np.zeros((n, 3), dtype=np.float32)
    vel = np.zeros((n, 3), dtype=np.float32)
    cluster = np.zeros(n, dtype=np.int32)
    seed = np.zeros(n, dtype=np.float32)
    for i in range(n):
        u = (i + 0.5) / n
        seed[i] = (i * 0.61803398875) % 1.0
        cluster[i] = i % 100
        s = (u - 0.5) * 10.0
        ang = u * 24.0
        r = 0.35 + 0.45 * (seed[i] ** 0.7)
        pos[i, 0] = s
        pos[i, 1] = math.sin(s * 0.7) * 0.55 + math.cos(ang) * r * 0.5
        pos[i, 2] = math.cos(s * 0.5) * 0.85 + math.sin(ang) * r
    return pos, vel, cluster, seed


@njit(fastmath=True)
def update_particles_v6(
    pos, vel, cluster, seed, out_vbo,
    t, dt, kick, snare, rms, low_e, mid_e, high_e
):
    n = pos.shape[0]

    # Precompute lantern positions for Act I (8.0..16.2s)
    c_cx = np.zeros(100, dtype=np.float32)
    c_cy = np.zeros(100, dtype=np.float32)
    c_cz = np.zeros(100, dtype=np.float32)
    c_alive = np.zeros(100, dtype=np.float32)

    if 7.5 <= t <= 17.5:
        ext_prog = min(1.0, max(0.0, (t - 8.2) / 7.8))
        c_cx[0] = math.sin(t * 0.8) * 0.05
        c_cy[0] = math.cos(t * 1.0) * 0.05
        c_cz[0] = 0.0
        c_alive[0] = 1.0
        for c in range(1, 100):
            fi = float(c)
            h1 = (math.sin(fi * 127.1) * 43758.5453) % 1.0
            if h1 < 0.0: h1 += 1.0
            h2 = (math.sin(fi * 311.7) * 43758.5453) % 1.0
            if h2 < 0.0: h2 += 1.0
            h3 = (math.sin(fi * 74.7) * 43758.5453) % 1.0
            if h3 < 0.0: h3 += 1.0
            death_t = ((fi * 0.618034) % 1.0) * 0.90 + 0.04
            alive = 1.0 - max(0.0, min(1.0, (ext_prog - death_t) / 0.06))
            c_alive[c] = alive
            rad = 0.65 + h1 * 4.2
            ang = h2 * 6.2831853 + t * (0.08 + 0.05 * h3)
            c_cx[c] = math.cos(ang) * rad
            c_cy[c] = (math.sin(ang * 1.5) * 0.45 * rad) - (1.0 - alive) * (h1 * 1.4)
            c_cz[c] = math.sin(ang) * rad - 0.4

    for i in range(n):
        px = pos[i, 0]
        py = pos[i, 1]
        pz = pos[i, 2]
        vx = vel[i, 0]
        vy = vel[i, 1]
        vz = vel[i, 2]
        u = (i + 0.5) / n
        sd = seed[i]
        cid = cluster[i]

        cr = 1.0
        cg = 1.0
        cb = 1.0
        alpha = 0.85
        psize = 1.8 if sd < 0.88 else 4.8

        # ----------------------------------------------------------------------
        # ACT I: Freezing Horizon (0-8s) -> Contracting Lung/Lamps (8-16.2s) -> Kintsugi Supernova (16.2-24.5s)
        # ----------------------------------------------------------------------
        if t < 8.0:
            # High-altitude flight: undulating aerodynamic golden-amber particle ribbon & vortices
            s = (u - 0.5) * 12.0
            curv_x = s + math.sin(t * 0.8 + u * 6.0) * 0.4
            curv_y = math.sin(s * 0.55 - t * 2.2) * 0.65 + math.cos(u * 16.0 + t) * 0.25 * (1.0 + rms * 0.5)
            curv_z = math.cos(s * 0.45 + t * 1.4) * 1.1 - 0.5
            rad = 0.15 + 0.35 * (sd ** 0.6)
            ang = u * 42.0 + t * 2.5
            tx = curv_x + math.cos(ang) * rad
            ty = curv_y + math.sin(ang) * rad * 0.6
            tz = curv_z + math.sin(ang) * rad
            vx = (vx + (tx - px) * 5.5 * dt) * 0.90
            vy = (vy + (ty - py) * 5.5 * dt) * 0.90
            vz = (vz + (tz - pz) * 5.5 * dt) * 0.90
            # Golden amber & sunset silk colors
            cr, cg, cb = 1.0, 0.78 - 0.25 * (sd ** 1.5), 0.32 + 0.30 * (1.0 - sd)
            alpha = 0.75 + 0.20 * kick
            psize = 1.6 if sd < 0.88 else 4.6

        elif t < 16.26:
            # Contracting Lung Lattice / 100 Extinguishing Lanterns
            alive = c_alive[cid]
            ang1 = u * 62.83 + t * 1.2
            ang2 = sd * 3.14159
            if cid == 0:
                # The 1 surviving central ember (Austin Bradford Hill)
                rad = 0.08 + 0.16 * (sd ** 0.6) * (1.0 + 0.35 * rms)
                tx = c_cx[0] + math.cos(ang1) * math.sin(ang2) * rad
                ty = c_cy[0] + math.sin(ang1) * math.sin(ang2) * rad
                tz = c_cz[0] + math.cos(ang2) * rad
                vx = (vx + (tx - px) * 9.0 * dt) * 0.85
                vy = (vy + (ty - py) * 9.0 * dt) * 0.85
                vz = (vz + (tz - pz) * 9.0 * dt) * 0.85
                cr, cg, cb = 1.0, 0.65 + 0.30 * (1.0 - sd), 0.22
                alpha = 0.92
                psize = 2.0 if sd < 0.85 else 5.8
            else:
                # 99 extinguishing cold embers sinking into darkness
                rad = (0.04 + 0.14 * (sd ** 0.7)) * (0.35 + 0.65 * alive) + (1.0 - alive) * 0.35
                tx = c_cx[cid] + math.cos(ang1) * math.sin(ang2) * rad
                ty = c_cy[cid] + math.sin(ang1) * math.sin(ang2) * rad + (1.0 - alive) * (sd * 0.65)
                tz = c_cz[cid] + math.cos(ang2) * rad
                pull = 5.0 if alive > 0.1 else 1.3
                vx = (vx + (tx - px) * pull * dt) * 0.90
                vy = (vy + (ty - py) * pull * dt + 0.35 * (1.0 - alive) * dt) * 0.90
                vz = (vz + (tz - pz) * pull * dt) * 0.90
                cr = 0.12 * (1.0 - alive) + 1.0 * alive
                cg = 0.18 * (1.0 - alive) + 0.65 * alive
                cb = 0.32 * (1.0 - alive) + 0.20 * alive
                alpha = 0.14 * (1.0 - alive) + 0.75 * alive
                psize = 1.3 if sd < 0.88 else 4.0

        elif t < 24.5:
            # "I SURVIVED" Kintsugi Supernova (16.26-18.0) -> Laser Cathedral (18.0-24.5)
            if t < 18.0:
                lt = (t - 16.26) / 1.74
                ga = i * 2.3999632
                pmod = 1.0 + 0.45 * math.cos(ga * 8.0) * math.sin(lt * 3.14159)
                rt = (0.10 + 3.8 * (u ** 0.52) * (0.22 + 0.88 * (lt ** 0.62))) * pmod
                tx = math.cos(ga + lt * 0.8) * rt
                ty = math.sin(ga + lt * 0.8) * rt * 0.65
                tz = math.sin((u ** 0.5) * 3.14159) * 0.8 - 0.4
                vx = (vx + (tx - px) * 11.0 * dt) * 0.82
                vy = (vy + (ty - py) * 11.0 * dt) * 0.82
                vz = (vz + (tz - pz) * 11.0 * dt) * 0.82
                cr, cg, cb = 1.0, 0.85 - 0.30 * u, 0.35 + 0.45 * u
                alpha = 0.85 + 0.15 * kick
                psize = 1.6 if sd < 0.88 else 5.2
            else:
                order = min(1.0, max(0.0, (t - 20.0) / 2.5))
                order = order * order * (3.0 - 2.0 * order)
                str_id = i % 48
                side = -1.0 if str_id < 24 else 1.0
                idx_h = float(str_id % 24)
                dz = ((u * 19.0) % 1.0) * 8.0 - 4.5
                persp = 1.0 / (1.0 + max(0.0, dz + 3.5) * 0.20)
                sx = side * (0.20 + idx_h * 0.18) * (0.50 + 0.80 * persp)
                sy = ((idx_h / 23.0) - 0.5) * 1.55 * persp + math.sin(dz * 3.0 - t * 14.0 + idx_h) * (0.04 + 0.08 * rms)
                curl_x = math.sin(py * 1.6 + t)
                curl_y = math.cos(px * 1.5 - t)
                vx = (vx + curl_x * 1.8 * (1.0 - order) * dt + (sx - px) * 12.0 * order * dt) * (0.91 - 0.08 * order)
                vy = (vy + curl_y * 1.8 * (1.0 - order) * dt + (sy - py) * 12.0 * order * dt) * (0.91 - 0.08 * order)
                vz = (vz + (dz - pz) * 9.0 * order * dt) * 0.89
                is_g = 1.0 if (str_id % 3 == 0) else 0.0
                cr = 0.20 * (1.0 - order) + (0.14 * (1.0 - is_g) + 1.0 * is_g) * order
                cg = 0.25 * (1.0 - order) + (0.96 * (1.0 - is_g) + 0.80 * is_g) * order
                cb = 0.32 * (1.0 - order) + (0.84 * (1.0 - is_g) + 0.32 * is_g) * order
                alpha = 0.35 * (1.0 - order) + 0.75 * order
                psize = 1.5 if sd < 0.90 else 4.6

        # ----------------------------------------------------------------------
        # ACT II: The Biased Scales of Medicine (24.5 - 40.5s)
        # ----------------------------------------------------------------------
        elif t < 40.5:
            vt = t - 24.5
            # 3D oscillating balance beam with biased right-hand vortex
            bias_tilt = math.sin(vt * 0.9) * 0.38 + 0.30
            is_favored = 1.0 if (i % 10 < 7) else -1.0
            cx_v = 1.2 * is_favored
            cy_v = 0.20 + bias_tilt * is_favored * 0.65
            ang = u * 280.0 + t * (2.8 if is_favored > 0 else 1.2) * is_favored
            rad = (0.15 + 1.45 * (sd ** 0.65)) * (0.80 if is_favored > 0 else 1.35)
            tx = cx_v + math.cos(ang) * rad
            ty = cy_v + math.sin(ang) * rad * 0.65
            tz = math.sin(ang * 0.5 + vt) * 1.1 - 0.6
            vx = (vx + (tx - px) * 7.5 * dt) * 0.87
            vy = (vy + (ty - py) * 7.5 * dt) * 0.87
            vz = (vz + (tz - pz) * 7.0 * dt) * 0.87
            if is_favored > 0.0:
                # Golden amber favored beam
                cr, cg, cb = 1.0, 0.65 + 0.25 * kick, 0.24
                alpha = 0.72
            else:
                # Sinking shadowed blue-gray beam
                cr, cg, cb = 0.24, 0.45, 0.62
                alpha = 0.42
            psize = 1.4 if sd < 0.90 else 4.4

        # ----------------------------------------------------------------------
        # ACT III: 1948 Sealed Envelopes & Randomization Gateway (40.5 - 56.42s)
        # ----------------------------------------------------------------------
        elif t < 56.42:
            arm = -1.0 if (i % 2 == 0) else 1.0
            stream_u = (u * 15.0 - (t - 40.5) * 0.65) % 1.0
            if stream_u < 0.32:
                # Incoming unrandomized stream converging into central prism
                prog = stream_u / 0.32
                tx = 0.0 + math.sin(u * 110.0 + t * 2.2) * (1.0 - prog) * 1.8
                ty = 0.15 + math.cos(u * 110.0 + t * 2.2) * (1.0 - prog) * 1.0
                tz = -3.8 * (1.0 - prog)
                cr, cg, cb = 0.95, 0.90, 0.76
            else:
                # Refracted into two perfectly balanced twin columns: Group S (Emerald) & Group C (Gold)
                prog = (stream_u - 0.32) / 0.68
                tx = arm * (0.22 + prog * 3.2)
                ty = 0.15 + math.sin(prog * 8.0 - t * 4.0) * 0.30 + (sd - 0.5) * 0.28
                tz = (sd - 0.5) * 1.1 - 0.4
                if arm < 0.0:
                    cr, cg, cb = 0.12, 0.98, 0.80  # Group S Emerald
                else:
                    cr, cg, cb = 1.0, 0.84, 0.30   # Group C Gold
            vx = (vx + (tx - px) * 10.0 * dt) * 0.84
            vy = (vy + (ty - py) * 10.0 * dt) * 0.84
            vz = (vz + (tz - pz) * 9.0 * dt) * 0.84
            alpha = 0.75 + 0.20 * kick
            psize = 1.5 if sd < 0.89 else 4.8

        # ----------------------------------------------------------------------
        # ACT IV: Chorus 1 — Sunlit Dawn & Twin Rivers of Light (56.42 - 87.5s)
        # ----------------------------------------------------------------------
        elif t < 87.5:
            bt = t - 56.42
            if i < int(n * 0.70):
                # Twin Intertwined Double-Helix Galaxy Rivers soaring across the horizon
                strand = -1.0 if (i % 2 == 0) else 1.0
                sz = (((u / 0.70) * 12.0 - bt * 3.2) % 12.0) - 6.0
                hang = sz * 0.75 - t * 3.6 + (0.0 if strand < 0.0 else 3.14159265)
                hr = 1.05 + 0.30 * math.sin(sz * 0.45 + t * 2.2) + 0.28 * kick
                tr = (sd ** 0.55) * (0.26 + 0.14 * rms)
                tang = u * 520.0 + t * 4.5
                tx = math.cos(hang) * hr + math.cos(tang) * tr
                ty = math.sin(hang) * hr * 0.58 + math.sin(tang) * tr + 0.30
                tz = sz
                vx = (vx + (tx - px) * 14.0 * dt) * 0.82
                vy = (vy + (ty - py) * 14.0 * dt) * 0.82
                vz = (vz + (tz - pz) * 10.5 * dt) * 0.82
                if strand < 0.0:
                    cr, cg, cb = 0.12 + 0.28 * kick, 0.98, 0.84
                else:
                    cr, cg, cb = 1.0, 0.82 + 0.16 * kick, 0.30
                alpha = 0.78 + 0.20 * kick
                psize = 1.7 if sd < 0.88 else 5.2
            else:
                # 3D Cymatic Ocean Wave Floor pulsing on every kick drum
                uo = (i - int(n * 0.70)) / float(n - int(n * 0.70))
                gx = ((i % 300) / 300.0 - 0.5) * 14.0
                gz = (((uo * 10.0 - bt * 2.5) % 10.0) - 5.0)
                dc = math.sqrt(gx * gx + (gz + 1.2) * (gz + 1.2))
                cy_w = -1.35 + math.sin(dc * 3.2 - t * 6.5) * (0.18 + 0.32 * kick)
                vx = (vx + (gx - px) * 11.0 * dt) * 0.84
                vy = (vy + (cy_w - py) * 11.0 * dt) * 0.84
                vz = (vz + (gz - pz) * 9.5 * dt) * 0.84
                wc = max(0.0, min(1.0, (cy_w + 1.45) / 0.55))
                cr, cg, cb = 0.10 + 0.75 * wc * kick, 0.45 + 0.50 * wc, 0.72 + 0.28 * wc
                alpha = 0.40 + 0.42 * wc
                psize = 1.4 if sd < 0.92 else 4.0

        # ----------------------------------------------------------------------
        # ACT V: The Tobacco War & The Clash with Fisher (87.5 - 120.5s)
        # ----------------------------------------------------------------------
        elif t < 120.5:
            st = t - 87.5
            is_smoke = 1.0 if (i % 3 != 0) else 0.0
            if is_smoke > 0.0:
                # Volumetric curling blue-gray smoke vortices clashing with guitar riffs
                ang_s = u * 48.0 - t * 1.8
                r_s = (0.20 + 2.2 * (sd ** 0.6)) * (1.0 + 0.45 * rms)
                vortex_y = -0.8 + ((sd + st * 0.08) % 1.0) * 2.6
                tx = math.cos(ang_s) * r_s + math.sin(t * 1.5 + sd * 10.0) * 0.45
                ty = vortex_y + math.sin(ang_s * 2.0) * 0.25
                tz = math.sin(ang_s) * r_s * 0.7 - 0.5
                vx = (vx + (tx - px) * 6.0 * dt) * 0.88
                vy = (vy + (ty - py) * 6.0 * dt) * 0.88
                vz = (vz + (tz - pz) * 6.0 * dt) * 0.88
                cr, cg, cb = 0.38 + 0.25 * mid_e, 0.42 + 0.20 * mid_e, 0.56 + 0.28 * mid_e
                alpha = 0.45 + 0.25 * rms
                psize = 1.6 if sd < 0.88 else 4.8
            else:
                # Pinned UK Constellation & Resilient Crystalline Shield of Evidence
                map_u = ((i // 3) % 250) / 250.0
                theta = map_u * 6.2831853 + t * 0.35
                r_m = 0.85 + 0.30 * math.sin(map_u * 14.0 + t * 2.0) + 0.15 * kick
                tx = math.cos(theta) * r_m
                ty = 0.15 + math.sin(theta) * r_m * 0.75
                tz = math.sin(theta * 2.0) * 0.4 - 0.2
                vx = (vx + (tx - px) * 12.0 * dt) * 0.83
                vy = (vy + (ty - py) * 12.0 * dt) * 0.83
                vz = (vz + (tz - pz) * 10.0 * dt) * 0.83
                # Golden-Cyan Shield points
                cr, cg, cb = 0.15, 0.96, 0.85
                alpha = 0.85 + 0.15 * kick
                psize = 1.8 if sd < 0.86 else 5.2

        # ----------------------------------------------------------------------
        # ACT VI: Chorus 2 — Maximum Global Anthem (120.5 - 150.0s)
        # ----------------------------------------------------------------------
        elif t < 150.0:
            gt = t - 120.5
            # Supersonic global highway of light nodes pulsing to rhythmic breath
            lane = (i % 6) - 2.5
            z_speed = 4.8 + 1.2 * kick
            sz = (((u * 16.0 - gt * z_speed) % 16.0) - 8.0)
            persp = 1.0 / (1.0 + max(0.0, sz + 6.0) * 0.18)
            tx = lane * 0.85 * (0.60 + 0.85 * persp) + math.sin(sz * 0.6 + t * 3.0) * 0.25
            ty = 0.25 + math.cos(sz * 0.8 + t * 4.0) * 0.35 * persp + (sd - 0.5) * 0.30
            tz = sz
            vx = (vx + (tx - px) * 14.0 * dt) * 0.81
            vy = (vy + (ty - py) * 14.0 * dt) * 0.81
            vz = (vz + (tz - pz) * 11.0 * dt) * 0.81
            lane_id = i % 6
            if lane_id in (0, 3):
                cr, cg, cb = 1.0, 0.84 + 0.16 * kick, 0.32  # Gold
            elif lane_id in (1, 4):
                cr, cg, cb = 0.10 + 0.25 * kick, 0.98, 0.82  # Emerald
            else:
                cr, cg, cb = 0.85, 0.65, 1.0                 # Violet Starlight
            alpha = 0.80 + 0.20 * kick
            psize = 1.7 if sd < 0.87 else 5.4

        # ----------------------------------------------------------------------
        # ACT VII: The Bridge — Nine Beacons of Causation (150.0 - 167.0s)
        # ----------------------------------------------------------------------
        elif t < 167.0:
            bt = t - 150.0
            # 9 Colossal Lighthouse Fresnel Beacons in majestic arc
            beacon_id = i % 9
            b_active_t = beacon_id * 1.75
            is_lit = 1.0 if (bt >= b_active_t) else 0.15
            b_ang = -1.45 + (beacon_id / 8.0) * 2.90
            b_rad = 3.2
            b_cx = math.sin(b_ang) * b_rad
            b_cy = 0.10 + math.cos(b_ang) * 0.45
            b_cz = -1.2 + math.cos(b_ang) * 1.5

            if u < 0.35:
                # Vertical towering beam of solid light
                h = (sd * 4.5) - 1.2
                tx = b_cx + (sd - 0.5) * 0.12 * is_lit
                ty = h
                tz = b_cz
                vx = (vx + (tx - px) * 11.0 * dt) * 0.83
                vy = (vy + (ty - py) * 11.0 * dt) * 0.83
                vz = (vz + (tz - pz) * 11.0 * dt) * 0.83
                cr, cg, cb = 1.0, 0.92, 0.70
                alpha = 0.85 * is_lit
                psize = 1.8 if sd < 0.85 else 5.6
            else:
                # Rolling sea mist illuminated by the 9 beacon beams
                mist_ang = u * 45.0 + t * 0.6
                mist_rad = 0.8 + 2.8 * (sd ** 0.7)
                tx = math.cos(mist_ang) * mist_rad
                ty = -0.45 + (sd - 0.5) * 0.85
                tz = math.sin(mist_ang) * mist_rad * 0.6
                vx = (vx + (tx - px) * 5.0 * dt) * 0.89
                vy = (vy + (ty - py) * 5.0 * dt) * 0.89
                vz = (vz + (tz - pz) * 5.0 * dt) * 0.89
                cr = 0.25 + 0.70 * (is_lit if beacon_id < 5 else 0.5)
                cg = 0.35 + 0.60 * (is_lit if beacon_id < 5 else 0.5)
                cb = 0.55 + 0.40 * is_lit
                alpha = 0.35 + 0.35 * is_lit
                psize = 1.5 if sd < 0.90 else 4.2

        # ----------------------------------------------------------------------
        # ACT VIII: Outro — 1991 & The Stilled Waters (167.0 - 181.91s)
        # ----------------------------------------------------------------------
        else:
            ot = t - 167.0
            calm = min(1.0, ot / 6.0)
            if cid == 0:
                # Gentle central rising beacon into quiet twilight
                tx = math.sin(t * 0.3) * 0.04
                ty = -0.15 + min(0.95, ot * 0.06)
                tz = 0.0
                rad = 0.05 + 0.14 * (sd ** 0.6)
                ang = sd * 6.28318 + t * 1.0
                vx = (vx + (tx + math.cos(ang) * rad - px) * 6.5 * dt) * 0.89
                vy = (vy + (ty + math.sin(ang) * rad - py) * 6.5 * dt) * 0.89
                vz = (vz + (tz - pz) * 6.5 * dt) * 0.89
                cr, cg, cb = 1.0, 0.90, 0.52
                alpha = 0.88 * (1.0 - max(0.0, (ot - 11.0) / 3.9))
                psize = 1.8 if sd < 0.85 else 5.5
            else:
                # Mirror-smooth tranquil water with gentle settling particles
                tx = ((u - 0.5) * 9.5) + math.sin(t * 0.3 + cid) * 0.12
                ty = -0.65 + ((sd + ot * 0.025) % 1.0) * 1.95
                tz = ((cid / 100.0) - 0.5) * 4.5 - 0.6
                vx = (vx + (tx - px) * 3.8 * dt) * 0.93
                vy = (vy + (ty - py) * 3.8 * dt) * 0.93
                vz = (vz + (tz - pz) * 3.8 * dt) * 0.93
                fade = 1.0 - max(0.0, (ot - 10.5) / 4.4)
                cr, cg, cb = 1.0 * fade, 0.80 * fade, 0.42 * fade
                alpha = 0.45 * fade
                psize = 1.4 if sd < 0.88 else 4.4

        px += vx * dt
        py += vy * dt
        pz += vz * dt
        pos[i, 0] = px
        pos[i, 1] = py
        pos[i, 2] = pz
        vel[i, 0] = vx
        vel[i, 1] = vy
        vel[i, 2] = vz

        # Perspective 3D -> 2D NDC projection with widescreen 16:9 framing
        cam_z = 2.85
        depth = max(0.20, cam_z - pz)
        fov = 1.25
        ndc_x = (px * fov / depth) / (16.0 / 9.0)
        ndc_y = py * fov / depth
        dof = abs(pz) * 0.38
        fsize = min(15.0, max(1.2, psize * (1.45 / depth) * (1.0 + dof * 0.55)))

        out_vbo[i, 0] = ndc_x
        out_vbo[i, 1] = ndc_y
        out_vbo[i, 2] = fsize
        out_vbo[i, 3] = cr
        out_vbo[i, 4] = cg
        out_vbo[i, 5] = cb
        out_vbo[i, 6] = alpha / (1.0 + dof * 0.60)


# ==============================================================================
# GLSL SHADERS: 8-ACT 3D VOLUMETRIC BACKGROUND + POINT SPRITES + 3 EDITIONS
# ==============================================================================
QUAD_VERT = """
#version 330
in vec2 in_pos;
out vec2 v_uv;
void main() {
    v_uv = in_pos * 0.5 + 0.5;
    gl_Position = vec4(in_pos, 0.0, 1.0);
}
"""

SCENE_8ACTS_FRAG = """
#version 330
in vec2 v_uv;
out vec4 fragColor;

uniform sampler2D u_cover;
uniform float u_time;
uniform float u_kick;
uniform float u_snare;
uniform float u_rms;
uniform float u_low;
uniform float u_mid;
uniform float u_high;

float hash11(float p) {
    p = fract(p * 0.1031);
    p *= p + 33.33;
    p *= p + p;
    return fract(p);
}

float hash21(vec2 p) {
    vec3 p3 = fract(vec3(p.xyx) * 0.1031);
    p3 += dot(p3, p3.yzx + 33.33);
    return fract((p3.x + p3.y) * p3.z);
}

float vnoise2(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    return mix(
        mix(hash21(i + vec2(0.0, 0.0)), hash21(i + vec2(1.0, 0.0)), f.x),
        mix(hash21(i + vec2(0.0, 1.0)), hash21(i + vec2(1.0, 1.0)), f.x),
        f.y
    );
}

float fbm2(vec2 p) {
    float v = 0.0;
    float a = 0.5;
    mat2 rot = mat2(0.8, 0.6, -0.6, 0.8);
    for (int i = 0; i < 4; i++) {
        v += a * vnoise2(p);
        p = rot * p * 2.02 + vec2(7.3, 11.9);
        a *= 0.5;
    }
    return v;
}

// Act I (0-24.5s): Flight Sky (0-8) -> Sanatorium Gloom (8-16) -> Golden Dawn (16-24.5)
vec3 renderAct1(vec2 p, float t) {
    if (t < 8.0) {
        // High altitude golden sky with soft cloud layers & water mirror
        float horizon = -0.18;
        bool water = p.y < horizon;
        vec2 q = p;
        if (water) {
            float d = horizon - p.y;
            q = vec2(p.x + sin(d * 50.0 - t * 4.0) * 0.015 * d, horizon + d);
        }
        float y = clamp(q.y - horizon, 0.0, 1.2);
        vec3 sky = mix(vec3(0.92, 0.52, 0.20), vec3(0.12, 0.14, 0.32), smoothstep(0.0, 0.95, y));
        float c = fbm2(vec2(q.x * 1.5 - t * 0.09, y * 2.4));
        sky = mix(sky, vec3(1.0, 0.78, 0.40), smoothstep(0.40, 0.75, c) * 0.75);
        vec2 sp = q - vec2(0.0, 0.08);
        float rays = 0.5 + 0.5 * sin(atan(sp.y, sp.x) * 14.0 + t * 0.5);
        sky += vec3(1.0, 0.72, 0.30) * pow(rays, 4.0) * 0.18 * smoothstep(1.2, 0.0, length(sp));
        if (water) sky *= vec3(0.55, 0.65, 0.85);
        return sky;
    } else if (t < 16.26) {
        // Deep indigo/obsidian sanatorium gloom with moonlight shaft
        float prog = (t - 8.0) / 8.26;
        vec3 col = mix(vec3(0.015, 0.02, 0.04), vec3(0.005, 0.008, 0.018), clamp(p.y + 0.5, 0.0, 1.0));
        float moon_shaft = exp(-abs(p.x + 0.25 - p.y * 0.35) * 12.0) * 0.35;
        col += vec3(0.45, 0.65, 0.95) * moon_shaft * (1.0 - prog * 0.5);
        return col;
    } else {
        // "I SURVIVED" Golden Kintsugi Dawn Burst
        float prog = min(1.0, (t - 16.26) / 2.0);
        vec3 col = mix(vec3(0.01, 0.015, 0.03), vec3(0.18, 0.12, 0.06), prog);
        float burst = exp(-length(p - vec2(0.0, 0.05)) * (4.5 - 2.5 * prog));
        col += vec3(1.0, 0.82, 0.38) * burst * (1.2 + 0.4 * u_kick);
        return col;
    }
}

// Act II (24.5-40.5s): The Biased Scales & Mathematical Gaussian Order
vec3 renderAct2_BiasedScales(vec2 p, float t) {
    vec3 col = mix(vec3(0.012, 0.015, 0.028), vec3(0.025, 0.04, 0.07), clamp(p.y + 0.5, 0.0, 1.0));
    // Fulcrum pillar
    float d_col = abs(p.x) - 0.025;
    col += vec3(0.85, 0.72, 0.35) * exp(-abs(d_col) * 75.0) * smoothstep(0.45, -0.65, p.y) * 0.5;
    // Tipping balance beam
    float tilt = sin((t - 24.5) * 0.9) * 0.38 + 0.30;
    float beam_y = -p.x * tan(tilt) + 0.15;
    float d_beam = abs(p.y - beam_y);
    col += vec3(1.0, 0.80, 0.35) * exp(-d_beam * 80.0) * step(abs(p.x), 1.25) * 0.85;
    // Golden glow on favored right side
    vec2 right_pan = vec2(1.15, -1.15 * tan(tilt) + 0.15);
    col += vec3(1.0, 0.62, 0.22) * (0.012 * (1.0 + 0.5 * u_kick) / (0.002 + dot(p - right_pan, p - right_pan) * 4.0));
    return col;
}

// Act III (40.5-56.42s): 1948 Randomization Gateway & Twin Refracted Beams
vec3 renderAct3_RandomizationGateway(vec2 p, float t) {
    vec3 col = mix(vec3(0.01, 0.018, 0.032), vec3(0.025, 0.055, 0.09), clamp(p.y + 0.5, 0.0, 1.0));
    vec2 cp = p - vec2(0.0, 0.15);
    float rot = t * 0.85;
    vec2 rp = mat2(cos(rot), -sin(rot), sin(rot), cos(rot)) * cp;
    // Central Octahedral Prism of Randomization
    float d_oct = (abs(rp.x) + abs(rp.y) * 1.25) - (0.28 + 0.03 * u_kick);
    float edge = exp(-abs(d_oct) * 90.0);
    float inner_facet = exp(-abs(rp.x) * 95.0) * step(d_oct, 0.0) + exp(-abs(rp.y) * 95.0) * step(d_oct, 0.0);
    col += vec3(0.90, 0.98, 0.95) * (edge * 1.5 + inner_facet * 0.75);
    // Two symmetrical refracted light beams: Emerald (Left) and Gold (Right)
    if (cp.x < -0.15) {
        float b_y = abs(cp.y - (cp.x + 0.15) * 0.12 * sin(t * 2.0));
        col += vec3(0.12, 0.98, 0.80) * (0.008 * (1.0 + 0.4 * u_kick) / (0.001 + b_y * b_y * 18.0));
    }
    if (cp.x > 0.15) {
        float b_y = abs(cp.y + (cp.x - 0.15) * 0.12 * sin(t * 2.0));
        col += vec3(1.0, 0.84, 0.30) * (0.008 * (1.0 + 0.4 * u_kick) / (0.001 + b_y * b_y * 18.0));
    }
    return col;
}

// Act IV (56.42-87.5s): Chorus 1 — Cathedral Colonnades & Sunlit Dawn
vec3 renderAct4_ChorusDawn(vec2 p, float t) {
    // Rich golden-blue atmosphere
    vec3 col = mix(vec3(0.02, 0.04, 0.09), vec3(0.06, 0.16, 0.28), clamp(p.y + 0.5, 0.0, 1.0));
    // Pointed cathedral arches receding into infinity
    for (int a = 1; a <= 5; a++) {
        float fa = float(a);
        float z = mod(fa * 0.40 - t * 0.30, 2.0);
        if (z > 0.12) {
            float w = (1.05 - max(0.0, p.y) * 0.42) / z;
            float d_arch = abs(abs(p.x) - w);
            vec3 aCol = (a % 2 == 0) ? vec3(0.12, 0.98, 0.80) : vec3(1.0, 0.84, 0.30);
            col += aCol * exp(-d_arch * 60.0) * exp(-z * 0.85) * (0.50 + 0.40 * u_kick);
        }
    }
    // Crepuscular golden sunbeams
    vec2 sp = p - vec2(0.0, 0.25);
    float rays = 0.5 + 0.5 * sin(atan(sp.y, sp.x) * 16.0 + t * 0.8);
    col += vec3(1.0, 0.80, 0.35) * pow(rays, 3.5) * 0.28 * smoothstep(1.5, 0.0, length(sp));
    return col;
}

// Act V (87.5-120.5s): Tobacco Storm vs Crystalline Shield of Evidence
vec3 renderAct5_SmokeAndShield(vec2 p, float t) {
    float n = fbm2(p * 2.4 + vec2(0.0, -t * 0.50));
    vec3 col = mix(vec3(0.018, 0.022, 0.035), vec3(0.32, 0.14, 0.09), n * 0.80);
    // Crystalline harmonic shield deflecting the storm
    if (t >= 104.0) {
        vec2 cp = p - vec2(0.0, 0.15);
        float r = length(cp);
        float shield = exp(-abs(r - (0.52 + 0.04 * u_kick)) * 70.0) + exp(-abs(r - 0.72) * 85.0) * 0.65;
        col += vec3(0.15, 0.98, 0.85) * shield * (1.2 + 0.5 * u_snare);
    }
    return col;
}

// Act VI (120.5-150.0s): Chorus 2 — Maximum Global Light Highway
vec3 renderAct6_GlobalHighway(vec2 p, float t) {
    vec3 col = mix(vec3(0.02, 0.03, 0.08), vec3(0.08, 0.18, 0.35), clamp(p.y + 0.5, 0.0, 1.0));
    // Receding perspective grid lines
    float z_speed = t * 2.8;
    for (int line = -4; line <= 4; line++) {
        float lx = float(line) * 0.32;
        float d_l = abs(p.x - lx * (1.0 - p.y * 0.65));
        vec3 lCol = (line % 2 == 0) ? vec3(1.0, 0.84, 0.30) : vec3(0.12, 0.98, 0.82);
        col += lCol * exp(-d_l * 75.0) * (0.35 + 0.25 * u_kick);
    }
    // Horizontal highway pulses
    float y_pulse = mod(p.y * 3.5 + z_speed, 1.0);
    col += vec3(1.0, 0.88, 0.45) * exp(-abs(y_pulse - 0.5) * 25.0) * 0.25 * (1.0 + u_kick);
    return col;
}

// Act VII (150.0-167.0s): The Nine Beacons Cosmic Cathedral
vec3 renderAct7_NineBeacons(vec2 p, float t) {
    vec3 col = mix(vec3(0.008, 0.012, 0.022), vec3(0.02, 0.035, 0.065), clamp(p.y + 0.5, 0.0, 1.0));
    float bt = t - 150.0;
    // 9 Beacon Beams converging onto central nexus
    for (int b = 0; b < 9; b++) {
        float active_t = float(b) * 1.75;
        if (bt >= active_t) {
            float ang = -1.45 + (float(b) / 8.0) * 2.90;
            vec2 b_pos = vec2(sin(ang) * 0.95, -0.45 + cos(ang) * 0.25);
            vec2 to_c = normalize(vec2(0.0, 0.25) - b_pos);
            vec2 d_v = p - b_pos;
            float proj = dot(d_v, to_c);
            float dist_perp = length(d_v - to_c * proj);
            if (proj > 0.0) {
                float beam = exp(-dist_perp * 45.0) * exp(-proj * 0.45);
                col += vec3(1.0, 0.90, 0.65) * beam * (0.45 + 0.30 * u_kick);
            }
        }
    }
    // Central nexus of truth
    float nexus = exp(-length(p - vec2(0.0, 0.25)) * 6.5);
    col += vec3(1.0, 0.95, 0.85) * nexus * (0.85 + 0.45 * u_kick);
    return col;
}

// Act VIII (167.0-181.91s): Outro — Stilled Waters & Twilight
vec3 renderAct8_StilledWaters(vec2 p, float t) {
    float ot = t - 167.0;
    float fade = 1.0 - smoothstep(10.0, 14.8, ot);
    float horizon = -0.15;
    bool water = p.y < horizon;
    vec3 col;
    if (water) {
        col = vec3(0.008, 0.015, 0.030) * fade;
    } else {
        float y = p.y - horizon;
        vec3 twilight = mix(vec3(0.85, 0.48, 0.22), vec3(0.08, 0.10, 0.25), smoothstep(0.0, 0.85, y));
        col = twilight * fade;
    }
    return col;
}

void main() {
    vec2 p = (v_uv - 0.5) * vec2(16.0 / 9.0, 1.0) * 2.0;
    float t = u_time;
    vec3 col;

    if (t < 24.5) col = renderAct1(p, t);
    else if (t < 40.5) col = renderAct2_BiasedScales(p, t);
    else if (t < 56.42) col = renderAct3_RandomizationGateway(p, t);
    else if (t < 87.5) col = renderAct4_ChorusDawn(p, t);
    else if (t < 120.5) col = renderAct5_SmokeAndShield(p, t);
    else if (t < 150.0) col = renderAct6_GlobalHighway(p, t);
    else if (t < 167.0) col = renderAct7_NineBeacons(p, t);
    else col = renderAct8_StilledWaters(p, t);

    fragColor = vec4(col, 1.0);
}
"""

PARTICLE_VERT = """
#version 330
in vec2 in_pos;
in float in_size;
in vec4 in_color;
out vec4 v_color;
out float v_size;

void main() {
    gl_Position = vec4(in_pos, 0.0, 1.0);
    gl_PointSize = in_size;
    v_color = in_color;
    v_size = in_size;
}
"""

PARTICLE_FRAG = """
#version 330
in vec4 v_color;
in float v_size;
out vec4 fragColor;

void main() {
    vec2 coord = gl_PointCoord - vec2(0.5);
    float d = length(coord) * 2.0;
    if (d > 1.0) discard;
    float core = exp(-d * d * 5.0);
    float ring = smoothstep(0.65, 0.88, d) * (1.0 - smoothstep(0.88, 1.0, d)) * clamp((v_size - 3.0) / 5.0, 0.0, 0.65);
    float intensity = core + ring;
    fragColor = vec4(v_color.rgb * intensity, v_color.a * intensity);
}
"""

POST_LYRIC_FRAG = """
#version 330
in vec2 v_uv;
out vec4 fragColor;

uniform sampler2D u_scene_tex;
uniform sampler2D u_lyric_tex;
uniform float u_time;
uniform float u_kick;
uniform float u_mid;
uniform float u_seg_alpha;
uniform float u_active_word;
uniform int u_theme;

vec3 rgb2hsv(vec3 c) {
    vec4 K = vec4(0.0, -1.0 / 3.0, 2.0 / 3.0, -1.0);
    vec4 p = mix(vec4(c.bg, K.wz), vec4(c.gb, K.xy), step(c.b, c.g));
    vec4 q = mix(vec4(p.xyw, c.r), vec4(c.r, p.yzx), step(p.x, c.r));
    float d = q.x - min(q.w, q.y);
    float e = 1.0e-10;
    return vec3(abs(q.z + (q.w - q.y) / (6.0 * d + e)), d / (q.x + e), q.x);
}

vec3 hsv2rgb(vec3 c) {
    vec4 K = vec4(1.0, 2.0 / 3.0, 1.0 / 3.0, 3.0);
    vec3 p = abs(fract(c.xxx + K.xyz) * 6.0 - K.www);
    return c.z * mix(K.xxx, clamp(p - K.xxx, 0.0, 1.0), c.y);
}

void main() {
    vec2 uv = v_uv;
    vec4 scene = texture(u_scene_tex, uv);
    vec3 col = scene.rgb;

    // -------------------------------------------------------------------------
    // KINETIC LYRIC TYPOGRAPHY & BEACON CONSTELLATION COMPOSITING
    // -------------------------------------------------------------------------
    vec4 lyr = texture(u_lyric_tex, uv);
    float text_sharp = lyr.r;
    float text_bokeh = lyr.g;
    float word_id_val = lyr.b;
    float constell_mask = lyr.a;

    // Active sung word highlight
    float is_active_word = 0.0;
    if (u_active_word > 0.001 && word_id_val > 0.001) {
        float diff = abs(word_id_val - u_active_word);
        is_active_word = smoothstep(0.025, 0.0, diff);
    }

    // Editorial Font Styling per Theme
    vec3 text_base_col;
    vec3 text_active_col;
    vec3 text_halo_col;

    if (u_theme == 0) {
        // Vibrant Chromatic: Warm Ivory -> Blinding Molten Gold
        text_base_col = vec3(0.95, 0.92, 0.84);
        text_active_col = vec3(1.0, 0.95, 0.45);
        text_halo_col = vec3(1.0, 0.80, 0.28);
    } else if (u_theme == 1) {
        // Monochrome Noir: Crisp Silver-White -> Platinum Glint
        text_base_col = vec3(0.92, 0.94, 0.96);
        text_active_col = vec3(1.0, 1.0, 1.0);
        text_halo_col = vec3(0.85, 0.90, 0.98);
    } else {
        // Crimson Eclipse: Rose-Pearl -> Radiant Crimson
        text_base_col = vec3(0.95, 0.88, 0.90);
        text_active_col = vec3(1.0, 0.35, 0.42);
        text_halo_col = vec3(0.95, 0.22, 0.35);
    }

    vec3 glyph_col = mix(text_base_col, text_active_col, is_active_word * 0.90);
    float focus_pull = mix(text_bokeh, text_sharp, clamp(u_seg_alpha * 1.5, 0.0, 1.0));
    float text_lum = mix(focus_pull, text_sharp, 0.75);

    // Apply Subtle Dark Text Under-Shadow for 100% Readability
    col = mix(col, col * 0.25, text_bokeh * 0.55 * u_seg_alpha);

    // Composite Sharp Text + Active Halation
    col += glyph_col * text_lum * u_seg_alpha * 1.25;
    col += text_halo_col * text_bokeh * is_active_word * u_seg_alpha * (0.85 + 0.35 * u_kick);

    // Composite 9-Beacon Constellation Diagram
    if (constell_mask > 0.001) {
        vec3 constell_col = (u_theme == 2) ? vec3(1.0, 0.45, 0.55) : vec3(1.0, 0.88, 0.40);
        col += constell_col * constell_mask * u_seg_alpha * 0.95;
    }

    // -------------------------------------------------------------------------
    // COLOR EDITIONS POST-GRADING
    // -------------------------------------------------------------------------
    if (u_theme == 1) {
        // EDITION 2: Monochrome Noir (35mm Silver-Gelatin Chiaroscuro)
        float lum = dot(col, vec3(0.299, 0.587, 0.114));
        // Deep photographic S-Curve
        lum = clamp(lum, 0.0, 1.0);
        float s_lum = lum * lum * (3.0 - 2.0 * lum);
        s_lum = pow(s_lum, 1.15) * 1.12;
        col = vec3(s_lum);
    } else if (u_theme == 2) {
        // EDITION 3: Director's Theme (Crimson Eclipse & Cyan Starlight)
        vec3 hsv = rgb2hsv(col);
        // Map golden/warm hues toward arterial ruby-crimson
        if (hsv.x > 0.08 && hsv.x < 0.20) {
            hsv.x = mod(hsv.x - 0.12, 1.0);
            hsv.y = min(1.0, hsv.y * 1.25);
        }
        // Map cool greens toward electric cyan
        if (hsv.x > 0.30 && hsv.x < 0.55) {
            hsv.x = 0.52;
            hsv.y = min(1.0, hsv.y * 1.15);
        }
        col = hsv2rgb(hsv);
        // Deep crimson tint in shadows
        float shadow_w = 1.0 - smoothstep(0.0, 0.55, dot(col, vec3(0.333)));
        col += vec3(0.12, 0.015, 0.035) * shadow_w;
    }

    // Letterbox cinematic crop
    float v_border = step(0.045, uv.y) * step(uv.y, 0.955);
    col *= v_border;

    // Fade in at start and fade out at end
    col *= smoothstep(0.0, 1.0, u_time) * smoothstep(181.91, 179.5, u_time);

    fragColor = vec4(clamp(col, 0.0, 1.0), 1.0);
}
"""


def spawn_ffmpeg_encoder(out_path: str) -> subprocess.Popen:
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}", "-pix_fmt", "bgr24", "-r", str(FPS),
        "-i", "-",
        "-i", AUDIO_PATH,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k",
        "-metadata:g", 'title=The Drug That Saved Me (Official Cinematic Lyrical Music Video)',
        "-metadata:g", 'artist=Rishav Saigal',
        "-metadata:g", 'copyright=2026 Rishav Saigal',
        "-metadata:g", 'genre=Uplifting Pop-Rock / R&B Anthem',
        "-shortest", out_path
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)


def main():
    print("=" * 80)
    print("Starting V6 Full-Length (3:02 @ 1080p60) Metaphorical Lyrical Music Video Suite")
    print("Simultaneous 3-Edition Encoding:")
    print(f"  Edition 1 (Chromatic):  {OUT_MP4_CHROMATIC}")
    print(f"  Edition 2 (Monochrome): {OUT_MP4_MONOCHROME}")
    print(f"  Edition 3 (Crimson):    {OUT_MP4_CRIMSON}")
    print("=" * 80)

    t0 = time.time()

    # Load audio telemetry
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        telem = json.load(f)
    f60 = telem["frames_60fps"]
    total_frames = len(f60["rms"])
    print(f"Telemetry loaded: {total_frames} frames ({total_frames / FPS:.2f}s)")

    # Pre-build all 47 lyric segment plates
    seg_plates = []
    for seg in telem["segments"]:
        plate_rgba, word_windows = build_segment_plate(seg)
        seg_plates.append({
            "id": seg["id"],
            "start": seg["start"],
            "end": seg["end"],
            "rgba": plate_rgba,
            "word_windows": word_windows,
        })
    print(f"Pre-rendered all {len(seg_plates)} typographic lyric segment plates.")

    # ModernGL Setup
    ctx = moderngl.create_context(standalone=True)
    ctx.enable(moderngl.PROGRAM_POINT_SIZE)
    ctx.enable(moderngl.BLEND)

    # Textures & Framebuffers
    hdr_tex = ctx.texture((WIDTH, HEIGHT), 4, dtype="f2")
    hdr_fbo = ctx.framebuffer(color_attachments=[hdr_tex])

    out_tex = ctx.texture((WIDTH, HEIGHT), 3, dtype="f1")
    out_fbo = ctx.framebuffer(color_attachments=[out_tex])

    lyric_tex = ctx.texture((WIDTH, HEIGHT), 4, dtype="f1")
    empty_rgba = np.zeros((HEIGHT, WIDTH, 4), dtype=np.uint8)
    lyric_tex.write(empty_rgba.tobytes())

    cov_img = cv2.imread(COVER_PATH)
    if cov_img is not None:
        cov_img = cv2.resize(cov_img, (WIDTH, HEIGHT))
        cov_img = cv2.cvtColor(cov_img, cv2.COLOR_BGR2RGB)
    else:
        cov_img = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
    cov_tex = ctx.texture((WIDTH, HEIGHT), 3, cov_img[::-1].tobytes())

    quad_vbo = ctx.buffer(np.array([-1.0, -1.0, 1.0, -1.0, -1.0, 1.0, 1.0, 1.0], dtype="f4").tobytes())
    scene_prog = ctx.program(vertex_shader=QUAD_VERT, fragment_shader=SCENE_8ACTS_FRAG)
    scene_vao = ctx.simple_vertex_array(scene_prog, quad_vbo, "in_pos")

    part_prog = ctx.program(vertex_shader=PARTICLE_VERT, fragment_shader=PARTICLE_FRAG)
    part_vbo_np = np.zeros((N_PARTICLES, 7), dtype=np.float32)
    part_vbo = ctx.buffer(reserve=part_vbo_np.nbytes, dynamic=True)
    part_vao = ctx.vertex_array(part_prog, [(part_vbo, "2f 1f 4f", "in_pos", "in_size", "in_color")])

    post_prog = ctx.program(vertex_shader=QUAD_VERT, fragment_shader=POST_LYRIC_FRAG)
    post_vao = ctx.simple_vertex_array(post_prog, quad_vbo, "in_pos")

    pos, vel, cluster, seed = init_particles(N_PARTICLES)
    # Warmup Numba JIT
    update_particles_v6(pos, vel, cluster, seed, part_vbo_np, 0.0, 1.0 / 60.0, 0.0, 0.0, 0.2, 0.2, 0.2, 0.2)
    print("Numba 120,000-particle fluid solver JIT compilation complete.")

    proc_chromatic = spawn_ffmpeg_encoder(OUT_MP4_CHROMATIC)
    proc_monochrome = spawn_ffmpeg_encoder(OUT_MP4_MONOCHROME)
    proc_crimson = spawn_ffmpeg_encoder(OUT_MP4_CRIMSON)
    procs = [proc_chromatic, proc_monochrome, proc_crimson]

    current_seg_idx = -1
    dt = 1.0 / FPS

    print(f"Beginning rendering of {total_frames} frames ({total_frames / FPS:.2f}s)...")

    for idx in range(total_frames):
        t = idx / FPS
        kick = float(f60["kick_env"][idx])
        snare = float(f60["snare_env"][idx])
        rms = float(f60["rms"][idx])
        low_e = float(f60["low"][idx])
        mid_e = float(f60["mid"][idx])
        high_e = float(f60["high"][idx])

        # Active lyric segment detection
        active_idx = -1
        for s_i, sp in enumerate(seg_plates):
            if (sp["start"] - 0.22) <= t <= (sp["end"] + 0.30):
                active_idx = s_i
                break

        if active_idx != current_seg_idx:
            current_seg_idx = active_idx
            if active_idx >= 0:
                lyric_tex.write(seg_plates[active_idx]["rgba"].tobytes())
            else:
                lyric_tex.write(empty_rgba.tobytes())

        seg_alpha = 0.0
        active_word_val = 0.0
        if active_idx >= 0:
            sp = seg_plates[active_idx]
            fade_in = min(1.0, max(0.0, (t - (sp["start"] - 0.22)) / 0.28))
            fade_out = min(1.0, max(0.0, ((sp["end"] + 0.30) - t) / 0.28))
            seg_alpha = fade_in * fade_out
            w_idx_found = 1
            for w_i, (ws, we) in enumerate(sp["word_windows"]):
                if t >= ws - 0.04:
                    w_idx_found = w_i + 1
            active_word_val = min(250, w_idx_found * 12) / 255.0

        # 1. Update 120,000 Fluid Particles & Render 8-Act Scene
        update_particles_v6(pos, vel, cluster, seed, part_vbo_np, t, dt, kick, snare, rms, low_e, mid_e, high_e)
        part_vbo.write(part_vbo_np.tobytes())

        hdr_fbo.use()
        ctx.blend_func = (moderngl.ONE, moderngl.ZERO)
        cov_tex.use(0)
        for k, v in (
            ("u_cover", 0), ("u_time", t), ("u_kick", kick), ("u_snare", snare),
            ("u_rms", rms), ("u_low", low_e), ("u_mid", mid_e), ("u_high", high_e),
        ):
            if k in scene_prog:
                scene_prog[k].value = v
        scene_vao.render(moderngl.TRIANGLE_STRIP)

        ctx.blend_func = (moderngl.SRC_ALPHA, moderngl.ONE)
        part_vao.render(moderngl.POINTS)

        # 2. Render & Pipe the 3 Visual Editions
        out_fbo.use()
        ctx.blend_func = (moderngl.ONE, moderngl.ZERO)
        hdr_tex.use(0)
        lyric_tex.use(1)
        for k, v in (
            ("u_scene_tex", 0), ("u_lyric_tex", 1),
            ("u_time", t), ("u_kick", kick), ("u_mid", mid_e),
            ("u_seg_alpha", seg_alpha), ("u_active_word", active_word_val),
        ):
            if k in post_prog:
                post_prog[k].value = v

        for theme_id in range(3):
            post_prog["u_theme"].value = theme_id
            post_vao.render(moderngl.TRIANGLE_STRIP)
            raw = out_fbo.read(components=3)
            img = np.frombuffer(raw, dtype=np.uint8).reshape((HEIGHT, WIDTH, 3))[::-1]
            procs[theme_id].stdin.write(img.tobytes())

        if idx % 600 == 0 or idx == total_frames - 1:
            elapsed = time.time() - t0
            fps_cur = (idx + 1) / max(0.01, elapsed)
            eta = (total_frames - idx - 1) / max(0.01, fps_cur)
            print(f"[{idx+1:05d}/{total_frames:05d}] {t:6.2f}s | Speed: {fps_cur:5.1f} fps | ETA: {eta/60:4.1f}m")

    for p in procs:
        p.stdin.close()
        p.wait()

    total_time = time.time() - t0
    print("=" * 80)
    print(f"Rendering Complete in {total_time/60:.2f} minutes!")
    print(f"All 3 Full-Length 1080p60 Music Videos created successfully in:")
    print(f"  {OUT_DIR}")
    print("=" * 80)


if __name__ == "__main__":
    main()
