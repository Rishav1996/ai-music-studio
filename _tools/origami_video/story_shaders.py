"""Unified Architectural Museum Monochrome Shader Suite for Production Origami Videos & Covers (GLSL 330).

Palette (Strict Single-Color Monochrome Standard):
  - Paper Front:  Matte Cotton White (#F7F5F0)
  - Paper Back:   Warm Parchment Gray (#DBD7CE)
  - Ink / Crease: Deep Charcoal Ink (#0E0E10)
  - Gallery Wall: Light Gallery Stone (#EAE7DF -> #D5D1C7)
"""

SHADOW_VERT = """
#version 330
in vec3 in_pos;
uniform mat4 u_light_mvp;

void main() {
    gl_Position = u_light_mvp * vec4(in_pos, 1.0);
}
"""

SHADOW_FRAG = """
#version 330
void main() {}
"""

QUAD_VERT = """
#version 330
in vec2 in_pos;
in vec2 in_uv;
out vec2 v_uv;

void main() {
    gl_Position = vec4(in_pos, 0.0, 1.0);
    v_uv = in_uv;
}
"""

BG_FRAG = """
#version 330
in vec2 v_uv;
out vec4 f_color;

uniform float u_beat;
uniform float u_glow_boost;
uniform float u_impact_flash;
uniform vec3 u_cam_fwd;
uniform vec2 u_res;

float hash21(vec2 p) {
    p = fract(p * vec2(123.34, 456.21));
    p += dot(p, p + 45.32);
    return fract(p.x * p.y);
}

float noise(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    return mix(
        mix(hash21(i), hash21(i + vec2(1.0, 0.0)), f.x),
        mix(hash21(i + vec2(0.0, 1.0)), hash21(i + vec2(1.0, 1.0)), f.x),
        f.y
    );
}

float fbm(vec2 p) {
    float v = 0.0;
    float a = 0.5;
    for (int i = 0; i < 4; i++) {
        v += a * noise(p);
        p *= 2.04;
        a *= 0.5;
    }
    return v;
}

void main() {
    vec2 uv = v_uv;
    float aspect = u_res.x / max(1.0, u_res.y);
    vec2 asp = vec2((uv.x - 0.5) * aspect, uv.y - 0.5);
    float r = length(asp);

    float pitchShift = clamp(-u_cam_fwd.y * 0.28, -0.22, 0.22);
    float yawShift = atan(u_cam_fwd.x, u_cam_fwd.z) * 0.09;
    float gradY = clamp(uv.y + pitchShift, 0.0, 1.0);

    vec3 stoneTop = vec3(0.922, 0.910, 0.882);
    vec3 stoneBot = vec3(0.822, 0.806, 0.770);
    vec3 col = mix(stoneBot, stoneTop, smoothstep(0.0, 1.0, gradY));

    float shaft = smoothstep(0.62, -0.15, abs((uv.x - 0.44 + yawShift) - (uv.y - 0.65) * 0.55));
    col += vec3(0.068, 0.066, 0.060) * shaft * (0.65 + 0.35 * u_beat);
    col += vec3(0.095, 0.092, 0.086) * exp(-r * r * 2.1) * u_glow_boost;
    col += vec3(0.14) * u_impact_flash;

    col *= 0.96 + 0.052 * fbm(uv * vec2(18.0, 12.0));
    col *= 1.0 - 0.11 * r * r;

    f_color = vec4(col, 1.0);
}
"""

ORIGAMI_VERT = """
#version 330
in vec3 in_pos;
in vec3 in_norm;
in vec2 in_uv;
in vec3 in_bary;
in vec3 in_crease;
in vec2 in_meta;

uniform mat4 u_mvp;
uniform mat4 u_light_mvp;

out vec3 v_pos;
out vec3 v_norm;
out vec2 v_uv;
out vec3 v_bary;
out vec3 v_crease;
out vec2 v_meta;
out vec4 v_light_pos;

void main() {
    v_pos = in_pos;
    v_norm = in_norm;
    v_uv = in_uv;
    v_bary = in_bary;
    v_crease = in_crease;
    v_meta = in_meta;
    v_light_pos = u_light_mvp * vec4(in_pos, 1.0);
    gl_Position = u_mvp * vec4(in_pos, 1.0);
}
"""

ORIGAMI_FRAG = """
#version 330
in vec3 v_pos;
in vec3 v_norm;
in vec2 v_uv;
in vec3 v_bary;
in vec3 v_crease;
in vec2 v_meta;
in vec4 v_light_pos;

out vec4 f_color;

uniform vec3 u_cam_pos;
uniform vec3 u_light_dir;
uniform float u_beat;
uniform float u_glow_boost;
uniform float u_split_beam;
uniform sampler2D u_shadow_map;

float hash21(vec2 p) {
    p = fract(p * vec2(127.1, 311.7));
    p += dot(p, p + 34.5);
    return fract(p.x * p.y);
}

float noise(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    return mix(
        mix(hash21(i), hash21(i + vec2(1.0, 0.0)), f.x),
        mix(hash21(i + vec2(0.0, 1.0)), hash21(i + vec2(1.0, 1.0)), f.x),
        f.y
    );
}

float fbm(vec2 p) {
    float v = 0.0;
    float a = 0.5;
    for (int i = 0; i < 3; i++) {
        v += a * noise(p);
        p *= 2.13;
        a *= 0.5;
    }
    return v;
}

float calcShadow(vec4 lightPos, vec3 N, vec3 L) {
    vec3 proj = lightPos.xyz / lightPos.w;
    proj = proj * 0.5 + 0.5;
    if (proj.x < 0.0 || proj.x > 1.0 || proj.y < 0.0 || proj.y > 1.0 || proj.z > 1.0) {
        return 1.0;
    }
    float bias = max(0.0042 * (1.0 - abs(dot(N, L))), 0.0012);
    vec2 texelSize = 1.0 / vec2(textureSize(u_shadow_map, 0));
    float vis = 0.0;
    for (int x = -1; x <= 1; x++) {
        for (int y = -1; y <= 1; y++) {
            float pcfDepth = texture(u_shadow_map, proj.xy + vec2(x, y) * texelSize).r;
            vis += (proj.z - bias <= pcfDepth) ? 1.0 : 0.0;
        }
    }
    return vis / 9.0;
}

void main() {
    vec3 N = normalize(v_norm);
    if (!gl_FrontFacing) N = -N;
    vec3 V = normalize(u_cam_pos - v_pos);
    vec3 L = normalize(u_light_dir);
    vec3 H = normalize(L + V);

    vec2 fuv = (v_meta.x < -0.5) ? v_pos.xz * 2.0 : v_uv * 28.0;
    float f0 = fbm(fuv);
    float fx = fbm(fuv + vec2(0.08, 0.0));
    float fy = fbm(fuv + vec2(0.0, 0.08));
    float bumpStrength = (v_meta.x < -0.5) ? 0.035 : 0.105;
    vec3 Np = normalize(N + vec3(f0 - fx, (f0 - fy) * 0.7, (fx - fy) * 0.5) * bumpStrength);

    vec3 dBary = fwidth(v_bary);
    vec3 edgeDistPx = v_bary / max(dBary, vec3(1e-5));

    float nearestCrease = v_crease.x;
    float dMin = edgeDistPx.x;
    if (edgeDistPx.y < dMin) { dMin = edgeDistPx.y; nearestCrease = v_crease.y; }
    if (edgeDistPx.z < dMin) { dMin = edgeDistPx.z; nearestCrease = v_crease.z; }

    bool isBorder = (nearestCrease > 1.5);
    float foldStrength = isBorder ? 0.0 : clamp(abs(nearestCrease), 0.0, 1.0);
    float foldSign = isBorder ? 0.0 : sign(nearestCrease);
    float creaseLine = 1.0 - smoothstep(0.65, 2.5, dMin);
    float broadCreaseAO = 1.0 - smoothstep(1.0, 11.0, dMin);
    float borderLine = isBorder ? (1.0 - smoothstep(0.7, 2.7, dMin)) : 0.0;

    float shadow = calcShadow(v_light_pos, N, L);
    float ndotl = max(dot(Np, L), 0.0);
    float wrapDiffuse = max((dot(Np, L) + 0.34) / 1.34, 0.0);
    float ndotv = max(dot(Np, V), 0.0);
    float ndoth = max(dot(Np, H), 0.0);

    // Role -1.0: Gallery Floor / Stone Stage
    if (v_meta.x < -0.5) {
        vec3 floorBase = vec3(0.884, 0.872, 0.842);
        vec2 gp = abs(fract(v_pos.xz * 1.1) - 0.5);
        float grid = 1.0 - smoothstep(0.0, 0.013, min(gp.x, gp.y));
        floorBase = mix(floorBase, vec3(0.75, 0.738, 0.71), grid * 0.22);

        float litFloor = (0.42 + 0.58 * shadow) * (0.83 + 0.21 * ndotl);
        float distFade = smoothstep(22.0, 4.8, length(v_pos.xz));
        vec3 bgCol = vec3(0.862, 0.848, 0.816);
        vec3 res = mix(bgCol, floorBase * litFloor * (0.95 + 0.05 * f0), distFade);

        if (u_split_beam > 0.01) {
            float beamCore = exp(-pow(v_pos.x / 0.28, 2.0)) * smoothstep(-0.6, 2.8, v_pos.z);
            res += vec3(0.32) * beamCore * u_split_beam;
        }
        res += vec3(0.09) * u_glow_boost * shadow * exp(-length(v_pos.xz) * 0.35);
        f_color = vec4(res, 1.0);
        return;
    }

    // Continuous Single Paper Sheet: Front Matte Cotton (#F7F5F0) / Back Warm Parchment (#DBD7CE)
    vec3 albedo = gl_FrontFacing
        ? vec3(0.968, 0.960, 0.941)
        : vec3(0.858, 0.843, 0.808);
    albedo *= 0.94 + 0.08 * fbm(v_uv * vec2(14.0, 42.0));

    float sss = pow(clamp(dot(-L, V), 0.0, 1.0), 2.3) * (0.34 + 0.44 * (1.0 - ndotl));
    vec3 skyAmb = vec3(0.40, 0.402, 0.408);
    vec3 keyCol = vec3(0.98, 0.972, 0.955) * (0.34 + 0.66 * shadow);
    vec3 lit = albedo * (skyAmb + keyCol * wrapDiffuse * 0.88) + albedo * 0.45 * sss;
    lit += vec3(0.055) * pow(ndoth, 16.0) * shadow;

    float localGlow = clamp(v_meta.y, 0.0, 1.5);
    lit += vec3(0.42 + 0.35 * u_beat) * localGlow * u_glow_boost;

    if (foldStrength > 0.06) {
        if (foldSign < 0.0) {
            lit *= 1.0 - 0.34 * broadCreaseAO * foldStrength;
            lit = mix(lit, vec3(0.08, 0.08, 0.09), creaseLine * foldStrength * 0.62);
        } else {
            lit += vec3(0.09) * creaseLine * foldStrength;
            lit = mix(lit, vec3(0.14, 0.14, 0.15), creaseLine * foldStrength * 0.38);
        }
    }

    lit = mix(lit, vec3(0.075, 0.075, 0.085), borderLine * 0.84);
    float rim = 1.0 - smoothstep(0.05, 0.17, ndotv);
    lit = mix(lit, vec3(0.19, 0.19, 0.20), rim * 0.28);

    f_color = vec4(lit, 1.0);
}
"""

BLOOM_EXTRACT_FRAG = """
#version 330
uniform sampler2D u_tex;
uniform float u_threshold;
uniform float u_intensity;
in vec2 v_uv;
out vec4 f_color;

void main() {
    vec3 c = texture(u_tex, v_uv).rgb;
    float lum = dot(c, vec3(0.2126, 0.7152, 0.0722));
    float soft = clamp((lum - u_threshold) / max(0.05, 0.40), 0.0, 1.0);
    f_color = vec4(c * soft * u_intensity, 1.0);
}
"""

BLUR_FRAG = """
#version 330
uniform sampler2D u_tex;
uniform vec2 u_dir;
in vec2 v_uv;
out vec4 f_color;

void main() {
    vec2 texel = u_dir / vec2(textureSize(u_tex, 0));
    float w[5] = float[5](0.227027, 0.1945946, 0.1216216, 0.054054, 0.016216);
    vec3 res = texture(u_tex, v_uv).rgb * w[0];
    for (int i = 1; i < 5; i++) {
        vec2 off = texel * float(i) * 1.6;
        res += texture(u_tex, v_uv + off).rgb * w[i];
        res += texture(u_tex, v_uv - off).rgb * w[i];
    }
    f_color = vec4(res, 1.0);
}
"""

COMPOSITE_FRAG = """
#version 330
uniform sampler2D u_scene;
uniform sampler2D u_bloom;
uniform float u_time;
uniform float u_impact_flash;
uniform vec2 u_res;
in vec2 v_uv;
out vec4 f_color;

float hash12(vec2 p) {
    vec3 p3 = fract(vec3(p.xyx) * 0.1031);
    p3 += dot(p3, p3.yzx + 33.33);
    return fract((p3.x + p3.y) * p3.z);
}

vec3 aces(vec3 x) {
    float a = 2.51, b = 0.03, c = 2.43, d = 0.59, e = 0.14;
    return clamp((x * (a * x + b)) / (x * (c * x + d) + e), 0.0, 1.0);
}

void main() {
    vec3 hdr = texture(u_scene, v_uv).rgb + texture(u_bloom, v_uv).rgb;
    vec3 col = aces(hdr + vec3(0.12 * u_impact_flash));
    float g = (hash12(v_uv * u_res + fract(u_time * 17.3) * 100.0) - 0.5) * 0.009;
    f_color = vec4(clamp(col + g, 0.0, 1.0), 1.0);
}
"""

HUD_VERT = """
#version 330
in vec2 in_pos;
in vec2 in_uv;
uniform vec2 u_center_px;
uniform vec2 u_size_px;
uniform vec2 u_res;
out vec2 v_uv;

void main() {
    float px = u_center_px.x + in_pos.x * (u_size_px.x * 0.5);
    float py = u_center_px.y - in_pos.y * (u_size_px.y * 0.5);
    vec2 ndc = vec2((px / u_res.x) * 2.0 - 1.0, 1.0 - (py / u_res.y) * 2.0);
    gl_Position = vec4(ndc, 0.0, 1.0);
    v_uv = in_uv;
}
"""

HUD_FRAG = """
#version 330
uniform sampler2D u_tex;
uniform float u_alpha;
in vec2 v_uv;
out vec4 f_color;

void main() {
    vec4 t = texture(u_tex, vec2(v_uv.x, 1.0 - v_uv.y));
    float a = t.a * u_alpha;
    if (a < 0.01) discard;
    f_color = vec4(t.rgb, a);
}
"""
