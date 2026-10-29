"""Combo 05 (Music Director V2): Hardware GPU OpenGL 3.3 GLSL Raymarching & Synthwave Shader.

Theme 05: Liquid Neon Synthwave & Raymarched SDF Dreamscape (ModernGL 5.12 + PyCairo).
Output: outputs_v2_director/05_Director_ModernGL_Raymarched_Synthwave_30s.mp4
"""

from __future__ import annotations

import json
import math
import subprocess
import time
from pathlib import Path

import cairo
import moderngl
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ENGINE_DIR = Path(__file__).resolve().parent
SHOOTOUT_DIR = ENGINE_DIR.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
OUT_DIR = SHOOTOUT_DIR / "outputs_v2_director"

TELEMETRY_PATH = SHARED_DIR / "director_telemetry_30s.json"
AUDIO_WAV = SHARED_DIR / "audio_30s.wav"
W, H, FPS = 1920, 1080, 60

VERT_SHADER = """
#version 330
in vec2 in_vert;
out vec2 v_uv;
void main() {
    v_uv = in_vert * 0.5 + 0.5;
    gl_Position = vec4(in_vert, 0.0, 1.0);
}
"""

FRAG_SHADER = """
#version 330
in vec2 v_uv;
out vec4 f_color;

uniform float u_time;
uniform float u_rms;
uniform float u_bass;
uniform float u_beat;
uniform int u_shot;
uniform float u_shot_prog;

mat2 rot(float a) {
    float s = sin(a), c = cos(a);
    return mat2(c, -s, s, c);
}

void main() {
    vec2 uv = (v_uv - 0.5) * vec2(16.0/9.0, 1.0);
    float r = length(uv);
    float ang = atan(uv.y, uv.x);

    vec3 col = vec3(0.02, 0.03, 0.08);

    if (u_shot == 1 || u_shot == 2) {
        // Synthwave Aviation Horizon Sun & Volumetric Sky Grid
        float sun = smoothstep(0.42 + u_bass * 0.05, 0.38, length(uv - vec2(0.0, 0.08)));
        float stripes = step(0.15, sin((uv.y - u_time * 0.25) * 45.0));
        col += vec3(1.0, 0.55, 0.1) * sun * (0.65 + 0.35 * stripes);
        col += vec3(0.05, 0.65, 0.95) * (0.18 / (abs(uv.y + 0.12) + 0.06));
        if (uv.y < -0.12) {
            vec2 p = vec2(uv.x / abs(uv.y + 0.12), 1.0 / abs(uv.y + 0.12) + u_time * 3.5);
            float gx = smoothstep(0.08, 0.0, abs(fract(p.x * 0.6) - 0.5));
            float gy = smoothstep(0.08, 0.0, abs(fract(p.y * 0.6) - 0.5));
            col += vec3(0.95, 0.2, 0.6) * (gx + gy) * abs(uv.y + 0.12) * 1.4;
        }
    } else if (u_shot == 3 || u_shot == 4) {
        // Bioluminescent Cellular Lungs & Acoustic Shockwave Ripples
        vec2 p = uv * rot(sin(u_time * 0.5) * 0.2);
        float d1 = length(p - vec2(-0.32, 0.0)) - (0.28 + 0.04 * sin(u_time * 4.0 + p.y * 8.0));
        float d2 = length(p - vec2(0.32, 0.0)) - (0.28 + 0.04 * cos(u_time * 4.0 + p.y * 8.0));
        float lungs = smoothstep(0.08, -0.05, min(d1, d2));
        col += vec3(0.0, 0.85, 0.95) * lungs * 0.45;
        float ripple = sin(r * 28.0 - u_time * 12.0) * exp(-r * 1.8);
        col += vec3(0.98, 0.15, 0.38) * max(0.0, ripple) * (0.6 + u_rms * 0.8);
    } else if (u_shot == 5) {
        // Supernova Gold Burst ("I SURVIVED.")
        float rays = pow(max(0.0, cos(ang * 16.0 + u_time * 3.0)), 4.0);
        float core = 0.22 / (r + 0.08);
        col = vec3(0.12, 0.06, 0.01) + vec3(1.0, 0.82, 0.2) * (core + rays * 0.55 * (0.6 + u_beat));
    } else if (u_shot == 6) {
        // Chaos Interference -> Golden Blueprint Lattice
        float lock = clamp((u_shot_prog - 0.35) / 0.38, 0.0, 1.0);
        vec2 p = uv * (4.0 + 2.0 * lock);
        float chaos = sin(p.x * 3.0 + u_time * 4.0) * cos(p.y * 3.0 - u_time * 3.5);
        float grid = max(
            smoothstep(0.06, 0.0, abs(fract(p.x) - 0.5)),
            smoothstep(0.06, 0.0, abs(fract(p.y) - 0.5))
        );
        col += mix(vec3(0.75, 0.15, 0.85) * abs(chaos) * 0.5, vec3(0.1, 0.85, 0.95) * grid * 0.65, lock);
    } else {
        // Shot 7 [BEAT DROP]: Neon Laser Grid & Twin Gaussian Energy Waves
        float w1 = -0.05 + 0.28 * exp(-pow((uv.x + 0.35) * 3.2, 2.0)) * (0.7 + u_bass * 0.6);
        float w2 = -0.05 + 0.28 * exp(-pow((uv.x - 0.35) * 3.2, 2.0)) * (0.7 + u_rms * 0.6);
        float glow1 = 0.018 / (abs(uv.y - w1) + 0.012);
        float glow2 = 0.018 / (abs(uv.y - w2) + 0.012);
        col += vec3(0.05, 0.95, 0.65) * glow1 + vec3(0.1, 0.65, 1.0) * glow2;
        if (uv.y < -0.18) {
            vec2 gp = vec2(uv.x / abs(uv.y + 0.18), 1.0 / abs(uv.y + 0.18) + u_time * 5.0);
            float g = smoothstep(0.08, 0.0, abs(fract(gp.x * 0.5) - 0.5)) +
                      smoothstep(0.08, 0.0, abs(fract(gp.y * 0.5) - 0.5));
            col += vec3(0.0, 0.9, 0.7) * g * abs(uv.y + 0.18) * 1.2;
        }
    }

    // Vignette
    col *= smoothstep(1.35, 0.25, r);
    f_color = vec4(clamp(col, 0.0, 1.0), 1.0);
}
"""


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Create standalone Hardware OpenGL context
    gl_ctx = moderngl.create_standalone_context()
    prog = gl_ctx.program(vertex_shader=VERT_SHADER, fragment_shader=FRAG_SHADER)
    quad = np.array([-1.0, -1.0, 1.0, -1.0, -1.0, 1.0, 1.0, 1.0], dtype="f4")
    vbo = gl_ctx.buffer(quad.tobytes())
    vao = gl_ctx.simple_vertex_array(prog, vbo, "in_vert")
    fbo = gl_ctx.simple_framebuffer((W, H), components=4)
    fbo.use()

    try:
        font_title = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 32)
        font_sub = ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", 18)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 40)
        font_hero = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 124)
    except Exception:
        font_title = ImageFont.load_default()
        font_sub = font_title
        font_lyric = font_title
        font_hero = font_title

    silent_mp4 = OUT_DIR / "_silent_05.mp4"
    final_mp4 = OUT_DIR / "05_Director_ModernGL_Raymarched_Synthwave_30s.mp4"

    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{W}x{H}",
        "-pix_fmt", "rgba",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        str(silent_mp4),
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

    biplane_lines = data["geometry"]["biplane"]["lines"]
    lung_segs = data["geometry"]["lungs"]

    for frame in range(1800):
        t = frame / FPS
        rms = data["frames_60fps"]["rms"][frame]
        bass = data["frames_60fps"]["bass"][frame]
        beat_sec = data["meta"]["beat_sec"]
        beat_pulse = math.exp(-((t % beat_sec) / beat_sec) * 5.0)

        shot = data["shots"][-1]
        for s in data["shots"]:
            if s["start_sec"] <= t < s["end_sec"]:
                shot = s
                break
        sid = shot["id"]
        s_prog = max(0.0, min(1.0, (t - shot["start_sec"]) / max(0.01, shot["end_sec"] - shot["start_sec"])))

        # 1. Render Hardware GPU GLSL Fragment Shader
        prog["u_time"].value = float(t)
        prog["u_rms"].value = float(rms)
        prog["u_bass"].value = float(bass)
        prog["u_beat"].value = float(beat_pulse)
        prog["u_shot"].value = int(sid)
        prog["u_shot_prog"].value = float(s_prog)

        vao.render(moderngl.TRIANGLE_STRIP)
        raw_rgba = np.frombuffer(fbo.read(components=4), dtype=np.uint8).reshape((H, W, 4))
        # Flip Y from OpenGL bottom-left origin and convert to BGRA for PyCairo vector overlay
        bgra = np.ascontiguousarray(raw_rgba[::-1, :, [2, 1, 0, 3]])

        surface = cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_ARGB32, W, H, W * 4)
        ctx = cairo.Context(surface)
        ctx.save()
        ctx.translate(W * 0.5, H * 0.45)

        if sid in (1, 2):
            yaw = math.sin(t * 0.9) * 0.4 + 0.25
            for idx_l, ln in enumerate(biplane_lines):
                x1 = (ln[0] * math.cos(yaw) - ln[2] * math.sin(yaw)) * 340
                y1 = ln[1] * 340
                x2 = (ln[3] * math.cos(yaw) - ln[5] * math.sin(yaw)) * 340
                y2 = ln[4] * 340
                ctx.set_source_rgba(0.0, 0.96, 0.85 if idx_l >= 8 else 1.0, 0.9)
                ctx.set_line_width(3.0)
                ctx.move_to(x1, y1)
                ctx.line_to(x2, y2)
                ctx.stroke()
        elif sid in (3, 4):
            for seg in lung_segs:
                ctx.set_source_rgba(1.0, 0.18, 0.45 if seg["depth"] >= 3 else 0.95, 0.85)
                ctx.set_line_width(max(1.8, (6 - seg["depth"]) * 1.9))
                ctx.move_to(seg["x1"] * 400, seg["y1"] * 360)
                ctx.line_to(seg["x2"] * 400, seg["y2"] * 360)
                ctx.stroke()

        ctx.restore()
        surface.flush()

        rgba = bgra[:, :, [2, 1, 0, 3]]
        pil_img = Image.fromarray(rgba, mode="RGBA")
        draw = ImageDraw.Draw(pil_img)

        # Top Synthwave HUD Header
        draw.rounded_rectangle([48, 36, W - 48, 118], radius=12, fill=(6, 10, 26, 195), outline=(0, 245, 212, 220), width=2)
        draw.text((76, 46), f"05 · HARDWARE OPENGL 3.3 RAYMARCHED SYNTHWAVE · {shot['bars']}", font=font_sub, fill=(0, 245, 212, 255))
        draw.text((76, 70), shot["title"], font=font_title, fill=(248, 250, 252, 255))
        draw.text((W - 640, 62), shot["math_badge"], font=font_sub, fill=(253, 224, 71, 255))

        if sid == 5:
            bbox = draw.textbbox((0, 0), "I SURVIVED.", font=font_hero)
            draw.text(((W - (bbox[2] - bbox[0])) // 2, 430), "I SURVIVED.", font=font_hero, fill=(254, 240, 138, 255))

        active_seg = None
        for seg in data["segments"]:
            if seg["start"] - 0.15 <= t <= seg["end"] + 0.35:
                active_seg = seg
                break

        if active_seg and sid != 5:
            draw.rounded_rectangle([140, H - 148, W - 140, H - 54], radius=16, fill=(6, 10, 26, 210), outline=(244, 63, 94, 220), width=2)
            words = active_seg["words"]
            total_txt = " ".join(w["word"] for w in words)
            tb = draw.textbbox((0, 0), total_txt, font=font_lyric)
            cur_x = (W - (tb[2] - tb[0])) // 2
            for w in words:
                is_cur = w["start"] <= t <= w["end"] + 0.12
                is_past = t > w["end"] + 0.12
                col = (0, 245, 212, 255) if is_cur else ((248, 250, 252, 255) if is_past else (148, 163, 184, 180))
                draw.text((cur_x, H - 124), w["word"], font=font_lyric, fill=col)
                wb = draw.textbbox((0, 0), w["word"] + " ", font=font_lyric)
                cur_x += wb[2] - wb[0]

        proc.stdin.write(pil_img.tobytes())

    proc.stdin.close()
    proc.wait()

    subprocess.run(
        [
            "ffmpeg", "-y",
            "-i", str(silent_mp4),
            "-i", str(AUDIO_WAV),
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "320k",
            "-shortest",
            str(final_mp4),
        ],
        check=True,
        capture_output=True,
    )
    if silent_mp4.exists():
        silent_mp4.unlink()
    dt = time.time() - t0
    print(f"[DONE] {final_mp4.name} in {dt:.1f}s ({1800 / dt:.1f} fps)")


if __name__ == "__main__":
    main()

