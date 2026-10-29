"""
Engine 04 (V4 Metaphor Suite): Porter Robinson / Makoto Shinkai Painterly Anamorphic Poetics.
Hardware-accelerated ModernGL painterly multi-plane sky shader, FLUX atmospheric texture conditioning,
mirror-lake water reflections, rain-on-glass refraction, floating Tōrō-nagashi river lanterns,
and Kintsugi petal bloom.
Zero literal drawings, zero cartoon characters, zero text/subtitles/HUD.

5 Non-Literal Visual Metaphor Acts (0.0s -> 30.0s @ 1080p60):
- Act I   (0.0s - 8.0s):  Lush painterly Shinkai golden-hour cumulonimbus clouds & crepuscular sunbeams reflected in an infinite alpine mirror lake as a warm glowing origami glider soars above its water reflection.
- Act II  (8.0s - 16.2s): Twilight rain on glass & 100 floating paper water-lanterns (Tōrō nagashi) drifting on dark water, extinguishing one by one on the beat until only 1 central warm lantern remains.
- Act III (16.2s - 17.9s): On "I SURVIVED", Kintsugi gold veins and a storm of glowing bioluminescent blossom petals burst from the lone lantern, parting the storm clouds.
- Act IV  (17.9s - 24.5s): Swirling twilight mist swept by a coherent horizon beam that weaves a celestial harp-loom of emerald and starlight threads reflected in the mirror water.
- Act V   (24.5s - 30.0s): [BEAT DROP] Soaring across a star-mirror ocean beneath twin intertwined aurora sky-rivers (Bioluminescent Emerald & Sunset Gold) pulsing to 119.68 BPM.
"""

import json
import os
import subprocess
import time
import cv2
import moderngl
import numpy as np

WIDTH, HEIGHT = 1920, 1080
FPS = 60
TOTAL_FRAMES = 1800

BASE_DIR = r"e:\Workspace\AI Music Studio\_research\video_shootout_06"
TELEMETRY_PATH = os.path.join(BASE_DIR, "shared", "director_telemetry_30s.json")
AUDIO_PATH = os.path.join(BASE_DIR, "shared", "audio_30s.wav")
COVER_PATH = r"e:\Workspace\AI Music Studio\The Statistics Series\Vol 1 - The Foundation\06 - The Twin Rivers\06 - The Twin Rivers (V1) - Cover.png"
OUT_DIR = os.path.join(BASE_DIR, "outputs_v4_metaphor")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_MP4 = os.path.join(OUT_DIR, "04_PorterRobinson_Painterly_Anamorphic_Poetics_30s.mp4")

VERTEX_SHADER = """
#version 330
in vec2 in_pos;
out vec2 v_uv;
void main() {
    v_uv = in_pos * 0.5 + 0.5;
    gl_Position = vec4(in_pos, 0.0, 1.0);
}
"""

FRAGMENT_SHADER = """
#version 330
in vec2 v_uv;
out vec4 fragColor;

uniform sampler2D u_cover;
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

float fbm2(vec2 p) {
    float v = 0.0;
    float a = 0.5;
    mat2 rot = mat2(0.8, 0.6, -0.6, 0.8);
    for (int i = 0; i < 5; i++) {
        v += a * vnoise2(p);
        p = rot * p * 2.02 + vec2(7.3, 11.9);
        a *= 0.5;
    }
    return v;
}

// ============================================================================
// ACT I (0.0 - 8.0s): Painterly Shinkai Golden-Hour Sky, Mirror Lake & Paper Glider
// ============================================================================
vec3 evalPainterlySkyAct1(vec2 p, float t) {
    // Multi-tone Makoto Shinkai twilight-gold gradient (violet zenith -> coral -> liquid amber horizon)
    float y = clamp(p.y * 1.15, 0.0, 1.0);
    vec3 c_hor = vec3(1.0, 0.58, 0.25);
    vec3 c_mid = vec3(0.78, 0.34, 0.48);
    vec3 c_top = vec3(0.12, 0.16, 0.38);
    vec3 sky = mix(c_hor, c_mid, smoothstep(0.0, 0.45, y));
    sky = mix(sky, c_top, smoothstep(0.35, 1.0, y));

    // Subtle painterly brushstroke texture from FLUX plate
    vec2 cov_uv = clamp(vec2(p.x * 0.28 + 0.5 + t * 0.008, y * 0.7 + 0.15), 0.0, 1.0);
    vec3 cov = texture(u_cover, cov_uv).rgb;
    sky = mix(sky, cov * vec3(1.2, 0.9, 0.75), 0.22);

    // Towering painterly cumulonimbus cloud billows lit from within by sunset gold
    vec2 cp = vec2(p.x * 1.35 - t * 0.06, y * 2.1);
    float n1 = fbm2(cp);
    float n2 = fbm2(cp * 2.1 + vec2(n1 * 1.4, -t * 0.04));
    float cloud_mask = smoothstep(0.42, 0.72, n2 - y * 0.28);
    float rim = smoothstep(0.40, 0.54, n2 - y * 0.28) - smoothstep(0.54, 0.72, n2 - y * 0.28);
    vec3 cloud_shadow = vec3(0.28, 0.20, 0.38);
    vec3 cloud_lit = vec3(1.0, 0.76, 0.42);
    vec3 cloud_col = mix(cloud_shadow, cloud_lit, clamp(n1 * 1.4, 0.0, 1.0)) + vec3(1.0, 0.92, 0.65) * rim * 1.2;
    sky = mix(sky, cloud_col, cloud_mask * 0.85);

    // Sunburst & crepuscular rays at horizon (x = 0.0, y = 0.08)
    vec2 sun_p = p - vec2(0.0, 0.08);
    float sun_d = length(sun_p);
    float ray_ang = atan(sun_p.y, sun_p.x);
    float rays = 0.5 + 0.5 * sin(ray_ang * 16.0 + t * 0.5);
    sky += vec3(1.0, 0.88, 0.55) * exp(-sun_d * 2.4) * (0.65 + 0.35 * rays) * (0.9 + 0.3 * u_kick);

    // Weightless Golden Paper Glider & trailing silk ribbon in sky
    vec2 glider_pos = vec2(sin(t * 0.75) * 0.35, 0.34 + cos(t * 1.1) * 0.07);
    vec2 gp = p - glider_pos;
    float wing = abs(gp.y - abs(gp.x) * 0.32 * sin(t * 4.5));
    float glider_mask = exp(-wing * 95.0) * smoothstep(0.18, 0.0, abs(gp.x));
    sky += vec3(1.0, 0.96, 0.78) * glider_mask * 1.8;

    // Ribbon trail behind glider
    if (p.x < glider_pos.x + 0.4 && p.x > glider_pos.x - 0.8) {
        float trail_x = p.x - glider_pos.x;
        float trail_y = glider_pos.y + sin(trail_x * 8.0 + t * 5.0) * 0.04 * abs(trail_x);
        float dt_rib = abs(p.y - trail_y);
        sky += vec3(1.0, 0.85, 0.45) * (0.0025 / (0.0004 + dt_rib * dt_rib * 16.0)) * exp(-abs(trail_x) * 3.2);
    }

    return sky;
}

vec3 renderAct1_MirrorLakeSky(vec2 p, float t) {
    float horizon = -0.14;
    if (p.y >= horizon) {
        vec2 sp = vec2(p.x, p.y - horizon);
        return evalPainterlySkyAct1(sp, t);
    } else {
        // Rippling Alpine Mirror Lake reflecting the entire painted sky & glider
        float depth = horizon - p.y;
        float ripple_x = sin(depth * 65.0 - t * 4.5 + p.x * 8.0) * 0.018 * depth;
        float ripple_y = cos(depth * 45.0 - t * 3.2) * 0.012 * depth;
        vec2 refl_p = vec2(p.x + ripple_x, depth + ripple_y);
        vec3 refl = evalPainterlySkyAct1(refl_p, t) * vec3(0.82, 0.86, 0.95);
        // Specular water shimmer lines near horizon
        float spec = pow(0.5 + 0.5 * sin(depth * 140.0 - t * 6.0 + vnoise2(p * 18.0) * 5.0), 8.0);
        refl += vec3(1.0, 0.85, 0.50) * spec * exp(-abs(p.x) * 1.6) * 0.45;
        return refl;
    }
}

// ============================================================================
// ACT II (8.0 - 16.2s): Rain on Glass & 100 Floating River Lanterns (Tōrō Nagashi)
// ============================================================================
vec3 renderAct2_RiverLanterns(vec2 p, float t) {
    float lt = t - 8.0;
    float progress = clamp(lt / 7.8, 0.0, 1.0);

    // Rain droplets streaking down camera glass (refracting coordinates slightly)
    vec2 rain_uv = p * vec2(8.0, 3.5) + vec2(0.0, t * 1.4);
    float drop = smoothstep(0.78, 0.95, vnoise2(rain_uv));
    p += vec2(0.0, -drop * 0.015);

    // Deep twilight river & distant misty shore
    vec3 col = mix(vec3(0.008, 0.015, 0.032), vec3(0.025, 0.045, 0.085), clamp(p.y + 0.5, 0.0, 1.0));

    // 99 Floating Paper Water-Lanterns (Tōrō nagashi) with water reflections below each lantern
    for (int i = 1; i < 82; i++) {
        float fi = float(i);
        vec3 h = hash31(fi * 29.3);
        float death_t = h.z * 0.88 + 0.03;
        float alive = clamp((death_t - progress) * 14.0, 0.0, 1.0);

        float z_d = 0.55 + h.y * 2.4;
        vec2 lpos = vec2(
            ((fract(h.x + lt * 0.025 * (0.5 + h.z)) - 0.5) * 3.0) / z_d,
            ((h.y - 0.55) * 1.15) / z_d
        );
        vec2 dp = p - lpos;
        // Lantern warm body + vertical shimmer reflection in dark water below
        float d_lantern = length(dp * vec2(1.0, 1.25));
        float d_refl = length((dp + vec2(sin(p.y * 80.0 + t * 5.0) * 0.006, 0.035 / z_d)) * vec2(1.4, 0.45));

        if (alive > 0.01) {
            vec3 lcol = mix(vec3(1.0, 0.48, 0.18), vec3(1.0, 0.82, 0.38), h.x);
            float glow = (0.0018 / (z_d * z_d)) / (0.0004 + d_lantern * d_lantern);
            float refl_glow = (0.0009 / (z_d * z_d)) / (0.0006 + d_refl * d_refl) * step(p.y, lpos.y);
            col += lcol * (glow + refl_glow) * alive * 0.55;
        } else {
            // Cold rain ripple ring expanding where the lantern went dark
            float rip_age = fract((progress - death_t) * 2.5);
            float rip_r = rip_age * (0.14 / z_d);
            float d_ring = abs(length(dp * vec2(1.0, 2.2)) - rip_r);
            col += vec3(0.16, 0.26, 0.40) * exp(-d_ring * 180.0) * (1.0 - rip_age) * 0.35;
        }
    }

    // The 1 Surviving Central Paper Lantern & its Golden Water Reflection
    vec2 c_pos = vec2(sin(t * 1.2) * 0.012, 0.02 + cos(t * 1.5) * 0.008);
    vec2 dc = p - c_pos;
    float pulse = 1.0 + 0.65 * u_kick + 0.2 * sin(t * 10.0);
    float d0 = length(dc * vec2(1.0, 1.15));
    col += vec3(1.0, 0.78, 0.32) * (0.0052 * pulse / (0.0004 + d0 * d0));
    // Rippling golden reflection column beneath the lone lantern
    if (p.y < c_pos.y) {
        float w_wave = sin((c_pos.y - p.y) * 95.0 - t * 7.0) * 0.012;
        float d_r0 = length(vec2(dc.x + w_wave, (dc.y + 0.08) * 0.35));
        col += vec3(1.0, 0.68, 0.25) * (0.0028 * pulse / (0.0006 + d_r0 * d_r0));
    }

    return col;
}

// ============================================================================
// ACT III (16.2 - 17.9s): Kintsugi Gold Veins & Swirling Bioluminescent Blossom Storm
// ============================================================================
vec3 renderAct3_PetalSupernova(vec2 p, float t) {
    float lt = (t - 16.2) / 1.7;
    float r = length(p);
    float ang = atan(p.y, p.x);

    // Storm clouds parting to reveal warm golden-rose light
    vec3 col = mix(vec3(0.04, 0.02, 0.06), vec3(0.55, 0.25, 0.35), exp(-r * 1.4) * sin(lt * 3.14159));

    // Radial Kintsugi gold veins branching across the frame
    float vein_n = vnoise2(vec2(ang * 5.0, r * 6.0 - lt * 2.5));
    float vein = smoothstep(0.06, 0.0, abs(sin(ang * 9.0 + vein_n * 4.5)) * r);
    col += vec3(1.0, 0.86, 0.38) * vein * smoothstep(lt * 2.2 + 0.2, 0.0, r) * 1.8;

    // 90 Swirling Bioluminescent Cherry / Lotus Petals Carried on a Golden Vortex
    for (int i = 0; i < 90; i++) {
        float fi = float(i);
        vec3 h = hash31(fi * 19.7);
        float p_rad = (0.04 + h.x * 1.45) * pow(lt + 0.12, 0.65);
        float p_ang = h.y * 6.28318 + lt * (1.8 + h.z * 1.5) + sin(fi) * 0.5;
        vec2 ppos = vec2(cos(p_ang), sin(p_ang) * 0.72) * p_rad;

        vec2 dp = p - ppos;
        float rot_a = t * 4.0 + fi;
        dp = mat2(cos(rot_a), -sin(rot_a), sin(rot_a), cos(rot_a)) * dp;
        // Petal tear-drop shape
        float d_petal = length(dp * vec2(1.0, 2.2));
        vec3 pcol = mix(vec3(1.0, 0.85, 0.38), vec3(1.0, 0.45, 0.68), h.z);
        col += pcol * (0.0012 / (0.00015 + d_petal * d_petal)) * 0.45;
    }

    // Radiant white-gold core bloom
    col += vec3(1.0, 0.94, 0.72) * (0.028 * (1.0 + 0.5 * u_kick) / (0.002 + r * r * 5.0));
    return col;
}

// ============================================================================
// ACT IV (17.9 - 24.5s): Swirling Twilight Mist -> Celestial Loom on Mirror Water
// ============================================================================
vec3 renderAct4_CelestialLoom(vec2 p, float t) {
    float lt = t - 17.9;
    float order = smoothstep(2.0, 4.8, lt);

    // Painterly twilight starfield & mist
    float mist = fbm2(p * 2.4 + vec2(t * 0.25, -t * 0.15));
    vec3 col = mix(vec3(0.015, 0.02, 0.045), vec3(0.16, 0.10, 0.22), mist * (1.0 - order * 0.5));

    // Mirror horizon at y = 0.0: upper half is sky loom, lower half is rippling water reflection
    float is_water = step(p.y, 0.0);
    vec2 q = p;
    if (is_water > 0.5) {
        q.y = -p.y;
        q.x += sin(q.y * 75.0 - t * 5.0) * 0.012 * (1.0 - order * 0.4);
    }

    // Converging celestial harp strings stretching from horizon to zenith
    float fov = 1.0 / max(0.06, q.y + 0.05);
    float sx = q.x * fov;
    float chaos = (mist - 0.5) * 2.4 * (1.0 - order);
    float str_phase = abs(fract((sx + chaos) * 1.15) - 0.5);
    float vib = sin(fov * 2.2 - t * 16.0) * (0.035 + 0.06 * u_mid) * order;
    float d_str = abs(str_phase - vib);

    vec3 str_col = mix(vec3(0.12, 0.96, 0.78), vec3(1.0, 0.84, 0.38), 0.5 + 0.5 * sin(sx * 0.9));
    float str_glow = (0.016 * (0.2 + 0.8 * order) * (1.0 + 0.45 * u_kick)) / (0.0025 + d_str * d_str * 15.0);
    col += str_col * str_glow * exp(-fov * 0.13) * (is_water > 0.5 ? 0.68 : 1.0);

    // Horizon laser beam & starlight dust
    float d_hor = abs(p.y);
    col += vec3(0.35, 0.98, 0.85) * (0.006 * order / (0.0008 + d_hor * d_hor * 20.0));

    return col;
}

// ============================================================================
// ACT V (24.5 - 30.0s, [BEAT DROP]): Twin Aurora Sky-Rivers Over Infinite Mirror Ocean
// ============================================================================
vec3 renderAct5_AuroraMirrorOcean(vec2 p, float t) {
    float horizon = -0.10;
    bool in_water = (p.y < horizon);
    vec2 q = p;
    if (in_water) {
        float depth = horizon - p.y;
        float cym_ripple = sin(depth * 55.0 - t * 8.0) * cos(p.x * 12.0 + t * 4.0) * (0.015 + 0.025 * u_kick);
        q = vec2(p.x + cym_ripple, horizon + depth);
    }

    // Painterly night-aurora cosmos sky
    float y_norm = clamp(q.y - horizon, 0.0, 1.2);
    vec3 col = mix(vec3(0.02, 0.08, 0.18), vec3(0.06, 0.03, 0.14), y_norm);

    // Blend subtle FLUX painterly texture into aurora sky
    vec2 cov_uv = fract(vec2(q.x * 0.25 + 0.5 + t * 0.03, y_norm * 0.6));
    col += texture(u_cover, cov_uv).rgb * 0.15;

    // Twin Intertwined Aurora Sky-Rivers (Bioluminescent Emerald & Sunset Gold)
    for (int r = 0; r < 2; r++) {
        float sg = (r == 0) ? 1.0 : -1.0;
        vec3 rCol = (r == 0) ? vec3(0.10, 0.98, 0.72) : vec3(1.0, 0.82, 0.28);
        for (int f = 0; f < 4; f++) {
            float ff = float(f) * 0.4;
            float ay = 0.28 + sg * 0.18 * sin(q.x * 2.1 - t * 4.6 + ff)
                     + 0.06 * cos(q.x * 4.8 + t * 6.5 - ff);
            float dy = abs(q.y - ay);
            // Vertical aurora curtain shimmer above each river filament
            float curtain = exp(-max(0.0, q.y - ay) * 7.5) * step(ay, q.y) * (0.5 + 0.5 * sin(q.x * 18.0 + t * 5.0));
            float core = (0.005 * (1.0 + 0.7 * u_kick)) / (0.0008 + dy * dy * 24.0);
            col += rCol * (core + curtain * 0.09);
        }
    }

    // Rising starlight motes from the mirror ocean into the sky
    for (int m = 0; m < 28; m++) {
        float fi = float(m);
        vec3 h = hash31(fi * 13.7);
        vec2 mpos = vec2(
            (h.x - 0.5) * 3.1 + sin(t * 2.0 + fi) * 0.06,
            fract(h.y + t * (0.18 + h.z * 0.15)) * 1.6 - 0.7
        );
        float dm = length(p - mpos);
        vec3 mcol = (m % 2 == 0) ? vec3(0.25, 1.0, 0.82) : vec3(1.0, 0.88, 0.42);
        col += mcol * (0.0009 * (1.0 + u_kick) / (0.0003 + dm * dm));
    }

    if (in_water) {
        // Cymatic water wave crests on the mirror ocean
        float depth = horizon - p.y;
        float crest = pow(0.5 + 0.5 * sin(depth * 85.0 - t * 9.0 + cos(p.x * 10.0) * 2.0), 6.0);
        col = col * vec3(0.78, 0.88, 0.96) + vec3(0.25, 0.95, 0.82) * crest * (0.25 + 0.45 * u_kick);
    }

    return col;
}

void main() {
    vec2 p = (v_uv - 0.5) * vec2(16.0 / 9.0 * 2.0, 2.0);

    vec3 col = vec3(0.0);
    if (u_time < 8.4) {
        col = renderAct1_MirrorLakeSky(p, u_time);
        if (u_time > 7.6) {
            col = mix(col, renderAct2_RiverLanterns(p, u_time), smoothstep(7.6, 8.4, u_time));
        }
    } else if (u_time < 16.35) {
        col = renderAct2_RiverLanterns(p, u_time);
        if (u_time > 16.05) {
            col = mix(col, renderAct3_PetalSupernova(p, u_time), smoothstep(16.05, 16.35, u_time));
        }
    } else if (u_time < 18.2) {
        col = renderAct3_PetalSupernova(p, u_time);
        if (u_time > 17.6) {
            col = mix(col, renderAct4_CelestialLoom(p, u_time), smoothstep(17.6, 18.2, u_time));
        }
    } else if (u_time < 24.7) {
        col = renderAct4_CelestialLoom(p, u_time);
        if (u_time > 24.2) {
            col = mix(col, renderAct5_AuroraMirrorOcean(p, u_time), smoothstep(24.2, 24.7, u_time));
        }
    } else {
        col = renderAct5_AuroraMirrorOcean(p, u_time);
    }

    // Dynamic Cinematography Aspect-Ratio Framing:
    vec2 ndc = v_uv * 2.0 - 1.0;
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

    float mask_y = smoothstep(bar_y + 0.012, bar_y - 0.012, abs(ndc.y));
    float mask_x = smoothstep(bar_x + 0.012, bar_x - 0.012, abs(ndc.x));
    float frame_mask = mask_y * mask_x;

    // ACES Filmic Tone Mapping
    col = (col * (2.51 * col + 0.03)) / (col * (2.43 * col + 0.59) + 0.14);
    col = pow(clamp(col, 0.0, 1.0), vec3(0.92));

    float vig = 1.0 - 0.18 * dot(ndc, ndc);
    float grain = (hash11(dot(gl_FragCoord.xy, vec2(12.9898, 78.233)) + u_time * 60.0) - 0.5) * 0.022;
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

    # Load FLUX cover plate for subtle painterly atmosphere conditioning
    if os.path.exists(COVER_PATH):
        bgr = cv2.imread(COVER_PATH)
        rgb_cov = cv2.cvtColor(cv2.resize(bgr, (512, 512)), cv2.COLOR_BGR2RGB)
        rgb_cov = cv2.GaussianBlur(rgb_cov, (31, 31), 9.0)
    else:
        rgb_cov = np.full((512, 512, 3), (40, 25, 18), dtype=np.uint8)

    cov_tex = ctx.texture((512, 512), 3, rgb_cov.tobytes())
    cov_tex.use(0)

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
            ("u_cover", 0),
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
            print(f"  [04 PorterRobinson Painterly] Frame {idx+1}/{TOTAL_FRAMES} ({t:.1f}s) - {time.time()-t0:.1f}s")

    proc.stdin.close()
    proc.wait()
    print(f"Done: {OUT_MP4} in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()

