"""
1-Million Dot Pure Black & White (Monochrome Binary) Interactive Metaphorical Lyric Video:
Renders the complete 181.91s (10,915 frames @ 60fps) track "06 - The Drug That Saved Me"
with 1,000,000 discrete black floating dots morphing into 10 distinct 3D lyrical objects
on a pure white (#FFFFFF) background, with interactive kinetic typography (pure #000000,
zero shades of gray) that deflects and swirls the particle field.
"""

import json
import math
import os
import subprocess
import time
import cv2
import moderngl
import numpy as np
from numba import njit, prange

import point_cloud_atlas_1m as pca
from lyric_atlas_builder import build_segment_plate

WIDTH, HEIGHT = 1920, 1080
FPS = 60
N_POINTS = 1000000

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06"
TELEMETRY_PATH = os.path.join(BASE_DIR, "shared", "full_track_telemetry_182s.json")
TRACK_DIR = r"e:\Workspace\AI Music Studio\The Statistics Series\Vol 2 - The Inference Engine\06 - The Drug That Saved Me"
AUDIO_PATH = os.path.join(TRACK_DIR, "The Drug That Saved Me.mp3")

OUT_DIR = os.path.join(BASE_DIR, "outputs_1m_dot_monochrome")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_MP4 = os.path.join(OUT_DIR, "02_FINAL_1M_Dot_Monochrome_Lyric_Video.mp4")


# ==============================================================================
# NUMBA 1M POINT-CLOUD MORPHING & INTERACTIVE TYPOGRAPHY SOLVER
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
def morph_and_project_1m_dots(
    pos_cur, pos_target, vel, out_vbo,
    t, dt, kick, snare, rms,
    blend_weight,
    has_text, text_cx, text_cy, text_hw, text_hh,
    active_word_cx, active_word_cy, word_pulse
):
    """
    Morphs 1,000,000 points between pos_cur and pos_target with dynamic turbulence,
    repels particles away from the active typography bounding box, and projects to 2D NDC.
    """
    n = pos_cur.shape[0]
    cam_z = 3.25
    fov = 1.35
    aspect = 16.0 / 9.0

    for i in prange(n):
        u = (i + 0.5) / n
        sd = prand_fast(i)

        # 1. Morph interpolation between current and target 3D shapes
        tx = pos_cur[i, 0] * (1.0 - blend_weight) + pos_target[i, 0] * blend_weight
        ty = pos_cur[i, 1] * (1.0 - blend_weight) + pos_target[i, 1] * blend_weight
        tz = pos_cur[i, 2] * (1.0 - blend_weight) + pos_target[i, 2] * blend_weight

        # Add transition turbulence mid-blend
        if 0.02 < blend_weight < 0.98:
            turb_scale = math.sin(blend_weight * 3.14159265) * (0.28 + kick * 0.35)
            ang_t = u * 62.8 + t * 4.0
            tx += math.cos(ang_t) * turb_scale
            ty += math.sin(ang_t) * turb_scale * 0.7
            tz += math.sin(ang_t * 1.5) * turb_scale

        # Gentle floating Brownian drift so dots never look static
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

        # 3. Interactive Kinetic Typography Repulsion
        # If particle falls within the typography bounding box, deflect outward!
        if has_text > 0.5:
            dx = ndc_x - text_cx
            dy = ndc_y - text_cy
            if abs(dx) < text_hw and abs(dy) < text_hh:
                # Inside text pocket: push radially to nearest margin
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

        # 4. Point size: crisp binary dot (1.6 to 4.2 pixels)
        psize = (1.8 + 1.2 * sd) * (1.5 / depth)
        if psize < 1.4:
            psize = 1.4
        elif psize > 4.5:
            psize = 4.5

        out_vbo[i, 0] = ndc_x
        out_vbo[i, 1] = ndc_y
        out_vbo[i, 2] = psize


# ==============================================================================
# GLSL SHADERS: PURE BINARY BLACK ON WHITE (ZERO SHADES OF GRAY)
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
    // Hard circular mask with zero feathering (pure binary edge)
    if (length(coord) > 0.5) discard;
    // PURE BLACK (#000000)
    fragColor = vec4(0.0, 0.0, 0.0, 1.0);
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

void main() {
    vec2 uv = v_uv;
    vec4 dot_col = texture(u_dots_tex, uv);

    // Default: background from dots pass (1.0 = White, 0.0 = Black dot)
    float canvas = dot_col.r; // Since clear color is (1,1,1) and dots are (0,0,0)

    // Lyric plate: Channel R has the pure font glyphs
    vec4 lyr = texture(u_lyric_tex, uv);
    float glyph = lyr.r;
    float constell = lyr.a; // 9-Beacon constellation diagram

    // If letter glyph or constellation line is present, burn it to PURE SOLID BLACK!
    if (u_seg_alpha > 0.05) {
        if (glyph > 0.35) {
            canvas = 0.0; // PURE BLACK
        }
        if (constell > 0.35) {
            canvas = 0.0; // PURE BLACK
        }
    }

    // Binary threshold: Zero shades of gray! Strictly 0.0 (Black) or 1.0 (White)!
    float binary_val = (canvas > 0.5) ? 1.0 : 0.0;

    // Fade in at start and fade out at end
    if (u_time < 0.6) {
        float f = u_time / 0.6;
        binary_val = (binary_val < 0.5) ? (f > 0.5 ? 0.0 : 1.0) : 1.0;
    }
    if (u_time > 180.5) {
        float f = (181.91 - u_time) / 1.41;
        binary_val = (binary_val < 0.5) ? (f > 0.5 ? 0.0 : 1.0) : 1.0;
    }

    fragColor = vec4(vec3(binary_val), 1.0);
}
"""


def spawn_ffmpeg_encoder(out_path: str) -> subprocess.Popen:
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}", "-pix_fmt", "bgr24", "-r", str(FPS),
        "-i", "-",
        "-i", AUDIO_PATH,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "h264_nvenc", "-preset", "p4", "-cq", "18",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k",
        "-metadata:g", 'title=The Drug That Saved Me (1-Million Dot Pure B&W Official Music Video)',
        "-metadata:g", 'artist=Rishav Saigal',
        "-metadata:g", 'copyright=2026 Rishav Saigal',
        "-metadata:g", 'genre=Avant-Garde Minimalist Monochrome Video',
        "-shortest", out_path
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)


def main():
    print("=" * 80)
    print("Starting 1-Million Dot Pure Black & White (Monochrome Binary) Music Video Engine")
    print(f"Master Output: {OUT_MP4}")
    print("Palette: STRICT PURE WHITE (#FFFFFF) & PURE BLACK (#000000) — ZERO GRAYSCALE")
    print("=" * 80)

    t0 = time.time()

    # Load audio telemetry
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        telem = json.load(f)
    f60 = telem["frames_60fps"]
    total_frames = len(f60["rms"])
    print(f"Telemetry loaded: {total_frames} frames ({total_frames / FPS:.2f}s)")

    # Pre-render all 47 typographic lyric plates
    seg_plates = []
    for seg in telem["segments"]:
        plate_rgba, word_windows = build_segment_plate(seg)
        seg_plates.append({
            "id": seg["id"],
            "start": seg["start"],
            "end": seg["end"],
            "rgba": plate_rgba,
            "word_windows": word_windows,
        })
    print(f"Pre-rendered all {len(seg_plates)} typographic lyric segment plates.")

    # ModernGL Setup
    ctx = moderngl.create_context(standalone=True)
    ctx.enable(moderngl.PROGRAM_POINT_SIZE)
    ctx.disable(moderngl.BLEND)  # Hard pure 1-bit overwrite

    # Textures & Framebuffers
    dots_tex = ctx.texture((WIDTH, HEIGHT), 3, dtype="f1")
    dots_fbo = ctx.framebuffer(color_attachments=[dots_tex])

    comp_tex = ctx.texture((WIDTH, HEIGHT), 3, dtype="f1")
    comp_fbo = ctx.framebuffer(color_attachments=[comp_tex])

    lyric_tex = ctx.texture((WIDTH, HEIGHT), 4, dtype="f1")
    empty_rgba = np.zeros((HEIGHT, WIDTH, 4), dtype=np.uint8)
    lyric_tex.write(empty_rgba.tobytes())

    # Shaders & Buffers
    point_prog = ctx.program(vertex_shader=POINT_VERT, fragment_shader=POINT_FRAG)
    point_vbo_np = np.zeros((N_POINTS, 3), dtype=np.float32)
    point_vbo = ctx.buffer(reserve=point_vbo_np.nbytes, dynamic=True)
    point_vao = ctx.vertex_array(point_prog, [(point_vbo, "2f 1f", "in_pos", "in_size")])

    quad_vbo = ctx.buffer(np.array([-1.0, -1.0, 1.0, -1.0, -1.0, 1.0, 1.0, 1.0], dtype="f4").tobytes())
    comp_prog = ctx.program(vertex_shader=QUAD_VERT, fragment_shader=COMPOSITE_FRAG)
    comp_vao = ctx.simple_vertex_array(comp_prog, quad_vbo, "in_pos")

    # Point-Cloud Shape Buffers
    pos_a = np.zeros((N_POINTS, 3), dtype=np.float32)
    pos_b = np.zeros((N_POINTS, 3), dtype=np.float32)
    vel = np.zeros((N_POINTS, 3), dtype=np.float32)

    # Compile JIT solvers
    pca.sample_biplane_1m(pos_a, 0.0, 0.0, 0.0)
    pca.sample_lungs_1m(pos_b, 8.0, 0.0, 0.0)
    morph_and_project_1m_dots(
        pos_a, pos_b, vel, point_vbo_np, 0.0, 1.0 / 60.0, 0.0, 0.0, 0.2,
        0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
    )
    print("1,000,000-Point JIT Morphing & Typography Physics Solver ready.")

    proc = spawn_ffmpeg_encoder(OUT_MP4)

    current_seg_idx = -1
    dt = 1.0 / FPS

    print(f"Beginning rendering of {total_frames} frames ({total_frames / FPS:.2f}s)...")

    for idx in range(total_frames):
        t = idx / FPS
        kick = float(f60["kick_env"][idx])
        snare = float(f60["snare_env"][idx])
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
        active_w_cx = 0.0
        active_w_cy = -0.56
        has_text = 0.0
        text_cx = 0.0
        text_cy = -0.56
        text_hw = 0.66
        text_hh = 0.17

        if active_idx >= 0:
            sp = seg_plates[active_idx]
            fade_in = min(1.0, max(0.0, (t - (sp["start"] - 0.20)) / 0.24))
            fade_out = min(1.0, max(0.0, ((sp["end"] + 0.25) - t) / 0.24))
            seg_alpha = fade_in * fade_out
            has_text = 1.0

            # Dynamic typography bounding box per act/style (scaled for refined smaller font)
            seg_obj = telem["segments"][active_idx]
            txt_lower = seg_obj["text"].lower()
            if "survived" in txt_lower and len(seg_obj.get("words", [])) <= 3:
                text_cy = 0.0
                text_hh = 0.16
                text_hw = 0.48
            elif seg_obj.get("style") == "bridge_beacon":
                text_cy = -0.64
                text_hh = 0.15
                text_hw = 0.66
            else:
                text_cy = -0.56
                text_hh = 0.17
                text_hw = 0.66

            active_w_cy = text_cy

            # Detect active word for pulse
            for w_i, (ws, we) in enumerate(sp["word_windows"]):
                if ws - 0.04 <= t <= we + 0.08:
                    word_frac = (t - (ws - 0.04)) / max(0.01, (we + 0.08 - (ws - 0.04)))
                    word_pulse = math.sin(word_frac * 3.14159) * (0.6 + kick * 0.4)
                    active_w_cx = (w_i - len(sp["word_windows"]) * 0.5) * 0.12
                    break

        # ----------------------------------------------------------------------
        # Determine Lyrical Shape Pair and Transition Progress
        # ----------------------------------------------------------------------
        # 10 Acts Timeline:
        # Act 1:  0.00 -  8.00s -> Biplane
        # Act 2:  8.00 - 16.26s -> Lungs
        # Act 3: 16.26 - 24.50s -> Phoenix Supernova
        # Act 4: 24.50 - 40.50s -> Scales / Gaussian
        # Act 5: 40.50 - 56.42s -> Envelopes / Dice
        # Act 6: 56.42 - 87.50s -> Starling Murmuration (Chorus 1)
        # Act 7: 87.50 - 120.50s -> Cigarette / UK Map
        # Act 8: 120.50 - 150.00s -> Rotating Globe (Chorus 2)
        # Act 9: 150.00 - 167.00s -> Nine Beacons (Bridge)
        # Act 10: 167.00 - 181.91s -> Watch / Still Water Line (Outro)
        # ----------------------------------------------------------------------
        trans_dur = 1.25

        if t < 8.0:
            if t < 6.75:
                pca.sample_biplane_1m(pos_a, t, kick, rms)
                blend = 0.0
            else:
                pca.sample_biplane_1m(pos_a, t, kick, rms)
                pca.sample_lungs_1m(pos_b, t, kick, rms)
                blend = (t - 6.75) / trans_dur
        elif t < 16.26:
            if t < 15.01:
                pca.sample_lungs_1m(pos_a, t, kick, rms)
                blend = 0.0
            else:
                pca.sample_lungs_1m(pos_a, t, kick, rms)
                pca.sample_phoenix_1m(pos_b, t, kick, rms)
                blend = (t - 15.01) / trans_dur
        elif t < 24.50:
            if t < 23.25:
                pca.sample_phoenix_1m(pos_a, t, kick, rms)
                blend = 0.0
            else:
                pca.sample_phoenix_1m(pos_a, t, kick, rms)
                pca.sample_scales_gaussian_1m(pos_b, t, kick, rms)
                blend = (t - 23.25) / trans_dur
        elif t < 40.50:
            if t < 39.25:
                pca.sample_scales_gaussian_1m(pos_a, t, kick, rms)
                blend = 0.0
            else:
                pca.sample_scales_gaussian_1m(pos_a, t, kick, rms)
                pca.sample_envelopes_dice_1m(pos_b, t, kick, rms)
                blend = (t - 39.25) / trans_dur
        elif t < 56.42:
            if t < 55.17:
                pca.sample_envelopes_dice_1m(pos_a, t, kick, rms)
                blend = 0.0
            else:
                pca.sample_envelopes_dice_1m(pos_a, t, kick, rms)
                pca.sample_murmuration_1m(pos_b, t, kick, rms)
                blend = (t - 55.17) / trans_dur
        elif t < 87.50:
            if t < 86.25:
                pca.sample_murmuration_1m(pos_a, t, kick, rms)
                blend = 0.0
            else:
                pca.sample_murmuration_1m(pos_a, t, kick, rms)
                pca.sample_cigarette_ukmap_1m(pos_b, t, kick, rms)
                blend = (t - 86.25) / trans_dur
        elif t < 120.50:
            if t < 119.25:
                pca.sample_cigarette_ukmap_1m(pos_a, t, kick, rms)
                blend = 0.0
            else:
                pca.sample_cigarette_ukmap_1m(pos_a, t, kick, rms)
                pca.sample_global_earth_1m(pos_b, t, kick, rms)
                blend = (t - 119.25) / trans_dur
        elif t < 150.00:
            if t < 148.75:
                pca.sample_global_earth_1m(pos_a, t, kick, rms)
                blend = 0.0
            else:
                pca.sample_global_earth_1m(pos_a, t, kick, rms)
                pca.sample_nine_beacons_1m(pos_b, t, kick, rms)
                blend = (t - 148.75) / trans_dur
        elif t < 167.00:
            if t < 165.75:
                pca.sample_nine_beacons_1m(pos_a, t, kick, rms)
                blend = 0.0
            else:
                pca.sample_nine_beacons_1m(pos_a, t, kick, rms)
                pca.sample_watch_stillwater_1m(pos_b, t, kick, rms)
                blend = (t - 165.75) / trans_dur
        else:
            pca.sample_watch_stillwater_1m(pos_a, t, kick, rms)
            blend = 0.0

        # Hermite smoothstep for morph transition
        blend = blend * blend * (3.0 - 2.0 * blend)

        # 1. Morph and project 1,000,000 points
        morph_and_project_1m_dots(
            pos_a, pos_b, vel, point_vbo_np, t, dt, kick, snare, rms,
            blend, has_text, text_cx, text_cy, text_hw, text_hh,
            active_w_cx, active_w_cy, word_pulse
        )
        point_vbo.write(point_vbo_np.tobytes())

        # 2. Render 1M Dots onto Pure White Canvas
        dots_fbo.use()
        ctx.clear(1.0, 1.0, 1.0, 1.0)  # PURE WHITE
        point_vao.render(moderngl.POINTS)

        # 3. Composite Interactive Typography in Pure Solid Black
        comp_fbo.use()
        ctx.clear(1.0, 1.0, 1.0, 1.0)
        dots_tex.use(0)
        lyric_tex.use(1)
        comp_prog["u_dots_tex"].value = 0
        comp_prog["u_lyric_tex"].value = 1
        comp_prog["u_seg_alpha"].value = seg_alpha
        comp_prog["u_time"].value = t
        comp_vao.render(moderngl.TRIANGLE_STRIP)

        # Read back pure binary 1080p frame
        raw = comp_fbo.read(components=3)
        img = np.frombuffer(raw, dtype=np.uint8).reshape((HEIGHT, WIDTH, 3))[::-1]
        proc.stdin.write(img.tobytes())

        if idx % 600 == 0 or idx == total_frames - 1:
            elapsed = time.time() - t0
            fps_cur = (idx + 1) / max(0.01, elapsed)
            eta = (total_frames - idx - 1) / max(0.01, fps_cur)
            print(f"[{idx+1:05d}/{total_frames:05d}] {t:6.2f}s | Speed: {fps_cur:5.1f} fps | ETA: {eta/60:4.1f}m")

    proc.stdin.close()
    proc.wait()

    total_time = time.time() - t0
    print("=" * 80)
    print(f"1-Million Dot Monochrome Master Video Rendering Complete in {total_time/60:.2f} minutes!")
    print(f"Master Video File: {OUT_MP4}")
    print("=" * 80)


if __name__ == "__main__":
    main()
