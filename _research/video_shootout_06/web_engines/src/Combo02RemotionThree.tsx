import React, { useEffect, useMemo, useRef } from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import * as THREE from "three";
import katex from "katex";
import "katex/dist/katex.min.css";
import payload from "../../shared/math_audio_30s.json";

export const Combo02RemotionThree: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  const rms = payload.frames_60fps.rms[Math.min(frame, 1799)] || 0;
  const bass = payload.frames_60fps.bass[Math.min(frame, 1799)] || 0;
  const isScene2 = t >= 24.5;
  const s1 = payload.story_content.scene_01;
  const s2 = payload.story_content.scene_02;

  // Deterministic Three.js Scene rendered on each frame
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const renderer = new THREE.WebGLRenderer({
      canvas,
      antialias: true,
      alpha: false,
    });
    renderer.setSize(width, height, false);
    renderer.setClearColor(0x060912, 1);

    const scene = new THREE.Scene();
    scene.fog = new THREE.FogExp2(0x060912, 0.08);

    const camera = new THREE.PerspectiveCamera(50, width / height, 0.1, 100);
    camera.position.set(
      Math.sin(t * 0.35) * 1.2,
      0.4 + Math.cos(t * 0.25) * 0.3,
      7.5 - bass * 0.45
    );
    camera.lookAt(0, 0, 0);

    // Lights
    const ambLight = new THREE.AmbientLight(0xffffff, 0.7);
    scene.add(ambLight);

    const ptLight1 = new THREE.PointLight(0xf59e0b, 3.5 + bass * 3.0, 20);
    ptLight1.position.set(-4, 3, 4);
    scene.add(ptLight1);

    const ptLight2 = new THREE.PointLight(0x06b6d4, 3.5 + rms * 3.0, 20);
    ptLight2.position.set(4, -2, 5);
    scene.add(ptLight2);

    // 3D Clinical Particle Lattice
    const partGeo = new THREE.BufferGeometry();
    const count = 220;
    const positions = new Float32Array(count * 3);
    for (let i = 0; i < count; i++) {
      const seed = i * 13.37;
      positions[i * 3] = ((Math.sin(seed) * 1000) % 14) - 7;
      positions[i * 3 + 1] = ((((Math.cos(seed) * 1000) % 9) + 9 + t * 0.6) % 9) - 4.5;
      positions[i * 3 + 2] = ((Math.sin(seed * 2.1) * 1000) % 8) - 5;
    }
    partGeo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
    const partMat = new THREE.PointsMaterial({
      color: isScene2 ? 0xef4444 : 0x06b6d4,
      size: 0.09 + bass * 0.06,
      transparent: true,
      opacity: 0.65,
    });
    scene.add(new THREE.Points(partGeo, partMat));

    // Center 3D Torus Knot / Molecular Mesh in Scene 1, or 3D Causal Spheres in Scene 2
    if (!isScene2) {
      const knotGeo = new THREE.TorusKnotGeometry(1.05, 0.24, 96, 16);
      const knotMat = new THREE.MeshStandardMaterial({
        color: 0x06b6d4,
        emissive: 0x093542,
        wireframe: true,
        roughness: 0.2,
        metalness: 0.8,
      });
      const knot = new THREE.Mesh(knotGeo, knotMat);
      knot.rotation.y = t * 0.85;
      knot.rotation.x = t * 0.45;
      scene.add(knot);
    } else {
      // 3D Causal Triad Spheres + Cylinder Beams in Right Half
      const sphereGeo = new THREE.IcosahedronGeometry(0.45, 2);
      const matZ = new THREE.MeshStandardMaterial({ color: 0xf59e0b, wireframe: true });
      const matX = new THREE.MeshStandardMaterial({ color: 0x06b6d4, wireframe: true });
      const matY = new THREE.MeshStandardMaterial({ color: 0x10b981, wireframe: true });

      const meshZ = new THREE.Mesh(sphereGeo, matZ);
      meshZ.position.set(2.2, 1.35, 0);
      meshZ.rotation.y = t * 1.2;

      const meshX = new THREE.Mesh(sphereGeo, matX);
      meshX.position.set(0.8, -0.75, 0.3);
      meshX.rotation.y = t * 1.2;

      const meshY = new THREE.Mesh(sphereGeo, matY);
      meshY.position.set(3.6, -0.75, -0.3);
      meshY.rotation.y = t * 1.2;

      scene.add(meshZ, meshX, meshY);
    }

    renderer.render(scene, camera);
    renderer.dispose();
  }, [frame, t, width, height, rms, bass, isScene2]);

  const activeSeg = payload.segments.find(
    (seg) => t >= seg.start - 0.3 && t <= seg.end + 0.4
  );

  const formulaHtml = useMemo(
    () =>
      katex.renderToString(
        String.raw`P(\text{Mortality} \mid X=1) > P(\text{Mortality} \mid X=0) \quad [\text{Confounder } Z]`,
        { throwOnError: false, displayMode: true }
      ),
    []
  );

  return (
    <AbsoluteFill style={{ fontFamily: "'Segoe UI', sans-serif", color: "#f8fafc" }}>
      <canvas
        ref={canvasRef}
        width={width}
        height={height}
        style={{ position: "absolute", top: 0, left: 0, width: "100%", height: "100%" }}
      />

      {/* Foreground 2D Glass HUD Overlay */}
      <AbsoluteFill style={{ padding: "28px 72px", boxSizing: "border-box" }}>
        {/* Header */}
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            height: 82,
            borderBottom: "1px solid rgba(148, 163, 184, 0.25)",
            paddingBottom: 12,
          }}
        >
          <div>
            <div style={{ fontSize: 32, fontWeight: 800, color: isScene2 ? "#8b5cf6" : "#06b6d4" }}>
              {isScene2 ? s2.header_title : s1.header_title}
            </div>
            <div style={{ fontSize: 19, color: "#cbd5e1", marginTop: 4 }}>
              {isScene2 ? s2.header_subtitle : s1.header_subtitle}
            </div>
          </div>

          <div
            style={{
              padding: "10px 22px",
              borderRadius: 12,
              background: "rgba(15, 23, 42, 0.85)",
              border: "2px solid #8b5cf6",
              color: "#c4b5fd",
              fontWeight: 700,
              fontSize: 16,
            }}
          >
            THREE.JS WEBGL + GLSL SHADER + HUD
          </div>
        </div>

        {/* Scene 01 Flanking Cards around the 3D WebGL Torus Knot */}
        {!isScene2 ? (
          <div
            style={{
              display: "grid",
              gridTemplateColumns: "1fr 320px 1fr",
              gap: 24,
              height: 645,
              marginTop: 22,
            }}
          >
            <div
              style={{
                background: "rgba(15, 23, 42, 0.78)",
                backdropFilter: "blur(14px)",
                borderRadius: 18,
                border: "2px solid rgba(245, 158, 11, 0.65)",
                padding: "24px",
                display: "flex",
                flexDirection: "column",
                justifyContent: "space-between",
              }}
            >
              <div>
                <div style={{ fontSize: 22, fontWeight: 800, color: "#f59e0b", marginBottom: 16 }}>
                  {s1.left_card.title}
                </div>
                <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
                  {s1.left_card.bullets.map((b, i) => (
                    <div key={i} style={{ fontSize: 18, color: b.color }}>
                      • {b.text}
                    </div>
                  ))}
                </div>
              </div>
              <div
                style={{
                  background: "rgba(30, 41, 59, 0.85)",
                  padding: "14px",
                  borderRadius: 12,
                  fontSize: 16.5,
                  color: "#e2d9c8",
                  fontStyle: "italic",
                }}
              >
                {s1.left_card.quote}
              </div>
            </div>

            {/* Center 3D WebGL Window Frame */}
            <div
              style={{
                borderRadius: 18,
                border: "1.5px solid rgba(6, 182, 212, 0.45)",
                display: "flex",
                flexDirection: "column",
                justifyContent: "space-between",
                padding: "16px",
                textAlign: "center",
                background: "rgba(9, 13, 22, 0.25)",
              }}
            >
              <span style={{ fontSize: 14, fontWeight: 700, color: "#06b6d4" }}>
                THREE.JS WEBGL MANIFOLD
              </span>
              <span style={{ fontSize: 14, color: "#94a3b8" }}>
                RMS Reactivity: {(rms * 100).toFixed(0)}%
              </span>
            </div>

            <div
              style={{
                background: "rgba(15, 23, 42, 0.78)",
                backdropFilter: "blur(14px)",
                borderRadius: 18,
                border: "2px solid rgba(6, 182, 212, 0.65)",
                padding: "24px",
                display: "flex",
                flexDirection: "column",
                justifyContent: "space-between",
              }}
            >
              <div>
                <div style={{ fontSize: 22, fontWeight: 800, color: "#06b6d4", marginBottom: 16 }}>
                  {s1.right_card.title}
                </div>
                <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
                  {s1.right_card.bullets.map((b, i) => (
                    <div key={i} style={{ fontSize: 18, color: b.color }}>
                      {b.text}
                    </div>
                  ))}
                </div>
              </div>
              <div
                style={{
                  background: "rgba(30, 41, 59, 0.85)",
                  padding: "14px",
                  borderRadius: 12,
                  fontSize: 16.5,
                  color: "#f59e0b",
                  fontWeight: 600,
                }}
              >
                {s1.right_card.core_question}
              </div>
            </div>
          </div>
        ) : (
          /* Scene 02: Left Card + Right 3D WebGL Causal Triad */
          <div
            style={{
              display: "grid",
              gridTemplateColumns: "1fr 1fr",
              gap: 32,
              height: 645,
              marginTop: 22,
            }}
          >
            <div
              style={{
                background: "rgba(15, 23, 42, 0.84)",
                backdropFilter: "blur(14px)",
                borderRadius: 18,
                border: "2px solid #ef4444",
                padding: "26px",
                display: "flex",
                flexDirection: "column",
                justifyContent: "space-between",
              }}
            >
              <div>
                <div style={{ fontSize: 23, fontWeight: 800, color: "#ef4444", marginBottom: 18 }}>
                  {s2.left_card.title}
                </div>
                <div style={{ display: "flex", flexDirection: "column", gap: 16 }}>
                  {s2.left_card.bullets.map((b, i) => (
                    <div key={i} style={{ fontSize: 19, color: b.color }}>
                      • {b.text}
                    </div>
                  ))}
                </div>
              </div>
              <div
                style={{
                  background: "rgba(45, 16, 26, 0.85)",
                  padding: "16px",
                  borderRadius: 14,
                  border: "1.5px solid #ef4444",
                }}
              >
                <div
                  style={{ fontSize: 18, color: "#f8fafc" }}
                  dangerouslySetInnerHTML={{ __html: formulaHtml }}
                />
              </div>
            </div>

            <div
              style={{
                borderRadius: 18,
                border: "2px solid rgba(245, 158, 11, 0.7)",
                background: "rgba(15, 23, 42, 0.42)",
                padding: "26px",
                display: "flex",
                flexDirection: "column",
                justifyContent: "space-between",
              }}
            >
              <div style={{ fontSize: 23, fontWeight: 800, color: "#f59e0b" }}>
                THREE.JS 3D ICOSAHEDRON CAUSAL TRIAD (Z, X, Y)
              </div>
              <div style={{ display: "flex", justifyContent: "space-around", marginTop: 220 }}>
                <span style={{ color: "#06b6d4", fontWeight: 800, fontSize: 20 }}>
                  X: Treatment Arm
                </span>
                <span style={{ color: "#f59e0b", fontWeight: 800, fontSize: 20, marginTop: -160 }}>
                  Z: Baseline Severity
                </span>
                <span style={{ color: "#10b981", fontWeight: 800, fontSize: 20 }}>
                  Y: Survival Outcome
                </span>
              </div>
              <div
                style={{
                  background: "rgba(15, 23, 42, 0.9)",
                  padding: "14px 18px",
                  borderRadius: 12,
                  border: "1.5px solid #10b981",
                  color: "#10b981",
                  fontSize: 18,
                  fontWeight: 600,
                }}
              >
                {s2.bottom_banner}
              </div>
            </div>
          </div>
        )}

        {/* Bottom Kinetic Lyric Bar */}
        <div
          style={{
            marginTop: 22,
            height: 118,
            borderRadius: 16,
            background: "rgba(9, 13, 22, 0.92)",
            border: "1.5px solid rgba(139, 92, 246, 0.65)",
            padding: "14px 28px",
            display: "flex",
            flexDirection: "column",
            justifyContent: "space-between",
          }}
        >
          <div
            style={{
              display: "flex",
              justifyContent: "space-between",
              fontSize: 15,
              fontWeight: 700,
              color: "#c4b5fd",
            }}
          >
            <span>ENGINE 02 · POLYGLOT PYTHON → REMOTION + THREE.JS WEBGL SHADERS + KATEX HUD</span>
            <span>t = {t.toFixed(2)}s | WebGL 60fps</span>
          </div>
          <div style={{ display: "flex", flexWrap: "wrap", gap: 10, fontSize: 26 }}>
            {activeSeg ? (
              activeSeg.words.map((w, idx) => {
                const isNow = t >= w.start && t <= w.end + 0.12;
                const isPast = t > w.end + 0.12;
                return (
                  <span
                    key={idx}
                    style={{
                      fontWeight: isNow ? 800 : 500,
                      color: isNow ? "#f59e0b" : isPast ? "#f8fafc" : "#64748b",
                    }}
                  >
                    {w.word}
                  </span>
                );
              })
            ) : (
              <span style={{ color: "#64748b" }}>
                ♪ [Three.js 3D WebGL Volumetric Scene — 1916 Sanitarium] ♪
              </span>
            )}
          </div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

