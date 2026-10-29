---
name: video-pipeline-runner
description: CLI execution runbook for running Phase 3 cover art (generate_cover.py) and Phase 4 video generation scripts (analyze_audio.py, plan_scenes.py, generate_keyframes.py, generate_scenes.py) with FFmpeg encoding.
---

# Video Generation Tooling Execution Runbook (video-pipeline-runner)

This skill provides exact CLI commands, arguments, and execution sequences for generating track cover art and continuous AI music videos via Hugging Face and FFmpeg.

## 1. Cover Art & Poster Generation (Phase 4 — 1-Million Dot Pure B&W Standard)

The studio standard for track cover art, streaming album covers, and fine-art posters is the **1-Million Dot Pure Black & White (Monochrome Binary) Engine**, codified in [`.agents/skills/point-cloud-cover-artist/SKILL.md`](file:///e:/Workspace/AI%20Music%20Studio/.agents/skills/point-cloud-cover-artist/SKILL.md).

Tool: `_tools/coverart/generate_point_cloud_cover.py`  
Aesthetic: Strict Pure White (`#FFFFFF`) canvas, Pure Black (`#000000`) dots and typography; zero grayscale, zero tints.

### Standard Commands

#### Generate All Formats (16:9 Landscape 4K, 1:1 Square Album Art, Vertical Poster):
```bash
python _tools\coverart\generate_point_cloud_cover.py --motif [motif_name] --title "[Track Title]" --subtitle "[Subtitle]" --format all --out-dir "[Track Folder]"
```

#### Generate Single 16:9 YouTube Master Cover (4K UHD):
```bash
python _tools\coverart\generate_point_cloud_cover.py --motif [motif_name] --title "[Track Title]" --subtitle "[Subtitle]" --format 16x9 --res 4k --out "[Track Folder]/[Track Name] (V1) - Cover.png"
```

*(Legacy Photorealism Option via FLUX)*:
For historical reference or tracks produced prior to Volume 2 Track 6:
```bash
python _tools\coverart\generate_cover.py --prompt "[Cinematic prompt... no visible faces]" --out "[Track Folder]/[Track Name] (V1) - Cover.png"
```

---

## 2. AI Video Generation Pipeline (Phase 4 — 4-Step Human-Gated Workflow)

Tool Location: `_tools/videogen/`

### Step 1: Model Selection & Cost Verification
Confirm model selections with user:
- Keyframes: `black-forest-labs/FLUX.2-klein-4B` (`/infer` edit-chain)
- Video: `r3gm/wan2-2-fp8da-aoti-preview-2c` (`/generate_video`, 10.0s ceiling, 32fps)

### Step 2: Audio Analysis & Scene Planning
1. **Analyze Audio**:
   ```bash
   cd _tools\videogen
   .venv\Scripts\python.exe analyze_audio.py --lyrics "[Track Folder]/LYRICS.md" --wav "[Track Folder]/[Track Name].wav" --out "[Track Folder]/_video_gen/audio_analysis.json"
   ```
2. **Plan Scenes**:
   ```bash
   .venv\Scripts\python.exe plan_scenes.py --lyrics "[Track Folder]/LYRICS.md" --wav "[Track Folder]/[Track Name].wav" --out "[Track Folder]/_video_gen/scenes.json" --visual-beats "[Track Folder]/_video_gen/visual_beats.json" --scene-actions "[Track Folder]/_video_gen/scene_actions.json" --audio-analysis "[Track Folder]/_video_gen/audio_analysis.json"
   ```

### Step 3: Sequential Edit-Chain Keyframes (Halt before EACH keyframe)
Preview single keyframe N:
```bash
.venv\Scripts\python.exe generate_keyframes.py --scenes "[Track Folder]/_video_gen/scenes.json" --out-dir "[Track Folder]/_video_gen/keyframes" --only-index N --spec-only
```
Generate single keyframe N after user approval:
```bash
.venv\Scripts\python.exe generate_keyframes.py --scenes "[Track Folder]/_video_gen/scenes.json" --out-dir "[Track Folder]/_video_gen/keyframes" --only-index N
```

### Step 4: Parallel Video Clip Generation & Concat
1. **Preview Batch**:
   ```bash
   .venv\Scripts\python.exe generate_scenes.py --scenes "[Track Folder]/_video_gen/scenes.json" --keyframes-dir "[Track Folder]/_video_gen/keyframes" --out "[Track Folder]/_video_gen/silent_video.mp4" --spec-only
   ```
2. **Generate Batch & Concat**:
   ```bash
   .venv\Scripts\python.exe generate_scenes.py --scenes "[Track Folder]/_video_gen/scenes.json" --keyframes-dir "[Track Folder]/_video_gen/keyframes" --out "[Track Folder]/_video_gen/silent_video.mp4" --workers 4
   ```

### Step 5: FFmpeg Muxing (Lossless & 320kbps — Mandatory 1K / 1080p Standard)
All final master video outputs must be 1080p (1920x1080).
```bash
cmd /c "ffmpeg -y -i ""[Track Folder]/_video_gen/silent_video.mp4"" -i ""[Track Folder]/[Track Name].wav"" -map 0:v:0 -map 1:a:0 -c:v libx264 -pix_fmt yuv420p -c:a copy -metadata:g title=""[Track Title]"" -metadata:g artist=""Rishav Saigal"" -metadata:g author=""Rishav Saigal"" -metadata:g copyright=""2026 Rishav Saigal"" -metadata:g genre=""[Genre]"" -metadata:g date=""2026"" -metadata:g encoder=""Rishav Saigal"" ""[Track Folder]/[Track Name] (V1) Video Lossless.mp4"""
```
```bash
cmd /c "ffmpeg -y -i ""[Track Folder]/_video_gen/silent_video.mp4"" -i ""[Track Folder]/[Track Name].wav"" -map 0:v:0 -map 1:a:0 -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 320k -metadata:g title=""[Track Title]"" -metadata:g artist=""Rishav Saigal"" -metadata:g author=""Rishav Saigal"" -metadata:g copyright=""2026 Rishav Saigal"" -metadata:g genre=""[Genre]"" -metadata:g date=""2026"" -metadata:g encoder=""Rishav Saigal"" ""[Track Folder]/[Track Name] (V1) Video 320kbps.mp4"""
```

---

### Step 6: Post-Generation Quality Assurance & Typography Test Criteria (Zero-Overlap Standard)

> [!CRITICAL]
> **Mandatory Verification Gate Before Release:**
> Video production is **never complete upon rendering**. The agent must extract and visually verify video frames from the actual final muxed `.mp4` file across all scenes before releasing or publishing to YouTube.

1. **Automated Frame Extraction Across All Scenes:**
   Extract verification frames from the final video file at representative timestamps:
   ```bash
   cmd /c "ffmpeg -y -ss [timestamp] -i ""[Track Folder]/[Track Name] (Manim Video).mp4"" -vframes 1 ""[Track Folder]/_manim/verify_[scene_id].png"""
   ```
2. **Quality Checklist:**
   - [ ] **Zero Character Collisions:** Inspect critical letter pairs (`se`, `ct`, `is`, `ff`, `ca`, `co`, `rn`) — verify they have clean, natural kerning with zero glyph touching or merging.
   - [ ] **Zero Boundary Overflow:** Verify all bullet points, math equations, and footnotes remain strictly inside card borders with $>0.5$ units of clearance.
   - [ ] **Zero Motion Overlaps:** Check that animation scaling, pulses, or transformations do not collide with adjacent mobjects.
   - [ ] **Audio/Video Sync & Metadata:** Verify audio sync against `audio_timeline.json` and confirm global tags (`title`, `artist`, `copyright`).
