"""
Point Cloud Atlas for Volume 4 ("The Bayesian Mind"):
High-performance Numba parallel JIT mathematical 3D object samplers (1,000,000 points):
- 300,000 Ambient floating stardust particles (zero-lattice bit-avalanche hash)
- 700,000 Volumetric 3D sculpture particles matching Thomas Bayes' story & mathematics
"""

import math
import numpy as np
from numba import njit, prange

N_POINTS = 1000000
N_AMBIENT = 300000
N_SHAPE = 700000


@njit(fastmath=True, inline="always")
def prand3(i):
    """32-bit bit-avalanche integer hash (zero lattice moire)."""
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
    ax += math.cos(c_ang) * (0.14 + 0.04 * kick)
    ay += math.sin(c_ang) * (0.14 + 0.04 * kick)
    out_xyz[i, 0] = ax
    out_xyz[i, 1] = ay
    out_xyz[i, 2] = az


# ==============================================================================
# TRACK 01: WHAT THE MINISTER DIDN'T PUBLISH (THOMAS BAYES)
# ==============================================================================

@njit(fastmath=True, parallel=True)
def sample_bayes_chapel_candle(out_xyz, t, kick, rms):
    """Intro (0.00-16.80s): Tunbridge Wells stone chapel arch, taper candle & rising flame."""
    n = out_xyz.shape[0]
    flicker = math.sin(t * 9.5) * 0.05 + kick * 0.08
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 5
            if part == 0 or part == 1:
                # Gothic Stone Pointed Archway Frame
                sgn = -1.0 if part == 0 else 1.0
                if sd < 0.55:
                    # Vertical stone pillar
                    u = sd / 0.55
                    x = sgn * (1.28 + (sd2 - 0.5) * 0.16)
                    y = -0.35 + u * 0.92
                    z = -0.25 + (sd3 - 0.5) * 0.22
                else:
                    # Pointed arch ribs curving cleanly to apex at (0, 1.32)
                    u = (sd - 0.55) / 0.45
                    ang = u * 1.5707963
                    x = sgn * 1.28 * math.cos(ang) + (sd2 - 0.5) * 0.10
                    y = 0.57 + 0.78 * math.sin(ang)
                    z = -0.25 + (sd3 - 0.5) * 0.18
            elif part == 2:
                # Central Cylindrical Wax Taper Candle
                ang = sd * 6.2831853
                rad = 0.14 * math.sqrt(sd2)
                x = math.cos(ang) * rad
                z = math.sin(ang) * rad + 0.15
                y = -0.32 + sd3 * 0.72
            elif part == 3:
                # Flickering Rising Flame Teardrop
                u = sd
                rad = 0.14 * math.sin(u * 3.14159265) * (1.0 - 0.35 * u) * (1.0 + 0.35 * kick)
                ang = sd2 * 6.2831853
                sway = flicker * (u * u * 1.6)
                x = math.cos(ang) * rad + sway
                z = math.sin(ang) * rad * 0.8 + 0.15
                y = 0.44 + u * 0.48
            else:
                # Incense & Rose-Window Halo Arcs above Altar
                u = sd
                theta = (sd2 - 0.5) * 2.2
                r_halo = 0.55 + 0.38 * u + 0.08 * math.sin(t * 2.0 + theta * 3.0)
                x = math.sin(theta) * r_halo
                y = 0.75 + math.cos(theta) * r_halo * 0.65
                z = -0.15 + (sd3 - 0.5) * 0.25
            out_xyz[i, 0] = x
            out_xyz[i, 1] = y
            out_xyz[i, 2] = z


@njit(fastmath=True, parallel=True)
def sample_bayes_doubt_doorway(out_xyz, t, kick, rms):
    """Verse 1 & Pre-Chorus 1 (16.80-43.02s): Parting chapel doors & swirling Humean doubt vectors."""
    n = out_xyz.shape[0]
    door_open = 0.28 + 0.22 * math.sin(t * 0.8) + 0.12 * rms
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 3
            if part == 0 or part == 1:
                # Left/Right Sculpted Parting Abbey Door Leaves
                sgn = -1.0 if part == 0 else 1.0
                u = sd  # radial span from hinge outward
                v = sd2
                hinge_x = sgn * 1.15
                leaf_w = 0.92
                ang = door_open * 1.15
                px = hinge_x - sgn * u * leaf_w * math.cos(ang)
                pz = -0.10 + u * leaf_w * math.sin(ang) + (sd3 - 0.5) * 0.06
                py = -0.32 + v * 1.48 - 0.16 * max(0.0, v - 0.7) * (1.0 - u)
                out_xyz[i, 0] = px
                out_xyz[i, 1] = py
                out_xyz[i, 2] = pz
            else:
                # Swirling Epistemic Doubt & Light Beams piercing central gap
                theta = sd * 12.56637 + t * 1.4
                r = 0.12 + sd2 * 0.85
                drift = math.sin(theta * 2.0 + t) * 0.12
                out_xyz[i, 0] = math.cos(theta) * r * (0.55 + 0.15 * kick)
                out_xyz[i, 1] = 0.42 + math.sin(theta) * r * 0.55 + drift
                out_xyz[i, 2] = 0.10 + (sd3 - 0.5) * 0.70


@njit(fastmath=True, parallel=True)
def sample_bayes_prior_posterior_scales(out_xyz, t, kick, rms):
    """Chorus 1/2/3 Signature Motif: Tilting balance scales morphing Prior bell -> sharp Posterior peak."""
    n = out_xyz.shape[0]
    tilt = math.sin(t * 1.9) * 0.16 + kick * 0.08
    cos_t = math.cos(tilt)
    sin_t = math.sin(tilt)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 5
            if part == 0:
                # Central Weighing Fulcrum Pillar & Apex
                h = sd * 1.05
                rad = 0.10 * (1.0 - 0.6 * sd) * math.sqrt(sd2)
                ang = sd3 * 6.2831853
                out_xyz[i, 0] = math.cos(ang) * rad
                out_xyz[i, 1] = -0.32 + h
                out_xyz[i, 2] = math.sin(ang) * rad
            elif part == 1:
                # Tilting Balance Crossbeam
                bx = (sd - 0.5) * 2.8
                by_l = (sd2 - 0.5) * 0.06
                rx = bx * cos_t - by_l * sin_t
                ry = bx * sin_t + by_l * cos_t
                out_xyz[i, 0] = rx
                out_xyz[i, 1] = 0.70 + ry
                out_xyz[i, 2] = (sd3 - 0.5) * 0.08
            elif part == 2 or part == 3:
                # Left (Prior) and Right (Posterior) Suspended Hemispherical Scale Pans
                sgn = -1.0 if part == 2 else 1.0
                arm_x = sgn * 1.35
                cx = arm_x * cos_t
                cy = 0.70 + arm_x * sin_t - 0.36
                if sd < 0.25:
                    # Suspension cords to beam
                    u = sd / 0.25
                    ang_c = (idx_s % 3) * 2.094395 + 0.5
                    rx = arm_x * cos_t + math.cos(ang_c) * 0.36 * u
                    ry = (0.70 + arm_x * sin_t) - 0.36 * u
                    rz = math.sin(ang_c) * 0.36 * u
                    out_xyz[i, 0] = rx
                    out_xyz[i, 1] = ry
                    out_xyz[i, 2] = rz
                else:
                    ang = sd2 * 6.2831853
                    rad = 0.42 * math.sqrt(sd3)
                    bowl = 0.16 * (rad / 0.42) ** 2
                    out_xyz[i, 0] = cx + math.cos(ang) * rad
                    out_xyz[i, 1] = cy + bowl - 0.12
                    out_xyz[i, 2] = math.sin(ang) * rad
            else:
                # Floating Prior (wide left) -> Updated Posterior (tall narrow right) Gaussian Ribbon
                x = (sd - 0.5) * 3.4
                prior_g = 0.38 * math.exp(-((x + 0.85) / 0.62) ** 2)
                post_g = (0.85 + 0.22 * kick) * math.exp(-((x - 0.85) / 0.28) ** 2)
                y_env = max(prior_g, post_g)
                out_xyz[i, 0] = x
                out_xyz[i, 1] = 0.42 + y_env * (0.4 + 0.6 * sd2)
                out_xyz[i, 2] = -0.38 + (sd3 - 0.5) * 0.32


@njit(fastmath=True, parallel=True)
def sample_bayes_starling_bloom(out_xyz, t, kick, rms):
    """Drop (57.34-72.20s): Radiant 700k-dot starling murmuration torus bloom pulsing on beat."""
    n = out_xyz.shape[0]
    R = 1.05 + 0.22 * kick + 0.10 * math.sin(t * 3.2)
    r_tube = 0.42 + 0.16 * rms
    rot_y = t * 0.75
    cy, sy = math.cos(rot_y), math.sin(rot_y)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            theta = sd * 6.2831853 + math.sin(sd2 * 9.0 + t * 2.2) * 0.35
            phi = sd2 * 6.2831853 + t * 1.8
            rr = r_tube * (0.35 + 0.65 * sd3) * (1.0 + 0.35 * math.sin(3.0 * theta - t * 3.5))
            x0 = (R + rr * math.cos(phi)) * math.cos(theta)
            y0 = (R + rr * math.cos(phi)) * math.sin(theta) * 0.72 + 0.35
            z0 = rr * math.sin(phi)
            out_xyz[i, 0] = x0 * cy + z0 * sy
            out_xyz[i, 1] = y0
            out_xyz[i, 2] = -x0 * sy + z0 * cy


@njit(fastmath=True, parallel=True)
def sample_bayes_billiard_table(out_xyz, t, kick, rms):
    """Verse 2 & Pre-Chorus 2 (72.20-99.48s): Bayes' 1763 billiard table, cue ball marker & crisp spheres."""
    n = out_xyz.shape[0]
    pitch = 0.62  # Steeper 35-deg tilt so table surface & rolling trajectories read crisply
    cp, sp = math.cos(pitch), math.sin(pitch)
    x_ref = -0.25 + 0.08 * math.sin(t * 0.5)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 7
            if part == 0:
                # Bold Raised Wooden Table Rails (Outer Perimeter) + Soft Felt Outline
                side = idx_s % 4
                if side < 2:
                    sgn = -1.0 if side == 0 else 1.0
                    lx = (sd - 0.5) * 3.20
                    lz = sgn * (0.76 + (sd2 - 0.5) * 0.08)
                else:
                    sgn = -1.0 if side == 2 else 1.0
                    lx = sgn * (1.56 + (sd2 - 0.5) * 0.08)
                    lz = (sd - 0.5) * 1.60
                ly = 0.06 + (sd3 - 0.5) * 0.08
            elif part == 1:
                # Lightly stippled felt surface + subtle table cross-grid (1/7 density keeps balls high-contrast)
                lx = (sd - 0.5) * 3.00
                lz = (sd2 - 0.5) * 1.44
                ly = (sd3 - 0.5) * 0.02
            elif part == 2 or part == 3:
                # Primary Reference Sphere ("One white ball") + Vertical Threshold Partition Column
                if sd < 0.35:
                    lx = x_ref + (sd2 - 0.5) * 0.04
                    lz = (sd / 0.35 - 0.5) * 1.40
                    ly = 0.05 + (sd3 - 0.5) * 0.03
                else:
                    ang = sd2 * 6.2831853
                    phi = (sd3 - 0.5) * 3.14159265
                    r_b = 0.22 * (0.65 + 0.35 * ((sd - 0.35) / 0.65) ** 0.333) * (1.0 + 0.12 * kick)
                    lx = x_ref + r_b * math.cos(phi) * math.cos(ang)
                    ly = 0.28 + r_b * math.sin(phi)
                    lz = 0.05 + r_b * math.cos(phi) * math.sin(ang)
            elif part == 4 or part == 5:
                # 5 Distinct Subsequent Trial Spheres + Motion Arcs ("Tracing where the second fell")
                b_idx = idx_s % 5
                bx = -1.15 + b_idx * 0.56 + 0.18 * math.sin(t * 1.8 + b_idx * 1.2)
                bz = -0.36 + (b_idx % 3 - 1) * 0.32
                if sd < 0.28:
                    # Trajectory wake arc behind ball
                    u = sd / 0.28
                    lx = bx - 0.35 * u + (sd2 - 0.5) * 0.02
                    ly = 0.16 + 0.06 * math.sin(u * 3.14159)
                    lz = bz + (sd3 - 0.5) * 0.03
                else:
                    ang = sd2 * 6.2831853
                    phi = (sd3 - 0.5) * 3.14159265
                    r_b = 0.15 * (0.60 + 0.40 * ((sd - 0.28) / 0.72) ** 0.333)
                    lx = bx + r_b * math.cos(phi) * math.cos(ang)
                    ly = 0.22 + r_b * math.sin(phi)
                    lz = bz + r_b * math.cos(phi) * math.sin(ang)
            else:
                # Table Corner Legs cleanly anchored below
                c_i = idx_s % 4
                cx = -1.45 if (c_i % 2 == 0) else 1.45
                cz = -0.68 if (c_i < 2) else 0.68
                ang = sd * 6.2831853
                rad = 0.06 * math.sqrt(sd2)
                lx = cx + math.cos(ang) * rad
                lz = cz + math.sin(ang) * rad
                ly = -sd3 * 0.68

            rx = lx
            ry = ly * cp - lz * sp + 0.22
            rz = ly * sp + lz * cp + 0.10
            out_xyz[i, 0] = rx
            out_xyz[i, 1] = ry
            out_xyz[i, 2] = rz


@njit(fastmath=True, parallel=True)
def sample_bayes_posterior_lattice(out_xyz, t, kick, rms):
    """Dance Break (113.42-128.56s): Driving 3D likelihood-ratio wave surface lattice."""
    n = out_xyz.shape[0]
    rot = t * 0.45
    cr, sr = math.cos(rot), math.sin(rot)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            # Structured wave ribs across X & Z
            gx = (sd - 0.5) * 3.6
            gz = (sd2 - 0.5) * 2.2
            r = math.sqrt(gx * gx + gz * gz)
            wave = (0.48 + 0.35 * kick) * math.cos(r * 4.2 - t * 4.8) * math.exp(-r * 0.38)
            harmonic = 0.18 * math.sin(gx * 3.5 + t * 2.5) * math.cos(gz * 3.0 - t * 2.0)
            lx = gx
            ly = 0.32 + wave + harmonic + (sd3 - 0.5) * 0.05
            lz = gz
            out_xyz[i, 0] = lx * cr + lz * sr
            out_xyz[i, 1] = ly
            out_xyz[i, 2] = -lx * sr + lz * cr


@njit(fastmath=True, parallel=True)
def sample_bayes_iterative_convergence(out_xyz, t, kick, rms):
    """Verse 3 (128.56-146.36s): 5 nested Bayesian density shells sharpening toward posterior apex."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            shell = idx_s % 5
            frac = shell / 4.0  # 0 (broad initial prior) -> 1 (tight sharp posterior)
            sigma = 1.05 - 0.82 * frac
            amp = 0.42 + 0.92 * frac + 0.14 * kick
            x = (sd - 0.5) * 3.4
            ang = sd2 * 6.2831853
            z_off = (frac - 0.5) * 0.90
            gauss = amp * math.exp(-(x / sigma) ** 2)
            out_xyz[i, 0] = x
            out_xyz[i, 1] = -0.22 + gauss * (0.15 + 0.85 * sd3)
            out_xyz[i, 2] = z_off + math.sin(ang) * 0.06


@njit(fastmath=True, parallel=True)
def sample_bayes_drawer_envelope_legacy(out_xyz, t, kick, rms):
    """Bridge & Outro (160.80-174.81s): Wooden drawer & wax-sealed envelope rising into stars."""
    n = out_xyz.shape[0]
    float_lift = 0.15 * math.sin(t * 1.1)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 4
            if part == 0 or part == 1:
                # Open Wooden Drawer Box Outline below
                wall = idx_s % 5
                if wall == 0:
                    lx, ly, lz = (sd - 0.5) * 2.1, -0.25, (sd2 - 0.5) * 1.1
                elif wall < 3:
                    sgn = -1.0 if wall == 1 else 1.0
                    lx, ly, lz = sgn * 1.05, -0.25 + sd * 0.34, (sd2 - 0.5) * 1.1
                else:
                    sgn = -1.0 if wall == 3 else 1.0
                    lx, ly, lz = (sd - 0.5) * 2.1, -0.25 + sd2 * 0.34, sgn * 0.55
                out_xyz[i, 0] = lx
                out_xyz[i, 1] = ly
                out_xyz[i, 2] = lz + (sd3 - 0.5) * 0.03
            elif part == 2:
                # Floating Wax-Sealed Manuscript Envelope rising gently above Drawer
                ex = (sd - 0.5) * 1.45
                ey = 0.45 + (sd2 - 0.5) * 0.90 + float_lift
                ez = 0.18 + 0.15 * ex + (sd3 - 0.5) * 0.04
                # Diagonal V-flap crease across top half + center wax seal disc
                if ey > 0.45 + float_lift and abs(abs(ex) * 0.55 - (0.90 + float_lift - ey)) < 0.04:
                    ez += 0.05
                if ex * ex + (ey - (0.45 + float_lift)) ** 2 < 0.032:
                    ez += 0.08
                out_xyz[i, 0] = ex
                out_xyz[i, 1] = ey
                out_xyz[i, 2] = ez
            else:
                # Ascending Spark Trail drifting skyward into Infinity
                u = sd
                ang = sd2 * 6.2831853 + t * 0.9
                r = 0.25 + 1.45 * u
                out_xyz[i, 0] = math.cos(ang) * r
                out_xyz[i, 1] = 0.45 + u * 1.35 + (sd3 - 0.5) * 0.18
                out_xyz[i, 2] = math.sin(ang) * r * 0.55
