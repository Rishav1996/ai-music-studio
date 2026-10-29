"""
Minimal Cinematic Kinetic Typography Plate Builder:
Pre-renders full-frame 1080p RGBA texture plates for lyric segments.
- Strictly pure black glyphs on white canvas (Channel R contains glyph masks)
- Act headers completely omitted
- Refined smaller font sizing (Verses 38pt, Chorus 52pt)
- Lower-third negative-space repulsion pockets
"""

import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1920, 1080


def load_font(names: list[str], size: int) -> ImageFont.FreeTypeFont:
    win_fonts = r"C:\Windows\Fonts"
    for name in names:
        p = os.path.join(win_fonts, name)
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


FONT_SPOKEN = load_font(["georgiai.ttf", "georgia.ttf", "timesi.ttf"], 38)
FONT_VERSE = load_font(["segoeuisl.ttf", "segoeui.ttf", "arial.ttf"], 38)
FONT_CHORUS = load_font(["bahnschrift.ttf", "segoeuib.ttf", "arialbd.ttf"], 52)
FONT_HERO = load_font(["bahnschrift.ttf", "georgiab.ttf"], 60)


def measure_tracked_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, tracking: float) -> float:
    total = 0.0
    for idx, ch in enumerate(text):
        w = draw.textlength(ch, font=font)
        total += w + (tracking if idx < len(text) - 1 else 0.0)
    return total


def draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    x: float,
    y: float,
    text: str,
    font: ImageFont.FreeTypeFont,
    tracking: float,
    fill: int = 255,
) -> float:
    cur_x = x
    for ch in text:
        draw.text((cur_x, y), ch, font=font, fill=fill)
        w = draw.textlength(ch, font=font)
        cur_x += w + tracking
    return cur_x - x


def build_segment_plate(seg: dict) -> tuple[np.ndarray, list[tuple[float, float]], tuple[float, float, float, float]]:
    """
    Returns:
      - plate_rgba: (HEIGHT, WIDTH, 4) uint8 array, vertically flipped for OpenGL
      - word_windows: list of (w_start, w_end)
      - text_box_ndc: (cx, cy, hw, hh) for particle deflection in NDC coordinates
    """
    img_r = Image.new("L", (WIDTH, HEIGHT), 0)  # Font glyphs (pure white mask)
    img_a = Image.new("L", (WIDTH, HEIGHT), 0)  # Architectural hairline accents

    draw_r = ImageDraw.Draw(img_r)
    draw_a = ImageDraw.Draw(img_a)

    text_full = seg.get("text", "").strip()
    words = seg.get("words", [])
    if not words:
        words = [{"word": w, "start": seg["start"], "end": seg["end"]} for w in text_full.split()]

    n_words = len(words)
    word_windows = [(float(w["start"]), float(w["end"])) for w in words]

    # Detect style based on text clues
    txt_lower = text_full.lower()
    is_hero = any(k in txt_lower for k in ["i survived", "your score", "we randomize", "regression to mediocrity"]) and n_words <= 4
    is_chorus = any(k in txt_lower for k in [
        "must answer to the ground", "regression to mediocrity", "the average man",
        "rose of scutari", "between zero and one", "all models are wrong",
        "they never see the person"
    ]) or n_words <= 6

    if is_hero:
        font_use = FONT_HERO
        upper_mode = True
        space_w = 22.0
        line_step = 68
        tracking = 5.0
    elif is_chorus:
        font_use = FONT_CHORUS
        upper_mode = True
        space_w = 18.0
        line_step = 62
        tracking = 3.5
    else:
        font_use = FONT_VERSE
        upper_mode = False
        space_w = 14.0
        line_step = 50
        tracking = 1.0

    # Split long lines (>6 words) into 2 balanced lines
    if n_words > 6 and not is_hero:
        mid_idx = n_words // 2
        for cand in range(max(2, mid_idx - 2), min(n_words - 1, mid_idx + 2)):
            if words[cand - 1]["word"].endswith((",", "—", "-", ".", ";")):
                mid_idx = cand
                break
        lines_words = [words[:mid_idx], words[mid_idx:]]
    else:
        lines_words = [words]

    # Positioning
    if is_hero:
        base_y = HEIGHT // 2 - 30
    elif is_chorus:
        base_y = 800 - (len(lines_words) - 1) * 32
    else:
        base_y = 825 - (len(lines_words) - 1) * 26

    max_line_w = 0.0
    total_rendered_h = len(lines_words) * line_step

    for l_i, l_words in enumerate(lines_words):
        w_widths = []
        for w_obj in l_words:
            disp_w = w_obj["word"].upper() if upper_mode else w_obj["word"]
            if upper_mode:
                ww = measure_tracked_text(draw_r, disp_w, font_use, tracking)
            else:
                ww = draw_r.textlength(disp_w, font=font_use)
            w_widths.append((disp_w, ww))

        line_w = sum(x[1] for x in w_widths) + space_w * max(0, len(l_words) - 1)
        max_line_w = max(max_line_w, line_w)
        cur_x = (WIDTH - line_w) * 0.5
        cur_y = base_y + l_i * line_step

        for disp_w, ww in w_widths:
            if upper_mode:
                draw_tracked_text(draw_r, cur_x, cur_y, disp_w, font_use, tracking, fill=255)
            else:
                draw_r.text((cur_x, cur_y), disp_w, font=font_use, fill=255)
            cur_x += ww + space_w

    # Architectural hairline rule below text
    rule_y = base_y + len(lines_words) * line_step + 12
    rule_half = min(380.0, max(120.0, max_line_w * 0.38))
    cx = WIDTH * 0.5
    draw_a.line([(cx - rule_half, rule_y), (cx + rule_half, rule_y)], fill=160, width=1)
    draw_a.ellipse([cx - 2, rule_y - 2, cx + 2, rule_y + 2], fill=220)

    # Convert to 4-channel RGBA (flipped vertically for OpenGL)
    arr_r = np.array(img_r, dtype=np.uint8)
    arr_a = np.array(img_a, dtype=np.uint8)
    zeros = np.zeros_like(arr_r)

    rgba = np.stack([arr_r, zeros, zeros, arr_a], axis=2)
    rgba_flipped = np.ascontiguousarray(np.flipud(rgba))

    # Calculate NDC bounding box for particle repulsion
    # Screen coordinates: (0,0) top-left, (1920, 1080) bottom-right
    # NDC: x in [-1, 1], y in [-1, 1] (y inverted: 1 at top, -1 at bottom)
    center_screen_x = WIDTH * 0.5
    center_screen_y = base_y + total_rendered_h * 0.5
    ndc_cx = 0.0
    ndc_cy = 1.0 - (center_screen_y / (HEIGHT * 0.5))

    ndc_hw = (max_line_w * 0.5 + 24.0) / (WIDTH * 0.5)
    ndc_hh = (total_rendered_h * 0.5 + 20.0) / (HEIGHT * 0.5)

    return rgba_flipped, word_windows, (ndc_cx, ndc_cy, ndc_hw, ndc_hh)


if __name__ == "__main__":
    test_seg = {
        "text": "My cousin Charles showed how life climbs high",
        "start": 0.0,
        "end": 4.62,
        "words": [{"word": w, "start": i * 0.5, "end": (i + 1) * 0.5} for i, w in enumerate("My cousin Charles showed how life climbs high".split())]
    }
    rgba, windows, box = build_segment_plate(test_seg)
    print("Test plate built! Shape:", rgba.shape, "Bounding box NDC:", box)
