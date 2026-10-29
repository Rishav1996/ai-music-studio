"""Round 3 — 05_MV_ModernGL_3D_CyberHumanoid_30s.mp4
Anyma / Afterlife Giant 3D Raymarched Cyber-Humanoid & Laser Temple Music Video (ModernGL Hardware OpenGL 3.3 + PyCairo).
- Hardware GPU GLSL shader raymarches a giant 3D articulated humanoid figure (head with glowing visor,
  torso with pulsing heart core, articulated arms, wings, and audio-reactive neon temple floor),
  composited with luminous character storytelling & diegetic concert lyrics.
- ZERO HUD bars, ZERO subtitle boxes.
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
import time
from pathlib import Path

import cv2
import moderngl
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ENGINE_DIR = Path(__file__).resolve().parent
SHOOTOUT_DIR = ENGINE_DIR.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
OUT_DIR = SHOOTOUT_DIR / "outputs_v3_character_mv"
sys.path.insert(0, str(SHARED_DIR))

from character_world_rig import render_character_world_frame

TELEMETRY_PATH = SHARED_DIR / "director_telemetry_30s.json"
AUDIO_WAV = SHARED_DIR / "audio_30s.wav"
W, H, FPS = 1920, 1080, 60

VERTEX_SHADER = """
#version 330
in vec2 in_vert;
out vec2 uv;
void main() {
    uv = in_vert;
    gl_Position = vec4(in_vert, 0.0, 1.0);
}
"""

FRAGMENT_SHADER = """
#version 330
in vec2 uv;
out vec4 fragColor;

uniform float u_time;
uniform float u_kick;
uniform float u_snare;
uniform int u_shot;

float smin(float a, float b, float k) {
    float h = clamp(0.5 + 0.5 * (b - a) / k, 0.0, 1.0);
    return mix(b, a, h) - k * h * (1.0 - h);
}

float sdCapsule(vec3 p, vec3 a, vec3 b, float r) {
    vec3 pa = p - a, ba = b - a;
    float h = clamp(dot(pa, ba) / dot(ba, ba), 0.0, 1.0);
    return length(pa - ba * h) - r;
}

float mapHumanoid(vec3 p) {
    float bob = sin(u_time * 12.532) * 0.08;
    // Head
    float dHead = length(p - vec3(0.0, 0.72 + bob, 0.0)) - 0.24;
    // Torso
    float dTorso = sdCapsule(p, vec3(0.0, -0.15, 0.0), vec3(0.0, 0.42 + bob * 0.5, 0.0), 0.26);
    float d = smin(dHead, dTorso, 0.08);

    // Articulated Arms
    float armLift = (u_shot == 5) ? 0.65 : ((u_shot >= 6) ? 0.35 : 0.05);
    float dArmL = sdCapsule(p, vec3(-0.28, 0.36, 0.0), vec3(-0.85, 0.15 + armLift + bob, 0.15), 0.11);
    float dArmR = sdCapsule(p, vec3(0.28, 0.36, 0.0), vec3(0.85, 0.15 + armLift + bob, 0.15), 0.11);
    d = smin(d, min(dArmL, dArmR), 0.06);

    // Giant Wings in Shot 2 & Shot 5
    if (u_shot == 2 || u_shot == 5) {
        float flap = sin(u_time * 8.0) * 0.25;
        float dWingL = sdCapsule(p, vec3(-0.2, 0.35, -0.1), vec3(-1.65, 0.75 + flap, -0.35), 0.14);
        float dWingR = sdCapsule(p, vec3(0.2, 0.35, -0.1), vec3(1.65, 0.75 + flap, -0.35), 0.14);
        d = smin(d, min(dWingL, dWingR), 0.12);
    }
    return d;
}

void main() {
    vec2 p = uv * vec2(1.7778, 1.0);
    vec3 ro = vec3(sin(u_time * 0.6) * 0.35, 0.18, 2.65 - u_kick * 0.22);
    vec3 rd = normalize(vec3(p, -1.45));

    float t = 0.0;
    float glow = 0.0;
    float hit = 0.0;
    for (int i = 0; i < 48; i++) {
        vec3 pos = ro + rd * t;
        float d = mapHumanoid(pos);
        glow += 0.014 / (0.025 + abs(d));
        if (d < 0.004) {
            hit = 1.0;
            break;
        }
        t += d * 0.75;
        if (t > 6.0) break;
    }

    // Synthwave / Afterlife Laser Temple Grid Floor & Sky
    vec3 colTop = (u_shot == 3 || u_shot == 4) ? vec3(0.18, 0.02, 0.08) : (u_shot == 5 ? vec3(0.35, 0.22, 0.02) : vec3(0.03, 0.08, 0.18));
    vec3 colBot = (u_shot == 3 || u_shot == 4) ? vec3(0.55, 0.06, 0.18) : (u_shot == 5 ? vec3(0.95, 0.65, 0.12) : vec3(0.06, 0.38, 0.52));
    vec3 col = mix(colBot, colTop, clamp(uv.y * 0.5 + 0.5, 0.0, 1.0));

    // Laser horizon waves
    float wave = sin(p.x * 6.0 + u_time * 5.0) * (0.08 + u_kick * 0.12);
    float beam = 0.018 / (0.01 + abs(p.y + 0.45 - wave));
    vec3 glowCol = (u_shot == 3 || u_shot == 4) ? vec3(1.0, 0.18, 0.38) : (u_shot == 5 ? vec3(1.0, 0.88, 0.25) : vec3(0.12, 0.88, 0.72));
    col += glowCol * (glow * (0.38 + u_kick * 0.35 + u_snare * 0.15) + beam * 0.65);
    if (hit > 0.5) {
        col += glowCol * (0.55 + u_snare * 0.20);
    }

    fragColor = vec4(clamp(col, 0.0, 1.0), 1.0);
}
"""


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    spec_24 = data["frames_60fps"]["spectrum_24"]

    ctx_gl = moderngl.create_standalone_context()
    prog = ctx_gl.program(vertex_shader=VERTEX_SHADER, fragment_shader=FRAGMENT_SHADER)
    quad = np.array([-1.0, -1.0, 1.0, -1.0, -1.0, 1.0, 1.0, 1.0], dtype="f4")
    vbo = ctx_gl.buffer(quad.tobytes())
    vao = ctx_gl.simple_vertex_array(prog, vbo, "in_vert")
    fbo = ctx_gl.simple_framebuffer((W // 2, H // 2))
    fbo.use()

    try:
        font_hero = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 108)
        font_lyric = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 44)
    except Exception:
        font_hero = ImageFont.load_default()
        font_lyric = font_hero

    silent_mp4 = OUT_DIR / "_silent_05_mv.mp4"
    final_mp4 = OUT_DIR / "05_MV_ModernGL_3D_CyberHumanoid_30s.mp4"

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

    for frame in range(1800):
        t = frame / FPS
        kick = float(data["frames_60fps"]["kick_env"][frame])
        snare = float(data["frames_60fps"]["snare_env"][frame])
        rms = float(data["frames_60fps"]["rms"][frame])

        shot = data["shots"][0]
        for s in data["shots"]:
            if s["start_sec"] <= t <= s["end_sec"]:
                shot = s
                break
        s_id = shot["id"]

        if "u_time" in prog:
            prog["u_time"].value = t
        if "u_kick" in prog:
            prog["u_kick"].value = kick
        if "u_snare" in prog:
            prog["u_snare"].value = snare
        if "u_shot" in prog:
            prog["u_shot"].value = s_id
        vao.render(moderngl.TRIANGLE_STRIP)

        raw = fbo.read(components=3)
        gl_rgb = np.frombuffer(raw, dtype=np.uint8).reshape((H // 2, W // 2, 3))[::-1]
        gl_up = cv2.resize(gl_rgb, (W, H), interpolation=cv2.INTER_LINEAR)

        # Render articulated neon-hologram character & props layer
        char_rgba = render_character_world_frame(
            shot_id=s_id,
            frame=frame,
            t=t,
            kick=kick,
            snare=snare,
            rms=rms,
            spectrum_24=spec_24,
            theme="particle_mask",
            draw_bg=False,
        )
        char_rgb = char_rgba[:, :, :3]
        char_alpha = (char_rgba[:, :, 3:4].astype(np.float32) / 255.0) * 0.85
        char_glow = cv2.GaussianBlur(char_rgb, (15, 15), 4.0)

        comp_rgb = np.clip(
            gl_up.astype(np.float32) * (1.0 - char_alpha * 0.45)
            + char_rgb.astype(np.float32) * char_alpha
            + char_glow.astype(np.float32) * 0.45,
            0, 255,
        ).astype(np.uint8)

        active_seg = ""
        for seg in data["segments"]:
            if seg["start"] <= t <= seg["end"]:
                active_seg = seg["text"]
                break

        pil_img = Image.fromarray(comp_rgb).convert("RGBA")
        draw = ImageDraw.Draw(pil_img)
        if s_id == 5:
            txt = "I SURVIVED."
            bbox = draw.textbbox((0, 0), txt, font=font_hero)
            tw = bbox[2] - bbox[0]
            draw.text(((W - tw) // 2, int(H * 0.78 - kick * 14)), txt, font=font_hero, fill=(255, 240, 120, 245))
        elif active_seg:
            bbox = draw.textbbox((0, 0), active_seg, font=font_lyric)
            tw = bbox[2] - bbox[0]
            tx, ty = (W - tw) // 2, int(H * 0.86 - kick * 8)
            for ox, oy in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
                draw.text((tx + ox, ty + oy), active_seg, font=font_lyric, fill=(4, 8, 18, 220))
            draw.text((tx, ty), active_seg, font=font_lyric, fill=(235, 250, 255, 250))

        proc.stdin.write(np.array(pil_img, dtype=np.uint8).tobytes())
        if frame % 300 == 0 and frame > 0:
            print(f"  [05 ModernGL 3D Humanoid MV] {frame}/1800 frames ({frame / (time.time() - t0):.1f} fps)", flush=True)

    proc.stdin.close()
    proc.wait()

    subprocess.run(
        [
            "ffmpeg", "-y",
            "-i", str(silent_mp4),
            "-i", str(AUDIO_WAV),
            "-c:v", "copy",
            "-c:a", "aac",
            "-b:a", "320k",
            "-shortest",
            str(final_mp4),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    silent_mp4.unlink(missing_ok=True)
    print(f"[DONE] 05_MV_ModernGL_3D_CyberHumanoid_30s.mp4 rendered in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()

