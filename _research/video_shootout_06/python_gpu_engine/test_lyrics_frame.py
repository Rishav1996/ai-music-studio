import os
import sys
import json
import numpy as np
import cv2

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06\python_gpu_engine"
sys.path.insert(0, BASE_DIR)

import moderngl
import point_cloud_atlas_1m as pca
import render_1m_dot_monochrome_video as r1m

ctx = moderngl.create_context(standalone=True)
ctx.enable(moderngl.PROGRAM_POINT_SIZE)
ctx.disable(moderngl.BLEND)

dots_tex = ctx.texture((1920, 1080), 3, dtype="f1")
dots_fbo = ctx.framebuffer(color_attachments=[dots_tex])

comp_tex = ctx.texture((1920, 1080), 3, dtype="f1")
comp_fbo = ctx.framebuffer(color_attachments=[comp_tex])

lyric_tex = ctx.texture((1920, 1080), 4, dtype="f1")

point_prog = ctx.program(vertex_shader=r1m.POINT_VERT, fragment_shader=r1m.POINT_FRAG)
point_vbo_np = np.zeros((1000000, 3), dtype=np.float32)
point_vbo = ctx.buffer(reserve=point_vbo_np.nbytes, dynamic=True)
point_vao = ctx.vertex_array(point_prog, [(point_vbo, "2f 1f", "in_pos", "in_size")])

quad_vbo = ctx.buffer(np.array([-1.0, -1.0, 1.0, -1.0, -1.0, 1.0, 1.0, 1.0], dtype="f4").tobytes())
comp_prog = ctx.program(vertex_shader=r1m.QUAD_VERT, fragment_shader=r1m.COMPOSITE_FRAG)
comp_vao = ctx.simple_vertex_array(comp_prog, quad_vbo, "in_pos")

pos_a = np.zeros((1000000, 3), dtype=np.float32)
pos_b = np.zeros((1000000, 3), dtype=np.float32)
vel = np.zeros((1000000, 3), dtype=np.float32)

t = 5.5
with open(r1m.TELEMETRY_PATH, "r", encoding="utf-8") as f:
    telem = json.load(f)
seg = telem["segments"][0]
plate_rgba, word_windows = r1m.build_segment_plate(seg)
lyric_tex.write(plate_rgba.tobytes())

pca.sample_biplane_1m(pos_a, t, 0.0, 0.2)
r1m.morph_and_project_1m_dots(
    pos_a, pos_b, vel, point_vbo_np, t, 0.016, 0.0, 0.0, 0.2,
    0.0, 1.0, 0.0, -0.56, 0.66, 0.17, 0.0, -0.56, 0.0
)
point_vbo.write(point_vbo_np.tobytes())

dots_fbo.use()
ctx.clear(1.0, 1.0, 1.0, 1.0)
point_vao.render(moderngl.POINTS)

comp_fbo.use()
ctx.clear(1.0, 1.0, 1.0, 1.0)
dots_tex.use(0)
lyric_tex.use(1)
comp_prog["u_dots_tex"].value = 0
comp_prog["u_lyric_tex"].value = 1
comp_prog["u_seg_alpha"].value = 1.0
comp_prog["u_time"].value = t
comp_vao.render(moderngl.TRIANGLE_STRIP)

raw = comp_fbo.read(components=3)
img = np.frombuffer(raw, dtype=np.uint8).reshape((1080, 1920, 3))[::-1]
out_png = "C:/Users/risha/.gemini/antigravity/brain/8e7e0b74-9850-4df8-8e12-b1a2f4b56760/qa_test_v2_t005.png"
cv2.imwrite(out_png, img)
print("Saved qa_test_v2_t005.png!")
