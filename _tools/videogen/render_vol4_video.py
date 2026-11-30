"""
Master 1-Million Dot Pure Black & White (Monochrome Binary) Music Video Renderer:
Volume 4 ("The Bayesian Mind").
Full HD 1080p60, Numba parallel JIT + ModernGL disc point sprites + hardware NVENC.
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
from PIL import Image

import point_cloud_atlas_vol4 as pca
from lyric_builder import build_segment_plate
from telemetry_generator import extract_track_telemetry

WIDTH, HEIGHT = 1920, 1080
FPS = 60
N_POINTS = 1000000

BASE_VOL4 = r"The Statistics Series/Vol 4 - The Bayesian Mind"

TRACK_CONFIGS = {
    1: {
        "title": "What the Minister Didn't Publish",
        "audio": os.path.join(BASE_VOL4, "01 - What the Minister Didn't Publish", "What the Minister Didn't Publish.mp3"),
        "timeline": os.path.join(BASE_VOL4, "01 - What the Minister Didn't Publish", "audio_timeline.json"),
        "analysis": os.path.join(BASE_VOL4, "01 - What the Minister Didn't Publish", "point_cloud_story_analysis.json"),
        "out_mp4": os.path.join(BASE_VOL4, "01 - What the Minister Didn't Publish", "What the Minister Didn't Publish (Official Video 1080p60).mp4"),
    },
    2: {
        "title": "The Friend Who Told the World",
        "audio": os.path.join(BASE_VOL4, "02 - The Friend Who Told the World", "The Friend Who Told the World.mp3"),
        "timeline": os.path.join(BASE_VOL4, "02 - The Friend Who Told the World", "audio_timeline.json"),
        "analysis": os.path.join(BASE_VOL4, "02 - The Friend Who Told the World", "point_cloud_story_analysis.json"),
        "out_mp4": os.path.join(BASE_VOL4, "02 - The Friend Who Told the World", "The Friend Who Told the World (Official Video 1080p60).mp4"),
    },
    3: {
        "title": "Napoleon's Mathematician",
        "audio": os.path.join(BASE_VOL4, "03 - Napoleon's Mathematician", "Napoleon's Mathematician.mp3"),
        "timeline": os.path.join(BASE_VOL4, "03 - Napoleon's Mathematician", "audio_timeline.json"),
        "analysis": os.path.join(BASE_VOL4, "03 - Napoleon's Mathematician", "point_cloud_story_analysis.json"),
        "out_mp4": os.path.join(BASE_VOL4, "03 - Napoleon's Mathematician", "Napoleon's Mathematician (Official Video 1080p60).mp4"),
    },
    4: {
        "title": "Solitaire",
        "audio": os.path.join(BASE_VOL4, "04 - Solitaire", "Solitaire.mp3"),
        "timeline": os.path.join(BASE_VOL4, "04 - Solitaire", "audio_timeline.json"),
        "analysis": os.path.join(BASE_VOL4, "04 - Solitaire", "point_cloud_story_analysis.json"),
        "out_mp4": os.path.join(BASE_VOL4, "04 - Solitaire", "Solitaire (Official Video 1080p60).mp4"),
    },
    5: {
        "title": "Ninety-Eight Years of Being Right",
        "audio": os.path.join(BASE_VOL4, "05 - Ninety-Eight Years of Being Right", "Ninety-Eight Years of Being Right.mp3"),
        "timeline": os.path.join(BASE_VOL4, "05 - Ninety-Eight Years of Being Right", "audio_timeline.json"),
        "analysis": os.path.join(BASE_VOL4, "05 - Ninety-Eight Years of Being Right", "point_cloud_story_analysis.json"),
        "out_mp4": os.path.join(BASE_VOL4, "05 - Ninety-Eight Years of Being Right", "Ninety-Eight Years of Being Right (Official Video 1080p60).mp4"),
    },
}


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
    active_word_cx, active_word_cy, word_pulse,
):
    n = pos_cur.shape[0]
    cam_z = 3.25
    fov = 1.35
    aspect = 16.0 / 9.0

    for i in prange(n):
        u = (i + 0.5) / n
        sd = prand_fast(i)

        tx = pos_cur[i, 0] * (1.0 - blend_weight) + pos_target[i, 0] * blend_weight
        ty = pos_cur[i, 1] * (1.0 - blend_weight) + pos_target[i, 1] * blend_weight
        tz = pos_cur[i, 2] * (1.0 - blend_weight) + pos_target[i, 2] * blend_weight

        if 0.02 < blend_weight < 0.98:
            turb_scale = math.sin(blend_weight * 3.14159265) * (0.28 + kick * 0.35)
            ang_t = u * 62.8 + t * 4.0
            tx += math.cos(ang_t) * turb_scale
            ty += math.sin(ang_t) * turb_scale * 0.7
            tz += math.sin(ang_t * 1.5) * turb_scale

        drift_ang = sd * 6.2831853 + t * 1.8
        drift_r = 0.015 + 0.025 * kick
        tx += math.cos(drift_ang) * drift_r
        ty += math.sin(drift_ang) * drift_r

        depth = cam_z - tz
        if depth < 0.20:
            depth = 0.20
        ndc_x = (tx * fov / depth) / aspect
        ndc_y = ty * fov / depth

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

            if word_pulse > 0.01:
                w_dx = ndc_x - active_word_cx
                w_dy = ndc_y - active_word_cy
                w_dist = math.sqrt(w_dx * w_dx + w_dy * w_dy)
                if 0.001 < w_dist < 0.45:
                    repel = (1.0 - w_dist / 0.45) * word_pulse * 0.12
                    ndc_x += (w_dx / w_dist) * repel
                    ndc_y += (w_dy / w_dist) * repel

        psize = (1.8 + 1.2 * sd) * (1.5 / depth)
        if psize < 1.4:
            psize = 1.4
        elif psize > 4.5:
            psize = 4.5

        out_vbo[i, 0] = ndc_x
        out_vbo[i, 1] = ndc_y
        out_vbo[i, 2] = psize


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
uniform float u_duration;

void main() {
    vec2 uv = v_uv;
    vec4 dot_col = texture(u_dots_tex, uv);
    float canvas = dot_col.r;

    vec4 lyr = texture(u_lyric_tex, uv);
    float glyph = lyr.r;
    float rule_line = lyr.a;

    if (u_seg_alpha > 0.05) {
        if (glyph > 0.35 || rule_line > 0.35) {
            canvas = 0.0;
        }
    }

    float binary_val = (canvas > 0.5) ? 1.0 : 0.0;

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
        "-metadata:g", "album=The Statistics Series - Vol 4: The Bayesian Mind",
        "-metadata:g", "copyright=2026 Rishav Saigal",
        "-metadata:g", "genre=Avant-Garde Monochrome Point Cloud Video",
        "-shortest", out_path,
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)


def extract_qa_stills(out_mp4: str, slots: list[dict], qa_dir: str):
    """Extract 16 representative QA PNGs (12 hero frames + 4 mid-morph transitions)."""
    os.makedirs(qa_dir, exist_ok=True)
    n = len(slots)
    picks = []
    hero_indices = sorted(set(int(round(i * (n - 1) / 11.0)) for i in range(12)))
    for h_i in hero_indices:
        s = slots[h_i]
        t_h = 0.5 * (s["hero_anim_start"] + s["hero_anim_end"])
        picks.append((t_h, f"{len(picks) + 1:02d}_hero_s{s['index']:02d}_{s['shape_id']}_{t_h:.2f}s.png"))

    tr_indices = [idx for idx in [max(1, n // 6), max(1, (2 * n) // 5), max(1, (3 * n) // 5), max(1, (5 * n) // 6)] if idx < n]
    for tr_i in tr_indices:
        s = slots[tr_i]
        t_m = 0.5 * (s["transition_in_start"] + s["transition_in_end"])
        picks.append((t_m, f"{len(picks) + 1:02d}_midmorph_s{s['index']:02d}_{s['shape_id']}_{t_m:.2f}s.png"))

    for t, fname in picks:
        out_img = os.path.join(qa_dir, fname)
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", out_mp4, "-frames:v", "1", out_img],
            check=True,
        )
    print(f"[QA] Extracted {len(picks)} stills into {qa_dir}", flush=True)


def render_track(track_id: int, max_frames: int = None, preview_png: str = None, qa_dir: str = None, start_sec: float = 0.0):
    cfg = TRACK_CONFIGS[track_id]
    title = cfg["title"]
    audio_path = cfg["audio"]
    timeline_path = cfg["timeline"]
    analysis_path = cfg["analysis"]
    out_mp4 = cfg["out_mp4"]

    with open(analysis_path, "r", encoding="utf-8") as f:
        analysis = json.load(f)
    slots = analysis["slots"]

    print("=" * 80)
    print(f"RENDERING VOL 4 TRACK {track_id:02d}: {title}")
    print(f"Audio: {audio_path}")
    print(f"Storyboard: {analysis_path} ({len(slots)} beat-synced slots)")
    print(f"Output: {out_mp4}")
    print("=" * 80)

    telem = extract_track_telemetry(audio_path, timeline_path)
    f60 = telem["frames_60fps"]
    start_frame = int(round(start_sec * FPS))
    max_total = len(f60["rms"])
    end_frame = max_total if max_frames is None else min(max_total, start_frame + max_frames)
    n_render = max(1, end_frame - start_frame)
    duration_sec = telem["meta"]["duration_sec"]
    print(f"Rendering frames [{start_frame}..{end_frame}) ({n_render} frames @ {FPS}fps, track {duration_sec:.2f}s).")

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

    ctx = moderngl.create_context(standalone=True)
    ctx.enable(moderngl.PROGRAM_POINT_SIZE)
    ctx.disable(moderngl.BLEND)
    print(f"[GPU] ModernGL: {ctx.info.get('GL_RENDERER', 'Unknown')}")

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

    pos_a = np.zeros((N_POINTS, 3), dtype=np.float32)
    pos_b = np.zeros((N_POINTS, 3), dtype=np.float32)

    # Pre-warm Numba JIT once for ambient starter + all unique track sculpture samplers
    pca.sample_ambient_only(pos_a, 0.0, 0.0, 0.0)
    used_shape_ids = sorted({s["shape_id"] for s in slots})
    for sid in used_shape_ids:
        pca.SCULPTURE_SAMPLERS[sid](pos_b, 0.0, 0.0, 0.0)
    morph_and_project_1m(pos_a, pos_b, point_vbo_np, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
    print(f"[JIT] Pre-warmed {len(used_shape_ids)} unique sculptures.", flush=True)

    proc = None
    if max_frames is None:
        proc = spawn_ffmpeg_encoder(out_mp4, audio_path, title)

    current_seg_idx = -1
    t0 = time.time()
    last_print = t0
    mid_preview_idx = start_frame + n_render // 2

    for idx in range(start_frame, end_frame):
        t = idx / FPS
        kick = float(f60["kick_env"][idx])
        rms = float(f60["rms"][idx])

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

        # Active beat-synced storyboard slot
        slot_idx = len(slots) - 1
        for s_i, sl in enumerate(slots):
            if sl["slot_start"] <= t < sl["slot_end"]:
                slot_idx = s_i
                break
        sl = slots[slot_idx]
        nxt = slots[slot_idx + 1] if slot_idx + 1 < len(slots) else None

        # Beat-synced pulse decay from hero_beat_timestamps layered cleanly over kick_env
        beat_decay = 0.0
        for hb in sl.get("hero_beat_timestamps", ()):
            if hb <= t:
                beat_decay = math.exp(-(t - hb) * 6.5)
            else:
                break
        eff_kick = max(kick, beat_decay * 0.85)
        if nxt is not None and nxt["freeze_start"] <= t < nxt["transition_in_start"]:
            eff_kick *= 0.15

        cur_fn = pca.SCULPTURE_SAMPLERS[sl["shape_id"]]
        if t <= sl["transition_in_end"]:
            tr_dur = max(0.05, sl["transition_in_end"] - sl["transition_in_start"])
            u = min(1.0, max(0.0, (t - sl["transition_in_start"]) / tr_dur))
            blend = u * u * (3.0 - 2.0 * u)
            prev_fn = pca.sample_ambient_only if slot_idx == 0 else pca.SCULPTURE_SAMPLERS[slots[slot_idx - 1]["shape_id"]]
            prev_fn(pos_a, t, eff_kick, rms)
            cur_fn(pos_b, t, eff_kick, rms)
        else:
            blend = 0.0
            cur_fn(pos_a, t, eff_kick, rms)

        morph_and_project_1m(
            pos_a, pos_b, point_vbo_np,
            t, eff_kick, rms, blend,
            has_text, ndc_cx, ndc_cy, ndc_hw, ndc_hh,
            active_w_cx, active_w_cy, word_pulse,
        )

        dots_fbo.use()
        ctx.clear(1.0, 1.0, 1.0)
        point_vbo.write(point_vbo_np.tobytes())
        point_vao.render(moderngl.POINTS)

        comp_fbo.use()
        dots_tex.use(location=0)
        lyric_tex.use(location=1)
        comp_prog["u_seg_alpha"].value = seg_alpha
        comp_prog["u_time"].value = t
        comp_vao.render(moderngl.TRIANGLE_STRIP)

        raw = comp_fbo.read(components=3)
        img = np.frombuffer(raw, dtype=np.uint8).reshape((HEIGHT, WIDTH, 3))[::-1]

        if preview_png and idx == mid_preview_idx:
            uniq = set(int(v) for v in np.unique(img))
            assert uniq.issubset({0, 255}), f"Non-binary pixel values found: {uniq}"
            os.makedirs(os.path.dirname(os.path.abspath(preview_png)), exist_ok=True)
            Image.fromarray(img, mode="RGB").save(preview_png)
            print(f"[PREVIEW] Verified strict binary {sorted(uniq)} and saved {preview_png}", flush=True)

        if proc is not None:
            proc.stdin.write(img.tobytes())

        done = (idx - start_frame) + 1
        now = time.time()
        if now - last_print >= 5.0 or idx == end_frame - 1:
            fps_real = done / max(0.001, (now - t0))
            pct = (done / n_render) * 100.0
            eta = (n_render - done) / max(0.1, fps_real)
            print(f"[{title}] Frame {done}/{n_render} ({pct:.1f}%) | {fps_real:.1f} fps | ETA: {eta / 60:.1f} min", flush=True)
            last_print = now

    if proc is not None:
        proc.stdin.close()
        rc = proc.wait()
        if rc != 0:
            raise RuntimeError(f"FFmpeg encoder exited with code {rc}")
        total_time = time.time() - t0
        print(f"[SUCCESS] COMPLETED {title}: Rendered {n_render} frames in {total_time / 60:.2f} min ({total_time:.1f}s)")
        print(f"Master Video saved to: {out_mp4}")
        if qa_dir:
            extract_qa_stills(out_mp4, slots, qa_dir)


def main():
    parser = argparse.ArgumentParser(description="Render 1M-Dot Monochrome Video for Volume 4")
    parser.add_argument("--track", type=int, default=1, choices=list(TRACK_CONFIGS.keys()))
    parser.add_argument("--test-frames", type=int, default=None)
    parser.add_argument("--start-sec", type=float, default=0.0)
    parser.add_argument("--preview-png", default=None)
    parser.add_argument("--qa-dir", default=None)
    args = parser.parse_args()

    render_track(
        track_id=args.track,
        max_frames=args.test_frames,
        preview_png=args.preview_png,
        qa_dir=args.qa_dir,
        start_sec=args.start_sec,
    )


if __name__ == "__main__":
    main()
