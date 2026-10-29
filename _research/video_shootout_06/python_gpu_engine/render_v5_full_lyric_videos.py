"""
Stage 2 (V5 Full-Length Metaphorical Lyrical Music Video Suite):
Renders the entire 3:01.91 (181.91s, 10,915 frames @ 1080p60) track "06 - The Drug That Saved Me"
across a 10-Act Non-Literal Metaphorical 3D Shader + 120,000 Sub-Pixel Fluid Particle Odyssey,
with integrated Kinetic Typography, Word-Level Optical Focus-Pull, and the 9-Beacon Constellation,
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
N_PARTICLES = 65000

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06"
TELEMETRY_PATH = os.path.join(BASE_DIR, "shared", "full_track_telemetry_182s.json")
TRACK_DIR = r"e:\Workspace\AI Music Studio\The Statistics Series\Vol 2 - The Inference Engine\06 - The Drug That Saved Me"
AUDIO_PATH = os.path.join(TRACK_DIR, "The Drug That Saved Me.mp3")
COVER_PATH = os.path.join(TRACK_DIR, "The Drug That Saved Me (V1) - Cover.png")

OUT_DIR = os.path.join(BASE_DIR, "outputs_v5_full_lyric_videos")
os.makedirs(OUT_DIR, exist_ok=True)

OUT_MP4_CHROMATIC = os.path.join(OUT_DIR, "01_FULL_Chromatic_Gold_Emerald_Lyric_Video.mp4")
OUT_MP4_MONOCHROME = os.path.join(OUT_DIR, "02_FULL_Monochrome_Noir_Chiaroscuro_Lyric_Video.mp4")
OUT_MP4_CRIMSON = os.path.join(OUT_DIR, "03_FULL_DirectorTheme_Crimson_Eclipse_Lyric_Video.mp4")


# ==============================================================================
# NUMBA 110,000 SUB-PIXEL FLUID PARTICLE SOLVER ACROSS ALL 10 METAPHORICAL ACTS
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
        s = (u - 0.5) * 8.0
        ang = u * 18.0
        r = 0.25 + 0.35 * (seed[i] ** 0.7)
        pos[i, 0] = s
        pos[i, 1] = math.sin(s * 0.8) * 0.45 + math.cos(ang) * r * 0.5
        pos[i, 2] = math.cos(s * 0.6) * 0.65 + math.sin(ang) * r
    return pos, vel, cluster, seed


@njit(fastmath=True)
def update_particles_10acts(
    pos, vel, cluster, seed, out_vbo,
    t, dt, kick, snare, rms, low_e, mid_e, high_e
):
    n = pos.shape[0]

    # Precompute 100 lantern centers for Act II (8.0..16.2s)
    c_cx = np.zeros(100, dtype=np.float32)
    c_cy = np.zeros(100, dtype=np.float32)
    c_cz = np.zeros(100, dtype=np.float32)
    c_alive = np.zeros(100, dtype=np.float32)

    if 7.5 <= t <= 16.5:
        ext_prog = min(1.0, max(0.0, (t - 8.2) / 7.4))
        sink = max(0.0, (t - 8.0) * 0.12)
        c_cx[0] = math.sin(t * 0.9) * 0.03
        c_cy[0] = math.cos(t * 1.1) * 0.03
        c_cz[0] = 0.0
        c_alive[0] = 1.0
        for c in range(1, 100):
            fi = float(c)
            h1 = (math.sin(fi * 127.1) * 43758.5453) % 1.0
            if h1 < 0.0:
                h1 += 1.0
            h2 = (math.sin(fi * 311.7) * 43758.5453) % 1.0
            if h2 < 0.0:
                h2 += 1.0
            h3 = (math.sin(fi * 74.7) * 43758.5453) % 1.0
            if h3 < 0.0:
                h3 += 1.0
            death_t = ((fi * 0.618034) % 1.0) * 0.92 + 0.02
            alive = 1.0 - max(0.0, min(1.0, (ext_prog - death_t) / 0.05))
            c_alive[c] = alive
            rad = 0.55 + h1 * 3.4
            ang = h2 * 6.2831853 + t * (0.07 + 0.04 * h3)
            c_cx[c] = math.cos(ang) * rad
            c_cy[c] = (h3 - 0.5) * 2.3 - sink + (1.0 - alive) * 0.5
            c_cz[c] = math.sin(ang) * rad - 1.2

    for i in range(n):
        u = (i + 0.5) / n
        sd = seed[i]
        cid = cluster[i]
        px = pos[i, 0]
        py = pos[i, 1]
        pz = pos[i, 2]
        vx = vel[i, 0]
        vy = vel[i, 1]
        vz = vel[i, 2]

        cr, cg, cb, alpha, psize = 1.0, 0.78, 0.35, 0.55, 1.4

        if t < 8.0:
            # ACT I (0.0 - 8.0s): Golden Silk Ribbon & Sunlit Cloud Motes
            if i < int(n * 0.76):
                ts = ((u / 0.76) - 0.5) * 7.2
                w1 = math.sin(ts * 0.95 - t * 2.1) * (0.45 + 0.20 * rms)
                rw = (sd - 0.5) * (0.50 + 0.22 * math.sin(ts * 0.7 + t))
                tw = ts * 0.65 - t * 1.2
                tx = ts
                ty = w1 + math.sin(tw) * rw * 0.6 + 0.22
                tz = math.cos(tw) * rw - 0.5
                vx = (vx + (tx - px) * 5.5 * dt) * 0.90
                vy = (vy + (ty - py) * 5.5 * dt) * 0.90
                vz = (vz + (tz - pz) * 5.5 * dt) * 0.90
                edge = abs(sd - 0.5) * 2.0
                cr, cg, cb = 1.0, 0.75 + 0.20 * (1.0 - edge), 0.35 + 0.40 * (1.0 - edge)
                alpha = 0.55 * min(1.0, t / 0.8)
                psize = 1.35 if sd < 0.92 else 4.2
            else:
                vx = (vx + math.sin(py * 1.4 + t * 0.6) * 0.4 * dt) * 0.96
                vy = (vy + math.cos(px * 1.1 + t * 0.5) * 0.3 * dt) * 0.96
                vz = (vz + math.sin(px * 0.8 - t * 0.4) * 0.3 * dt) * 0.96
                cr, cg, cb = 1.0, 0.68, 0.30
                alpha = 0.25 * min(1.0, t / 0.8)
                psize = 1.3 if sd < 0.82 else 6.0

        elif t < 16.2:
            # ACT II (8.0 - 16.2s): 100 Dying Soul-Lanterns & 1 Surviving Central Ember
            alive = c_alive[cid]
            ang1 = sd * 6.2831853 + t * (1.5 if cid == 0 else 0.8)
            ang2 = (u * 317.3) % 6.2831853
            if cid == 0:
                hb = 1.0 + 0.32 * kick + 0.15 * math.sin(t * 7.5)
                rad = (0.04 + 0.14 * (sd ** 0.6)) * hb
                tx = c_cx[0] + math.cos(ang1) * math.sin(ang2) * rad
                ty = c_cy[0] + math.sin(ang1) * math.sin(ang2) * rad
                tz = c_cz[0] + math.cos(ang2) * rad
                vx = (vx + (tx - px) * 8.0 * dt) * 0.86
                vy = (vy + (ty - py) * 8.0 * dt) * 0.86
                vz = (vz + (tz - pz) * 8.0 * dt) * 0.86
                cr, cg, cb = 1.0, 0.62 + 0.30 * (1.0 - sd), 0.20 + 0.25 * (1.0 - sd)
                alpha = 0.88
                psize = 1.7 if sd < 0.86 else 5.2
            else:
                rad = (0.03 + 0.11 * (sd ** 0.7)) * (0.4 + 0.6 * alive) + (1.0 - alive) * 0.26
                tx = c_cx[cid] + math.cos(ang1) * math.sin(ang2) * rad
                ty = c_cy[cid] + math.sin(ang1) * math.sin(ang2) * rad + (1.0 - alive) * (sd * 0.55)
                tz = c_cz[cid] + math.cos(ang2) * rad
                pull = 4.5 if alive > 0.1 else 1.2
                vx = (vx + (tx - px) * pull * dt) * 0.91
                vy = (vy + (ty - py) * pull * dt + 0.30 * (1.0 - alive) * dt) * 0.91
                vz = (vz + (tz - pz) * pull * dt) * 0.91
                cr = 0.12 * (1.0 - alive) + 1.0 * alive
                cg = 0.20 * (1.0 - alive) + 0.62 * alive
                cb = 0.34 * (1.0 - alive) + 0.18 * alive
                alpha = 0.12 * (1.0 - alive) + 0.72 * alive
                psize = 1.25 if sd < 0.88 else 4.0

        elif t < 24.5:
            # ACT III (16.2 - 24.5s): Kintsugi Lotus Supernova (16.2-18.0) -> Coherent Laser Harp Cathedral (18.0-24.5)
            if t < 18.0:
                lt = (t - 16.2) / 1.8
                ga = i * 2.3999632
                pmod = 1.0 + 0.38 * math.cos(ga * 8.0) * math.sin(lt * 3.14159)
                rt = (0.08 + 2.8 * (u ** 0.55) * (0.25 + 0.85 * (lt ** 0.65))) * pmod
                tx = math.cos(ga + lt * 0.6) * rt
                ty = math.sin(ga + lt * 0.6) * rt * 0.68
                tz = math.sin((u ** 0.5) * 3.14159) * 0.6 - 0.3
                vx = (vx + (tx - px) * 9.5 * dt) * 0.84
                vy = (vy + (ty - py) * 9.5 * dt) * 0.84
                vz = (vz + (tz - pz) * 9.5 * dt) * 0.84
                cr, cg, cb = 1.0, 0.82 - 0.35 * u, 0.38 + 0.40 * u
                alpha = 0.78 + 0.18 * kick
                psize = 1.45 if sd < 0.88 else 4.8
            else:
                order = min(1.0, max(0.0, (t - 20.2) / 2.2))
                order = order * order * (3.0 - 2.0 * order)
                str_id = i % 36
                side = -1.0 if str_id < 18 else 1.0
                idx_h = float(str_id % 18)
                dz = ((u * 17.0) % 1.0) * 6.0 - 3.5
                persp = 1.0 / (1.0 + max(0.0, dz + 3.0) * 0.22)
                sx = side * (0.18 + idx_h * 0.16) * (0.45 + 0.75 * persp)
                sy = ((idx_h / 17.0) - 0.5) * 1.35 * persp + math.sin(dz * 3.5 - t * 15.0 + idx_h) * (0.03 + 0.07 * rms)
                curl_x = math.sin(py * 1.8 + t)
                curl_y = math.cos(px * 1.6 - t)
                vx = (vx + curl_x * 1.6 * (1.0 - order) * dt + (sx - px) * 11.0 * order * dt) * (0.92 - 0.07 * order)
                vy = (vy + curl_y * 1.6 * (1.0 - order) * dt + (sy - py) * 11.0 * order * dt) * (0.92 - 0.07 * order)
                vz = (vz + (dz - pz) * 8.0 * order * dt) * 0.90
                is_g = 1.0 if (str_id % 3 == 0) else 0.0
                cr = 0.18 * (1.0 - order) + (0.12 * (1.0 - is_g) + 1.0 * is_g) * order
                cg = 0.22 * (1.0 - order) + (0.95 * (1.0 - is_g) + 0.78 * is_g) * order
                cb = 0.28 * (1.0 - order) + (0.82 * (1.0 - is_g) + 0.30 * is_g) * order
                alpha = 0.28 * (1.0 - order) + 0.68 * order
                psize = 1.35 if sd < 0.90 else 4.2

        elif t < 40.5:
            # ACT IV (24.5 - 40.5s): Verse 1A - The Biased Scales & Lopsided Vortex ("doctors picked who got the pill")
            vt = t - 24.5
            # Asymmetric lopsided double-gyre where 78% of particles get sucked into a biased right-hand vortex
            bias_tilt = math.sin(vt * 0.85) * 0.35 + 0.28
            is_favored = 1.0 if (i % 10 < 7) else -1.0
            cx_v = 0.85 * is_favored
            cy_v = 0.15 + bias_tilt * is_favored * 0.55
            ang = u * 240.0 + t * (2.6 if is_favored > 0 else 1.1) * is_favored
            rad = (0.12 + 1.15 * (sd ** 0.65)) * (0.75 if is_favored > 0 else 1.25)
            tx = cx_v + math.cos(ang) * rad
            ty = cy_v + math.sin(ang) * rad * 0.62
            tz = math.sin(ang * 0.5 + vt) * 0.85 - 0.6
            vx = (vx + (tx - px) * 6.5 * dt) * 0.88
            vy = (vy + (ty - py) * 6.5 * dt) * 0.88
            vz = (vz + (tz - pz) * 6.0 * dt) * 0.88
            if is_favored > 0.0:
                cr, cg, cb = 1.0, 0.62 + 0.20 * kick, 0.22
                alpha = 0.62
            else:
                cr, cg, cb = 0.22, 0.42, 0.58
                alpha = 0.36
            psize = 1.35 if sd < 0.90 else 4.2

        elif t < 56.42:
            # ACT V (40.5 - 56.42s): Verse 1B - The Octahedral Prism of Randomization ("sealed the envelopes, let the numbers choose")
            # Stream enters from left/depth into central Octahedral Prism (x=0,y=0.1) and splits into 2 perfectly balanced harmonic beams!
            arm = -1.0 if (i % 2 == 0) else 1.0
            stream_u = (u * 13.0 - (t - 40.5) * 0.55) % 1.0
            if stream_u < 0.35:
                # Incoming unrandomized stream converging onto the central prism (x=0, y=0.12)
                prog = stream_u / 0.35
                tx = 0.0 + math.sin(u * 90.0 + t * 2.0) * (1.0 - prog) * 1.4
                ty = 0.12 + math.cos(u * 90.0 + t * 2.0) * (1.0 - prog) * 0.8
                tz = -3.2 * (1.0 - prog)
                cr, cg, cb = 0.95, 0.88, 0.72
            else:
                # Refracted out of the Octahedral Prism into 2 equal symmetrical twin beams (Emerald & Liquid Gold)
                prog = (stream_u - 0.35) / 0.65
                tx = arm * (0.15 + prog * 2.45)
                ty = 0.12 + math.sin(prog * 7.0 - t * 3.5) * 0.24 + (sd - 0.5) * 0.22
                tz = (sd - 0.5) * 0.8 - 0.3
                if arm < 0.0:
                    cr, cg, cb = 0.12, 0.96, 0.78
                else:
                    cr, cg, cb = 1.0, 0.82, 0.28
            vx = (vx + (tx - px) * 9.0 * dt) * 0.85
            vy = (vy + (ty - py) * 9.0 * dt) * 0.85
            vz = (vz + (tz - pz) * 8.0 * dt) * 0.85
            alpha = 0.68 + 0.18 * kick
            psize = 1.4 if sd < 0.89 else 4.5

        elif t < 87.5:
            # ACT VI (56.42 - 87.5s): Chorus 1 - Twin Intertwined Rivers of Light Over Cymatic Ocean
            bt = t - 56.42
            if i < int(n * 0.68):
                strand = -1.0 if (i % 2 == 0) else 1.0
                sz = (((u / 0.68) * 9.0 - bt * 2.6) % 9.0) - 4.5
                hang = sz * 0.85 - t * 3.2 + (0.0 if strand < 0.0 else 3.14159265)
                hr = 0.78 + 0.22 * math.sin(sz * 0.5 + t * 2.0) + 0.20 * kick
                tr = (sd ** 0.6) * (0.20 + 0.10 * rms)
                tang = u * 419.0 + t * 4.0
                tx = math.cos(hang) * hr + math.cos(tang) * tr
                ty = math.sin(hang) * hr * 0.52 + math.sin(tang) * tr + 0.25
                tz = sz
                vx = (vx + (tx - px) * 13.0 * dt) * 0.83
                vy = (vy + (ty - py) * 13.0 * dt) * 0.83
                vz = (vz + (tz - pz) * 9.5 * dt) * 0.83
                if strand < 0.0:
                    cr, cg, cb = 0.10 + 0.25 * kick, 0.96, 0.80
                else:
                    cr, cg, cb = 1.0, 0.78 + 0.15 * kick, 0.28
                alpha = 0.72 + 0.20 * kick
                psize = 1.5 if sd < 0.88 else 5.0
            else:
                uo = (i - int(n * 0.68)) / float(n - int(n * 0.68))
                gx = ((i % 220) / 220.0 - 0.5) * 9.5
                gz = (((uo * 8.0 - bt * 2.1) % 8.0) - 4.5)
                dc = math.sqrt(gx * gx + (gz + 1.0) * (gz + 1.0))
                cy_w = -1.20 + math.sin(dc * 3.5 - t * 6.0) * (0.14 + 0.24 * kick)
                vx = (vx + (gx - px) * 10.0 * dt) * 0.85
                vy = (vy + (cy_w - py) * 10.0 * dt) * 0.85
                vz = (vz + (gz - pz) * 8.5 * dt) * 0.85
                wc = max(0.0, min(1.0, (cy_w + 1.30) / 0.45))
                cr, cg, cb = 0.08 + 0.75 * wc * kick, 0.42 + 0.52 * wc, 0.65 + 0.32 * wc
                alpha = 0.35 + 0.40 * wc
                psize = 1.3 if sd < 0.92 else 3.8

        elif t < 120.5:
            # ACT VII (87.5 - 120.5s): Verse 2 - Rising Ash Tempest (87.5-104.5) vs Geodesic Shield of Light (104.5-120.5)
            if t < 104.5:
                # Geodesic light-arcs spanning across a curved 3D horizon beneath rising ash columns
                if i < int(n * 0.55):
                    arc_id = i % 24
                    arc_u = (u * 19.0 + t * 0.45) % 1.0
                    span_x = (arc_u - 0.5) * 5.2
                    arc_h = math.sin(arc_u * 3.14159) * (0.45 + (arc_id % 6) * 0.16)
                    tx = span_x
                    ty = -0.65 + arc_h
                    tz = ((arc_id / 24.0) - 0.5) * 4.5 - 0.8
                    vx = (vx + (tx - px) * 8.5 * dt) * 0.86
                    vy = (vy + (ty - py) * 8.5 * dt) * 0.86
                    vz = (vz + (tz - pz) * 8.5 * dt) * 0.86
                    cr, cg, cb = 0.16, 0.92, 0.78
                    alpha = 0.65
                else:
                    # Rising ash smoke plumes
                    vx = (vx + math.sin(py * 2.2 + t * 1.4) * 1.8 * dt) * 0.93
                    vy = (vy + (0.65 + 0.5 * rms) * dt) * 0.93
                    if py > 1.8:
                        py = -1.2
                    cr, cg, cb = 0.85, 0.45, 0.22
                    alpha = 0.32
                psize = 1.35 if sd < 0.90 else 4.4
            else:
                # Fisher's tempest battering a central Crystalline Shield Ring (r = 0.95)
                ang = u * 360.0 + t * 2.2
                if i < int(n * 0.62):
                    # Resilient harmonic shield rings around center
                    ring_r = 0.65 + (i % 5) * 0.18 + 0.08 * kick
                    tx = math.cos(ang) * ring_r
                    ty = math.sin(ang) * ring_r * 0.75 + 0.12
                    tz = math.sin(ang * 3.0 - t * 4.0) * 0.25 - 0.3
                    vx = (vx + (tx - px) * 12.0 * dt) * 0.84
                    vy = (vy + (ty - py) * 12.0 * dt) * 0.84
                    vz = (vz + (tz - pz) * 10.0 * dt) * 0.84
                    cr, cg, cb = 0.15 + 0.75 * (i % 2), 0.92, 0.78 - 0.45 * (i % 2)
                    alpha = 0.75
                else:
                    # Deflected storm sparks radiating outward
                    rad_s = 1.15 + ((u * 7.0 + t * 1.6) % 1.0) * 2.2
                    tx = math.cos(ang) * rad_s
                    ty = math.sin(ang) * rad_s * 0.65 + 0.12
                    tz = (sd - 0.5) * 2.0 - 0.5
                    vx = (vx + (tx - px) * 7.0 * dt) * 0.88
                    vy = (vy + (ty - py) * 7.0 * dt) * 0.88
                    vz = (vz + (tz - pz) * 7.0 * dt) * 0.88
                    cr, cg, cb = 1.0, 0.65, 0.28
                    alpha = 0.42
                psize = 1.4 if sd < 0.89 else 4.5

        elif t < 150.0:
            # ACT VIII (120.5 - 150.0s): Verse 3 & Final Chorus Climax - Celestial Astrolabe Rings & Twin Galaxy Ascent
            ring_id = i % 6
            ang = u * 314.159 + t * (1.8 if ring_id % 2 == 0 else -1.5)
            rad = 0.48 + ring_id * 0.34 + 0.18 * kick
            tilt_a = (ring_id - 2.5) * 0.32 + math.sin(t * 0.8 + ring_id) * 0.22
            rx = math.cos(ang) * rad
            ry = math.sin(ang) * rad * math.cos(tilt_a) + 0.12
            rz = math.sin(ang) * rad * math.sin(tilt_a) - 0.5
            vx = (vx + (rx - px) * 11.5 * dt) * 0.84
            vy = (vy + (ry - py) * 11.5 * dt) * 0.84
            vz = (vz + (rz - pz) * 10.0 * dt) * 0.84
            if ring_id % 2 == 0:
                cr, cg, cb = 0.12 + 0.25 * kick, 0.96, 0.82
            else:
                cr, cg, cb = 1.0, 0.82 + 0.12 * kick, 0.30
            alpha = 0.72 + 0.22 * kick
            psize = 1.45 if sd < 0.88 else 5.0

        elif t < 167.0:
            # ACT IX (150.0 - 167.0s): Bridge - The Nine Beacons of Causation (9-Pointed Star Constellation)
            beacon_id = i % 9
            b_ang = -1.570796 + beacon_id * (6.2831853 / 9.0)
            bx = math.cos(b_ang) * 1.45
            by = math.sin(b_ang) * 0.88 + 0.08
            lit_beacons = int(min(9.0, max(1.0, (t - 149.5) * 0.65)))
            is_lit = 1.0 if beacon_id < lit_beacons else 0.18
            loc_a = sd * 6.2831853 + t * 2.0
            loc_r = (0.03 + 0.15 * (u ** 0.7)) * (0.6 + 0.5 * is_lit)
            tx = bx + math.cos(loc_a) * loc_r
            ty = by + math.sin(loc_a) * loc_r
            tz = (sd - 0.5) * 0.4 - 0.4
            vx = (vx + (tx - px) * 9.0 * dt) * 0.85
            vy = (vy + (ty - py) * 9.0 * dt) * 0.85
            vz = (vz + (tz - pz) * 9.0 * dt) * 0.85
            cr = (0.25 + 0.75 * (beacon_id % 2)) * is_lit
            cg = (0.92 - 0.12 * (beacon_id % 2)) * is_lit
            cb = (0.82 - 0.45 * (beacon_id % 2)) * is_lit
            alpha = 0.15 + 0.70 * is_lit
            psize = 1.4 if sd < 0.88 else 4.8

        else:
            # ACT X (167.0 - 181.91s): Outro - 1991 Stilled Mirror Ocean & Ascending Lanterns into the Cosmos
            ot = t - 167.0
            if cid == 0:
                # The Lone Central Ember from Act II ascending peacefully into the stars
                tx = math.sin(t * 0.6) * 0.04
                ty = -0.10 + min(0.85, ot * 0.055)
                tz = 0.0
                rad = 0.04 + 0.12 * (sd ** 0.6)
                ang = sd * 6.28318 + t * 1.2
                vx = (vx + (tx + math.cos(ang) * rad - px) * 7.0 * dt) * 0.88
                vy = (vy + (ty + math.sin(ang) * rad - py) * 7.0 * dt) * 0.88
                vz = (vz + (tz - pz) * 7.0 * dt) * 0.88
                cr, cg, cb = 1.0, 0.88, 0.48
                alpha = 0.88
                psize = 1.7 if sd < 0.85 else 5.5
            else:
                # Calm mirror horizon & gently rising starlight lanterns
                tx = ((u - 0.5) * 7.5) + math.sin(t * 0.4 + cid) * 0.15
                ty = -0.55 + ((sd + ot * 0.035) % 1.0) * 1.95
                tz = ((cid / 100.0) - 0.5) * 4.0 - 0.8
                vx = (vx + (tx - px) * 4.0 * dt) * 0.92
                vy = (vy + (ty - py) * 4.0 * dt) * 0.92
                vz = (vz + (tz - pz) * 4.0 * dt) * 0.92
                cr, cg, cb = 1.0, 0.78, 0.38
                alpha = 0.42
                psize = 1.35 if sd < 0.88 else 4.5

        px += vx * dt
        py += vy * dt
        pz += vz * dt
        pos[i, 0] = px
        pos[i, 1] = py
        pos[i, 2] = pz
        vel[i, 0] = vx
        vel[i, 1] = vy
        vel[i, 2] = vz

        cam_z = 3.2
        depth = max(0.25, cam_z - pz)
        fov = 1.45
        ndc_x = (px * fov / depth) / (16.0 / 9.0)
        ndc_y = py * fov / depth
        dof = abs(pz) * 0.42
        fsize = min(13.0, max(1.15, psize * (1.35 / depth) * (1.0 + dof * 0.5)))
        out_vbo[i, 0] = ndc_x
        out_vbo[i, 1] = ndc_y
        out_vbo[i, 2] = fsize
        out_vbo[i, 3] = cr
        out_vbo[i, 4] = cg
        out_vbo[i, 5] = cb
        out_vbo[i, 6] = alpha / (1.0 + dof * 0.65)


# ==============================================================================
# GLSL SHADERS: 10-ACT 3D METAPHORICAL BACKGROUND + PARTICLE SPLAT + 3-THEME LYRIC COMPOSITOR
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

SCENE_10ACTS_FRAG = """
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

vec3 hash31(float p) {
    vec3 p3 = fract(vec3(p) * vec3(0.1031, 0.1030, 0.0973));
    p3 += dot(p3, p3.yzx + 33.33);
    return fract((p3.xxy + p3.yzz) * p3.zyx);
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

vec2 voronoi(vec2 x) {
    vec2 n = floor(x);
    vec2 f = fract(x);
    float md = 8.0, md2 = 8.0;
    for (int j = -1; j <= 1; j++) {
        for (int i = -1; i <= 1; i++) {
            vec2 g = vec2(float(i), float(j));
            vec3 o = hash31(dot(n + g, vec2(127.1, 311.7)));
            vec2 r = g - f + o.xy;
            float d = dot(r, r);
            if (d < md) { md2 = md; md = d; }
            else if (d < md2) { md2 = d; }
        }
    }
    return vec2(sqrt(md), sqrt(md2) - sqrt(md));
}

// Act I (0-8s): Golden Clouds, Obsidian Canyon Monoliths, Mirror Lake & 3D Origami Bird
vec3 renderAct1(vec2 p, float t) {
    float horizon = -0.15;
    bool water = p.y < horizon;
    vec2 q = p;
    if (water) {
        float d = horizon - p.y;
        q = vec2(p.x + sin(d * 60.0 - t * 4.5) * 0.015 * d, horizon + d);
    }
    float y = clamp(q.y - horizon, 0.0, 1.2);
    vec3 sky = mix(vec3(0.95, 0.55, 0.22), vec3(0.14, 0.16, 0.36), smoothstep(0.0, 0.95, y));
    float c = fbm2(vec2(q.x * 1.4 - t * 0.08, y * 2.2));
    sky = mix(sky, vec3(1.0, 0.78, 0.42), smoothstep(0.42, 0.75, c) * 0.75);

    // Crepuscular golden sunbeams radiating from horizon center
    vec2 sp = q - vec2(0.0, 0.08);
    float rays = 0.5 + 0.5 * sin(atan(sp.y, sp.x) * 14.0 + t * 0.6);
    sky += vec3(1.0, 0.88, 0.52) * exp(-length(sp) * 1.8) * (0.45 + 0.35 * rays);

    // Folded 3D Golden Origami Light-Bird soaring in upper-center
    vec2 bp = q - vec2(sin(t * 0.8) * 0.15, 0.26 + cos(t * 1.2) * 0.05);
    float wing = abs(bp.y - abs(bp.x) * 0.35 * sin(t * 4.8));
    float bird = exp(-wing * 85.0) * smoothstep(0.24, 0.0, abs(bp.x));
    sky += vec3(1.0, 0.94, 0.68) * bird * 1.6;
    sky += vec3(1.0, 0.78, 0.35) * (0.004 / (0.001 + dot(bp, bp) * 6.0));
    if (water) sky *= vec3(0.80, 0.85, 0.94);
    return sky;
}

// Act II (8-16.2s): Submerged Cathedral of 100 Dying Pendulums & Lone Surviving Ember
vec3 renderAct2(vec2 p, float t) {
    float prog = clamp((t - 8.0) / 7.8, 0.0, 1.0);
    vec3 col = mix(vec3(0.006, 0.010, 0.022), vec3(0.02, 0.038, 0.068), clamp(p.y + 0.5, 0.0, 1.0));
    float c_swing = sin(t * 2.09) * 0.04 * (1.0 - prog * 0.5);
    vec2 c_bob = vec2(c_swing, 0.06);
    if (p.y > c_bob.y) {
        float wx = c_swing * (1.0 - (p.y - c_bob.y));
        col += vec3(1.0, 0.82, 0.40) * exp(-abs(p.x - wx) * 420.0) * 0.7;
    }
    float d0 = length(p - c_bob);
    float pulse = 1.0 + 0.65 * u_kick + 0.2 * sin(t * 11.0);
    col += vec3(1.0, 0.74, 0.28) * (0.006 * pulse / (0.0004 + d0 * d0));
    if (p.y < -0.18) {
        float wd = length(vec2(p.x - c_swing, (p.y + 0.28) * 3.2));
        col += vec3(1.0, 0.68, 0.25) * max(0.0, sin(wd * 36.0 - t * 8.5)) * exp(-wd * 2.4) * 0.32;
    }
    return col;
}

// Act III (16.2-24.5s): Kintsugi Molten Gold Supernova -> Coherent Laser Harp Cathedral
vec3 renderAct3(vec2 p, float t) {
    if (t < 18.2) {
        float lt = clamp((t - 16.2) / 1.7, 0.0, 1.0);
        float rad = 1.0 - pow(1.0 - lt, 3.0);
        float r = length(p);
        vec2 v = voronoi(p * 3.6);
        float crack = smoothstep(0.06 + u_kick * 0.02, 0.0, v.y) * smoothstep(rad * 2.1 + 0.15, rad * 0.4, r);
        vec3 col = vec3(0.025, 0.02, 0.035) + vec3(1.0, 0.82, 0.28) * crack * 2.2;
        col += vec3(1.0, 0.92, 0.62) * (0.032 * (1.0 + 0.5 * u_kick) / (0.003 + r * r * 5.0));
        return col;
    } else {
        float order = smoothstep(19.5, 22.2, t);
        float n = fbm2(p * 2.2 + vec2(t * 0.3, -t * 0.2));
        vec3 col = mix(vec3(0.01, 0.015, 0.03), vec3(0.22, 0.10, 0.16), n * (1.0 - order * 0.65));
        float fov = 1.0 / max(0.07, abs(p.y - 0.05) + 0.05);
        float sx = p.x * fov + (n - 0.5) * 2.2 * (1.0 - order);
        float d_str = abs(fract(sx * 1.2) - 0.5);
        vec3 sCol = mix(vec3(0.10, 0.95, 0.76), vec3(1.0, 0.82, 0.32), 0.5 + 0.5 * sin(sx));
        col += sCol * ((0.015 * (0.25 + 0.75 * order)) / (0.0025 + d_str * d_str * 15.0)) * exp(-fov * 0.14);
        col += vec3(0.25, 0.98, 0.84) * (0.006 * order / (0.0008 + pow(p.y - 0.05, 2.0) * 22.0));
        return col;
    }
}

// Act IV (24.5-40.5s): Verse 1A - The Biased Scales & Tilted Obsidian Monoliths
vec3 renderAct4_BiasedScales(vec2 p, float t) {
    float vt = t - 24.5;
    float tilt = sin(vt * 0.85) * 0.26 + 0.18;
    mat2 rmat = mat2(cos(tilt), -sin(tilt), sin(tilt), cos(tilt));
    vec2 q = rmat * (p - vec2(0.0, 0.12));

    vec3 col = mix(vec3(0.012, 0.018, 0.032), vec3(0.06, 0.04, 0.08), clamp(p.y + 0.5, 0.0, 1.0));
    // Monumental 3D balance beam & twin suspended pans in chiaroscuro
    float beam = abs(q.y) - 0.012;
    if (abs(q.x) < 0.88 && beam < 0.0) {
        col += vec3(0.85, 0.65, 0.28) * 0.9;
    }
    col += vec3(1.0, 0.72, 0.28) * exp(-abs(q.y) * 95.0) * step(abs(q.x), 0.92) * 0.55;
    // Central fulcrum monolith
    if (p.y < 0.12 && abs(p.x) < 0.06 + (0.12 - p.y) * 0.12) {
        col = vec3(0.04, 0.045, 0.06) + vec3(0.9, 0.6, 0.2) * exp(-abs(abs(p.x) - 0.06) * 40.0) * 0.35;
    }
    // Glowing asymmetrical vortex cores at the two ends of the tilted beam
    vec2 left_pan = vec2(-0.82 * cos(tilt), 0.12 - 0.82 * sin(tilt));
    vec2 right_pan = vec2(0.82 * cos(tilt), 0.12 + 0.82 * sin(tilt));
    col += vec3(0.18, 0.48, 0.68) * (0.004 / (0.002 + dot(p - left_pan, p - left_pan) * 5.0));
    col += vec3(1.0, 0.58, 0.20) * (0.009 * (1.0 + 0.4 * u_kick) / (0.002 + dot(p - right_pan, p - right_pan) * 4.0));
    return col;
}

// Act V (40.5-56.42s): Verse 1B - The Octahedral Prism of Randomization & Unfolding Light Envelopes
vec3 renderAct5_RandomizationPrism(vec2 p, float t) {
    vec3 col = mix(vec3(0.008, 0.016, 0.028), vec3(0.02, 0.05, 0.08), clamp(p.y + 0.5, 0.0, 1.0));
    vec2 cp = p - vec2(0.0, 0.12);
    float rot = t * 0.85;
    vec2 rp = mat2(cos(rot), -sin(rot), sin(rot), cos(rot)) * cp;
    // Diamond / Octahedral Crystalline Prism in center
    float d_oct = (abs(rp.x) + abs(rp.y) * 1.25) - (0.26 + 0.03 * u_kick);
    float edge = exp(-abs(d_oct) * 85.0);
    float inner_facet = exp(-abs(rp.x) * 90.0) * step(d_oct, 0.0) + exp(-abs(rp.y) * 90.0) * step(d_oct, 0.0);
    col += vec3(0.85, 0.98, 0.95) * (edge * 1.4 + inner_facet * 0.7);
    if (d_oct < 0.0) {
        col += mix(vec3(0.10, 0.92, 0.76), vec3(1.0, 0.82, 0.30), 0.5 + 0.5 * sin(cp.x * 12.0 + t * 3.0)) * 0.35;
    }
    // Two perfectly symmetrical refracted light beams emerging left (Emerald) and right (Liquid Gold)
    if (cp.x < -0.15) {
        float b_y = abs(cp.y - (cp.x + 0.15) * 0.12 * sin(t * 2.0));
        col += vec3(0.10, 0.96, 0.78) * (0.006 * (1.0 + 0.4 * u_kick) / (0.001 + b_y * b_y * 18.0));
    }
    if (cp.x > 0.15) {
        float b_y = abs(cp.y + (cp.x - 0.15) * 0.12 * sin(t * 2.0));
        col += vec3(1.0, 0.82, 0.28) * (0.006 * (1.0 + 0.4 * u_kick) / (0.001 + b_y * b_y * 18.0));
    }
    return col;
}

// Act VI (56.42-87.5s): Chorus 1 - Monumental Arches, Twin Light Rivers & 3D Cymatic Ocean
vec3 renderAct6_ChorusTwinRivers(vec2 p, float t) {
    vec3 col = mix(vec3(0.01, 0.03, 0.07), vec3(0.02, 0.11, 0.20), clamp(p.y + 0.5, 0.0, 1.0));
    // Pointed cathedral arches receding in depth
    for (int a = 1; a <= 5; a++) {
        float fa = float(a);
        float z = mod(fa * 0.38 - t * 0.28, 1.9);
        if (z > 0.15) {
            float w = (0.95 - max(0.0, p.y) * 0.38) / z;
            float d_arch = abs(abs(p.x) - w);
            vec3 aCol = (a % 2 == 0) ? vec3(0.10, 0.96, 0.76) : vec3(1.0, 0.82, 0.28);
            col += aCol * exp(-d_arch * 55.0) * exp(-z * 0.9) * (0.45 + 0.35 * u_kick);
        }
    }
    // Twin Intertwined Rivers of Light
    for (int s = 0; s < 2; s++) {
        float sg = (s == 0) ? 1.0 : -1.0;
        vec3 rCol = (s == 0) ? vec3(0.10, 0.98, 0.72) : vec3(1.0, 0.84, 0.26);
        for (int f = 0; f < 3; f++) {
            float ff = float(f) * 0.4;
            float wy = 0.18 + sg * 0.20 * sin(p.x * 2.2 - t * 4.5 + ff);
            float d = abs(p.y - wy);
            col += rCol * ((0.005 * (1.0 + 0.6 * u_kick)) / (0.001 + d * d * 24.0));
        }
    }
    return col;
}

// Act VII (87.5-120.5s): Verse 2 - Rising Smoke Tempest vs Resilient Crystalline Shield
vec3 renderAct7_SmokeAndShield(vec2 p, float t) {
    float n = fbm2(p * 2.5 + vec2(0.0, -t * 0.45));
    vec3 col = mix(vec3(0.015, 0.018, 0.03), vec3(0.28, 0.12, 0.08), n * 0.75);
    if (t >= 104.5) {
        // Crystalline harmonic shield rings deflecting the storm
        vec2 cp = p - vec2(0.0, 0.12);
        float r = length(cp);
        float shield = exp(-abs(r - (0.48 + 0.03 * u_kick)) * 65.0) + exp(-abs(r - 0.68) * 80.0) * 0.6;
        col += vec3(0.15, 0.96, 0.82) * shield * (1.1 + 0.5 * u_snare);
    }
    return col;
}

// Act VIII (120.5-150.0s): Verse 3 & Chorus Climax - Celestial Astrolabe Observatory
vec3 renderAct8_CelestialAstrolabe(vec2 p, float t) {
    vec3 col = mix(vec3(0.01, 0.025, 0.06), vec3(0.04, 0.10, 0.22), clamp(p.y + 0.5, 0.0, 1.0));
    vec2 cp = p - vec2(0.0, 0.12);
    for (int k = 1; k <= 4; k++) {
        float fk = float(k);
        float a = t * (0.45 * (k % 2 == 0 ? 1.0 : -1.0)) + fk;
        vec2 rp = mat2(cos(a), -sin(a), sin(a), cos(a)) * cp;
        float ell = length(rp * vec2(1.0, 1.45 + 0.2 * sin(t + fk))) - fk * 0.22;
        vec3 rCol = (k % 2 == 0) ? vec3(0.12, 0.96, 0.78) : vec3(1.0, 0.84, 0.30);
        col += rCol * exp(-abs(ell) * 75.0) * (0.65 + 0.45 * u_kick);
    }
    return col;
}

// Act IX (150.0-167.0s): Bridge - Nine Beacons of Causation in Sacred Darkness
vec3 renderAct9_NineBeacons(vec2 p, float t) {
    vec2 cp = p - vec2(0.0, 0.06);
    float r = length(cp);
    vec3 col = vec3(0.006, 0.010, 0.022) + vec3(0.08, 0.35, 0.38) * exp(-r * 2.5) * (0.6 + 0.4 * u_rms);
    return col;
}

// Act X (167.0-182.0s): Outro - 1991 Stilled Mirror Ocean & Eternal Starlight Horizon
vec3 renderAct10_StilledWaters(vec2 p, float t) {
    float horizon = -0.12;
    bool water = p.y < horizon;
    vec2 q = p;
    if (water) {
        float d = horizon - p.y;
        q = vec2(p.x + sin(d * 40.0 - t * 1.5) * 0.004 * d, horizon + d);
    }
    float y = clamp(q.y - horizon, 0.0, 1.2);
    vec3 col = mix(vec3(0.12, 0.22, 0.38), vec3(0.01, 0.02, 0.06), smoothstep(0.0, 0.75, y));
    float d_hor = abs(p.y - horizon);
    col += vec3(1.0, 0.85, 0.45) * (0.0035 / (0.0008 + d_hor * d_hor * 24.0));
    if (water) col *= vec3(0.78, 0.86, 0.95);
    return col;
}

void main() {
    vec2 p = (v_uv - 0.5) * vec2(16.0 / 9.0 * 2.0, 2.0);
    float t = u_time;
    vec3 col = vec3(0.0);

    if (t < 8.0) col = renderAct1(p, t);
    else if (t < 16.2) col = renderAct2(p, t);
    else if (t < 24.5) col = renderAct3(p, t);
    else if (t < 40.5) col = renderAct4_BiasedScales(p, t);
    else if (t < 56.42) col = renderAct5_RandomizationPrism(p, t);
    else if (t < 87.5) col = renderAct6_ChorusTwinRivers(p, t);
    else if (t < 120.5) col = renderAct7_SmokeAndShield(p, t);
    else if (t < 150.0) col = renderAct8_CelestialAstrolabe(p, t);
    else if (t < 167.0) col = renderAct9_NineBeacons(p, t);
    else col = renderAct10_StilledWaters(p, t);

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
    float core = exp(-d * d * 4.5);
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
uniform int u_theme;          // 0 = Chromatic, 1 = Silver-Nitrate Monochrome, 2 = Crimson Eclipse & Starlight
uniform float u_time;
uniform float u_kick;
uniform float u_mid;
uniform float u_seg_alpha;    // Fade-in / fade-out envelope of the current lyric segment (0..1)
uniform float u_active_word;  // Currently sung word ID (in B-channel units: word_idx * 12 / 255.0)

vec3 aces(vec3 x) {
    return clamp((x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14), 0.0, 1.0);
}

vec3 applyThemeGrade(vec3 c, int theme) {
    if (theme == 0) {
        // Edition 1: Original Chromatic Gold & Emerald Master Grade
        return c;
    } else if (theme == 1) {
        // Edition 2: Silver-Nitrate 35mm Black & White Chiaroscuro (Woodkid / Salgado style)
        float luma = dot(c, vec3(0.28, 0.58, 0.14));
        // High-contrast S-curve with crushed obsidian blacks and liquid platinum highlights
        float silver = smoothstep(0.02, 0.92, pow(luma, 0.92));
        silver = silver * silver * (3.0 - 2.0 * silver) * 1.12;
        // Subtle cool platinum-selenium tint (98% monochrome with 2% silver-halide tone)
        return vec3(silver * 0.98, silver * 0.99, silver * 1.02);
    } else {
        // Edition 3: Director's Signature Theme - "Crimson Eclipse & Electric Starlight"
        // Maps warm amber/gold (high R, mid G) -> Arterial Ruby-Crimson & Molten Rose-Gold
        // Maps emerald/cyan (high G/B) -> Electric Violet-Cyan Starlight & Deep Midnight Obsidian
        float warm = max(0.0, c.r - c.b * 0.65);
        float cool = max(0.0, max(c.g, c.b) - c.r * 0.55);
        float base_luma = dot(c, vec3(0.299, 0.587, 0.114));
        vec3 midnight = vec3(0.03, 0.015, 0.06) * base_luma;
        vec3 crimson_rose = vec3(1.18, 0.16, 0.34) * warm + vec3(1.0, 0.55, 0.68) * pow(warm, 2.2);
        vec3 starlight_violet = vec3(0.38, 0.42, 1.15) * cool + vec3(0.65, 0.88, 1.0) * pow(cool, 2.0);
        return midnight + crimson_rose + starlight_violet;
    }
}

void main() {
    vec3 col = texture(u_scene_tex, v_uv).rgb;

    // Anamorphic horizontal optical bloom
    vec3 bloom = vec3(0.0);
    float offs[5] = float[](-0.010, -0.005, 0.0, 0.005, 0.010);
    float wgts[5] = float[](0.12, 0.22, 0.32, 0.22, 0.12);
    for (int i = 0; i < 5; i++) {
        vec3 s = texture(u_scene_tex, v_uv + vec2(offs[i], 0.0)).rgb;
        bloom += max(s - vec3(0.52), vec3(0.0)) * wgts[i];
    }
    col += bloom * (0.50 + 0.25 * u_kick);

    // Apply Edition Color Science (Chromatic vs Monochrome vs Crimson Eclipse)
    col = applyThemeGrade(col, u_theme);
    col = aces(col * 1.12);
    col = pow(col, vec3(1.0 / 2.2));

    // Dynamic Cinematography Aspect-Ratio Psychology:
    float bar_h = 0.095;
    float bar_w = 0.0;
    if (u_time < 8.0) {
        bar_h = 0.11;
    } else if (u_time < 16.2) {
        float p = clamp((u_time - 8.0) / 7.8, 0.0, 1.0);
        bar_h = mix(0.11, 0.19, p);
        bar_w = mix(0.0, 0.21, p * p);
    } else if (u_time < 18.0) {
        float p = clamp((u_time - 16.2) / 0.45, 0.0, 1.0);
        bar_h = mix(0.19, 0.04, p);
        bar_w = mix(0.21, 0.0, p);
    } else if (u_time >= 56.42 && u_time < 87.5) {
        bar_h = 0.035; // Open IMAX Chorus 1
    } else if (u_time >= 120.5 && u_time < 150.0) {
        bar_h = 0.035; // Open IMAX Chorus 2/3
    } else {
        bar_h = 0.095;
    }

    float mask_y = smoothstep(bar_h - 0.004, bar_h + 0.004, v_uv.y) *
                   smoothstep(bar_h - 0.004, bar_h + 0.004, 1.0 - v_uv.y);
    float mask_x = smoothstep(bar_w - 0.004, bar_w + 0.004, v_uv.x) *
                   smoothstep(bar_w - 0.004, bar_w + 0.004, 1.0 - v_uv.x);
    col *= mask_y * mask_x;

    // Subtle 1px Whisper Border & Vocal Harmonic Pulse along the active letterbox edge
    float edge_line = exp(-abs(v_uv.y - bar_h) * 900.0) + exp(-abs((1.0 - v_uv.y) - bar_h) * 900.0);
    float vocal_wave = exp(-abs(v_uv.x - 0.5) * 3.5) * (0.25 + 0.75 * u_mid);
    vec3 accent_col = (u_theme == 0) ? vec3(1.0, 0.84, 0.42) :
                      (u_theme == 1) ? vec3(0.88, 0.90, 0.94) :
                                       vec3(1.0, 0.28, 0.48);
    col += accent_col * edge_line * vocal_wave * 0.38 * mask_x;

    // ==========================================================================
    // MULTI-COMPONENT KINETIC LYRIC & 9-BEACON CONSTELLATION COMPOSITOR
    // ==========================================================================
    if (u_seg_alpha > 0.005) {
        // Gentle vertical drift & kick-reactive breathing on lyrics
        vec2 l_uv = v_uv;
        vec4 lyr = texture(u_lyric_tex, l_uv);
        float glyph_crisp = lyr.r;
        float glyph_blur  = lyr.g;
        float word_id     = lyr.b;
        float arch_lines  = lyr.a;

        // Optical Focus-Pull: when u_seg_alpha is rising (0 -> 1), morph from bokeh blur (G) to razor-sharp (R)
        float focus = smoothstep(0.0, 0.85, u_seg_alpha);
        float text_mask = mix(glyph_blur * 0.85, glyph_crisp, focus) * u_seg_alpha;

        // Word-by-word active vocal highlight:
        // Compare pixel's word_id (B channel) against u_active_word
        float is_active_word = 0.0;
        float is_past_word = 0.0;
        if (word_id > 0.01) {
            float d_w = abs(word_id - u_active_word);
            is_active_word = smoothstep(0.032, 0.008, d_w);
            is_past_word = smoothstep(u_active_word + 0.01, u_active_word - 0.02, word_id);
        }

        // Soft localized contrast veil behind typography & constellation so text is 100% legible over bright shaders
        float veil = clamp(glyph_blur * 0.65 * u_seg_alpha, 0.0, 0.58);
        col *= (1.0 - veil);

        // Theme-specific Typography & Active Word Highlight Colors
        vec3 base_text_col;
        vec3 active_glow_col;
        vec3 rule_col;
        if (u_theme == 0) {
            // Chromatic: Warm Ivory text + Liquid Sun-Gold & Bioluminescent Emerald active word glow
            base_text_col   = mix(vec3(0.78, 0.82, 0.88), vec3(1.0, 0.97, 0.90), is_past_word);
            active_glow_col = vec3(1.0, 0.85, 0.32);
            rule_col        = vec3(0.25, 0.95, 0.82);
        } else if (u_theme == 1) {
            // Silver-Nitrate Monochrome: Frosted Silver -> Blinding Platinum-White active word glow
            base_text_col   = mix(vec3(0.68, 0.70, 0.74), vec3(0.98, 0.99, 1.0), is_past_word);
            active_glow_col = vec3(1.0, 1.0, 1.0);
            rule_col        = vec3(0.82, 0.84, 0.88);
        } else {
            // Crimson Eclipse: Soft Rose-Pearl -> Arterial Ruby-Crimson & Electric Starlight active glow
            base_text_col   = mix(vec3(0.78, 0.72, 0.86), vec3(1.0, 0.92, 0.95), is_past_word);
            active_glow_col = vec3(1.0, 0.25, 0.48);
            rule_col        = vec3(0.55, 0.75, 1.0);
        }

        // Add architectural 1px hairlines & 9-Beacon Constellation diagram
        col += rule_col * arch_lines * u_seg_alpha * 0.85;

        // Add optical halation aura around the currently sung word
        col += active_glow_col * glyph_blur * (0.28 + 0.95 * is_active_word * (1.0 + 0.35 * u_kick)) * u_seg_alpha;

        // Composite razor-sharp typography on top
        vec3 final_glyph_col = mix(base_text_col, vec3(1.0, 0.99, 0.95) + active_glow_col * 0.35, is_active_word);
        col = mix(col, final_glyph_col, clamp(text_mask * (0.82 + 0.18 * is_past_word + 0.25 * is_active_word), 0.0, 1.0));
    }

    // Subtle 35mm organic film grain & fade in/out
    float g = fract(sin(dot(v_uv * (u_time + float(u_theme) * 7.1), vec2(12.9898, 78.233))) * 43758.5453);
    float grain_amt = (u_theme == 1) ? 0.028 : 0.018;
    col += (g - 0.5) * grain_amt;
    col *= smoothstep(0.0, 1.0, u_time) * smoothstep(181.91, 179.5, u_time);

    fragColor = vec4(clamp(col, 0.0, 1.0), 1.0);
}
"""


def spawn_ffmpeg_encoder(out_path: str) -> subprocess.Popen:
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-",
        "-i", AUDIO_PATH,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "superfast", "-crf", "17", "-threads", "4",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k",
        "-shortest", out_path,
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)


def main():
    t0 = time.time()
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    total_frames = int(data["meta"]["total_frames"])
    f60 = data["frames_60fps"]
    segments = data["segments"]

    print(f"Pre-building 4-channel Kinetic Lyric & Constellation GPU plates for {len(segments)} segments...")
    seg_plates = []
    for seg in segments:
        rgba_plate, word_windows = build_segment_plate(seg)
        seg_plates.append({
            "start": float(seg["start"]),
            "end": float(seg["end"]),
            "rgba": rgba_plate,
            "word_windows": word_windows,
        })
    print(f"Built {len(seg_plates)} lyric plates in {time.time() - t0:.1f}s.")

    ctx = moderngl.create_standalone_context()
    ctx.enable(moderngl.PROGRAM_POINT_SIZE | moderngl.BLEND)

    hdr_tex = ctx.texture((WIDTH, HEIGHT), 4, dtype="f2")
    hdr_fbo = ctx.framebuffer(color_attachments=[hdr_tex])
    out_fbo = ctx.simple_framebuffer((WIDTH, HEIGHT), components=3)

    # Empty black lyric texture + reusable GPU texture for current lyric segment
    empty_rgba = np.zeros((HEIGHT, WIDTH, 4), dtype=np.uint8)
    lyric_tex = ctx.texture((WIDTH, HEIGHT), 4, empty_rgba.tobytes())

    if os.path.exists(COVER_PATH):
        bgr = cv2.imread(COVER_PATH)
        rgb_cov = cv2.cvtColor(cv2.resize(bgr, (512, 512)), cv2.COLOR_BGR2RGB)
        rgb_cov = cv2.GaussianBlur(rgb_cov, (31, 31), 9.0)
    else:
        rgb_cov = np.full((512, 512, 3), (40, 25, 18), dtype=np.uint8)
    cov_tex = ctx.texture((512, 512), 3, rgb_cov.tobytes())

    quad_vbo = ctx.buffer(np.array([-1.0, -1.0, 1.0, -1.0, -1.0, 1.0, 1.0, 1.0], dtype="f4").tobytes())
    scene_prog = ctx.program(vertex_shader=QUAD_VERT, fragment_shader=SCENE_10ACTS_FRAG)
    scene_vao = ctx.simple_vertex_array(scene_prog, quad_vbo, "in_pos")

    part_prog = ctx.program(vertex_shader=PARTICLE_VERT, fragment_shader=PARTICLE_FRAG)
    part_vbo_np = np.zeros((N_PARTICLES, 7), dtype=np.float32)
    part_vbo = ctx.buffer(reserve=part_vbo_np.nbytes, dynamic=True)
    part_vao = ctx.vertex_array(part_prog, [(part_vbo, "2f 1f 4f", "in_pos", "in_size", "in_color")])

    post_prog = ctx.program(vertex_shader=QUAD_VERT, fragment_shader=POST_LYRIC_FRAG)
    post_vao = ctx.simple_vertex_array(post_prog, quad_vbo, "in_pos")

    pos, vel, cluster, seed = init_particles(N_PARTICLES)
    # Warmup Numba JIT
    update_particles_10acts(pos, vel, cluster, seed, part_vbo_np, 0.0, 1.0 / 60.0, 0.0, 0.0, 0.2, 0.2, 0.2, 0.2)

    proc_chromatic = spawn_ffmpeg_encoder(OUT_MP4_CHROMATIC)
    proc_monochrome = spawn_ffmpeg_encoder(OUT_MP4_MONOCHROME)
    proc_crimson = spawn_ffmpeg_encoder(OUT_MP4_CRIMSON)
    procs = [proc_chromatic, proc_monochrome, proc_crimson]

    current_seg_idx = -1
    dt = 1.0 / FPS

    for idx in range(total_frames):
        t = idx / FPS
        kick = float(f60["kick_env"][idx])
        snare = float(f60["snare_env"][idx])
        rms = float(f60["rms"][idx])
        low_e = float(f60["low"][idx])
        mid_e = float(f60["mid"][idx])
        high_e = float(f60["high"][idx])

        # Find active lyric segment (with 0.22s anticipation & 0.30s hold)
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
            # Determine which word (1..N) is currently being sung
            w_idx_found = 1
            for w_i, (ws, we) in enumerate(sp["word_windows"]):
                if t >= ws - 0.04:
                    w_idx_found = w_i + 1
            active_word_val = min(250, w_idx_found * 12) / 255.0

        # 1. Update 110,000 Sub-Pixel Fluid Particles & Render 10-Act HDR Scene ONCE
        update_particles_10acts(pos, vel, cluster, seed, part_vbo_np, t, dt, kick, snare, rms, low_e, mid_e, high_e)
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

        # 2. Render & Pipe the 3 Visual Editions (0=Chromatic, 1=Monochrome Noir, 2=Crimson Eclipse)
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
            # Note: lyric_tex was uploaded flipped so out_fbo is already top-down when flipped
            img = np.frombuffer(raw, dtype=np.uint8).reshape((HEIGHT, WIDTH, 3))[::-1]
            procs[theme_id].stdin.write(img.tobytes())

        if idx % 600 == 0 or idx == total_frames - 1:
            elapsed = time.time() - t0
            fps_eff = (idx + 1) / max(0.001, elapsed)
            print(f"  [V5 3-Edition Full Render] Frame {idx+1}/{total_frames} ({t:.1f}s / 181.9s) | {fps_eff:.1f} fps (x3 streams) | {elapsed:.1f}s")

    for p in procs:
        p.stdin.close()
    for p in procs:
        p.wait()

    print(f"Completed all 3 full-length 1080p60 Lyric Videos in {time.time() - t0:.1f}s!")


if __name__ == "__main__":
    main()

