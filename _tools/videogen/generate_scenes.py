"""Generate per-scene video clips and assemble the final silent video (AGENTS.md Phase 4,
Step 4).

For each scene in scenes.json, calls Wan 2.2 FLF2V (fp8da-aoti preview build) with (start
keyframe, end keyframe, motion prompt) to produce a silent clip whose first/last frames
match its neighbors exactly (both scenes share the same keyframe image at their shared
boundary). Since every keyframe already exists on disk before this script runs (Step 3 is
complete and the user has validated the full set), each scene's clip generation is
independent of every other scene — they're generated concurrently via a thread pool
(`--workers`, default 4). Concatenation (which must be strictly in order) only happens after
all clips are done: via FFmpeg, reconciling the total length against the real audio duration
(freeze the last frame if short, trim if long), and scaling to 1920x1080 if needed.

**Switched 2026-07-31 to `r3gm/wan2-2-fp8da-aoti-preview-2c`** (from
`multimodalart/wan-2-2-first-last-frame`), per explicit user instruction with a real, tested
call signature supplied directly (not independently re-probed by the agent this time — take
the signature below as user-verified, but still worth a fresh `--probe-api` check if this
Space ever starts erroring, same discipline as every other model swap this project has made).
Real gain: **duration ceiling is now 10.0s** (up from 5.1s) — this roughly halves the number
of scenes/keyframes a track needs at the same chunk size, though `scenes.json` files already
planned at the old 5.1s ceiling are not retroactively re-chunked by this change alone (re-run
`plan_scenes.py` with a larger `--chunk-seconds` to actually take advantage of it). Frame rate
is fixed at 32fps per explicit instruction (`frame_multiplier="32"`), up from the old
Space's fixed 16fps.

Redesigned 2026-07-29 for the per-action human-gated flow: unlike Step 3's keyframes
(sequential, one halt per keyframe), clips here are independent, so Step 4 gets ONE halt
before the whole batch — run with `--spec-only` first to print every clip's full spec
(start/end keyframe, motion prompt, duration, model settings) and the aggregate estimated
ZeroGPU cost with no API call, show that to the user, and only run for real after
go-ahead. The motion prompt is now each scene's own `transition_action` (what happens
BETWEEN the two keyframes, authored in Step 2) — not the destination keyframe's static
visual-composition prompt, which is what this script used before.

This script's output is the *silent* video only. Muxing it with the track's .wav (Pipeline
A lossless + Pipeline B 320kbps, with the standard metadata block) is the existing,
unchanged Phase 4 FFmpeg step documented in AGENTS.md/CLAUDE.md — this tool does not
duplicate that step.

Before the first real run against a track, confirm the Space's current API signature:
    python generate_scenes.py --probe-api
(see generate_keyframes.py's docstring for why this matters).

Usage:
  python generate_scenes.py --scenes "path/_video_gen/scenes.json" \
      --keyframes-dir "path/_video_gen/keyframes" \
      --out "path/_video_gen/silent_video.mp4" \
      --spec-only                      # print the full batch spec, no API calls
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # _tools/ (shared hf_client.py)
from hf_client import call_inference_provider, call_zerogpu_space, load_hf_token, resolve_or_stop

ZEROGPU_SPACE = "r3gm/wan2-2-fp8da-aoti-preview-2c"
INFERENCE_MODEL_ID = "Wan-AI/Wan2.1-FLF2V-14B-720P-diffusers"
API_NAME = "/generate_video"
# Real signature (user-supplied, tested 2026-07-31):
#   predict(input_image, last_image, prompt, steps, negative_prompt, duration_seconds,
#           guidance_scale, guidance_scale_2, seed, randomize_seed, quality, scheduler,
#           flow_shift, frame_multiplier, safe_mode, video_component, api_name="/generate_video")
# `last_image` is optional on this Space (plain I2V if omitted) — always supplied here since
# genuine two-image FLF2V is the hard requirement this pipeline's chained-scene design
# depends on. Duration ceiling confirmed 10.0s (vs. the old Space's 5.1s).
MIN_DURATION, MAX_DURATION = 0.5, 10.0
STEPS = 6
QUALITY = 6
SCHEDULER = "UniPCMultistep"
FLOW_SHIFT = 3
FRAME_MULTIPLIER = 32  # fps, per explicit instruction (was fixed 16fps on the old Space) —
# must be an int matching the Space's dropdown choices [16, 32, 64, 128]; a string "32" fails
# gradio_client's strict choice-membership check even though 32 is a valid value (found 2026-07-31).
SAFE_MODE = True
# Unlike FLUX.1 Krea-dev (no negative-prompt slot at all), Wan 2.2 FLF2V does support one —
# this is the real enforcement lever for the video step of the Faceless Images rule, second
# layer of defense beyond the keyframes themselves already being faceless. Kept as our own
# English-language list (not the Space's own Chinese-language default) since this is our
# actual faceless-enforcement mechanism, not just a generic quality negative-prompt.
DEFAULT_NEGATIVE_PROMPT = (
    "human face, human faces, person, people, portrait, close-up of a face, "
    "blurry, low quality, static, distorted, deformed limbs, extra fingers, "
    "malformed hands, ugly, disfigured, cluttered background, overexposed"
)
TARGET_W, TARGET_H = 1920, 1080


def probe_api() -> int:
    from gradio_client import Client

    Client(ZEROGPU_SPACE).view_api()
    return 0


def _normalize_resolution(path: Path) -> None:
    """Rescale a clip to TARGET_W x TARGET_H in place if it isn't already, so real Wan
    clips (whatever resolution the Space actually returns) and static hard-cut clips
    (generated directly at the target) concatenate cleanly — the concat demuxer assumes
    uniform stream parameters across segments, and mixing resolutions there is a real
    correctness risk, not just a cosmetic one (found 2026-07-31 while adding hard-cut
    support)."""
    w, h = get_resolution(path)
    if (w, h) == (TARGET_W, TARGET_H):
        return
    tmp = path.with_suffix(".normalize_tmp.mp4")
    run(["ffmpeg", "-y", "-i", str(path), "-vf", f"scale={TARGET_W}:{TARGET_H}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", str(tmp)])
    tmp.replace(path)


def generate_hard_cut_clip(end_kf: Path, target_seconds: float, out_path: Path) -> None:
    """A section-boundary clip whose end keyframe is `fresh` (Approach A, music-video-
    director skill Section 3): a plain FFmpeg edit cut, not a Wan generation call — no GPU
    spend. Holds the NEW section's fresh tableau statically for the scene's real screen
    time, so the cut lands immediately on the new scene rather than lingering on the old
    one, then the section's first real clip continues from this same keyframe."""
    duration = max(target_seconds, 0.1)
    run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(end_kf), "-t", f"{duration:.3f}",
        "-r", str(FRAME_MULTIPLIER), "-vf", f"scale={TARGET_W}:{TARGET_H}",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(out_path),
    ])


def generate_one_clip(start_kf: Path, end_kf: Path, prompt: str, target_seconds: float,
                       out_path: Path, token: str, allow_paid_fallback: bool = False) -> None:
    duration = max(MIN_DURATION, min(target_seconds, MAX_DURATION))

    def zerogpu_call():
        from gradio_client import handle_file

        result = call_zerogpu_space(
            ZEROGPU_SPACE, API_NAME,
            token=token,
            input_image=handle_file(str(start_kf)),
            last_image=handle_file(str(end_kf)),
            prompt=prompt,
            steps=STEPS,
            negative_prompt=DEFAULT_NEGATIVE_PROMPT,
            duration_seconds=duration,
            guidance_scale=1,
            guidance_scale_2=1,
            seed=42,
            randomize_seed=True,
            quality=QUALITY,
            scheduler=SCHEDULER,
            flow_shift=FLOW_SHIFT,
            frame_multiplier=FRAME_MULTIPLIER,
            safe_mode=SAFE_MODE,
            video_component=True,
        )
        video_out = result[0] if isinstance(result, (list, tuple)) else result
        return video_out["path"] if isinstance(video_out, dict) else video_out

    def inference_call():
        return call_inference_provider(
            INFERENCE_MODEL_ID, token,
            json={
                "inputs": prompt,
                "first_frame": start_kf.read_bytes(),
                "last_frame": end_kf.read_bytes(),
                "duration_seconds": duration,
            },
        )

    result = resolve_or_stop(zerogpu_call, inference_call, context=f"scene clip {out_path.name}",
                              allow_paid_fallback=allow_paid_fallback)
    if isinstance(result, (str, Path)):
        # shutil.move (not Path.replace/os.replace) — Gradio's temp download and this repo
        # can be on different drives on Windows, and rename()/replace() can't cross drives.
        import shutil
        if Path(result).exists():
            shutil.move(str(result), str(out_path))
        else:
            out_path.write_bytes(Path(result).read_bytes())
    else:
        out_path.write_bytes(result)
    _normalize_resolution(out_path)


def motion_prompt_for(scene: dict) -> str:
    """Step 4's motion prompt is the scene's own transition_action (what happens BETWEEN
    the two keyframes, authored in Step 2) — not the destination keyframe's static
    composition prompt. Falls back to beat_text with a warning if a scene predates this
    field (e.g. an older scenes.json), matching plan_scenes.py's own fallback style."""
    action = scene.get("transition_action")
    if action:
        return action
    print(
        f"[videogen] Warning: scene {scene['index']} has no transition_action — falling "
        "back to raw beat_text as the motion prompt. Re-run plan_scenes.py with "
        "--scene-actions to fix this.",
        file=sys.stderr,
    )
    return scene["beat_text"]


def print_batch_spec(scenes: list[dict], keyframes_dir: Path, plan: dict) -> None:
    """Step 4's single halt content: every clip's full spec plus the aggregate estimated
    ZeroGPU cost, with no API call made."""
    model = plan.get("chosen_video_model", "wan-2.2-flf2v")
    print(f"[videogen] --- Video batch spec ({len(scenes)} clips, Step 4 halt — review "
          f"before go-ahead) ---")
    print(f"  Space:              {ZEROGPU_SPACE}  (api_name={API_NAME})")
    print(f"  Model:              {model}")
    print(f"  Steps / quality:    {STEPS} / {QUALITY}")
    print(f"  Scheduler:          {SCHEDULER}  (flow_shift={FLOW_SHIFT})")
    print(f"  Frame rate:         {FRAME_MULTIPLIER} fps")
    print(f"  Negative prompt:    {DEFAULT_NEGATIVE_PROMPT}")
    print(f"  Target resolution:  {TARGET_W}x{TARGET_H}")
    total_seconds = 0.0
    hard_cut_count = 0
    billable_count = 0
    for scene in scenes:
        i = scene["index"]
        duration = max(MIN_DURATION, min(scene["target_seconds"], MAX_DURATION))
        total_seconds += duration
        if scene.get("hard_cut"):
            hard_cut_count += 1
            print(f"  Clip {i:03d}: keyframe_{i:02d}.png -> keyframe_{i + 1:02d}.png, "
                  f"{duration:.2f}s  [HARD CUT — static hold of keyframe_{i + 1:02d}.png, "
                  f"$0, no GPU call]")
        else:
            billable_count += 1
            print(f"  Clip {i:03d}: keyframe_{i:02d}.png -> keyframe_{i + 1:02d}.png, "
                  f"{duration:.2f}s")
            print(f"    motion prompt: {motion_prompt_for(scene)}")
    cost = plan.get("cost_estimate", {})
    zerogpu_max = cost.get("video_zerogpu_seconds_max")
    print(f"  Total clip duration:      {total_seconds:.1f}s "
          f"({billable_count} generated, {hard_cut_count} hard-cut static holds)")
    if zerogpu_max is not None:
        print(f"  Estimated max ZeroGPU:    {zerogpu_max}s "
              f"(~{cost.get('estimated_pro_quota_days', '?')} PRO-quota days for the "
              f"whole track, video + keyframes combined; hard-cut clips already excluded)")


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True, capture_output=True, text=True)


def get_duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(out.stdout.strip())


def get_resolution(path: Path) -> tuple[int, int]:
    out = subprocess.run(
        ["ffprobe", "-v", "quiet", "-select_streams", "v:0", "-show_entries",
         "stream=width,height", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    w, h = out.stdout.strip().split(",")
    return int(w), int(h)


def concat_and_reconcile(clip_paths: list[Path], target_duration: float, out_path: Path) -> None:
    list_file = out_path.parent / "_concat_list.txt"
    # ffmpeg's concat demuxer parses `file '...'` as a single-quoted string; a literal
    # apostrophe in the path (e.g. "Gambler's Proof") ends the quote early and truncates
    # the path. Escape it the same way the concat demuxer's own docs prescribe: '\''.
    escaped_paths = (str(p.resolve()).replace("'", "'\\''") for p in clip_paths)
    list_file.write_text(
        "\n".join(f"file '{p}'" for p in escaped_paths), encoding="utf-8",
    )
    concatenated = out_path.parent / "_concatenated_raw.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
         "-c:v", "libx264", "-pix_fmt", "yuv420p", str(concatenated)])

    actual_duration = get_duration(concatenated)
    diff = target_duration - actual_duration
    w, h = get_resolution(concatenated)
    needs_scale = (w, h) != (TARGET_W, TARGET_H)
    scale_filter = f"scale={TARGET_W}:{TARGET_H}" if needs_scale else None

    if diff > 0.05:  # silent video is short: freeze the last frame to fill the gap
        pad_filter = f"tpad=stop_mode=clone:stop_duration={diff:.3f}"
        vf = f"{pad_filter},{scale_filter}" if scale_filter else pad_filter
        run(["ffmpeg", "-y", "-i", str(concatenated), "-vf", vf, str(out_path)])
    elif diff < -0.05:  # silent video is long: trim to match
        vf_args = ["-vf", scale_filter] if scale_filter else []
        run(["ffmpeg", "-y", "-i", str(concatenated), "-t", f"{target_duration:.3f}",
             *vf_args, str(out_path)])
    elif scale_filter:
        run(["ffmpeg", "-y", "-i", str(concatenated), "-vf", scale_filter, str(out_path)])
    else:
        concatenated.replace(out_path)

    list_file.unlink(missing_ok=True)
    if concatenated.exists():
        concatenated.unlink()


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate scene clips and assemble the silent video.")
    ap.add_argument("--scenes", type=Path)
    ap.add_argument("--keyframes-dir", type=Path)
    ap.add_argument("--out", type=Path, help="Final silent video path (1920x1080, matches audio length)")
    ap.add_argument("--workers", type=int, default=4,
                     help="Scene clips to generate concurrently — they're independent (default 4).")
    ap.add_argument("--force", action="store_true",
                     help="Regenerate every scene clip even if its .mp4 already exists (default: "
                          "resume by skipping ones already on disk).")
    ap.add_argument("--limit", type=int,
                     help="Only generate the first N scenes and stop (no concat/final video) — "
                          "for testing the pipeline against a real API call before committing "
                          "the full track's quota.")
    ap.add_argument("--spec-only", action="store_true",
                     help="Print the full batch spec (every clip's keyframes, motion prompt, "
                          "duration, model settings) and the aggregate estimated ZeroGPU cost, "
                          "then exit — no API calls. This is Step 4's single halt, shown once "
                          "before the whole parallel batch runs for real.")
    ap.add_argument("--allow-paid-fallback", action="store_true",
                     help="Permit spending paid Inference Providers credit once ZeroGPU quota is "
                          "exhausted (default: off — stop and ask instead of risking a spend).")
    ap.add_argument("--probe-api", action="store_true")
    args = ap.parse_args()

    if args.probe_api:
        return probe_api()

    if not (args.scenes and args.keyframes_dir and args.out):
        sys.exit("[videogen] --scenes, --keyframes-dir, and --out are required (or pass --probe-api).")
    if not args.scenes.exists():
        sys.exit(f"[videogen] scenes.json not found: {args.scenes}")

    plan = json.loads(args.scenes.read_text(encoding="utf-8"))
    all_scenes = plan["scenes"]
    scenes = all_scenes[:args.limit] if args.limit else all_scenes

    if args.spec_only:
        print_batch_spec(scenes, args.keyframes_dir, plan)
        return 0

    token = load_hf_token()
    clips_dir = args.out.parent / "clips"
    clips_dir.mkdir(parents=True, exist_ok=True)

    def clip_path(i: int) -> Path:
        return clips_dir / f"scene_{i:03d}.mp4"

    to_generate = scenes if args.force else [s for s in scenes if not clip_path(s["index"]).exists()]
    skipped = len(scenes) - len(to_generate)
    if skipped:
        print(f"[videogen] resuming: {skipped} scene clip(s) already on disk, skipping.")

    def task(scene: dict) -> tuple[int, Path]:
        i = scene["index"]
        end_kf = args.keyframes_dir / f"keyframe_{i + 1:02d}.png"
        out_path = clip_path(i)
        if scene.get("hard_cut"):
            generate_hard_cut_clip(end_kf, scene["target_seconds"], out_path)
            return i, out_path
        start_kf = args.keyframes_dir / f"keyframe_{i:02d}.png"
        prompt = motion_prompt_for(scene)
        generate_one_clip(start_kf, end_kf, prompt, scene["target_seconds"], out_path, token,
                           args.allow_paid_fallback)
        return i, out_path

    clip_paths_by_index: dict[int, Path] = {s["index"]: clip_path(s["index"]) for s in scenes
                                             if clip_path(s["index"]).exists()}
    if to_generate:
        print(f"[videogen] generating {len(to_generate)} scene clips with {args.workers} "
              f"parallel workers...")
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = [pool.submit(task, scene) for scene in to_generate]
            try:
                for future in concurrent.futures.as_completed(futures):
                    i, out_path = future.result()
                    clip_paths_by_index[i] = out_path
                    print(f"[videogen] wrote scene_{i:03d}.mp4 "
                          f"({len(clip_paths_by_index)}/{len(scenes)})")
            except SystemExit:
                pool.shutdown(wait=False, cancel_futures=True)
                raise

    if args.limit:
        print(f"[videogen] --limit {args.limit}: stopping after test scenes, no concat/final video. "
              f"Inspect {clips_dir} directly.")
        return 0

    clip_paths = [clip_paths_by_index[i] for i in sorted(clip_paths_by_index)]
    print(f"[videogen] concatenating {len(clip_paths)} clips in order and reconciling duration "
          f"to {plan['audio_duration_seconds']}s...")
    concat_and_reconcile(clip_paths, plan["audio_duration_seconds"], args.out)
    print(f"[videogen] wrote silent video: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
