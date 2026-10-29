import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import gsap from "gsap";
import telemetryData from "./director_telemetry_30s.json";
import { CharacterWorldRig } from "./CharacterWorldRig";

const data: any = telemetryData;

/**
 * 04_MV_GSAP_Kurzgesagt_Cartoon_30s.mp4
 * Kurzgesagt / Pop-Art Vector Cartoon Music Video powered by GSAP 3 Elastic Physics.
 * - Vibrant flat-vector cartoon hero, mischievous TB monster spores, hourglass reaper & elastic beat bounce.
 * - ZERO HUD bars, ZERO subtitle boxes.
 */
export const Director04GSAPNeoBrutalist: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;

  const kick = data.frames_60fps.kick_env?.[frame] ?? data.frames_60fps.bass[frame];
  const snare = data.frames_60fps.snare_env?.[frame] ?? data.frames_60fps.onset[frame];
  const rms = data.frames_60fps.rms[frame];
  const centroid = data.frames_60fps.centroid[frame];
  const beatPhase = data.frames_60fps.beat_phase?.[frame] ?? ((t / 0.5013) % 1.0);

  const spectrum: number[] = [];
  for (let b = 0; b < 24; b++) {
    spectrum.push(data.frames_60fps.spectrum_24?.[b]?.[frame] ?? 0.3);
  }

  let currentShot = data.shots[0];
  for (const s of data.shots) {
    if (t >= s.start_sec && t <= s.end_sec) {
      currentShot = s;
      break;
    }
  }

  let activeLyric = "";
  for (const seg of data.segments) {
    if (t >= seg.start && t <= seg.end) {
      activeLyric = seg.text;
      break;
    }
  }

  // GSAP elastic squash-and-stretch cartoon bounce locked to the 119.68 BPM beat grid
  const elasticEase = gsap.parseEase("elastic.out(1, 0.4)");
  const bounce = elasticEase(1.0 - beatPhase);
  const scaleX = 1.0 + bounce * 0.032 * kick;
  const scaleY = 1.0 - bounce * 0.024 * kick;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: "#090d16",
        transform: `scale(${scaleX.toFixed(4)}, ${scaleY.toFixed(4)})`,
        transformOrigin: "50% 85%",
      }}
    >
      <CharacterWorldRig
        frame={frame}
        fps={fps}
        shotId={currentShot.id}
        activeLyric={activeLyric}
        kick={kick}
        snare={snare}
        rms={rms}
        centroid={centroid}
        spectrum={spectrum}
        variant="kurzgesagt"
      />

      {/* Kurzgesagt Pop-Art Twinkling Cartoon Stars & Snare Pop Rings */}
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
        {Array.from({ length: 14 }).map((_, idx) => {
          const sx = 140 + ((idx * 293) % 1640);
          const sy = 90 + ((idx * 197) % 460);
          const sScale = 0.6 + 0.55 * Math.sin(t * 6 + idx) + kick * 0.45;
          return (
            <g key={idx} transform={`translate(${sx}, ${sy}) scale(${sScale.toFixed(2)})`}>
              <path
                d="M 0 -18 Q 2 -2 18 0 Q 2 2 0 18 Q -2 2 -18 0 Q -2 -2 0 -18 Z"
                fill={idx % 2 === 0 ? "#fde047" : "#38bdf8"}
                stroke="#090d16"
                strokeWidth={2.5}
              />
            </g>
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};
