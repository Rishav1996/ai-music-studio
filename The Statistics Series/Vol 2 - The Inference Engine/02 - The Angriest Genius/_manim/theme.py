"""Visual Design System for 'The Angriest Genius' Manim Animations.
Rothamsted 1919 / Agricultural & Inference Aesthetic:
Dark slate backgrounds, warm amber lantern glows, golden wheat highlights,
and sharp statistical crimson/cyan accents for signal-to-noise partitioning.
"""

from manim import *

# === Color Palette ===
BG_DARK = "#0d1117"        # Dark slate vintage room / laboratory
BG_CARD = "#161b22"        # Panel background
TEXT_MAIN = "#f0f6fc"      # Crisp parchment off-white
TEXT_MUTED = "#8b949e"     # Aged ledger grey
AMBER_GOLD = "#e5a93c"     # Warm lantern light & p = 0.05 glow
WHEAT_GOLD = "#ffd166"     # Golden wheat stalk highlight
EARTH_BROWN = "#3d2b1f"    # Hertfordshire rich soil
FISHER_RED = "#e63946"     # Statistical rejection threshold & critical region
SIGNAL_CYAN = "#48cae4"    # True signal / between-group variance
NOISE_GREY = "#6c757d"     # Random error / within-group variance
SUCCESS_GREEN = "#2ec4b6"  # Validated inference / significant result

# === Typography Configs ===
FONT_TITLE = "Times New Roman"
FONT_BODY = "Georgia"
FONT_MATH = "Computer Modern"


def create_glass_card(width=12, height=6.5, fill_opacity=0.6, stroke_color=AMBER_GOLD, stroke_opacity=0.3):
    """Creates a sleek scientific container card."""
    card = RoundedRectangle(
        corner_radius=0.2,
        width=width,
        height=height,
        fill_color=BG_CARD,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_opacity=stroke_opacity,
        stroke_width=1.5
    )
    return card


def create_header(title_text, subtitle_text=None, color=AMBER_GOLD):
    """Standard compact scene header positioned top-left."""
    title = Text(title_text, font=FONT_TITLE, font_size=24, weight=BOLD, color=color)
    if subtitle_text:
        sub = Text(subtitle_text, font=FONT_BODY, font_size=14, color=TEXT_MUTED)
        group = VGroup(title, sub).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    else:
        group = VGroup(title)
    group.to_corner(UL, buff=0.4)
    return group


def create_badge(text, color=AMBER_GOLD):
    """A small pill badge positioned top-right by default."""
    txt = Text(text.upper(), font=FONT_BODY, font_size=12, weight=BOLD, color=color)
    box = RoundedRectangle(
        corner_radius=0.1,
        width=txt.width + 0.35,
        height=txt.height + 0.18,
        fill_color=color,
        fill_opacity=0.15,
        stroke_color=color,
        stroke_width=1
    )
    badge = VGroup(box, txt).to_corner(UR, buff=0.4)
    return badge
