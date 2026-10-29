"""Round 4 — 01_MaxCooper_GLSL_Raymarched_Cinema_30s.mp4
Inspired by Max Cooper, Optical Arts & ShaderToy Volumetric Cinema.
- 100% Non-Literal Visual Metaphor (ZERO cartoon stick figures, ZERO text/subtitles, ZERO HUD bars):
  * Act I   (0.0s - 8.0s):  Icarus Weightlessness — A single luminous golden origami/silk ribbon gliding over a 3D raymarched sea of golden-hour clouds (2.39:1 widescreen).
  * Act II  (8.0s - 16.2s): The Abyss & 100 Dying Lanterns — Plunging beneath frozen black glass into deep indigo water; 100 floating soul-lanterns extinguish one by one into cold ash as the aspect ratio narrows claustrophobically around one trembling ember.
  * Act III (16.2s - 17.9s): Kintsugi Supernova — The lone surviving ember fractures the dark glass with Voronoi veins of molten Kintsugi gold and blooms into a 3D volumetric lotus of light, blasting the letterbox bars open.
  * Act IV  (17.9s - 24.5s): Tangled Smoke -> Cathedral of Coherent Light — Domain-warped chaotic dark smoke is sliced by a coherent emerald laser horizon, snapping taut into a symmetrical 3D cathedral of vibrating harp strings.
  * Act V   (24.5s - 30.0s): [BEAT DROP] Twin Rivers of Light — High-speed 3D flight following intertwined Emerald & Liquid-Gold double-helix light rivers over a breathing 3D cymatic ocean.
"""

from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path

import cv2
import moderngl
import numpy as np

ENGINE_DIR = Path(__file__).resolve().parent
SHOOTOUT_DIR = ENGINE_DIR.parent
SHARED_DIR = SHOOTOUT_DIR / "shared"
OUT_DIR = SHOOTOUT_DIR / "outputs_v4_metaphor"

TELEMETRY_PATH = SHARED_DIR / "director_telemetry_30s.json"
AUDIO_WAV = SHARED_DIR / "audio_30s.wav"
W, H, FPS = 1920, 1080, 60

VERTEX_SHADER = """
#version 330
in vec2 in_vert;
out vec2 v_uv;
void main() {
    v_uv = in_vert;
    gl_Position = vec4(in_vert, 0.0, 1.0);
}
"""

FRAGMENT_SHADER = """
#version 330
in vec2 v_uv;
out vec4 fragColor;

uniform float u_time;
uniform float u_kick;
uniform float u_snare;
uniform float u_rms;
uniform float u_low;
uniform float u_mid;
uniform float u_high;

// High-quality 3D hash & value noise
float hash11(float p) {
    p = fract(p * 0.1031);
    p *= p + 33.33;
    p *= p + p;
    return fract(p);
}

vec3 hash31(float p) {
    vec3 p3 = fract(vec3(p) * vec3(0.1031, 0.1030, 0.0973));
    p3 += dot(p3, p3.yzx + 33.33);
    return fract((p3.xxy + p3.yzz) * p3.zyx);
}

float hash3(vec3 p) {
    p = fract(p * vec3(443.897, 441.423, 437.195));
    p += dot(p, p.yzx + 19.19);
    return fract((p.x + p.y) * p.z);
}

float vnoise3(vec3 p) {
    vec3 i = floor(p);
    vec3 f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    return mix(
        mix(mix(hash3(i + vec3(0,0,0)), hash3(i + vec3(1,0,0)), f.x),
            mix(hash3(i + vec3(0,1,0)), hash3(i + vec3(1,1,0)), f.x), f.y),
        mix(mix(hash3(i + vec3(0,0,1)), hash3(i + vec3(1,0,1)), f.x),
            mix(hash3(i + vec3(0,1,1)), hash3(i + vec3(1,1,1)), f.x), f.y),
        f.z
    );
}

float fbm(vec3 p) {
    float v = 0.0;
    float a = 0.5;
    mat3 rot = mat3(0.00, 0.80, 0.60, -0.80, 0.36, -0.48, -0.60, -0.48, 0.64);
    for (int i = 0; i < 5; i++) {
        v += a * vnoise3(p);
        p = rot * p * 2.03 + vec3(13.1, 7.7, 3.3);
        a *= 0.5;
    }
    return v;
}

// Voronoi distance for Kintsugi gold fractures
vec2 voronoi(vec2 x) {
    vec2 n = floor(x);
    vec2 f = fract(x);
    float md = 8.0;
    float md2 = 8.0;
    for (int j = -1; j <= 1; j++) {
        for (int i = -1; i <= 1; i++) {
            vec2 g = vec2(float(i), float(j));
            vec3 o = hash31(dot(n + g, vec2(127.1, 311.7)));
            vec2 r = g - f + o.xy;
            float d = dot(r, r);
            if (d < md) {
                md2 = md;
                md = d;
            } else if (d < md2) {
                md2 = d;
            }
        }
    }
    return vec2(sqrt(md), sqrt(md2) - sqrt(md));
}

// Act I (0 - 8s): Volumetric Golden-Hour Cloud Sea & Weightless Origami Silk Ribbon
vec3 renderAct1_GoldenClouds(vec2 p, float t) {
    vec3 ro = vec3(0.0, 1.35 + sin(t * 0.6) * 0.12, -t * 1.8);
    vec3 rd = normalize(vec3(p.x, p.y - 0.08 + sin(t * 0.4) * 0.03, -1.65));

    vec3 sunDir = normalize(vec3(0.35, 0.28, -1.0));
    float sunDot = max(0.0, dot(rd, sunDir));

    // Atmospheric golden sky gradient
    vec3 skyTop = vec3(0.07, 0.12, 0.28);
    vec3 skyHor = vec3(0.92, 0.52, 0.22);
    vec3 col = mix(skyHor, skyTop, clamp(rd.y * 1.4 + 0.15, 0.0, 1.0));
    col += vec3(1.0, 0.85, 0.55) * pow(sunDot, 8.0) * 0.65;
    col += vec3(1.0, 0.96, 0.80) * pow(sunDot, 64.0) * (1.2 + u_kick * 0.5);

    // Volumetric cloud ocean marching below y = 0.5
    float t_march = 0.5;
    vec4 sum = vec4(0.0);
    for (int i = 0; i < 32; i++) {
        vec3 pos = ro + rd * t_march;
        if (pos.y < 0.8 && pos.y > -1.8 && sum.a < 0.96) {
            float dens = fbm(pos * vec3(0.45, 0.85, 0.45) + vec3(0.0, 0.0, t * 0.2)) - 0.42 - (pos.y + 0.35) * 0.45;
            if (dens > 0.01) {
                float d_light = fbm(pos * 0.45 + sunDir * 0.35);
                float diff = clamp((dens - d_light) * 2.5, 0.0, 1.0);
                vec3 c_cloud = mix(vec3(0.18, 0.16, 0.28), vec3(1.0, 0.78, 0.42), diff);
                c_cloud += vec3(1.0, 0.90, 0.60) * pow(sunDot, 4.0) * 0.5;
                float alpha = clamp(dens * 0.55, 0.0, 1.0);
                c_cloud *= alpha;
                sum += vec4(c_cloud, alpha) * (1.0 - sum.a);
            }
        }
        t_march += 0.22;
    }
    col = col * (1.0 - sum.a) + sum.rgb;

    // Weightless Luminous Origami / Silk Ribbon soaring in foreground
    float z_rib = p.x * 1.2 + t * 2.4;
    float y_rib = sin(z_rib) * 0.14 + cos(t * 1.5) * 0.06 + 0.08;
    float wing_env = exp(-abs(p.x) * 2.2) * (1.0 + 0.35 * sin(t * 6.283 * 1.99));
    float d_rib = abs(p.y - y_rib - abs(p.x) * 0.28 * sin(t * 3.8));
    float silk_glow = (0.012 + u_kick * 0.008) / (0.003 + d_rib * d_rib * 18.0) * wing_env;
    col += vec3(1.0, 0.92, 0.62) * silk_glow * 0.85;

    // Floating golden dust motes
    for (int m = 0; m < 18; m++) {
        float fi = float(m);
        vec3 mp = hash31(fi * 17.3);
        vec2 mpos = vec2(
            fract(mp.x - t * (0.06 + mp.z * 0.08)) * 3.2 - 1.6,
            fract(mp.y + sin(t + fi) * 0.08) * 1.8 - 0.9
        );
        float d_m = length(p - mpos);
        col += vec3(1.0, 0.88, 0.52) * (0.0012 / (0.0004 + d_m * d_m)) * (0.5 + u_high);
    }
    return col;
}

// Act II (8.0 - 16.2s): Abyssal Indigo Water & 100 Extinguishing Floating Lanterns
vec3 renderAct2_HundredDyingLanterns(vec2 p, float t) {
    float local_t = t - 8.0;
    float progress = clamp(local_t / 8.0, 0.0, 1.0); // 0 -> 1 as 99 lanterns die

    // Deep abyssal underwater background with subtle cold caustic shafts
    vec3 colTop = vec3(0.02, 0.05, 0.12) * (1.0 - progress * 0.65);
    vec3 colBot = vec3(0.005, 0.01, 0.03);
    vec3 col = mix(colBot, colTop, clamp(p.y * 0.5 + 0.5, 0.0, 1.0));

    // Cold underwater caustic rays from frozen surface above
    float caustic = sin(p.x * 5.0 + sin(p.y * 3.0 + t * 0.8)) * 0.5 + 0.5;
    col += vec3(0.06, 0.18, 0.28) * pow(caustic, 4.0) * clamp(p.y + 0.5, 0.0, 1.0) * (1.0 - progress * 0.7) * 0.22;

    // Acoustic cough tremor ripple in the dark water
    float rip_d = length(p);
    float ripple = sin(rip_d * 28.0 - t * 14.0) * exp(-rip_d * 2.5) * u_rms * 0.06;
    p += normalize(p + vec2(0.0001)) * ripple;

    // 99 Surrounding Soul-Lanterns that flicker and extinguish one by one
    for (int i = 1; i < 85; i++) {
        float fi = float(i);
        vec3 rnd = hash31(fi * 31.7);
        // Extinction threshold for this lantern
        float death_time = rnd.z * 0.88 + 0.04;
        float alive = clamp((death_time - progress) * 14.0, 0.0, 1.0);
        // Flicker right before dying
        float flicker = 0.75 + 0.25 * sin(t * (12.0 + rnd.x * 15.0) + fi);

        float z_depth = 0.45 + rnd.y * 2.2;
        vec2 lpos = vec2(
            (rnd.x - 0.5) * 3.0,
            (fract(rnd.y + local_t * 0.035 / z_depth) - 0.5) * 1.7
        ) / z_depth;

        float d = length(p - lpos);
        float radius = (0.0022 / z_depth) * (0.8 + u_kick * 0.35);

        if (alive > 0.01) {
            // Warm amber/crimson soul lantern
            vec3 lcol = mix(vec3(0.95, 0.22, 0.18), vec3(1.0, 0.72, 0.28), rnd.x);
            col += lcol * (radius / (0.0005 + d * d)) * alive * flicker * 0.45;
        } else {
            // Cold grey-blue ash trail rising after extinction
            float ash_age = clamp((progress - death_time) * 4.0, 0.0, 1.0);
            vec2 apos = lpos + vec2(sin(t * 2.0 + fi) * 0.03, ash_age * 0.18);
            float da = length(p - apos);
            col += vec3(0.12, 0.18, 0.26) * (0.0006 / (0.0008 + da * da)) * (1.0 - ash_age) * 0.25;
        }
    }

    // The 1 Lone Surviving Central Ember (Austin's fragile spark in vast negative space)
    vec2 center_pos = vec2(sin(t * 1.7) * 0.015, cos(t * 1.3) * 0.015);
    float d0 = length(p - center_pos);
    float heartbeat = 1.0 + u_kick * 0.85 + 0.25 * sin(t * 12.532);
    vec3 coreCol = mix(vec3(1.0, 0.45, 0.22), vec3(1.0, 0.92, 0.55), progress);
    col += coreCol * (0.0045 * heartbeat / (0.0003 + d0 * d0));
    col += vec3(1.0, 0.98, 0.90) * exp(-d0 * 38.0) * heartbeat;

    return col;
}

// Act III (16.2 - 17.9s): Kintsugi Molten Gold Fractures & Volumetric Lotus Supernova
vec3 renderAct3_KintsugiSupernova(vec2 p, float t) {
    float local_t = t - 16.2;
    float burst = clamp(local_t / 1.6, 0.0, 1.0);
    // Slow-motion exponential ease-out shockwave
    float radius = 1.0 - pow(1.0 - burst, 3.2);

    float r = length(p);
    float a = atan(p.y, p.x);

    // Dark obsidian porcelain base
    vec3 col = vec3(0.03, 0.02, 0.04);

    // Kintsugi Voronoi fractures radiating outward from the center
    vec2 v = voronoi(p * 3.8 + vec2(sin(a * 3.0) * 0.15));
    float crack = smoothstep(0.065 + u_kick * 0.025, 0.0, v.y);
    float crack_reach = smoothstep(radius * 2.1 + 0.15, radius * 0.6, r);
    vec3 gold = vec3(1.0, 0.82, 0.28) * 2.4 + vec3(1.0, 0.98, 0.85) * smoothstep(0.015, 0.0, v.y) * 2.0;
    col += gold * crack * crack_reach;

    // 3D Volumetric Bioluminescent Lotus / Supernova Petals unfolding
    float petals = cos(a * 8.0 + local_t * 1.2) * 0.18 + cos(a * 16.0 - local_t * 0.8) * 0.08;
    float lotus_r = radius * (0.78 + petals);
    float d_lotus = abs(r - lotus_r);
    col += vec3(1.0, 0.78, 0.25) * (0.028 / (0.004 + d_lotus * d_lotus * 12.0));

    // Blinding white-gold heart singularity
    col += vec3(1.0, 0.94, 0.68) * (0.035 * (1.0 + u_kick * 0.6) / (0.002 + r * r * 4.5));
    return col;
}

// Act IV (17.9 - 24.5s): Tangled Blind Smoke -> Coherent Cathedral of Laser Harp Strings
vec3 renderAct4_SmokeToCathedral(vec2 p, float t) {
    float local_t = t - 17.9;
    // Order transition starts around t = 20.5s ("we needed a design to find the truth")
    float order = smoothstep(1.8, 5.2, local_t);

    // 1. Chaotic domain-warped charcoal & crimson smoke ("guessing in the dark")
    vec3 sp = vec3(p * 2.2, t * 0.45);
    float w1 = fbm(sp);
    float w2 = fbm(sp + vec3(w1 * 2.4, w1 * 1.8, t * 0.3));
    vec3 smokeCol = mix(vec3(0.02, 0.03, 0.06), vec3(0.28, 0.12, 0.18), w2);
    smokeCol += vec3(0.55, 0.16, 0.24) * pow(w2, 3.0) * (1.0 - order) * 0.6;

    // 2. Sweeping Coherent Laser Horizon & Symmetrical Kubrick Cathedral of Harp Strings
    // Map (p.x, p.y) into 3D one-point perspective corridor
    vec3 col = smokeCol * (1.0 - order * 0.55);

    float fov_z = 1.0 / max(0.08, abs(p.y) + 0.06);
    float corr_x = p.x * fov_z;
    float corr_z = fov_z - t * 3.5;

    // Warp strings by chaotic noise when order == 0, snap taut and parallel as order -> 1!
    float chaos_disp = (w2 - 0.5) * 2.6 * (1.0 - order);
    float string_phase = fract((corr_x + chaos_disp) * 1.25) - 0.5;
    float string_vib = sin(corr_z * 2.0 + t * 18.0) * (0.04 + u_mid * 0.08) * order;
    float d_str = abs(string_phase - string_vib);

    vec3 strCol = mix(vec3(0.08, 0.88, 0.64), vec3(0.22, 0.72, 1.0), 0.5 + 0.5 * sin(corr_x * 0.8));
    float str_glow = (0.018 * (0.25 + 0.75 * order) * (1.0 + u_kick * 0.5)) / (0.003 + d_str * d_str * 16.0);
    float depth_atten = exp(-fov_z * 0.14);
    col += strCol * str_glow * depth_atten;

    // Coherent Horizontal Laser Scanner Plane cutting through the dark
    float scan_y = sin(local_t * 1.4) * 0.35 * (1.0 - order * 0.85);
    float d_scan = abs(p.y - scan_y);
    col += vec3(0.35, 0.98, 0.82) * (0.008 * order / (0.001 + d_scan * d_scan * 24.0));

    // Central vanishing-point star of truth
    float r_vp = length(p);
    col += vec3(0.75, 0.98, 0.92) * (0.008 * order * (1.0 + u_kick) / (0.002 + r_vp * r_vp * 8.0));

    return col;
}

// Act V (24.5 - 30.0s, [BEAT DROP]): Intertwined Twin Rivers of Light & 3D Cymatic Ocean
vec3 renderAct5_TwinRiversBeatDrop(vec2 p, float t) {
    float local_t = t - 24.5;

    // Beat-reactive camera roll & FOV zoom
    float roll = sin(t * 1.57) * 0.12;
    mat2 rot = mat2(cos(roll), -sin(roll), sin(roll), cos(roll));
    vec2 q = rot * p / (1.0 + u_kick * 0.12);

    // Deep cosmic aurora sky
    vec3 col = mix(vec3(0.01, 0.04, 0.10), vec3(0.03, 0.14, 0.24), clamp(q.y + 0.6, 0.0, 1.0));

    // 1. 3D Cymatic Ocean Floor (y < 0.0) rippling to 119.68 BPM Kick & Bass
    if (q.y < 0.15) {
        float oz = 0.65 / max(0.04, 0.18 - q.y);
        float ox = q.x * oz;
        float z_scroll = oz - t * 6.5;
        float cym = sin(ox * 2.4 + sin(z_scroll * 1.8 + t * 4.0)) * cos(z_scroll * 2.2 - ox * 1.4);
        float ridge = smoothstep(0.65 - u_kick * 0.25, 0.98, abs(cym));
        vec3 seaCol = mix(vec3(0.05, 0.65, 0.85), vec3(0.12, 0.98, 0.68), ridge);
        col += seaCol * ridge * exp(-oz * 0.09) * (0.85 + u_kick * 0.9);
    }

    // 2. Twin Intertwined Double-Helix Rivers of Light (Emerald & Liquid Gold) soaring across the sky!
    for (int s = 0; s < 2; s++) {
        float sign_s = (s == 0) ? 1.0 : -1.0;
        vec3 rivCol = (s == 0) ? vec3(0.10, 0.98, 0.66) : vec3(1.0, 0.84, 0.26);

        // Multiple harmonic filaments per river
        for (int f = 0; f < 5; f++) {
            float ff = float(f) * 0.35;
            float wave_y = sign_s * 0.24 * sin(q.x * 2.2 - t * 4.8 + ff)
                         + 0.08 * cos(q.x * 5.5 + t * 7.2 - ff) * (1.0 + u_mid * 0.8);
            float d = abs(q.y - wave_y - 0.08);
            float glow = (0.0055 * (1.0 + u_kick * 0.7)) / (0.0008 + d * d * 28.0);
            col += rivCol * glow;
        }
    }

    // 3. Anamorphic Horizontal Lens Flare at the Twin River Intersection Nodes
    float flare_y = abs(q.y - 0.08);
    float flare = exp(-flare_y * 28.0) * exp(-abs(q.x) * 1.4) * (0.35 + u_kick * 0.65 + u_snare * 0.45);
    col += vec3(0.65, 0.96, 1.0) * flare;

    return col;
}

void main() {
    vec2 p = v_uv * vec2(1.77778, 1.0);

    // Smooth cross-dissolves between the 5 Metaphorical Acts
    vec3 col = vec3(0.0);
    if (u_time < 8.4) {
        col = renderAct1_GoldenClouds(p, u_time);
        if (u_time > 7.6) {
            float w = smoothstep(7.6, 8.4, u_time);
            col = mix(col, renderAct2_HundredDyingLanterns(p, u_time), w);
        }
    } else if (u_time < 16.35) {
        col = renderAct2_HundredDyingLanterns(p, u_time);
        if (u_time > 16.05) {
            float w = smoothstep(16.05, 16.35, u_time);
            col = mix(col, renderAct3_KintsugiSupernova(p, u_time), w);
        }
    } else if (u_time < 18.2) {
        col = renderAct3_KintsugiSupernova(p, u_time);
        if (u_time > 17.6) {
            float w = smoothstep(17.6, 18.2, u_time);
            col = mix(col, renderAct4_SmokeToCathedral(p, u_time), w);
        }
    } else if (u_time < 24.7) {
        col = renderAct4_SmokeToCathedral(p, u_time);
        if (u_time > 24.2) {
            float w = smoothstep(24.2, 24.7, u_time);
            col = mix(col, renderAct5_TwinRiversBeatDrop(p, u_time), w);
        }
    } else {
        col = renderAct5_TwinRiversBeatDrop(p, u_time);
    }

    // Dynamic Cinematography Aspect-Ratio Psychology:
    // - Act I (0-8s): 2.39:1 Anamorphic Widescreen (top/bottom letterbox at |v_uv.y| > 0.76)
    // - Act II (8-16.2s): Claustrophobic narrowing (both vertical and horizontal bars close in as lanterns die!)
    // - Act III (16.2s): Kintsugi Supernova blasts the bars wide open!
    // - Act V (24.5s): Full-bleed IMAX 16:9 euphoria!
    float bar_y = 0.76;
    float bar_x = 1.05;
    if (u_time >= 8.0 && u_time < 16.2) {
        float c_prog = clamp((u_time - 8.0) / 8.0, 0.0, 1.0);
        bar_y = mix(0.76, 0.56, c_prog);
        bar_x = mix(1.02, 0.58, c_prog);
    } else if (u_time >= 16.2 && u_time < 18.0) {
        float b_prog = clamp((u_time - 16.2) / 0.45, 0.0, 1.0);
        bar_y = mix(0.56, 0.92, b_prog);
        bar_x = mix(0.58, 1.05, b_prog);
    } else if (u_time >= 18.0 && u_time < 24.5) {
        bar_y = 0.80;
        bar_x = 1.05;
    } else if (u_time >= 24.5) {
        bar_y = 0.92;
        bar_x = 1.05;
    }

    float mask_y = smoothstep(bar_y + 0.015, bar_y - 0.015, abs(v_uv.y));
    float mask_x = smoothstep(bar_x + 0.015, bar_x - 0.015, abs(v_uv.x));
    float frame_mask = mask_y * mask_x;

    // ACES Filmic Tone Mapping
    col = (col * (2.51 * col + 0.03)) / (col * (2.43 * col + 0.59) + 0.14);
    col = pow(clamp(col, 0.0, 1.0), vec3(0.92));

    // Subtle 35mm organic film grain & natural vignette
    float vig = 1.0 - 0.22 * dot(v_uv, v_uv);
    float grain = (hash11(dot(gl_FragCoord.xy, vec2(12.9898, 78.233)) + u_time * 60.0) - 0.5) * 0.028;
    col = clamp((col * vig + grain) * frame_mask, 0.0, 1.0);

    fragColor = vec4(col, 1.0);
}
"""


def main() -> None:
    t0 = time.time()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    spec_24 = data["frames_60fps"]["spectrum_24"]

    ctx = moderngl.create_standalone_context()
    prog = ctx.program(vertex_shader=VERTEX_SHADER, fragment_shader=FRAGMENT_SHADER)
    quad = np.array([-1.0, -1.0, 1.0, -1.0, -1.0, 1.0, 1.0, 1.0], dtype="f4")
    vbo = ctx.buffer(quad.tobytes())
    vao = ctx.simple_vertex_array(prog, vbo, "in_vert")

    # Render at Full HD 1920x1080 on the hardware GPU
    fbo = ctx.simple_framebuffer((W, H))
    fbo.use()

    silent_mp4 = OUT_DIR / "_silent_v4_01.mp4"
    final_mp4 = OUT_DIR / "01_MaxCooper_GLSL_Raymarched_Cinema_30s.mp4"

    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{W}x{H}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "17",
        "-pix_fmt", "yuv420p",
        str(silent_mp4),
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

    for frame in range(1800):
        t = frame / FPS
        kick = float(data["frames_60fps"]["kick_env"][frame])
        snare = float(data["frames_60fps"]["snare_env"][frame])
        rms = float(data["frames_60fps"]["rms"][frame])
        low = float(spec_24[2][frame] + spec_24[4][frame]) * 0.5
        mid = float(spec_24[10][frame] + spec_24[12][frame]) * 0.5
        high = float(spec_24[18][frame] + spec_24[21][frame]) * 0.5

        for k, v in (
            ("u_time", t),
            ("u_kick", kick),
            ("u_snare", snare),
            ("u_rms", rms),
            ("u_low", low),
            ("u_mid", mid),
            ("u_high", high),
        ):
            if k in prog:
                prog[k].value = v

        vao.render(moderngl.TRIANGLE_STRIP)
        raw = fbo.read(components=3)
        rgb = np.frombuffer(raw, dtype=np.uint8).reshape((H, W, 3))[::-1]

        # Multi-pass optical halation bloom
        small = cv2.resize(rgb, (W // 4, H // 4))
        bloom = cv2.GaussianBlur(small, (21, 21), 6.0)
        bloom_up = cv2.resize(bloom, (W, H))
        out_rgb = cv2.addWeighted(rgb, 0.84, bloom_up, 0.32, 0)

        proc.stdin.write(out_rgb.tobytes())
        if frame % 300 == 0 and frame > 0:
            print(f"  [01 MaxCooper GLSL Cinema] {frame}/1800 frames ({frame / (time.time() - t0):.1f} fps)", flush=True)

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
    print(f"[DONE] {final_mp4.name} rendered in {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
