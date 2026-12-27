# Studio Render & Production Reference (`lyrics-to-hyperframes-video`)

> Proven Windows, WebGL2, and QA practices validated with `hyperframes v0.10.58`, Node `v24.19.0`, and FFmpeg `8.1.2` (reusable runtime in `_tools/hyperframes/`).

## 1. Windows Headless Chrome & Render Flags
- On Windows, HyperFrames reads `%LOCALAPPDATA%\hyperframes\warm\token` and opens Chrome's Crashpad named pipe (both outside the sandbox) — run `npx hyperframes check`, `snapshot`, and `render` with `BypassSandbox: true` (`npx hyperframes lint` runs sandboxed).
- In Node.js ESM build scripts on Windows paths containing spaces, always resolve `__dirname` via `fileURLToPath(import.meta.url)` (never `new URL(import.meta.url).pathname`, which leaves `%20` encoded and throws `EPERM`).
- Always pass `--frames-cache-dir` on the workspace drive (`E:`) during long `60 FPS` renders to prevent `C:` temp partition exhaustion:
  ```powershell
  npx hyperframes render --fps 60 --quality high --browser-gpu --page-side-compositing --frames-cache-dir "<E-drive-cache-dir>" --output "<Track Title> (Official Video 1080p60).mp4"
  ```
- **Mandatory Master Post-Mux (320kbps AAC + Global Metadata):** HyperFrames' built-in muxer encodes audio at `~193 kbps` AAC and omits global MP4 tags (which would fail `_tools/qa/audit_volume.py` Pillar 3 `C3.2`/`C3.4`). Always stream-copy the rendered H.264 video (`-c:v copy`) while re-muxing the source master `.wav`/`.mp3` at `320kbps` AAC `48kHz` stereo with global tags and `+faststart`, then transcode the `[Web 320kbps].mp4` distribution copy (`h264_nvenc`, `Main` profile, `9–16 Mbps`, `320kbps` AAC `48kHz`, `-movflags +faststart`):
  ```powershell
  ffmpeg -y -i raw_render.mp4 -i "<master_audio>" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 320k -ar 48000 -ac 2 -movflags +faststart -metadata "title=<Title>" -metadata "artist=Rishav Saigal" -metadata "album=<Album>" -metadata "copyright=2026 Rishav Saigal" "<Track Title> (Official Video 1080p60).mp4"
  ffmpeg -y -i "<Track Title> (Official Video 1080p60).mp4" -c:v h264_nvenc -preset p5 -profile:v main -pix_fmt yuv420p -rc vbr -cq 19 -b:v 12M -maxrate 15M -bufsize 24M -c:a copy -movflags +faststart -map_metadata 0 "<Track Title> (Official Video 1080p60) [Web 320kbps].mp4"
  ```

## 2. Deterministic Contract & Critical WebGL2 Gotchas
1. **Root & Audio Attributes:** Always set `data-composition-id`, `data-start`, `data-duration`, `data-width="1920"`, `data-height="1080"` on the root element and a unique `id` on `<audio>` (`<audio id="main-audio" src="./track.mp3" data-start="0" data-duration="...">`). Never traverse `../` above the project root.
2. **Synchronous Timeline Registration:** Load `gsap.min.js` and pre-baked data (`assets/audio_features.js` / `scenes.js`) synchronously before registering `window.__timelines[compositionId] = gsap.timeline({ paused: true })` — never gate registration behind `await fetch(...)`.
3. **WebGL2 Backbuffer & Barrier:** Create WebGL2 contexts with `{ preserveDrawingBuffer: true, powerPreference: "high-performance" }` and call `gl.finish()` at the end of every GSAP `onUpdate` draw call so headless Chrome captures every pixel cleanly.
4. **Motion Blur Pitfall on WebGL Canvases:** Do **NOT** enable `data-motion-blur="on" data-motion-blur-events="on"` on a composition root containing a full-screen WebGL `<canvas>` updated in `onUpdate` — HyperFrames' filter-tier shutter produces 4–6 stepped onion-skin echoes. Render WebGL canvases crisp single-frame at `60 FPS` instead.
5. **Monotonic Audio-Phase Integrals:** In `assets/audio_features.json` (see `_tools/hyperframes/extract_audio_features.py`), pre-integrate cumulative forward phase curves ($\Phi(t) = \sum (v_0 + k \cdot E_k)\,\Delta t$) alongside 5-band FFT (`sub_bass`, `low_mid`, `vocal_mid`, `high_shimmer`, `flux`) so shaders accelerate on drops without backward time-jumps during `tl.seek(t)`.

## 3. Proven Pure B&W 1-Million-Dot 3D Story Pattern
Reference implementation: `_tools/hyperframes/engine/bw_million_dot_engine.js` (`VERDICT: TOP CLASS (PASS)`):
- Renders `1,000,000` real 3D points via `gl.drawArrays(gl.POINTS, 0, 1000000)` using deterministic 32-bit PCG hashing on `gl_VertexID` (`840k` story sculpture points + `160k` cosmic 3D depth points).
- Drives a true **6-DOF `mat4` perspective camera** (`perspective` + `lookAt` + orbital crane sweeps + barrel-roll banking) and Nolan-style **IMAX `2.39:1 → 16:9`** aspect-ratio expansion on Chorus drops.
- Enforces strict monochrome (`max(|R-G|, |G-B|) == 0`) with controlled per-point additive alpha to keep highlights richly granular.

## 4. Independent Video Director Review & Craft-Gate Hygiene
- Before committing to a full-length `60 FPS` render, capture 12+ scene snapshots (`npx hyperframes snapshot --at <t1,t2,...> --output qa_frames_hf/`) and submit the contact sheets + full-res stills to an independent **Video Director Reviewer** subagent scoring Story Fidelity, 3D Camera Depth, Visual Craft, Typography Legibility, and Overall Cinema Impact — iterating until certified **`TOP CLASS (PASS)`** (`>= 8.5/10` on all 5 pillars).
- **Craft-Gate Hygiene (`npx hyperframes check` → `0 errors, 0 warnings`):**
  - Keep reading typography `>= 32px`, `line-height: 1.25`, and add a protective dual-edge obsidian scrim (`#lyric-scrim`: bottom `0%..44%` for lyrics + subtle top `0%..11%` + dark `text-shadow` for IMAX `16:9` HUD legibility).
  - Apply `overflow: hidden` on `.word-clip` **only** for vertical slide-up shots (`.masked_blade_rise`); keep `overflow: visible` on scale-animated shots (`monumental_center`, `hero_macro_slam`) to prevent horizontal glyph clipping.
  - Stack multi-word `hero_macro_slam` phrases into 2 centered rows (`.hero-lead` + `.hero-climax`) using real `font-size` hierarchy and restrained entrance scale (`<= 1.28`) so words never collide mid-slam.
  - Clamp each word's entrance start to `<= (shot_exit_start - 0.44)` (while staying monotonic) so fast final words hold `>= 0.40s` and eliminate all HyperFrames Craft `line_unread` warnings.
  - Add `data-layout-allow-overflow` on full-bleed `<canvas>` layers, and tag decorative micro-HUDs with `data-layout-ignore`.
  - Note: `npx hyperframes snapshot` auto-appends an end-of-timeline frame (often `#000000` during outro fade); dark-mode chiaroscuro stills are verified via luminous pixel coverage (`arr[:,:,0] > 12`, `1.5%..98%`, skipping the final fade-out frame) in `_tools/qa/audit_volume.py` Pillar 5.
