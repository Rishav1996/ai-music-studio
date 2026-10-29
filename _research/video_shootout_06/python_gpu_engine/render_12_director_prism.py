"""Combo 12 (Music Director V2 - NEW): 12-Tone Chromagram Optical Prism & Harmonic Cymatics.

Theme 12: Pink-Floyd Optical Dispersion Prism, 12-Semitone Chromagram Rays & Cymatic Mandalas.
Output: outputs_v2_director/12_Director_Chromagram_Prism_Cymatics_30s.mp4
"""

from __future__ import annotations

import colorsys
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
uniform float u_harm;
uniform float u_perc;
uniform int u_shot;

void main() {
    vec2 uv = (v_uv - 0.5) * vec2(16.0/9.0, 1.0);
    float r = length(uv);
    float a = atan(uv.y, uv.x);

    // Cymatic Chladni Standing Wave Interference Pattern
    float m = float(u_shot) + 2.0;
    float n = 5.0;
    float chladni = cos(n * uv.x * 4.5 + u_time) * cos(m * uv.y * 4.5 - u_time) -
                    cos(m * uv.x * 4.5 - u_time) * cos(n * uv.y * 4.5 + u_time);
    float wave = exp(-abs(chladni) * (4.5 - u_harm * 2.0)) * (0.35 + u_harm * 0.45);

    // Polar Harmonic Rose
    float rose = abs(sin(a * 6.0 + u_time * 1.5) * cos(r * 14.0 - u_time * 4.0));
    float ring = smoothstep(0.12, 0.0, abs(r - (0.35 + u_perc * 0.12))) * 0.45;

    vec3 col = vec3(0.015, 0.02, 0.045);
    col += vec3(0.15, 0.55, 0.95) * wave * 0.55;
    col += vec3(0.85, 0.25, 0.65) * ring * (0.5 + 0.5 * rose);
    col *= smoothstep(1.35, 0.2, r);
    f_color = vec4(clamp(col, 0.0, 1.0), 1.0);
}
"""

PITCH_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    gl_ctx = moderngl.create_standalone_context()
    prog = gl_ctx.program(vertex_shader=VERT_SHADER, fragment_shader=FRAG_SHADER)
    quad = np.array([-1.0, -1.0, 1.0, -1.0, -1.0, 1.0, 1.0, 1.0], dtype="f4")
    vbo = gl_ctx.buffer(quad.tobytes())
    vao = gl_ctx.simple_vertex_array(prog, vbo, "in_vert")
    fbo = gl_ctx.simple_framebuffer((W, H), components=4)
    fbo.use()

    try:
        font_title = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 32)
        font_sub = ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", 17)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 40)
        font_hero = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 124)
    except Exception:
        font_title = ImageFont.load_default()
        font_sub = font_title
        font_lyric = font_title
        font_hero = font_title

    silent_mp4 = OUT_DIR / "_silent_12.mp4"
    final_mp4 = OUT_DIR / "12_Director_Chromagram_Prism_Cymatics_30s.mp4"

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

    chroma_all = data["frames_60fps"]["chroma"]

    for frame in range(1800):
        t = frame / FPS
        harm = data["frames_60fps"]["harmonic"][frame]
        perc = data["frames_60fps"]["percussive"][frame]
        beat_sec = data["meta"]["beat_sec"]
        beat_pulse = math.exp(-((t % beat_sec) / beat_sec) * 5.0)

        shot = data["shots"][-1]
        for s in data["shots"]:
            if s["start_sec"] <= t < s["end_sec"]:
                shot = s
                break
        sid = shot["id"]

        prog["u_time"].value = float(t)
        prog["u_harm"].value = float(harm)
        prog["u_perc"].value = float(perc)
        prog["u_shot"].value = int(sid)

        vao.render(moderngl.TRIANGLE_STRIP)
        raw_rgba = np.frombuffer(fbo.read(components=4), dtype=np.uint8).reshape((H, W, 4))
        bgra = np.ascontiguousarray(raw_rgba[::-1, :, [2, 1, 0, 3]])

        surface = cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_ARGB32, W, H, W * 4)
        ctx = cairo.Context(surface)
        ctx.save()
        ctx.translate(W * 0.5, H * 0.46)

        # Incoming Coherent Light Beam from Left ("Biased Clinical Noise")
        ctx.move_to(-880, 120 + math.sin(t * 3.0) * 25)
        ctx.line_to(-95, 10)
        ctx.set_source_rgba(1.0, 1.0, 1.0, 0.85)
        ctx.set_line_width(6.0 + perc * 8.0)
        ctx.stroke()

        # Central Crystalline Randomization Prism
        prism_scale = 1.0 + beat_pulse * 0.12
        ctx.save()
        ctx.scale(prism_scale, prism_scale)
        ctx.move_to(0, -155)
        ctx.line_to(-140, 105)
        ctx.line_to(140, 105)
        ctx.close_path()
        ctx.set_source_rgba(0.85, 0.95, 1.0, 0.15)
        ctx.fill_preserve()
        ctx.set_source_rgba(0.95, 0.98, 1.0, 0.95)
        ctx.set_line_width(4.5)
        ctx.stroke()
        ctx.restore()

        # 12 Refracted Chromagram Rainbow Spectrum Rays on Right!
        for p_idx in range(12):
            c_val = chroma_all[p_idx][frame]
            hue = p_idx / 12.0
            r_col, g_col, b_col = colorsys.hsv_to_rgb(hue, 0.85, 1.0)
            y_start = -55 + p_idx * 10
            ang = -0.36 + p_idx * 0.068
            ray_len = 280 + c_val * 540
            x_end = 75 + math.cos(ang) * ray_len
            y_end = y_start + math.sin(ang) * ray_len

            ctx.move_to(75, y_start)
            ctx.line_to(x_end, y_end)
            ctx.set_source_rgba(r_col, g_col, b_col, 0.55 + c_val * 0.45)
            ctx.set_line_width(3.0 + c_val * 10.0)
            ctx.stroke()

            # Glowing endpoint orb
            ctx.arc(x_end, y_end, 4.0 + c_val * 8.0, 0, math.pi * 2)
            ctx.fill()

        # Polar 12-Semitone Cymatic Mandala Ring around Prism
        for p_idx in range(12):
            c_val = chroma_all[p_idx][frame]
            ang = (p_idx / 12.0) * math.pi * 2 - math.pi * 0.5 + t * 0.3
            r_col, g_col, b_col = colorsys.hsv_to_rgb(p_idx / 12.0, 0.8, 1.0)
            r_in = 195
            r_out = 195 + c_val * 95
            ctx.move_to(math.cos(ang) * r_in, math.sin(ang) * r_in)
            ctx.line_to(math.cos(ang) * r_out, math.sin(ang) * r_out)
            ctx.set_source_rgba(r_col, g_col, b_col, 0.85)
            ctx.set_line_width(8.0)
            ctx.stroke()

        ctx.restore()
        surface.flush()

        rgba = bgra[:, :, [2, 1, 0, 3]]
        pil_img = Image.fromarray(rgba, mode="RGBA")
        draw = ImageDraw.Draw(pil_img)

        draw.rounded_rectangle([48, 36, W - 48, 118], radius=12, fill=(8, 10, 24, 210), outline=(255, 255, 255, 180), width=2)
        draw.text((76, 46), f"12 · 12-TONE CHROMAGRAM PRISM & HARMONIC CYMATICS · {shot['bars']}", font=font_sub, fill=(56, 189, 248, 255))
        draw.text((76, 70), shot["title"], font=font_title, fill=(255, 255, 255, 255))
        draw.text((W - 650, 62), shot["math_badge"], font=font_sub, fill=(253, 224, 71, 255))

        if sid == 5:
            bbox = draw.textbbox((0, 0), "I SURVIVED.", font=font_hero)
            draw.text(((W - (bbox[2] - bbox[0])) // 2, 430), "I SURVIVED.", font=font_hero, fill=(255, 255, 255, 255))

        active_seg = None
        for seg in data["segments"]:
            if seg["start"] - 0.15 <= t <= seg["end"] + 0.35:
                active_seg = seg
                break

        if active_seg and sid != 5:
            draw.rounded_rectangle([140, H - 148, W - 140, H - 54], radius=16, fill=(8, 10, 24, 220), outline=(56, 189, 248, 220), width=2)
            words = active_seg["words"]
            total_txt = " ".join(w["word"] for w in words)
            tb = draw.textbbox((0, 0), total_txt, font=font_lyric)
            cur_x = (W - (tb[2] - tb[0])) // 2
            for w in words:
                is_cur = w["start"] <= t <= w["end"] + 0.12
                is_past = t > w["end"] + 0.12
                col = (253, 224, 71, 255) if is_cur else ((255, 255, 255, 255) if is_past else (148, 163, 184, 180))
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

