"""Scene 05: Instrumental Solo & Geometric Correlation Surfaces.
Duration: 23.76s (00:71.86 - 00:95.62).
Dynamic visual showcase of 2D Gaussian probability density contours: Independence (circular) vs Correlation (elliptical).
"""

from manim import *
import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import (
    BG_DARK, BG_CARD, TEXT_MAIN, TEXT_MUTED, AMBER_GOLD, CRIMSON_ERROR,
    CYAN_BAYES, EMERALD_TRUTH, VIOLET_LEGAL, SLATE_BORDER, FONT_TITLE, FONT_BODY,
    CleanText, create_header, create_badge, create_content_panel
)


class Scene05Solo(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header("INSTRUMENTAL BREAKDOWN: GEOMETRIC PROBABILITY", "2D Joint Density: Independent vs Correlated Cot Deaths")
        badge = create_badge("SOLO · RHODES & SYNTH", AMBER_GOLD)
        self.play(FadeIn(header, shift=DOWN * 0.2), FadeIn(badge, shift=DOWN * 0.2), run_time=1.0)

        # 2. Main Content Panel
        panel = create_content_panel(width=12.6, height=5.2)
        self.play(FadeIn(panel), run_time=0.6)

        # 3. Two Coordinate Frames: Circular (Independent) vs Elliptical (Correlated)
        # Left Frame: Independence (r = 0)
        ax_left = Axes(
            x_range=[-3, 3, 1], y_range=[-3, 3, 1],
            x_length=4.2, y_length=4.2,
            axis_config={"color": SLATE_BORDER, "stroke_width": 1.2},
            tips=False
        ).shift(LEFT * 3.4 + DOWN * 0.45)

        lbl_l1 = CleanText("INDEPENDENT (MEADOW)", font_size=13, color=CRIMSON_ERROR).next_to(ax_left, UP, buff=0.15)
        lbl_l2 = MathTex(r"\rho = 0.0 \implies f(x,y) = f(x)f(y)", font_size=15, color=TEXT_MUTED).next_to(lbl_l1, DOWN, buff=0.1)

        # Circles of equal density
        circles = VGroup(*[
            Circle(radius=r * 0.65, color=CRIMSON_ERROR, stroke_width=1.8, stroke_opacity=0.3 + 0.2 * (3 - r)).move_to(ax_left.c2p(0, 0))
            for r in [1, 2, 3]
        ])

        left_plot = VGroup(ax_left, lbl_l1, lbl_l2, circles)

        # Right Frame: Real Correlation (r = 0.5)
        ax_right = Axes(
            x_range=[-3, 3, 1], y_range=[-3, 3, 1],
            x_length=4.2, y_length=4.2,
            axis_config={"color": SLATE_BORDER, "stroke_width": 1.2},
            tips=False
        ).shift(RIGHT * 3.4 + DOWN * 0.45)

        lbl_r1 = CleanText("CORRELATED (NATURE)", font_size=13, color=EMERALD_TRUTH).next_to(ax_right, UP, buff=0.15)
        lbl_r2 = MathTex(r"\rho > 0 \implies \text{Shared Genetics / Toxins}", font_size=15, color=TEXT_MUTED).next_to(lbl_r1, DOWN, buff=0.1)

        # Tilted Ellipses of equal density
        ellipses = VGroup(*[
            Ellipse(width=r * 1.6, height=r * 0.7, color=EMERALD_TRUTH, stroke_width=1.8, stroke_opacity=0.3 + 0.2 * (3 - r))
            .rotate(PI / 4)
            .move_to(ax_right.c2p(0, 0))
            for r in [1, 2, 3]
        ])

        right_plot = VGroup(ax_right, lbl_r1, lbl_r2, ellipses)

        self.play(FadeIn(left_plot, shift=RIGHT * 0.3), FadeIn(right_plot, shift=LEFT * 0.3), run_time=2.2)

        # 4. Center Audio Frequency / Resonance Ring
        center_box = RoundedRectangle(corner_radius=0.12, width=3.4, height=3.6, fill_color=BG_DARK, fill_opacity=0.8, stroke_color=CYAN_BAYES, stroke_width=1.2).shift(DOWN * 0.45)
        c_title = CleanText("JOINT LIKELIHOOD", font_size=12, color=CYAN_BAYES)
        c_p1 = MathTex(r"\text{Meadow: } 1 / 73\text{M}", font_size=16, color=CRIMSON_ERROR)
        c_p2 = MathTex(r"\text{Reality: } 1 / 850\text{k}", font_size=16, color=EMERALD_TRUTH)
        c_ratio = MathTex(r"\approx 86\times \text{ Higher}", font_size=18, color=AMBER_GOLD)
        c_notes = CleanText("A family is NOT\nan urn of dice.", font_size=10, color=TEXT_MAIN)
        c_content = VGroup(c_title, c_p1, c_p2, c_ratio, c_notes).arrange(DOWN, buff=0.18).move_to(center_box.get_center())
        center_grp = VGroup(center_box, c_content)

        self.play(FadeIn(center_grp, scale=0.95), run_time=1.8)

        # 5. Continuous Pulsing Animation for the Solo Breakdown
        self.play(
            circles.animate.scale(1.08),
            ellipses.animate.scale(1.08),
            run_time=2.0,
            rate_func=there_and_back
        )

        # Total elapsed: 1.0 + 0.6 + 2.2 + 1.8 + 2.0 = 7.6s -> wait 16.16s
        self.wait(16.16)


if __name__ == "__main__":
    pass
