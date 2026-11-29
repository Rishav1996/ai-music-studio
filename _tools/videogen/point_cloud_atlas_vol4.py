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


@njit(fastmath=True, parallel=True)
def sample_ambient_only(out_xyz, t, kick, rms):
    """Opening cosmic stardust field before Slot 1 coalesces."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)


# ==============================================================================
# EXPANDED 22 VOLUMETRIC 3D SCULPTURES (30 TOTAL IN SCULPTURE_SAMPLERS)
# ==============================================================================

@njit(fastmath=True, parallel=True)
def sample_open_treatise_book(out_xyz, t, kick, rms):
    """Open Mathematical Treatise with curved spine & gently fluttering parchment leaves."""
    n = out_xyz.shape[0]
    flutter = 0.06 * kick + 0.03 * math.sin(t * 2.5)
    pitch = 0.44
    cp, sp = math.cos(pitch), math.sin(pitch)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            u = (sd - 0.5) * 2.0
            au = abs(u)
            v = (sd2 - 0.5) * 1.65
            lx = u * 1.55
            ly = 0.36 * math.sin(min(1.0, au * 0.96) * 3.14159265) + 0.06 * au + flutter * (au * au) * math.cos(v * 2.0)
            # Subtle thick block shadow & crisp inner spine lines
            if (i - N_AMBIENT) % 5 == 0:
                ly -= sd3 * 0.16
            else:
                ly += (sd3 - 0.5) * 0.03
            lz = v
            out_xyz[i, 0] = lx
            out_xyz[i, 1] = ly * cp - lz * sp + 0.36
            out_xyz[i, 2] = ly * sp + lz * cp + 0.12


@njit(fastmath=True, parallel=True)
def sample_compass_navigation_star(out_xyz, t, kick, rms):
    """Four-Point Navigation Star stepped rotationally with graduated azimuth ring."""
    n = out_xyz.shape[0]
    rot_y = t * 0.35 + 0.06 * kick
    cr, sr = math.cos(rot_y), math.sin(rot_y)
    pitch = 0.48
    cp, sp = math.cos(pitch), math.sin(pitch)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 5 == 0:
                # Outer Azimuthal Compass Ring
                phi = sd * 6.2831853
                rad = 1.48 + (sd2 - 0.5) * 0.07
                lx = rad * math.cos(phi)
                lz = rad * math.sin(phi)
                ly = (sd3 - 0.5) * 0.05
            else:
                phi = sd * 6.2831853
                card = (0.5 + 0.5 * math.cos(4.0 * phi)) ** 3.2
                r_frac = math.sqrt(sd2)
                rad = r_frac * (0.28 + 1.15 * card) * (1.0 + 0.08 * kick)
                lx = rad * math.cos(phi)
                lz = rad * math.sin(phi)
                ly = 0.35 * (1.0 - r_frac) + (sd3 - 0.5) * 0.04
            rx = lx * cr + lz * sr
            rz = -lx * sr + lz * cr
            out_xyz[i, 0] = rx
            out_xyz[i, 1] = ly * cp - rz * sp + 0.45
            out_xyz[i, 2] = ly * sp + rz * cp + 0.10


@njit(fastmath=True, parallel=True)
def sample_hourglass_pendulum(out_xyz, t, kick, rms):
    """Hyperbolic Hourglass with trickling sand & rhythmic bottom pendulum."""
    n = out_xyz.shape[0]
    pend_ang = 0.38 * math.sin(t * 2.1)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 5
            if part < 3:
                # Upper & Lower Hyperbolic Cones
                v = (sd - 0.5) * 2.0
                ang = sd2 * 6.2831853
                waist = 0.06 + 0.72 * (abs(v) ** 1.15)
                rad = waist * (0.94 + 0.06 * sd3)
                out_xyz[i, 0] = rad * math.cos(ang)
                out_xyz[i, 1] = 0.52 + v * 0.68
                out_xyz[i, 2] = rad * math.sin(ang)
            elif part == 3:
                # Fine Golden Sand Stream through Waist
                u = sd
                ang = sd2 * 6.2831853
                r = 0.03 * math.sqrt(sd3)
                out_xyz[i, 0] = r * math.cos(ang)
                out_xyz[i, 1] = -0.10 + u * 0.85
                out_xyz[i, 2] = r * math.sin(ang)
            else:
                # Swinging Pendulum Arm & Bob
                p_len = 0.75
                sx = math.sin(pend_ang)
                cy = math.cos(pend_ang)
                if sd < 0.35:
                    u = sd / 0.35
                    out_xyz[i, 0] = sx * (p_len * u) + (sd2 - 0.5) * 0.02
                    out_xyz[i, 1] = 0.52 - cy * (p_len * u)
                    out_xyz[i, 2] = 0.16 + (sd3 - 0.5) * 0.02
                else:
                    ang = sd2 * 6.2831853
                    r_b = 0.14 * math.sqrt(sd3) * (1.0 + 0.10 * kick)
                    out_xyz[i, 0] = sx * p_len + r_b * math.cos(ang)
                    out_xyz[i, 1] = 0.52 - cy * p_len + r_b * math.sin(ang)
                    out_xyz[i, 2] = 0.16


@njit(fastmath=True, parallel=True)
def sample_celestial_telescope(out_xyz, t, kick, rms):
    """Stepped brass observatory telescope pointing into orbital planetary rings."""
    n = out_xyz.shape[0]
    tilt = 0.52
    ct, st = math.cos(tilt), math.sin(tilt)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 4 < 2:
                # 3-Stage Stepped Cylindrical Barrel
                u = sd
                stage = math.floor(u * 3.0) / 3.0
                rad = (0.14 + 0.22 * stage) * (0.94 + 0.06 * sd3)
                ang = sd2 * 6.2831853
                lx = -0.85 + u * 1.95
                ly = rad * math.sin(ang)
                lz = rad * math.cos(ang)
                out_xyz[i, 0] = lx * ct - ly * st - 0.15
                out_xyz[i, 1] = 0.35 + lx * st + ly * ct
                out_xyz[i, 2] = lz
            elif idx_s % 4 == 2:
                # Tripod Support Legs
                leg = idx_s % 2
                sgn = -1.0 if leg == 0 else 1.0
                u = sd
                out_xyz[i, 0] = -0.25 + sgn * 0.42 * u + (sd2 - 0.5) * 0.03
                out_xyz[i, 1] = 0.28 - u * 0.52
                out_xyz[i, 2] = (u - 0.5) * 0.30 + (sd3 - 0.5) * 0.03
            else:
                # Orbital Rings Floating Above Objective Rim
                ring = idx_s % 3
                ang = sd * 6.2831853 + t * (0.6 + 0.25 * ring)
                r_orb = 0.38 + 0.24 * ring + 0.06 * kick
                out_xyz[i, 0] = 0.72 + math.cos(ang) * r_orb
                out_xyz[i, 1] = 0.78 + math.sin(ang) * r_orb * 0.42 + (sd2 - 0.5) * 0.03
                out_xyz[i, 2] = math.sin(ang) * r_orb * 0.65 + (sd3 - 0.5) * 0.03


@njit(fastmath=True, parallel=True)
def sample_revolving_globe(out_xyz, t, kick, rms):
    """Rotating point-cloud Earth globe with latitude bands & great-circle transit chords."""
    n = out_xyz.shape[0]
    rot = t * 0.45
    cr, sr = math.cos(rot), math.sin(rot)
    rad_g = 0.88 + 0.06 * kick
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 5 < 3:
                # Textured Geographic Latitude & Meridian Sphere
                phi = (sd - 0.5) * 3.14159265
                theta = sd2 * 6.2831853
                # Emphasize latitude/longitude grid ribs subtly
                grid_pulse = 1.0 + 0.04 * (math.sin(phi * 10.0) * math.cos(theta * 12.0))
                r = rad_g * grid_pulse * (0.97 + 0.03 * sd3)
                lx = r * math.cos(phi) * math.cos(theta)
                ly = r * math.sin(phi)
                lz = r * math.cos(phi) * math.sin(theta)
                out_xyz[i, 0] = lx * cr + lz * sr
                out_xyz[i, 1] = 0.42 + ly
                out_xyz[i, 2] = -lx * sr + lz * cr
            else:
                # Great-Circle Orbital Satellite Rings
                ring = idx_s % 2
                ang = sd * 6.2831853 + t * 1.1
                r_o = rad_g * (1.22 + 0.16 * ring)
                ox = r_o * math.cos(ang)
                oy = r_o * math.sin(ang) * (0.35 if ring == 0 else -0.45)
                oz = r_o * math.sin(ang) * 0.85
                out_xyz[i, 0] = ox + (sd2 - 0.5) * 0.025
                out_xyz[i, 1] = 0.42 + oy
                out_xyz[i, 2] = oz + (sd3 - 0.5) * 0.025


@njit(fastmath=True, parallel=True)
def sample_sacred_mandala(out_xyz, t, kick, rms):
    """9-Pillar Symmetry Mandala connected by geometric harmonic chords."""
    n = out_xyz.shape[0]
    rot = t * 0.25
    cr, sr = math.cos(rot), math.sin(rot)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 3 == 0:
                # 9 Symmetrical Monolith Pillars
                k = idx_s % 9
                ang_k = k * 0.6981317 + rot
                cx = 1.12 * math.cos(ang_k)
                cz = 1.12 * math.sin(ang_k)
                a_loc = sd * 6.2831853
                r_loc = 0.07 * math.sqrt(sd2)
                out_xyz[i, 0] = cx + r_loc * math.cos(a_loc)
                out_xyz[i, 1] = -0.18 + sd3 * (1.02 + 0.16 * kick)
                out_xyz[i, 2] = cz + r_loc * math.sin(a_loc)
            else:
                # Inter-Node Polygonal Harmonic Chords & Central Jewel
                k1 = idx_s % 9
                k2 = (k1 + 2 + (idx_s % 3)) % 9
                a1 = k1 * 0.6981317 + rot
                a2 = k2 * 0.6981317 + rot
                u = sd
                x = (1.12 * math.cos(a1)) * (1.0 - u) + (1.12 * math.cos(a2)) * u
                z = (1.12 * math.sin(a1)) * (1.0 - u) + (1.12 * math.sin(a2)) * u
                out_xyz[i, 0] = x + (sd2 - 0.5) * 0.03
                out_xyz[i, 1] = 0.35 + 0.32 * math.sin(u * 3.14159265) + (sd3 - 0.5) * 0.03
                out_xyz[i, 2] = z


@njit(fastmath=True, parallel=True)
def sample_scatter_regression_cloud(out_xyz, t, kick, rms):
    """Bivariate Gaussian Scatter Cloud threaded by glowing least-squares fit line."""
    n = out_xyz.shape[0]
    r_corr = 0.62
    rot = 0.18 * math.sin(t * 0.6)
    cr, sr = math.cos(rot), math.sin(rot)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 4 == 0:
                # Dense Best-Fit Linear Regression Axis
                lx = (sd - 0.5) * 3.1
                ly = 0.38 + 0.48 * lx + (sd2 - 0.5) * 0.045
                lz = (sd3 - 0.5) * 0.045
            else:
                u1 = max(1e-7, sd)
                u2 = sd2
                z0 = math.sqrt(-2.0 * math.log(u1)) * math.cos(6.2831853 * u2)
                z1 = math.sqrt(-2.0 * math.log(u1)) * math.sin(6.2831853 * u2)
                lx = max(-1.9, min(1.9, z0 * 0.68))
                ly = 0.38 + max(-0.75, min(0.95, (r_corr * z0 + math.sqrt(1.0 - r_corr * r_corr) * z1) * 0.56))
                lz = (sd3 - 0.5) * (0.35 + 0.15 * kick)
            out_xyz[i, 0] = lx * cr + lz * sr
            out_xyz[i, 1] = ly
            out_xyz[i, 2] = -lx * sr + lz * cr


@njit(fastmath=True, parallel=True)
def sample_sigmoid_ribbon(out_xyz, t, kick, rms):
    """Continuous 3D Logistic S-Curve Bounded Between Floor 0 and Ceiling 1 Planes."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 5 < 3:
                # Bold 3D Sigmoid S-Curve Surface Ribbon
                x = (sd - 0.5) * 3.4
                s_val = 1.0 / (1.0 + math.exp(-3.2 * x))
                z = (sd2 - 0.5) * 0.72
                pulse = 0.05 * kick * math.sin(x * 3.0 - t * 4.0)
                out_xyz[i, 0] = x
                out_xyz[i, 1] = -0.14 + s_val * 1.18 + pulse + (sd3 - 0.5) * 0.04
                out_xyz[i, 2] = z
            else:
                # Floor y=0 and Ceiling y=1 Bounds Frames
                is_top = idx_s % 2 == 0
                x = (sd - 0.5) * 3.4
                z = (sd2 - 0.5) * 0.85
                out_xyz[i, 0] = x
                out_xyz[i, 1] = (1.04 if is_top else -0.14) + (sd3 - 0.5) * 0.02
                out_xyz[i, 2] = z


@njit(fastmath=True, parallel=True)
def sample_response_saddle(out_xyz, t, kick, rms):
    """Hyperbolic Paraboloid Saddle Surface with Concentric Topographic Contour Rings."""
    n = out_xyz.shape[0]
    rot = t * 0.35
    cr, sr = math.cos(rot), math.sin(rot)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            lx = (sd - 0.5) * 2.5
            lz = (sd2 - 0.5) * 2.1
            ly = 0.36 + (0.28 + 0.08 * kick) * (lx * lx * 0.45 - lz * lz * 0.45) + (sd3 - 0.5) * 0.03
            out_xyz[i, 0] = lx * cr + lz * sr
            out_xyz[i, 1] = max(-0.22, min(1.30, ly))
            out_xyz[i, 2] = -lx * sr + lz * cr


@njit(fastmath=True, parallel=True)
def sample_confusion_cube(out_xyz, t, kick, rms):
    """2x2 Volumetric Classifier Quadrants Split by Oscillating Cutoff Threshold Plane."""
    n = out_xyz.shape[0]
    cut_x = 0.22 * math.sin(t * 1.4)
    rot = 0.28 + 0.15 * math.sin(t * 0.5)
    cr, sr = math.cos(rot), math.sin(rot)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 5 == 0:
                # Vertical Threshold Plane
                lx = cut_x + (sd3 - 0.5) * 0.03
                ly = 0.38 + (sd - 0.5) * 1.35
                lz = (sd2 - 0.5) * 1.35
            else:
                q = idx_s % 4
                qx = -0.62 if (q % 2 == 0) else 0.62
                qy = 0.78 if (q < 2) else 0.02
                sz = 0.44 * (1.0 + 0.06 * kick)
                lx = qx + (sd - 0.5) * sz
                ly = qy + (sd2 - 0.5) * sz
                lz = (sd3 - 0.5) * sz
            out_xyz[i, 0] = lx * cr + lz * sr
            out_xyz[i, 1] = ly
            out_xyz[i, 2] = -lx * sr + lz * cr


@njit(fastmath=True, parallel=True)
def sample_coxcomb_rose(out_xyz, t, kick, rms):
    """12 Polar Monthly Rose Wedges with Radius Proportional to Sqrt Rate."""
    n = out_xyz.shape[0]
    pitch = 0.56
    cp, sp = math.cos(pitch), math.sin(pitch)
    rot = t * 0.25
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            m = idx_s % 12
            r_max = (0.48 + 0.96 * (0.5 + 0.5 * math.sin(m * 1.15 + 0.4))) * (1.0 + 0.08 * kick)
            ang = rot + (m + 0.06 + 0.88 * sd) * 0.5235988
            r = r_max * math.sqrt(sd2)
            lx = r * math.cos(ang)
            lz = r * math.sin(ang)
            ly = (sd3 - 0.5) * 0.04 + 0.03 * math.sin(r * 3.0)
            out_xyz[i, 0] = lx
            out_xyz[i, 1] = ly * cp - lz * sp + 0.42
            out_xyz[i, 2] = ly * sp + lz * cp + 0.10


@njit(fastmath=True, parallel=True)
def sample_biplane_vortices(out_xyz, t, kick, rms):
    """Double-Wing Biplane with Spinning Propeller & Helical Trailing Wingtip Vortices."""
    n = out_xyz.shape[0]
    roll = math.sin(t * 1.5) * 0.16
    cr, sr = math.cos(roll), math.sin(roll)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 5
            if part == 0:
                wx = (sd - 0.5) * 3.1
                wz = (sd2 - 0.5) * 0.56 + 0.10
                wy = 0.62 - ((wz - 0.10) ** 2) * 0.55 + (sd3 - 0.5) * 0.04
            elif part == 1:
                wx = (sd - 0.5) * 2.7
                wz = (sd2 - 0.5) * 0.50 + 0.10
                wy = 0.12 - ((wz - 0.10) ** 2) * 0.45 + (sd3 - 0.5) * 0.04
            elif part == 2:
                fz = -1.25 + sd * 2.2
                ang = sd2 * 6.2831853
                frad = 0.22 * (1.0 - max(0.0, -fz - 0.2) * 0.45) * math.sqrt(sd3)
                wx = frad * math.cos(ang)
                wy = 0.34 + frad * math.sin(ang)
                wz = fz
            elif part == 3:
                ang = sd * 6.2831853 + t * 26.0
                r_p = 0.46 * math.sqrt(sd2)
                wx = r_p * math.cos(ang)
                wy = 0.34 + r_p * math.sin(ang)
                wz = 0.96 + (sd3 - 0.5) * 0.03
            else:
                sgn = -1.0 if (idx_s % 2 == 0) else 1.0
                u = sd
                vz = 0.10 - u * 2.2
                ang = 4.2 * vz - t * 9.0 + sd2 * 0.6
                rv = 0.07 + 0.24 * u * (1.0 + 0.2 * kick)
                wx = sgn * 1.50 + math.cos(ang) * rv
                wy = 0.58 + math.sin(ang) * rv
                wz = vz + (sd3 - 0.5) * 0.04
            rx = wx * cr - (wy - 0.36) * sr
            ry = 0.36 + wx * sr + (wy - 0.36) * cr
            out_xyz[i, 0] = rx
            out_xyz[i, 1] = ry
            out_xyz[i, 2] = wz


@njit(fastmath=True, parallel=True)
def sample_anatomical_lungs(out_xyz, t, kick, rms):
    """Trachea Column & Twin Bronchial Lobes Expanding with Vocal RMS Breath."""
    n = out_xyz.shape[0]
    scale = 1.0 + 0.12 * math.sin(t * 3.4) + 0.22 * rms + 0.08 * kick
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 5
            if part == 0:
                ang = sd * 6.2831853
                rad = 0.11 * (0.75 + 0.25 * sd2)
                out_xyz[i, 0] = rad * math.cos(ang)
                out_xyz[i, 1] = 0.45 + sd3 * 0.72
                out_xyz[i, 2] = rad * math.sin(ang)
            else:
                sgn = -1.0 if part <= 2 else 1.0
                phi = (sd - 0.5) * 3.14159265
                th = sd2 * 6.2831853
                rib = 1.0 + 0.07 * math.sin(phi * 11.0)
                r_core = (0.35 + 0.65 * (sd3 ** 0.333)) * scale * rib
                out_xyz[i, 0] = sgn * 0.56 + 0.48 * r_core * math.cos(phi) * math.cos(th)
                out_xyz[i, 1] = 0.26 + 0.68 * r_core * math.sin(phi)
                out_xyz[i, 2] = 0.38 * r_core * math.cos(phi) * math.sin(th)


@njit(fastmath=True, parallel=True)
def sample_rolling_dice_cards(out_xyz, t, kick, rms):
    """Three Spinning Monte Carlo Dice Cubes Above Floating Probability Cards."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 3 < 2:
                d_idx = idx_s % 3
                cx = -1.05 + d_idx * 1.05
                cy = 0.62 + 0.14 * math.sin(t * 2.4 + d_idx * 1.5) + 0.08 * kick
                ang = t * (1.2 + 0.4 * d_idx) + d_idx
                ca, sa = math.cos(ang), math.sin(ang)
                s = 0.42
                lx = (sd - 0.5) * s
                ly = (sd2 - 0.5) * s
                lz = (sd3 - 0.5) * s
                out_xyz[i, 0] = cx + lx * ca - lz * sa
                out_xyz[i, 1] = cy + ly * ca + (lx * sa + lz * ca) * 0.35
                out_xyz[i, 2] = lx * sa + lz * ca
            else:
                c_i = idx_s % 4
                cx = -1.20 + c_i * 0.80
                out_xyz[i, 0] = cx + (sd - 0.5) * 0.56
                out_xyz[i, 1] = -0.10 + (sd2 - 0.5) * 0.10
                out_xyz[i, 2] = (sd3 - 0.5) * 0.72


@njit(fastmath=True, parallel=True)
def sample_beacon_lighthouse(out_xyz, t, kick, rms):
    """Tapered Cylindrical Beacon Tower Sweeping Horizontal Spotlight Cones."""
    n = out_xyz.shape[0]
    sweep = t * 1.65
    cs, ss = math.cos(sweep), math.sin(sweep)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 5 < 3:
                # Tapered Tower & Prismatic Top Lantern
                u = sd
                ang = sd2 * 6.2831853
                is_top = u > 0.78
                rad = (0.36 * (1.0 - 0.52 * u) + (0.06 if is_top else 0.0)) * (0.90 + 0.10 * sd3)
                out_xyz[i, 0] = rad * math.cos(ang)
                out_xyz[i, 1] = -0.25 + u * 1.38
                out_xyz[i, 2] = rad * math.sin(ang)
            else:
                # Twin Opposite Rotating Beacon Light Cones
                sgn = -1.0 if idx_s % 2 == 0 else 1.0
                dist = 0.22 + sd * 1.65
                cone_r = 0.05 + dist * (0.28 + 0.10 * kick) * math.sqrt(sd2)
                phi = sd3 * 6.2831853
                lx = sgn * dist
                ly = 0.94 + cone_r * math.sin(phi)
                lz = cone_r * math.cos(phi)
                out_xyz[i, 0] = lx * cs - lz * ss
                out_xyz[i, 1] = ly
                out_xyz[i, 2] = lx * ss + lz * cs


@njit(fastmath=True, parallel=True)
def sample_resonant_chime_bell(out_xyz, t, kick, rms):
    """Flared Acoustic Chime Bell Radiating Spherical Beat Shockwave Ripples."""
    n = out_xyz.shape[0]
    swing = 0.14 * math.sin(t * 2.8)
    cs, ss = math.cos(swing), math.sin(swing)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 4 < 3:
                u = sd
                ang = sd2 * 6.2831853
                rad = (0.68 - 0.52 * (u ** 1.3)) * (0.92 + 0.08 * sd3)
                lx = rad * math.cos(ang)
                ly = -u * 0.95
                lz = rad * math.sin(ang)
                out_xyz[i, 0] = lx * cs - ly * ss
                out_xyz[i, 1] = 1.05 + lx * ss + ly * cs
                out_xyz[i, 2] = lz
            else:
                # Expanding Concentric Sound Ripples
                ring = idx_s % 3
                ang = sd * 6.2831853
                r_rip = (0.65 + 0.38 * ring + 0.18 * ((t * 2.5) % 1.0)) * (1.0 + 0.10 * kick)
                out_xyz[i, 0] = r_rip * math.cos(ang) + (sd2 - 0.5) * 0.03
                out_xyz[i, 1] = 0.05 + (sd3 - 0.5) * 0.04 - ring * 0.08
                out_xyz[i, 2] = r_rip * math.sin(ang) * 0.55


@njit(fastmath=True, parallel=True)
def sample_ascending_staircase(out_xyz, t, kick, rms):
    """5-Tier Cantilever Geometric Staircase Ascending Left-to-Right."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            step = idx_s % 5
            frac = step / 4.0
            cx = -1.25 + step * 0.62
            cy = -0.10 + frac * 1.08 + 0.06 * kick * frac
            lx = cx + (sd - 0.5) * 0.56
            ly = cy + (sd2 - 0.5) * 0.12
            lz = (sd3 - 0.5) * 0.72
            out_xyz[i, 0] = lx
            out_xyz[i, 1] = ly
            out_xyz[i, 2] = lz


@njit(fastmath=True, parallel=True)
def sample_arched_bridge(out_xyz, t, kick, rms):
    """Parabolic Suspension Span Anchored by Twin Piers Over Flowing Stream."""
    n = out_xyz.shape[0]
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            part = idx_s % 5
            if part == 0:
                # Parabolic Main Catenary Cables
                x = (sd - 0.5) * 3.4
                sgn_z = -1.0 if idx_s % 2 == 0 else 1.0
                cable_y = 0.28 + 0.72 * ((abs(x) / 1.7) ** 1.8) + 0.05 * kick
                out_xyz[i, 0] = x
                out_xyz[i, 1] = cable_y + (sd2 - 0.5) * 0.04
                out_xyz[i, 2] = sgn_z * 0.36 + (sd3 - 0.5) * 0.03
            elif part == 1:
                # Twin Vertical Stone Tower Piers
                sgn = -1.0 if idx_s % 2 == 0 else 1.0
                out_xyz[i, 0] = sgn * 1.15 + (sd - 0.5) * 0.14
                out_xyz[i, 1] = -0.22 + sd2 * 1.32
                out_xyz[i, 2] = (sd3 - 0.5) * 0.80
            elif part == 2:
                # Roadway Truss Deck
                out_xyz[i, 0] = (sd - 0.5) * 3.5
                out_xyz[i, 1] = 0.16 + 0.08 * math.cos((sd - 0.5) * 3.14159) + (sd2 - 0.5) * 0.05
                out_xyz[i, 2] = (sd3 - 0.5) * 0.72
            else:
                # Vertical Suspender Cables & Flowing Current Below
                if sd2 < 0.6:
                    c_i = idx_s % 9
                    x = -1.35 + c_i * 0.34
                    cable_y = 0.28 + 0.72 * ((abs(x) / 1.7) ** 1.8)
                    out_xyz[i, 0] = x + (sd - 0.5) * 0.02
                    out_xyz[i, 1] = 0.16 + (sd2 / 0.6) * max(0.05, cable_y - 0.16)
                    out_xyz[i, 2] = (sd3 - 0.5) * 0.72
                else:
                    x = (sd - 0.5) * 3.5
                    out_xyz[i, 0] = x
                    out_xyz[i, 1] = -0.20 + 0.06 * math.sin(x * 3.0 - t * 3.2)
                    out_xyz[i, 2] = (sd3 - 0.5) * 0.85


@njit(fastmath=True, parallel=True)
def sample_blooming_lotus(out_xyz, t, kick, rms):
    """8-Petal Radial Blooming Lotus Above Quiet Water Ripples."""
    n = out_xyz.shape[0]
    bloom = 0.88 + 0.14 * math.sin(t * 1.4) + 0.12 * kick
    pitch = 0.44
    cp, sp = math.cos(pitch), math.sin(pitch)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 6 == 0:
                ang = sd * 6.2831853
                r = 0.75 + 0.85 * sd2
                out_xyz[i, 0] = r * math.cos(ang)
                out_xyz[i, 1] = -0.18 + 0.03 * math.sin(r * 6.0 - t * 3.0)
                out_xyz[i, 2] = r * math.sin(ang) * 0.65 + (sd3 - 0.5) * 0.03
            else:
                phi = sd * 6.2831853
                r_f = math.sqrt(sd2)
                petals = 0.5 + 0.5 * math.cos(4.0 * phi)
                rad = r_f * (0.45 + 0.82 * petals) * bloom
                lx = rad * math.cos(phi)
                lz = rad * math.sin(phi)
                ly = 0.92 * (r_f ** 1.35) * (0.35 + 0.65 * petals) + (sd3 - 0.5) * 0.04
                out_xyz[i, 0] = lx
                out_xyz[i, 1] = ly * cp - lz * sp + 0.25
                out_xyz[i, 2] = ly * sp + lz * cp + 0.10


@njit(fastmath=True, parallel=True)
def sample_geodesic_prism(out_xyz, t, kick, rms):
    """Equilateral Triangular Prism Splitting an Incoming Light Beam into 5 Fanned Rays."""
    n = out_xyz.shape[0]
    rot_y = 0.35 + 0.15 * math.sin(t * 0.7)
    cr, sr = math.cos(rot_y), math.sin(rot_y)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 4 < 2:
                # Equilateral Prism Body (Triangular Cross-Section)
                u = sd
                v = sd2
                if u + v > 1.0:
                    u = 1.0 - u
                    v = 1.0 - v
                p_x = (u - v) * 0.72
                p_y = (1.0 - u - v) * 1.15 - 0.12
                p_z = (sd3 - 0.5) * 0.85
                out_xyz[i, 0] = p_x * cr + p_z * sr
                out_xyz[i, 1] = p_y
                out_xyz[i, 2] = -p_x * sr + p_z * cr
            elif idx_s % 4 == 2:
                # Incoming Collimated Incident Ray from Left
                u = sd
                out_xyz[i, 0] = -1.95 + u * 1.65
                out_xyz[i, 1] = 0.34 + 0.12 * u + (sd2 - 0.5) * 0.045
                out_xyz[i, 2] = (sd3 - 0.5) * 0.045
            else:
                # 5 Dispersed Outgoing Spectral Rays Fanning Rightward
                ray_k = idx_s % 5
                slope = -0.34 + ray_k * 0.17 + 0.04 * kick * (ray_k - 2)
                u = sd
                out_xyz[i, 0] = 0.18 + u * 1.85
                out_xyz[i, 1] = 0.44 + slope * (u * 1.85) + (sd2 - 0.5) * 0.035
                out_xyz[i, 2] = (sd3 - 0.5) * 0.05


@njit(fastmath=True, parallel=True)
def sample_rising_horizon_sun(out_xyz, t, kick, rms):
    """Rising Semi-Circular Geometric Sunburst Above Calm Sinusoidal Horizon Line."""
    n = out_xyz.shape[0]
    sun_r = 0.88 + 0.14 * kick + 0.06 * math.sin(t * 2.0)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 4 == 0:
                # Calm Sinusoidal Horizon Band
                x = (sd - 0.5) * 3.8
                out_xyz[i, 0] = x
                out_xyz[i, 1] = -0.18 + 0.035 * math.sin(x * 3.2 - t * 2.0) + (sd2 - 0.5) * 0.03
                out_xyz[i, 2] = (sd3 - 0.5) * 0.70
            elif idx_s % 4 < 3:
                # Radiant Sunrise Disc Corona
                ang = sd * 3.14159265
                r = sun_r * math.sqrt(sd2)
                out_xyz[i, 0] = r * math.cos(ang)
                out_xyz[i, 1] = -0.12 + r * math.sin(ang)
                out_xyz[i, 2] = (sd3 - 0.5) * 0.08
            else:
                # 9 Bursting Sunbeam Rays
                ray = idx_s % 9
                ang = 0.18 + ray * 0.348
                dist = sun_r * 1.05 + sd * (0.72 + 0.25 * kick)
                out_xyz[i, 0] = dist * math.cos(ang) + (sd2 - 0.5) * 0.03
                out_xyz[i, 1] = -0.12 + dist * math.sin(ang)
                out_xyz[i, 2] = (sd3 - 0.5) * 0.05


@njit(fastmath=True, parallel=True)
def sample_quill_manuscript_scroll(out_xyz, t, kick, rms):
    """Unfurling Coiled Parchment Scroll Flanked by a Poised Feathered Quill."""
    n = out_xyz.shape[0]
    float_y = 0.06 * math.sin(t * 1.5)
    for i in prange(n):
        sd, sd2, sd3 = prand3(i)
        if i < N_AMBIENT:
            fill_ambient(out_xyz, i, sd, sd2, sd3, t, kick)
        else:
            idx_s = i - N_AMBIENT
            if idx_s % 4 < 3:
                # Scroll Sheet + Bottom Coiled Cylinder
                v = sd
                if v < 0.28:
                    u_c = v / 0.28
                    ang = u_c * 9.424778
                    rc = 0.16 * (1.0 - 0.35 * u_c)
                    lx = (sd2 - 0.5) * 2.35
                    ly = 0.04 + rc * (1.0 - math.cos(ang))
                    lz = 0.36 + rc * math.sin(ang)
                else:
                    u_s = (v - 0.28) / 0.72
                    lx = (sd2 - 0.5) * 2.35
                    ly = 0.02 + u_s * 1.05 + 0.04 * math.sin(lx * 2.0 + t)
                    lz = 0.36 - u_s * 0.62 + (sd3 - 0.5) * 0.03
                out_xyz[i, 0] = lx
                out_xyz[i, 1] = ly + float_y
                out_xyz[i, 2] = lz
            else:
                # Diagonal Feather Quill Poised Above Right Corner
                u = sd
                spine_x = 0.55 + u * 0.95
                spine_y = 0.22 + u * 1.05 + float_y
                barb_w = 0.22 * math.sin(u * 3.14159265) * (0.75 + 0.25 * abs(math.cos(u * 28.0)))
                out_xyz[i, 0] = spine_x + (sd2 - 0.5) * barb_w
                out_xyz[i, 1] = spine_y + (sd2 - 0.5) * barb_w * 0.45
                out_xyz[i, 2] = 0.22 + (sd3 - 0.5) * 0.06


SCULPTURE_SAMPLERS = {
    "chapel_candle": sample_bayes_chapel_candle,
    "parting_doorway": sample_bayes_doubt_doorway,
    "balance_scales_bell": sample_bayes_prior_posterior_scales,
    "starling_murmuration": sample_bayes_starling_bloom,
    "billiard_table": sample_bayes_billiard_table,
    "likelihood_wave_lattice": sample_bayes_posterior_lattice,
    "iterative_posterior_shells": sample_bayes_iterative_convergence,
    "drawer_sealed_envelope": sample_bayes_drawer_envelope_legacy,
    "open_treatise_book": sample_open_treatise_book,
    "compass_navigation_star": sample_compass_navigation_star,
    "hourglass_pendulum": sample_hourglass_pendulum,
    "celestial_telescope": sample_celestial_telescope,
    "revolving_globe": sample_revolving_globe,
    "sacred_mandala": sample_sacred_mandala,
    "scatter_regression_cloud": sample_scatter_regression_cloud,
    "sigmoid_ribbon": sample_sigmoid_ribbon,
    "response_saddle": sample_response_saddle,
    "confusion_cube": sample_confusion_cube,
    "coxcomb_rose": sample_coxcomb_rose,
    "biplane_vortices": sample_biplane_vortices,
    "anatomical_lungs": sample_anatomical_lungs,
    "rolling_dice_cards": sample_rolling_dice_cards,
    "beacon_lighthouse": sample_beacon_lighthouse,
    "resonant_chime_bell": sample_resonant_chime_bell,
    "ascending_staircase": sample_ascending_staircase,
    "arched_bridge": sample_arched_bridge,
    "blooming_lotus": sample_blooming_lotus,
    "geodesic_prism": sample_geodesic_prism,
    "rising_horizon_sun": sample_rising_horizon_sun,
    "quill_manuscript_scroll": sample_quill_manuscript_scroll,
}
