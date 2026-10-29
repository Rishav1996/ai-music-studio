import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import telemetryData from "./director_telemetry_30s.json";
import { CharacterWorldRig } from "./CharacterWorldRig";

const data: any = telemetryData;

/**
 * 11_MV_Remotion_Flipbook_Doodle_Hero_30s.mp4
 * A-ha "Take On Me" / Indie Flipbook Sketch Hero Music Video.
 * - Hand-drawn 12fps line-boil charcoal & marker cartoon character living inside a ruled notebook.
 * - ZERO HUD bars, ZERO subtitle boxes.
 */
export const Director11SketchbookInkPop: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;

  const kick = data.frames_60fps.kick_env?.[frame] ?? data.frames_60fps.bass[frame];
  const snare = data.frames_60fps.snare_env?.[frame] ?? data.frames_60fps.onset[frame];
  const rms = data.frames_60fps.rms[frame];
  const centroid = data.frames_60fps.centroid[frame];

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

  // 12fps quantized sketch jitter
  const qStep = Math.floor(t * 12);

  return (
    <AbsoluteFill style={{ backgroundColor: "#fbf7ee" }}>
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
        variant="flipbook"
      />

      {/* Hand-Sketched Corner Cross-Hatching & Animated Flipbook Page Corner */}
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
        {/* Charcoal sketch border lines */}
        <rect
          x={28 + (qStep % 3) * 2}
          y={24 + ((qStep + 1) % 3) * 2}
          width={1864}
          height={1032}
          fill="none"
          stroke="#1e1b18"
          strokeWidth={4}
          strokeDasharray="38 10 18 8"
          opacity={0.55}
        />
        {/* Curling flipbook page corner at bottom-right */}
        <polygon
          points={`${1820 - kick * 40},1080 1920,${980 - kick * 40} 1920,1080`}
          fill="#d6cbb5"
          stroke="#1e1b18"
          strokeWidth={3.5}
        />
      </svg>
    </AbsoluteFill>
  );
};
