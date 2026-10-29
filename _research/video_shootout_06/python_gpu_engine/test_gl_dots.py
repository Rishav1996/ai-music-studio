import moderngl
import numpy as np
import cv2
import math
from numba import njit, prange
import render_1m_dot_monochrome_video as r1m

ctx = moderngl.create_context(standalone=True)
ctx.enable(moderngl.PROGRAM_POINT_SIZE)
ctx.disable(moderngl.BLEND)

dots_tex = ctx.texture((1920, 1080), 3, dtype="f1")
dots_fbo = ctx.framebuffer(color_attachments=[dots_tex])

frag_simple = """
#version 330
out vec4 fragColor;
void main() {
    fragColor = vec4(0.0, 0.0, 0.0, 1.0);
}
"""

point_prog = ctx.program(vertex_shader=r1m.POINT_VERT, fragment_shader=frag_simple)
point_vbo_np = np.zeros((1000000, 3), dtype=np.float32)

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
def sample_biplane_hash(out_xyz, t):
    n = out_xyz.shape[0]
    roll = math.sin(t * 1.4) * 0.20
    cos_r = math.cos(roll)
    sin_r = math.sin(roll)

    for i in prange(n):
        sd, sd2, sd3 = prand3(i)

        if i < 300000:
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
            idx_s = i - 300000
            part = idx_s % 5

            if part == 0:
                wx = (sd - 0.5) * 5.0
                wz = (sd2 - 0.5) * 0.85 + 0.2
                camber = -((wz - 0.2) ** 2) * 0.7
                wy = 0.42 + camber + (sd3 - 0.5) * 0.08
            elif part == 1:
                wx = (sd - 0.5) * 4.4
                wz = (sd2 - 0.5) * 0.75 + 0.2
                camber = -((wz - 0.2) ** 2) * 0.6
                wy = -0.25 + camber + (sd3 - 0.5) * 0.08
            elif part == 2:
                fz = -1.9 + sd * 3.5
                fang = sd2 * 6.2831853
                frad = 0.32 * (1.0 - max(0.0, -fz - 0.2) * 0.4) * (1.0 - max(0.0, fz - 0.8) * 0.25)
                r_core = frad * math.sqrt(sd3)
                wx = math.cos(fang) * r_core
                wy = math.sin(fang) * r_core + 0.08
                wz = fz
            elif part == 3:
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

p_a = np.zeros((1000000, 3), dtype=np.float32)
p_b = np.zeros((1000000, 3), dtype=np.float32)
vel = np.zeros((1000000, 3), dtype=np.float32)

sample_biplane_hash(p_a, 1.33)
r1m.morph_and_project_1m_dots(
    p_a, p_b, vel, point_vbo_np, 1.33, 0.016, 0.0, 0.0, 0.0,
    0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
)

point_vbo_np[:, 2] = 2.4

point_vbo = ctx.buffer(point_vbo_np.tobytes())
point_vao = ctx.vertex_array(point_prog, [(point_vbo, "2f 1f", "in_pos", "in_size")])

dots_fbo.use()
ctx.clear(1.0, 1.0, 1.0, 1.0)
point_vao.render(moderngl.POINTS, vertices=1000000)

raw = dots_fbo.read(components=3)
img = np.frombuffer(raw, dtype=np.uint8).reshape((1080, 1920, 3))
black_pixels = np.sum(img[:, :, 0] < 128)
print("Hash Version Black pixels:", black_pixels, "out of", 1920 * 1080)
cv2.imwrite("C:/Users/risha/.gemini/antigravity/brain/8e7e0b74-9850-4df8-8e12-b1a2f4b56760/test_dots_hash.png", img)
