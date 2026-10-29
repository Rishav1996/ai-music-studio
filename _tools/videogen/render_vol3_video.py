"""
Master 1-Million Dot Pure Black & White (Monochrome Binary) Music Video Renderer:
Volume 3 ("The Pattern Seekers") — Tracks 01 through 06.
Full HD 1080p60, hardware NVENC encoding, kinetic typography negative-space shielding.
"""

import argparse
import json
import math
import os
import subprocess
import sys
import time

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")
import moderngl
import numpy as np
from numba import njit, prange

import point_cloud_atlas_vol3 as pca
from lyric_builder import build_segment_plate
from telemetry_generator import extract_track_telemetry

WIDTH, HEIGHT = 1920, 1080
FPS = 60
N_POINTS = 1000000

BASE_VOL3 = r"The Statistics Series/Vol 3 - The Pattern Seekers"

TRACK_CONFIGS = {
    1: {
        "title": "Regression to Mediocrity",
        "audio": os.path.join(BASE_VOL3, "01 - Regression to Mediocrity", "Regression to Mediocrity.mp3"),
        "timeline": os.path.join(BASE_VOL3, "01 - Regression to Mediocrity", "audio_timeline.json"),
        "out_mp4": os.path.join(BASE_VOL3, "01 - Regression to Mediocrity", "Regression to Mediocrity (Official Video 1080p60).mp4"),
        "acts": [
            (0.0, 30.0, pca.sample_galton_seeds_columns),
            (30.0, 80.0, pca.sample_galton_scatter),
            (80.0, 130.0, pca.sample_galton_regression_slope),
            (130.0, 999.0, pca.sample_galton_leveler),
        ]
    },
    2: {
        "title": "The Average Body",
        "audio": os.path.join(BASE_VOL3, "02 - The Average Body", "The Average Body.mp3"),
        "timeline": os.path.join(BASE_VOL3, "02 - The Average Body", "audio_timeline.json"),
        "out_mp4": os.path.join(BASE_VOL3, "02 - The Average Body", "The Average Body (Official Video 1080p60).mp4"),
        "acts": [
            (0.0, 30.0, pca.sample_quetelet_telescope),
            (30.0, 80.0, pca.sample_quetelet_gaussian_error),
            (80.0, 130.0, pca.sample_quetelet_scales),
            (130.0, 999.0, pca.sample_quetelet_homme_moyen),
        ]
    },
    3: {
        "title": "The Lamp and the Graph",
        "audio": os.path.join(BASE_VOL3, "03 - The Lamp and the Graph", "The Lamp and the Graph.mp3"),
        "timeline": os.path.join(BASE_VOL3, "03 - The Lamp and the Graph", "audio_timeline.json"),
        "out_mp4": os.path.join(BASE_VOL3, "03 - The Lamp and the Graph", "The Lamp and the Graph (Official Video 1080p60).mp4"),
        "acts": [
            (0.0, 30.0, pca.sample_nightingale_barracks),
            (30.0, 80.0, pca.sample_nightingale_lantern),
            (80.0, 135.0, pca.sample_nightingale_rose),
            (135.0, 999.0, pca.sample_nightingale_pipes),
        ]
    },
    4: {
        "title": "The Binary of Being",
        "audio": os.path.join(BASE_VOL3, "04 - The Binary of Being", "The Binary of Being.mp3"),
        "timeline": os.path.join(BASE_VOL3, "04 - The Binary of Being", "audio_timeline.json"),
        "out_mp4": os.path.join(BASE_VOL3, "04 - The Binary of Being", "The Binary of Being (Official Video 1080p60).mp4"),
        "acts": [
            (0.0, 35.0, pca.sample_cox_cardiac_pulse),
            (35.0, 85.0, pca.sample_cox_binary_gates),
            (85.0, 999.0, pca.sample_cox_sigmoid_ribbon),
        ]
    },
    5: {
        "title": "Fisher's Son-in-Law",
        "audio": os.path.join(BASE_VOL3, "05 - Fisher's Son-in-Law", "Fisher's Son-in-Law (Acoustic).mp3"),
        "timeline": os.path.join(BASE_VOL3, "05 - Fisher's Son-in-Law", "audio_timeline.json"),
        "out_mp4": os.path.join(BASE_VOL3, "05 - Fisher's Son-in-Law", "Fisher's Son-in-Law (Official Video 1080p60).mp4"),
        "acts": [
            (0.0, 35.0, pca.sample_box_bunker_textbook),
            (35.0, 85.0, pca.sample_box_wedding_rings),
            (85.0, 999.0, pca.sample_box_response_surface),
        ]
    },
    6: {
        "title": "Your Score",
        "audio": os.path.join(BASE_VOL3, "06 - Your Score", "Your Score.mp3"),
        "timeline": os.path.join(BASE_VOL3, "06 - Your Score", "audio_timeline.json"),
        "out_mp4": os.path.join(BASE_VOL3, "06 - Your Score", "Your Score (Official Video 1080p60).mp4"),
        "acts": [
            (0.0, 35.0, pca.sample_score_terminal),
            (35.0, 90.0, pca.sample_score_confusion_matrix),
            (90.0, 999.0, pca.sample_score_barrier_shatter),
        ]
    },
}


# ==============================================================================
# NUMBA 1M POINT JIT MORPHING & PROJECTOR
# ==============================================================================
@njit(fastmath=True, inline="always")
def prand_fast(i):
    n = (i ^ 61) ^ (i >> 16)
    n = (n + (n << 3)) & 0xFFFFFFFF
    n = n ^ (n >> 4)
    n = (n * 0x27d4eb2d) & 0xFFFFFFFF
    n = n ^ (n >> 15)
    return (n & 0x00FFFFFF) / 16777216.0


@njit(fastmath=True, parallel=True)
def morph_and_project_1m(
    pos_cur, pos_target, out_vbo,
    t, kick, rms,
    blend_weight,
    has_text, text_cx, text_cy, text_hw, text_hh,
    active_word_cx, active_word_cy, word_pulse
):
    n = pos_cur.shape[0]
    cam_z = 3.25
    fov = 1.35
    aspect = 16.0 / 9.0

    for i in prange(n):
        u = (i + 0.5) / n
        sd = prand_fast(i)

        # 1. Morph interpolation
        tx = pos_cur[i, 0] * (1.0 - blend_weight) + pos_target[i, 0] * blend_weight
        ty = pos_cur[i, 1] * (1.0 - blend_weight) + pos_target[i, 1] * blend_weight
        tz = pos_cur[i, 2] * (1.0 - blend_weight) + pos_target[i, 2] * blend_weight

        # Mid-blend turbulence
        if 0.02 < blend_weight < 0.98:
            turb_scale = math.sin(blend_weight * 3.14159265) * (0.28 + kick * 0.35)
            ang_t = u * 62.8 + t * 4.0
            tx += math.cos(ang_t) * turb_scale
            ty += math.sin(ang_t) * turb_scale * 0.7
            tz += math.sin(ang_t * 1.5) * turb_scale

        # Gentle Brownian drift
        drift_ang = sd * 6.2831853 + t * 1.8
        drift_r = 0.015 + 0.025 * kick
        tx += math.cos(drift_ang) * drift_r
        ty += math.sin(drift_ang) * drift_r

        # 2. 3D Perspective Projection
        depth = cam_z - tz
        if depth < 0.20:
            depth = 0.20
        ndc_x = (tx * fov / depth) / aspect
        ndc_y = ty * fov / depth

        # 3. Typography Repulsion Pocket
        if has_text > 0.5:
            dx = ndc_x - text_cx
            dy = ndc_y - text_cy
            if abs(dx) < text_hw and abs(dy) < text_hh:
                push_x = math.copysign(text_hw - abs(dx) + 0.02, dx)
                push_y = math.copysign(text_hh - abs(dy) + 0.02, dy)
                if abs(push_x) < abs(push_y):
                    ndc_x += push_x
                else:
                    ndc_y += push_y

            # Active Sung Word Ripple Pulse
            if word_pulse > 0.01:
                w_dx = ndc_x - active_word_cx
                w_dy = ndc_y - active_word_cy
                w_dist = math.sqrt(w_dx * w_dx + w_dy * w_dy)
                if 0.001 < w_dist < 0.45:
                    repel = (1.0 - w_dist / 0.45) * word_pulse * 0.12
                    ndc_x += (w_dx / w_dist) * repel
                    ndc_y += (w_dy / w_dist) * repel

        # 4. Point size
        psize = (1.8 + 1.2 * sd) * (1.5 / depth)
        if psize < 1.4:
            psize = 1.4
        elif psize > 4.5:
            psize = 4.5

        out_vbo[i, 0] = ndc_x
        out_vbo[i, 1] = ndc_y
        out_vbo[i, 2] = psize


# ==============================================================================
# GLSL SHADERS (STRICT BINARY BLACK & WHITE)
# ==============================================================================
POINT_VERT = """
#version 330
in vec2 in_pos;
in float in_size;
out float v_size;
void main() {
    gl_Position = vec4(in_pos, 0.0, 1.0);
    gl_PointSize = in_size;
    v_size = in_size;
}
"""

POINT_FRAG = """
#version 330
in float v_size;
out vec4 fragColor;
void main() {
    vec2 coord = gl_PointCoord - vec2(0.5);
    if (length(coord) > 0.5) discard;
    fragColor = vec4(0.0, 0.0, 0.0, 1.0); // PURE BLACK
}
"""

QUAD_VERT = """
#version 330
in vec2 in_pos;
out vec2 v_uv;
void main() {
    v_uv = in_pos * 0.5 + 0.5;
    gl_Position = vec4(in_pos, 0.0, 1.0);
}
"""

COMPOSITE_FRAG = """
#version 330
in vec2 v_uv;
out vec4 fragColor;

uniform sampler2D u_dots_tex;
uniform sampler2D u_lyric_tex;
uniform float u_seg_alpha;
uniform float u_time;
uniform float u_duration;

void main() {
    vec2 uv = v_uv;
    vec4 dot_col = texture(u_dots_tex, uv);
    float canvas = dot_col.r; // 1.0 White, 0.0 Black dot

    vec4 lyr = texture(u_lyric_tex, uv);
    float glyph = lyr.r;
    float rule_line = lyr.a;

    if (u_seg_alpha > 0.05) {
        if (glyph > 0.35 || rule_line > 0.35) {
            canvas = 0.0; // Burn typography to PURE BLACK
        }
    }

    // Strict Binary Thresholding
    float binary_val = (canvas > 0.5) ? 1.0 : 0.0;

    // Smooth head & tail fade
    if (u_time < 0.6) {
        float f = u_time / 0.6;
        binary_val = (binary_val < 0.5) ? (f > 0.5 ? 0.0 : 1.0) : 1.0;
    }
    if (u_time > (u_duration - 1.4)) {
        float f = (u_duration - u_time) / 1.4;
        binary_val = (binary_val < 0.5) ? (f > 0.5 ? 0.0 : 1.0) : 1.0;
    }

    fragColor = vec4(vec3(binary_val), 1.0);
}
"""


def spawn_ffmpeg_encoder(out_path: str, audio_path: str, title: str) -> subprocess.Popen:
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}", "-pix_fmt", "bgr24", "-r", str(FPS),
        "-i", "-",
        "-i", audio_path,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "h264_nvenc", "-preset", "p4", "-cq", "18",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k",
        "-metadata:g", f"title={title} (1-Million Dot Pure B&W Official Video)",
        "-metadata:g", "artist=Rishav Saigal",
        "-metadata:g", "copyright=2026 Rishav Saigal",
        "-metadata:g", "genre=Avant-Garde Monochrome Point Cloud Video",
        "-shortest", out_path
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)


def render_track(track_id: int, max_frames: int = None):
    cfg = TRACK_CONFIGS[track_id]
    title = cfg["title"]
    audio_path = cfg["audio"]
    timeline_path = cfg["timeline"]
    out_mp4 = cfg["out_mp4"]
    acts = cfg["acts"]

    print("=" * 80)
    print(f"RENDERING TRACK {track_id:02d}: {title}")
    print(f"Audio: {audio_path}")
    print(f"Output: {out_mp4}")
    print("=" * 80)

    # 1. Telemetry
    telem = extract_track_telemetry(audio_path, timeline_path)
    f60 = telem["frames_60fps"]
    total_frames = len(f60["rms"]) if max_frames is None else min(max_frames, len(f60["rms"]))
    duration_sec = telem["meta"]["duration_sec"]
    print(f"Loaded {total_frames} frames ({total_frames / FPS:.2f}s).")

    # 2. Pre-render lyric plates
    seg_plates = []
    for seg in telem["segments"]:
        rgba, windows, bbox = build_segment_plate(seg)
        seg_plates.append({
            "start": seg["start"],
            "end": seg["end"],
            "rgba": rgba,
            "word_windows": windows,
            "bbox": bbox,
        })
    print(f"Pre-rendered all {len(seg_plates)} lyric plates.")

    # 3. ModernGL Setup
    ctx = moderngl.create_context(standalone=True)
    ctx.enable(moderngl.PROGRAM_POINT_SIZE)
    ctx.disable(moderngl.BLEND)

    dots_tex = ctx.texture((WIDTH, HEIGHT), 3, dtype="f1")
    dots_fbo = ctx.framebuffer(color_attachments=[dots_tex])

    comp_tex = ctx.texture((WIDTH, HEIGHT), 3, dtype="f1")
    comp_fbo = ctx.framebuffer(color_attachments=[comp_tex])

    lyric_tex = ctx.texture((WIDTH, HEIGHT), 4, dtype="f1")
    empty_rgba = np.zeros((HEIGHT, WIDTH, 4), dtype=np.uint8)
    lyric_tex.write(empty_rgba.tobytes())

    point_prog = ctx.program(vertex_shader=POINT_VERT, fragment_shader=POINT_FRAG)
    point_vbo_np = np.zeros((N_POINTS, 3), dtype=np.float32)
    point_vbo = ctx.buffer(reserve=point_vbo_np.nbytes, dynamic=True)
    point_vao = ctx.vertex_array(point_prog, [(point_vbo, "2f 1f", "in_pos", "in_size")])

    quad_vbo = ctx.buffer(np.array([-1.0, -1.0, 1.0, -1.0, -1.0, 1.0, 1.0, 1.0], dtype="f4").tobytes())
    comp_prog = ctx.program(vertex_shader=QUAD_VERT, fragment_shader=COMPOSITE_FRAG)
    comp_vao = ctx.simple_vertex_array(comp_prog, quad_vbo, "in_pos")

    comp_prog["u_dots_tex"].value = 0
    comp_prog["u_lyric_tex"].value = 1
    comp_prog["u_duration"].value = duration_sec

    # Shape buffers
    pos_a = np.zeros((N_POINTS, 3), dtype=np.float32)
    pos_b = np.zeros((N_POINTS, 3), dtype=np.float32)

    # Compile JIT
    acts[0][2](pos_a, 0.0, 0.0, 0.0)
    acts[min(1, len(acts) - 1)][2](pos_b, 0.0, 0.0, 0.0)
    morph_and_project_1m(pos_a, pos_b, point_vbo_np, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)

    # 4. FFmpeg Process
    proc = spawn_ffmpeg_encoder(out_mp4, audio_path, title)

    current_seg_idx = -1
    t0 = time.time()
    last_print = t0

    # Cache for act transition points
    act_boundaries = [act[0] for act in acts]

    for idx in range(total_frames):
        t = idx / FPS
        kick = float(f60["kick_env"][idx])
        rms = float(f60["rms"][idx])

        # Active lyric segment detection
        active_idx = -1
        for s_i, sp in enumerate(seg_plates):
            if (sp["start"] - 0.20) <= t <= (sp["end"] + 0.25):
                active_idx = s_i
                break

        if active_idx != current_seg_idx:
            current_seg_idx = active_idx
            if active_idx >= 0:
                lyric_tex.write(seg_plates[active_idx]["rgba"].tobytes())
            else:
                lyric_tex.write(empty_rgba.tobytes())

        seg_alpha = 0.0
        word_pulse = 0.0
        has_text = 0.0
        active_w_cx = 0.0
        active_w_cy = -0.56
        ndc_cx, ndc_cy, ndc_hw, ndc_hh = 0.0, -0.56, 0.65, 0.16

        if active_idx >= 0:
            sp = seg_plates[active_idx]
            fade_in = min(1.0, max(0.0, (t - (sp["start"] - 0.20)) / 0.24))
            fade_out = min(1.0, max(0.0, ((sp["end"] + 0.25) - t) / 0.24))
            seg_alpha = fade_in * fade_out
            has_text = 1.0
            ndc_cx, ndc_cy, ndc_hw, ndc_hh = sp["bbox"]
            active_w_cy = ndc_cy

            for w_i, (ws, we) in enumerate(sp["word_windows"]):
                if ws - 0.04 <= t <= we + 0.08:
                    word_frac = (t - (ws - 0.04)) / max(0.01, (we + 0.08 - (ws - 0.04)))
                    word_pulse = math.sin(word_frac * 3.14159) * (0.6 + kick * 0.4)
                    active_w_cx = (w_i - len(sp["word_windows"]) * 0.5) * 0.10
                    break

        # Shape Sampling & Blending
        cur_act_idx = 0
        for a_i, (a_s, a_e, _) in enumerate(acts):
            if a_s <= t < a_e:
                cur_act_idx = a_i
                break

        trans_dur = 1.25
        next_act_idx = min(len(acts) - 1, cur_act_idx + 1)
        cur_end = acts[cur_act_idx][1]

        if (cur_end - trans_dur) <= t < cur_end and cur_act_idx < len(acts) - 1:
            blend = (t - (cur_end - trans_dur)) / trans_dur
            acts[cur_act_idx][2](pos_a, t, kick, rms)
            acts[next_act_idx][2](pos_b, t, kick, rms)
        else:
            blend = 0.0
            acts[cur_act_idx][2](pos_a, t, kick, rms)

        # Physics & Projection
        morph_and_project_1m(
            pos_a, pos_b, point_vbo_np,
            t, kick, rms, blend,
            has_text, ndc_cx, ndc_cy, ndc_hw, ndc_hh,
            active_w_cx, active_w_cy, word_pulse
        )

        # Render Pass 1: Points
        dots_fbo.use()
        ctx.clear(1.0, 1.0, 1.0)
        point_vbo.write(point_vbo_np.tobytes())
        point_vao.render(moderngl.POINTS)

        # Render Pass 2: Composite
        comp_fbo.use()
        dots_tex.use(location=0)
        lyric_tex.use(location=1)
        comp_prog["u_seg_alpha"].value = seg_alpha
        comp_prog["u_time"].value = t
        comp_vao.render(moderngl.TRIANGLE_STRIP)

        # Readback & NVENC Pipe (vertically flip OpenGL bottom-up buffer)
        raw = comp_fbo.read(components=3)
        img = np.frombuffer(raw, dtype=np.uint8).reshape((HEIGHT, WIDTH, 3))[::-1]
        proc.stdin.write(img.tobytes())

        # Progress reporting every 5 seconds
        now = time.time()
        if now - last_print >= 5.0 or idx == total_frames - 1:
            fps_real = (idx + 1) / max(0.001, (now - t0))
            pct = ((idx + 1) / total_frames) * 100.0
            eta = (total_frames - (idx + 1)) / max(0.1, fps_real)
            print(f"[{title}] Frame {idx + 1}/{total_frames} ({pct:.1f}%) | {fps_real:.1f} fps | ETA: {eta / 60:.1f} min")
            last_print = now

    proc.stdin.close()
    proc.wait()
    total_time = time.time() - t0
    print(f"[SUCCESS] COMPLETED {title}: Rendered {total_frames} frames in {total_time / 60:.2f} min ({total_time:.1f}s)")
    print(f"Master Video saved to: {out_mp4}\n")


def main():
    parser = argparse.ArgumentParser(description="Render 1M-Dot Monochrome Video for Volume 3")
    parser.add_argument("--track", type=int, choices=[1, 2, 3, 4, 5, 6], help="Track number to render")
    parser.add_argument("--all", action="store_true", help="Render all 6 tracks sequentially")
    parser.add_argument("--test-frames", type=int, default=None, help="Render only first N frames for quick preview test")
    args = parser.parse_args()

    if args.track:
        render_track(args.track, max_frames=args.test_frames)
    elif args.all:
        for t_id in range(1, 7):
            render_track(t_id, max_frames=args.test_frames)
    else:
        print("Please specify --track [1-6] or --all")


if __name__ == "__main__":
    main()
