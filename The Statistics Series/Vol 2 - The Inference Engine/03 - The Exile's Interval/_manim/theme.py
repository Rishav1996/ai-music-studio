"""Visual Design System for 'The Exile's Interval' Manim Animations.
Jerzy Neyman & The Invention of Confidence Intervals (1934–1981):
Deep Baltic navy/slate backgrounds, warm amber lantern glow,
vibrant Neyman cyan for confidence bands, and sharp green/crimson for capture status.
"""

from manim import *

# === Color Palette ===
BG_DARK = "#0a0e17"          # Deep Baltic study room / dark space
BG_CARD = "#121824"          # Semi-transparent glass panel background
TEXT_MAIN = "#f1f5f9"        # Crisp clean off-white
TEXT_MUTED = "#94a3b8"       # Aged ledger / subtitle grey
AMBER_GOLD = "#f59e0b"       # True parameter theta & lantern light
NEYMAN_BLUE = "#38bdf8"      # Confidence intervals & sample bounds
SUCCESS_GREEN = "#10b981"    # Valid interval: captures theta
REJECT_RED = "#ef4444"       # Outlier interval: misses theta (5% error)
WARSAW_SEPIA = "#d4c5a9"     # Vintage paper & historical documents
BERKELEY_BLUE = "#2563eb"    # University of California blue
SLATE_ACCENT = "#334155"     # Dark slate outline & borders
WHEAT_GOLD = "#ffd166"       # Golden highlight

# === Typography Configs ===
FONT_TITLE = "Times New Roman"
FONT_BODY = "Georgia"
FONT_MATH = "Computer Modern"


def create_glass_card(width=13, height=7.2, fill_opacity=0.6, stroke_color=AMBER_GOLD, stroke_opacity=0.3):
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
