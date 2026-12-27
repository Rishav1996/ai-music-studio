/**
 * Skill-Validated Manifest-Driven HyperFrames Story Rig
 * - Derives IMAX 2.39:1 <-> 16:9 transitions directly from scenes.json
 * - Level-3 Word-Duration Normalized kinetic typography (prevents fast-line clipping)
 * - Synchronous GSAP timeline registration on window.__timelines[compId]
 */

window.initHFStoryRig = function initHFStoryRig(compId, data) {
  const webglCanvas = document.getElementById("webgl-layer");
  const stageEl = document.getElementById("typography-stage");
  const actHud = document.getElementById("hud-act");

  const renderFrame = window.initBWMillionDotEngine(webglCanvas);

  const tl = gsap.timeline({
    paused: true,
    onUpdate: () => {
      const t = tl.time();
      const tel = data.telemetry;
      const f = Math.min(tel.n_frames - 1, Math.max(0, Math.round(t * tel.fps)));

      const activeScene = renderFrame({
        t,
        duration: data.duration,
        scenes: data.scenes,
        heroCues: data.hero_cues,
        subBass: tel.sub_bass[f],
        vocalMid: tel.vocal_mid[f],
        highShimmer: tel.high_shimmer[f],
        flux: tel.flux[f],
        phaseWorld: tel.phase_world[f],
        phaseFast: tel.phase_fast[f],
      });

      if (actHud && activeScene) {
        actHud.textContent = activeScene.label;
      }
    },
  });

  // Opening Feature Title Card inside Intro (1.5s -> 15.2s)
  tl.fromTo(
    "#title-card",
    { autoAlpha: 0, scale: 0.96, y: 24 },
    { autoAlpha: 1, scale: 1.0, y: 0, duration: 2.2, ease: "power3.out" },
    1.5
  );
  tl.to(
    "#title-card",
    { autoAlpha: 0, scale: 1.04, y: -18, duration: 1.4, ease: "power2.in" },
    13.8
  );

  // Derive IMAX 2.39:1 <-> 16:9 matte transitions directly from scenes.json
  let prevImax = false;
  for (const sc of data.scenes || []) {
    const curImax = Boolean(sc.imax);
    if (curImax !== prevImax) {
      // Anticipate Chorus/Drop opening by 0.32s for kinetic impact
      const triggerT = curImax ? Math.max(0, sc.start - 0.32) : sc.start;
      const sy = curImax ? 0 : 1;
      tl.to("#matte-top", { scaleY: sy, duration: 0.85, ease: "expo.inOut" }, triggerT);
      tl.to("#matte-bottom", { scaleY: sy, duration: 0.85, ease: "expo.inOut" }, triggerT);
      prevImax = curImax;
    }
  }

  // Schedule all 33 verbatim lyric shots declaratively with word-duration normalization
  for (const shot of data.shots || []) {
    const shotEl = document.createElement("div");
    shotEl.className = `shot ${shot.shot_style}`;
    const wordEls = [];

    if (shot.shot_style === "hero_macro_slam" && shot.words.length >= 2) {
      // 2-line stacked hero slam: lead words on row 1, climax word on row 2 (zero scale collision)
      const leadRow = document.createElement("div");
      leadRow.className = "phrase-row hero-lead";
      const climaxRow = document.createElement("div");
      climaxRow.className = "phrase-row hero-climax";

      shot.words.forEach((w, idx) => {
        const isClimax = idx === shot.words.length - 1;
        const clip = document.createElement("span");
        clip.className = "word-clip";
        const span = document.createElement("span");
        span.className = isClimax ? "word climax" : "word";
        span.textContent = w.word;
        clip.appendChild(span);
        (isClimax ? climaxRow : leadRow).appendChild(clip);
        wordEls.push({ span, w, isClimax });
      });

      shotEl.appendChild(leadRow);
      shotEl.appendChild(climaxRow);
    } else {
      const row = document.createElement("div");
      row.className = "phrase-row";

      shot.words.forEach((w, idx) => {
        const clip = document.createElement("span");
        clip.className = "word-clip";
        const span = document.createElement("span");
        const isClimax = shot.shot_style === "hero_macro_slam" && idx === shot.words.length - 1;
        span.className = isClimax ? "word climax" : "word";
        span.textContent = w.word;
        clip.appendChild(span);
        row.appendChild(clip);
        wordEls.push({ span, w, isClimax });
      });

      shotEl.appendChild(row);
    }

    if (shot.shot_style === "masked_blade_rise") {
      const rule = document.createElement("div");
      rule.className = "blade-rule";
      shotEl.appendChild(rule);
      tl.to(rule, { scaleX: 1, duration: 0.55, ease: "expo.out" }, shot.start);
    }

    stageEl.appendChild(shotEl);

    const exitStart = shot.hold_end - 0.26;
    tl.set(shotEl, { autoAlpha: 1 }, shot.start);
    tl.to(shotEl, { autoAlpha: 0, y: -20, duration: 0.26, ease: "power2.in" }, exitStart);

    // Guarantee every word (especially final words on fast vocal lines) has >= 0.42s readable hold
    let prevStart = shot.start - 0.01;
    for (let i = 0; i < wordEls.length; i++) {
      const { span, w, isClimax } = wordEls[i];
      const wordDur = w.anim_dur || 0.28;
      const latestReadableStart = Math.max(shot.start, exitStart - 0.44);
      const clampedStart = Math.max(prevStart + 0.04, Math.min(w.start, latestReadableStart));
      prevStart = clampedStart;

      if (shot.shot_style === "masked_blade_rise") {
        tl.fromTo(
          span,
          { y: 84, opacity: 0 },
          { y: 0, opacity: 1, duration: wordDur, ease: "expo.out" },
          clampedStart
        );
      } else if (isClimax) {
        tl.fromTo(
          span,
          { scale: 1.28, y: 24, opacity: 0 },
          { scale: 1.0, y: 0, opacity: 1, duration: Math.min(0.38, wordDur + 0.06), ease: "power4.out" },
          clampedStart
        );
      } else {
        tl.fromTo(
          span,
          { scale: 1.24, y: 36, opacity: 0 },
          { scale: 1.0, y: 0, opacity: 1, duration: wordDur, ease: "power3.out" },
          clampedStart
        );
      }
    }
  }

  // Graceful HUD fade-out synced with outro black fade
  tl.to(".cinema-hud", { opacity: 0, duration: 2.5, ease: "power2.in" }, Math.max(0, data.duration - 3.6));

  // Ensure timeline spans full track duration cleanly
  tl.to({}, { duration: 0.01 }, data.duration - 0.01);

  window.__timelines = window.__timelines || {};
  window.__timelines[compId] = tl;
};
