"""High-Resolution Architectural Monochrome Origami Cover & Poster Renderer (Option A).

Renders 3 studio master formats directly from the single-sheet origami engine on
#EAE7DF gallery stone with crisp zero-collision museum charcoal typography:
  - 16:9 4K UHD (3840x2160): [Track Name] (V1) - Cover.png
  - 1:1 Square  (3000x3000): [Track Name] - Cover (1x1 Square).png
  - Poster      (2400x3400): [Track Name] - Poster (Vertical Fine Art).png
"""

import argparse
import math
import os
import moderngl
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from origami_sheet_engine import ContinuousOrigamiSheet, SHAPE_EVALUATORS, camera_basis, make_lookat, make_ortho
from story_shaders import (
    BG_FRAG,
    BLOOM_EXTRACT_FRAG,
    BLUR_FRAG,
    COMPOSITE_FRAG,
    ORIGAMI_FRAG,
    ORIGAMI_VERT,
    QUAD_VERT,
    SHADOW_FRAG,
    SHADOW_VERT,
)


FORMATS = [
    ("16x9", 3840, 2160, "{track} (V1) - Cover.png"),
    ("1x1", 3000, 3000, "{track} - Cover (1x1 Square).png"),
    ("poster", 2400, 3400, "{track} - Poster (Vertical Fine Art).png"),
]


def render_sculpture_rgba(ctx, progs, width, height, shape_id):
    max_rb = int(ctx.info.get("GL_MAX_RENDERBUFFER_SIZE", 4096))
    rw, rh = min(width, max_rb), min(height, max_rb)

    sheet = ContinuousOrigamiSheet()
    fn = SHAPE_EVALUATORS[shape_id]
    pts, glow = fn(sheet.U, sheet.V, 0.38, 0.62, 0.72, 0.35)
    mesh_bytes, vert_count = sheet.pack_frame(pts, glow)

    mesh_vbo = ctx.buffer(mesh_bytes)
    quad_data = np.array([-1, -1, 0, 0, 1, -1, 1, 0, -1, 1, 0, 1, 1, 1, 1, 1], dtype=np.float32)
    quad_vbo = ctx.buffer(quad_data.tobytes())

    vfmt = "3f 3f 2f 3f 3f 2f"
    vattrs = ("in_pos", "in_norm", "in_uv", "in_bary", "in_crease", "in_meta")
    shadow_vao = ctx.vertex_array(progs["shadow"], [(mesh_vbo, "3f 52x", "in_pos")])
    origami_vao = ctx.vertex_array(progs["origami"], [(mesh_vbo, vfmt, *vattrs)])
    bg_vao = ctx.simple_vertex_array(progs["bg"], quad_vbo, "in_pos", "in_uv")
    bloom_ext_vao = ctx.simple_vertex_array(progs["bloom_ext"], quad_vbo, "in_pos", "in_uv")
    blur_vao = ctx.simple_vertex_array(progs["blur"], quad_vbo, "in_pos", "in_uv")
    comp_vao = ctx.simple_vertex_array(progs["comp"], quad_vbo, "in_pos", "in_uv")

    sh_tex = ctx.depth_texture((1536, 1536))
    sh_tex.filter = (moderngl.NEAREST, moderngl.NEAREST)
    sh_tex.repeat_x = False
    sh_tex.repeat_y = False
    sh_fbo = ctx.framebuffer(depth_attachment=sh_tex)

    hdr_tex = ctx.texture((rw, rh), 4, dtype="f2")
    hdr_tex.filter = (moderngl.LINEAR, moderngl.LINEAR)
    hdr_fbo = ctx.framebuffer(color_attachments=[hdr_tex], depth_attachment=ctx.depth_renderbuffer((rw, rh)))

    bw, bh = rw // 2, rh // 2
    ba_tex = ctx.texture((bw, bh), 4, dtype="f2")
    ba_tex.filter = (moderngl.LINEAR, moderngl.LINEAR)
    ba_fbo = ctx.framebuffer(color_attachments=[ba_tex])
    bb_tex = ctx.texture((bw, bh), 4, dtype="f2")
    bb_tex.filter = (moderngl.LINEAR, moderngl.LINEAR)
    bb_fbo = ctx.framebuffer(color_attachments=[bb_tex])

    fin_tex = ctx.texture((rw, rh), 4)
    fin_fbo = ctx.framebuffer(color_attachments=[fin_tex])

    # Frame layout: 16:9 shifts target left so sculpture sits heroically on the right 55% clear of left title column
    if width > height:
        eye = np.array([1.15, 2.05, 4.10], dtype=np.float32)
        target = np.array([-0.82, 0.78, 0.0], dtype=np.float32)
        fov = 40.0
    elif width == height:
        eye = np.array([0.85, 2.05, 4.35], dtype=np.float32)
        target = np.array([0.0, 0.78, 0.0], dtype=np.float32)
        fov = 42.0
    else:
        eye = np.array([0.80, 1.95, 4.65], dtype=np.float32)
        target = np.array([0.0, 0.82, 0.0], dtype=np.float32)
        fov = 44.0

    eye, cam_fwd, mvp = camera_basis(eye, target, fov_deg=fov, width=rw, height=rh)
    l_vec = np.array([3.6, 6.2, 4.2], dtype=np.float32)
    l_unit = l_vec / np.linalg.norm(l_vec)
    light_proj = make_ortho(-3.1, 3.1, -3.1, 3.1, 0.5, 24.0)
    light_view = make_lookat(l_unit * 8.5, np.zeros(3, dtype=np.float32), np.array([0.0, 1.0, 0.0], dtype=np.float32))
    light_mvp = (light_proj @ light_view).T.astype(np.float32)

    sh_fbo.use()
    sh_fbo.clear(depth=1.0)
    ctx.enable(moderngl.DEPTH_TEST)
    progs["shadow"]["u_light_mvp"].write(light_mvp.tobytes())
    shadow_vao.render(moderngl.TRIANGLES, vertices=vert_count)

    hdr_fbo.use()
    hdr_fbo.clear(0.0, 0.0, 0.0, 1.0, depth=1.0)
    ctx.disable(moderngl.DEPTH_TEST)
    if "u_beat" in progs["bg"]: progs["bg"]["u_beat"].value = 0.35
    if "u_glow_boost" in progs["bg"]: progs["bg"]["u_glow_boost"].value = 0.25
    if "u_impact_flash" in progs["bg"]: progs["bg"]["u_impact_flash"].value = 0.0
    if "u_cam_fwd" in progs["bg"]: progs["bg"]["u_cam_fwd"].value = tuple(cam_fwd.tolist())
    if "u_res" in progs["bg"]: progs["bg"]["u_res"].value = (float(rw), float(rh))
    bg_vao.render(moderngl.TRIANGLE_STRIP)

    ctx.enable(moderngl.DEPTH_TEST)
    sh_tex.use(0)
    progs["origami"]["u_mvp"].write(mvp.tobytes())
    progs["origami"]["u_light_mvp"].write(light_mvp.tobytes())
    progs["origami"]["u_cam_pos"].value = tuple(eye.tolist())
    progs["origami"]["u_light_dir"].value = tuple(l_unit.tolist())
    if "u_beat" in progs["origami"]: progs["origami"]["u_beat"].value = 0.35
    if "u_glow_boost" in progs["origami"]: progs["origami"]["u_glow_boost"].value = 0.32
    if "u_split_beam" in progs["origami"]: progs["origami"]["u_split_beam"].value = 0.0
    progs["origami"]["u_shadow_map"].value = 0
    origami_vao.render(moderngl.TRIANGLES, vertices=vert_count)

    ctx.disable(moderngl.DEPTH_TEST)
    ba_fbo.use()
    hdr_tex.use(0)
    progs["bloom_ext"]["u_tex"].value = 0
    progs["bloom_ext"]["u_threshold"].value = 0.88
    progs["bloom_ext"]["u_intensity"].value = 0.16
    bloom_ext_vao.render(moderngl.TRIANGLE_STRIP)

    for _ in range(2):
        bb_fbo.use()
        ba_tex.use(0)
        progs["blur"]["u_tex"].value = 0
        progs["blur"]["u_dir"].value = (1.0, 0.0)
        blur_vao.render(moderngl.TRIANGLE_STRIP)
        ba_fbo.use()
        bb_tex.use(0)
        progs["blur"]["u_tex"].value = 0
        progs["blur"]["u_dir"].value = (0.0, 1.0)
        blur_vao.render(moderngl.TRIANGLE_STRIP)

    fin_fbo.use()
    hdr_tex.use(0)
    ba_tex.use(1)
    progs["comp"]["u_scene"].value = 0
    progs["comp"]["u_bloom"].value = 1
    if "u_time" in progs["comp"]: progs["comp"]["u_time"].value = 1.0
    if "u_impact_flash" in progs["comp"]: progs["comp"]["u_impact_flash"].value = 0.0
    if "u_res" in progs["comp"]: progs["comp"]["u_res"].value = (float(rw), float(rh))
    comp_vao.render(moderngl.TRIANGLE_STRIP)

    raw = np.frombuffer(fin_fbo.read(components=4), dtype=np.uint8).reshape(rh, rw, 4)[::-1]
    img = Image.fromarray(raw, mode="RGBA")
    if (rw, rh) != (width, height):
        img = img.resize((width, height), Image.Resampling.LANCZOS)

    for obj in (mesh_vbo, quad_vbo, shadow_vao, origami_vao, bg_vao, bloom_ext_vao, blur_vao, comp_vao, sh_tex, hdr_tex, ba_tex, bb_tex, fin_tex, sh_fbo, hdr_fbo, ba_fbo, bb_fbo, fin_fbo):
        obj.release()
    return img


def wrap_text(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        cand = f"{cur} {w}".strip()
        bb = draw.textbbox((0, 0), cand, font=font)
        if (bb[2] - bb[0]) <= max_w or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return "\n".join(lines)


def overlay_typography(img, fmt_key, title, subtitle, series_tag):
    w, h = img.size
    draw = ImageDraw.Draw(img)
    f_serif_b = r"C:\Windows\Fonts\georgiab.ttf" if os.path.exists(r"C:\Windows\Fonts\georgiab.ttf") else r"C:\Windows\Fonts\arialbd.ttf"
    f_serif = r"C:\Windows\Fonts\georgia.ttf" if os.path.exists(r"C:\Windows\Fonts\georgia.ttf") else f_serif_b
    f_sans = r"C:\Windows\Fonts\segoeui.ttf" if os.path.exists(r"C:\Windows\Fonts\segoeui.ttf") else f_serif
    ink = (14, 14, 16, 255)
    muted = (58, 56, 52, 235)

    if fmt_key == "16x9":
        font_tag = ImageFont.truetype(f_sans, 42)
        font_title = ImageFont.truetype(f_serif_b, 128)
        font_sub = ImageFont.truetype(f_serif, 52)
        margin_x = 170
        col_w = 1480
        t_wrap = wrap_text(draw, title, font_title, col_w)
        s_wrap = wrap_text(draw, subtitle, font_sub, col_w)
        # Left architectural plaque column leaving right 58% open for 3D origami sculpture
        draw.text((margin_x, 310), series_tag.upper(), font=font_tag, fill=muted)
        draw.line([(margin_x, 388), (margin_x + 260, 388)], fill=ink, width=4)
        draw.multiline_text((margin_x, 450), t_wrap, font=font_title, fill=ink, spacing=18)
        tb = draw.multiline_textbbox((margin_x, 450), t_wrap, font=font_title, spacing=18)
        y_sub = int(math.ceil(tb[3])) + 52
        draw.multiline_text((margin_x, y_sub), s_wrap, font=font_sub, fill=muted, spacing=14)
        draw.text((margin_x, h - 180), "ALGORHYTHM CHRONICLES  ·  VOL 4: THE BAYESIAN MIND", font=font_tag, fill=muted)
    else:
        scale = w / 3000.0
        font_tag = ImageFont.truetype(f_sans, int(44 * scale))
        font_title = ImageFont.truetype(f_serif_b, int(126 * scale))
        font_sub = ImageFont.truetype(f_serif, int(52 * scale))
        t_wrap = wrap_text(draw, title, font_title, int(w * 0.84))
        s_wrap = wrap_text(draw, subtitle, font_sub, int(w * 0.84))

        tb_tag = draw.textbbox((0, 0), series_tag.upper(), font=font_tag)
        draw.text(((w - (tb_tag[2] - tb_tag[0])) // 2, int(170 * scale)), series_tag.upper(), font=font_tag, fill=muted)

        tb_t = draw.multiline_textbbox((0, 0), t_wrap, font=font_title, align="center", spacing=14)
        draw.multiline_text(((w - (tb_t[2] - tb_t[0])) // 2, int(265 * scale)), t_wrap, font=font_title, fill=ink, align="center", spacing=14)

        tb_s = draw.multiline_textbbox((0, 0), s_wrap, font=font_sub, align="center")
        draw.multiline_text(((w - (tb_s[2] - tb_s[0])) // 2, h - int(320 * scale)), s_wrap, font=font_sub, fill=muted, align="center")

        foot = "ALGORHYTHM CHRONICLES  ·  RISHAV SAIGAL"
        fb = draw.textbbox((0, 0), foot, font=font_tag)
        draw.text(((w - (fb[2] - fb[0])) // 2, h - int(190 * scale)), foot, font=font_tag, fill=ink)
    return img.convert("RGB")


def generate_cover_bundle(track_dir, track_name, subtitle, shape_id, series_tag="THE STATISTICS SERIES · VOL 4"):
    os.makedirs(track_dir, exist_ok=True)
    ctx = moderngl.create_standalone_context()
    progs = {
        "shadow": ctx.program(vertex_shader=SHADOW_VERT, fragment_shader=SHADOW_FRAG),
        "bg": ctx.program(vertex_shader=QUAD_VERT, fragment_shader=BG_FRAG),
        "origami": ctx.program(vertex_shader=ORIGAMI_VERT, fragment_shader=ORIGAMI_FRAG),
        "bloom_ext": ctx.program(vertex_shader=QUAD_VERT, fragment_shader=BLOOM_EXTRACT_FRAG),
        "blur": ctx.program(vertex_shader=QUAD_VERT, fragment_shader=BLUR_FRAG),
        "comp": ctx.program(vertex_shader=QUAD_VERT, fragment_shader=COMPOSITE_FRAG),
    }
    outputs = []
    for fmt_key, w, h, tmpl in FORMATS:
        out_path = os.path.join(track_dir, tmpl.format(track=track_name))
        img = render_sculpture_rgba(ctx, progs, w, h, shape_id)
        rgb = overlay_typography(img, fmt_key, track_name, subtitle, series_tag)
        rgb.save(out_path, format="PNG")
        outputs.append(out_path)
        print(f"  [Cover {fmt_key}] Saved {out_path} ({w}x{h})", flush=True)
    ctx.release()
    return outputs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", required=True)
    parser.add_argument("--track", required=True)
    parser.add_argument("--subtitle", required=True)
    parser.add_argument("--shape", required=True)
    args = parser.parse_args()
    generate_cover_bundle(args.dir, args.track, args.subtitle, args.shape)


if __name__ == "__main__":
    main()
