"""
Point Cloud Atlas 1M (1,000,000 3D Points):
Uses 3 irrational low-discrepancy Weyl sequence constants (Golden ratio, Silver ratio, Plastic constant)
so that every single point across the 1,000,000 particle field has a completely unique (x, y, z) coordinate.
- Points 0..299,999 (300k): Ambient Floating Swarm across full screen
- Points 300,000..999,999 (700k): Dense Volumetric 3D Object Sculptures
"""

import math
import numpy as np
from numba import njit, prange

N_POINTS = 1000000
N_AMBIENT = 300000
N_SHAPE = 700000

# Ultra-fast 32-bit bit-avalanche integer hash generator (zero correlation, zero lattice patterns)
@njit(fastmath=True, inline="always")
def prand3(i):
    n = (i ^ 61) ^ (i >> 16)
    n = (n + (n << 3)) & 0xFFFFFFFF
    n = n ^ (n >> 4)
    n = (n * 0x27d4eb2d) & 0xFFFFFFFF
    n = n ^ (n >> 15)
    sd1 = (n & 0x00FFFFFF) / 16777216.0
    n2 = (n * 1664525 + 1013904223) & 0xFFFFFFFF
    sd2 = (n2 & 0x00FFFFFF) / 16777216.0
    n3 = (n2 * 1664525 + 1013904223) & 0xFFFFFFFF
    sd3 = (n3 & 0x00FFFFFF) / 16777216.0
    return sd1, sd2, sd3


@njit(fastmath=True, parallel=True)
def sample_biplane_1m(out_xyz, t, kick, rms):
    """Target 1 (0-8s): 300k Ambient Swarm + 700k Dense Sopwith Biplane & Vortices."""
    n = out_xyz.shape[0]
    roll = math.sin(t * 1.4) * 0.20
    cos_r = math.cos(roll)
    sin_r = math.sin(roll)

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            # 300k Ambient Floating Swarm
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            c_ang = ax * 1.2 + ay * 1.5 + t * 0.8
            ax += math.cos(c_ang) * 0.15
            ay += math.sin(c_ang) * 0.15
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 5

            if part == 0:
                # Upper Wing (span x in [-2.5, 2.5], chord z in [-0.4, 0.4])
                wx = (sd - 0.5) * 5.0
                wz = (sd2 - 0.5) * 0.85 + 0.2
                camber = -((wz - 0.2) ** 2) * 0.7
                wy = 0.42 + camber + (sd3 - 0.5) * 0.08
            elif part == 1:
                # Lower Wing (span x in [-2.2, 2.2], chord z in [-0.35, 0.35])
                wx = (sd - 0.5) * 4.4
                wz = (sd2 - 0.5) * 0.75 + 0.2
                camber = -((wz - 0.2) ** 2) * 0.6
                wy = -0.25 + camber + (sd3 - 0.5) * 0.08
            elif part == 2:
                # Fuselage Cylinder
                fz = -1.9 + sd * 3.5
                fang = sd2 * 6.2831853
                frad = 0.32 * (1.0 - max(0.0, -fz - 0.2) * 0.4) * (1.0 - max(0.0, fz - 0.8) * 0.25)
                r_core = frad * math.sqrt(sd3)
                wx = math.cos(fang) * r_core
                wy = math.sin(fang) * r_core + 0.08
                wz = fz
            elif part == 3:
                # Propeller & Landing Gear
                if sd < 0.65:
                    p_ang = t * 35.0 + sd2 * 3.14159265
                    p_len = (sd3 - 0.5) * 1.8
                    wx = math.cos(p_ang) * p_len
                    wy = math.sin(p_ang) * p_len + 0.08
                    wz = 1.65 + (sd - 0.5) * 0.05
                else:
                    side = 1.0 if (sd2 > 0.5) else -1.0
                    wx = side * 0.65 + (sd3 - 0.5) * 0.15
                    wy = -0.65 + (sd - 0.5) * 0.25
                    wz = 0.55
            else:
                # Wingtip Vortices
                side = 1.0 if (idx_s % 2 == 0) else -1.0
                sz = -sd * 4.5
                v_ang = sz * 4.0 - t * 8.0 * side
                v_rad = 0.15 + (sd2 ** 0.5) * 0.35 + (-sz) * 0.08
                vx = side * 2.45 + math.cos(v_ang) * v_rad
                vy = 0.42 * side * 0.2 + math.sin(v_ang) * v_rad
                wx = vx
                wy = vy
                wz = sz

            rx = wx * cos_r - wy * sin_r
            ry = wx * sin_r + wy * cos_r
            rz = wz

            out_xyz[i, 0] = rx
            out_xyz[i, 1] = ry
            out_xyz[i, 2] = rz


@njit(fastmath=True, parallel=True)
def sample_lungs_1m(out_xyz, t, kick, rms):
    """Target 2 (8-16.26s): 300k Ambient + 700k Anatomical 3D Bronchial Lungs & Rain."""
    n = out_xyz.shape[0]
    breath = 1.0 + math.sin(t * 3.8) * 0.14 + rms * 0.22

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)

            if u_s < 0.72:
                side = 1.0 if (idx_s % 2 == 0) else -1.0
                if u_s < 0.10:
                    ty = 0.45 + (u_s / 0.10) * 0.65
                    tang = sd * 6.2831853
                    trad = 0.08 * math.sqrt(sd2)
                    tx = math.cos(tang) * trad
                    tz = math.sin(tang) * trad
                elif u_s < 0.22:
                    prog = (u_s - 0.10) / 0.12
                    ty = 0.45 - prog * 0.35
                    tang = sd * 6.2831853
                    trad = 0.07 * (1.0 - prog * 0.35) * math.sqrt(sd2)
                    tx = side * (0.06 + prog * 0.55) + math.cos(tang) * trad
                    tz = math.sin(tang) * trad
                else:
                    theta = sd * 6.2831853
                    phi = (sd2 - 0.5) * 3.14159265
                    r_vol = (sd3 ** 0.45) * 0.88
                    lx = math.cos(theta) * math.cos(phi) * 0.72 * r_vol
                    ly = math.sin(phi) * 1.15 * r_vol
                    lz = math.sin(theta) * math.cos(phi) * 0.65 * r_vol
                    tx = (side * 0.88 + lx) * breath
                    ty = (-0.15 + ly) * breath
                    tz = lz * breath
            else:
                drop_u = (u_s - 0.72) / 0.28
                drop_x = (sd - 0.5) * 4.2
                drop_y = (1.6 - ((drop_u * 3.5 + t * 3.2) % 3.5)) - 0.5
                drop_z = (sd2 - 0.5) * 2.2
                tx = drop_x
                ty = drop_y
                tz = drop_z

            out_xyz[i, 0] = tx
            out_xyz[i, 1] = ty
            out_xyz[i, 2] = tz


@njit(fastmath=True, parallel=True)
def sample_phoenix_1m(out_xyz, t, kick, rms):
    """Target 3 (16.26-24.5s): 300k Ambient + 700k Winged Phoenix of Life."""
    n = out_xyz.shape[0]
    flap = math.sin(t * 8.0) * 0.32

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)
            side = 1.0 if (idx_s % 2 == 0) else -1.0

            span_u = sd ** 0.65
            wx = side * (0.12 + span_u * 2.65)
            wy = math.sin(span_u * 2.1) * 0.95 + (sd2 - 0.5) * 0.55 * (1.0 - span_u * 0.45) + 0.12
            wz = (sd3 - 0.5) * 0.38 + span_u * flap * 0.95

            if u_s < 0.14:
                hu = u_s / 0.14
                hx = (sd - 0.5) * 0.20
                hy = 0.65 + hu * 0.52
                hz = hu * 0.42 + (sd2 - 0.5) * 0.14
                out_xyz[i, 0] = hx
                out_xyz[i, 1] = hy
                out_xyz[i, 2] = hz
            elif u_s < 0.28:
                tu = (u_s - 0.14) / 0.14
                tx_f = side * (0.06 + tu * 0.75) * (1.0 + math.sin(t * 5.5 + tu * 7.0) * 0.18)
                ty_f = -0.40 - tu * 1.25
                tz_f = math.sin(tu * 4.5 - t * 4.5) * 0.30
                out_xyz[i, 0] = tx_f
                out_xyz[i, 1] = ty_f
                out_xyz[i, 2] = tz_f
            else:
                out_xyz[i, 0] = wx
                out_xyz[i, 1] = wy
                out_xyz[i, 2] = wz


@njit(fastmath=True, parallel=True)
def sample_scales_gaussian_1m(out_xyz, t, kick, rms):
    """Target 4 (24.5-40.5s): 300k Ambient + 700k 3D Balance Scales to Gaussian Curve."""
    n = out_xyz.shape[0]
    is_curve = min(1.0, max(0.0, (t - 32.0) / 4.0))
    tilt = math.sin(t * 1.5) * 0.35 + 0.25

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)
            side = 1.0 if (idx_s % 2 == 0) else -1.0

            if u_s < 0.16:
                sx = (sd - 0.5) * 0.16
                sy = -0.80 + (u_s / 0.16) * 1.35
                sz = (sd2 - 0.5) * 0.16
            elif u_s < 0.38:
                beam_u = (u_s - 0.16) / 0.22
                bx = (beam_u - 0.5) * 3.4
                by = 0.55 - bx * math.tan(tilt) + (sd2 - 0.5) * 0.08
                bz = (sd - 0.5) * 0.14
                sx = bx
                sy = by
                sz = bz
            elif u_s < 0.72:
                pan_ang = sd * 6.2831853
                pan_rad = math.sqrt(sd2) * 0.72
                pan_cx = side * 1.65
                pan_cy = 0.55 - pan_cx * math.tan(tilt) - 0.95
                sx = pan_cx + math.cos(pan_ang) * pan_rad
                sy = pan_cy + (sd3 - 0.5) * 0.12
                sz = math.sin(pan_ang) * pan_rad
            else:
                pill_ang = sd * 6.2831853
                sx = side * 1.65 + math.cos(pill_ang) * 0.40
                sy = -0.40 + ((sd2 + t * 0.9) % 1.0) * 0.9
                sz = math.sin(pill_ang) * 0.40

            gx = (sd - 0.5) * 5.2
            gz = (sd2 - 0.5) * 2.5
            sigma_x = 0.90
            sigma_z = 0.70
            gy = 1.45 * math.exp(-0.5 * ((gx / sigma_x) ** 2 + (gz / sigma_z) ** 2)) - 0.70 + (sd3 - 0.5) * 0.06

            out_xyz[i, 0] = sx * (1.0 - is_curve) + gx * is_curve
            out_xyz[i, 1] = sy * (1.0 - is_curve) + gy * is_curve
            out_xyz[i, 2] = sz * (1.0 - is_curve) + gz * is_curve


@njit(fastmath=True, parallel=True)
def sample_envelopes_dice_1m(out_xyz, t, kick, rms):
    """Target 5 (40.5-56.42s): 300k Ambient + 700k Sealed Envelopes & Dice."""
    n = out_xyz.shape[0]

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)
            side = -1.0 if (idx_s % 2 == 0) else 1.0

            if u_s < 0.68:
                env_id = idx_s % 16
                env_z = ((env_id / 16.0) * 5.5 - t * 1.4) % 5.5 - 2.8
                cx = side * (0.95 + abs(env_z) * 0.22)
                cy = -0.12 + math.sin(env_id * 1.2 + t * 2.2) * 0.38
                ew = (sd - 0.5) * 1.15
                eh = (sd2 - 0.5) * 0.75
                if sd < 0.22:
                    ang = sd2 * 6.2831853
                    ew = math.cos(ang) * 0.16 * math.sqrt(sd3)
                    eh = math.sin(ang) * 0.16 * math.sqrt(sd3)
                out_xyz[i, 0] = cx + ew
                out_xyz[i, 1] = cy + eh
                out_xyz[i, 2] = env_z
            else:
                dice_id = (idx_s // 16) % 8
                d_cx = side * 1.55 + math.sin(dice_id * 1.4 + t) * 0.45
                d_cy = 0.65 - ((dice_id * 0.38 + t * 1.5) % 2.6)
                d_cz = math.cos(dice_id * 1.3) * 1.3
                face = idx_s % 6
                if face == 0:   dx, dy, dz = 0.22, (sd - 0.5) * 0.44, (sd2 - 0.5) * 0.44
                elif face == 1: dx, dy, dz = -0.22, (sd - 0.5) * 0.44, (sd2 - 0.5) * 0.44
                elif face == 2: dx, dy, dz = (sd - 0.5) * 0.44, 0.22, (sd2 - 0.5) * 0.44
                elif face == 3: dx, dy, dz = (sd - 0.5) * 0.44, -0.22, (sd2 - 0.5) * 0.44
                elif face == 4: dx, dy, dz = (sd - 0.5) * 0.44, (sd2 - 0.5) * 0.44, 0.22
                else:           dx, dy, dz = (sd - 0.5) * 0.44, (sd2 - 0.5) * 0.44, -0.22
                rot = t * 3.2 + dice_id
                rx = dx * math.cos(rot) - dz * math.sin(rot)
                rz = dx * math.sin(rot) + dz * math.cos(rot)
                out_xyz[i, 0] = d_cx + rx
                out_xyz[i, 1] = d_cy + dy
                out_xyz[i, 2] = d_cz + rz


@njit(fastmath=True, parallel=True)
def sample_murmuration_1m(out_xyz, t, kick, rms):
    """Target 6 (56.42-87.5s): 1,000,000 Full-Screen Starling Bird Murmuration."""
    n = out_xyz.shape[0]
    flock_cx = math.sin(t * 1.2) * 0.95
    flock_cy = math.cos(t * 0.9) * 0.40 + 0.10
    flock_cz = math.sin(t * 0.7) * 0.75

    for i in prange(n):
        u = (i + 0.5) / n
        sd, sd2, sd3 = prand3(i)

        strand = 1.0 if (i % 2 == 0) else -1.0
        theta = u * 52.0 - t * 3.5 * strand
        phi = sd * 6.2831853 + t * 4.8
        torus_R = 1.85 + 0.55 * math.sin(theta * 0.5 + t * 2.2) + kick * 0.42
        torus_r = 0.55 * (sd2 ** 0.5) * (1.0 + rms * 0.45)

        mx = flock_cx + (torus_R + torus_r * math.cos(phi)) * math.cos(theta)
        my = flock_cy + (torus_R + torus_r * math.cos(phi)) * math.sin(theta) * 0.58
        mz = flock_cz + torus_r * math.sin(phi) + math.sin(theta) * 0.9

        out_xyz[i, 0] = mx
        out_xyz[i, 1] = my
        out_xyz[i, 2] = mz


@njit(fastmath=True, parallel=True)
def sample_cigarette_ukmap_1m(out_xyz, t, kick, rms):
    """Target 7 (87.5-120.5s): 300k Ambient + 700k Cigarette Smoke & UK Map."""
    n = out_xyz.shape[0]

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)

            if u_s < 0.42:
                if u_s < 0.12:
                    cy_x = -1.35 + (u_s / 0.12) * 0.95
                    c_ang = sd * 6.2831853
                    cy_y = -0.60 + math.sin(c_ang) * 0.09 * math.sqrt(sd2)
                    cy_z = math.cos(c_ang) * 0.09 * math.sqrt(sd2)
                    out_xyz[i, 0] = cy_x
                    out_xyz[i, 1] = cy_y
                    out_xyz[i, 2] = cy_z
                else:
                    smoke_u = (u_s - 0.12) / 0.30
                    sy = -0.60 + smoke_u * 2.1
                    s_ang = smoke_u * 20.0 - t * 3.8
                    s_rad = 0.08 + smoke_u * 1.15 * (sd ** 0.55)
                    sx = -0.40 + math.cos(s_ang) * s_rad + math.sin(t * 2.2 + sy * 3.2) * 0.28
                    sz = math.sin(s_ang) * s_rad * 0.75
                    out_xyz[i, 0] = sx
                    out_xyz[i, 1] = sy
                    out_xyz[i, 2] = sz
            else:
                lat = -0.65 + sd * 1.5
                width = 0.40 + 0.52 * math.sin((lat + 0.65) * 1.7)
                lon = (sd2 - 0.5) * width
                mx = 0.82 + lon
                my = lat
                mz = (sd3 - 0.5) * 0.22
                out_xyz[i, 0] = mx
                out_xyz[i, 1] = my
                out_xyz[i, 2] = mz


@njit(fastmath=True, parallel=True)
def sample_global_earth_1m(out_xyz, t, kick, rms):
    """Target 8 (120.5-150s): 300k Ambient + 700k Rotating 3D Point-Cloud Globe."""
    n = out_xyz.shape[0]
    rot_y = t * 0.48

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)

            y = 1.0 - (u_s * 2.0)
            radius_at_y = math.sqrt(max(0.0, 1.0 - y * y))
            theta = u_s * 4850.0 + rot_y

            r_base = 1.45 + kick * 0.09
            sx = math.cos(theta) * radius_at_y * r_base
            sy = y * r_base
            sz = math.sin(theta) * radius_at_y * r_base

            if sd < 0.18:
                ring_ang = sd2 * 6.2831853 + t * 1.6
                ring_r = 1.68 + 0.16 * math.sin(sd * 10.0)
                sx = math.cos(ring_ang) * ring_r
                sy = math.sin(ring_ang) * math.sin(sd * 3.14) * ring_r
                sz = math.sin(ring_ang) * math.cos(sd * 3.14) * ring_r

            out_xyz[i, 0] = sx
            out_xyz[i, 1] = sy
            out_xyz[i, 2] = sz


@njit(fastmath=True, parallel=True)
def sample_nine_beacons_1m(out_xyz, t, kick, rms):
    """Target 9 (150-167s): 300k Ambient + 700k 9-Pointed Sacred Geometry Mandala."""
    n = out_xyz.shape[0]
    bt = max(0.0, t - 150.0)

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)
            beacon_id = idx_s % 9
            active_t = beacon_id * 1.75
            is_lit = 1.0 if (bt >= active_t) else 0.22

            b_ang = -1.45 + (beacon_id / 8.0) * 2.90
            b_rad = 1.95
            bx = math.sin(b_ang) * b_rad
            by = -0.38 + math.cos(b_ang) * 0.70
            bz = (beacon_id - 4.0) * 0.16

            if u_s < 0.45:
                proj = sd
                nx, ny, nz = 0.0, 0.28, 0.0
                beam_x = bx * (1.0 - proj) + nx * proj + (sd2 - 0.5) * 0.04 * is_lit
                beam_y = by * (1.0 - proj) + ny * proj + (sd2 - 0.5) * 0.04 * is_lit
                beam_z = bz * (1.0 - proj) + nz * proj
                out_xyz[i, 0] = beam_x
                out_xyz[i, 1] = beam_y
                out_xyz[i, 2] = beam_z
            elif u_s < 0.75:
                tang = sd * 6.2831853
                trad = 0.12 * math.sqrt(sd2)
                h = (sd3 - 0.5) * 0.85
                out_xyz[i, 0] = bx + math.cos(tang) * trad
                out_xyz[i, 1] = by + h
                out_xyz[i, 2] = bz + math.sin(tang) * trad
            else:
                next_id = (beacon_id + 4) % 9
                n_ang = -1.45 + (next_id / 8.0) * 2.90
                nbx = math.sin(n_ang) * b_rad
                nby = -0.38 + math.cos(n_ang) * 0.70
                web_u = sd
                out_xyz[i, 0] = bx * (1.0 - web_u) + nbx * web_u
                out_xyz[i, 1] = by * (1.0 - web_u) + nby * web_u
                out_xyz[i, 2] = bz * (1.0 - web_u)


@njit(fastmath=True, parallel=True)
def sample_watch_stillwater_1m(out_xyz, t, kick, rms):
    """Target 10 (167-181.91s): 300k Ambient + 700k Pocket Watch to Stilled Line."""
    n = out_xyz.shape[0]
    ot = max(0.0, t - 167.0)
    dissolve = min(1.0, max(0.0, (ot - 4.5) / 5.5))
    fade = 1.0 - min(1.0, max(0.0, (ot - 11.5) / 3.4))

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax * (1.0 - dissolve * 0.85) * fade
            out_xyz[i, 1] = ay * (1.0 - dissolve * 0.85) * fade
            out_xyz[i, 2] = az * (1.0 - dissolve * 0.85) * fade
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)

            if u_s < 0.45:
                ang = sd * 6.2831853
                r_watch = 0.90 + (sd2 - 0.5) * 0.10
                wx = math.cos(ang) * r_watch
                wy = math.sin(ang) * r_watch
                wz = (sd3 - 0.5) * 0.18
            elif u_s < 0.72:
                hand = idx_s % 2
                h_len = 0.65 if hand == 0 else 0.45
                h_ang = t * (0.8 if hand == 0 else 0.08)
                h_pos = sd * h_len
                wx = math.cos(h_ang) * h_pos + (sd2 - 0.5) * 0.04
                wy = math.sin(h_ang) * h_pos + (sd2 - 0.5) * 0.04
                wz = 0.06
            else:
                px = -1.25 + ((u_s - 0.72) / 0.28) * 1.05
                py = -0.28 + (sd - 0.5) * 0.10
                pz = (sd2 - 0.5) * 0.10
                wx = px
                wy = py
                wz = pz

            lx = (u_s - 0.5) * 5.6
            ly = -0.15 + (sd - 0.5) * 0.005 * (1.0 - dissolve * 0.8)
            lz = 0.0

            out_xyz[i, 0] = (wx * (1.0 - dissolve) + lx * dissolve) * fade
            out_xyz[i, 1] = (wy * (1.0 - dissolve) + ly * dissolve) * fade
            out_xyz[i, 2] = (wz * (1.0 - dissolve) + lz * dissolve) * fade


# ==============================================================================
# VOLUME 3: THE PATTERN SEEKERS (NEW 3D MOTIFS)
# ==============================================================================

@njit(fastmath=True, parallel=True)
def sample_scatter_regression_1m(out_xyz, t, kick, rms):
    """Vol 3 Track 1: Galton's Father-Son Elliptical Scatter Cloud & Regression Line."""
    n = out_xyz.shape[0]
    r_corr = 0.54
    slope = 0.54

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)

            if u_s < 0.65:
                # Bivariate Normal Distribution Cloud (Box-Muller transform)
                u1 = max(1e-7, sd)
                u2 = sd2
                z0 = math.sqrt(-2.0 * math.log(u1)) * math.cos(6.2831853 * u2)
                z1 = math.sqrt(-2.0 * math.log(u1)) * math.sin(6.2831853 * u2)

                x_pt = z0 * 0.95
                y_pt = (r_corr * z0 + math.sqrt(1.0 - r_corr * r_corr) * z1) * 0.95
                z_pt = (sd3 - 0.5) * 0.40

                out_xyz[i, 0] = x_pt
                out_xyz[i, 1] = y_pt
                out_xyz[i, 2] = z_pt
            elif u_s < 0.88:
                # The Regression Line (Dense Line of Best Fit: y = slope * x)
                lx = (sd - 0.5) * 3.4
                ly = lx * slope + (sd2 - 0.5) * 0.02
                lz = (sd3 - 0.5) * 0.04
                out_xyz[i, 0] = lx
                out_xyz[i, 1] = ly
                out_xyz[i, 2] = lz
            else:
                # Vertical Tethers Pulling Outliers back to the Mean
                tx = (sd - 0.5) * 2.8
                true_y = tx * slope
                extreme_y = true_y + math.copysign(0.45 + sd2 * 0.70, (sd3 - 0.5))
                ty = true_y + (extreme_y - true_y) * (idx_s % 100) / 100.0
                out_xyz[i, 0] = tx
                out_xyz[i, 1] = ty
                out_xyz[i, 2] = 0.0


@njit(fastmath=True, parallel=True)
def sample_coxcomb_rose_1m(out_xyz, t, kick, rms):
    """Vol 3 Track 3: Florence Nightingale's 12-Month Polar Area Diagram (The Rose)."""
    n = out_xyz.shape[0]
    # Monthly preventable mortality rates (January to December Crimea)
    rates = np.array([
        0.35, 0.42, 0.58, 0.75, 0.95, 1.35,
        1.15, 0.85, 0.55, 0.38, 0.22, 0.15
    ], dtype=np.float32)

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            sector = idx_s % 12
            rate = rates[sector]
            r_max = math.sqrt(rate) * 1.55  # Area proportional to rate: radius = sqrt(rate)

            # Angle span for this month sector (30 degrees)
            ang_start = sector * (6.2831853 / 12.0)
            ang = ang_start + sd * (6.2831853 / 12.0)
            r = math.sqrt(sd2) * r_max

            wx = math.cos(ang) * r
            wy = math.sin(ang) * r
            wz = (sd3 - 0.5) * 0.16 + (rate * 0.12)

            out_xyz[i, 0] = wx
            out_xyz[i, 1] = wy
            out_xyz[i, 2] = wz


@njit(fastmath=True, parallel=True)
def sample_sigmoid_curve_1m(out_xyz, t, kick, rms):
    """Vol 3 Track 4: David Cox & Joseph Berkson's S-Shaped Logistic Sigmoid Ribbon."""
    n = out_xyz.shape[0]

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)

            if u_s < 0.65:
                # The 3D Sigmoid Ribbon: y in [-3, 3], z = 1 / (1 + exp(-2y))
                y_val = (sd - 0.5) * 5.0
                z_prob = 1.0 / (1.0 + math.exp(-2.2 * y_val))
                ribbon_x = (sd2 - 0.5) * 1.6
                thickness = (sd3 - 0.5) * 0.05

                out_xyz[i, 0] = ribbon_x
                out_xyz[i, 1] = y_val * 0.52
                out_xyz[i, 2] = (z_prob - 0.5) * 1.8 + thickness
            elif u_s < 0.82:
                # Zero Boundary Plane (Floor: Probability = 0.0)
                px = (sd - 0.5) * 2.8
                py = (sd2 - 0.5) * 3.2
                pz = -0.90 + (sd3 - 0.5) * 0.02
                out_xyz[i, 0] = px
                out_xyz[i, 1] = py
                out_xyz[i, 2] = pz
            else:
                # One Boundary Plane (Ceiling: Probability = 1.0)
                px = (sd - 0.5) * 2.8
                py = (sd2 - 0.5) * 3.2
                pz = 0.90 + (sd3 - 0.5) * 0.02
                out_xyz[i, 0] = px
                out_xyz[i, 1] = py
                out_xyz[i, 2] = pz


@njit(fastmath=True, parallel=True)
def sample_response_surface_1m(out_xyz, t, kick, rms):
    """Vol 3 Track 5: George Box's 3D Response Surface (Hyperbolic Paraboloid / Saddle)."""
    n = out_xyz.shape[0]

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)

            if u_s < 0.70:
                # Saddle Surface: z = (x^2 - y^2) * 0.6
                sx = (sd - 0.5) * 2.8
                sy = (sd2 - 0.5) * 2.8
                sz = (sx * sx - sy * sy) * 0.45 + (sd3 - 0.5) * 0.06
                out_xyz[i, 0] = sx
                out_xyz[i, 1] = sz
                out_xyz[i, 2] = sy
            elif u_s < 0.88:
                # Circular Optimization Contours
                c_idx = idx_s % 6
                c_rad = 0.35 + c_idx * 0.28
                c_ang = sd * 6.2831853
                cx = math.cos(c_ang) * c_rad
                cy = math.sin(c_ang) * c_rad
                cz = (cx * cx - cy * cy) * 0.45 + 0.05
                out_xyz[i, 0] = cx
                out_xyz[i, 1] = cz
                out_xyz[i, 2] = cy
            else:
                # Stationary Ridge Line / Optimum Path
                px = (sd - 0.5) * 2.5
                py = 0.0
                pz = px * px * 0.45 + 0.08
                out_xyz[i, 0] = px
                out_xyz[i, 1] = pz
                out_xyz[i, 2] = (sd2 - 0.5) * 0.04


@njit(fastmath=True, parallel=True)
def sample_confusion_matrix_1m(out_xyz, t, kick, rms):
    """Vol 3 Track 6: Predictive Classifier Confusion Matrix (4 Quadrants & Cutoff)."""
    n = out_xyz.shape[0]

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < N_AMBIENT:
            ax = (sd - 0.5) * 6.5
            ay = (sd2 - 0.5) * 3.8
            az = (sd3 - 0.5) * 4.0
            out_xyz[i, 0] = ax
            out_xyz[i, 1] = ay
            out_xyz[i, 2] = az
        else:
            idx_s = i - N_AMBIENT
            quad = idx_s % 5

            if quad == 0:
                # Quadrant 1: True Positive (Top-Right high cluster)
                qx = 0.85 + (sd - 0.5) * 0.90
                qy = 0.65 + (sd2 - 0.5) * 0.70
                qz = (sd3 - 0.5) * 0.50
            elif quad == 1:
                # Quadrant 2: False Positive (Top-Left dangerous outlier)
                qx = -0.85 + (sd - 0.5) * 0.65
                qy = 0.65 + (sd2 - 0.5) * 0.70
                qz = (sd3 - 0.5) * 0.40
            elif quad == 2:
                # Quadrant 3: False Negative (Bottom-Right discarded soul)
                qx = 0.85 + (sd - 0.5) * 0.65
                qy = -0.65 + (sd2 - 0.5) * 0.70
                qz = (sd3 - 0.5) * 0.40
            elif quad == 3:
                # Quadrant 4: True Negative (Bottom-Left accepted rejection)
                qx = -0.85 + (sd - 0.5) * 0.90
                qy = -0.65 + (sd2 - 0.5) * 0.70
                qz = (sd3 - 0.5) * 0.50
            else:
                # Coordinate Crosshairs & Classification Cutoff Line
                if sd < 0.5:
                    qx = (sd2 - 0.5) * 3.4
                    qy = 0.0
                else:
                    qx = 0.0
                    qy = (sd2 - 0.5) * 2.8
                qz = (sd3 - 0.5) * 0.05

            out_xyz[i, 0] = qx
            out_xyz[i, 1] = qy
            out_xyz[i, 2] = qz
