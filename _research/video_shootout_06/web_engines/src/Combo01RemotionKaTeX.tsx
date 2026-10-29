import React, { useMemo } from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import katex from "katex";
import "katex/dist/katex.min.css";
import * as d3 from "d3";
import payload from "../../shared/math_audio_30s.json";

const KatexBlock: React.FC<{ tex: string; fontSize?: number; color?: string }> = ({
  tex,
  fontSize = 22,
  color = "#f8fafc",
}) => {
  const html = useMemo(
    () => katex.renderToString(tex, { throwOnError: false, displayMode: true }),
    [tex]
  );
  return (
    <div
      style={{ fontSize, color, lineHeight: 1.25 }}
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
};

export const Combo01RemotionKaTeX: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;

  const rms = payload.frames_60fps.rms[Math.min(frame, 1799)] || 0;
  const bass = payload.frames_60fps.bass[Math.min(frame, 1799)] || 0;

  const isScene2 = t >= 24.5;
  const s1 = payload.story_content.scene_01;
  const s2 = payload.story_content.scene_02;

  const s1Opacity = interpolate(
    t,
    [0, 0.7, 24.0, 24.5],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );
  const s2Opacity = interpolate(
    t,
    [24.5, 25.1],
    [0, 1],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  // D3 SVG path generator for Scene 01 1948 Streptomycin Survival Curve
  const { strepPath, bedPath } = useMemo(() => {
    const xScale = d3.scaleLinear().domain([0, 12]).range([0, 710]);
    const yScale = d3.scaleLinear().domain([0, 1]).range([120, 8]);
    const lineGen = d3
      .line<[number, number]>()
      .x((d) => xScale(d[0]))
      .y((d) => yScale(d[1]))
      .curve(d3.curveMonotoneX);

    const strepPairs: [number, number][] = payload.math_curves.months.map((m, i) => [
      m,
      payload.math_curves.surv_streptomycin[i],
    ]);
    const bedPairs: [number, number][] = payload.math_curves.months.map((m, i) => [
      m,
      payload.math_curves.surv_bedrest[i],
    ]);

    return {
      strepPath: lineGen(strepPairs) || "",
      bedPath: lineGen(bedPairs) || "",
    };
  }, []);

  // Active lyric segment
  const activeSeg = payload.segments.find(
    (seg) => t >= seg.start - 0.3 && t <= seg.end + 0.4
  );

  return (
    <AbsoluteFill
      style={{
        background:
          "radial-gradient(circle at 20% 25%, rgba(245, 158, 11, 0.14), transparent 48%), radial-gradient(circle at 82% 65%, rgba(6, 182, 212, 0.16), transparent 52%), linear-gradient(135deg, #060911 0%, #0d1526 55%, #070b14 100%)",
        fontFamily: "'Segoe UI', 'Inter', sans-serif",
        color: "#f8fafc",
        padding: "28px 72px",
        boxSizing: "border-box",
      }}
    >
      {/* Top Header & Badge */}
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          height: 82,
          borderBottom: "1px solid rgba(148, 163, 184, 0.2)",
          paddingBottom: 12,
        }}
      >
        <div>
          <div
            style={{
              fontSize: 32,
              fontWeight: 800,
              letterSpacing: "0.04em",
              color: isScene2 ? "#ef4444" : "#f59e0b",
              textShadow: `0 0 ${14 + bass * 18}px rgba(245, 158, 11, 0.45)`,
            }}
          >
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
            background: "rgba(15, 23, 42, 0.85)",
            border: `2px solid ${isScene2 ? "#ef4444" : "#f59e0b"}`,
            color: isScene2 ? "#ef4444" : "#f59e0b",
            fontWeight: 700,
            fontSize: 16,
            letterSpacing: "0.08em",
            boxShadow: `0 0 ${12 + rms * 16}px rgba(6, 182, 212, 0.25)`,
          }}
        >
          REMOTION + REACT 19 + KATEX + D3
        </div>
      </div>

      {/* Main Content Stage */}
      <div style={{ position: "relative", height: 730, marginTop: 22 }}>
        {/* SCENE 01 */}
        {s1Opacity > 0.01 && (
          <div
            style={{
              opacity: s1Opacity,
              display: "grid",
              gridTemplateColumns: "1fr 1fr",
              gap: 32,
              height: 635,
            }}
          >
            {/* Left Glassmorphic Card */}
            <div
              style={{
                background: "rgba(15, 23, 42, 0.82)",
                backdropFilter: "blur(16px)",
                borderRadius: 20,
                border: `2px solid rgba(245, 158, 11, ${0.55 + bass * 0.35})`,
                padding: "26px 30px",
                display: "flex",
                flexDirection: "column",
                justifyContent: "space-between",
                boxShadow: "0 18px 42px rgba(0, 0, 0, 0.55)",
              }}
            >
              <div>
                <div
                  style={{
                    fontSize: 23,
                    fontWeight: 800,
                    color: "#f59e0b",
                    marginBottom: 18,
                    borderBottom: "1px solid rgba(245, 158, 11, 0.3)",
                    paddingBottom: 10,
                  }}
                >
                  {s1.left_card.title}
                </div>
                <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
                  {s1.left_card.bullets.map((b, i) => {
                    const bOp = interpolate(t, [1.0 + i * 0.45, 1.6 + i * 0.45], [0, 1], {
                      extrapolateLeft: "clamp",
                      extrapolateRight: "clamp",
                      easing: Easing.out(Easing.cubic),
                    });
                    return (
                      <div
                        key={i}
                        style={{
                          opacity: bOp,
                          transform: `translateX(${(1 - bOp) * -18}px)`,
                          fontSize: 19,
                          color: b.color,
                          display: "flex",
                          alignItems: "center",
                          gap: 10,
                        }}
                      >
                        <span style={{ color: "#f59e0b", fontWeight: 800 }}>▸</span>
                        <span>{b.text}</span>
                      </div>
                    );
                  })}
                </div>
              </div>

              <div
                style={{
                  background: "rgba(30, 41, 59, 0.78)",
                  borderRadius: 14,
                  padding: "14px 18px",
                  borderLeft: "4px solid #f59e0b",
                }}
              >
                <div style={{ fontSize: 17, fontStyle: "italic", color: "#e2d9c8" }}>
                  {s1.left_card.quote}
                </div>
                <div style={{ marginTop: 6 }}>
                  <KatexBlock
                    tex={String.raw`\hat{\tau}_{\text{RCT}} = \mathbb{E}[Y(1) - Y(0)] \neq \mathbb{E}[Y \mid X=1] - \mathbb{E}[Y \mid X=0]`}
                    fontSize={17}
                    color="#f59e0b"
                  />
                </div>
              </div>
            </div>

            {/* Right Glassmorphic Card */}
            <div
              style={{
                background: "rgba(15, 23, 42, 0.82)",
                backdropFilter: "blur(16px)",
                borderRadius: 20,
                border: `2px solid rgba(6, 182, 212, ${0.55 + rms * 0.35})`,
                padding: "26px 30px",
                display: "flex",
                flexDirection: "column",
                justifyContent: "space-between",
                boxShadow: "0 18px 42px rgba(0, 0, 0, 0.55)",
              }}
            >
              <div>
                <div
                  style={{
                    fontSize: 23,
                    fontWeight: 800,
                    color: "#06b6d4",
                    marginBottom: 16,
                    borderBottom: "1px solid rgba(6, 182, 212, 0.3)",
                    paddingBottom: 10,
                  }}
                >
                  {s1.right_card.title}
                </div>
                <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
                  {s1.right_card.bullets.map((b, i) => {
                    const bOp = interpolate(t, [4.2 + i * 0.45, 4.8 + i * 0.45], [0, 1], {
                      extrapolateLeft: "clamp",
                      extrapolateRight: "clamp",
                    });
                    return (
                      <div
                        key={i}
                        style={{
                          opacity: bOp,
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

              {/* D3 SVG Kaplan-Meier Survival Preview + KaTeX Core Question */}
              <div
                style={{
                  background: "rgba(30, 41, 59, 0.82)",
                  borderRadius: 14,
                  padding: "12px 18px",
                  border: `1.5px solid ${t >= 11 ? "#f59e0b" : "#06b6d4"}`,
                }}
              >
                <div
                  style={{
                    fontSize: 14,
                    fontWeight: 700,
                    color: "#10b981",
                    marginBottom: 4,
                  }}
                >
                  D3.JS 1948 STREPTOMYCIN SURVIVAL S(t) CURVE PREVIEW:
                </div>
                <svg width={710} height={115} style={{ overflow: "visible" }}>
                  <path
                    d={strepPath}
                    fill="none"
                    stroke="#10b981"
                    strokeWidth={3.5}
                    strokeDasharray={900}
                    strokeDashoffset={interpolate(t, [5.5, 15.0], [900, 0], {
                      extrapolateLeft: "clamp",
                      extrapolateRight: "clamp",
                    })}
                  />
                  <path
                    d={bedPath}
                    fill="none"
                    stroke="#ef4444"
                    strokeWidth={3.0}
                    strokeDasharray={900}
                    strokeDashoffset={interpolate(t, [5.5, 15.0], [900, 0], {
                      extrapolateLeft: "clamp",
                      extrapolateRight: "clamp",
                    })}
                  />
                </svg>
                <div style={{ fontSize: 15, color: "#e2d9c8", marginTop: 4 }}>
                  {s1.right_card.core_question}
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Scene 01 Thesis Banner */}
        {s1Opacity > 0.01 && t >= 14.0 && (
          <div
            style={{
              marginTop: 16,
              padding: "14px 28px",
              borderRadius: 14,
              background: "rgba(11, 19, 41, 0.94)",
              border: "2px solid #10b981",
              color: "#10b981",
              fontSize: 19,
              fontWeight: 600,
              textAlign: "center",
              opacity: s1Opacity * interpolate(t, [14.0, 15.0], [0, 1], { extrapolateRight: "clamp" }),
            }}
          >
            {s1.thesis_banner}
          </div>
        )}

        {/* SCENE 02 */}
        {s2Opacity > 0.01 && (
          <div
            style={{
              opacity: s2Opacity,
              position: "absolute",
              top: 0,
              left: 0,
              right: 0,
            }}
          >
            <div
              style={{
                display: "grid",
                gridTemplateColumns: "1fr 1fr",
                gap: 32,
                height: 635,
              }}
            >
              {/* Left Card: Observational Trap + KaTeX Spurious Inequality */}
              <div
                style={{
                  background: "rgba(15, 23, 42, 0.86)",
                  borderRadius: 20,
                  border: `2px solid rgba(239, 68, 68, ${0.65 + bass * 0.35})`,
                  padding: "26px 30px",
                  display: "flex",
                  flexDirection: "column",
                  justifyContent: "space-between",
                }}
              >
                <div>
                  <div
                    style={{
                      fontSize: 23,
                      fontWeight: 800,
                      color: "#ef4444",
                      marginBottom: 18,
                      borderBottom: "1px solid rgba(239, 68, 68, 0.35)",
                      paddingBottom: 10,
                    }}
                  >
                    {s2.left_card.title}
                  </div>
                  <div style={{ display: "flex", flexDirection: "column", gap: 18 }}>
                    {s2.left_card.bullets.map((b, i) => (
                      <div key={i} style={{ fontSize: 19.5, color: b.color }}>
                        • {b.text}
                      </div>
                    ))}
                  </div>
                </div>

                <div
                  style={{
                    background: "rgba(45, 16, 26, 0.85)",
                    borderRadius: 14,
                    padding: "16px 20px",
                    border: "1.8px solid #ef4444",
                  }}
                >
                  <div style={{ fontSize: 15, fontWeight: 700, color: "#ef4444" }}>
                    KATEX SPURIOUS CONFOUNDING INEQUALITY:
                  </div>
                  <KatexBlock
                    tex={String.raw`P(\text{Mortality} \mid X=1) > P(\text{Mortality} \mid X=0)`}
                    fontSize={21}
                    color="#f8fafc"
                  />
                  <div style={{ fontSize: 16, color: "#e2d9c8" }}>
                    {s2.left_card.formula_caption}
                  </div>
                </div>
              </div>

              {/* Right Card: Confounder Triad SVG DAG + KaTeX Do-Calculus */}
              <div
                style={{
                  background: "rgba(15, 23, 42, 0.86)",
                  borderRadius: 20,
                  border: `2px solid rgba(245, 158, 11, ${0.65 + rms * 0.35})`,
                  padding: "26px 30px",
                  display: "flex",
                  flexDirection: "column",
                  justifyContent: "space-between",
                }}
              >
                <div
                  style={{
                    fontSize: 23,
                    fontWeight: 800,
                    color: "#f59e0b",
                    borderBottom: "1px solid rgba(245, 158, 11, 0.35)",
                    paddingBottom: 10,
                  }}
                >
                  {s2.right_card.title}
                </div>

                <svg width={760} height={360} style={{ margin: "0 auto" }}>
                  <defs>
                    <marker
                      id="arrowRed"
                      viewBox="0 0 10 10"
                      refX="6"
                      refY="5"
                      markerWidth="6"
                      markerHeight="6"
                      orient="auto-start-reverse"
                    >
                      <path d="M 0 0 L 10 5 L 0 10 z" fill="#ef4444" />
                    </marker>
                    <marker
                      id="arrowCyan"
                      viewBox="0 0 10 10"
                      refX="6"
                      refY="5"
                      markerWidth="6"
                      markerHeight="6"
                      orient="auto-start-reverse"
                    >
                      <path d="M 0 0 L 10 5 L 0 10 z" fill="#06b6d4" />
                    </marker>
                  </defs>

                  {/* Z -> X and Z -> Y Confounding Arrows */}
                  <line
                    x1={340}
                    y1={95}
                    x2={175}
                    y2={250}
                    stroke="#ef4444"
                    strokeWidth={3.5 + bass * 2.5}
                    markerEnd="url(#arrowRed)"
                  />
                  <line
                    x1={420}
                    y1={95}
                    x2={585}
                    y2={250}
                    stroke="#ef4444"
                    strokeWidth={3.5 + bass * 2.5}
                    markerEnd="url(#arrowRed)"
                  />
                  <line
                    x1={290}
                    y1={285}
                    x2={470}
                    y2={285}
                    stroke="#06b6d4"
                    strokeWidth={3.5}
                    markerEnd="url(#arrowCyan)"
                  />

                  <text x={155} y={175} fill="#ef4444" fontSize={17} fontWeight="bold">
                    Indication Bias
                  </text>
                  <text x={505} y={175} fill="#ef4444" fontSize={17} fontWeight="bold">
                    Prognosis Risk
                  </text>
                  <text x={320} y={268} fill="#f8fafc" fontSize={17} fontWeight="bold">
                    Causal Effect τ?
                  </text>

                  {/* Node Z */}
                  <rect
                    x={250}
                    y={25}
                    width={260}
                    height={68}
                    rx={14}
                    fill="#1e293b"
                    stroke="#f59e0b"
                    strokeWidth={2.5}
                  />
                  <text x={285} y={66} fill="#f59e0b" fontSize={20} fontWeight="bold">
                    Z: Baseline Severity
                  </text>

                  {/* Node X */}
                  <rect
                    x={50}
                    y={252}
                    width={240}
                    height={68}
                    rx={14}
                    fill="#1e293b"
                    stroke="#06b6d4"
                    strokeWidth={2.5}
                  />
                  <text x={82} y={293} fill="#06b6d4" fontSize={20} fontWeight="bold">
                    X: Treatment Arm
                  </text>

                  {/* Node Y */}
                  <rect
                    x={475}
                    y={252}
                    width={240}
                    height={68}
                    rx={14}
                    fill="#1e293b"
                    stroke="#10b981"
                    strokeWidth={2.5}
                  />
                  <text x={508} y={293} fill="#10b981" fontSize={20} fontWeight="bold">
                    Y: Patient Survival
                  </text>
                </svg>

                <div
                  style={{
                    background: "rgba(30, 41, 59, 0.85)",
                    borderRadius: 14,
                    padding: "12px 18px",
                    border: "1.5px solid #10b981",
                  }}
                >
                  <KatexBlock
                    tex={String.raw`\text{RCT Intervention: } P(X=1 \mid do(Z)) = 0.5 \implies Z \perp\!\!\!\perp X`}
                    fontSize={19}
                    color="#10b981"
                  />
                </div>
              </div>
            </div>

            <div
              style={{
                marginTop: 16,
                padding: "14px 28px",
                borderRadius: 14,
                background: "rgba(11, 19, 41, 0.94)",
                border: "2px solid #f59e0b",
                color: "#f8fafc",
                fontSize: 19,
                fontWeight: 600,
                textAlign: "center",
              }}
            >
              {s2.bottom_banner}
            </div>
          </div>
        )}
      </div>

      {/* Bottom Synchronized Kinetic Lyric HUD */}
      <div
        style={{
          marginTop: 8,
          height: 120,
          borderRadius: 16,
          background: "rgba(9, 13, 22, 0.92)",
          border: "1.5px solid rgba(6, 182, 212, 0.55)",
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
            color: "#06b6d4",
            letterSpacing: "0.06em",
          }}
        >
          <span>ENGINE 01 · POLYGLOT PYTHON (SCIPY/LIBROSA) → REMOTION + REACT 19 + KATEX + D3.JS</span>
          <span style={{ color: "#94a3b8" }}>t = {t.toFixed(2)}s | 119.68 BPM</span>
        </div>

        <div
          style={{
            display: "flex",
            flexWrap: "wrap",
            gap: "10px",
            alignItems: "center",
            fontSize: 26,
          }}
        >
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
                    transform: isNow ? "scale(1.08)" : "scale(1)",
                    textShadow: isNow ? "0 0 16px rgba(245, 158, 11, 0.65)" : "none",
                  }}
                >
                  {w.word}
                </span>
              );
            })
          ) : (
            <span style={{ color: "#64748b", fontStyle: "italic" }}>
              ♪ [1916 Royal Flying Corps — Atmospheric Synth Pulse] ♪
            </span>
          )}
        </div>
      </div>
    </AbsoluteFill>
  );
};

