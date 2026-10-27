"""Scene 04: Chorus 1 — Point Zero Five & The Arbitrary Threshold.
Duration: 22.16s (00:49.70 - 00:71.86).
Visualizes the Type I Error (alpha = 0.05) critical rejection tail on a Gaussian curve and its misapplication in the courtroom.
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


class Scene04Chorus1(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header("POINT ZERO FIVE", "Type I Error (alpha = 0.05) & The Arbitrary Rejection Threshold")
        badge = create_badge("CHORUS 1 · ALPHA = 0.05", CRIMSON_ERROR)
        self.play(FadeIn(header, shift=DOWN * 0.2), FadeIn(badge, shift=DOWN * 0.2), run_time=1.0)

        # 2. Main Content Panel
        panel = create_content_panel(width=12.6, height=5.2)
        self.play(FadeIn(panel), run_time=0.6)

        # 3. Bell Curve Axes & Gaussian Distribution
        ax = Axes(
            x_range=[-3.5, 3.5, 1],
            y_range=[0, 0.45, 0.1],
            x_length=7.0,
            y_length=3.0,
            axis_config={"color": SLATE_BORDER, "stroke_width": 1.5},
            tips=False
        ).shift(LEFT * 2.8 + DOWN * 0.4)

        def norm_pdf(x):
            return (1.0 / np.sqrt(2.0 * np.pi)) * np.exp(-0.5 * x**2)

        curve = ax.plot(norm_pdf, color=AMBER_GOLD, stroke_width=2.5)
        curve_label = MathTex(r"H_0: \text{Presumption of Innocence}", font_size=18, color=AMBER_GOLD).next_to(ax.c2p(0, 0.4), UP, buff=0.15)

        self.play(Create(ax), Create(curve), Write(curve_label), run_time=2.0)

        # 4. Critical Region (alpha = 0.05) Shading
        z_crit = 1.645  # one-sided 5% tail
        crit_line = ax.get_vertical_line(ax.c2p(z_crit, norm_pdf(z_crit)), color=CRIMSON_ERROR, stroke_width=2)
        crit_label = MathTex(r"\alpha = 0.05", font_size=16, color=CRIMSON_ERROR).next_to(crit_line, UP, buff=0.1)

        area_alpha = ax.get_area(curve, x_range=[z_crit, 3.5], color=CRIMSON_ERROR, opacity=0.45)

        self.play(Create(crit_line), Write(crit_label), FadeIn(area_alpha), run_time=1.8)

        # 5. Right Explanation Panel
        info_box = RoundedRectangle(corner_radius=0.12, width=4.8, height=3.2, fill_color=BG_DARK, fill_opacity=0.7, stroke_color=CRIMSON_ERROR, stroke_width=1.5).shift(RIGHT * 3.4 + DOWN * 0.4)
        
        info_t1 = CleanText("THE ARBITRARY LINE", font_size=14, color=CRIMSON_ERROR)
        info_t2 = CleanText('"They turned the threshold\ninto absolute law"', font_size=12, color=AMBER_GOLD)
        info_t3 = MathTex(r"\text{Type I Error: } \alpha = P(\text{Reject } H_0 \mid H_0)", font_size=18, color=TEXT_MAIN)
        info_t4 = CleanText("• Fisher's 5% guideline for crop yields", font_size=10, color=TEXT_MUTED)
        info_t5 = CleanText("• NEVER designed for criminal innocence", font_size=10, color=CRIMSON_ERROR)

        info_grp = VGroup(info_t1, info_t2, info_t3, info_t4, info_t5).arrange(DOWN, aligned_edge=LEFT, buff=0.16).move_to(info_box.get_center())
        card_grp = VGroup(info_box, info_grp)

        self.play(FadeIn(card_grp, shift=LEFT * 0.2), run_time=1.8)

        # 6. Bottom Banner: R v Clark Legal Tragedy
        banner = RoundedRectangle(corner_radius=0.08, width=11.6, height=0.7, fill_color="#450a0a", fill_opacity=0.8, stroke_color=CRIMSON_ERROR, stroke_width=1.0).shift(DOWN * 2.45)
        banner_text = CleanText("STATISTICAL SIGNIFICANCE (p < 0.05) IS NOT PROOF BEYOND REASONABLE DOUBT", font_size=11, color=TEXT_MAIN).move_to(banner.get_center())
        b_grp = VGroup(banner, banner_text)

        self.play(FadeIn(b_grp, shift=UP * 0.2), run_time=1.4)

        # Total elapsed: 1.0 + 0.6 + 2.0 + 1.8 + 1.8 + 1.4 = 8.6s -> wait 13.56s
        self.wait(13.56)


if __name__ == "__main__":
    pass
