"""
Point Cloud Atlas for Volume 3 ("The Pattern Seekers"):
High-performance Numba parallel JIT mathematical 3D object samplers (1,000,000 points):
- 300,000 Ambient floating stardust particles
- 700,000 Volumetric 3D sculpture particles matching track narrative acts
"""

import math
import numpy as np
from numba import njit, prange

N_POINTS = 1000000
N_AMBIENT = 300000
N_SHAPE = 700000


@njit(fastmath=True, inline="always")
def prand3(i):
    """Ultra-fast 32-bit bit-avalanche integer hash (zero lattice moire)."""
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


@njit(fastmath=True, inline="always")
def fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick):
    """Fills 300k ambient particles with gentle harmonic drift."""
    ax = (sd - 0.5) * 6.5
    ay = (sd2 - 0.5) * 3.8
    az = (sd3 - 0.5) * 4.0
    c_ang = ax * 1.2 + ay * 1.5 + t * 0.8
    ax += math.cos(c_ang) * 0.15
    ay += math.sin(c_ang) * 0.15
    out_xyz[i, 0] = ax
    out_xyz[i, 1] = ay
    out_xyz[i, 2] = az


# ==============================================================================
# TRACK 01: REGRESSION TO MEDIOCRITY (GALTON)
# ==============================================================================

@njit(fastmath=True, parallel=True)
def sample_galton_seeds_columns(out_xyz, t, kick, rms):
    """Act 1: Sweet pea seeds and father/son height distribution columns."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 4
            if part == 0:
                # Father Height Column (Tall, left of center)
                cx = -1.2
                h = 1.8 * sd
                r = 0.22 * math.sqrt(sd2)
                ang = sd3 * 6.2831853
                out_xyz[i, 0] = cx + math.cos(ang) * r
                out_xyz[i, 1] = h - 0.8
                out_xyz[i, 2] = math.sin(ang) * r
            elif part == 1:
                # Son Height Column (Slightly shorter mean, right of center)
                cx = 1.2
                h = 1.35 * sd
                r = 0.22 * math.sqrt(sd2)
                ang = sd3 * 6.2831853
                out_xyz[i, 0] = cx + math.cos(ang) * r
                out_xyz[i, 1] = h - 0.8
                out_xyz[i, 2] = math.sin(ang) * r
            elif part == 2:
                # Sweet Pea Seeds (Cluster of small spheres)
                s_idx = idx_s % 7
                s_cx = -2.0 + s_idx * 0.65
                s_cy = 0.85 + math.sin(s_idx * 1.3 + t * 2.0) * 0.12
                s_ang = sd * 6.2831853
                s_phi = (sd2 - 0.5) * 3.14159
                s_r = 0.14 * (sd3 ** 0.333)
                out_xyz[i, 0] = s_cx + math.cos(s_phi) * math.cos(s_ang) * s_r
                out_xyz[i, 1] = s_cy + math.sin(s_phi) * s_r
                out_xyz[i, 2] = math.cos(s_phi) * math.sin(s_ang) * s_r
            else:
                # Horizontal Connecting Tethers
                u = sd
                out_xyz[i, 0] = -1.2 + u * 2.4
                out_xyz[i, 1] = 0.35 + (sd2 - 0.5) * 0.04
                out_xyz[i, 2] = (sd3 - 0.5) * 0.08


@njit(fastmath=True, parallel=True)
def sample_galton_scatter(out_xyz, t, kick, rms):
    """Act 2: Galton's 1886 Bivariate Normal Scatter Plot."""
    n = out_xyz.shape[0]
    r_corr = 0.54
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            u1 = max(1e-7, sd)
            u2 = sd2
            z0 = math.sqrt(-2.0 * math.log(u1)) * math.cos(6.2831853 * u2)
            z1 = math.sqrt(-2.0 * math.log(u1)) * math.sin(6.2831853 * u2)
            x_pt = z0 * 1.05
            y_pt = (r_corr * z0 + math.sqrt(1.0 - r_corr * r_corr) * z1) * 1.05
            z_pt = (sd3 - 0.5) * 0.40
            out_xyz[i, 0] = x_pt
            out_xyz[i, 1] = y_pt
            out_xyz[i, 2] = z_pt


@njit(fastmath=True, parallel=True)
def sample_galton_regression_slope(out_xyz, t, kick, rms):
    """Act 3: The Line of Best Fit (y = 0.54 * x) with Vertical Pulling Tethers."""
    n = out_xyz.shape[0]
    slope = 0.54
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)
            if u_s < 0.45:
                # Dense Line of Best Fit
                lx = (sd - 0.5) * 3.6
                ly = lx * slope + (sd2 - 0.5) * 0.02
                lz = (sd3 - 0.5) * 0.05
                out_xyz[i, 0] = lx
                out_xyz[i, 1] = ly
                out_xyz[i, 2] = lz
            elif u_s < 0.75:
                # Vertical Regression Tethers
                tx = (sd - 0.5) * 3.0
                true_y = tx * slope
                extreme_y = true_y + math.copysign(0.45 + sd2 * 0.75, (sd3 - 0.5))
                ty = true_y + (extreme_y - true_y) * ((idx_s % 80) / 80.0)
                out_xyz[i, 0] = tx
                out_xyz[i, 1] = ty
                out_xyz[i, 2] = 0.0
            else:
                # 45-degree heredity comparison line (the shattered ideal)
                hx = (sd - 0.5) * 3.2
                hy = hx + (sd2 - 0.5) * 0.015
                hz = (sd3 - 0.5) * 0.03
                out_xyz[i, 0] = hx
                out_xyz[i, 1] = hy
                out_xyz[i, 2] = hz


@njit(fastmath=True, parallel=True)
def sample_galton_leveler(out_xyz, t, kick, rms):
    """Act 4: Gravitational Leveler pulling extreme peaks back to the ground plane."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)
            if u_s < 0.70:
                # Ground level plane (y = 0 with ripples)
                gx = (sd - 0.5) * 4.8
                gz = (sd2 - 0.5) * 2.8
                gy = -0.25 + math.sin(gx * 3.0 + t * 2.0) * 0.02 + (sd3 - 0.5) * 0.02
                out_xyz[i, 0] = gx
                out_xyz[i, 1] = gy
                out_xyz[i, 2] = gz
            else:
                # Mountains falling down
                mx = (sd - 0.5) * 3.2
                peak_h = 1.4 * math.exp(-(mx * mx) * 1.5)
                my = -0.25 + peak_h * (1.0 - (idx_s % 100) / 100.0)
                mz = (sd2 - 0.5) * 0.35
                out_xyz[i, 0] = mx
                out_xyz[i, 1] = my
                out_xyz[i, 2] = mz


# ==============================================================================
# TRACK 02: THE AVERAGE BODY (QUETELET)
# ==============================================================================

@njit(fastmath=True, parallel=True)
def sample_quetelet_telescope(out_xyz, t, kick, rms):
    """Act 1: Brussels Royal Observatory Dome & Telescope Cylinder."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 3
            if part == 0:
                # Dome Hemisphere (y > 0)
                theta = sd * 6.2831853
                phi = sd2 * 1.5707963
                r = 1.35
                out_xyz[i, 0] = math.cos(phi) * math.cos(theta) * r
                out_xyz[i, 1] = math.sin(phi) * r - 0.2
                out_xyz[i, 2] = math.cos(phi) * math.sin(theta) * r
            elif part == 1:
                # Telescope Tube Cylinder (pointing upward 45 deg)
                tz = -1.2 + sd * 2.4
                tang = sd2 * 6.2831853
                trad = 0.20 * math.sqrt(sd3)
                tx = math.cos(tang) * trad
                ty = tz * 0.707 + math.sin(tang) * trad
                out_xyz[i, 0] = tx
                out_xyz[i, 1] = ty + 0.35
                out_xyz[i, 2] = tz * 0.707
            else:
                # Aperture Slit & Light Beam
                bx = (sd - 0.5) * 0.18
                by = sd2 * 1.8
                bz = 0.95 + (sd3 - 0.5) * 0.12
                out_xyz[i, 0] = bx
                out_xyz[i, 1] = by - 0.2
                out_xyz[i, 2] = bz


@njit(fastmath=True, parallel=True)
def sample_quetelet_gaussian_error(out_xyz, t, kick, rms):
    """Act 2: 3D Gaussian Error Bell Curve of Starlight Measurement."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            gx = (sd - 0.5) * 3.6
            gz = (sd2 - 0.5) * 2.2
            r2 = gx * gx + gz * gz
            gy = 1.35 * math.exp(-r2 * 0.85) - 0.45
            gy += (sd3 - 0.5) * 0.05
            out_xyz[i, 0] = gx
            out_xyz[i, 1] = gy
            out_xyz[i, 2] = gz


@njit(fastmath=True, parallel=True)
def sample_quetelet_scales(out_xyz, t, kick, rms):
    """Act 3: Tilting Balance Scales of Social Physics."""
    n = out_xyz.shape[0]
    tilt = math.sin(t * 1.8) * 0.22
    cos_t = math.cos(tilt)
    sin_t = math.sin(tilt)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 4
            if part == 0:
                # Center Pillar Fulcrum
                py = -0.85 + sd * 1.8
                pr = 0.08 * math.sqrt(sd2)
                pang = sd3 * 6.2831853
                out_xyz[i, 0] = math.cos(pang) * pr
                out_xyz[i, 1] = py
                out_xyz[i, 2] = math.sin(pang) * pr
            elif part == 1:
                # Tilting Crossbeam
                bx = (sd - 0.5) * 2.8
                rx = bx * cos_t
                ry = bx * sin_t + 0.95
                out_xyz[i, 0] = rx
                out_xyz[i, 1] = ry + (sd2 - 0.5) * 0.04
                out_xyz[i, 2] = (sd3 - 0.5) * 0.04
            elif part == 2:
                # Left Scale Pan (Tilted down/up)
                px = -1.35 * cos_t + (sd - 0.5) * 0.70
                py = -1.35 * sin_t + 0.95 - 0.75 - math.sqrt(max(0.0, 0.35*0.35 - ((sd - 0.5) * 0.70)**2)) * 0.4
                out_xyz[i, 0] = px
                out_xyz[i, 1] = py
                out_xyz[i, 2] = (sd2 - 0.5) * 0.45
            else:
                # Right Scale Pan
                px = 1.35 * cos_t + (sd - 0.5) * 0.70
                py = 1.35 * sin_t + 0.95 - 0.75 - math.sqrt(max(0.0, 0.35*0.35 - ((sd - 0.5) * 0.70)**2)) * 0.4
                out_xyz[i, 0] = px
                out_xyz[i, 1] = py
                out_xyz[i, 2] = (sd2 - 0.5) * 0.45


@njit(fastmath=True, parallel=True)
def sample_quetelet_homme_moyen(out_xyz, t, kick, rms):
    """Act 4: L'Homme Moyen Anatomical Silhouette & BMI Dials."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 4
            if part == 0:
                # Head Sphere
                hang = sd * 6.2831853
                hphi = (sd2 - 0.5) * 3.14159
                hr = 0.24 * (sd3 ** 0.333)
                out_xyz[i, 0] = math.cos(hphi) * math.cos(hang) * hr
                out_xyz[i, 1] = 0.92 + math.sin(hphi) * hr
                out_xyz[i, 2] = math.cos(hphi) * math.sin(hang) * hr
            elif part == 1:
                # Torso Cylinder
                ty = -0.15 + sd * 0.90
                trad = 0.35 * (1.0 - abs(ty - 0.3) * 0.35) * math.sqrt(sd2)
                tang = sd3 * 6.2831853
                out_xyz[i, 0] = math.cos(tang) * trad
                out_xyz[i, 1] = ty
                out_xyz[i, 2] = math.sin(tang) * trad
            elif part == 2:
                # Twin Legs
                side = 1.0 if (sd3 > 0.5) else -1.0
                lx = side * 0.22 + (sd - 0.5) * 0.12
                ly = -0.95 + sd2 * 0.80
                out_xyz[i, 0] = lx
                out_xyz[i, 1] = ly
                out_xyz[i, 2] = 0.0
            else:
                # Circular BMI Dial Ring around the center
                dang = sd * 6.2831853
                drad = 1.45 + (sd2 - 0.5) * 0.06
                out_xyz[i, 0] = math.cos(dang) * drad
                out_xyz[i, 1] = math.sin(dang) * drad * 0.85
                out_xyz[i, 2] = (sd3 - 0.5) * 0.04


# ==============================================================================
# TRACK 03: THE LAMP AND THE GRAPH (NIGHTINGALE)
# ==============================================================================

@njit(fastmath=True, parallel=True)
def sample_nightingale_barracks(out_xyz, t, kick, rms):
    """Act 1: Scutari Hospital Barracks Walls and Hallways."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 3
            if part == 0:
                # Floor plane
                fx = (sd - 0.5) * 4.2
                fz = -1.5 + sd2 * 3.5
                fy = -0.75 + (sd3 - 0.5) * 0.03
                out_xyz[i, 0] = fx
                out_xyz[i, 1] = fy
                out_xyz[i, 2] = fz
            elif part == 1:
                # Left corridor colonnade
                c_idx = idx_s % 6
                cx = -1.65
                cz = -1.2 + c_idx * 0.70
                cy = -0.75 + sd * 1.8
                out_xyz[i, 0] = cx + (sd2 - 0.5) * 0.10
                out_xyz[i, 1] = cy
                out_xyz[i, 2] = cz + (sd3 - 0.5) * 0.10
            else:
                # Right corridor colonnade
                c_idx = idx_s % 6
                cx = 1.65
                cz = -1.2 + c_idx * 0.70
                cy = -0.75 + sd * 1.8
                out_xyz[i, 0] = cx + (sd2 - 0.5) * 0.10
                out_xyz[i, 1] = cy
                out_xyz[i, 2] = cz + (sd3 - 0.5) * 0.10


@njit(fastmath=True, parallel=True)
def sample_nightingale_lantern(out_xyz, t, kick, rms):
    """Act 2: Brass Bedside Lantern with Radial Light Rays."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 4
            if part == 0:
                # Cylindrical Lantern Glass Cage
                cy = -0.3 + sd * 0.75
                cr = 0.32 * math.sqrt(sd2)
                cang = sd3 * 6.2831853
                out_xyz[i, 0] = math.cos(cang) * cr
                out_xyz[i, 1] = cy
                out_xyz[i, 2] = math.sin(cang) * cr
            elif part == 1:
                # Lantern Dome Top & Handle
                hang = sd * 6.2831853
                hr = 0.35 * (sd2 ** 0.5)
                hy = 0.45 + math.sin(sd3 * 3.14159) * 0.25
                out_xyz[i, 0] = math.cos(hang) * hr
                out_xyz[i, 1] = hy
                out_xyz[i, 2] = math.sin(hang) * hr
            elif part == 2:
                # Burning Flame Core (Dynamic flicker)
                fy = -0.15 + sd * 0.35 + math.sin(t * 8.0) * 0.04
                frad = 0.12 * (1.0 - abs(fy + 0.05) * 2.0) * (sd2 ** 0.5)
                fang = sd3 * 6.2831853
                out_xyz[i, 0] = math.cos(fang) * frad
                out_xyz[i, 1] = fy
                out_xyz[i, 2] = math.sin(fang) * frad
            else:
                # Expanding Radial Light Rays
                rang = sd * 6.2831853
                rlen = 0.45 + sd2 * 2.2
                out_xyz[i, 0] = math.cos(rang) * rlen
                out_xyz[i, 1] = (sd3 - 0.5) * 0.25
                out_xyz[i, 2] = math.sin(rang) * rlen


@njit(fastmath=True, parallel=True)
def sample_nightingale_rose(out_xyz, t, kick, rms):
    """Act 3: Florence Nightingale's 12-Month Polar Area Diagram (The Rose)."""
    n = out_xyz.shape[0]
    rates = np.array([
        0.35, 0.42, 0.58, 0.75, 0.95, 1.35,
        1.15, 0.85, 0.55, 0.38, 0.22, 0.15
    ], dtype=np.float32)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            sector = idx_s % 12
            rate = rates[sector]
            r_max = math.sqrt(rate) * 1.55
            ang_start = sector * (6.2831853 / 12.0)
            ang = ang_start + sd * (6.2831853 / 12.0)
            r = math.sqrt(sd2) * r_max
            out_xyz[i, 0] = math.cos(ang) * r
            out_xyz[i, 1] = math.sin(ang) * r
            out_xyz[i, 2] = (sd3 - 0.5) * 0.16 + (rate * 0.12)


@njit(fastmath=True, parallel=True)
def sample_nightingale_pipes(out_xyz, t, kick, rms):
    """Act 4: Sanitary Commission Drainage Pipes & RSS Compass."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 3
            if part == 0:
                # Main Flushing Sewer Pipe Cylinder
                pz = -2.2 + sd * 4.4
                pang = sd2 * 6.2831853
                prad = 0.38
                out_xyz[i, 0] = math.cos(pang) * prad
                out_xyz[i, 1] = -0.55 + math.sin(pang) * prad
                out_xyz[i, 2] = pz
            elif part == 1:
                # Flowing Clean Water Particles inside pipe
                wx = (sd - 0.5) * 0.55
                wz = -2.2 + ((sd2 + t * 0.5) % 1.0) * 4.4
                wy = -0.75 + sd3 * 0.25
                out_xyz[i, 0] = wx
                out_xyz[i, 1] = wy
                out_xyz[i, 2] = wz
            else:
                # Royal Statistical Society Compass Legs (Inverted V)
                c_side = 1.0 if (idx_s % 2 == 0) else -1.0
                cx = c_side * sd * 1.35
                cy = 0.85 - sd * 1.35
                out_xyz[i, 0] = cx + (sd2 - 0.5) * 0.05
                out_xyz[i, 1] = cy
                out_xyz[i, 2] = (sd3 - 0.5) * 0.05


# ==============================================================================
# TRACK 04: THE BINARY OF BEING (COX & BERKSON)
# ==============================================================================

@njit(fastmath=True, parallel=True)
def sample_cox_cardiac_pulse(out_xyz, t, kick, rms):
    """Act 1: Clinical Hospital Cardiac Monitor ECG Pulse Waveform."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            gx = (sd - 0.5) * 4.4
            phase = (gx * 1.8 - t * 3.5) % 6.2831853
            ecg = 0.0
            if 1.0 < phase < 1.3:
                ecg = math.sin((phase - 1.0) / 0.3 * 3.14159) * 0.25  # P-wave
            elif 1.8 < phase < 2.0:
                ecg = -math.sin((phase - 1.8) / 0.2 * 3.14159) * 0.35 # Q-dip
            elif 2.0 <= phase <= 2.25:
                ecg = math.sin((phase - 2.0) / 0.25 * 3.14159) * 1.45 # R-spike
            elif 2.25 < phase < 2.45:
                ecg = -math.sin((phase - 2.25) / 0.2 * 3.14159) * 0.45 # S-dip
            elif 2.8 < phase < 3.4:
                ecg = math.sin((phase - 2.8) / 0.6 * 3.14159) * 0.40  # T-wave
            gy = ecg + (sd2 - 0.5) * 0.04
            gz = (sd3 - 0.5) * 0.08
            out_xyz[i, 0] = gx
            out_xyz[i, 1] = gy
            out_xyz[i, 2] = gz


@njit(fastmath=True, parallel=True)
def sample_cox_binary_gates(out_xyz, t, kick, rms):
    """Act 2: Binary Outcome Plates: Floor = 0 (perish), Ceiling = 1 (survive)."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            is_survive = (idx_s % 2 == 0)
            px = (sd - 0.5) * 3.8
            pz = (sd2 - 0.5) * 2.4
            py = 0.85 if is_survive else -0.85
            py += (sd3 - 0.5) * 0.04
            out_xyz[i, 0] = px
            out_xyz[i, 1] = py
            out_xyz[i, 2] = pz


@njit(fastmath=True, parallel=True)
def sample_cox_sigmoid_ribbon(out_xyz, t, kick, rms):
    """Act 3: The S-Shaped Logistic Sigmoid Ribbon (Bounded 0 to 1)."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)
            if u_s < 0.65:
                y_val = (sd - 0.5) * 5.0
                z_prob = 1.0 / (1.0 + math.exp(-2.2 * y_val))
                ribbon_x = (sd2 - 0.5) * 1.6
                thickness = (sd3 - 0.5) * 0.05
                out_xyz[i, 0] = ribbon_x
                out_xyz[i, 1] = y_val * 0.52
                out_xyz[i, 2] = (z_prob - 0.5) * 1.8 + thickness
            elif u_s < 0.82:
                # 0.0 baseline plate
                px = (sd - 0.5) * 2.8
                py = (sd2 - 0.5) * 3.2
                pz = -0.90 + (sd3 - 0.5) * 0.02
                out_xyz[i, 0] = px
                out_xyz[i, 1] = py
                out_xyz[i, 2] = pz
            else:
                # 1.0 ceiling plate
                px = (sd - 0.5) * 2.8
                py = (sd2 - 0.5) * 3.2
                pz = 0.90 + (sd3 - 0.5) * 0.02
                out_xyz[i, 0] = px
                out_xyz[i, 1] = py
                out_xyz[i, 2] = pz


# ==============================================================================
# TRACK 05: FISHER'S SON-IN-LAW (GEORGE BOX)
# ==============================================================================

@njit(fastmath=True, parallel=True)
def sample_box_bunker_textbook(out_xyz, t, kick, rms):
    """Act 1: WWII Porton Down Chemical Trials & Fisher's Textbook."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 3
            if part == 0:
                # Heavy Rectangular Textbook Block
                bx = -1.2 + (sd - 0.5) * 1.4
                by = (sd2 - 0.5) * 1.8
                bz = (sd3 - 0.5) * 0.45
                out_xyz[i, 0] = bx
                out_xyz[i, 1] = by
                out_xyz[i, 2] = bz
            elif part == 1:
                # Spiral Rising Poison Gas Plume
                y = -0.6 + sd * 2.2
                r = 0.15 + math.sqrt(sd) * 0.65
                ang = sd2 * 6.2831853 + y * 3.0 - t * 4.0
                out_xyz[i, 0] = 1.2 + math.cos(ang) * r
                out_xyz[i, 1] = y
                out_xyz[i, 2] = math.sin(ang) * r
            else:
                # Ground table plane
                out_xyz[i, 0] = (sd - 0.5) * 4.4
                out_xyz[i, 1] = -0.92 + (sd2 - 0.5) * 0.03
                out_xyz[i, 2] = (sd3 - 0.5) * 2.0


@njit(fastmath=True, parallel=True)
def sample_box_wedding_rings(out_xyz, t, kick, rms):
    """Act 2: Intertwined Wedding Bands (George Box & Joan Fisher)."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            is_ring1 = (idx_s % 2 == 0)
            cang = sd * 6.2831853
            crad = 0.85
            cx = math.cos(cang) * crad
            cy = math.sin(cang) * crad
            cz = (sd2 - 0.5) * 0.16
            if is_ring1:
                # Ring 1 tilted left
                out_xyz[i, 0] = -0.45 + cx * 0.85 - cz * 0.5
                out_xyz[i, 1] = cy
                out_xyz[i, 2] = cx * 0.5 + cz * 0.85
            else:
                # Ring 2 tilted right and interlocking
                out_xyz[i, 0] = 0.45 + cx * 0.85 + cz * 0.5
                out_xyz[i, 1] = cy * 0.85 - cz * 0.5
                out_xyz[i, 2] = -cx * 0.5 + cz * 0.85


@njit(fastmath=True, parallel=True)
def sample_box_response_surface(out_xyz, t, kick, rms):
    """Act 3: George Box's 3D Response Surface (Hyperbolic Paraboloid Saddle)."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            u_s = idx_s / float(N_SHAPE)
            if u_s < 0.70:
                sx = (sd - 0.5) * 2.8
                sy = (sd2 - 0.5) * 2.8
                sz = (sx * sx - sy * sy) * 0.45 + (sd3 - 0.5) * 0.06
                out_xyz[i, 0] = sx
                out_xyz[i, 1] = sz
                out_xyz[i, 2] = sy
            elif u_s < 0.88:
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
                px = (sd - 0.5) * 2.5
                py = 0.0
                pz = px * px * 0.45 + 0.08
                out_xyz[i, 0] = px
                out_xyz[i, 1] = pz
                out_xyz[i, 2] = (sd2 - 0.5) * 0.04


# ==============================================================================
# TRACK 06: YOUR SCORE (ALGORITHMIC SUBJECT)
# ==============================================================================

@njit(fastmath=True, parallel=True)
def sample_score_terminal(out_xyz, t, kick, rms):
    """Act 1: Midnight 2 AM Glowing Laptop Screen & Digital Matrix Stream."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 3
            if part == 0:
                # Laptop Screen Rectangle
                sx = (sd - 0.5) * 2.4
                sy = -0.2 + sd2 * 1.5
                sz = (sd3 - 0.5) * 0.04
                out_xyz[i, 0] = sx
                out_xyz[i, 1] = sy
                out_xyz[i, 2] = sz
            elif part == 1:
                # Laptop Keyboard Base
                kx = (sd - 0.5) * 2.5
                kz = 0.1 + sd2 * 1.2
                ky = -0.25 - kz * 0.15
                out_xyz[i, 0] = kx
                out_xyz[i, 1] = ky
                out_xyz[i, 2] = kz
            else:
                # Flowing Binary Stream Columns
                col_idx = idx_s % 16
                cx = -2.8 + col_idx * 0.38
                cy = 1.8 - ((sd + t * 0.8) % 1.0) * 3.6
                cz = (sd2 - 0.5) * 0.5
                out_xyz[i, 0] = cx
                out_xyz[i, 1] = cy
                out_xyz[i, 2] = cz


@njit(fastmath=True, parallel=True)
def sample_score_confusion_matrix(out_xyz, t, kick, rms):
    """Act 2: Predictive Classifier Confusion Matrix (4 Quadrants & Cutoff)."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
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
                # Coordinate Crosshairs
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


@njit(fastmath=True, parallel=True)
def sample_score_barrier_shatter(out_xyz, t, kick, rms):
    """Act 3: Algorithmic Denial Barrier Exploding into Outlier Liberation Stardust."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            # Radial explosion outwards from the center
            ang = sd * 6.2831853
            phi = (sd2 - 0.5) * 3.14159
            speed = 0.4 + sd3 * 2.8
            r = speed * (1.0 + 0.3 * math.sin(t * 3.0))
            out_xyz[i, 0] = math.cos(phi) * math.cos(ang) * r
            out_xyz[i, 1] = math.sin(phi) * r
            out_xyz[i, 2] = math.cos(phi) * math.sin(ang) * r


if __name__ == "__main__":
    test_buf = np.zeros((N_POINTS, 3), dtype=np.float32)
    sample_galton_scatter(test_buf, 0.0, 0.0, 0.0)
    print("Point Cloud Atlas Vol 3 compiled successfully! Shape:", test_buf.shape)

