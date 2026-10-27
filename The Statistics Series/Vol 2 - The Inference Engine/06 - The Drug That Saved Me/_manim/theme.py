"""Visual Design System for 'The Drug That Saved Me' Manim Animations.
Austin Bradford Hill, Streptomycin 1948 RCT, and the Bradford Hill Criteria:
Nocturnal clinical Oxford navy, amber gold for archival protocol ledgers,
streptomycin cyan for antibiotic efficacy, clinical emerald for treatment recovery,
crimson for confounding & selection bias, and violet for causal DAG links.
"""

from manim import *

# === Color Palette ===
BG_DARK = "#090d16"              # Dark nocturnal laboratory/study slate
BG_CARD = "#0f172a"              # Semi-transparent slate card
TEXT_MAIN = "#f8fafc"            # Crisp clean off-white
TEXT_MUTED = "#94a3b8"           # Clinical notes grey
AMBER_GOLD = "#f59e0b"           # Archival wax seal & protocol gold
STREPTOMYCIN_CYAN = "#06b6d4"    # Antibiotic luminescence / treatment arm
CLINICAL_EMERALD = "#10b981"     # Survival / cured / causal proof
ERROR_CRIMSON = "#ef4444"        # Confounded / selection bias / untreated
VIOLET_CAUSAL = "#8b5cf6"        # Causal DAG link & Bradford Hill Criteria
SLATE_BORDER = "#334155"         # Precision card border
WARM_PARCHMENT = "#e2d9c8"       # Vintage 1948 medical ledger

# === Typography Configs (Verdana + Letter Tracking to prevent character overlaps) ===
FONT_TITLE = "Verdana"
FONT_BODY = "Verdana"
FONT_MATH = "Computer Modern"


BASE_RENDER_FONT_SIZE = 48.0


class CleanText(Text):
    """Text mobject using Verdana typography rendered at high internal DPI.
    
    Cairo/Pango on Windows quantizes glyph advances to integer pixels at small font sizes (<24pt),
    causing adjacent characters (e.g. 'se', 'ct', 'is', 'ff') to collide and overlap.
    By rendering at BASE_RENDER_FONT_SIZE (48pt) and scaling down to the requested font size,
    sub-pixel vector kerning is preserved with 100% precision, permanently eliminating character overlaps.
    """
    def __init__(self, text, font=None, font_size=DEFAULT_FONT_SIZE, color=None, **kwargs):
        if font is None:
            font = FONT_BODY
        # Filter out letter_spacing if passed from legacy calls
        kwargs.pop("letter_spacing", None)
        target_size = float(font_size)
        super().__init__(
            str(text),
            font=font,
            font_size=BASE_RENDER_FONT_SIZE,
            color=color,
            **kwargs
        )
        self.target_font_size = target_size
        self.scale(target_size / BASE_RENDER_FONT_SIZE)


# Alias Text to CleanText so all scenes inherit the fix automatically
Text = CleanText


def create_header(title_text, subtitle_text=None, color=AMBER_GOLD):
    """Standard compact scene header positioned top-left with generous clearance."""
    title = CleanText(title_text, font=FONT_TITLE, font_size=18, color=color, letter_spacing=160)
    if subtitle_text:
        sub = CleanText(subtitle_text, font=FONT_BODY, font_size=11, color=TEXT_MUTED, letter_spacing=100)
        group = VGroup(title, sub).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
    else:
        group = VGroup(title)
    group.to_corner(UL, buff=0.45)
    return group


def create_badge(text, color=AMBER_GOLD):
    """A small pill badge positioned top-right with generous clearance."""
    txt = CleanText(text.upper(), font=FONT_BODY, font_size=10, color=color, letter_spacing=180)
    box = RoundedRectangle(
        corner_radius=0.08,
        width=txt.width + 0.35,
        height=txt.height + 0.18,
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
