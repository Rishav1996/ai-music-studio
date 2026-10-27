# Models & Spaces Used — AI Image/Video Generation (Phases 3 & 4)

Running record of every Hugging Face model/Space actually used by `_tools/coverart/` and
`_tools/videogen/`, kept for cloning into a private Space later. "Verified" means it has
actually been called successfully in this workspace; "Documented, unverified" means it's
wired into the tooling/docs but hasn't been exercised end-to-end yet — confirm its real
API via `--probe-api` before trusting the parameter names below.

| Purpose | Space called | Underlying model repo (clone this) | License | Status |
|---|---|---|---|---|
| Cover art AND scene keyframes (text-to-image — **same model for both**, per explicit user instruction 2026-07-29) | [`mcp-tools/FLUX.1-Krea-dev`](https://huggingface.co/spaces/mcp-tools/FLUX.1-Krea-dev) | [`black-forest-labs/FLUX.1-Krea-dev`](https://huggingface.co/black-forest-labs/FLUX.1-Krea-dev) | Non-commercial (Black Forest Labs dev license) | ✅ Verified 2026-07-29 (cover art on *The Gambler's Proof*; keyframes not yet run with this model) |
| Scene video clips (first+last-frame → video) | `multimodalart/wan-2-2-first-last-frame` (community ZeroGPU Space; faster/cheaper: `zerogpu-aoti/wan2-2-fp8da-aoti-faster`) | [`Wan-AI/Wan2.1-FLF2V-14B-720P-diffusers`](https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P-diffusers) | Apache 2.0 | ✅ Real API confirmed 2026-07-29 (`predict(start_image_pil, end_image_pil, prompt, negative_prompt, duration_seconds, steps, guidance_scale, guidance_scale_2, seed, randomize_seed)`, real ceiling **5.1s at 16fps**); not yet run end-to-end |

## Historical / no longer used
- **FLUX.1 Kontext [dev]** (`black-forest-labs/FLUX.1-Kontext-dev`, Spaces
  `zerogpu-aoti/FLUX.1-Kontext-Dev` and `mcp-tools/FLUX.1-Kontext-Dev`) — the original
  design for scene keyframes (image-editing, conditioned on the previous frame for visual
  continuity). Replaced 2026-07-29 per explicit user instruction to use the same model as
  cover art instead. Kept here for reference since it was briefly run successfully
  (16 keyframes generated on *The Gambler's Proof* before the switch, since discarded/
  superseded) — `zerogpu-aoti/FLUX.1-Kontext-Dev` was down (`RUNTIME_ERROR`) as of
  2026-07-29; `mcp-tools/FLUX.1-Kontext-Dev` was the working mirror. Confirmed API was
  `predict(input_image, prompt, seed, randomize_seed, guidance_scale, steps,
  api_name="/infer")`.

## Notes for cloning into your own Space
- **FLUX.1 Krea [dev] has no negative-prompt parameter at all** — confirmed 2026-07-29 via
  `--probe-api`: its `/infer` endpoint only exposes `prompt, seed, randomize_seed, width,
  height, guidance_scale, num_inference_steps`. If you clone this Space, don't expect to
  add a negative-prompt input to the existing UI without modifying the app's `app.py` —
  the underlying FLUX pipeline call itself would need a code change to accept one.
  Exclusion has to happen through positive-prompt wording, and repeating a concept as a
  prohibition (e.g. "no face, no face, no face") is a known diffusion-model pitfall —
  negated tokens are still attended to. Keep exclusion language short and affirmative.
- **Wan 2.2 FLF2V's Space does have a working `negative_prompt` parameter** — use it for
  any hard exclusion (faces, people, artifacts); it's the correct lever there, unlike Krea.
- **FLUX.1 Krea [dev]** is under Black Forest Labs' non-commercial research license —
  cloning the weights privately is fine for personal/research use, but re-check the
  license terms before any commercial use of a self-hosted clone.
- **Wan 2.1/2.2 FLF2V** is Apache 2.0 — no commercial-use restriction on the weights.
- The exact API signature (`predict(...)` parameter names/order) for each Space is
  confirmed via `python <script>.py --probe-api` in the corresponding `_tools/` script —
  re-run that after cloning, since a self-hosted clone's Gradio API can differ from the
  original Space's, and community Spaces can go down (`RUNTIME_ERROR`) without notice.
- This file is updated as each model is actually exercised — check the Status column
  before assuming an entry is confirmed-accurate.
