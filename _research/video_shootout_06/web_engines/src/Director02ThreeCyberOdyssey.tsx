import React, { useEffect, useRef } from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import * as THREE from "three";
import telemetryData from "./director_telemetry_30s.json";

const data: any = telemetryData;

/**
 * 02_MV_ThreeJS_3D_ToonWorld_30s.mp4
 * Gorillaz / Arcane Stylized 3D Toon-Shaded Character & World Music Video in Three.js WebGL.
 * - Real 3D articulated character mesh (Pilot/Scientist), 3D Sopwith Biplane, 3D Hooded Plague Reaper,
 *   3D X-Ray Lungs & Beating Heart, 3D Golden Phoenix Wings, and 24 3D Equalizer Towers along a neon highway!
 * - ZERO HUD bars, ZERO subtitle boxes.
 */
export const Director02ThreeCyberOdyssey: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const t = frame / fps;

  const kick = data.frames_60fps.kick_env?.[frame] ?? data.frames_60fps.bass[frame];
  const snare = data.frames_60fps.snare_env?.[frame] ?? data.frames_60fps.onset[frame];
  const rms = data.frames_60fps.rms[frame];

  let currentShot = data.shots[0];
  for (const s of data.shots) {
    if (t >= s.start_sec && t <= s.end_sec) {
      currentShot = s;
      break;
    }
  }
  const shotId = currentShot.id;

  let activeLyric = "";
  for (const seg of data.segments) {
    if (t >= seg.start && t <= seg.end) {
      activeLyric = seg.text;
      break;
    }
  }

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const renderer = new THREE.WebGLRenderer({
      canvas,
      antialias: true,
      alpha: false,
      preserveDrawingBuffer: true,
    });
    renderer.setSize(1920, 1080, false);

    const scene = new THREE.Scene();
    const bgColors: Record<number, number> = {
      1: 0x0b132b,
      2: 0x072247,
      3: 0x1f0410,
      4: 0x050b18,
      5: 0x3b2004,
      6: 0x071a2c,
      7: 0x041224,
    };
    const bgHex = bgColors[shotId] || 0x0b132b;
    scene.background = new THREE.Color(bgHex);
    scene.fog = new THREE.FogExp2(bgHex, 0.032);

    const camera = new THREE.PerspectiveCamera(52 - kick * 4, 1920 / 1080, 0.1, 160);

    // Dramatic Three-Point Concert & Cinema Lighting
    const amb = new THREE.AmbientLight(0xffffff, 0.65);
    scene.add(amb);

    const keyLight = new THREE.DirectionalLight(
      shotId === 3 || shotId === 4 ? 0xf43f5e : shotId === 5 ? 0xfef08a : 0x38bdf8,
      2.2 + kick * 1.4
    );
    keyLight.position.set(6, 10, 8);
    scene.add(keyLight);

    const rimLight = new THREE.PointLight(
      shotId === 5 ? 0xf59e0b : 0x10b981,
      3.0 + snare * 2.5,
      45
    );
    rimLight.position.set(0, 4, -6);
    scene.add(rimLight);

    // =========================================================================
    // 1. 24 LIVE 3D FFT EQUALIZER TOWERS FLANKING THE WORLD HORIZON
    // =========================================================================
    const eqGroup = new THREE.Group();
    for (let b = 0; b < 24; b++) {
      const val = data.frames_60fps.spectrum_24?.[b]?.[frame] ?? 0.3;
      const h = 1.2 + val * (shotId === 7 ? 9.5 : 4.5) + kick * 2.2;
      const geo = new THREE.BoxGeometry(0.65, h, 0.65);
      const col =
        shotId === 3 || shotId === 4
          ? 0xf43f5e
          : shotId === 5
          ? 0xfde047
          : b % 2 === 0
          ? 0x10b981
          : 0x38bdf8;
      const mat = new THREE.MeshStandardMaterial({
        color: col,
        emissive: col,
        emissiveIntensity: 0.45 + kick * 0.4,
        roughness: 0.25,
      });
      const bar = new THREE.Mesh(geo, mat);
      const side = b < 12 ? -1 : 1;
      const idx = b % 12;
      bar.position.set(side * (5.2 + idx * 0.95), -3.2 + h * 0.5, -6.0 - idx * 1.2);
      eqGroup.add(bar);
    }
    scene.add(eqGroup);

    // =========================================================================
    // 2. ARTICULATED 3D PROTAGONIST CHARACTER RIG (AUSTIN BRADFORD HILL)
    // =========================================================================
    const buildCharacterMesh = (
      coatCol: number,
      armsUp: number,
      isRunning: boolean,
      showXrayLungs: boolean
    ) => {
      const charGroup = new THREE.Group();
      const beatOmega = t * 12.532;
      const bob = Math.sin(beatOmega) * 0.14;

      // Head
      const headGeo = new THREE.SphereGeometry(0.58, 24, 24);
      const skinMat = new THREE.MeshStandardMaterial({ color: 0xfde68a, roughness: 0.4 });
      const head = new THREE.Mesh(headGeo, skinMat);
      head.position.set(0, 1.85 + bob, 0);
      charGroup.add(head);

      // Aviator Helmet / Hair Cap
      const capGeo = new THREE.SphereGeometry(0.61, 24, 16, 0, Math.PI * 2, 0, Math.PI * 0.58);
      const capMat = new THREE.MeshStandardMaterial({ color: 0x451a03, roughness: 0.6 });
      const cap = new THREE.Mesh(capGeo, capMat);
      cap.position.set(0, 1.88 + bob, -0.04);
      charGroup.add(cap);

      // Glowing 3D Aviator Goggles / Visor
      const gogGeo = new THREE.BoxGeometry(0.82, 0.28, 0.35);
      const gogMat = new THREE.MeshBasicMaterial({ color: 0x38bdf8 });
      const goggles = new THREE.Mesh(gogGeo, gogMat);
      goggles.position.set(0, 1.92 + bob, 0.46);
      charGroup.add(goggles);

      // Billowing 3D Scarf Segments
      for (let s = 0; s < 6; s++) {
        const sGeo = new THREE.BoxGeometry(0.38, 0.16, 0.22);
        const sMat = new THREE.MeshBasicMaterial({ color: 0xfef08a });
        const seg = new THREE.Mesh(sGeo, sMat);
        seg.position.set(
          -0.35 - s * 0.34,
          1.32 + Math.sin(t * 10 - s * 0.7) * 0.18,
          -0.25 - s * 0.12
        );
        charGroup.add(seg);
      }

      // Torso (Translucent if X-Ray Lungs active!)
      const torsoGeo = new THREE.CylinderGeometry(0.55, 0.46, 1.65, 20);
      const torsoMat = new THREE.MeshStandardMaterial({
        color: coatCol,
        transparent: showXrayLungs,
        opacity: showXrayLungs ? 0.38 : 1.0,
        roughness: 0.35,
      });
      const torso = new THREE.Mesh(torsoGeo, torsoMat);
      torso.position.set(0, 0.45, 0);
      charGroup.add(torso);

      // 3D Anatomical Lungs & Beating Heart Inside Chest (Shot 3 & 5)
      if (showXrayLungs) {
        const lungGeo = new THREE.SphereGeometry(0.32, 16, 16);
        lungGeo.scale(0.85, 1.45, 0.75);
        const lungMat = new THREE.MeshBasicMaterial({ color: 0x06b6d4 });
        const leftLung = new THREE.Mesh(lungGeo, lungMat);
        leftLung.position.set(-0.24, 0.58, 0.12);
        const rightLung = new THREE.Mesh(lungGeo, lungMat);
        rightLung.position.set(0.24, 0.58, 0.12);
        charGroup.add(leftLung, rightLung);

        // Crimson TB Spores on Lungs
        for (let sp = 0; sp < 6; sp++) {
          const spGeo = new THREE.SphereGeometry(0.11 + kick * 0.05, 12, 12);
          const spMat = new THREE.MeshBasicMaterial({ color: 0xf43f5e });
          const spore = new THREE.Mesh(spGeo, spMat);
          spore.position.set(
            (sp % 2 === 0 ? -1 : 1) * (0.22 + (sp % 3) * 0.06),
            0.38 + (sp % 3) * 0.18,
            0.28
          );
          charGroup.add(spore);
        }

        // Beating 3D Heart Core
        const heartGeo = new THREE.SphereGeometry(0.20 * (1 + kick * 0.35), 16, 16);
        const heartMat = new THREE.MeshBasicMaterial({ color: 0xfef08a });
        const heart = new THREE.Mesh(heartGeo, heartMat);
        heart.position.set(0.06, 0.62, 0.25);
        charGroup.add(heart);
      }

      // Articulated Left & Right Arms
      for (const side of [-1, 1]) {
        const armGeo = new THREE.CylinderGeometry(0.16, 0.14, 1.35, 12);
        const arm = new THREE.Mesh(armGeo, torsoMat);
        const swing = isRunning ? Math.sin(beatOmega + side * 1.57) * 0.65 : 0;
        arm.position.set(side * 0.78, 0.65 + armsUp * 0.55, swing * 0.35);
        arm.rotation.z = side * (0.35 + armsUp * 1.15);
        arm.rotation.x = swing;
        charGroup.add(arm);
      }

      // Articulated Left & Right Legs
      const legMat = new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.5 });
      for (const side of [-1, 1]) {
        const legGeo = new THREE.CylinderGeometry(0.19, 0.16, 1.45, 12);
        const leg = new THREE.Mesh(legGeo, legMat);
        const stride = isRunning ? Math.sin(beatOmega + side * 1.57) * 0.75 : 0;
        leg.position.set(side * 0.28, -0.95, stride * 0.45);
        leg.rotation.x = -stride;
        charGroup.add(leg);
      }

      return charGroup;
    };

    // =========================================================================
    // 3. STAGE EACH SHOT IN 3D SPACE
    // =========================================================================
    if (shotId === 1 || shotId === 2) {
      // 3D Multi-Wing Sopwith Biplane + Pilot in Cockpit + Volumetric Cloud Spheres
      const planeGroup = new THREE.Group();

      // Upper & Lower Cambered Wings
      const wingGeo = new THREE.BoxGeometry(7.2, 0.14, 1.35);
      const wingMat = new THREE.MeshStandardMaterial({ color: 0xf59e0b, roughness: 0.3 });
      const topWing = new THREE.Mesh(wingGeo, wingMat);
      topWing.position.set(0, 1.15, 0);
      const botWing = new THREE.Mesh(new THREE.BoxGeometry(6.4, 0.14, 1.25), wingMat);
      botWing.position.set(0, -0.45, 0);
      planeGroup.add(topWing, botWing);

      // Wing Struts
      const strutMat = new THREE.MeshStandardMaterial({ color: 0x0f172a });
      for (const sx of [-2.4, -1.1, 1.1, 2.4]) {
        const strut = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.6), strutMat);
        strut.position.set(sx, 0.35, 0);
        planeGroup.add(strut);
      }

      // Fuselage
      const fuseGeo = new THREE.CylinderGeometry(0.55, 0.32, 4.8, 16);
      fuseGeo.rotateX(Math.PI / 2);
      const fuseMat = new THREE.MeshStandardMaterial({ color: 0x0284c7, roughness: 0.35 });
      const fuselage = new THREE.Mesh(fuseGeo, fuseMat);
      fuselage.position.set(0, 0.15, -0.4);
      planeGroup.add(fuselage);

      // Spinning 3D Propeller at Nose
      const propGeo = new THREE.BoxGeometry(2.2, 0.18, 0.08);
      const propMat = new THREE.MeshBasicMaterial({ color: 0xfef08a });
      const prop = new THREE.Mesh(propGeo, propMat);
      prop.position.set(0, 0.15, 2.08);
      prop.rotation.z = t * 38.0;
      planeGroup.add(prop);

      // Pilot Seated Inside Cockpit!
      const pilot = buildCharacterMesh(0xb45309, 0.1, false, false);
      pilot.scale.set(0.62, 0.62, 0.62);
      pilot.position.set(0, -0.15, -0.1);
      planeGroup.add(pilot);

      planeGroup.rotation.z = Math.sin(t * 2.1) * 0.22;
      planeGroup.rotation.y = shotId === 1 ? -0.55 : Math.sin(t * 1.4) * 0.35;
      scene.add(planeGroup);

      // Volumetric 3D Cloud Clusters Rushing Past
      const cloudMat = new THREE.MeshStandardMaterial({ color: 0xf8fafc, roughness: 0.8 });
      for (let c = 0; c < 18; c++) {
        const cMesh = new THREE.Mesh(new THREE.SphereGeometry(0.9 + (c % 3) * 0.4, 12, 12), cloudMat);
        const cz = ((c * 3.2 - t * 14.0) % 36 + 36) % 36 - 24;
        cMesh.position.set((c % 2 === 0 ? -1 : 1) * (3.2 + (c % 4) * 1.4), -1.8 + (c % 3) * 0.6, cz);
        scene.add(cMesh);
      }

      camera.position.set(Math.sin(t * 0.8) * 1.5, 1.2, 6.8);
      camera.lookAt(0, 0.3, 0);
    } else if (shotId === 3 || shotId === 4) {
      // Shot 3 & 4: Hero with Glowing 3D X-Ray Lungs & Looming 3D Hooded Plague Reaper
      const hero = buildCharacterMesh(0x0f172a, -0.15, false, true);
      hero.position.set(0, -0.4, 1.2);
      scene.add(hero);

      // Looming 3D Hooded Plague Reaper Figure Behind Hero!
      const reaperGroup = new THREE.Group();
      const cloakGeo = new THREE.ConeGeometry(2.6, 5.2, 16);
      const cloakMat = new THREE.MeshStandardMaterial({ color: 0x090d16, roughness: 0.7 });
      const cloak = new THREE.Mesh(cloakGeo, cloakMat);
      cloak.position.set(0, 1.2, -2.2);
      reaperGroup.add(cloak);

      // Glowing Crimson Reaper Eyes
      for (const ex of [-0.32, 0.32]) {
        const eye = new THREE.Mesh(
          new THREE.SphereGeometry(0.14 + kick * 0.06, 12, 12),
          new THREE.MeshBasicMaterial({ color: 0xf43f5e })
        );
        eye.position.set(ex, 2.55, -1.2);
        reaperGroup.add(eye);
      }
      scene.add(reaperGroup);

      // Expanding 3D Acoustic Cough Shockwave Torus Rings in Shot 4
      if (shotId === 4) {
        for (let r = 0; r < 4; r++) {
          const rad = ((t * 4.5 + r * 1.4) % 5.5) + 0.6;
          const torus = new THREE.Mesh(
            new THREE.TorusGeometry(rad, 0.06, 12, 48),
            new THREE.MeshBasicMaterial({ color: 0xf43f5e })
          );
          torus.position.set(0, 0.2, 1.0);
          scene.add(torus);
        }
      }

      camera.position.set(Math.sin(t * 1.1) * 0.8, 0.8, 5.6);
      camera.lookAt(0, 0.6, 0);
    } else if (shotId === 5) {
      // Shot 5 ("I SURVIVED"): Levitating Hero with Colossal 3D Golden Phoenix Wings!
      const hero = buildCharacterMesh(0x1e1b4b, 0.95, false, true);
      hero.position.set(0, -0.1 + kick * 0.3, 0.5);
      scene.add(hero);

      // 3D Feathered Golden Phoenix Wings
      const wingGroup = new THREE.Group();
      const featherMat = new THREE.MeshBasicMaterial({ color: 0xfde047 });
      for (const side of [-1, 1]) {
        for (let f = 0; f < 10; f++) {
          const fGeo = new THREE.BoxGeometry(1.8 + f * 0.25, 0.22, 0.12);
          const feather = new THREE.Mesh(fGeo, featherMat);
          const ang = (f * 0.14 - 0.35 + Math.sin(t * 12) * 0.18) * side;
          feather.position.set(side * (1.2 + f * 0.32), 0.8 + f * 0.18, -0.4);
          feather.rotation.z = ang;
          wingGroup.add(feather);
        }
      }
      scene.add(wingGroup);

      camera.position.set(0, 0.6, 5.8 - kick * 0.6);
      camera.lookAt(0, 0.6, 0);
    } else {
      // Shot 6 & 7: Scientist Hero Running Down 3D Neon Highway + Twin 3D Gaussian Ribbons!
      const runner = buildCharacterMesh(0xf8fafc, 0.55, shotId === 7, false);
      runner.position.set(0, -0.5 + Math.abs(Math.sin(t * 12.532)) * 0.28, 1.4);
      scene.add(runner);

      // Twin 3D Glowing Randomization Orbs / Gaussian Arches
      const orb1 = new THREE.Mesh(
        new THREE.SphereGeometry(0.68 + kick * 0.22, 24, 24),
        new THREE.MeshBasicMaterial({ color: 0x10b981, wireframe: true })
      );
      orb1.position.set(-2.4, 1.1 + Math.sin(t * 4) * 0.25, 0.2);
      const orb2 = new THREE.Mesh(
        new THREE.SphereGeometry(0.68 + kick * 0.22, 24, 24),
        new THREE.MeshBasicMaterial({ color: 0x38bdf8, wireframe: true })
      );
      orb2.position.set(2.4, 1.1 + Math.cos(t * 4) * 0.25, 0.2);
      scene.add(orb1, orb2);

      // 3D Neon Grid Floor
      const grid = new THREE.GridHelper(40, 40, 0x10b981, 0x0284c7);
      grid.position.set(0, -2.2, - ((t * 12) % 2));
      scene.add(grid);

      camera.position.set(Math.sin(t * 1.4) * 1.2, 0.85, 6.2 - kick * 0.5);
      camera.lookAt(0, 0.4, 0);
    }

    renderer.render(scene, camera);
    return () => {
      renderer.dispose();
    };
  }, [frame, fps, kick, snare, shotId, t]);

  return (
    <AbsoluteFill style={{ backgroundColor: "#040814" }}>
      <canvas ref={canvasRef} width={1920} height={1080} style={{ width: "100%", height: "100%" }} />

      {/* Diegetic Music-Video Typography (NO HUD Bars or Boxes!) */}
      {shotId === 5 ? (
        <div
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            bottom: 90 + kick * 18,
            textAlign: "center",
            fontSize: 128,
            fontWeight: 900,
            color: "#fef08a",
            textShadow: "0 8px 32px rgba(0,0,0,0.95), 0 0 28px #f59e0b",
            letterSpacing: 10,
          }}
        >
          I SURVIVED.
        </div>
      ) : (
        activeLyric && (
          <div
            style={{
              position: "absolute",
              left: 120,
              right: 120,
              bottom: 64 + kick * 10,
              textAlign: "center",
              fontSize: 52,
              fontWeight: 900,
              color: "#ffffff",
              textShadow: "0 6px 24px rgba(0,0,0,0.95), 0 0 18px rgba(16,185,129,0.65)",
              letterSpacing: 1.5,
            }}
          >
            {activeLyric}
          </div>
        )
      )}
    </AbsoluteFill>
  );
};
