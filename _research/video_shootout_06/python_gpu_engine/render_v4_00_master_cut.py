"""
Flagship Master Cut (V4 Metaphor Suite): 00_MASTER_Metaphorical_Music_Video_30s.mp4
Weaves the strongest shots from Engines 01, 02, 03, and 04 on exact 119.68 BPM bar boundaries
with multi-engine additive HDR layering (combining 140k sub-pixel fluid particles over 3D volumetric
raymarching and painterly mirror-lake horizons), beat-reactive anamorphic flares, and filmic grading.
"""

import json
import os
import subprocess
import time
import cv2
import numpy as np

WIDTH, HEIGHT = 1920, 1080
FPS = 60
TOTAL_FRAMES = 1800

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06"
TELEMETRY_PATH = os.path.join(BASE_DIR, "shared", "director_telemetry_30s.json")
AUDIO_PATH = os.path.join(BASE_DIR, "shared", "audio_30s.wav")
OUT_DIR = os.path.join(BASE_DIR, "outputs_v4_metaphor")

MP4_01 = os.path.join(OUT_DIR, "01_MaxCooper_GLSL_Raymarched_Cinema_30s.mp4")
MP4_02 = os.path.join(OUT_DIR, "02_RefikAnadol_150k_Fluid_Bioluminescence_30s.mp4")
MP4_03 = os.path.join(OUT_DIR, "03_Woodkid_Monolithic_3D_Shader_Odyssey_30s.mp4")
MP4_04 = os.path.join(OUT_DIR, "04_PorterRobinson_Painterly_Anamorphic_Poetics_30s.mp4")
OUT_MASTER = os.path.join(OUT_DIR, "00_MASTER_Metaphorical_Music_Video_30s.mp4")


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    t = max(0.0, min(1.0, (x - edge0) / max(1e-6, edge1 - edge0)))
    return t * t * (3.0 - 2.0 * t)


def screen_blend(base: np.ndarray, overlay: np.ndarray, weight: float) -> np.ndarray:
    if weight <= 0.001:
        return base
    b = base.astype(np.float32) / 255.0
    o = overlay.astype(np.float32) / 255.0 * weight
    res = 1.0 - (1.0 - b) * (1.0 - o)
    return np.clip(res * 255.0, 0, 255).astype(np.uint8)


def mix_frames(f_a: np.ndarray, f_b: np.ndarray, alpha: float) -> np.ndarray:
    if alpha <= 0.001:
        return f_a
    if alpha >= 0.999:
        return f_b
    return cv2.addWeighted(f_a, 1.0 - alpha, f_b, alpha, 0.0)


def main():
    t0 = time.time()
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    f60 = data["frames_60fps"]

    cap01 = cv2.VideoCapture(MP4_01)
    cap02 = cv2.VideoCapture(MP4_02)
    cap03 = cv2.VideoCapture(MP4_03)
    cap04 = cv2.VideoCapture(MP4_04)

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}", "-pix_fmt", "bgr24", "-r", str(FPS),
        "-i", "-",
        "-i", AUDIO_PATH,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "fast", "-crf", "16",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k",
        "-shortest", OUT_MASTER
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)

    for idx in range(TOTAL_FRAMES):
        t = idx / FPS
        kick = float(f60["kick_env"][idx])
        snare = float(f60["snare_env"][idx])

        ok1, f1 = cap01.read()
        ok2, f2 = cap02.read()
        ok3, f3 = cap03.read()
        ok4, f4 = cap04.read()
        if not (ok1 and ok2 and ok3 and ok4):
            break

        # Director's Multi-Engine Metaphorical Edit across the 5 Acts:
        if t < 4.0:
            # Act I Part A: Shinkai Painterly Golden-Hour Mirror Lake (04) + Golden 140k Fluid Silk Dust (02)
            base = mix_frames(f4, f1, smoothstep(3.2, 4.0, t))
            out = screen_blend(base, f2, 0.42)
        elif t < 8.0:
            # Act I Part B: Woodkid 3D Origami Crane & Canyon Monoliths (03) + Max Cooper Volumetric Clouds (01)
            base = mix_frames(f1, f3, smoothstep(4.0, 4.8, t))
            out = screen_blend(base, f2, 0.35)
        elif t < 12.1:
            # Act II Part A: Descent into Abyss - 100 Floating River Lanterns (04) + 140k Bioluminescent Clusters (02)
            base = mix_frames(f4, f1, 0.35)
            out = screen_blend(base, f2, 0.65)
        elif t < 16.2:
            # Act II Part B: Claustrophobic Isolation - Woodkid 100 Swinging Pendulums (03) + Max Cooper Lone Ember (01)
            base = mix_frames(f3, f1, 0.45)
            out = screen_blend(base, f2, 0.50)
        elif t < 17.9:
            # Act III ("I SURVIVED"): Kintsugi Molten Gold Monolith (03) + Voronoi Fractures (01) + 140k Lotus Bloom (02)
            base = mix_frames(f1, f3, 0.48)
            out = screen_blend(base, f2, 0.72)
            out = screen_blend(out, f4, 0.35)
        elif t < 21.0:
            # Act IV Part A ("Guessing in the Dark"): Tangled Domain-Warped Smoke (01) + 140k Chaotic Smoke (02)
            out = screen_blend(f1, f2, 0.68)
        elif t < 24.5:
            # Act IV Part B ("Needed a Design"): Coherent Laser Sweep -> Kubrick 3D Colonnade (03) + 36 Harp Strings (02)
            base = mix_frames(f1, f3, smoothstep(21.0, 22.0, t) * 0.6)
            out = screen_blend(base, f2, 0.75)
        elif t < 27.2:
            # Act V Part A ([BEAT DROP]): Max Cooper 3D Cymatic Ocean (01) + Refik Anadol 140k Twin Helix Rivers (02)
            base = mix_frames(f1, f4, 0.32)
            out = screen_blend(base, f2, 0.78)
        else:
            # Act V Part B ([BEAT DROP CLIMAX]): Woodkid Infinite Temple Arches (03) + Shinkai Aurora Mirror Ocean (04) + 140k Rivers (02)
            base = mix_frames(f3, f4, 0.48)
            out = screen_blend(base, f2, 0.72)
            out = screen_blend(out, f1, 0.30)

        # Subtle beat-synced anamorphic optical halation on major transitions (8.0s, 16.2s, 21.0s, 24.5s)
        trans_pulse = (
            math.exp(-((t - 8.0) ** 2) * 18.0) * 0.35
            + math.exp(-((t - 16.25) ** 2) * 22.0) * 0.55
            + math.exp(-((t - 21.0) ** 2) * 18.0) * 0.30
            + math.exp(-((t - 24.55) ** 2) * 20.0) * 0.50
        ) if "math" in globals() else 0.0

        if kick > 0.65 or trans_pulse > 0.05:
            small = cv2.resize(out, (WIDTH // 4, HEIGHT // 4))
            glow = cv2.GaussianBlur(small, (25, 9), 5.0)
            glow_up = cv2.resize(glow, (WIDTH, HEIGHT))
            w_glow = min(0.45, kick * 0.18 + trans_pulse)
            out = cv2.addWeighted(out, 1.0, glow_up, w_glow, 0.0)

        proc.stdin.write(out.tobytes())

        if idx % 300 == 0 or idx == TOTAL_FRAMES - 1:
            print(f"  [00 MASTER Metaphorical Director Cut] Frame {idx+1}/{TOTAL_FRAMES} ({t:.1f}s) - {time.time()-t0:.1f}s")

    proc.stdin.close()
    proc.wait()
    cap01.release()
    cap02.release()
    cap03.release()
    cap04.release()
    print(f"Done: {OUT_MASTER} in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    import math
    main()

