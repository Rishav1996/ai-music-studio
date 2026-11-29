"""Production Full-Track 1080p60 Single-Sheet Monochrome Origami Video Renderer."""

import argparse
import json
import math
import os
import subprocess
import time

import librosa
import moderngl
import numpy as np

from origami_sheet_engine import FullTrackOrigamiDirector, build_lyrics_only_hud_cache, make_lookat, make_ortho
from story_shaders import (
    BG_FRAG,
    BLOOM_EXTRACT_FRAG,
    BLUR_FRAG,
    COMPOSITE_FRAG,
    HUD_FRAG,
    HUD_VERT,
    ORIGAMI_FRAG,
    ORIGAMI_VERT,
    QUAD_VERT,
    SHADOW_FRAG,
    SHADOW_VERT,
)


WIDTH, HEIGHT = 1920, 1080
FPS = 60


def extract_frame_telemetry(audio_path, clip_offset, clip_duration, total_frames):
    print(f"[Audio] Extracting acoustic telemetry ({clip_duration:.2f}s @ {clip_offset:.2f}s)...", flush=True)
    y, sr = librosa.load(audio_path, sr=22050, mono=True, offset=clip_offset, duration=clip_duration)
    hop = 256

    _, beat_frames = librosa.beat.beat_track(y=y, sr=sr, hop_length=hop)
    beat_times = librosa.frames_to_time(beat_frames, sr=sr, hop_length=hop)

    onset_env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
    onset_times = librosa.frames_to_time(np.arange(len(onset_env)), sr=sr, hop_length=hop)
    if onset_env.max() > 0:
        onset_env /= onset_env.max()

    rms = librosa.feature.rms(y=y, hop_length=hop)[0]
    rms_times = librosa.frames_to_time(np.arange(len(rms)), sr=sr, hop_length=hop)
    if rms.max() > 0:
        rms /= rms.max()

    stft = np.abs(librosa.stft(y, n_fft=1024, hop_length=hop))
    freqs = librosa.fft_frequencies(sr=sr, n_fft=1024)
    stft_times = librosa.frames_to_time(np.arange(stft.shape[1]), sr=sr, hop_length=hop)
    bass_raw = stft[(freqs >= 25) & (freqs <= 180)].mean(axis=0)
    if bass_raw.max() > 0:
        bass_raw /= bass_raw.max()

    f_beat = np.zeros(total_frames, dtype=np.float32)
    f_onset = np.zeros(total_frames, dtype=np.float32)
    f_rms = np.zeros(total_frames, dtype=np.float32)
    f_bass = np.zeros(total_frames, dtype=np.float32)
    for i in range(total_frames):
        t = i / FPS
        past = beat_times[beat_times <= t]
        if len(past) > 0:
            f_beat[i] = math.exp(-(t - past[-1]) * 7.2)
        f_onset[i] = float(np.interp(t, onset_times, onset_env))
        f_rms[i] = float(np.interp(t, rms_times, rms))
        f_bass[i] = float(np.interp(t, stft_times, bass_raw))

    sm = np.ones(5) / 5.0
    return f_beat, f_onset, np.convolve(f_rms, sm, mode="same").astype(np.float32), np.convolve(f_bass, sm, mode="same").astype(np.float32)


def start_ffmpeg(audio_path, clip_offset, clip_duration, out_mp4, title, album):
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}", "-pix_fmt", "rgba", "-r", str(FPS),
        "-i", "-",
        "-ss", f"{clip_offset:.2f}", "-t", f"{clip_duration:.2f}", "-i", audio_path,
        "-c:v", "h264_nvenc", "-preset", "p5", "-cq", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k",
        "-metadata:g", f"title={title}",
        "-metadata:g", "artist=Rishav Saigal",
        "-metadata:g", f"album={album}",
        "-metadata:g", "copyright=2026 Rishav Saigal",
        "-shortest", out_mp4,
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def extract_qa_frames(out_mp4, slots, qa_dir):
    """Extract 16 representative full-track QA PNGs across unique shapes, chorus reprises, mid-folds, and silent breaks."""
    os.makedirs(qa_dir, exist_ok=True)
    n = len(slots)
    picks = []
    # Pick 12 evenly distributed hero slots (preferring distinct shapes and Chorus motifs) + 4 mid-fold transition frames
    hero_indices = sorted(set(int(round(i * (n - 1) / 11.0)) for i in range(12)))
    for h_i in hero_indices:
        s = slots[h_i]
        t_h = 0.5 * (s["hero_anim_start"] + s["hero_anim_end"])
        picks.append((t_h, f"{len(picks)+1:02d}_hero_s{s['index']:02d}_{s['shape_id']}_{t_h:.2f}s"))

    tr_indices = [idx for idx in [max(1, n // 6), max(1, (2 * n) // 5), max(1, (3 * n) // 5), max(1, (5 * n) // 6)] if idx < n]
    for tr_i in tr_indices:
        s = slots[tr_i]
        t_m = 0.5 * (s["transition_in_start"] + s["transition_in_end"])
        picks.append((t_m, f"{len(picks)+1:02d}_midfold_s{s['index']:02d}_{t_m:.2f}s"))

    for t_s, name in picks:
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t_s:.2f}", "-i", out_mp4, "-frames:v", "1", os.path.join(qa_dir, f"{name}.png")],
            check=True,
        )
    print(f"[QA] Extracted {len(picks)} verification PNGs into {qa_dir}", flush=True)


def main():
    parser = argparse.ArgumentParser(description="Render 1080p60 Single-Sheet Origami Lyrics-Only Music Video")
    parser.add_argument("--audio", required=True)
    parser.add_argument("--analysis", required=True)
    parser.add_argument("--out-mp4", required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--album", default="The Statistics Series - Vol 4: The Bayesian Mind")
    parser.add_argument("--frames", type=int, default=None, help="Optional frame limit for quick smoke test")
    parser.add_argument("--qa-dir", default=None, help="Directory to extract 16 QA PNGs after rendering")
    args = parser.parse_args()

    os.makedirs(os.path.dirname(os.path.abspath(args.out_mp4)), exist_ok=True)
    with open(args.analysis, "r", encoding="utf-8") as f:
        analysis = json.load(f)

    clip_offset = float(analysis["source"]["clip_offset_sec"])
    clip_duration = float(analysis["source"]["clip_duration_sec"])
    total_frames = int(round(clip_duration * FPS))
    n_render = args.frames if args.frames is not None else total_frames

    f_beat, f_onset, f_rms, f_bass = extract_frame_telemetry(args.audio, clip_offset, clip_duration, total_frames)

    ctx = moderngl.create_standalone_context()
    print(f"[GPU] ModernGL: {ctx.info.get('GL_RENDERER', 'Unknown')}", flush=True)

    quad_data = np.array([-1, -1, 0, 0, 1, -1, 1, 0, -1, 1, 0, 1, 1, 1, 1, 1], dtype=np.float32)
    quad_vbo = ctx.buffer(quad_data.tobytes())
    mesh_vbo = ctx.buffer(reserve=1024 * 1024)

    shadow_prog = ctx.program(vertex_shader=SHADOW_VERT, fragment_shader=SHADOW_FRAG)
    bg_prog = ctx.program(vertex_shader=QUAD_VERT, fragment_shader=BG_FRAG)
    origami_prog = ctx.program(vertex_shader=ORIGAMI_VERT, fragment_shader=ORIGAMI_FRAG)
    bloom_ext_prog = ctx.program(vertex_shader=QUAD_VERT, fragment_shader=BLOOM_EXTRACT_FRAG)
    blur_prog = ctx.program(vertex_shader=QUAD_VERT, fragment_shader=BLUR_FRAG)
    comp_prog = ctx.program(vertex_shader=QUAD_VERT, fragment_shader=COMPOSITE_FRAG)
    hud_prog = ctx.program(vertex_shader=HUD_VERT, fragment_shader=HUD_FRAG)

    vfmt = "3f 3f 2f 3f 3f 2f"
    vattrs = ("in_pos", "in_norm", "in_uv", "in_bary", "in_crease", "in_meta")
    shadow_vao = ctx.vertex_array(shadow_prog, [(mesh_vbo, "3f 52x", "in_pos")])
    origami_vao = ctx.vertex_array(origami_prog, [(mesh_vbo, vfmt, *vattrs)])

    bg_vao = ctx.simple_vertex_array(bg_prog, quad_vbo, "in_pos", "in_uv")
    bloom_ext_vao = ctx.simple_vertex_array(bloom_ext_prog, quad_vbo, "in_pos", "in_uv")
    blur_vao = ctx.simple_vertex_array(blur_prog, quad_vbo, "in_pos", "in_uv")
    comp_vao = ctx.simple_vertex_array(comp_prog, quad_vbo, "in_pos", "in_uv")
    hud_vao = ctx.simple_vertex_array(hud_prog, quad_vbo, "in_pos", "in_uv")

    shadow_depth_tex = ctx.depth_texture((1024, 1024))
    shadow_depth_tex.filter = (moderngl.NEAREST, moderngl.NEAREST)
    shadow_depth_tex.repeat_x = False
    shadow_depth_tex.repeat_y = False
    shadow_fbo = ctx.framebuffer(depth_attachment=shadow_depth_tex)

    hdr_color_tex = ctx.texture((WIDTH, HEIGHT), 4, dtype="f2")
    hdr_color_tex.filter = (moderngl.LINEAR, moderngl.LINEAR)
    hdr_color_tex.repeat_x = False
    hdr_color_tex.repeat_y = False
    hdr_fbo = ctx.framebuffer(color_attachments=[hdr_color_tex], depth_attachment=ctx.depth_renderbuffer((WIDTH, HEIGHT)))

    bw, bh = WIDTH // 2, HEIGHT // 2
    bloom_a_tex = ctx.texture((bw, bh), 4, dtype="f2")
    bloom_a_tex.filter = (moderngl.LINEAR, moderngl.LINEAR)
    bloom_a_tex.repeat_x = False
    bloom_a_tex.repeat_y = False
    bloom_a_fbo = ctx.framebuffer(color_attachments=[bloom_a_tex])

    bloom_b_tex = ctx.texture((bw, bh), 4, dtype="f2")
    bloom_b_tex.filter = (moderngl.LINEAR, moderngl.LINEAR)
    bloom_b_tex.repeat_x = False
    bloom_b_tex.repeat_y = False
    bloom_b_fbo = ctx.framebuffer(color_attachments=[bloom_b_tex])

    final_tex = ctx.texture((WIDTH, HEIGHT), 4)
    final_fbo = ctx.framebuffer(color_attachments=[final_tex])

    director = FullTrackOrigamiDirector(args.analysis)
    director.sheet.reset_memory()
    hud_lyrics = build_lyrics_only_hud_cache(ctx, analysis["slots"])

    proc = start_ffmpeg(args.audio, clip_offset, clip_duration, args.out_mp4, args.title, args.album)
    t0 = time.time()
    print(f"[Render] {args.title} ({n_render}/{total_frames} frames @ 1080p60)...", flush=True)

    for f_idx in range(n_render):
        t = f_idx / FPS
        beat, onset, rms, bass = float(f_beat[f_idx]), float(f_onset[f_idx]), float(f_rms[f_idx]), float(f_bass[f_idx])

        mesh_bytes, vert_count, eye, cam_fwd, mvp, ldir, ortho_h, glow_boost, split_beam, flash, hud_items = director.build_frame(
            t, beat, onset, rms, bass, hud_lyrics
        )
        mesh_vbo.write(mesh_bytes)

        l_vec = np.array(ldir, dtype=np.float32)
        l_unit = l_vec / max(1e-6, float(np.linalg.norm(l_vec)))
        light_proj = make_ortho(-ortho_h, ortho_h, -ortho_h, ortho_h, 0.5, 24.0)
        light_view = make_lookat(l_unit * 8.0, np.zeros(3, dtype=np.float32), np.array([0.0, 1.0, 0.0], dtype=np.float32))
        light_mvp = (light_proj @ light_view).T.astype(np.float32)

        shadow_fbo.use()
        shadow_fbo.clear(depth=1.0)
        ctx.enable(moderngl.DEPTH_TEST)
        ctx.disable(moderngl.CULL_FACE)
        ctx.disable(moderngl.BLEND)
        shadow_prog["u_light_mvp"].write(light_mvp.tobytes())
        shadow_vao.render(moderngl.TRIANGLES, vertices=vert_count)

        hdr_fbo.use()
        hdr_fbo.clear(0.0, 0.0, 0.0, 1.0, depth=1.0)
        ctx.disable(moderngl.DEPTH_TEST)
        if "u_beat" in bg_prog: bg_prog["u_beat"].value = beat
        if "u_glow_boost" in bg_prog: bg_prog["u_glow_boost"].value = glow_boost
        if "u_impact_flash" in bg_prog: bg_prog["u_impact_flash"].value = flash
        if "u_cam_fwd" in bg_prog: bg_prog["u_cam_fwd"].value = tuple(cam_fwd.tolist())
        if "u_res" in bg_prog: bg_prog["u_res"].value = (float(WIDTH), float(HEIGHT))
        bg_vao.render(moderngl.TRIANGLE_STRIP)

        ctx.enable(moderngl.DEPTH_TEST)
        shadow_depth_tex.use(0)
        origami_prog["u_mvp"].write(mvp.tobytes())
        origami_prog["u_light_mvp"].write(light_mvp.tobytes())
        origami_prog["u_cam_pos"].value = tuple(eye.tolist())
        origami_prog["u_light_dir"].value = tuple(l_unit.tolist())
        if "u_beat" in origami_prog: origami_prog["u_beat"].value = beat
        if "u_glow_boost" in origami_prog: origami_prog["u_glow_boost"].value = glow_boost
        if "u_split_beam" in origami_prog: origami_prog["u_split_beam"].value = split_beam
        origami_prog["u_shadow_map"].value = 0
        origami_vao.render(moderngl.TRIANGLES, vertices=vert_count)

        ctx.disable(moderngl.DEPTH_TEST)
        bloom_a_fbo.use()
        hdr_color_tex.use(0)
        bloom_ext_prog["u_tex"].value = 0
        bloom_ext_prog["u_threshold"].value = 0.88
        bloom_ext_prog["u_intensity"].value = 0.14 + 0.16 * glow_boost
        bloom_ext_vao.render(moderngl.TRIANGLE_STRIP)

        for _ in range(2):
            bloom_b_fbo.use()
            bloom_a_tex.use(0)
            blur_prog["u_tex"].value = 0
            blur_prog["u_dir"].value = (1.0, 0.0)
            blur_vao.render(moderngl.TRIANGLE_STRIP)

            bloom_a_fbo.use()
            bloom_b_tex.use(0)
            blur_prog["u_tex"].value = 0
            blur_prog["u_dir"].value = (0.0, 1.0)
            blur_vao.render(moderngl.TRIANGLE_STRIP)

        final_fbo.use()
        hdr_color_tex.use(0)
        bloom_a_tex.use(1)
        comp_prog["u_scene"].value = 0
        comp_prog["u_bloom"].value = 1
        if "u_time" in comp_prog: comp_prog["u_time"].value = t
        if "u_impact_flash" in comp_prog: comp_prog["u_impact_flash"].value = flash
        if "u_res" in comp_prog: comp_prog["u_res"].value = (float(WIDTH), float(HEIGHT))
        comp_vao.render(moderngl.TRIANGLE_STRIP)

        if hud_items:
            ctx.enable(moderngl.BLEND)
            ctx.blend_func = (moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA)
            for htex, center_px, size_px, h_alpha in hud_items:
                htex.use(0)
                hud_prog["u_center_px"].value = center_px
                hud_prog["u_size_px"].value = (float(size_px[0]), float(size_px[1]))
                hud_prog["u_res"].value = (float(WIDTH), float(HEIGHT))
                hud_prog["u_tex"].value = 0
                hud_prog["u_alpha"].value = float(h_alpha)
                hud_vao.render(moderngl.TRIANGLE_STRIP)
            ctx.disable(moderngl.BLEND)

        raw = np.frombuffer(final_fbo.read(components=4), dtype=np.uint8).reshape(HEIGHT, WIDTH, 4)[::-1].tobytes()
        proc.stdin.write(raw)

        if f_idx % 600 == 0 or f_idx == n_render - 1:
            elapsed = time.time() - t0
            print(f"  Frame {f_idx + 1}/{n_render} ({100.0 * (f_idx + 1) / n_render:.1f}%) - {elapsed:.1f}s", flush=True)

    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"FFmpeg failed with exit code {ret}")
    print(f"[DONE] Saved {args.out_mp4} in {time.time() - t0:.1f}s", flush=True)

    if args.qa_dir and n_render == total_frames:
        extract_qa_frames(args.out_mp4, analysis["slots"], args.qa_dir)


if __name__ == "__main__":
    main()
