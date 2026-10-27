"""Visual Design System for 'The Son's Theorem' Manim Animations.
Egon Sharpe Pearson & Jerzy Neyman: The Neyman-Pearson Lemma & Decision Theory (1895–1980):
Deep UCL collegiate slate background, warm amber gold for quiet dignity,
rose crimson for Type I Error (alpha), cobalt for Type II Error (beta),
and vibrant emerald for Statistical Power (1 - beta).
"""

from manim import *

# === Color Palette ===
BG_DARK = "#080c14"          # Deep UCL nocturnal collegiate study
BG_CARD = "#0f172a"          # Semi-transparent dark glass card
TEXT_MAIN = "#f8fafc"        # Crisp clean off-white
TEXT_MUTED = "#94a3b8"       # Aged ledger / subtitle grey
AMBER_GOLD = "#f59e0b"       # Egon's quiet courage / warm desk lamp
ALPHA_RED = "#ef4444"        # Type I Error (False Alarm / alpha)
BETA_BLUE = "#60a5fa"        # Type II Error (Missed Signal / beta)
POWER_GREEN = "#10b981"      # Statistical Power (1 - beta / Correct Rejection)
PURPLE_TITAN = "#a855f7"     # Karl Pearson's towering correlation legacy
CYAN_RATIO = "#38bdf8"       # Likelihood Ratio Lambda = L(H0)/L(H1)
WARM_SEPIA = "#e2d9c8"       # Vintage London parchment
SLATE_BORDER = "#334155"     # Dark slate outline & borders


# === Typography Configs (Arial with disable_ligatures=True for pristine kerning without Pango bugs) ===
FONT_TITLE = "Arial"
FONT_BODY = "Arial"
FONT_MATH = "Computer Modern"


class CleanText(Text):
    """Text mobject configured with Arial and disabled ligatures to prevent Pango kerning glitches on Windows."""
    def __init__(self, text, font=None, disable_ligatures=True, **kwargs):
        if font is None:
            font = FONT_BODY
        super().__init__(text, font=font, disable_ligatures=disable_ligatures, **kwargs)


# Alias Text to CleanText so all scenes inherit the fix automatically
Text = CleanText


def create_header(title_text, subtitle_text=None, color=AMBER_GOLD):
    """Standard compact scene header positioned top-left with generous clearance."""
    title = CleanText(title_text, font=FONT_TITLE, font_size=20, color=color)
    if subtitle_text:
        sub = CleanText(subtitle_text, font=FONT_BODY, font_size=12, color=TEXT_MUTED)
        group = VGroup(title, sub).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
    else:
        group = VGroup(title)
    group.to_corner(UL, buff=0.45)
    return group


def create_badge(text, color=AMBER_GOLD):
    """A small pill badge positioned top-right with generous clearance."""
    txt = CleanText(text.upper(), font=FONT_BODY, font_size=11, color=color)
    box = RoundedRectangle(
        corner_radius=0.08,
        width=txt.width + 0.3,
        height=txt.height + 0.15,
        fill_color=color,
        fill_opacity=0.15,
        stroke_color=color,
        stroke_width=1
    )
    badge = VGroup(box, txt).to_corner(UR, buff=0.45)
    return badge


def create_content_panel(width=13.0, height=5.2, fill_opacity=0.35, stroke_color=SLATE_BORDER, stroke_opacity=0.4):
    """Creates a subtle background card for the workspace area below the header."""
    panel = RoundedRectangle(
        corner_radius=0.15,
        width=width,
        height=height,
        fill_color=BG_CARD,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_opacity=stroke_opacity,
        stroke_width=1.0
    ).shift(DOWN * 0.45)
    return panel
