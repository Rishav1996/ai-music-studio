"""
Engine 02 (V4 Metaphor Suite): Refik Anadol / Max Cooper 150,000 Sub-Pixel Fluid Bioluminescence.
Hardware-accelerated ModernGL additive point-sprite & optical bokeh renderer + Numba 3D curl-noise physics.
Zero literal drawings, zero cartoon characters, zero text/subtitles/HUD.

5 Non-Literal Visual Metaphor Acts (0.0s -> 30.0s @ 1080p60):
- Act I   (0.0s - 8.0s):  150,000 warm golden silk-light dust particles undulating like a murmuration ribbon in a sunlit sky.
- Act II  (8.0s - 16.2s): 100 distinct floating soul-lantern clusters in deep indigo abyssal water; 99 clusters extinguish into cold rising ash one by one on every beat while the aspect ratio narrows around the 1 central surviving ember cluster.
- Act III (16.2s - 17.9s): Kintsugi gold shockwave & slow-motion bioluminescent lotus bloom on "I SURVIVED".
- Act IV  (17.9s - 24.5s): Tangled charcoal smoke particles swept by a coherent emerald laser plane (21.0s), snapping into 36 taut vibrating 3D perspective cathedral harp strings.
- Act V   (24.5s - 30.0s): [BEAT DROP] Twin intertwined double-helix galaxy rivers (Emerald & Liquid Gold) soaring over a 3D cymatic ocean particle wave floor.
"""

import json
import math
import os
import subprocess
import time
import moderngl
import numpy as np
from numba import njit

WIDTH, HEIGHT = 1920, 1080
FPS = 60
TOTAL_FRAMES = 1800
N_PARTICLES = 140000

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06"
TELEMETRY_PATH = os.path.join(BASE_DIR, "shared", "director_telemetry_30s.json")
AUDIO_PATH = os.path.join(BASE_DIR, "shared", "audio_30s.wav")
OUT_DIR = os.path.join(BASE_DIR, "outputs_v4_metaphor")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_MP4 = os.path.join(OUT_DIR, "02_RefikAnadol_150k_Fluid_Bioluminescence_30s.mp4")


@njit(fastmath=True)
def init_particles(n):
    # pos (x, y, z), vel (vx, vy, vz), cluster_id (0..99), seed (0..1), size_type (0=1px crisp, 1=soft bokeh)
    pos = np.zeros((n, 3), dtype=np.float32)
    vel = np.zeros((n, 3), dtype=np.float32)
    cluster = np.zeros(n, dtype=np.int32)
    seed = np.zeros(n, dtype=np.float32)
    for i in range(n):
        u = (i + 0.5) / n
        seed[i] = (i * 0.61803398875) % 1.0
        c_id = i % 100
        cluster[i] = c_id
        # Initial golden silk ribbon layout
        s = (u - 0.5) * 8.0
        angle = u * 18.0
        r = 0.25 + 0.35 * (seed[i] ** 0.7)
        pos[i, 0] = s
        pos[i, 1] = math.sin(s * 0.8) * 0.45 + math.cos(angle) * r * 0.5
        pos[i, 2] = math.cos(s * 0.6) * 0.65 + math.sin(angle) * r
    return pos, vel, cluster, seed


@njit(fastmath=True)
def update_particles(
    pos, vel, cluster, seed, out_vbo,
    t, dt, kick, snare, rms, low_e, high_e
):
    n = pos.shape[0]

    # Determine act weights
    # Act 1: 0..8.0, Act 2: 8.0..16.2, Act 3: 16.2..17.9, Act 4: 17.9..24.5, Act 5: 24.5..30.0
    # Compute cluster centers for Act 2 (100 lanterns, cluster 0 is the surviving central ember)
    c_cx = np.zeros(100, dtype=np.float32)
    c_cy = np.zeros(100, dtype=np.float32)
    c_cz = np.zeros(100, dtype=np.float32)
    c_alive = np.zeros(100, dtype=np.float32)

    if 7.2 <= t <= 18.2:
        ext_prog = (t - 8.3) / 7.2
        if ext_prog < 0.0:
            ext_prog = 0.0
        elif ext_prog > 1.0:
            ext_prog = 1.0

        sink = (t - 8.0) * 0.14
        if sink < 0.0:
            sink = 0.0

        c_cx[0] = math.sin(t * 0.9) * 0.04
        c_cy[0] = math.cos(t * 1.1) * 0.04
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
            c_cy[c] = (h3 - 0.5) * 2.4 - sink + (1.0 - alive) * 0.55
            c_cz[c] = math.sin(ang) * rad - 1.2

    # Precompute laser sweep for Act 4 (17.9 -> 24.5)
    laser_prog = (t - 20.6) / 1.8
    if laser_prog < 0.0:
        laser_prog = 0.0
    elif laser_prog > 1.0:
        laser_prog = 1.0
    order = laser_prog * laser_prog * (3.0 - 2.0 * laser_prog)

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

        # Default color & size
        cr, cg, cb, alpha, psize = 1.0, 0.78, 0.35, 0.65, 1.5

        if t < 8.0:
            # ACT I: Icarus Weightlessness - Golden Silk Ribbon & Volumetric Sun Dust
            if i < int(n * 0.78):
                # Main flowing silk ribbon of 110k particles
                target_s = ((u / 0.78) - 0.5) * 7.2
                wave1 = math.sin(target_s * 0.95 - t * 2.1) * (0.48 + 0.22 * rms)
                wave2 = math.cos(target_s * 1.9 + t * 1.4) * 0.16
                ribbon_w = (sd - 0.5) * (0.55 + 0.25 * math.sin(target_s * 0.7 + t))
                twist = target_s * 0.65 - t * 1.2
                tx = target_s + math.sin(t * 0.5 + sd * 6.28) * 0.15
                ty = wave1 + wave2 + math.sin(twist) * ribbon_w * 0.6 + 0.18
                tz = math.cos(twist) * ribbon_w - 0.5

                vx = (vx + (tx - px) * 5.5 * dt) * 0.90
                vy = (vy + (ty - py) * 5.5 * dt) * 0.90
                vz = (vz + (tz - pz) * 5.5 * dt) * 0.90

                # Warm liquid gold to sunlit pearl
                edge = abs(sd - 0.5) * 2.0
                cr = 1.0
                cg = 0.74 + 0.22 * (1.0 - edge) + 0.1 * kick
                cb = 0.32 + 0.45 * (1.0 - edge)
                alpha = (0.55 + 0.35 * (1.0 - edge)) * min(1.0, t / 0.8)
                psize = 1.4 if sd < 0.92 else 4.2
            else:
                # Atmospheric golden cloud dust & optical bokeh motes
                vx = (vx + math.sin(py * 1.4 + t * 0.6) * 0.4 * dt) * 0.96
                vy = (vy + math.cos(px * 1.1 + t * 0.5) * 0.3 * dt) * 0.96
                vz = (vz + math.sin(px * 0.8 - t * 0.4) * 0.3 * dt) * 0.96
                cr, cg, cb = 1.0, 0.68, 0.30
                alpha = 0.28 * min(1.0, t / 0.8)
                psize = 1.3 if sd < 0.80 else 6.5

        elif t < 16.2:
            # ACT II: The Abyss & 100 Dying Lanterns
            alive = c_alive[cid]
            ang1 = sd * 6.2831853 + t * (1.5 if cid == 0 else 0.8)
            ang2 = (u * 317.3) % 6.2831853
            # Lantern radius shrinks as it dies, or expands into rising cold ash
            if cid == 0:
                heartbeat = 1.0 + 0.32 * kick + 0.15 * math.sin(t * 7.5)
                rad = (0.04 + 0.14 * (sd ** 0.6)) * heartbeat
                tx = c_cx[0] + math.cos(ang1) * math.sin(ang2) * rad
                ty = c_cy[0] + math.sin(ang1) * math.sin(ang2) * rad
                tz = c_cz[0] + math.cos(ang2) * rad
                vx = (vx + (tx - px) * 8.0 * dt) * 0.86
                vy = (vy + (ty - py) * 8.0 * dt) * 0.86
                vz = (vz + (tz - pz) * 8.0 * dt) * 0.86
                cr = 1.0
                cg = 0.58 + 0.32 * (1.0 - sd) + 0.15 * kick
                cb = 0.18 + 0.25 * (1.0 - sd)
                alpha = 0.92
                psize = 1.8 if sd < 0.85 else 5.5
            else:
                rad = (0.03 + 0.11 * (sd ** 0.7)) * (0.4 + 0.6 * alive) + (1.0 - alive) * 0.28
                tx = c_cx[cid] + math.cos(ang1) * math.sin(ang2) * rad
                ty = c_cy[cid] + math.sin(ang1) * math.sin(ang2) * rad + (1.0 - alive) * (sd * 0.6)
                tz = c_cz[cid] + math.cos(ang2) * rad
                pull = 4.5 if alive > 0.1 else 1.2
                vx = (vx + (tx - px) * pull * dt + math.sin(py * 2.5 + t) * 0.25 * (1.0 - alive) * dt) * 0.91
                vy = (vy + (ty - py) * pull * dt + 0.35 * (1.0 - alive) * dt) * 0.91
                vz = (vz + (tz - pz) * pull * dt) * 0.91

                # Alive = warm amber lantern; Dead = cold slate-blue abyssal ash
                cr = 0.12 * (1.0 - alive) + 1.0 * alive
                cg = 0.20 * (1.0 - alive) + 0.62 * alive
                cb = 0.34 * (1.0 - alive) + 0.18 * alive
                alpha = 0.14 * (1.0 - alive) + 0.78 * alive
                psize = (1.2 if sd < 0.88 else 4.2) * (0.6 + 0.4 * alive)

        elif t < 17.9:
            # ACT III: Kintsugi Supernova & Bioluminescent Lotus Bloom ("I SURVIVED")
            lt = (t - 16.2) / 1.7
            # Radial lotus phyllotaxis + Kintsugi gold shockwave veins
            golden_angle = i * 2.3999632
            petals = 8.0
            petal_mod = 1.0 + 0.38 * math.cos(golden_angle * petals) * math.sin(lt * 3.14159)
            r_target = (0.08 + 2.85 * (u ** 0.55) * (0.25 + 0.85 * (lt ** 0.65))) * petal_mod
            z_cup = math.sin((u ** 0.5) * 3.14159) * 0.65 - 0.35

            tx = math.cos(golden_angle + lt * 0.6) * r_target
            ty = math.sin(golden_angle + lt * 0.6) * r_target * 0.68
            tz = z_cup + math.sin(golden_angle * 4.0 - t * 3.0) * 0.18

            vx = (vx + (tx - px) * 9.5 * dt) * 0.84
            vy = (vy + (ty - py) * 9.5 * dt) * 0.84
            vz = (vz + (tz - pz) * 9.5 * dt) * 0.84

            # Molten Kintsugi gold core -> Rose-Magenta -> Bioluminescent Emerald outer tips
            if u < 0.35:
                cr, cg, cb = 1.0, 0.88, 0.45
            elif u < 0.72:
                m = (u - 0.35) / 0.37
                cr = 1.0 * (1.0 - m) + 0.95 * m
                cg = 0.78 * (1.0 - m) + 0.32 * m
                cb = 0.35 * (1.0 - m) + 0.62 * m
            else:
                m = (u - 0.72) / 0.28
                cr = 0.95 * (1.0 - m) + 0.15 * m
                cg = 0.32 * (1.0 - m) + 0.96 * m
                cb = 0.62 * (1.0 - m) + 0.78 * m
            alpha = 0.82 + 0.18 * kick
            psize = 1.5 if sd < 0.88 else 5.0

        elif t < 24.5:
            # ACT IV: Tangled Charcoal Smoke -> Coherent Cathedral of 36 Light Harp Strings
            # Chaotic curl target
            curl_x = math.sin(py * 1.8 + t * 1.1) + math.cos(pz * 1.5 - t * 0.8)
            curl_y = math.cos(px * 1.6 - t * 0.9) + math.sin(pz * 1.9 + t * 1.2)
            curl_z = math.sin(px * 1.4 + py * 1.4 + t * 0.7)

            # Ordered 36 3D perspective harp strings converging toward horizon vanishing point
            str_id = i % 36
            side = -1.0 if str_id < 18 else 1.0
            idx_half = float(str_id % 18)
            # Spread strings in symmetric cathedral colonnade/harp fan
            depth_z = ((u * 17.0) % 1.0) * 6.0 - 3.5  # -3.5 to +2.5
            persp = 1.0 / (1.0 + max(0.0, depth_z + 3.0) * 0.22)
            str_x = side * (0.18 + idx_half * 0.16) * (0.45 + 0.75 * persp)
            str_y = ((idx_half / 17.0) - 0.5) * 1.35 * persp
            # String vibration harmonics
            vib = math.sin(depth_z * 3.5 - t * 16.0 + idx_half) * (0.025 + 0.085 * rms + 0.06 * kick)
            str_y += vib

            # Blend chaotic curl vs taut cathedral harp strings
            if order < 0.99:
                vx += curl_x * 1.8 * (1.0 - order) * dt
                vy += curl_y * 1.8 * (1.0 - order) * dt
                vz += curl_z * 1.4 * (1.0 - order) * dt

            if order > 0.01:
                vx += (str_x - px) * (12.0 * order) * dt
                vy += (str_y - py) * (12.0 * order) * dt
                vz += (depth_z - pz) * (8.0 * order) * dt

            damp = 0.93 - 0.08 * order
            vx *= damp
            vy *= damp
            vz *= damp

            # Highlight laser plane sweep
            laser_x = (laser_prog - 0.5) * 5.2
            laser_glow = math.exp(-((px - laser_x) ** 2) * 14.0) * (1.0 if 20.5 < t < 22.6 else 0.0)

            # Color: charcoal/ember smoke -> coherent emerald-cyan & warm gold strings
            is_gold_str = 1.0 if (str_id % 3 == 0) else 0.0
            target_r = 0.12 * (1.0 - is_gold_str) + 1.0 * is_gold_str
            target_g = 0.95 * (1.0 - is_gold_str) + 0.78 * is_gold_str
            target_b = 0.82 * (1.0 - is_gold_str) + 0.30 * is_gold_str

            cr = 0.22 * (1.0 - order) + target_r * order + laser_glow * 0.5
            cg = 0.24 * (1.0 - order) + target_g * order + laser_glow * 0.9
            cb = 0.30 * (1.0 - order) + target_b * order + laser_glow * 0.8
            alpha = 0.30 * (1.0 - order) + (0.72 + 0.22 * kick) * order + laser_glow * 0.4
            psize = 1.4 if sd < 0.90 else 4.5

        else:
            # ACT V: [BEAT DROP] Twin Intertwined Rivers of Light (Emerald & Gold) + Cymatic Ocean Floor
            bt = t - 24.5
            if i < int(n * 0.68):
                # Twin Double-Helix Rivers of Light (68% of particles)
                strand = -1.0 if (i % 2 == 0) else 1.0
                s_z = (((u / 0.68) * 9.0 - bt * 2.8) % 9.0) - 4.5
                helix_ang = s_z * 0.85 - t * 3.4 + (0.0 if strand < 0.0 else 3.14159265)
                helix_r = 0.78 + 0.22 * math.sin(s_z * 0.5 + t * 2.0) + 0.20 * kick
                tube_r = (sd ** 0.6) * (0.20 + 0.10 * rms)
                tube_ang = u * 419.0 + t * 4.0

                tx = math.cos(helix_ang) * helix_r + math.cos(tube_ang) * tube_r
                ty = math.sin(helix_ang) * helix_r * 0.55 + math.sin(tube_ang) * tube_r + 0.22
                tz = s_z

                vx = (vx + (tx - px) * 14.0 * dt) * 0.82
                vy = (vy + (ty - py) * 14.0 * dt) * 0.82
                vz = (vz + (tz - pz) * 10.0 * dt) * 0.82

                if strand < 0.0:
                    # Bioluminescent Emerald-Cyan River
                    cr = 0.10 + 0.35 * (1.0 - sd) + 0.25 * kick
                    cg = 0.95
                    cb = 0.78 + 0.22 * (1.0 - sd)
                else:
                    # Liquid Sun-Gold River
                    cr = 1.0
                    cg = 0.76 + 0.20 * (1.0 - sd) + 0.15 * kick
                    cb = 0.25 + 0.35 * (1.0 - sd)
                alpha = 0.78 + 0.20 * kick
                psize = 1.55 if sd < 0.88 else 5.2
            else:
                # 3D Cymatic Ocean Wave Floor (32% of particles)
                u_ocean = (i - int(n * 0.68)) / float(n - int(n * 0.68))
                grid_x = ((i % 240) / 240.0 - 0.5) * 9.5
                grid_z = (((u_ocean * 8.0 - bt * 2.2) % 8.0) - 4.5)
                dist_c = math.sqrt(grid_x * grid_x + (grid_z + 1.0) * (grid_z + 1.0))
                cymatic_y = (
                    -1.25
                    + math.sin(dist_c * 3.6 - t * 6.5) * (0.14 + 0.26 * kick)
                    + math.cos(grid_x * 2.2 + t * 3.0) * math.sin(grid_z * 2.2 - t * 4.0) * (0.08 + 0.15 * low_e)
                )
                vx = (vx + (grid_x - px) * 11.0 * dt) * 0.84
                vy = (vy + (cymatic_y - py) * 11.0 * dt) * 0.84
                vz = (vz + (grid_z - pz) * 9.0 * dt) * 0.84

                wave_crest = max(0.0, min(1.0, (cymatic_y + 1.35) / 0.45))
                cr = 0.06 + 0.85 * (wave_crest ** 2) * kick
                cg = 0.38 + 0.58 * wave_crest
                cb = 0.62 + 0.35 * wave_crest
                alpha = 0.35 + 0.45 * wave_crest
                psize = 1.35 if sd < 0.92 else 4.0

        px += vx * dt
        py += vy * dt
        pz += vz * dt

        pos[i, 0] = px
        pos[i, 1] = py
        pos[i, 2] = pz
        vel[i, 0] = vx
        vel[i, 1] = vy
        vel[i, 2] = vz

        # Perspective 3D -> 2D NDC projection with optical depth-of-field bokeh
        cam_z = 3.2
        depth = cam_z - pz
        if depth < 0.25:
            depth = 0.25
        fov = 1.45
        ndc_x = (px * fov / depth) / (16.0 / 9.0)
        ndc_y = py * fov / depth

        # Depth of field circle of confusion (particles far from focal plane z=0 become softer/larger bokeh)
        dof = abs(pz) * 0.45
        final_size = psize * (1.4 / depth) * (1.0 + dof * 0.55)
        if final_size < 1.15:
            final_size = 1.15
        elif final_size > 14.0:
            final_size = 14.0

        dof_alpha = alpha / (1.0 + dof * 0.65)

        out_vbo[i, 0] = ndc_x
        out_vbo[i, 1] = ndc_y
        out_vbo[i, 2] = final_size
        out_vbo[i, 3] = cr
        out_vbo[i, 4] = cg
        out_vbo[i, 5] = cb
        out_vbo[i, 6] = dof_alpha


# Background + Post-Processing Shaders
BG_VERT = """
#version 330
in vec2 in_pos;
out vec2 v_uv;
void main() {
    v_uv = in_pos * 0.5 + 0.5;
    gl_Position = vec4(in_pos, 0.0, 1.0);
}
"""

BG_FRAG = """
#version 330
in vec2 v_uv;
out vec4 fragColor;
uniform float u_time;
uniform float u_kick;
uniform float u_rms;

void main() {
    vec2 p = (v_uv - 0.5) * vec2(16.0/9.0, 1.0);
    float r = length(p);
    vec3 col = vec3(0.01, 0.015, 0.03);

    if (u_time < 8.0) {
        // Warm golden dusk sky gradient
        col = mix(vec3(0.18, 0.09, 0.04), vec3(0.03, 0.02, 0.05), clamp(v_uv.y * 1.1, 0.0, 1.0));
        col += vec3(0.32, 0.18, 0.06) * exp(-length(p - vec2(0.0, 0.12)) * 2.2);
    } else if (u_time < 16.2) {
        // Deep abyssal indigo water with faint central ember warmth
        col = mix(vec3(0.005, 0.01, 0.025), vec3(0.015, 0.035, 0.065), v_uv.y);
        col += vec3(0.16, 0.07, 0.02) * exp(-r * 3.8) * (1.0 + 0.3 * u_kick);
    } else if (u_time < 17.9) {
        // Kintsugi Supernova glow
        float lt = (u_time - 16.2) / 1.7;
        col = vec3(0.02, 0.015, 0.03) + vec3(0.35, 0.22, 0.08) * exp(-r * 2.0) * sin(lt * 3.14159);
    } else if (u_time < 24.5) {
        // Dark obsidian cathedral with coherent emerald horizon glow
        float order = smoothstep(20.6, 22.4, u_time);
        col = vec3(0.008, 0.012, 0.02);
        col += vec3(0.02, 0.14, 0.12) * exp(-abs(p.y) * 5.0) * order;
    } else {
        // Beat drop deep cosmos with twin river ambient glow
        col = mix(vec3(0.006, 0.018, 0.032), vec3(0.015, 0.01, 0.03), v_uv.y);
        col += vec3(0.05, 0.16, 0.15) * exp(-r * 2.2) * (0.6 + 0.4 * u_kick);
    }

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
    // Crisp sub-pixel core for small particles, optical airy-disk bokeh ring for larger out-of-focus motes
    float core = exp(-d * d * 4.5);
    float bokeh_ring = smoothstep(0.65, 0.88, d) * (1.0 - smoothstep(0.88, 1.0, d)) * clamp((v_size - 3.0) / 5.0, 0.0, 0.65);
    float intensity = core + bokeh_ring;
    fragColor = vec4(v_color.rgb * intensity, v_color.a * intensity);
}
"""

POST_FRAG = """
#version 330
in vec2 v_uv;
out vec4 fragColor;
uniform sampler2D u_tex;
uniform float u_time;
uniform float u_kick;

vec3 aces(vec3 x) {
    return clamp((x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14), 0.0, 1.0);
}

void main() {
    vec3 col = texture(u_tex, v_uv).rgb;

    // Anamorphic horizontal optical bloom sample
    vec3 bloom = vec3(0.0);
    float offsets[5] = float[](-0.012, -0.006, 0.0, 0.006, 0.012);
    float weights[5] = float[](0.12, 0.22, 0.32, 0.22, 0.12);
    for (int i = 0; i < 5; i++) {
        vec3 s = texture(u_tex, v_uv + vec2(offsets[i], 0.0)).rgb;
        bloom += max(s - vec3(0.55), vec3(0.0)) * weights[i];
    }
    col += bloom * (0.55 + 0.25 * u_kick);

    // ACES filmic tone mapping
    col = aces(col * 1.15);
    col = pow(col, vec3(1.0 / 2.2));

    // Dynamic Aspect Ratio Psychology (matching Music Video Director language):
    // Act I: 2.39:1 widescreen (bar_h = 0.115)
    // Act II: Claustrophobic vertical + horizontal narrowing around the lone ember
    // Act III: Kintsugi explosion blasts bars open to full 16:9
    float bar_h = 0.0;
    float bar_w = 0.0;
    if (u_time < 8.0) {
        bar_h = 0.115;
    } else if (u_time < 16.2) {
        float p = clamp((u_time - 8.0) / 7.8, 0.0, 1.0);
        bar_h = mix(0.115, 0.22, p);
        bar_w = mix(0.0, 0.26, p * p);
    } else if (u_time < 17.9) {
        float p = clamp((u_time - 16.2) / 0.45, 0.0, 1.0);
        bar_h = mix(0.22, 0.0, p);
        bar_w = mix(0.26, 0.0, p);
    } else if (u_time < 24.5) {
        bar_h = mix(0.0, 0.095, clamp((u_time - 17.9) / 1.5, 0.0, 1.0));
    } else {
        bar_h = mix(0.095, 0.0, clamp((u_time - 24.5) / 0.4, 0.0, 1.0));
    }

    float mask_y = smoothstep(bar_h - 0.004, bar_h + 0.004, v_uv.y) *
                   smoothstep(bar_h - 0.004, bar_h + 0.004, 1.0 - v_uv.y);
    float mask_x = smoothstep(bar_w - 0.004, bar_w + 0.004, v_uv.x) *
                   smoothstep(bar_w - 0.004, bar_w + 0.004, 1.0 - v_uv.x);
    col *= mask_y * mask_x;

    // Subtle 35mm film grain
    float g = fract(sin(dot(v_uv * u_time, vec2(12.9898, 78.233))) * 43758.5453);
    col += (g - 0.5) * 0.018;

    // Fade in / out
    col *= smoothstep(0.0, 0.7, u_time) * smoothstep(30.0, 29.1, u_time);

    fragColor = vec4(clamp(col, 0.0, 1.0), 1.0);
}
"""


def main():
    t0 = time.time()
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    f60 = data["frames_60fps"]
    spec_24 = f60["spectrum_24"]

    print("Initializing ModernGL context & warming up Numba 140k-particle fluid solver...")
    ctx = moderngl.create_standalone_context()
    ctx.enable(moderngl.PROGRAM_POINT_SIZE | moderngl.BLEND)

    # Offscreen HDR float16 framebuffer for additive particle accumulation
    hdr_tex = ctx.texture((WIDTH, HEIGHT), 4, dtype="f2")
    hdr_fbo = ctx.framebuffer(color_attachments=[hdr_tex])

    out_fbo = ctx.simple_framebuffer((WIDTH, HEIGHT), components=3)

    quad_vbo = ctx.buffer(np.array([-1.0, -1.0, 1.0, -1.0, -1.0, 1.0, 1.0, 1.0], dtype="f4").tobytes())
    bg_prog = ctx.program(vertex_shader=BG_VERT, fragment_shader=BG_FRAG)
    bg_vao = ctx.simple_vertex_array(bg_prog, quad_vbo, "in_pos")

    post_prog = ctx.program(vertex_shader=BG_VERT, fragment_shader=POST_FRAG)
    post_vao = ctx.simple_vertex_array(post_prog, quad_vbo, "in_pos")

    part_prog = ctx.program(vertex_shader=PARTICLE_VERT, fragment_shader=PARTICLE_FRAG)
    part_vbo_np = np.zeros((N_PARTICLES, 7), dtype=np.float32)
    part_vbo = ctx.buffer(reserve=part_vbo_np.nbytes, dynamic=True)
    part_vao = ctx.vertex_array(
        part_prog,
        [(part_vbo, "2f 1f 4f", "in_pos", "in_size", "in_color")],
    )

    pos, vel, cluster, seed = init_particles(N_PARTICLES)
    # Warmup JIT compilation
    update_particles(pos, vel, cluster, seed, part_vbo_np, 0.0, 1.0 / 60.0, 0.0, 0.0, 0.2, 0.2, 0.2)

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-",
        "-i", AUDIO_PATH,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "fast", "-crf", "17",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k",
        "-shortest", OUT_MP4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)

    dt = 1.0 / FPS
    for idx in range(TOTAL_FRAMES):
        t = idx / FPS
        kick = float(f60["kick_env"][idx])
        snare = float(f60["snare_env"][idx])
        rms = float(f60["rms"][idx])
        low_e = float(spec_24[2][idx] + spec_24[4][idx]) * 0.5
        high_e = float(spec_24[18][idx] + spec_24[21][idx]) * 0.5

        update_particles(pos, vel, cluster, seed, part_vbo_np, t, dt, kick, snare, rms, low_e, high_e)
        part_vbo.write(part_vbo_np.tobytes())

        # Pass 1: Background + Additive 140k Sub-Pixel Particles into HDR FBO
        hdr_fbo.use()
        ctx.blend_func = (moderngl.ONE, moderngl.ZERO)
        for k, v in (("u_time", t), ("u_kick", kick), ("u_rms", rms)):
            if k in bg_prog:
                bg_prog[k].value = v
        bg_vao.render(moderngl.TRIANGLE_STRIP)

        ctx.blend_func = (moderngl.SRC_ALPHA, moderngl.ONE)
        part_vao.render(moderngl.POINTS)

        # Pass 2: Optical Bloom, ACES Tone Mapping & Aspect Ratio Framing into Output FBO
        out_fbo.use()
        ctx.blend_func = (moderngl.ONE, moderngl.ZERO)
        hdr_tex.use(0)
        for k, v in (("u_tex", 0), ("u_time", t), ("u_kick", kick)):
            if k in post_prog:
                post_prog[k].value = v
        post_vao.render(moderngl.TRIANGLE_STRIP)

        raw_bytes = out_fbo.read(components=3)
        img = np.frombuffer(raw_bytes, dtype=np.uint8).reshape((HEIGHT, WIDTH, 3))[::-1]
        proc.stdin.write(img.tobytes())

        if idx % 300 == 0 or idx == TOTAL_FRAMES - 1:
            print(f"  [02 RefikAnadol 140k Fluid] Frame {idx+1}/{TOTAL_FRAMES} ({t:.1f}s) - {time.time()-t0:.1f}s")

    proc.stdin.close()
    proc.wait()
    print(f"Done: {OUT_MP4} in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
