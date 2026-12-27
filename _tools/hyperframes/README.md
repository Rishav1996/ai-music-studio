# HyperFrames 1M-Dot 3D Story Engine (`_tools/hyperframes/`)

Deterministic WebGL2 + GSAP video composition runtime for [`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes), implementing the [`lyrics-to-hyperframes-video`](../../.agents/skills/lyrics-to-hyperframes-video/SKILL.md) skill.

## Contents

| File | Role |
|---|---|
| `extract_audio_features.py` | Bakes 60fps 5-band FFT (`sub_bass`, `low_mid`, `vocal_mid`, `high_shimmer`, `flux`) and strictly monotonic cumulative phase integrals (`phase_world`, `phase_fast`) into `assets/audio_features.json`. |
| `engine/bw_million_dot_engine.js` | Single-context WebGL2 procedural `gl_VertexID` renderer (`1,000,000` points, 32-bit PCG hash, true 6-DOF `mat4` perspective camera, `u_heroPulse` shockwaves, strict monochrome `R == G == B`). |
| `engine/story_rig.js` | Manifest-driven GSAP 3 timeline (`window.__timelines[compId]`), IMAX `2.39:1 ↔ 16:9` matte choreography, word-duration-normalized typography, and monotonic readability clamping (`0` Craft warnings). |
| `styles/cinema.css` | Craft-gate compliant serif editorial typography, dual-edge protective obsidian scrim, and IMAX scope mattes. |
| `verify_qa_stills.py` | Pixel-level verification of `qa_frames_hf/*.png` (`1920×1080`, `max_chroma_diff == 0`, luminous pixel coverage `1.5%..98%`) + optional contact sheet builder. |

## Quickstart

```bash
# 1. Install HyperFrames & GSAP
cd _tools/hyperframes
npm install

# 2. Extract 60fps monotonic audio telemetry
python extract_audio_features.py "<track.mp3>" "<composition>/assets/audio_features.json" <duration_sec> 60

# 3. Validate, preview & render (from your track's hyperframes/ folder)
npx hyperframes lint
npx hyperframes check --no-cache
npx hyperframes snapshot --at 8,18.5,49,75,135,166.5 --output ../qa_frames_hf
npx hyperframes render --fps 60 --quality high --browser-gpu --page-side-compositing --output raw_render_1080p60.mp4
```

See [`.agents/skills/lyrics-to-hyperframes-video/references/studio-render-guide.md`](../../.agents/skills/lyrics-to-hyperframes-video/references/studio-render-guide.md) for the mandatory FFmpeg `320kbps` AAC + global metadata post-mux and `[Web 320kbps].mp4` transcode commands.
