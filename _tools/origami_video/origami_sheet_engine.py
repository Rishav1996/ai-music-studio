"""Production 30-Shape Continuous Single-Sheet Origami Engine (Lyrics-Only).

Maintains ONE unbroken 24x24 topological square paper sheet (625 vertices, 1,152
triangles) with exact origami diagonal hinges and persistent Crease Memory across
all 30 lexicon silhouettes for full-length 1080p60 music videos and 4K covers.

Strict Lyrics-Only On-Screen Standard:
  Displays ONLY canonical lyrics inside a folded-corner paper ribbon during
  vocal slots (and zero text during pure instrumental slots). Zero scene labels,
  shape names, chapter numbers, or fold sub-captions appear anywhere on screen.
"""

import json
import math
import os
import moderngl
import numpy as np
from PIL import Image, ImageDraw, ImageFont


N_GRID = 24
N_VERT_1D = N_GRID + 1


def clamp(x, lo, hi):
    return lo if x < lo else (hi if x > hi else x)


def smoothstep(e0, e1, x):
    t = clamp((x - e0) / max(1e-6, e1 - e0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def smoothstep_arr(e0, e1, x):
    t = np.clip((x - e0) / max(1e-6, e1 - e0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def whip_ease(x):
    x = clamp(x, 0.0, 1.0)
    return 1.0 - (1.0 - x) ** 4


def rotate_pts_x(pts, angle, pivot=(0.0, 0.0, 0.0)):
    if abs(angle) < 1e-7:
        return pts
    px, py, pz = pivot
    dy = pts[:, 1] - py
    dz = pts[:, 2] - pz
    c, s = math.cos(angle), math.sin(angle)
    out = pts.copy()
    out[:, 1] = py + dy * c - dz * s
    out[:, 2] = pz + dy * s + dz * c
    return out


def rotate_pts_y(pts, angle, pivot=(0.0, 0.0, 0.0)):
    if abs(angle) < 1e-7:
        return pts
    px, py, pz = pivot
    dx = pts[:, 0] - px
    dz = pts[:, 2] - pz
    c, s = math.cos(angle), math.sin(angle)
    out = pts.copy()
    out[:, 0] = px + dx * c + dz * s
    out[:, 2] = pz - dx * s + dz * c
    return out


def rotate_pts_z(pts, angle, pivot=(0.0, 0.0, 0.0)):
    if abs(angle) < 1e-7:
        return pts
    px, py, pz = pivot
    dx = pts[:, 0] - px
    dy = pts[:, 1] - py
    c, s = math.cos(angle), math.sin(angle)
    out = pts.copy()
    out[:, 0] = px + dx * c - dy * s
    out[:, 1] = py + dx * s + dy * c
    return out


def make_perspective(fov_deg, aspect, near, far):
    f = 1.0 / math.tan(math.radians(fov_deg) / 2.0)
    m = np.zeros((4, 4), dtype=np.float32)
    m[0, 0] = f / aspect
    m[1, 1] = f
    m[2, 2] = (far + near) / (near - far)
    m[2, 3] = (2.0 * far * near) / (near - far)
    m[3, 2] = -1.0
    return m


def make_ortho(left, right, bottom, top, near, far):
    m = np.eye(4, dtype=np.float32)
    m[0, 0] = 2.0 / (right - left)
    m[1, 1] = 2.0 / (top - bottom)
    m[2, 2] = -2.0 / (far - near)
    m[0, 3] = -(right + left) / (right - left)
    m[1, 3] = -(top + bottom) / (top - bottom)
    m[2, 3] = -(far + near) / (far - near)
    return m


def make_lookat(eye, target, up):
    f = target - eye
    f = f / max(1e-6, float(np.linalg.norm(f)))
    s = np.cross(f, up)
    sn = float(np.linalg.norm(s))
    s = np.array([1.0, 0.0, 0.0], dtype=np.float32) if sn < 1e-6 else (s / sn)
    u = np.cross(s, f)
    m = np.eye(4, dtype=np.float32)
    m[0, :3], m[1, :3], m[2, :3] = s, u, -f
    m[:3, 3] = -m[:3, :3] @ eye
    return m


def camera_basis(eye, target, dutch=0.0, fov_deg=44.0, width=1920, height=1080):
    eye = np.asarray(eye, dtype=np.float32)
    target = np.asarray(target, dtype=np.float32)
    fwd = target - eye
    fwd = fwd / max(1e-6, float(np.linalg.norm(fwd)))
    world_up = np.array([0.0, 1.0, 0.0], dtype=np.float32)
    right = np.cross(fwd, world_up)
    rn = float(np.linalg.norm(right))
    right = np.array([1.0, 0.0, 0.0], dtype=np.float32) if rn < 1e-4 else (right / rn)
    up_base = np.cross(right, fwd)
    up_r = up_base * math.cos(dutch) + right * math.sin(dutch)
    view = make_lookat(eye, target, up_r)
    persp = make_perspective(fov_deg, width / height, 0.1, 60.0)
    mvp = (persp @ view).T.astype(np.float32)
    return eye, fwd, mvp


class ContinuousOrigamiSheet:
    """One unbroken 24x24 square sheet with exact origami diagonals and Crease Memory."""

    def __init__(self, n=N_GRID):
        self.n = n
        self.nv = n + 1
        u_1d = np.linspace(-1.0, 1.0, self.nv, dtype=np.float32)
        v_1d = np.linspace(-1.0, 1.0, self.nv, dtype=np.float32)
        uu, vv = np.meshgrid(u_1d, v_1d, indexing="xy")
        self.U = uu.reshape(-1)
        self.V = vv.reshape(-1)
        self.UV_norm = np.stack([(self.U + 1.0) * 0.5, (self.V + 1.0) * 0.5], axis=1).astype(np.float32)

        tris = []
        for j in range(n):
            for i in range(n):
                u_mid = 0.5 * (u_1d[i] + u_1d[i + 1])
                v_mid = 0.5 * (v_1d[j] + v_1d[j + 1])
                v00 = j * self.nv + i
                v10 = j * self.nv + (i + 1)
                v01 = (j + 1) * self.nv + i
                v11 = (j + 1) * self.nv + (i + 1)
                if u_mid * v_mid >= 0.0:
                    tris.append((v00, v10, v01))
                    tris.append((v10, v11, v01))
                else:
                    tris.append((v00, v10, v11))
                    tris.append((v00, v11, v01))

        self.tris = np.asarray(tris, dtype=np.int32)
        self.T = len(self.tris)

        edge_map = {}
        for ti, (a, b, c) in enumerate(self.tris):
            for u, v, opp, slot in [(b, c, a, 0), (c, a, b, 1), (a, b, c, 2)]:
                edge_map.setdefault((min(u, v), max(u, v)), []).append((ti, slot, opp))

        self.adj_tri = np.full((self.T, 3), -1, dtype=np.int32)
        self.adj_opp = np.full((self.T, 3), -1, dtype=np.int32)
        for owners in edge_map.values():
            if len(owners) == 2:
                (t0, s0, o0), (t1, s1, o1) = owners
                self.adj_tri[t0, s0] = t1
                self.adj_opp[t0, s0] = o1
                self.adj_tri[t1, s1] = t0
                self.adj_opp[t1, s1] = o0

        self.crease_memory = np.zeros((self.T, 3), dtype=np.float32)
        bary_one = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]], dtype=np.float32)
        self.tri_bary = np.broadcast_to(bary_one[None, :, :], (self.T, 3, 3)).reshape(-1, 3).copy()
        self.tri_uvs = self.UV_norm[self.tris].reshape(-1, 2).copy()

        S = 22.0
        f_verts = np.array([
            [-S, 0.0, -S], [-S, 0.0, S], [S, 0.0, S],
            [-S, 0.0, -S], [S, 0.0, S], [S, 0.0, -S],
        ], dtype=np.float32)
        f_norms = np.tile(np.array([[0.0, 1.0, 0.0]], dtype=np.float32), (6, 1))
        f_uvs = np.array([[0, 0], [0, 1], [1, 1], [0, 0], [1, 1], [1, 0]], dtype=np.float32)
        f_bary = np.tile(bary_one, (2, 1))
        f_crease = np.zeros((6, 3), dtype=np.float32)
        f_meta = np.tile(np.array([[-1.0, 0.0]], dtype=np.float32), (6, 1))
        self.floor_packed = np.hstack([f_verts, f_norms, f_uvs, f_bary, f_crease, f_meta]).astype(np.float32)

    def reset_memory(self):
        self.crease_memory.fill(0.0)

    def pack_frame(self, pts, glow_weights=None):
        p0 = pts[self.tris[:, 0]]
        p1 = pts[self.tris[:, 1]]
        p2 = pts[self.tris[:, 2]]
        cross = np.cross(p1 - p0, p2 - p0)
        area2 = np.linalg.norm(cross, axis=1, keepdims=True)
        n_tri = cross / np.maximum(1e-7, area2)

        v_norm = np.zeros_like(pts, dtype=np.float32)
        np.add.at(v_norm, self.tris[:, 0], cross)
        np.add.at(v_norm, self.tris[:, 1], cross)
        np.add.at(v_norm, self.tris[:, 2], cross)
        v_norm /= np.maximum(1e-7, np.linalg.norm(v_norm, axis=1, keepdims=True))
        tri_vert_norms = (0.45 * n_tri[:, None, :] + 0.55 * v_norm[self.tris]).astype(np.float32)
        tri_vert_norms /= np.maximum(1e-7, np.linalg.norm(tri_vert_norms, axis=2, keepdims=True))

        crease_edge = np.full((self.T, 3), 2.5, dtype=np.float32)
        for slot in range(3):
            adj = self.adj_tri[:, slot]
            valid = adj >= 0
            if np.any(valid):
                vi = np.where(valid)[0]
                n_a = n_tri[vi]
                n_b = n_tri[adj[vi]]
                dot_n = np.clip(np.sum(n_a * n_b, axis=1), -1.0, 1.0)
                ang = np.arccos(dot_n)
                strength = np.clip(ang / 1.45, 0.0, 1.0)
                mid_e = 0.5 * (pts[self.tris[vi, (slot + 1) % 3]] + pts[self.tris[vi, (slot + 2) % 3]])
                opp_p = pts[self.adj_opp[vi, slot]]
                sgn = np.where(np.sum((opp_p - mid_e) * n_a, axis=1) >= 0.0, -1.0, 1.0)
                crease_edge[vi, slot] = (strength * sgn).astype(np.float32)

        interior = crease_edge < 1.5
        active_abs = np.where(interior, np.abs(crease_edge), 0.0)
        self.crease_memory = np.maximum(self.crease_memory * 0.9996, active_abs)
        mem_scars = np.where(np.abs(crease_edge) > self.crease_memory * 0.34, crease_edge, -self.crease_memory * 0.34)
        eff_edge = np.where(interior, mem_scars, 2.5).astype(np.float32)

        tri_crease = np.broadcast_to(eff_edge[:, None, :], (self.T, 3, 3)).reshape(-1, 3)
        tri_pos = pts[self.tris].reshape(-1, 3)
        tri_norms = tri_vert_norms.reshape(-1, 3)
        g_vert = np.zeros(len(pts), dtype=np.float32) if glow_weights is None else glow_weights.astype(np.float32)
        tri_meta = np.stack([np.zeros(self.T * 3, dtype=np.float32), g_vert[self.tris].reshape(-1)], axis=1)

        sheet_packed = np.hstack([tri_pos, tri_norms, self.tri_uvs, self.tri_bary, tri_crease, tri_meta]).astype(np.float32)
        full = np.vstack([self.floor_packed, sheet_packed]).astype(np.float32)
        return full.tobytes(), len(full)


# ---------------------------------------------------------------------------
# 12 Recognizable Narrative Single-Sheet Origami Morphologies
# ---------------------------------------------------------------------------

def _envelope_flap_fold(U, V, angles_rad):
    x = U * 1.10
    z = V * 1.10
    y = np.full_like(U, 0.05)
    mask = (np.abs(U) + np.abs(V) - 1.0) > 0.001

    def apply_hinge(m, sx, sz, ang, y_layer):
        if not np.any(m):
            return
        d = (sx * U[m] + sz * V[m] - 1.0) * 1.10 / math.sqrt(2.0)
        u_h = U[m] - sx * (sx * U[m] + sz * V[m] - 1.0) * 0.5
        v_h = V[m] - sz * (sx * U[m] + sz * V[m] - 1.0) * 0.5
        ca, sa = math.cos(ang), math.sin(ang)
        rad = -ca * d
        x[m] = u_h * 1.10 + (-sx / math.sqrt(2.0)) * rad
        z[m] = v_h * 1.10 + (-sz / math.sqrt(2.0)) * rad
        y[m] = 0.05 + y_layer + sa * d

    a_bot, a_side, a_top = angles_rad
    apply_hinge(mask & (V < 0) & (U >= 0) & (-V >= U), 1.0, -1.0, a_bot, 0.025)
    apply_hinge(mask & (V < 0) & (U < 0) & (-V >= -U), -1.0, -1.0, a_bot, 0.025)
    apply_hinge(mask & (U >= 0) & (V >= 0) & (U > V), 1.0, 1.0, a_side, 0.060)
    apply_hinge(mask & (U >= 0) & (V < 0) & (U > -V), 1.0, -1.0, a_side, 0.060)
    apply_hinge(mask & (U < 0) & (V >= 0) & (-U > V), -1.0, 1.0, a_side, 0.060)
    apply_hinge(mask & (U < 0) & (V < 0) & (-U > -V), -1.0, -1.0, a_side, 0.060)
    apply_hinge(mask & (V >= 0) & (U >= 0) & (V >= U), 1.0, 1.0, a_top, 0.105)
    apply_hinge(mask & (V >= 0) & (U < 0) & (V >= -U), -1.0, 1.0, a_top, 0.105)
    return np.stack([x, y, z], axis=1).astype(np.float32)


def eval_sealed_envelope(U, V, beat, local_u, rms, beat_phase):
    seal_lift = 0.42 - 0.30 * smoothstep(0.15, 0.85, local_u) + 0.12 * beat * (1.0 - local_u)
    pts = _envelope_flap_fold(U, V, (math.pi - 0.14, math.pi - 0.18, math.pi - clamp(seal_lift, 0.10, 0.78)))
    pts = rotate_pts_y(pts, math.radians(45.0), pivot=(0.0, 0.0, 0.0))
    pts = rotate_pts_x(pts, math.radians(52.0), pivot=(0.0, 0.05, 0.85))
    pts[:, 1] += 0.16 - float(pts[:, 1].min())
    return pts, np.zeros_like(U)


def eval_open_book(U, V, beat, local_u, rms, beat_phase):
    au = np.abs(U)
    x = U * (1.38 + 0.05 * beat)
    z = V * (0.98 - 0.06 * np.cos(au * math.pi * 0.5))
    arch = 0.44 * np.sin(np.minimum(1.0, au * 0.96) * math.pi) + 0.08 * au
    ripple = 0.045 * beat * np.sin(au * math.pi * 2.0 + local_u * 8.0)
    y = 0.08 + arch + ripple * au
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts = rotate_pts_x(pts, math.radians(38.0), pivot=(0.0, 0.10, 0.85))
    pts = rotate_pts_y(pts, math.radians(-8.0 + 16.0 * (local_u - 0.5)), pivot=(0.0, 0.0, 0.0))
    pts[:, 1] += 0.14 - float(pts[:, 1].min())
    return pts, np.zeros_like(U)


def eval_balance_scale_split(U, V, beat, local_u, rms, beat_phase):
    au, av = np.abs(U), np.abs(V)
    is_fulcrum = 1.0 - smoothstep_arr(0.11, 0.21, au)
    is_pan = smoothstep_arr(0.68, 0.80, au)

    y_ped = 0.06 + 1.48 * np.maximum(0.0, 1.0 - au / 0.20) * (1.0 - 0.45 * av)
    y_beam = 1.48 - 0.10 * av
    cup_r = np.clip((au - 0.72) / 0.28, 0.0, 1.0)
    pan_drop = 0.62 * smoothstep_arr(0.66, 0.78, au) + 0.14 * (cup_r * (1.0 - cup_r) * 4.0) * (1.0 - 0.55 * av)
    y_arm = y_beam - pan_drop

    y = is_fulcrum * np.maximum(y_ped, 0.06) + (1.0 - is_fulcrum) * y_arm
    x = U * 1.58
    z_width = 0.11 + 0.56 * is_fulcrum * (1.0 - 0.50 * np.maximum(0.0, y_ped / 1.50)) + 0.60 * is_pan
    z = V * z_width

    weight_dt = local_u - 0.05
    if 0.0 < weight_dt < 0.55:
        tilt_ang = math.radians(-19.0 * math.exp(-weight_dt * 4.2) * math.cos(weight_dt * 16.0) - 8.0 * (1.0 - smoothstep(0.0, 0.22, weight_dt)))
    else:
        tilt_ang = math.radians(-5.0 + 6.0 * smoothstep(0.45, 0.75, local_u))

    beam_w = np.clip((au - 0.15) / 0.08, 0.0, 1.0)
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts_tilted = rotate_pts_z(pts, tilt_ang, pivot=(0.0, 1.48, 0.0))
    pts = beam_w[:, None] * pts_tilted + (1.0 - beam_w[:, None]) * pts

    split_p = smoothstep(0.42, 0.78, local_u)
    if split_p > 0.01:
        spread = (0.22 + 0.08 * beat) * split_p
        sgn_u = np.where(U >= 0.0, 1.0, -1.0)
        center_door = 1.0 - smoothstep_arr(0.06, 0.22, au)
        pts[:, 0] += sgn_u * spread * (0.45 + 0.55 * center_door)
        pts[:, 2] += 0.30 * split_p * center_door * np.where(V >= 0, 1.0, -0.3)

    glow = split_p * (1.0 - smoothstep_arr(0.04, 0.28, au)) * 1.35
    pts[:, 1] = np.maximum(0.05, pts[:, 1])
    return pts, glow


def eval_chapel_doors(U, V, beat, local_u, rms, beat_phase):
    # Tall parted architectural cathedral wings hinged cleanly along u=0
    au = np.abs(U)
    wing_open = math.radians(18.0 + 54.0 * smoothstep(0.10, 0.85, local_u) + 8.0 * beat)
    sgn = np.where(U >= 0.0, 1.0, -1.0)
    # Taper top arch subtly like stone doorway
    h = 0.08 + (V + 1.0) * 0.96 - 0.22 * smoothstep_arr(0.65, 1.0, au) * smoothstep_arr(0.3, 1.0, V)
    hinge_gap = 0.14 + 0.34 * smoothstep(0.10, 0.85, local_u) + 0.08 * beat
    x = sgn * (hinge_gap + au * 1.18 * math.cos(wing_open))
    z = -0.35 + au * 1.18 * math.sin(wing_open)
    pts = np.stack([x, h, z], axis=1).astype(np.float32)
    glow = (1.0 - smoothstep_arr(0.0, 0.28, au)) * (0.45 + 0.65 * smoothstep(0.2, 0.8, local_u))
    return pts, glow


def eval_twin_peaks(U, V, beat, local_u, rms, beat_phase):
    h_old = 1.08 - 0.46 * smoothstep(0.05, 0.85, local_u) + 0.05 * beat
    h_new = 0.88 + 0.72 * smoothstep(0.05, 0.88, local_u) + 0.12 * beat
    p_old = np.exp(-((U + 0.46) / 0.31) ** 2) * h_old
    p_new = np.exp(-((U - 0.38) / 0.35) ** 2) * h_new
    ridge = p_old + p_new + 0.07 * np.cos(U * math.pi * 5.0) * (0.5 + 0.5 * (1.0 - np.abs(V)))
    tent = np.maximum(0.0, 1.0 - np.abs(V) * 0.92)
    y = 0.08 + np.maximum(0.0, ridge) * (tent ** 1.12)
    pts = np.stack([U * 1.42, y, V * 0.92], axis=1).astype(np.float32)
    glow = np.exp(-((U - 0.38) / 0.30) ** 2) * tent * smoothstep(0.35, 0.95, local_u) * 0.65
    return pts, glow


def eval_paper_lantern(U, V, beat, local_u, rms, beat_phase):
    theta = U * math.pi * 0.96
    bellows = np.abs(((V + 1.0) * 3.0) % 1.0 - 0.5) * 2.0
    envelope = np.sqrt(np.maximum(0.08, 1.0 - 0.72 * (V ** 2)))
    rad = (0.54 + 0.24 * bellows) * envelope * (1.0 + 0.12 * beat + 0.05 * math.sin(local_u * math.pi))
    x = rad * np.sin(theta)
    z = rad * np.cos(theta)
    y = 0.14 + (V + 1.0) * 0.82
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts = rotate_pts_y(pts, math.radians(local_u * 45.0), pivot=(0.0, 0.95, 0.0))
    glow = (0.65 + 0.55 * beat) * (1.0 - 0.4 * np.abs(V))
    return pts, glow


def eval_compass_star(U, V, beat, local_u, rms, beat_phase):
    r_sq = np.maximum(np.abs(U), np.abs(V))
    phi = np.arctan2(V, U)
    cardinal = (0.5 + 0.5 * np.cos(4.0 * phi)) ** 3.6
    rad = r_sq * (0.30 + 1.18 * cardinal) * (1.0 + 0.07 * beat)
    x = rad * np.cos(phi)
    z = rad * np.sin(phi)
    y_rel = 0.44 * (1.0 - r_sq) + 0.16 * cardinal * (1.0 - 0.65 * r_sq)
    pts = np.stack([x, y_rel, z], axis=1).astype(np.float32)
    step = math.floor(local_u * 4.0) + smoothstep(0.0, 0.35, (local_u * 4.0) % 1.0)
    pts = rotate_pts_y(pts, math.radians(step * 45.0), pivot=(0.0, 0.0, 0.0))
    pts = rotate_pts_x(pts, math.radians(48.0), pivot=(0.0, 0.0, 0.0))
    pts[:, 1] += 0.14 - float(pts[:, 1].min())
    glow = (1.0 - r_sq) * (0.3 + 0.5 * beat)
    return pts, glow


def eval_soaring_bird(U, V, beat, local_u, rms, beat_phase):
    au, av = np.abs(U), np.abs(V)
    flap_wave = math.sin(beat_phase * math.pi * 2.0) * (0.38 + 0.22 * beat)
    is_wing = smoothstep_arr(0.12, 0.28, au)
    wing_span = np.clip((au - 0.12) / 0.88, 0.0, 1.0)
    chord_taper = np.maximum(0.08, 1.0 - 0.86 * (wing_span ** 1.15))
    x_wing = np.sign(U) * (0.14 + 1.62 * wing_span)
    z_wing = V * (0.64 * chord_taper) - 0.62 * wing_span
    y_wing = 0.16 * (1.0 - av) * chord_taper + wing_span * (0.45 + flap_wave * (0.72 + 0.28 * wing_span))

    is_tail = np.clip(-V, 0.0, 1.0)
    x_spine = U * (0.26 * (1.0 - 0.82 * av))
    z_spine = np.where(
        V >= 0.0,
        0.58 * V + 0.44 * smoothstep_arr(0.24, 0.78, V) - 0.18 * smoothstep_arr(0.78, 1.0, V),
        -0.58 * is_tail - 0.54 * smoothstep_arr(0.32, 1.0, is_tail),
    )
    y_spine = np.where(
        V >= 0.0,
        0.16 * (1.0 - V) + 0.94 * smoothstep_arr(0.20, 0.76, V) - 0.30 * smoothstep_arr(0.78, 1.0, V),
        0.16 * (1.0 - is_tail) + 0.64 * smoothstep_arr(0.28, 1.0, is_tail),
    )
    pts = np.stack([
        is_wing * x_wing + (1.0 - is_wing) * x_spine,
        is_wing * y_wing + (1.0 - is_wing) * y_spine,
        is_wing * z_wing + (1.0 - is_wing) * z_spine,
    ], axis=1).astype(np.float32)
    pts[:, 1] += 1.02 + 0.10 * math.sin(beat_phase * math.pi * 2.0 - 0.5)
    return pts, (1.0 - is_wing) * (0.35 + 0.45 * beat)


def eval_paper_boat(U, V, beat, local_u, rms, beat_phase):
    # Classic single-sheet sailboat: pinched bow/stern along U, deep gunwales & central triangular sail
    au, av = np.abs(U), np.abs(V)
    hull_taper = np.maximum(0.05, 1.0 - (au ** 1.35))
    is_sail = 1.0 - smoothstep_arr(0.22, 0.42, au)
    z_hull = V * 0.76 * hull_taper
    y_hull = 0.08 + 0.38 * av * (1.0 - 0.3 * au) + 0.16 * (au ** 2)
    y_sail = 0.18 + 1.35 * np.maximum(0.0, 1.0 - au / 0.40) * (1.0 - 0.35 * av)
    y = is_sail * np.maximum(y_hull, y_sail) + (1.0 - is_sail) * y_hull
    z = is_sail * (V * 0.24) + (1.0 - is_sail) * z_hull
    pts = np.stack([U * 1.48, y, z], axis=1).astype(np.float32)
    # Gentle sea roll on beats
    pts = rotate_pts_x(pts, math.radians(6.0 * math.sin(beat_phase * math.pi * 2.0) + 12.0), pivot=(0.0, 0.25, 0.0))
    pts[:, 1] += 0.08 - float(pts[:, 1].min())
    return pts, np.zeros_like(U)


def eval_hourglass_sundial(U, V, beat, local_u, rms, beat_phase):
    # Conical top & bottom pleated chambers pinched tightly through waist v=0
    waist = 0.14 + 0.76 * (np.abs(V) ** 1.15)
    theta = U * math.pi * 0.94
    pleat = 0.85 + 0.15 * np.cos(U * math.pi * 6.0)
    rad = waist * pleat * (1.0 + 0.08 * beat)
    x = rad * np.sin(theta)
    z = rad * np.cos(theta)
    y = 0.10 + (V + 1.0) * 0.88
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts = rotate_pts_z(pts, math.radians(10.0 * math.sin(local_u * math.pi)), pivot=(0.0, 0.95, 0.0))
    pts[:, 1] += 0.06 - float(pts[:, 1].min())
    return pts, (1.0 - np.abs(V)) * (0.25 + 0.5 * beat)


def eval_folded_crown(U, V, beat, local_u, rms, beat_phase):
    # 5-point radial architectural pleated origami crown / spire
    theta = U * math.pi * 0.96
    spires = 0.5 + 0.5 * np.cos(U * math.pi * 5.0)
    rad = 0.68 + 0.26 * ((V + 1.0) * 0.5) * spires + 0.08 * beat
    x = rad * np.sin(theta)
    z = rad * np.cos(theta)
    y = 0.08 + (V + 1.0) * (0.58 + 0.44 * spires + 0.10 * beat)
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    glow = smoothstep_arr(0.4, 1.0, V) * spires * (0.3 + 0.4 * beat)
    return pts, glow


def eval_unfurling_scroll(U, V, beat, local_u, rms, beat_phase):
    # Rolled bottom spiral parchment (v < -0.25) unfurling cleanly upward into an inclined manuscript sheet
    t_unroll = smoothstep(0.10, 0.85, local_u)
    x = U * 1.18
    # Roll region near V < -0.25
    is_roll = 1.0 - smoothstep_arr(-0.35, -0.15, V)
    ang = (-0.25 - V) * 9.5
    r_coil = 0.14 + 0.05 * np.sin(ang * 0.5)
    z_roll = r_coil * np.sin(ang) + 0.55
    y_roll = 0.22 + r_coil * (1.0 - np.cos(ang))
    # Inclined parchment rising cleanly toward camera (+V high back, -V toward viewer)
    t_sheet = np.clip((V + 0.25) / 1.25, 0.0, 1.0)
    y_sheet = 0.16 + t_sheet * (1.18 + 0.22 * t_unroll) + 0.04 * beat * np.sin(U * math.pi)
    z_sheet = 0.55 - t_sheet * 0.92
    y = is_roll * y_roll + (1.0 - is_roll) * y_sheet
    z = is_roll * z_roll + (1.0 - is_roll) * z_sheet
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts[:, 1] += 0.06 - float(pts[:, 1].min())
    return pts, np.zeros_like(U)


def eval_candle_flame(U, V, beat, local_u, rms, beat_phase):
    # Rolled wax column in lower half rising into a twisted sculpted teardrop flame tip
    t = (V + 1.0) * 0.5
    is_flame = smoothstep_arr(0.42, 0.58, t)
    theta = U * math.pi * 0.96
    wax_rad = 0.28 + 0.04 * np.cos(U * math.pi * 6.0)
    flame_t = np.clip((t - 0.50) / 0.50, 0.0, 1.0)
    flame_rad = 0.32 * (np.maximum(0.0, np.sin(flame_t * math.pi)) ** 0.85) * (1.0 - 0.45 * flame_t) + 0.03
    rad = ((1.0 - is_flame) * wax_rad + is_flame * flame_rad) * (1.0 + 0.07 * beat)
    sway = is_flame * (0.14 * np.sin(beat_phase * math.pi * 2.0 + flame_t * 2.8) * (flame_t ** 1.3))
    x = rad * np.sin(theta + is_flame * flame_t * 1.4) + sway
    z = rad * np.cos(theta + is_flame * flame_t * 1.4) + 0.10
    y = 0.08 + t * 1.82
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    glow = is_flame * (0.45 + 0.65 * beat + 0.30 * flame_t)
    return pts, glow


def eval_folded_drawer_box(U, V, beat, local_u, rms, beat_phase):
    # Classic Masu folded box resting squarely on the floor, tilted forward cleanly to show interior walls
    inner = 0.56
    bx = np.clip(U, -inner, inner) * 1.72
    bz = np.clip(V, -inner, inner) * 1.38
    wall_u = np.maximum(0.0, np.abs(U) - inner)
    wall_v = np.maximum(0.0, np.abs(V) - inner)
    fold_ang = math.radians(82.0 - 10.0 * beat + 8.0 * smoothstep(0.0, 0.4, local_u))
    lift = (wall_u + wall_v) * 1.68 * math.sin(fold_ang)
    lip = (wall_u + wall_v) * 1.68 * math.cos(fold_ang)
    x = bx + np.sign(U) * lip * np.where(wall_u > 0.0, 1.0, 0.0)
    z = bz + np.sign(V) * lip * np.where(wall_v > 0.0, 1.0, 0.0)
    y = 0.08 + lift
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts = rotate_pts_x(pts, math.radians(32.0), pivot=(0.0, 0.15, 0.70))
    pts[:, 1] += 0.09 - float(pts[:, 1].min())
    return pts, np.zeros_like(U)


def eval_origami_lotus(U, V, beat, local_u, rms, beat_phase):
    # Radial 8-petal pleated origami blossom blooming outward from floor plinth
    r_inf = np.maximum(np.abs(U), np.abs(V))
    phi = np.arctan2(V, U)
    petals = 0.5 + 0.5 * np.cos(4.0 * phi)
    bloom = 0.75 + 0.25 * smoothstep(0.05, 0.85, local_u) + 0.08 * beat
    rad = r_inf * (0.72 + 0.64 * petals) * bloom
    cup = 1.25 * (r_inf ** 1.35) * (0.42 + 0.58 * petals)
    lip_flare = 0.18 * np.sin(r_inf * math.pi)
    x = rad * np.cos(phi)
    z = rad * np.sin(phi)
    y = 0.10 + cup + lip_flare
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts = rotate_pts_x(pts, math.radians(24.0), pivot=(0.0, 0.12, 0.65))
    pts[:, 1] += 0.08 - float(pts[:, 1].min())
    glow = (1.0 - smoothstep_arr(0.15, 0.72, r_inf)) * (0.45 + 0.45 * beat)
    return pts, glow


def eval_pinwheel_windmill(U, V, beat, local_u, rms, beat_phase):
    # 4 twisted spinning rotary origami turbine fins radiating cleanly around central front-facing hub
    r_sq = np.maximum(np.abs(U), np.abs(V))
    phi = np.arctan2(V, U)
    spin = local_u * math.pi * 2.8 + beat * 0.25
    ang = phi + spin
    blades = np.cos(2.0 * phi)
    saw = np.sin(4.0 * phi)
    rad = r_sq * (0.40 + 0.90 * np.abs(blades)) * (1.0 + 0.06 * beat)
    x = rad * np.cos(ang)
    y = 1.48 + rad * np.sin(ang)
    z = 0.26 * (1.0 - r_sq) + 0.30 * r_sq * saw
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts[:, 1] = np.maximum(0.08, pts[:, 1])
    glow = (1.0 - smoothstep_arr(0.0, 0.45, r_sq)) * (0.35 + 0.45 * beat)
    return pts, glow


def eval_origami_butterfly(U, V, beat, local_u, rms, beat_phase):
    # Symmetrical forewing/hindwing origami butterfly tilted sunlit toward viewer with live wingbeat flap
    au = np.abs(U)
    wing_lobe = np.where(V >= -0.08, 1.38 * (0.55 + 0.45 * np.sin(np.clip((V + 0.1) * 1.4, 0.0, math.pi))), 0.96 * np.maximum(0.25, 1.0 + V * 0.72))
    flap = math.sin(beat_phase * math.pi * 2.0) * (0.42 + 0.22 * beat)
    pleat = 0.06 * np.cos(V * math.pi * 5.0) * smoothstep_arr(0.15, 0.85, au)
    x = np.sign(U) * (au ** 0.92) * wing_lobe * (1.0 - 0.14 * abs(flap))
    z = V * (0.88 - 0.22 * au)
    y = 0.22 * (1.0 - au) + au * (0.38 + flap) + pleat
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts = rotate_pts_x(pts, math.radians(46.0), pivot=(0.0, 0.20, 0.35))
    pts[:, 1] += 0.72 - float(pts[:, 1].min())
    return pts, (1.0 - smoothstep_arr(0.0, 0.35, au)) * (0.25 + 0.35 * beat)


def eval_origami_bridge(U, V, beat, local_u, rms, beat_phase):
    # Architectural parabolic origami arch bridge anchored cleanly at both stone abutments
    au, av = np.abs(U), np.abs(V)
    arch = np.cos(np.clip(au, 0.0, 1.0) * math.pi * 0.48) ** 1.45
    parapet = 0.26 * smoothstep_arr(0.55, 0.92, av) * (0.4 + 0.6 * arch)
    x = U * 1.65
    y = 0.08 + 0.96 * arch + parapet + 0.04 * beat * arch
    z = V * (0.72 + 0.22 * (1.0 - arch))
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts[:, 1] += 0.06 - float(pts[:, 1].min())
    return pts, np.zeros_like(U)


def eval_origami_pyramid(U, V, beat, local_u, rms, beat_phase):
    # Four-face architectural stepped pyramid Monument rising crisply to apex
    r_inf = np.maximum(np.abs(U), np.abs(V))
    t = 1.0 - r_inf
    steps = (np.floor(t * 5.0) + smoothstep_arr(0.0, 0.22, (t * 5.0) % 1.0)) / 5.0
    x = U * (1.42 - 0.06 * steps)
    z = V * (1.42 - 0.06 * steps)
    y = 0.08 + 1.64 * (0.68 * steps + 0.32 * t) + 0.05 * beat * t
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    return pts, smoothstep_arr(0.75, 1.0, t) * (0.25 + 0.35 * beat)


def eval_folded_fan(U, V, beat, local_u, rms, beat_phase):
    # Upright semi-circular pleated radial origami hand fan pulsing with acoustic breath
    spread = math.radians(74.0 + 10.0 * beat + 6.0 * math.sin(local_u * math.pi))
    theta = U * spread
    r = 0.28 + 1.32 * ((V + 1.0) * 0.5)
    pleat = np.cos(U * math.pi * 12.0)
    x = r * np.sin(theta)
    y = 0.14 + r * np.cos(theta)
    z = 0.18 + 0.16 * pleat * smoothstep_arr(0.0, 1.0, (V + 1.0) * 0.5)
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts[:, 1] += 0.08 - float(pts[:, 1].min())
    return pts, np.zeros_like(U)


def eval_origami_diamond_orb(U, V, beat, local_u, rms, beat_phase):
    # Faceted octahedral geodesic origami billiard sphere rolling cleanly on stone
    phi = U * math.pi
    th = V * (math.pi * 0.48)
    facet = 0.86 + 0.16 * np.abs(np.cos(2.0 * phi) * np.cos(2.0 * th))
    rad = 0.78 * facet * (1.0 + 0.05 * beat)
    x = rad * np.cos(th) * np.sin(phi)
    y = rad * np.sin(th)
    z = rad * np.cos(th) * np.cos(phi)
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    roll = -local_u * math.pi * 1.4
    pts = rotate_pts_z(pts, roll, pivot=(0.0, 0.0, 0.0))
    pts[:, 0] += 0.32 * (local_u - 0.5)
    pts[:, 1] += 0.08 - float(pts[:, 1].min())
    return pts, np.zeros_like(U)


def eval_wave_crest(U, V, beat, local_u, rms, beat_phase):
    # Curling origami barrel wave cresting smoothly forward toward the camera
    t = (V + 1.0) * 0.5
    ang = t * math.pi * (0.95 + 0.12 * smoothstep(0.1, 0.9, local_u))
    rad = 0.96 - 0.32 * (t ** 1.4)
    crest_rip = 0.08 * np.cos(U * math.pi * 5.0) * t
    x = U * 1.48
    y = 0.10 + 1.24 * np.sin(ang * 0.82) + crest_rip + 0.08 * beat * t
    z = -0.58 + 1.18 * (1.0 - np.cos(ang)) * rad
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts[:, 1] += 0.06 - float(pts[:, 1].min())
    return pts, smoothstep_arr(0.65, 1.0, t) * (0.25 + 0.40 * beat)


def eval_origami_quill_feather(U, V, beat, local_u, rms, beat_phase):
    # Tapered sculptural paper feather quill poised upright at a graceful diagonal
    t = (V + 1.0) * 0.5
    barbs = 0.5 + 0.5 * np.cos(V * math.pi * 9.0)
    envelope = np.sin(np.clip(t, 0.04, 0.98) * math.pi) ** 0.72
    au = np.abs(U)
    x = U * (0.14 + 0.74 * envelope * (0.78 + 0.22 * barbs))
    y = 0.12 + t * 1.88
    z = 0.24 - 0.36 * au + 0.08 * np.sin(t * math.pi * 2.0 + local_u * 2.0)
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts = rotate_pts_z(pts, math.radians(-18.0 + 5.0 * math.sin(beat_phase * math.pi * 2.0)), pivot=(0.0, 0.12, 0.0))
    pts[:, 1] += 0.08 - float(pts[:, 1].min())
    return pts, np.zeros_like(U)


def eval_origami_lighthouse(U, V, beat, local_u, rms, beat_phase):
    # Octagonal tapered origami beacon tower crowned with a glowing lens gallery
    t = (V + 1.0) * 0.5
    theta = U * math.pi * 0.96
    oct_facet = 0.92 + 0.08 * np.cos(U * math.pi * 8.0)
    is_lantern = smoothstep_arr(0.66, 0.78, t) * (1.0 - smoothstep_arr(0.86, 0.94, t))
    taper = 0.68 * (1.0 - 0.58 * t) + 0.16 * is_lantern
    rad = taper * oct_facet * (1.0 + 0.05 * beat * is_lantern)
    x = rad * np.sin(theta)
    z = rad * np.cos(theta)
    y = 0.08 + t * 1.94
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    glow = is_lantern * (0.75 + 0.55 * beat)
    return pts, glow


def eval_origami_bell(U, V, beat, local_u, rms, beat_phase):
    # Suspended fluted chime bell flaring outward toward open bottom rim, swinging lightly on beat
    t = (V + 1.0) * 0.5
    theta = U * math.pi * 0.96
    flutes = 0.88 + 0.12 * np.cos(U * math.pi * 8.0)
    rad = (0.86 - 0.64 * (t ** 1.35)) * flutes
    x = rad * np.sin(theta)
    z = rad * np.cos(theta)
    y = 0.22 + t * 1.62
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    swing = math.radians(9.0 * math.sin(beat_phase * math.pi * 2.0) * (0.5 + 0.5 * beat))
    pts = rotate_pts_z(pts, swing, pivot=(0.0, 1.84, 0.0))
    pts[:, 1] += 0.14 - float(np.minimum(0.0, pts[:, 1].min() - 0.14))
    return pts, (1.0 - t) * 0.30 * beat


def eval_origami_telescope(U, V, beat, local_u, rms, beat_phase):
    # Stepped 3-collar telescoping optical cone angled diagonally upward toward the sky
    t = (V + 1.0) * 0.5
    theta = U * math.pi * 0.96
    rings = (np.floor(t * 3.0) + smoothstep_arr(0.0, 0.18, (t * 3.0) % 1.0)) / 3.0
    rad = (0.20 + 0.38 * rings) * (0.94 + 0.06 * np.cos(U * math.pi * 8.0))
    x = rad * np.sin(theta)
    z_l = rad * np.cos(theta)
    y_l = t * 1.92
    pts = np.stack([x, y_l, z_l], axis=1).astype(np.float32)
    pts = rotate_pts_x(pts, math.radians(38.0), pivot=(0.0, 0.5, 0.0))
    pts = rotate_pts_y(pts, math.radians(-22.0 + 10.0 * (local_u - 0.5)), pivot=(0.0, 0.5, 0.0))
    pts[:, 1] += 0.18 - float(pts[:, 1].min())
    return pts, smoothstep_arr(0.82, 1.0, t) * (0.30 + 0.40 * beat)


def eval_origami_shield(U, V, beat, local_u, rms, beat_phase):
    # Standing faceted chevron kite armor shield with strong central forward crease
    t = (V + 1.0) * 0.5
    au = np.abs(U)
    w_prof = np.where(t < 0.55, 0.18 + 1.48 * (t / 0.55) ** 0.72, 1.12 - 0.25 * ((t - 0.55) / 0.45))
    x = U * w_prof * (1.0 + 0.04 * beat)
    y = 0.10 + t * 1.72 + 0.10 * (1.0 - au) * smoothstep_arr(0.6, 1.0, t)
    z = 0.38 - 0.48 * au - 0.10 * (1.0 - t)
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    return pts, np.zeros_like(U)


def eval_origami_staircase(U, V, beat, local_u, rms, beat_phase):
    # Five crisp ascending left-to-right accordion risers representing step-by-step updating
    s = (U + 1.0) * 0.5
    step_idx = s * 5.0
    riser = np.floor(step_idx) + smoothstep_arr(0.0, 0.18, step_idx % 1.0)
    y_step = riser / 5.0
    x = U * 1.48
    y = 0.12 + 1.48 * y_step + 0.04 * beat * y_step
    z = V * 0.68
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    pts = rotate_pts_x(pts, math.radians(24.0), pivot=(0.0, 0.20, 0.55))
    pts[:, 1] += 0.08 - float(pts[:, 1].min())
    return pts, smoothstep_arr(0.70, 1.0, s) * (0.20 + 0.35 * beat)


def eval_origami_horizon_sun(U, V, beat, local_u, rms, beat_phase):
    # Wide pleated horizon floor supporting a fan-folded semicircular rising sun corona
    is_sun = smoothstep_arr(-0.34, -0.20, V)
    ang = U * (math.pi * 0.48)
    rays = 0.86 + 0.14 * np.cos(U * math.pi * 10.0)
    sun_t = np.clip((V + 0.28) / 1.28, 0.0, 1.0)
    sun_r = (0.18 + 1.12 * sun_t) * rays * (0.88 + 0.16 * smoothstep(0.05, 0.85, local_u) + 0.06 * beat)
    x_sun = sun_r * np.sin(ang)
    y_sun = 0.18 + sun_r * np.cos(ang)
    z_sun = -0.14 + 0.08 * rays * sun_t
    x_fld = U * 1.62
    y_fld = 0.10 + 0.08 * np.abs(np.cos(U * math.pi * 3.0)) * (-V)
    z_fld = 0.32 + V * 0.72
    pts = np.stack([
        is_sun * x_sun + (1.0 - is_sun) * x_fld,
        is_sun * y_sun + (1.0 - is_sun) * y_fld,
        is_sun * z_sun + (1.0 - is_sun) * z_fld,
    ], axis=1).astype(np.float32)
    glow = is_sun * (0.45 + 0.45 * beat + 0.25 * (1.0 - sun_t))
    return pts, glow


def eval_origami_heart_vessel(U, V, beat, local_u, rms, beat_phase):
    # Faceted geometric chalice-heart lifted on a flared architectural pedestal stem
    t = (V + 1.0) * 0.5
    au = np.abs(U)
    w_ped = np.where(t < 0.28, 0.48 - 0.30 * (t / 0.28), 0.18)
    w_bowl = 0.18 + 1.18 * np.sin(np.clip((t - 0.24) / 0.76, 0.0, 1.0) * math.pi * 0.78)
    w = np.where(t < 0.28, w_ped, w_bowl) * (1.0 + 0.05 * beat)
    cleft = np.where(t > 0.65, -0.34 * ((1.0 - au) ** 2) * smoothstep_arr(0.65, 1.0, t), 0.0)
    x = U * w
    y = 0.08 + t * 1.68 + cleft
    z = 0.32 - 0.36 * au + 0.18 * smoothstep_arr(0.28, 0.75, t) * (1.0 - au)
    pts = np.stack([x, y, z], axis=1).astype(np.float32)
    glow = smoothstep_arr(0.35, 0.90, t) * (1.0 - au) * (0.25 + 0.45 * beat)
    return pts, glow


def eval_flat_initial_sheet(U, V):
    pts = np.stack([U * 1.15, np.full_like(U, 0.04) + 0.03 * np.sin(U * 1.5), V * 1.15], axis=1).astype(np.float32)
    return pts, np.zeros_like(U)


def eval_mid_unfold_arch(U, V, pos_a, pos_b):
    avg_y = 0.5 * (pos_a[:, 1].mean() + pos_b[:, 1].mean())
    arch = np.stack([
        U * 1.24,
        np.maximum(0.18, avg_y * 0.72 + 0.34 * np.cos(U * math.pi * 0.45) - 0.12 * np.abs(V)),
        V * 1.05,
    ], axis=1).astype(np.float32)
    return 0.42 * arch + 0.29 * pos_a + 0.29 * pos_b


SHAPE_EVALUATORS = {
    "sealed_envelope": eval_sealed_envelope,
    "open_book": eval_open_book,
    "balance_scale_split": eval_balance_scale_split,
    "chapel_doors": eval_chapel_doors,
    "twin_peaks": eval_twin_peaks,
    "paper_lantern": eval_paper_lantern,
    "compass_star": eval_compass_star,
    "soaring_bird": eval_soaring_bird,
    "paper_boat": eval_paper_boat,
    "hourglass_sundial": eval_hourglass_sundial,
    "folded_crown": eval_folded_crown,
    "unfurling_scroll": eval_unfurling_scroll,
    "candle_flame": eval_candle_flame,
    "folded_drawer_box": eval_folded_drawer_box,
    "origami_lotus": eval_origami_lotus,
    "pinwheel_windmill": eval_pinwheel_windmill,
    "origami_butterfly": eval_origami_butterfly,
    "origami_bridge": eval_origami_bridge,
    "origami_pyramid": eval_origami_pyramid,
    "folded_fan": eval_folded_fan,
    "origami_diamond_orb": eval_origami_diamond_orb,
    "wave_crest": eval_wave_crest,
    "origami_quill_feather": eval_origami_quill_feather,
    "origami_lighthouse": eval_origami_lighthouse,
    "origami_bell": eval_origami_bell,
    "origami_telescope": eval_origami_telescope,
    "origami_shield": eval_origami_shield,
    "origami_staircase": eval_origami_staircase,
    "origami_horizon_sun": eval_origami_horizon_sun,
    "origami_heart_vessel": eval_origami_heart_vessel,
}


# ---------------------------------------------------------------------------
# Strict Lyrics-Only HUD Cache (Zero Scene Labels, Zero Badges)
# ---------------------------------------------------------------------------

def build_lyrics_only_hud_cache(ctx, slots):
    """Pre-render crisp folded-paper monochrome lyric ribbons ONLY for non-empty lyric slots."""
    f_serif_b = r"C:\Windows\Fonts\georgiab.ttf" if os.path.exists(r"C:\Windows\Fonts\georgiab.ttf") else r"C:\Windows\Fonts\arialbd.ttf"
    font_lyric = ImageFont.truetype(f_serif_b, 38)
    tmp = ImageDraw.Draw(Image.new("RGBA", (16, 16)))

    lyrics_list = []
    for s in slots:
        txt = s.get("lyric", "").strip()
        if not txt:
            lyrics_list.append(None)
            continue

        # Clean line wrapping if longer than 1420 px
        words = txt.split()
        lines = []
        cur = ""
        for w in words:
            cand = f"{cur} {w}".strip()
            bb = tmp.textbbox((0, 0), cand, font=font_lyric)
            if (bb[2] - bb[0]) <= 1380 or not cur:
                cur = cand
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        wrapped = "\n".join(lines)

        lbb = tmp.multiline_textbbox((0, 0), wrapped, font=font_lyric, align="center", spacing=6)
        ltw = int(math.ceil(lbb[2] - lbb[0]))
        lth = int(math.ceil(lbb[3] - lbb[1]))
        rw = max(ltw + 88, 460)
        rh = lth + 40
        l_img = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))
        ld = ImageDraw.Draw(l_img)
        ld.rectangle([(6, 6), (rw - 1, rh - 1)], fill=(14, 14, 16, 36))
        d_c = 16
        ld.polygon([(0, 0), (rw - d_c - 6, 0), (rw - 6, d_c), (rw - 6, rh - 6), (0, rh - 6)],
                   fill=(247, 245, 240, 244), outline=(14, 14, 16, 235), width=2)
        ld.polygon([(rw - d_c - 6, 0), (rw - 6, d_c), (rw - d_c - 6, d_c)],
                   fill=(219, 215, 206, 255), outline=(14, 14, 16, 235))
        ld.multiline_text(((rw - 6 - ltw) // 2 - lbb[0], (rh - 6 - lth) // 2 - lbb[1]),
                          wrapped, font=font_lyric, fill=(14, 14, 16, 255), align="center", spacing=6)

        tex = ctx.texture(l_img.size, 4, l_img.tobytes())
        tex.filter = (moderngl.LINEAR, moderngl.LINEAR)
        tex.repeat_x = False
        tex.repeat_y = False
        lyrics_list.append((tex, l_img.size))

    return lyrics_list


class FullTrackOrigamiDirector:
    """Orchestrates ONE continuous single paper sheet over an entire track."""

    def __init__(self, analysis_json_path):
        with open(analysis_json_path, "r", encoding="utf-8") as f:
            self.data = json.load(f)
        self.slots = self.data["slots"]
        self.beat_sec = float(self.data["global_acoustics"]["beat_sec"])
        self.sheet = ContinuousOrigamiSheet(N_GRID)

        # Compute cumulative camera azimuth path continuously across the entire song (720+ deg total)
        self.slot_cam_mid_az = []
        self._build_camera_schedule()

    def _cam_azimuth_deg(self, t):
        # Smooth continuous rotation (~9 deg/sec baseline + faster +22 deg/sec acceleration during Drops/Soaring Bird)
        az = -22.0
        cur_t = 0.0
        for s in self.slots:
            t0, t1 = s["slot_start"], s["slot_end"]
            rate = 26.0 if s["shape_id"] == "soaring_bird" or s["kind"] == "instrumental_drop" else 8.5
            if t <= t1:
                az += max(0.0, t - t0) * rate
                return az
            az += (t1 - t0) * rate
            cur_t = t1
        return az + max(0.0, t - cur_t) * 8.5

    def _build_camera_schedule(self):
        for s in self.slots:
            t_mid = 0.5 * (s["hero_anim_start"] + s["hero_anim_end"])
            self.slot_cam_mid_az.append(self._cam_azimuth_deg(t_mid))

    def eval_slot_pose(self, slot_idx, beat, local_u, rms, t_eff):
        s = self.slots[slot_idx]
        sid = s["shape_id"]
        fn = SHAPE_EVALUATORS.get(sid, eval_open_book)
        beat_phase = (t_eff / max(1e-4, self.beat_sec)) * 0.5
        pts, glow = fn(self.sheet.U, self.sheet.V, beat, local_u, rms, beat_phase)
        # Align each shape cleanly toward the sweeping camera at its slot midpoint (+ slight 3/4 sculptural offset)
        mid_az = self.slot_cam_mid_az[slot_idx]
        pts = rotate_pts_y(pts, math.radians(mid_az - 14.0), pivot=(0.0, 0.0, 0.0))
        return pts, glow

    def build_frame(self, t, beat, onset, rms, bass, hud_lyrics):
        slot_idx = len(self.slots) - 1
        for idx, s in enumerate(self.slots):
            if t < s["slot_end"] or idx == len(self.slots) - 1:
                slot_idx = idx
                break

        s = self.slots[slot_idx]
        nxt = self.slots[slot_idx + 1] if slot_idx + 1 < len(self.slots) else None

        freeze_damp = 1.0
        if nxt is not None and nxt["freeze_start"] <= t < nxt["transition_in_start"]:
            freeze_damp = 0.05

        hero_dur = max(0.2, s["hero_anim_end"] - s["hero_anim_start"])
        local_u = clamp((t - s["hero_anim_start"]) / hero_dur, 0.0, 1.0)
        eff_beat = beat * freeze_damp
        t_eff = t if freeze_damp > 0.5 else s["slot_end"] - 0.15

        glow_boost = 0.10 + 0.16 * rms
        split_beam = 0.0
        flash = 0.0

        if t <= s["transition_in_end"]:
            tr_dur = max(0.1, s["transition_in_end"] - s["transition_in_start"])
            tr_u = clamp((t - s["transition_in_start"]) / tr_dur, 0.0, 1.0)
            w_u = whip_ease(tr_u)
            if slot_idx == 0:
                p_prev, g_prev = eval_flat_initial_sheet(self.sheet.U, self.sheet.V)
            else:
                p_prev, g_prev = self.eval_slot_pose(slot_idx - 1, 0.0, 1.0, rms, t_eff)

            p_next, g_next = self.eval_slot_pose(slot_idx, eff_beat, 0.0, rms, t_eff)
            p_mid = eval_mid_unfold_arch(self.sheet.U, self.sheet.V, p_prev, p_next)

            b0 = (1.0 - w_u) ** 2
            b1 = 2.0 * (1.0 - w_u) * w_u
            b2 = w_u ** 2
            pts = b0 * p_prev + b1 * p_mid + b2 * p_next
            glow_w = (1.0 - w_u) * g_prev + w_u * g_next

            if tr_u > 0.82 and slot_idx > 0:
                flash = (1.0 - tr_u) / 0.18 * 0.20
        else:
            pts, glow_w = self.eval_slot_pose(slot_idx, eff_beat, local_u, rms, t_eff)

        if s["shape_id"] in ("balance_scale_split", "chapel_doors"):
            split_beam = smoothstep(0.40, 0.80, local_u)
            glow_boost += 0.36 * split_beam
        elif s["shape_id"] in ("paper_lantern", "folded_crown", "candle_flame", "origami_lighthouse", "origami_horizon_sun", "origami_lotus"):
            glow_boost += 0.42 + 0.28 * beat
        elif s["shape_id"] in ("soaring_bird", "pinwheel_windmill", "origami_butterfly"):
            glow_boost += 0.28 + 0.24 * beat

        mesh_bytes, vert_count = self.sheet.pack_frame(pts, glow_w)

        az = math.radians(self._cam_azimuth_deg(t))
        is_drop = s["shape_id"] in ("soaring_bird", "pinwheel_windmill") or s["kind"] == "instrumental_drop"
        dist = (4.25 if is_drop else 4.55) - 0.15 * beat
        elev = (1.85 + 0.55 * math.sin(t * 0.6)) if is_drop else (2.15 + 0.28 * math.sin(t * 0.35))
        tall_shapes = {
            "soaring_bird", "paper_lantern", "chapel_doors", "hourglass_sundial",
            "candle_flame", "origami_lighthouse", "origami_bell", "origami_shield",
            "origami_staircase", "origami_quill_feather", "pinwheel_windmill", "origami_heart_vessel",
        }
        tgt_y = 1.02 if s["shape_id"] in tall_shapes else 0.78
        target = np.array([0.0, tgt_y, 0.0], dtype=np.float32)

        eye = np.array([math.sin(az) * dist, elev, math.cos(az) * dist], dtype=np.float32)
        eye, cam_fwd, mvp = camera_basis(eye, target, dutch=math.radians(1.4 * math.sin(t * 0.9)))
        ldir = (3.6, 6.0, 4.0)
        ortho_h = 3.05

        hud_items = []
        lyric_entry = hud_lyrics[slot_idx]
        if lyric_entry is not None:
            lyric_tex, lyric_sz = lyric_entry
            in_tr = (t <= s["transition_in_end"]) and (slot_idx > 0)
            ribbon_y = 970.0 - 8.0 * beat + (14.0 * (1.0 - whip_ease(clamp((t - s["transition_in_start"]) / 0.32, 0.0, 1.0))) if in_tr else 0.0)
            hud_items.append((lyric_tex, (960.0, ribbon_y), lyric_sz, 1.0))

        return mesh_bytes, vert_count, eye, cam_fwd, mvp, ldir, ortho_h, glow_boost, split_beam, flash, hud_items
