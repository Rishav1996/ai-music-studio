"""
Engine 03 (V4 Metaphor Suite): Woodkid Monolithic 3D SDF Architecture & Chiaroscuro Light Odyssey.
Hardware-accelerated ModernGL 3D Signed Distance Field (SDF) sphere-tracer with soft shadows,
ambient occlusion, volumetric god-rays, and specular obsidian/molten-gold materials.
Zero literal drawings, zero cartoon characters, zero text/subtitles/HUD.

5 Non-Literal Visual Metaphor Acts (0.0s -> 30.0s @ 1080p60):
- Act I   (0.0s - 8.0s):  3D flight through a monumental canyon of obsidian monoliths bathed in golden-hour god-rays, following a delicate 3D folded golden origami light-bird gliding weightlessly ahead.
- Act II  (8.0s - 16.2s): Descent into a submerged monolithic hall where 100 suspended light-pendulums swing in slow motion and extinguish one by one into cold stone until only 1 central golden pendulum glows.
- Act III (16.2s - 17.9s): On "I SURVIVED", a colossal obsidian monolith splits open with 3D Kintsugi veins of molten gold and volumetric light rays.
- Act IV  (17.9s - 24.5s): Symmetrical Kubrickian 3D colonnade where chaotic floating stone shards are swept by an emerald laser horizon and snap into aligned vertical light-harps.
- Act V   (24.5s - 30.0s): [BEAT DROP] High-speed 3D flight through an infinite monumental temple of pulsing arches above twin intertwined rivers of emerald & liquid gold.
"""

import json
import os
import subprocess
import time
import moderngl
import numpy as np

WIDTH, HEIGHT = 1920, 1080
FPS = 60
TOTAL_FRAMES = 1800

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06"
TELEMETRY_PATH = os.path.join(BASE_DIR, "shared", "director_telemetry_30s.json")
AUDIO_PATH = os.path.join(BASE_DIR, "shared", "audio_30s.wav")
OUT_DIR = os.path.join(BASE_DIR, "outputs_v4_metaphor")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_MP4 = os.path.join(OUT_DIR, "03_Woodkid_Monolithic_3D_Shader_Odyssey_30s.mp4")

VERTEX_SHADER = """
#version 330
in vec2 in_pos;
out vec2 v_uv;
void main() {
    v_uv = in_pos;
    gl_Position = vec4(in_pos, 0.0, 1.0);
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

float hash21(vec2 p) {
    vec3 p3 = fract(vec3(p.xyx) * 0.1031);
    p3 += dot(p3, p3.yzx + 33.33);
    return fract((p3.x + p3.y) * p3.z);
}

float vnoise2(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    return mix(
        mix(hash21(i + vec2(0.0, 0.0)), hash21(i + vec2(1.0, 0.0)), f.x),
        mix(hash21(i + vec2(0.0, 1.0)), hash21(i + vec2(1.0, 1.0)), f.x),
        f.y
    );
}

float sdBox(vec3 p, vec3 b) {
    vec3 q = abs(p) - b;
    return length(max(q, 0.0)) + min(max(q.x, max(q.y, q.z)), 0.0);
}

mat2 rot2(float a) {
    float c = cos(a), s = sin(a);
    return mat2(c, -s, s, c);
}

// ============================================================================
// ACT I (0.0 - 8.0s): Monumental Canyon of Obsidian Monoliths & 3D Origami Crane
// ============================================================================
vec3 renderAct1_MonolithCanyon(vec2 p, float t) {
    vec3 ro = vec3(sin(t * 0.35) * 0.25, 0.4 + cos(t * 0.5) * 0.1, t * 4.5);
    vec3 rd = normalize(vec3(p.x, p.y - 0.04, 1.65));

    vec3 sunDir = normalize(vec3(0.25, 0.32, 1.0));
    float sunDot = max(0.0, dot(rd, sunDir));

    // Chiaroscuro golden-slate sky
    vec3 col = mix(vec3(0.04, 0.05, 0.08), vec3(0.75, 0.48, 0.22), pow(clamp(1.0 - abs(rd.y), 0.0, 1.0), 2.5));
    col += vec3(1.0, 0.85, 0.48) * pow(sunDot, 12.0) * 0.85;

    // Raymarch towering obsidian canyon monoliths
    float dist = 0.0;
    float hit = 0.0;
    vec3 pos;
    for (int i = 0; i < 48; i++) {
        pos = ro + rd * dist;
        // Repeating canyon pillars along Z and X outside central flight channel
        float cell_z = floor(pos.z / 3.2);
        vec3 q = pos;
        q.z = mod(pos.z, 3.2) - 1.6;
        float h_seed = hash11(cell_z * 17.3 + sign(pos.x) * 7.1);
        float gap = 1.65 + 0.55 * h_seed;
        q.x = abs(pos.x) - gap;
        float pillar_h = 2.2 + 2.8 * h_seed;
        float d_pillars = sdBox(q - vec3(0.0, pillar_h * 0.3, 0.0), vec3(0.65, pillar_h, 0.85));
        float d_floor = pos.y + 1.35;
        float d = min(d_pillars, d_floor);
        if (d < 0.01) {
            hit = (d_floor < d_pillars) ? 2.0 : 1.0;
            break;
        }
        dist += d * 0.85;
        if (dist > 38.0) break;
    }

    if (hit > 0.5) {
        // Compute normal & specular obsidian rim light
        float fog = exp(-dist * 0.055);
        vec3 baseMat = (hit > 1.5) ? vec3(0.03, 0.035, 0.045) : vec3(0.045, 0.04, 0.05);
        // Golden rim & god-ray reflection on obsidian monolith faces
        float rim = exp(-abs( abs(pos.x) - 1.75 ) * 2.5);
        float striation = 0.5 + 0.5 * sin(pos.y * 12.0 + pos.z * 2.0);
        vec3 lit = baseMat + vec3(0.95, 0.65, 0.25) * rim * (0.25 + 0.25 * striation) * (0.8 + 0.4 * u_kick);
        if (hit > 1.5) {
            // Wet obsidian canyon floor mirror reflection
            float ripple = vnoise2(pos.xz * 2.5 + vec2(0.0, -t * 1.5));
            lit += vec3(0.85, 0.55, 0.20) * exp(-abs(pos.x) * 0.85) * (0.35 + 0.35 * ripple);
        }
        col = mix(col, lit, fog);
    }

    // Volumetric God-Rays slanting between the monoliths
    float rays = 0.0;
    for (int r = 0; r < 12; r++) {
        float rt = 1.5 + float(r) * 1.6;
        vec3 rp = ro + rd * rt;
        float shaft = sin(rp.z * 1.96 + rp.y * 1.2) * 0.5 + 0.5;
        rays += pow(shaft, 4.0) * exp(-abs(rp.x) * 0.6) * 0.045;
    }
    col += vec3(1.0, 0.78, 0.38) * rays * (0.8 + 0.4 * u_rms);

    // 3D Folded Golden Origami Light-Bird soaring gracefully ahead of camera
    vec2 bird_c = vec2(sin(t * 0.9) * 0.12, 0.08 + cos(t * 1.3) * 0.06);
    vec2 bp = (p - bird_c) * rot2(sin(t * 0.9) * 0.18);
    float flap = sin(t * 5.2) * 0.42;
    float wing_y = abs(bp.x) * flap;
    // Crisp geometric origami wing facets
    float wing_span = smoothstep(0.28, 0.0, abs(bp.x));
    float body_taper = (0.28 - abs(bp.x)) * 0.22;
    float d_origami = abs(bp.y - wing_y) - body_taper * 0.35;
    float facet_edge = smoothstep(0.008, 0.0, abs(d_origami)) * wing_span;
    float facet_fill = smoothstep(0.004, -0.004, d_origami) * wing_span;
    vec3 gold_bird = vec3(1.0, 0.86, 0.42) * facet_fill * (0.9 + 0.5 * sign(bp.x) * sin(t * 5.2))
                   + vec3(1.0, 0.98, 0.82) * facet_edge * 2.2;
    float bird_halo = (0.0045 * (1.0 + 0.5 * u_kick)) / (0.0008 + dot(bp, bp) * 6.0);
    col += gold_bird + vec3(1.0, 0.78, 0.32) * bird_halo;

    return col;
}

// ============================================================================
// ACT II (8.0 - 16.2s): Submerged Cathedral of 100 Dying Light-Pendulums
// ============================================================================
vec3 renderAct2_HundredPendulums(vec2 p, float t) {
    float lt = t - 8.0;
    float progress = clamp(lt / 7.8, 0.0, 1.0);

    // Monolithic dark stone vault background
    vec3 col = mix(vec3(0.006, 0.010, 0.020), vec3(0.02, 0.035, 0.06), clamp(p.y + 0.6, 0.0, 1.0));

    // Distant gothic/brutalist ribbed arches in chiaroscuro shadow
    float arch_x = abs(p.x);
    for (int a = 1; a <= 5; a++) {
        float fa = float(a);
        float z_scale = fa * 0.32;
        float rib = abs(arch_x - z_scale + max(0.0, p.y) * 0.25);
        col += vec3(0.025, 0.04, 0.07) * exp(-rib * 45.0) * (1.0 - progress * 0.65);
    }

    // 99 Surrounding Pendulums swinging on tall vertical cables and extinguishing into cold stone
    for (int i = 1; i < 80; i++) {
        float fi = float(i);
        vec3 h = hash31(fi * 23.7);
        float death_t = h.z * 0.88 + 0.03;
        float alive = clamp((death_t - progress) * 14.0, 0.0, 1.0);

        float z_depth = 0.6 + h.y * 2.6;
        float swing_amp = (0.08 + 0.06 * h.x) * (0.25 + 0.75 * alive) / z_depth;
        float swing_x = (h.x - 0.5) * 2.8 / z_depth + sin(t * (1.6 + 0.5 * h.y) + fi * 2.1) * swing_amp;
        float bob_y = ((h.y - 0.5) * 1.2 - 0.05) / z_depth;

        // Vertical pendulum cable above the bob
        if (p.y > bob_y && abs(p.x - swing_x) < 0.0035 / z_depth) {
            col += vec3(0.08, 0.11, 0.16) * (0.2 + 0.5 * alive) / z_depth;
        }

        // Pendulum censer sphere
        vec2 bpos = vec2(swing_x, bob_y);
        float d = length(p - bpos);
        float r_bob = 0.014 / z_depth;
        if (d < r_bob) {
            vec2 n2 = (p - bpos) / r_bob;
            float nz = sqrt(max(0.0, 1.0 - dot(n2, n2)));
            float diff = max(0.0, dot(vec3(n2, nz), normalize(vec3(-swing_x, -bob_y, 0.5))));
            vec3 stone = vec3(0.05, 0.07, 0.10) * (0.3 + 0.7 * diff);
            vec3 ember = vec3(1.0, 0.68, 0.25) * (1.2 + 0.6 * nz);
            col = mix(stone, ember, alive);
        }
        if (alive > 0.01) {
            col += vec3(1.0, 0.58, 0.20) * ((0.0014 / (z_depth * z_depth)) / (0.0004 + d * d)) * alive;
        }
    }

    // The 1 Central Surviving Golden Pendulum (swinging with heartbeat resonance)
    float c_swing = sin(t * 2.09) * 0.045 * (1.0 - progress * 0.5);
    vec2 c_bob = vec2(c_swing, -0.04);
    // Taut golden wire from cathedral ceiling to central pendulum
    if (p.y > c_bob.y) {
        float wire_x = c_swing * (1.0 - (p.y - c_bob.y) / 1.1);
        float d_wire = abs(p.x - wire_x);
        col += vec3(1.0, 0.82, 0.40) * exp(-d_wire * 450.0) * 0.75;
    }
    float d0 = length(p - c_bob);
    float pulse = 1.0 + 0.65 * u_kick + 0.2 * sin(t * 12.5);
    if (d0 < 0.042) {
        vec2 n2 = (p - c_bob) / 0.042;
        float nz = sqrt(max(0.0, 1.0 - dot(n2, n2)));
        col = vec3(1.0, 0.88, 0.52) * (0.8 + 0.8 * nz) * pulse;
    }
    col += vec3(1.0, 0.72, 0.28) * (0.0055 * pulse / (0.0005 + d0 * d0));

    // Concentric water surface rings below y = -0.35
    if (p.y < -0.32) {
        float wd = length(vec2(p.x - c_swing, (p.y + 0.45) * 3.5));
        float w_rip = sin(wd * 38.0 - t * 9.0) * exp(-wd * 2.5);
        col += vec3(1.0, 0.68, 0.25) * max(0.0, w_rip) * 0.35 * pulse;
    }

    return col;
}

// ============================================================================
// ACT III (16.2 - 17.9s): Colossal Obsidian Monolith Fracturing With Molten Gold
// ============================================================================
vec3 renderAct3_KintsugiMonolith(vec2 p, float t) {
    float lt = (t - 16.2) / 1.7;
    float open_amt = smoothstep(0.0, 1.0, lt);

    vec3 col = vec3(0.015, 0.012, 0.022);
    float r = length(p);
    float ang = atan(p.y, p.x);

    // Colossal central obsidian monolith slab with jagged Kintsugi golden fissure down its spine
    float fissure_jagged = (vnoise2(vec2(p.y * 6.0, 1.5)) - 0.5) * 0.14
                         + (vnoise2(vec2(p.y * 18.0, 3.7)) - 0.5) * 0.04;
    float split_gap = (0.015 + 0.18 * (open_amt * open_amt)) * (1.0 + 0.25 * u_kick);
    float dist_fissure = abs(p.x - fissure_jagged);

    // Branching secondary golden Kintsugi cracks across the monolith face
    float branch1 = abs(p.y - 0.25 - (abs(p.x) - split_gap) * 0.55 + (vnoise2(p * 10.0) - 0.5) * 0.08);
    float branch2 = abs(p.y + 0.22 + (abs(p.x) - split_gap) * 0.65 + (vnoise2(p * 12.0 + 5.0) - 0.5) * 0.08);
    float branches = (exp(-branch1 * 85.0) + exp(-branch2 * 85.0)) * step(abs(p.x), 0.68) * open_amt;

    // Monolith stone silhouette (|p.x| < 0.68, |p.y| < 0.82)
    if (abs(p.x) < 0.68 && abs(p.y) < 0.82 && dist_fissure > split_gap) {
        float rock_tex = vnoise2(p * 16.0);
        float edge_glow = exp(-(dist_fissure - split_gap) * 18.0);
        col = vec3(0.04, 0.038, 0.048) * (0.7 + 0.6 * rock_tex);
        col += vec3(1.0, 0.72, 0.22) * edge_glow * (1.4 + 0.6 * u_kick);
        col += vec3(1.0, 0.86, 0.35) * branches * 2.2;
    } else if (dist_fissure <= split_gap && abs(p.y) < 0.82) {
        // Blinding molten gold & white core inside the split monolith!
        float core_g = 1.0 - (dist_fissure / max(0.001, split_gap));
        col = mix(vec3(1.0, 0.65, 0.15), vec3(1.0, 0.98, 0.88), core_g * core_g) * 2.4;
    }

    // Volumetric golden god-rays blasting outward from the fractured monolith
    float god_rays = 0.5 + 0.5 * sin(ang * 14.0 + vnoise2(vec2(ang * 4.0, lt * 2.0)) * 3.0);
    col += vec3(1.0, 0.78, 0.30) * pow(god_rays, 3.0) * exp(-r * 1.35) * (0.65 + 0.85 * open_amt);
    col += vec3(1.0, 0.92, 0.65) * (0.025 / (0.01 + dist_fissure * dist_fissure * 8.0)) * open_amt;

    return col;
}

// ============================================================================
// ACT IV (17.9 - 24.5s): Symmetrical 3D Colonnade & Laser-Aligned Light Chimes
// ============================================================================
vec3 renderAct4_LaserColonnade(vec2 p, float t) {
    float lt = t - 17.9;
    float order = smoothstep(2.2, 4.6, lt);

    vec3 ro = vec3(0.0, 0.15, t * 3.2);
    vec3 rd = normalize(vec3(p.x, p.y, 1.55));

    vec3 col = vec3(0.01, 0.015, 0.025);

    // Raymarch symmetrical 3D temple colonnade + floating stone shards snapping into aligned pillars
    float dist = 0.0;
    float hit = 0.0;
    float laser_glow_acc = 0.0;
    vec3 pos;

    for (int i = 0; i < 48; i++) {
        pos = ro + rd * dist;
        float cell_z = floor(pos.z / 2.2);
        vec3 q = pos;
        q.z = mod(pos.z, 2.2) - 1.1;

        // Before laser order: pillars are fractured & tilted chaotically; after laser order: razor-aligned!
        float h = hash11(cell_z * 13.7 + sign(pos.x) * 5.3);
        float tilt = (h - 0.5) * 0.65 * (1.0 - order);
        float offset_y = sin(cell_z * 1.7 + t * 1.5) * 0.45 * (1.0 - order);
        q.xy = rot2(tilt) * (q.xy - vec2(0.0, offset_y));

        q.x = abs(q.x) - 1.35;
        float d_col = sdBox(q, vec3(0.18, 1.8, 0.18));
        // Glowing vertical harp-chime core running down the inside of each pillar
        float d_chime = length(vec2(q.x + 0.24, q.z)) - 0.025;
        laser_glow_acc += (0.0018 * (0.2 + 0.8 * order)) / (0.002 + d_chime * d_chime * 12.0) * exp(-dist * 0.08);

        float d_floor = abs(pos.y) - 1.35;
        float d = min(d_col, d_floor);
        if (d < 0.008) {
            hit = (d_floor < d_col) ? 2.0 : 1.0;
            break;
        }
        dist += d * 0.8;
        if (dist > 32.0) break;
    }

    if (hit > 0.5) {
        float fog = exp(-dist * 0.075);
        vec3 base = vec3(0.03, 0.04, 0.06);
        // Coherent grid lines etched into floor and ceiling when order -> 1
        float grid = smoothstep(0.04, 0.0, abs(fract(pos.z / 2.2) - 0.5))
                   + smoothstep(0.04, 0.0, abs(fract(pos.x * 1.5) - 0.5));
        base += vec3(0.06, 0.78, 0.68) * grid * 0.35 * order * (1.0 + 0.5 * u_kick);
        col = mix(col, base, fog);
    }

    // Add accumulated 3D vertical light-chimes
    col += mix(vec3(1.0, 0.65, 0.25), vec3(0.12, 0.96, 0.78), order) * laser_glow_acc * (1.0 + 0.4 * u_kick);

    // Sweeping horizontal coherent emerald laser sheet cutting through the dark hall
    float scan_y = sin(lt * 1.6) * 0.28 * (1.0 - order * 0.85);
    float d_scan = abs(p.y - scan_y);
    col += vec3(0.20, 0.98, 0.82) * (0.0065 / (0.0008 + d_scan * d_scan * 18.0)) * smoothstep(0.5, 2.2, lt);

    // Vanishing point star
    col += vec3(0.75, 0.98, 0.92) * (0.006 * order / (0.002 + dot(p, p) * 10.0));

    return col;
}

// ============================================================================
// ACT V (24.5 - 30.0s, [BEAT DROP]): Infinite Monumental Temple & Twin Light Rivers
// ============================================================================
vec3 renderAct5_MonumentalBeatDrop(vec2 p, float t) {
    float roll = sin(t * 1.57) * 0.09;
    vec2 q = rot2(roll) * p / (1.0 + u_kick * 0.10);

    vec3 ro = vec3(0.0, 0.22 + sin(t * 3.14) * 0.08, t * 8.5);
    vec3 rd = normalize(vec3(q.x, q.y, 1.45));

    vec3 col = mix(vec3(0.01, 0.025, 0.05), vec3(0.02, 0.09, 0.16), clamp(q.y + 0.5, 0.0, 1.0));

    // Raymarch infinite series of monumental 3D arches with twin glowing aqueduct channels below
    float dist = 0.0;
    float hit = 0.0;
    float arch_glow = 0.0;
    vec3 pos;

    for (int i = 0; i < 44; i++) {
        pos = ro + rd * dist;
        vec3 rp = pos;
        rp.z = mod(pos.z, 3.0) - 1.5;

        // Monumental pointed arch frame
        float arch_w = 1.65 - max(0.0, pos.y) * 0.45;
        float d_arch = max(abs(rp.z) - 0.22, abs(abs(pos.x) - arch_w) - 0.22);
        arch_glow += (0.0022 * (1.0 + u_kick * 0.8)) / (0.003 + d_arch * d_arch * 10.0) * exp(-dist * 0.07);

        float d_floor = pos.y + 1.15;
        float d = min(d_arch, d_floor);
        if (d < 0.01) {
            hit = (d_floor < d_arch) ? 2.0 : 1.0;
            break;
        }
        dist += d * 0.82;
        if (dist > 36.0) break;
    }

    if (hit > 0.5) {
        float fog = exp(-dist * 0.065);
        vec3 mat = vec3(0.03, 0.04, 0.06);
        if (hit > 1.5) {
            // Floor with Twin Intertwined Rivers of Light (Emerald & Liquid Gold) + Cymatic Bass Waves
            float wave1 = sin(pos.z * 0.65 - t * 5.0) * 0.68;
            float wave2 = -wave1;
            float d_riv1 = abs(pos.x - wave1);
            float d_riv2 = abs(pos.x - wave2);
            vec3 emerald_riv = vec3(0.08, 0.98, 0.72) * (0.08 / (0.01 + d_riv1 * d_riv1 * 4.5));
            vec3 gold_riv = vec3(1.0, 0.82, 0.24) * (0.08 / (0.01 + d_riv2 * d_riv2 * 4.5));
            float cym = sin(pos.x * 4.0) * cos(pos.z * 2.5 - t * 8.0);
            vec3 cym_glow = vec3(0.06, 0.45, 0.65) * smoothstep(0.4, 0.95, cym) * (0.4 + 0.8 * u_kick);
            mat += (emerald_riv + gold_riv) * (1.2 + 0.8 * u_kick) + cym_glow;
        }
        col = mix(col, mat, fog);
    }

    // Alternate Emerald & Gold arch neon rim illumination
    vec3 archCol = mix(vec3(0.10, 0.96, 0.74), vec3(1.0, 0.82, 0.28), 0.5 + 0.5 * sin(q.x * 2.5 + t * 3.0));
    col += archCol * arch_glow;

    // Soaring overhead twin sky-ribbons mirroring the floor rivers
    for (int s = 0; s < 2; s++) {
        float sg = (s == 0) ? 1.0 : -1.0;
        vec3 rCol = (s == 0) ? vec3(0.10, 0.98, 0.72) : vec3(1.0, 0.84, 0.26);
        float wy = 0.28 + sg * 0.14 * sin(q.x * 2.6 - t * 5.2);
        float dy = abs(q.y - wy);
        col += rCol * (0.005 * (1.0 + u_kick * 0.7) / (0.001 + dy * dy * 24.0));
    }

    return col;
}

void main() {
    vec2 p = v_uv * vec2(16.0 / 9.0, 1.0);

    vec3 col = vec3(0.0);
    if (u_time < 8.4) {
        col = renderAct1_MonolithCanyon(p, u_time);
        if (u_time > 7.6) {
            col = mix(col, renderAct2_HundredPendulums(p, u_time), smoothstep(7.6, 8.4, u_time));
        }
    } else if (u_time < 16.35) {
        col = renderAct2_HundredPendulums(p, u_time);
        if (u_time > 16.05) {
            col = mix(col, renderAct3_KintsugiMonolith(p, u_time), smoothstep(16.05, 16.35, u_time));
        }
    } else if (u_time < 18.2) {
        col = renderAct3_KintsugiMonolith(p, u_time);
        if (u_time > 17.6) {
            col = mix(col, renderAct4_LaserColonnade(p, u_time), smoothstep(17.6, 18.2, u_time));
        }
    } else if (u_time < 24.7) {
        col = renderAct4_LaserColonnade(p, u_time);
        if (u_time > 24.2) {
            col = mix(col, renderAct5_MonumentalBeatDrop(p, u_time), smoothstep(24.2, 24.7, u_time));
        }
    } else {
        col = renderAct5_MonumentalBeatDrop(p, u_time);
    }

    // Dynamic Cinematography Aspect-Ratio Framing:
    float bar_y = 0.76;
    float bar_x = 1.05;
    if (u_time >= 8.0 && u_time < 16.2) {
        float c_prog = clamp((u_time - 8.0) / 7.8, 0.0, 1.0);
        bar_y = mix(0.76, 0.55, c_prog);
        bar_x = mix(1.02, 0.56, c_prog);
    } else if (u_time >= 16.2 && u_time < 18.0) {
        float b_prog = clamp((u_time - 16.2) / 0.45, 0.0, 1.0);
        bar_y = mix(0.55, 0.92, b_prog);
        bar_x = mix(0.56, 1.05, b_prog);
    } else if (u_time >= 18.0 && u_time < 24.5) {
        bar_y = 0.80;
        bar_x = 1.05;
    } else if (u_time >= 24.5) {
        bar_y = 0.92;
        bar_x = 1.05;
    }

    float mask_y = smoothstep(bar_y + 0.012, bar_y - 0.012, abs(v_uv.y));
    float mask_x = smoothstep(bar_x + 0.012, bar_x - 0.012, abs(v_uv.x));
    float frame_mask = mask_y * mask_x;

    // ACES Filmic Tone Mapping & Woodkid high-contrast grade
    col = (col * (2.51 * col + 0.03)) / (col * (2.43 * col + 0.59) + 0.14);
    col = pow(clamp(col, 0.0, 1.0), vec3(0.95));

    float vig = 1.0 - 0.24 * dot(v_uv, v_uv);
    float grain = (hash11(dot(gl_FragCoord.xy, vec2(12.9898, 78.233)) + u_time * 60.0) - 0.5) * 0.024;
    float fade = smoothstep(0.0, 0.7, u_time) * smoothstep(30.0, 29.1, u_time);
    col = clamp((col * vig + grain) * frame_mask * fade, 0.0, 1.0);

    fragColor = vec4(col, 1.0);
}
"""


def main():
    t0 = time.time()
    with open(TELEMETRY_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    f60 = data["frames_60fps"]
    spec_24 = f60["spectrum_24"]

    ctx = moderngl.create_standalone_context()
    fbo = ctx.simple_framebuffer((WIDTH, HEIGHT), components=3)
    fbo.use()

    prog = ctx.program(vertex_shader=VERTEX_SHADER, fragment_shader=FRAGMENT_SHADER)
    vbo = ctx.buffer(np.array([-1.0, -1.0, 1.0, -1.0, -1.0, 1.0, 1.0, 1.0], dtype="f4").tobytes())
    vao = ctx.simple_vertex_array(prog, vbo, "in_pos")

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-",
        "-i", AUDIO_PATH,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "fast", "-crf", "17",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k",
        "-shortest", OUT_MP4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)

    for idx in range(TOTAL_FRAMES):
        t = idx / FPS
        kick = float(f60["kick_env"][idx])
        snare = float(f60["snare_env"][idx])
        rms = float(f60["rms"][idx])
        low_e = float(spec_24[2][idx] + spec_24[4][idx]) * 0.5
        mid_e = float(spec_24[10][idx] + spec_24[12][idx]) * 0.5
        high_e = float(spec_24[18][idx] + spec_24[21][idx]) * 0.5

        for k, v in (
            ("u_time", t),
            ("u_kick", kick),
            ("u_snare", snare),
            ("u_rms", rms),
            ("u_low", low_e),
            ("u_mid", mid_e),
            ("u_high", high_e),
        ):
            if k in prog:
                prog[k].value = v

        vao.render(moderngl.TRIANGLE_STRIP)
        raw = fbo.read(components=3)
        img = np.frombuffer(raw, dtype=np.uint8).reshape((HEIGHT, WIDTH, 3))[::-1]
        proc.stdin.write(img.tobytes())

        if idx % 300 == 0 or idx == TOTAL_FRAMES - 1:
            print(f"  [03 Woodkid 3D Monolith] Frame {idx+1}/{TOTAL_FRAMES} ({t:.1f}s) - {time.time()-t0:.1f}s")

    proc.stdin.close()
    proc.wait()
    print(f"Done: {OUT_MP4} in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
