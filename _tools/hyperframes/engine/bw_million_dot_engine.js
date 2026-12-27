/**
 * Skill-Validated Native HyperFrames WebGL2 1,000,000-Dot 3D Story Engine
 * - Reads structured scenes.json camera trajectories + hero_cues[] deterministically
 * - Zero Date.now(), zero unseeded Math.random(), strict monochrome (R == G == B)
 * - WebGL2 preserveDrawingBuffer: true + gl.finish() per frame for lossless headless capture
 */

window.initBWMillionDotEngine = function initBWMillionDotEngine(canvas) {
  const gl = canvas.getContext("webgl2", {
    antialias: false,
    alpha: false,
    preserveDrawingBuffer: true,
    powerPreference: "high-performance",
  });
  if (!gl) {
    console.error("WebGL2 unavailable");
    return () => null;
  }

  const W = 1920;
  const H = 1080;
  const POINT_COUNT = 1000000;

  function perspective(fovDeg, aspect, near, far) {
    const f = 1.0 / Math.tan((fovDeg * Math.PI) / 360.0);
    const nf = 1.0 / (near - far);
    return new Float32Array([
      f / aspect, 0, 0, 0,
      0, f, 0, 0,
      0, 0, (far + near) * nf, -1,
      0, 0, 2 * far * near * nf, 0,
    ]);
  }

  function lookAt(eye, target, rollRad) {
    let zx = eye[0] - target[0], zy = eye[1] - target[1], zz = eye[2] - target[2];
    let len = Math.hypot(zx, zy, zz) || 1;
    zx /= len; zy /= len; zz /= len;

    const upX = Math.sin(rollRad), upY = Math.cos(rollRad), upZ = 0;
    let xx = upY * zz - upZ * zy;
    let xy = upZ * zx - upX * zz;
    let xz = upX * zy - upY * zx;
    len = Math.hypot(xx, xy, xz) || 1;
    xx /= len; xy /= len; xz /= len;

    const yx = zy * xz - zz * xy;
    const yy = zz * xx - zx * xz;
    const yz = zx * xy - zy * xx;

    return new Float32Array([
      xx, yx, zx, 0,
      xy, yy, zy, 0,
      xz, yz, zz, 0,
      -(xx * eye[0] + xy * eye[1] + xz * eye[2]),
      -(yx * eye[0] + yy * eye[1] + yz * eye[2]),
      -(zx * eye[0] + zy * eye[1] + zz * eye[2]),
      1,
    ]);
  }

  function mulMat4(a, b) {
    const out = new Float32Array(16);
    for (let c = 0; c < 4; c++) {
      for (let r = 0; r < 4; r++) {
        out[c * 4 + r] =
          a[0 * 4 + r] * b[c * 4 + 0] +
          a[1 * 4 + r] * b[c * 4 + 1] +
          a[2 * 4 + r] * b[c * 4 + 2] +
          a[3 * 4 + r] * b[c * 4 + 3];
      }
    }
    return out;
  }

  const POINTS_VERT = `#version 300 es
    precision highp float;

    uniform mat4 u_mvp;
    uniform vec3 u_camPos;
    uniform int u_shapeA;
    uniform int u_shapeB;
    uniform float u_morph;
    uniform float u_time;
    uniform float u_phaseWorld;
    uniform float u_phaseFast;
    uniform float u_subBass;
    uniform float u_vocalMid;
    uniform float u_highShimmer;
    uniform float u_flux;
    uniform float u_heroPulse;

    out float v_alpha;

    const float PI = 3.14159265359;
    const float TAU = 6.28318530718;

    uint pcg(uint v) {
      uint state = v * 747796405u + 2891336453u;
      uint word = ((state >> ((state >> 28u) + 4u)) ^ state) * 277803737u;
      return (word >> 22u) ^ word;
    }

    vec4 rand4(uint id) {
      uint h1 = pcg(id * 4u + 1u);
      uint h2 = pcg(id * 4u + 2u);
      uint h3 = pcg(id * 4u + 3u);
      uint h4 = pcg(id * 4u + 4u);
      return vec4(h1, h2, h3, h4) / 4294967295.0;
    }

    vec3 evalShape(int sid, vec4 r, float phW, float phF, float bass, float vocal) {
      float u = r.x, v = r.y, w = r.z, s = r.w;

      if (sid == 0) {
        if (s < 0.50) {
          float side = (u < 0.5) ? -1.0 : 1.0;
          float idx = floor(v * 7.0) - 3.0;
          float ang = w * TAU;
          float rad = 0.34 + 0.045 * sin(ang * 10.0);
          float y = (fract(u * 2.0) * 6.4) - 2.6;
          return vec3(side * 2.85 + cos(ang) * rad, y, idx * 2.8 + sin(ang) * rad);
        } else if (s < 0.86) {
          float idx = floor(u * 7.0) - 3.0;
          float t = v * 2.0 - 1.0;
          float x = t * 2.85;
          float y = 2.6 + (1.0 - abs(t)) * 1.9 + 0.35 * sin((1.0 - abs(t)) * PI);
          float z = idx * 2.8 + (w - 0.5) * 0.20;
          return vec3(x, y, z);
        } else {
          return vec3((u - 0.5) * 6.2, -2.6, (v - 0.5) * 20.0);
        }
      }

      if (sid == 1) {
        if (s < 0.34) {
          float x = (u - 0.5) * 5.4;
          float z = (v - 0.5) * 3.2;
          float y = -1.75 - w * 0.65;
          return vec3(x, y, z);
        } else if (s < 0.66) {
          float ang = u * TAU;
          float rad = 0.34 * (0.9 + 0.12 * sin(ang * 5.0));
          float y = v * 2.15 - 1.75;
          return vec3(cos(ang) * rad, y, sin(ang) * rad);
        } else {
          float h = v;
          float ang = u * TAU;
          float rad = sin(h * PI) * pow(1.0 - h, 0.6) * (0.28 + 0.1 * vocal) * (0.55 + 0.45 * w);
          float sway = sin(phW * 2.6 + h * 4.0) * 0.12 * h;
          return vec3(cos(ang) * rad + sway, 0.45 + h * 1.35, sin(ang) * rad);
        }
      }

      if (sid == 2) {
        if (s < 0.25) {
          float edge = floor(w * 3.0);
          float t = u;
          if (edge == 0.0) return vec3(-1.35, t * 4.2 - 2.0, (v - 0.5) * 0.22);
          if (edge == 1.0) return vec3(1.35, t * 4.2 - 2.0, (v - 0.5) * 0.22);
          return vec3((t - 0.5) * 2.7, 2.2, (v - 0.5) * 0.22);
        } else if (s < 0.72) {
          float lx = u * 2.65;
          float ly = v * 4.15 - 2.0;
          float panel = (abs(lx - 1.32) < 0.85 && abs(ly - 0.1) < 1.45) ? 0.08 : 0.0;
          float ang = 0.56;
          float wx = -1.35 + lx * cos(ang);
          float wz = lx * sin(ang) + panel + (w - 0.5) * 0.08;
          return vec3(wx, ly, wz);
        } else {
          float depth = w * 4.2;
          float lx = mix(1.05, 2.6, w) + (u - 0.5) * (0.35 + w * 1.4);
          float ly = v * 4.1 - 2.0;
          return vec3(lx, ly, -0.4 + depth);
        }
      }

      if (sid == 3) {
        float tilt = sin(phW * 1.2) * 0.22 + (bass - 0.4) * 0.12;
        if (s < 0.24) {
          float ang = u * TAU;
          float y = (v - 0.5) * 3.6;
          float rad = 0.12 + 0.42 * pow(abs(y) / 1.8, 1.5);
          return vec3(cos(ang) * rad, y, sin(ang) * rad);
        } else if (s < 0.42) {
          float x = (u - 0.5) * 4.6;
          return vec3(x, 1.35 + x * sin(tilt) + (v - 0.5) * 0.11, (w - 0.5) * 0.11);
        } else {
          float side = (u < 0.5) ? -1.0 : 1.0;
          float cx = side * 2.15;
          float cy = 1.35 + cx * sin(tilt) - 1.45;
          if (w < 0.35) {
            float chainAng = floor(v * 3.0) * (TAU / 3.0);
            float t = fract(u * 2.0);
            return vec3(cx + cos(chainAng) * 0.72 * t, cy + (1.0 - t) * 1.45, sin(chainAng) * 0.72 * t);
          } else {
            float ang = fract(u * 2.0) * TAU;
            float rad = sqrt(v) * 0.80;
            return vec3(cx + cos(ang) * rad, cy - 0.20 * (1.0 - rad / 0.80), sin(ang) * rad);
          }
        }
      }

      if (sid == 4) {
        if (s < 0.48) {
          float side = (u < 0.5) ? -1.0 : 1.0;
          float px = fract(u * 2.0) * 2.5;
          float pz = (v - 0.5) * 3.0;
          float arch = sin(px / 2.5 * PI) * 0.50 - 1.1;
          return vec3(side * px, arch + (w - 0.5) * 0.06, pz);
        } else if (s < 0.82) {
          float ring = floor(w * 2.0);
          float ang = u * TAU + phF * (0.35 + 0.2 * ring);
          float rad = 1.15 + ring * 0.65;
          float tick = (fract(u * 12.0) < 0.12) ? (0.18 * v) : 0.0;
          return vec3(cos(ang) * (rad + tick), 0.95 + sin(ang) * 0.35, sin(ang) * (rad + tick));
        } else {
          float len = (u - 0.5) * 3.1;
          float width = (1.0 - abs(len) / 1.55) * 0.24 * (v - 0.5);
          float a = phW * 0.6;
          vec3 p = vec3(len, 0.95 + (w - 0.5) * 0.08, width);
          return vec3(p.x * cos(a) - p.z * sin(a), p.y, p.x * sin(a) + p.z * cos(a));
        }
      }

      if (sid == 5) {
        if (s < 0.54) {
          float x = (u - 0.5) * 6.2;
          float z = (v - 0.5) * 6.2;
          float r2 = x * x + z * z;
          float peak = (2.6 + 0.75 * bass) * exp(-r2 * (0.48 + 0.22 * vocal));
          float priorWave = 0.55 * exp(-((x - 1.6) * (x - 1.6) + z * z) * 0.5) +
                            0.55 * exp(-((x + 1.6) * (x + 1.6) + z * z) * 0.5);
          return vec3(x, -1.25 + peak + priorWave * 0.4, z);
        } else {
          float a1 = u * TAU + phF * 0.6;
          float a2 = v * TAU;
          float R = 2.75 + 0.3 * bass;
          float tr = 0.34 + 0.1 * vocal;
          vec3 p = vec3((R + tr * cos(a2)) * cos(a1), tr * sin(a2), (R + tr * cos(a2)) * sin(a1));
          float tilt = 0.48;
          return vec3(p.x, p.y * cos(tilt) - p.z * sin(tilt) + 0.45, p.y * sin(tilt) + p.z * cos(tilt));
        }
      }

      if (sid == 6) {
        if (s < 0.72) {
          float z = (u - 0.5) * 28.0;
          float zScroll = mod(z + phF * 4.8 + 14.0, 28.0) - 14.0;
          float ang = v * TAU + zScroll * 0.14;
          float rib = 2.8 + 0.45 * sin(zScroll * 2.0) + 0.3 * bass;
          return vec3(cos(ang) * rib, sin(ang) * rib, zScroll);
        } else {
          float lane = floor(u * 48.0);
          float ang = (lane / 48.0) * TAU;
          float rad = 1.1 + fract(lane * 0.618) * 3.8;
          float z = mod(v * 26.0 + phF * 9.0, 26.0) - 13.0;
          return vec3(cos(ang) * rad, sin(ang) * rad, z);
        }
      }

      if (sid == 7) {
        if (s < 0.48) {
          float x = (u - 0.5) * 6.4;
          float z = (v - 0.5) * 3.6;
          return vec3(x, -0.5, z);
        } else if (s < 0.72) {
          float edge = floor(w * 4.0);
          float t = u * 2.0 - 1.0;
          float y = -0.5 + v * 0.48;
          if (edge == 0.0) return vec3(t * 3.25, y, 1.84);
          if (edge == 1.0) return vec3(t * 3.25, y, -1.84);
          if (edge == 2.0) return vec3(3.25, y, t * 1.84);
          return vec3(-3.25, y, t * 1.84);
        } else if (s < 0.80) {
          float pid = floor(w * 6.0);
          float px = (mod(pid, 3.0) - 1.0) * 3.12;
          float pz = (pid < 3.0) ? -1.72 : 1.72;
          float ang = u * TAU;
          return vec3(px + cos(ang) * 0.24, -0.42 + v * 0.14, pz + sin(ang) * 0.24);
        } else {
          float bid = floor(w * 3.0);
          float theta = u * TAU;
          float phi = acos(2.0 * v - 1.0);
          vec3 sp = vec3(sin(phi) * cos(theta), cos(phi), sin(phi) * sin(theta)) * 0.21;
          vec3 c = (bid == 0.0)
            ? vec3(-1.8 + sin(phW * 1.2) * 1.2, -0.29, 0.25)
            : (bid == 1.0) ? vec3(1.15, -0.29, -0.55) : vec3(1.95, -0.29, 0.45);
          return c + sp;
        }
      }

      if (sid == 8) {
        if (s < 0.45) {
          float face = floor(w * 5.0);
          float a = (u - 0.5) * 4.0;
          float b = (v - 0.5) * 2.6;
          if (face == 0.0) return vec3(a, -1.1, b);
          if (face == 1.0) return vec3(a, -1.1 + v * 1.0, 1.3);
          if (face == 2.0) return vec3(a, -1.1 + v * 1.0, -1.3);
          if (face == 3.0) return vec3(-2.0, -1.1 + v * 1.0, b);
          return vec3(2.0, -1.1 + v * 1.0, b);
        } else if (s < 0.78) {
          float sheet = floor(w * 6.0);
          float px = (u - 0.5) * 3.2;
          float pz = (v - 0.5) * 2.0;
          float curl = 0.16 * sin(px * 1.4 + sheet * 0.4) * (sheet / 5.0);
          return vec3(px, -0.82 + sheet * 0.11 + curl, pz);
        } else {
          float theta = u * TAU;
          float phi = acos(2.0 * v - 1.0);
          float rad = 0.12 + 0.52 * pow(abs(sin(theta * 3.0) * sin(phi * 3.0)), 2.5) * (0.7 + 0.4 * bass);
          return vec3(sin(phi) * cos(theta), cos(phi), sin(phi) * sin(theta)) * rad + vec3(0.0, 0.75, 0.0);
        }
      }

      if (sid == 9) {
        float t = u * TAU + phF * 0.5;
        float strip = (v - 0.5) * (1.25 + 0.35 * bass);
        float R = 2.50;
        float halfT = t * 0.5;
        vec3 p = vec3((R + strip * cos(halfT)) * cos(t), strip * sin(halfT) * 1.35, (R + strip * cos(halfT)) * sin(t));
        // Tilt 26 deg around X so the 180-deg topological twist reads clearly from every orbit angle
        float tilt = 0.45;
        return vec3(p.x, p.y * cos(tilt) - p.z * sin(tilt), p.y * sin(tilt) + p.z * cos(tilt));
      }

      if (sid == 10) {
        float R = 1.88 + 0.14 * bass;
        if (s < 0.42) {
          float nid = floor(w * 36.0);
          float y = 1.0 - (nid / 35.0) * 2.0;
          float radAtY = sqrt(max(0.0, 1.0 - y * y));
          float theta = nid * 2.399963 + phW * 0.25;
          vec3 nodeCenter = vec3(cos(theta) * radAtY, y, sin(theta) * radAtY) * R;
          float a = u * TAU;
          float p = acos(2.0 * v - 1.0);
          return nodeCenter + vec3(sin(p) * cos(a), cos(p), sin(p) * sin(a)) * 0.16;
        } else {
          float eid = floor(w * 72.0);
          float n1 = mod(eid, 36.0);
          float n2 = mod(eid + 5.0 + floor(eid / 36.0) * 6.0, 36.0);
          float y1 = 1.0 - (n1 / 35.0) * 2.0, r1 = sqrt(max(0.0, 1.0 - y1 * y1)), t1 = n1 * 2.399963 + phW * 0.25;
          float y2 = 1.0 - (n2 / 35.0) * 2.0, r2 = sqrt(max(0.0, 1.0 - y2 * y2)), t2 = n2 * 2.399963 + phW * 0.25;
          vec3 p1 = vec3(cos(t1) * r1, y1, sin(t1) * r1) * R;
          vec3 p2 = vec3(cos(t2) * r2, y2, sin(t2) * r2) * R;
          vec3 mid = normalize(mix(p1, p2, u)) * (R * (1.0 + 0.08 * sin(u * PI)));
          return mid + (vec3(v, s, u) - 0.5) * 0.03;
        }
      }

      if (s < 0.72) {
        float pid = floor(w * 18.0);
        float frac = pid / 17.0;
        vec3 base = vec3(
          mix(-4.2, 4.4, frac) + sin(pid * 1.7 + phW * 0.4) * 0.75,
          mix(-1.5, 2.5, frac) + cos(pid * 1.3 + phW * 0.35) * 0.45,
          sin(pid * 2.3) * 2.2
        );
        float px = (u - 0.5) * 1.15;
        float pz = (v - 0.5) * 1.55;
        float flutter = 0.22 * sin(px * 3.2 + phW * 1.6 + pid);
        float a = pid * 0.8 + phW * 0.25;
        vec3 loc = vec3(px * cos(a) - pz * sin(a), flutter, px * sin(a) + pz * cos(a));
        return base + loc;
      } else {
        float cid = floor(w * 24.0);
        vec3 starCenter = vec3(
          sin(cid * 12.989) * 5.8,
          cos(cid * 78.233) * 3.2 + 0.6,
          sin(cid * 45.164) * 4.5
        );
        float rad = pow(u, 2.2) * 0.45;
        float a = v * TAU;
        return starCenter + vec3(cos(a) * rad, sin(a) * rad, (s - 0.85) * 0.4);
      }
    }

    void main() {
      uint id = uint(gl_VertexID);
      vec4 r = rand4(id);

      vec3 worldPos;
      bool isAmbient = (id >= 840000u);

      if (isAmbient) {
        vec3 box = (r.xyz - 0.5) * vec3(28.0, 18.0, 28.0);
        box.y += sin(u_phaseWorld * 0.18 + r.w * TAU) * 0.5;
        worldPos = box;
      } else {
        vec3 pA = evalShape(u_shapeA, r, u_phaseWorld, u_phaseFast, u_subBass, u_vocalMid);
        vec3 pB = evalShape(u_shapeB, r, u_phaseWorld, u_phaseFast, u_subBass, u_vocalMid);
        float m = smoothstep(0.0, 1.0, u_morph);
        float arc = sin(m * PI);
        vec3 swirl = vec3(
          sin(r.x * TAU + u_phaseFast),
          cos(r.y * TAU + u_phaseFast),
          sin(r.z * TAU - u_phaseFast)
        ) * arc * 1.25;
        worldPos = mix(pA, pB, m) + swirl;
        // Subtle deterministic radial pulse on hero_cues[]
        worldPos *= (1.0 + u_heroPulse * 0.065);
      }

      gl_Position = u_mvp * vec4(worldPos, 1.0);

      float dist = max(1.0, length(worldPos - u_camPos));
      float baseSize = isAmbient ? 1.5 : (1.9 + u_heroPulse * 0.25);
      gl_PointSize = clamp((baseSize * 4.8) / dist, 1.0, 5.2);

      float depthFade = clamp(1.22 - dist * 0.045, 0.10, 1.0);
      v_alpha = (isAmbient ? 0.065 : 0.115) * depthFade * (0.85 + 0.28 * u_highShimmer + 0.18 * u_flux + 0.16 * u_heroPulse);
    }
  `;

  const POINTS_FRAG = `#version 300 es
    precision highp float;
    in float v_alpha;
    out vec4 fragColor;
    void main() {
      vec2 c = gl_PointCoord - 0.5;
      float d = dot(c, c);
      if (d > 0.25) discard;
      float soft = smoothstep(0.25, 0.04, d);
      fragColor = vec4(vec3(1.0), soft * v_alpha);
    }
  `;

  const QUAD_VERT = `#version 300 es
    in vec2 a_pos;
    out vec2 v_uv;
    void main() {
      v_uv = a_pos * 0.5 + 0.5;
      gl_Position = vec4(a_pos, 0.0, 1.0);
    }
  `;

  const POST_FRAG = `#version 300 es
    precision highp float;
    in vec2 v_uv;
    out vec4 fragColor;
    uniform sampler2D u_scene;
    uniform float u_time;
    uniform float u_duration;
    uniform float u_highShimmer;
    uniform float u_flux;
    uniform float u_heroPulse;

    void main() {
      vec2 centered = v_uv - 0.5;
      float r2 = dot(centered, centered);

      float baseLum = texture(u_scene, v_uv).r;

      float streak = 0.0;
      for (int i = -4; i <= 4; i++) {
        float w = exp(-float(i * i) / 7.0);
        float s = texture(u_scene, clamp(v_uv + vec2(float(i) * 0.012, 0.0), 0.001, 0.999)).r;
        streak += max(s - 0.62, 0.0) * w;
      }

      float lum = baseLum + streak * (0.10 + 0.16 * u_highShimmer + 0.14 * u_flux + 0.12 * u_heroPulse);
      lum = clamp((lum * (2.51 * lum + 0.03)) / (lum * (2.43 * lum + 0.59) + 0.14), 0.0, 1.0);
      lum *= smoothstep(1.05, 0.18, r2 * 1.22);

      float grain = fract(sin(dot(v_uv * vec2(1920.0, 1080.0), vec2(12.9898, 78.233)) + floor(u_time * 60.0) * 43.17) * 43758.5453);
      lum = clamp(lum + (grain - 0.5) * 0.018, 0.0, 1.0);

      float fadeStart = max(0.0, u_duration - 3.31);
      float fadeEnd = max(fadeStart + 0.5, u_duration - 0.21);
      float outroFade = 1.0 - smoothstep(fadeStart, fadeEnd, u_time);
      lum *= outroFade;

      fragColor = vec4(lum, lum, lum, 1.0);
    }
  `;

  function compile(type, src) {
    const sh = gl.createShader(type);
    gl.shaderSource(sh, src);
    gl.compileShader(sh);
    if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) console.error("GLSL error:", gl.getShaderInfoLog(sh));
    return sh;
  }

  function link(vSrc, fSrc) {
    const p = gl.createProgram();
    gl.attachShader(p, compile(gl.VERTEX_SHADER, vSrc));
    gl.attachShader(p, compile(gl.FRAGMENT_SHADER, fSrc));
    gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) console.error("Link error:", gl.getProgramInfoLog(p));
    return p;
  }

  const ptsProg = link(POINTS_VERT, POINTS_FRAG);
  const postProg = link(QUAD_VERT, POST_FRAG);
  const emptyVao = gl.createVertexArray();

  const quadVao = gl.createVertexArray();
  gl.bindVertexArray(quadVao);
  const quadBuf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, quadBuf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(postProg, "a_pos");
  gl.enableVertexAttribArray(loc);
  gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  gl.bindVertexArray(null);

  const tex = gl.createTexture();
  gl.bindTexture(gl.TEXTURE_2D, tex);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, W, H, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);

  const fbo = gl.createFramebuffer();
  gl.bindFramebuffer(gl.FRAMEBUFFER, fbo);
  gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0);
  gl.bindFramebuffer(gl.FRAMEBUFFER, null);

  function lerp(a, b, t) { return a + (b - a) * t; }
  function smooth(t) { t = Math.max(0, Math.min(1, t)); return t * t * (3 - 2 * t); }

  return function renderFrame(state) {
    const {
      t, duration, scenes, heroCues,
      subBass, vocalMid, highShimmer, flux, phaseWorld, phaseFast,
    } = state;

    let sIdx = scenes.findIndex((s) => t >= s.start && t < s.end);
    if (sIdx < 0) sIdx = scenes.length - 1;
    const sc = scenes[sIdx];
    const cam = sc.camera || sc;
    const dur = Math.max(0.1, sc.end - sc.start);
    const localT = smooth((t - sc.start) / dur);

    // Deterministic hero shockwave pulse from scenes.json hero_cues[]
    let heroPulse = 0.0;
    if (heroCues && heroCues.length) {
      for (let i = 0; i < heroCues.length; i++) {
        const dt = t - heroCues[i].t;
        if (dt >= 0.0 && dt <= 1.25) {
          const val = heroCues[i].intensity * Math.exp(-dt * 3.8);
          if (val > heroPulse) heroPulse = val;
        }
      }
    }

    const MORPH_DUR = 1.0;
    let shapeA = sc.shape;
    let shapeB = sc.shape;
    let morph = 0.0;
    if (sIdx < scenes.length - 1 && sc.end - t < MORPH_DUR) {
      shapeB = scenes[sIdx + 1].shape;
      morph = 1.0 - (sc.end - t) / MORPH_DUR;
    }

    let ex = lerp(cam.camStart[0], cam.camEnd[0], localT);
    let ey = lerp(cam.camStart[1], cam.camEnd[1], localT);
    let ez = lerp(cam.camStart[2], cam.camEnd[2], localT);

    if (cam.orbitTurns) {
      const baseR = Math.hypot(ex, ez) || 7.8;
      const theta = localT * cam.orbitTurns * Math.PI * 2.0;
      ex = Math.sin(theta) * baseR;
      ez = Math.cos(theta) * baseR;
    }

    ex += 0.12 * Math.sin(0.61 * t);
    ey += 0.09 * Math.cos(0.49 * t);
    ez -= 0.28 * subBass + 0.16 * flux + 0.18 * heroPulse;

    const tx = lerp(cam.targetStart[0], cam.targetEnd[0], localT);
    const ty = lerp(cam.targetStart[1], cam.targetEnd[1], localT);
    const tz = lerp(cam.targetStart[2], cam.targetEnd[2], localT);
    const roll = lerp(cam.rollStart || 0, cam.rollEnd || 0, localT) + 0.01 * Math.sin(0.53 * t);

    const proj = perspective(cam.fov || 50, W / H, 0.2, 80.0);
    const view = lookAt([ex, ey, ez], [tx, ty, tz], roll);
    const mvp = mulMat4(proj, view);

    gl.bindFramebuffer(gl.FRAMEBUFFER, fbo);
    gl.viewport(0, 0, W, H);
    gl.clearColor(0.0, 0.0, 0.0, 1.0);
    gl.clear(gl.COLOR_BUFFER_BIT);

    gl.enable(gl.BLEND);
    gl.blendFunc(gl.SRC_ALPHA, gl.ONE);
    gl.useProgram(ptsProg);
    gl.bindVertexArray(emptyVao);

    gl.uniformMatrix4fv(gl.getUniformLocation(ptsProg, "u_mvp"), false, mvp);
    gl.uniform3f(gl.getUniformLocation(ptsProg, "u_camPos"), ex, ey, ez);
    gl.uniform1i(gl.getUniformLocation(ptsProg, "u_shapeA"), shapeA);
    gl.uniform1i(gl.getUniformLocation(ptsProg, "u_shapeB"), shapeB);
    gl.uniform1f(gl.getUniformLocation(ptsProg, "u_morph"), morph);
    gl.uniform1f(gl.getUniformLocation(ptsProg, "u_time"), t);
    gl.uniform1f(gl.getUniformLocation(ptsProg, "u_phaseWorld"), phaseWorld);
    gl.uniform1f(gl.getUniformLocation(ptsProg, "u_phaseFast"), phaseFast);
    gl.uniform1f(gl.getUniformLocation(ptsProg, "u_subBass"), subBass);
    gl.uniform1f(gl.getUniformLocation(ptsProg, "u_vocalMid"), vocalMid);
    gl.uniform1f(gl.getUniformLocation(ptsProg, "u_highShimmer"), highShimmer);
    gl.uniform1f(gl.getUniformLocation(ptsProg, "u_flux"), flux);
    gl.uniform1f(gl.getUniformLocation(ptsProg, "u_heroPulse"), heroPulse);

    gl.drawArrays(gl.POINTS, 0, POINT_COUNT);
    gl.disable(gl.BLEND);

    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.viewport(0, 0, W, H);
    gl.useProgram(postProg);
    gl.bindVertexArray(quadVao);
    gl.activeTexture(gl.TEXTURE0);
    gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.uniform1i(gl.getUniformLocation(postProg, "u_scene"), 0);
    gl.uniform1f(gl.getUniformLocation(postProg, "u_time"), t);
    gl.uniform1f(gl.getUniformLocation(postProg, "u_duration"), duration || 174.81);
    gl.uniform1f(gl.getUniformLocation(postProg, "u_highShimmer"), highShimmer);
    gl.uniform1f(gl.getUniformLocation(postProg, "u_flux"), flux);
    gl.uniform1f(gl.getUniformLocation(postProg, "u_heroPulse"), heroPulse);

    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    gl.finish();

    return sc;
  };
};
