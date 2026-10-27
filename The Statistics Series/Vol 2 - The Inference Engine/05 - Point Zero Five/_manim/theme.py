"""Visual Design System for 'Point Zero Five' Manim Animations.
The Sally Clark Trial, Type I Error (alpha = 0.05), and The Prosecutor's Fallacy (1999–2003):
Deep English courtroom mahogany slate, amber gold for archival lighting,
crimson warning for Type I Error & flawed independence multiplication,
cyan for Bayesian conditional inversion, and vibrant emerald for exoneration & truth.
"""

from manim import *

# === Color Palette ===
BG_DARK = "#080b12"          # Dark nocturnal courtroom chambers
BG_CARD = "#0f172a"          # Semi-transparent dark slate card
TEXT_MAIN = "#f8fafc"        # Crisp clean off-white
TEXT_MUTED = "#94a3b8"       # Aged legal brief / subtitle grey
AMBER_GOLD = "#f59e0b"       # Banker's lamp / archival gold
CRIMSON_ERROR = "#ef4444"    # Type I Error (alpha = 0.05) & False Conviction
CYAN_BAYES = "#38bdf8"       # Bayesian Conditional Probability P(H|E)
EMERALD_TRUTH = "#10b981"    # Royal Statistical Society exoneration
VIOLET_LEGAL = "#818cf8"     # English Common Law & Burden of Proof
WARM_SEPIA = "#e2d9c8"       # Vintage parchment docket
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
