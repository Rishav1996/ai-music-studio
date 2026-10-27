"""Generate a 16:9 cover-art PNG for an Algorhythm Chronicles track via Hugging Face.

Reusable across all tracks. Reads the prompt from a file (or --prompt), calls FLUX.1 [dev]
(text-to-image; same vendor/family as the FLUX.1 Kontext model used for video keyframes in
_tools/videogen/, so cover art and every downstream keyframe stay stylistically
compatible), then center-crops + scales the result to exactly 1920x1080 (AGENTS.md Phase 3)
so YouTube never classifies the video as a Short.

Access order (per AGENTS.md Phase 3, same rule as Phase 4): the agent tries the Hugging
Face MCP first, in-conversation; this script is the fallback — a free ZeroGPU Space call,
then one paid Inference Providers call, then stop (see _tools/hf_client.py). It never
silently degrades to a lower-quality result on its own.

FLUX.1 [dev] is released under Black Forest Labs' non-commercial license; the user has
explicitly accepted that exposure for this monetized channel in favor of quality (see
CHANGELOG.md). Switching to the Apache-2.0 FLUX.1-schnell tier is a documented option if
that decision ever changes.

The token is read from the HUGGING_FACE_TOKEN env var, else HUGGING_FACE_TOKEN.txt or
.env at the repo root. The key is never printed.

Usage:
  python generate_cover.py --prompt-file prompts/the-night-of-fire.txt \
      --out "E:\\...\\05 - The Night of Fire\\The Night of Fire (V1) - Cover.png"
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # _tools/ (shared hf_client.py)
from hf_client import (
    TARGET_H, TARGET_W, call_inference_provider, call_zerogpu_space, crop_to_16x9,
    load_hf_token, resolve_or_stop,
)

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent  # _tools/coverart -> _tools -> repo root
ZEROGPU_SPACE = "black-forest-labs/FLUX.2-klein-4B"
INFERENCE_MODEL_ID = "black-forest-labs/FLUX.2-klein-4B"
API_NAME = "/infer"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def probe_api() -> int:
    from gradio_client import Client

    Client(ZEROGPU_SPACE).view_api()
    return 0


def generate_image(prompt: str, size: str, model: str, allow_paid_fallback: bool = False) -> bytes:
    token = load_hf_token()
    width, height = 1024, 576

    def zerogpu_call():
        result = call_zerogpu_space(
            ZEROGPU_SPACE, API_NAME, prompt, [], "Distilled (4 steps)", 0, True, width, height, 4, 1.0, False,
            token=token,
        )
        image_out = result[0] if isinstance(result, (list, tuple)) else result
        path = image_out["path"] if isinstance(image_out, dict) else image_out
        return Path(path).read_bytes()

    def inference_call():
        return call_inference_provider(
            model, token,
            json={"inputs": prompt, "parameters": {"width": width, "height": height}},
        )

    return resolve_or_stop(zerogpu_call, inference_call, context="cover art",
                            allow_paid_fallback=allow_paid_fallback)


def to_16x9(raw: bytes, out_path: Path) -> None:
    """Center-crop to 16:9 and scale to 1920x1080 (AGENTS.md Phase 3 logic)."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(crop_to_16x9(raw))


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate a 16:9 track cover via Hugging Face (FLUX.1 [dev]).")
    src = ap.add_mutually_exclusive_group(required=False)
    src.add_argument("--prompt-file", type=Path, help="Path to a text file with the art prompt.")
    src.add_argument("--prompt", type=str, help="Inline art prompt.")
    ap.add_argument("--out", type=Path, help="Output PNG path (final 1920x1080).")
    ap.add_argument("--size", default="1K", help="Base square resolution before 16:9 crop (default 1K).")
    ap.add_argument("--model", default=INFERENCE_MODEL_ID,
                    help=f"Image model id (default {INFERENCE_MODEL_ID}).")
    ap.add_argument("--allow-paid-fallback", action="store_true",
                     help="Permit spending paid Inference Providers credit once ZeroGPU quota is "
                          "exhausted (default: off — stop and ask instead of risking a spend).")
    ap.add_argument("--probe-api", action="store_true",
                     help="Print the Space's current API signature and exit (no generation).")
    args = ap.parse_args()

    if args.probe_api:
        return probe_api()

    if not args.out or not (args.prompt_file or args.prompt):
        sys.exit("[coverart] --out and one of --prompt-file/--prompt are required (or pass --probe-api).")

    prompt = (args.prompt_file.read_text(encoding="utf-8").strip()
              if args.prompt_file else args.prompt.strip())
    if not prompt:
        sys.exit("[coverart] Empty prompt.")

    print(f"[coverart] model={args.model} size={args.size}; generating via Hugging Face...")
    raw = generate_image(prompt, args.size, args.model, args.allow_paid_fallback)
    to_16x9(raw, args.out)
    print(f"[coverart] wrote {args.out}  ({TARGET_W}x{TARGET_H})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
