"""
Cinematic Kinetic Lyric & 9-Beacon Constellation Atlas Builder (V5 Full-Length Lyric Video Suite).
Pre-renders 4-channel full-frame (1920x1080) GPU textures for each lyric segment:
- Channel R: Razor-sharp anti-aliased Typography Glyph Mask (words + Act header)
- Channel G: Optical Bokeh / Gaussian Blur Mask (for focus-pull materialization & halation glow)
- Channel B: Word-level normalized timing progress map (1..250 encodes which word index 1..N a pixel belongs to)
- Channel A: Architectural 1px hairlines, rhythmic cadence accents, and the 9-Beacon Bradford Hill Constellation diagram.
"""

import math
import os
import cv2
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


# Editorial & Cinematic Font Stack (using natural whole-word kerning for serif/sans-serif words)
FONT_SPOKEN_MAIN = load_font(["georgiai.ttf", "georgia.ttf", "timesi.ttf"], 42)
FONT_SPOKEN_HERO = load_font(["georgiab.ttf", "timesbd.ttf", "bahnschrift.ttf"], 64)
FONT_VERSE_MAIN = load_font(["segoeuisl.ttf", "segoeui.ttf", "calibril.ttf", "arial.ttf"], 40)
FONT_CHORUS_HERO = load_font(["bahnschrift.ttf", "segoeuib.ttf", "arialbd.ttf"], 56)
FONT_ACT_HEADER = load_font(["consola.ttf", "segoeui.ttf", "arial.ttf"], 21)
FONT_BEACON_LABEL = load_font(["seguisb.ttf", "segoeuib.ttf", "arialbd.ttf"], 22)

NINE_CRITERIA = [
    ("01", "STRENGTH"),
    ("02", "CONSISTENCY"),
    ("03", "SPECIFICITY"),
    ("04", "TEMPORALITY"),
    ("05", "GRADIENT"),
    ("06", "PLAUSIBILITY"),
    ("07", "COHERENCE"),
    ("08", "EXPERIMENT"),
    ("09", "ANALOGY"),
]


def draw_tracked_header(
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


def measure_tracked_header(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    tracking: float,
) -> float:
    total = 0.0
    for idx, ch in enumerate(text):
        w = draw.textlength(ch, font=font)
        total += w + (tracking if idx < len(text) - 1 else 0.0)
    return total


def build_segment_plate(seg: dict) -> tuple[np.ndarray, list[tuple[float, float]]]:
    """
    Returns:
      - plate_rgba: (HEIGHT, WIDTH, 4) uint8 array (vertically flipped ready for OpenGL upload)
      - word_windows: list of (w_start, w_end) for each word index 1..N
    """
    img_r = Image.new("L", (WIDTH, HEIGHT), 0)  # Crisp glyphs
    img_b = Image.new("L", (WIDTH, HEIGHT), 0)  # Word index ID (1..N * 12)
    img_a = Image.new("L", (WIDTH, HEIGHT), 0)  # Architectural rules & 9-Beacon Constellation

    draw_r = ImageDraw.Draw(img_r)
    draw_b = ImageDraw.Draw(img_b)
    draw_a = ImageDraw.Draw(img_a)

    style = seg["style"]
    act_id = seg["act_id"]
    act_roman = seg["act_roman"]
    act_title = seg["act_title"]
    words = seg["words"]
    text_full = seg["text"].strip()

    if not words:
        words = [{"word": w, "start": seg["start"], "end": seg["end"]} for w in text_full.split()]

    n_words = len(words)
    word_windows = [(float(w["start"]), float(w["end"])) for w in words]

    # (Act header badges removed per user instruction for pure minimal focus)

    # 2. Special Act IX (Bridge): 9-Beacon Bradford Hill Criteria Radial Constellation
    if style == "bridge_beacon":
        cx, cy = WIDTH // 2, HEIGHT // 2 - 42
        radius = 275
        t_mid = 0.5 * (seg["start"] + seg["end"])
        if t_mid < 155.3:
            lit_count = 5
        else:
            lit_count = 9

        pts = []
        for idx_c in range(9):
            ang = -math.pi * 0.5 + idx_c * (2.0 * math.pi / 9.0)
            px = cx + math.cos(ang) * radius
            py = cy + math.sin(ang) * radius * 0.78
            pts.append((px, py))

        for idx_c in range(9):
            p1 = pts[idx_c]
            p2 = pts[(idx_c + 1) % 9]
            p_star = pts[(idx_c + 4) % 9]
            is_lit = idx_c < lit_count
            alpha_line = 155 if is_lit else 50
            draw_a.line([p1, p2], fill=alpha_line, width=1)
            if is_lit:
                draw_a.line([p1, (cx, cy)], fill=75, width=1)
                draw_a.line([p1, p_star], fill=55, width=1)

            r_node = 7 if is_lit else 4
            draw_a.ellipse(
                [p1[0] - r_node, p1[1] - r_node, p1[0] + r_node, p1[1] + r_node],
                outline=235 if is_lit else 85,
                fill=215 if is_lit else 0,
                width=2,
            )
            _, name_s = NINE_CRITERIA[idx_c]
            ang = -math.pi * 0.5 + idx_c * (2.0 * math.pi / 9.0)
            # Generous horizontal clearance so labels never touch node circles
            lw = measure_tracked_header(draw_r, name_s, FONT_BEACON_LABEL, 2.5)
            pad_r = 38.0 + abs(math.cos(ang)) * (lw * 0.52 + 16.0)
            lbl_cx = p1[0] + math.cos(ang) * pad_r
            lbl_cy = p1[1] + math.sin(ang) * 34.0
            draw_tracked_header(
                draw_r,
                lbl_cx - lw * 0.5,
                lbl_cy - 12,
                name_s,
                FONT_BEACON_LABEL,
                2.5,
                fill=240 if is_lit else 85,
            )

    # 3. Layout Words into 1 or 2 Balanced Cinematic Lines with Natural Kerning
    is_hero_survived = "survived" in text_full.lower() and len(words) <= 3
    if is_hero_survived:
        font_use = FONT_SPOKEN_HERO
        upper_mode = True
        space_w = 26.0
    elif style == "chorus":
        font_use = FONT_CHORUS_HERO
        upper_mode = True
        space_w = 20.0
    elif style == "spoken":
        font_use = FONT_SPOKEN_MAIN
        upper_mode = False
        space_w = 14.0
    else:
        font_use = FONT_VERSE_MAIN
        upper_mode = False
        space_w = 14.0

    if n_words > 6 and not is_hero_survived:
        mid_idx = n_words // 2
        for cand in range(max(2, mid_idx - 2), min(n_words - 1, mid_idx + 2)):
            if words[cand - 1]["word"].endswith((",", "—", "-", ".", ";")):
                mid_idx = cand
                break
        lines_words = [words[:mid_idx], words[mid_idx:]]
    else:
        lines_words = [words]

    if is_hero_survived:
        base_y = HEIGHT // 2 - 32
    elif style == "chorus":
        base_y = 785 - (len(lines_words) - 1) * 36
    elif style == "bridge_beacon":
        base_y = 865 - (len(lines_words) - 1) * 28
    else:
        base_y = 820 - (len(lines_words) - 1) * 30

    line_step = 70 if style == "chorus" else 54
    word_idx_global = 0
    max_line_w = 0.0

    for l_i, l_words in enumerate(lines_words):
        w_widths = []
        for w_obj in l_words:
            disp_w = w_obj["word"].upper() if upper_mode else w_obj["word"]
            if upper_mode:
                ww = measure_tracked_header(draw_r, disp_w, font_use, 4.5)
            else:
                ww = draw_r.textlength(disp_w, font=font_use)
            w_widths.append((disp_w, ww))

        line_w = sum(x[1] for x in w_widths) + space_w * max(0, len(l_words) - 1)
        max_line_w = max(max_line_w, line_w)
        cur_x = (WIDTH - line_w) * 0.5
        cur_y = base_y + l_i * line_step

        for disp_w, ww in w_widths:
            word_idx_global += 1
            w_id_val = min(250, word_idx_global * 12)
            if upper_mode:
                draw_tracked_header(draw_r, cur_x, cur_y, disp_w, font_use, 4.5, fill=255)
            else:
                draw_r.text((cur_x, cur_y), disp_w, font=font_use, fill=255)

            pad_x, pad_y = 8, 12
            draw_b.rectangle(
                [cur_x - pad_x, cur_y - pad_y, cur_x + ww + pad_x, cur_y + font_use.size + pad_y],
                fill=w_id_val,
            )
            cur_x += ww + space_w

    rule_y = base_y + len(lines_words) * line_step + 14
    rule_half = min(420.0, max_line_w * 0.42)
    cx = WIDTH * 0.5
    draw_a.line([(cx - rule_half, rule_y), (cx + rule_half, rule_y)], fill=175, width=1)
    draw_a.ellipse([cx - 3, rule_y - 3, cx + 3, rule_y + 3], fill=240)

    r_np = np.array(img_r, dtype=np.uint8)
    b_np = np.array(img_b, dtype=np.uint8)
    a_np = np.array(img_a, dtype=np.uint8)

    combined_for_glow = np.maximum(r_np, (a_np * 0.6).astype(np.uint8))
    g_blur1 = cv2.GaussianBlur(combined_for_glow, (15, 15), 4.0)
    g_blur2 = cv2.GaussianBlur(combined_for_glow, (45, 45), 14.0)
    g_np = np.clip(g_blur1.astype(np.float32) * 0.75 + g_blur2.astype(np.float32) * 0.65, 0, 255).astype(np.uint8)

    rgba = np.stack([r_np, g_np, b_np, a_np], axis=-1)
    return np.ascontiguousarray(rgba[::-1]), word_windows
