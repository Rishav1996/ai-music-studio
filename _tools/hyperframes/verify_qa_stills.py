"""
Verifies HyperFrames QA stills (resolution, strict monochrome chroma diff,
non-blank density) and generates a 4-column Director contact sheet PNG.
"""

import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: verify_qa_stills.py <qa_frames_dir> [contact_sheet_out]")
        return 1

    qa_dir = Path(sys.argv[1])
    pngs = sorted(p for p in qa_dir.glob("*.png") if not p.name.startswith("_contact_sheet"))
    if not pngs:
        print(f"ERROR: No PNG stills found in {qa_dir}")
        return 1

    max_chroma = 0
    min_lum_pct = 100.0
    max_lum_pct = 0.0
    anomalies = []
    bad_dims = []

    for idx, p in enumerate(pngs):
        im = Image.open(p).convert("RGB")
        if im.size != (1920, 1080):
            bad_dims.append(f"{p.name}:{im.size}")
        arr = np.array(im)
        c_diff = int(
            max(
                np.abs(arr[:, :, 0].astype(int) - arr[:, :, 1].astype(int)).max(),
                np.abs(arr[:, :, 1].astype(int) - arr[:, :, 2].astype(int)).max(),
            )
        )
        max_chroma = max(max_chroma, c_diff)
        # Luminous pixel coverage (works accurately for both dark-mode chiaroscuro and light-mode renders)
        lum_pct = float((arr[:, :, 0] > 12).mean() * 100.0)
        is_end_fade = idx == len(pngs) - 1 and ("174." in p.name or lum_pct < 0.2)
        if not is_end_fade:
            min_lum_pct = min(min_lum_pct, lum_pct)
            max_lum_pct = max(max_lum_pct, lum_pct)
            if lum_pct < 1.5 or lum_pct > 98.0:
                anomalies.append(f"{p.name}(lum={lum_pct:.1f}%)")
        tag = " [end-fade]" if is_end_fade else ""
        print(f"  {p.name:28s} | {im.size[0]}x{im.size[1]} | chroma_diff={c_diff:2d} | lum_pct={lum_pct:5.1f}%{tag}")

    print(
        f"\nSUMMARY: {len(pngs)} stills | max_chroma_diff={max_chroma} | "
        f"lum_coverage={min_lum_pct:.1f}%..{max_lum_pct:.1f}% | bad_dims={len(bad_dims)} | anomalies={len(anomalies)}"
    )

    if len(sys.argv) >= 3:
        out_path = Path(sys.argv[2])
        cols = 4
        rows = math.ceil(len(pngs) / cols)
        tw, th = 480, 270
        sheet = Image.new("RGB", (cols * tw, rows * th), (12, 12, 12))
        draw = ImageDraw.Draw(sheet)
        for idx, p in enumerate(pngs):
            r, c = divmod(idx, cols)
            thumb = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
            sheet.paste(thumb, (c * tw, r * th))
            draw.rectangle([c * tw + 4, r * th + 4, c * tw + 220, r * th + 24], fill=(0, 0, 0))
            draw.text((c * tw + 8, r * th + 8), p.stem, fill=(255, 255, 255))
        sheet.save(out_path)
        print(f"CONTACT_SHEET_SAVED: {out_path}")

    ok = len(pngs) >= 12 and max_chroma == 0 and len(bad_dims) == 0 and len(anomalies) == 0
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
