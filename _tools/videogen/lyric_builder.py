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


def balance_words_smart(words: list[dict], draw: ImageDraw.ImageDraw, font: ImageFont.FreeTypeFont, tracking: float, space_w: float, upper_mode: bool, max_w: float = 1760.0) -> list[list[dict]]:
    measured = []
    for w in words:
        disp_w = w["word"].upper() if upper_mode else w["word"]
        if upper_mode:
            ww = measure_tracked_text(draw, disp_w, font, tracking)
        else:
            ww = draw.textlength(disp_w, font=font)
        measured.append((w, ww))

    n = len(words)
    total_w = sum(m[1] for m in measured) + space_w * max(0, n - 1)
    if total_w <= max_w and n <= 7:
        return [words]

    mid = n // 2
    best_cand = None
    min_dist = 999
    # Punctuation breaks
    for cand in range(2, n - 1):
        prev_w = words[cand - 1]["word"]
        if prev_w.endswith((",", "—", "-", ".", ";", "!", "?", ":")):
            w1 = sum(m[1] for m in measured[:cand]) + space_w * (cand - 1)
            w2 = sum(m[1] for m in measured[cand:]) + space_w * (n - cand - 1)
            if w1 <= max_w and w2 <= max_w:
                dist = abs(cand - mid)
                if dist < min_dist:
                    min_dist = dist
                    best_cand = cand

    if best_cand is not None:
        return [words[:best_cand], words[best_cand:]]

    # Try 3 lines if n > 11 or total_w > 1800
    if n > 11:
        cands = [i for i in range(1, n) if words[i-1]["word"].endswith((",", "—", "-", ".", ";", "!", "?", ":"))]
        if len(cands) >= 2:
            for i in range(len(cands)):
                for j in range(i + 1, len(cands)):
                    s1, s2 = cands[i], cands[j]
                    w1 = sum(m[1] for m in measured[:s1]) + space_w * (s1 - 1)
                    w2 = sum(m[1] for m in measured[s1:s2]) + space_w * (s2 - s1 - 1)
                    w3 = sum(m[1] for m in measured[s2:]) + space_w * (n - s2 - 1)
                    if w1 <= max_w and w2 <= max_w and w3 <= max_w:
                        return [words[:s1], words[s1:s2], words[s2:]]

    # Fallback: greedy wrap
    lines = []
    cur_line = []
    cur_w = 0.0
    for w, ww in measured:
        if cur_line and (cur_w + space_w + ww > max_w):
            lines.append(cur_line)
            cur_line = [w]
            cur_w = ww
        else:
            cur_line.append(w)
            cur_w += (space_w if len(cur_line) > 1 else 0.0) + ww
    if cur_line:
        lines.append(cur_line)
    return lines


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

    # Detect style based on explicit segment flags (Vol 4+) or Vol 3 text clues
    txt_lower = text_full.lower()
    if "is_hero" in seg:
        is_hero = bool(seg["is_hero"])
    else:
        is_hero = any(k in txt_lower for k in ["i survived", "your score", "we randomize", "regression to mediocrity"]) and n_words <= 4

    if "is_chorus" in seg:
        is_chorus = bool(seg["is_chorus"])
    else:
        is_chorus = any(k in txt_lower for k in [
            "must answer to the ground", "regression to mediocrity", "the average man",
            "rose of scutari", "between zero and one", "all models are wrong",
            "they never see the person",
            "shift the weight", "old belief meets", "watch the shadows start to glow",
            "update what you think you know", "let it glow",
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

    # Intelligent multi-line balancing
    if is_hero:
        lines_words = [words]
    else:
        lines_words = balance_words_smart(words, draw_r, font_use, tracking, space_w, upper_mode, max_w=1760.0)

    # Dynamic tracking & font downgrade if any line exceeds 1650px
    temp_max_w = 0.0
    for l_words in lines_words:
        w_sum = 0.0
        for w_obj in l_words:
            disp_w = w_obj["word"].upper() if upper_mode else w_obj["word"]
            if upper_mode:
                ww = measure_tracked_text(draw_r, disp_w, font_use, tracking)
            else:
                ww = draw_r.textlength(disp_w, font=font_use)
            w_sum += ww
        w_sum += space_w * max(0, len(l_words) - 1)
        temp_max_w = max(temp_max_w, w_sum)

    if temp_max_w > 1650.0 and upper_mode:
        tracking = 1.5
        space_w = 14.0
        temp_max_w = 0.0
        for l_words in lines_words:
            w_sum = sum(measure_tracked_text(draw_r, w_obj["word"].upper(), font_use, tracking) for w_obj in l_words) + space_w * max(0, len(l_words) - 1)
            temp_max_w = max(temp_max_w, w_sum)
        if temp_max_w > 1680.0:
            font_use = FONT_VERSE
            upper_mode = False
            tracking = 1.0
            space_w = 14.0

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
