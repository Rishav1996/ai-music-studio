import React, { useMemo } from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import gsap from "gsap";
import * as d3 from "d3";
import katex from "katex";
import "katex/dist/katex.min.css";
import payload from "../../shared/math_audio_30s.json";

export const Combo04GSAPD3: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;

  const rms = payload.frames_60fps.rms[Math.min(frame, 1799)] || 0;
  const bass = payload.frames_60fps.bass[Math.min(frame, 1799)] || 0;
  const isScene2 = t >= 24.5;
  const s1 = payload.story_content.scene_01;
  const s2 = payload.story_content.scene_02;

  // Use GSAP's parseEase("power4.out") and "back.out(1.7)" for buttery-smooth motion design choreography
  const power4 = useMemo(() => gsap.parseEase("power4.out"), []);
  const backOut = useMemo(() => gsap.parseEase("back.out(1.4)"), []);

  const clamp01 = (v: number) => Math.max(0, Math.min(1, v));
  const leftCardProg = backOut(clamp01((t - 0.4) / 1.1));
  const rightCardProg = backOut(clamp01((t - 3.8) / 1.1));
  const s2Prog = power4(clamp01((t - 24.5) / 0.9));

  // D3 Area & Line Generators for SciPy Confounded vs Unconfounded Density Distributions
  const { areaControl, areaConfounded, areaRCT } = useMemo(() => {
    const xScale = d3.scaleLinear().domain([-3.5, 3.5]).range([0, 740]);
    const yScale = d3.scaleLinear().domain([0, 0.48]).range([135, 6]);

    const mkArea = (arr: number[]) => {
      const areaGen = d3
        .area<[number, number]>()
        .x((d) => xScale(d[0]))
        .y0(135)
        .y1((d) => yScale(d[1]))
        .curve(d3.curveBasis);
      const pts: [number, number][] = payload.math_curves.x_grid.map((x, i) => [x, arr[i]]);
      return areaGen(pts) || "";
    };

    return {
      areaControl: mkArea(payload.math_curves.pdf_control),
      areaConfounded: mkArea(payload.math_curves.pdf_treated_confounded),
      areaRCT: mkArea(payload.math_curves.pdf_treated_rct),
    };
  }, []);

  const katexFormula = useMemo(
    () =>
      katex.renderToString(
        String.raw`\Delta_{\text{naive}} = \mathbb{E}[Y \mid X=1] - \mathbb{E}[Y \mid X=0] = \underbrace{\tau}_{\text{True Drug}} + \underbrace{\text{Bias}(Z)}_{\text{Confounding}}`,
        { throwOnError: false, displayMode: true }
      ),
    []
  );

  const activeSeg = payload.segments.find(
    (seg) => t >= seg.start - 0.3 && t <= seg.end + 0.4
  );

  return (
    <AbsoluteFill
      style={{
        background:
          "radial-gradient(circle at 75% 20%, rgba(16, 185, 129, 0.14), transparent 45%), linear-gradient(160deg, #050811 0%, #0b1324 50%, #090d18 100%)",
        fontFamily: "'Segoe UI', sans-serif",
        color: "#f8fafc",
        padding: "28px 72px",
        boxSizing: "border-box",
      }}
    >
      {/* Header */}
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          height: 82,
          borderBottom: "1px solid rgba(16, 185, 129, 0.3)",
          paddingBottom: 12,
        }}
      >
        <div>
          <div style={{ fontSize: 32, fontWeight: 800, color: "#10b981" }}>
            {isScene2 ? s2.header_title : s1.header_title}
          </div>
          <div style={{ fontSize: 19, color: "#94a3b8", marginTop: 4 }}>
            {isScene2 ? s2.header_subtitle : s1.header_subtitle}
          </div>
        </div>

        <div
          style={{
            padding: "10px 22px",
            borderRadius: 12,
            background: "rgba(16, 185, 129, 0.14)",
            border: "2px solid #10b981",
            color: "#10b981",
            fontWeight: 800,
            fontSize: 16,
            letterSpacing: "0.06em",
          }}
        >
          GSAP 3 TIMELINE + D3.JS + PLAYWRIGHT
        </div>
      </div>

      {/* Main Stage */}
      {!isScene2 ? (
        <div
          style={{
            display: "grid",
            gridTemplateColumns: "1fr 1fr",
            gap: 32,
            height: 650,
            marginTop: 22,
          }}
        >
          {/* Left Card driven by GSAP backOut easing */}
          <div
            style={{
              opacity: clamp01((t - 0.4) / 0.6),
              transform: `translateY(${(1 - leftCardProg) * 48}px) scale(${0.92 + 0.08 * leftCardProg})`,
              background: "rgba(15, 23, 42, 0.88)",
              borderRadius: 20,
              border: "2px solid rgba(245, 158, 11, 0.7)",
              padding: "26px 30px",
              display: "flex",
              flexDirection: "column",
              justifyContent: "space-between",
            }}
          >
            <div>
              <div style={{ fontSize: 23, fontWeight: 800, color: "#f59e0b", marginBottom: 18 }}>
                {s1.left_card.title}
              </div>
              <div style={{ display: "flex", flexDirection: "column", gap: 15 }}>
                {s1.left_card.bullets.map((b, i) => {
                  const p = power4(clamp01((t - (1.0 + i * 0.4)) / 0.65));
                  return (
                    <div
                      key={i}
                      style={{
                        opacity: p,
                        transform: `translateX(${(1 - p) * -28}px)`,
                        fontSize: 19,
                        color: b.color,
                      }}
                    >
                      • {b.text}
                    </div>
                  );
                })}
              </div>
            </div>

            <div
              style={{
                background: "rgba(30, 41, 59, 0.9)",
                borderRadius: 14,
                padding: "16px 20px",
                borderLeft: "5px solid #f59e0b",
                fontSize: 17.5,
                color: "#e2d9c8",
                fontStyle: "italic",
              }}
            >
              {s1.left_card.quote}
            </div>
          </div>

          {/* Right Card with D3 Area Distribution */}
          <div
            style={{
              opacity: clamp01((t - 3.8) / 0.6),
              transform: `translateY(${(1 - rightCardProg) * 48}px) scale(${0.92 + 0.08 * rightCardProg})`,
              background: "rgba(15, 23, 42, 0.88)",
              borderRadius: 20,
              border: "2px solid rgba(6, 182, 212, 0.7)",
              padding: "26px 30px",
              display: "flex",
              flexDirection: "column",
              justifyContent: "space-between",
            }}
          >
            <div>
              <div style={{ fontSize: 23, fontWeight: 800, color: "#06b6d4", marginBottom: 14 }}>
                {s1.right_card.title}
              </div>
              <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
                {s1.right_card.bullets.map((b, i) => {
                  const p = power4(clamp01((t - (4.4 + i * 0.4)) / 0.65));
                  return (
                    <div
                      key={i}
                      style={{
                        opacity: p,
                        transform: `translateX(${(1 - p) * 28}px)`,
                        fontSize: 18.5,
                        color: b.color,
                      }}
                    >
                      {b.text}
                    </div>
                  );
                })}
              </div>
            </div>

            <div
              style={{
                background: "rgba(30, 41, 59, 0.9)",
                borderRadius: 14,
                padding: "14px 18px",
                border: "1.5px solid #10b981",
              }}
            >
              <div style={{ fontSize: 14, fontWeight: 700, color: "#10b981", marginBottom: 4 }}>
                D3.JS GAUSSIAN POTENTIAL OUTCOME DENSITIES f(Y(0)) VS f(Y(1)):
              </div>
              <svg width={740} height={140}>
                <path d={areaControl} fill="rgba(6, 182, 212, 0.32)" stroke="#06b6d4" strokeWidth={2.5} />
                <path d={areaRCT} fill="rgba(16, 185, 129, 0.35)" stroke="#10b981" strokeWidth={2.5} />
                <path d={areaConfounded} fill="rgba(239, 68, 68, 0.28)" stroke="#ef4444" strokeWidth={2.5} />
              </svg>
            </div>
          </div>
        </div>
      ) : (
        /* Scene 02 with GSAP Staggered Reveal & D3 Causal Decomposition */
        <div
          style={{
            opacity: s2Prog,
            transform: `scale(${0.95 + 0.05 * s2Prog})`,
            display: "grid",
            gridTemplateColumns: "1fr 1fr",
            gap: 32,
            height: 650,
            marginTop: 22,
          }}
        >
          <div
            style={{
              background: "rgba(15, 23, 42, 0.9)",
              borderRadius: 20,
              border: "2px solid #ef4444",
              padding: "26px 30px",
              display: "flex",
              flexDirection: "column",
              justifyContent: "space-between",
            }}
          >
            <div>
              <div style={{ fontSize: 23, fontWeight: 800, color: "#ef4444", marginBottom: 16 }}>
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
                background: "rgba(45, 16, 26, 0.9)",
                padding: "16px",
                borderRadius: 14,
                border: "1.5px solid #ef4444",
              }}
            >
              <div dangerouslySetInnerHTML={{ __html: katexFormula }} />
            </div>
          </div>

          <div
            style={{
              background: "rgba(15, 23, 42, 0.9)",
              borderRadius: 20,
              border: "2px solid #f59e0b",
              padding: "26px 30px",
              display: "flex",
              flexDirection: "column",
              justifyContent: "space-between",
            }}
          >
            <div style={{ fontSize: 23, fontWeight: 800, color: "#f59e0b" }}>
              GSAP + D3 CAUSAL CONFOUNDER TRIAD & BIAS DENSITY
            </div>
            <svg width={740} height={240}>
              <line x1={370} y1={65} x2={170} y2={195} stroke="#ef4444" strokeWidth={4} />
              <line x1={370} y1={65} x2={570} y2={195} stroke="#ef4444" strokeWidth={4} />
              <line x1={270} y1={195} x2={470} y2={195} stroke="#06b6d4" strokeWidth={4} />

              <rect x={250} y={18} width={240} height={54} rx={12} fill="#1e293b" stroke="#f59e0b" strokeWidth={2.5} />
              <text x={280} y={52} fill="#f59e0b" fontSize={19} fontWeight="bold">
                Z: Baseline Severity
              </text>

              <rect x={60} y={168} width={220} height={54} rx={12} fill="#1e293b" stroke="#06b6d4" strokeWidth={2.5} />
              <text x={90} y={202} fill="#06b6d4" fontSize={19} fontWeight="bold">
                X: Treatment Arm
              </text>

              <rect x={460} y={168} width={220} height={54} rx={12} fill="#1e293b" stroke="#10b981" strokeWidth={2.5} />
              <text x={492} y={202} fill="#10b981" fontSize={19} fontWeight="bold">
                Y: Survival Outcome
              </text>
            </svg>

            <svg width={740} height={140}>
              <path d={areaControl} fill="rgba(16, 185, 129, 0.35)" stroke="#10b981" strokeWidth={2.5} />
              <path d={areaConfounded} fill="rgba(239, 68, 68, 0.35)" stroke="#ef4444" strokeWidth={2.5} />
            </svg>
          </div>
        </div>
      )}

      {/* Bottom Kinetic Lyric Bar */}
      <div
        style={{
          marginTop: 20,
          height: 118,
          borderRadius: 16,
          background: "rgba(9, 13, 22, 0.94)",
          border: "1.5px solid #10b981",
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
            color: "#10b981",
          }}
        >
          <span>ENGINE 04 · POLYGLOT PYTHON → GSAP 3 (GREENSOCK) + D3.JS + HEADLESS CHROMIUM</span>
          <span>t = {t.toFixed(2)}s | GSAP Power4 Easing</span>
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
                    color: isNow ? "#10b981" : isPast ? "#f8fafc" : "#64748b",
                  }}
                >
                  {w.word}
                </span>
              );
            })
          ) : (
            <span style={{ color: "#64748b" }}>
              ♪ [GSAP 3 + D3.js Vector Motion Engine — 1916 Sanitarium] ♪
            </span>
          )}
        </div>
      </div>
    </AbsoluteFill>
  );
};

