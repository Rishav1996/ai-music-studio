import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import telemetryData from "./director_telemetry_30s.json";
import { CharacterWorldRig } from "./CharacterWorldRig";

const data: any = telemetryData;

/**
 * 01_MV_Anime_SkyCinema_30s.mp4
 * Makoto Shinkai / Studio Ghibli Emotional Anime Music Video.
 * - Full-bleed articulated anime pilot/scientist character & atmospheric worlds.
 * - Floating golden light motes, cherry-blossom / ember petals & anamorphic lens flares.
 * - ZERO HUD bars, ZERO subtitle boxes.
 */
export const Director01AnamorphicCinema: React.FC = () => {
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

  return (
    <AbsoluteFill style={{ backgroundColor: "#040814" }}>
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
        variant="anime"
      />

      {/* Makoto Shinkai Floating Light Motes / Golden Petals */}
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
        {Array.from({ length: 28 }).map((_, idx) => {
          const px = ((idx * 173 + t * (95 + (idx % 5) * 25)) % 2040) - 60;
          const py = ((idx * 137 - t * (55 + (idx % 4) * 18)) % 1160 + 1160) % 1160 - 40;
          const r = 3 + (idx % 4) * 2.2 + kick * 3;
          const col =
            currentShot.id === 3 || currentShot.id === 4
              ? "#fb7185"
              : currentShot.id === 5
              ? "#fef08a"
              : idx % 2 === 0
              ? "#fde047"
              : "#7dd3fc";
          return (
            <circle
              key={idx}
              cx={px}
              cy={py}
              r={r}
              fill={col}
              opacity={0.55 + 0.35 * Math.sin(t * 5 + idx)}
            />
          );
        })}

        {/* Anamorphic Horizontal Cinema Lens Flare on Beat/Snare Peaks */}
        <ellipse
          cx={960}
          cy={currentShot.id === 5 ? 520 : 480}
          rx={420 + kick * 480 + snare * 250}
          ry={4 + kick * 8}
          fill={currentShot.id === 3 ? "#f43f5e" : "#7dd3fc"}
          opacity={0.28 + kick * 0.35}
        />
      </svg>
    </AbsoluteFill>
  );
};
