"""Shared Hugging Face access layer, used by both _tools/coverart/ and _tools/videogen/.

Access order (per AGENTS.md Phase 3 & 4): the *agent* tries the Hugging Face MCP
(`mcp__claude_ai_Hugging_Face__*`) first, in-conversation, before ever invoking these
scripts — an MCP tool call is only reachable from the orchestrating agent, not from a
plain Python subprocess, so it is not and cannot be reimplemented here. This module is the
**script fallback**: a free ZeroGPU Space call via `gradio_client`, then (if the Space
reports its ZeroGPU quota is exhausted) one paid Inference Providers call via
`huggingface_hub.InferenceClient`. If both fail, the process exits with a clear message
instead of silently degrading — per the confirmed "stop and wait" rule, this tool never
silently falls back to a lesser method on its own.

The token is read from the HUGGING_FACE_TOKEN env var, else HUGGING_FACE_TOKEN.txt or
.env at the repo root (mirrors GEMINI_API_KEY's old loading pattern). Never printed.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent  # _tools/ -> repo root

# Quota/rate-limit error text seen from ZeroGPU Spaces and HF's serverless gateway.
# Space-side ZeroGPU quota errors and paid Inference Providers 402s both surface as
# plain exceptions from gradio_client/huggingface_hub; we match on message content
# since neither library exposes a single stable exception type for this across providers.
# These mean "your allotment is actually used up" — not retryable, go to paid fallback.
_QUOTA_MARKERS = (
    "quota",
    "gpu task aborted",
    "zerogpu",
    "exceeded your monthly included credits",
    "payment required",
    "402",
    "runtime_error",
    "invalid state",
)


# Transient "the shared GPU pool is busy right now" errors — distinct from quota
# exhaustion. These ARE retryable: the same request will likely succeed a minute later,
# since it's about instantaneous GPU availability, not your account's allotment.
_TRANSIENT_MARKERS = (
    "no gpu", "gpu is busy", "gpu unavailable", "no zerogpu worker",
    "temporarily unavailable", "timeout", "timed out", "connection reset",
    "connection aborted", "503", "502", "504", "too many requests", "429",
    "queue is full", "internal server error", "500",
)

DEFAULT_MAX_RETRIES = 3
DEFAULT_BACKOFF_SECONDS = 15.0  # doubles each retry: 15s, 30s, 60s


class BudgetExhausted(RuntimeError):
    """Raised when both the free ZeroGPU path and the paid fallback are unavailable."""


def load_hf_token() -> str:
    import os

    token = os.environ.get("HUGGING_FACE_TOKEN", "").strip()
    if token:
        return token
    token_file = REPO_ROOT / "HUGGING_FACE_TOKEN.txt"
    if token_file.exists():
        return token_file.read_text(encoding="utf-8").strip()
    # Also accept a .env file at the repo root (HUGGING_FACE_TOKEN=...), since that's
    # where the user actually keeps it for this project.
    env_file = REPO_ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("HUGGING_FACE_TOKEN="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit(
        "[videogen] No Hugging Face token: set HUGGING_FACE_TOKEN, add "
        "HUGGING_FACE_TOKEN.txt at the repo root, or add HUGGING_FACE_TOKEN=... to .env."
    )


TARGET_W, TARGET_H = 1920, 1080


def crop_to_16x9(raw: bytes) -> bytes:
    """Center-crop to 16:9 and scale to 1920x1080, returned as PNG bytes.

    Shared by cover art and every keyframe so all of them — including the cover art,
    which starts life at 1920x1080, and keyframes, which FLUX generates square — end up
    pixel-identical in size before reaching the video model. Wan 2.2 FLF2V derives its
    output resolution from the input images; feeding it mismatched keyframe sizes (e.g.
    keyframe 0 at 1920x1080, keyframe 1 at 1024x1024) produces a different output
    resolution per scene, which then can't be concatenated cleanly. Discovered 2026-07-29
    on *The Gambler's Proof*'s first real scene-video test.
    """
    import io

    from PIL import Image

    img = Image.open(io.BytesIO(raw)).convert("RGB")
    w, h = img.size
    target_h_for_w = int(w * TARGET_H / TARGET_W)
    if target_h_for_w <= h:
        top = (h - target_h_for_w) // 2
        cropped = img.crop((0, top, w, top + target_h_for_w))
    else:  # image is taller-than-wide relative to 16:9; crop width instead
        target_w_for_h = int(h * TARGET_W / TARGET_H)
        left = (w - target_w_for_h) // 2
        cropped = img.crop((left, 0, left + target_w_for_h, h))
    final = cropped.resize((TARGET_W, TARGET_H), Image.Resampling.LANCZOS)
    out = io.BytesIO()
    final.save(out, "PNG")
    return out.getvalue()


def _looks_like_quota_error(exc: Exception) -> bool:
    text = str(exc).lower()
    return any(marker in text for marker in _QUOTA_MARKERS)


def _looks_like_transient_error(exc: Exception) -> bool:
    text = str(exc).lower()
    return any(marker in text for marker in _TRANSIENT_MARKERS)


def call_zerogpu_space(space_id: str, api_name: str, *args: Any, token: str, **kwargs: Any) -> Any:
    """Call a public ZeroGPU Space's named endpoint via gradio_client.

    Accepts both positional args and keyword args (some Spaces' real signatures are long
    enough — e.g. Wan2.2's fp8da-aoti preview, 16 named params — that positional-only calling
    is error-prone; call with kwargs matching the Space's own param names for those).

    Raises BudgetExhausted if the Space itself reports the ZeroGPU quota is used up,
    so callers can try the paid fallback next.
    """
    from gradio_client import Client

    client = Client(space_id, token=token)
    try:
        return client.predict(*args, **kwargs, api_name=api_name)
    except Exception as e:  # noqa: BLE001 - only re-raise as BudgetExhausted when quota-shaped
        if _looks_like_quota_error(e):
            raise BudgetExhausted(f"{space_id} ZeroGPU quota exhausted: {e}") from e
        raise


def call_inference_provider(model_id: str, token: str, **kwargs: Any) -> Any:
    """Paid Inference Providers fallback. Only reached after the ZeroGPU path is exhausted.

    Not every model used here is guaranteed to be routed through Inference Providers —
    callers should treat a failure here as final and stop (see `resolve_or_stop`).
    """
    from huggingface_hub import InferenceClient

    client = InferenceClient(model=model_id, token=token)
    return client.post(**kwargs)  # generic passthrough; caller shapes kwargs per model


def resolve_or_stop(zerogpu_call, inference_call, context: str,
                     max_retries: int = DEFAULT_MAX_RETRIES,
                     backoff_seconds: float = DEFAULT_BACKOFF_SECONDS,
                     allow_paid_fallback: bool = False):
    """Run zerogpu_call(), retrying with exponential backoff on transient "GPU busy right
    now" errors (distinct from quota exhaustion — see _TRANSIENT_MARKERS). On
    BudgetExhausted (quota genuinely used up, or retries exhausted): if
    `allow_paid_fallback` is True, try inference_call() and stop only if that also fails;
    if False (the default), stop immediately without spending anything on paid Inference
    Providers. Paid fallback is opt-in, not automatic — a client-side script has no way to
    know or cap the real dollar cost of a paid call, so the only way to guarantee a spend
    limit is to not spend by default and require the caller to explicitly ask for it. A
    non-transient, non-quota exception (a real bug/bad input) propagates immediately
    without retrying.

    `zerogpu_call` and `inference_call` are zero-arg callables (close over their real
    args at the call site).
    """
    attempt = 0
    while True:
        try:
            return zerogpu_call()
        except BudgetExhausted as e:
            if not allow_paid_fallback:
                sys.exit(
                    f"[videogen] ZeroGPU quota exhausted for {context}: {e}. Paid Inference "
                    "Providers fallback is disabled by default (pass allow_paid_fallback=True "
                    "/ --allow-paid-fallback to enable it, at your own cost risk). Per policy "
                    "this tool stops here rather than spending money without explicit "
                    "permission — wait for the daily ZeroGPU quota to reset, or re-run with "
                    "paid fallback explicitly enabled."
                )
            print(f"[videogen] {e} — trying paid Inference Providers fallback for {context}.")
            break
        except Exception as e:  # noqa: BLE001
            if _looks_like_transient_error(e) and attempt < max_retries:
                wait = backoff_seconds * (2 ** attempt)
                attempt += 1
                print(
                    f"[videogen] Transient GPU-availability error for {context} "
                    f"(attempt {attempt}/{max_retries}): {e}. Retrying in {wait:.0f}s..."
                )
                time.sleep(wait)
                continue
            raise

    try:
        return inference_call()
    except Exception as e:  # noqa: BLE001
        sys.exit(
            f"[videogen] Budget exhausted for {context}: ZeroGPU quota is used up and the "
            f"paid Inference Providers fallback also failed ({e}). Per policy this tool "
            "stops here instead of falling back to the static-cover-loop video — wait for "
            "the daily ZeroGPU quota to reset, or add/raise Inference Providers billing, "
            "then re-run this step."
        )
