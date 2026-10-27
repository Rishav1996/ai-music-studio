"""Scene 05: Coverage Probability (Chorus 2).
Exact Duration: 23.00s.
Long-run frequentist reliability: P(L <= theta <= U) = 1 - alpha = 0.95.
Normal distribution with 95% central area bounded by z* = 1.96.
"""

from manim import *
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene05Chorus2(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=NEYMAN_BLUE)
        self.add(card)

        header = create_header("COVERAGE PROBABILITY", "Long-Run Frequentist Confidence · 1 - α = 0.95", color=NEYMAN_BLUE)
        badge = create_badge("CHORUS 2", color=NEYMAN_BLUE)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Coordinate Axes for Standard Normal Sampling Distribution
        axes = Axes(
            x_range=[-3.5, 3.5, 1.0],
            y_range=[0, 0.45, 0.1],
            x_length=8.5,
            y_length=3.8,
            axis_config={"color": TEXT_MUTED, "stroke_width": 1.2},
            tips=False
        ).move_to(DOWN*0.5)

        def norm_pdf(x):
            return (1.0 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * x**2)

        curve = axes.plot(norm_pdf, color=TEXT_MAIN, stroke_width=2.5)

        # Central 95% Region [-1.96, +1.96]
        z_crit = 1.96
        central_area = axes.get_area(curve, x_range=[-z_crit, z_crit], color=NEYMAN_BLUE, opacity=0.35)
        tail_left = axes.get_area(curve, x_range=[-3.5, -z_crit], color=REJECT_RED, opacity=0.45)
        tail_right = axes.get_area(curve, x_range=[z_crit, 3.5], color=REJECT_RED, opacity=0.45)

        line_l = axes.get_vertical_line(axes.c2p(-z_crit, norm_pdf(-z_crit)), color=AMBER_GOLD, stroke_width=2.5)
        line_r = axes.get_vertical_line(axes.c2p(z_crit, norm_pdf(z_crit)), color=AMBER_GOLD, stroke_width=2.5)

        lbl_center = Text("95% OF SAMPLE INTERVALS", font=FONT_BODY, font_size=13, weight=BOLD, color=NEYMAN_BLUE).move_to(axes.c2p(0, 0.18))
        lbl_zl = MathTex(r"-z^* = -1.96", font_size=16, color=AMBER_GOLD).next_to(line_l, DOWN, buff=0.15)
        lbl_zr = MathTex(r"+z^* = +1.96", font_size=16, color=AMBER_GOLD).next_to(line_r, DOWN, buff=0.15)

        # Master Formula Card at Top
        form_card = RoundedRectangle(corner_radius=0.12, width=8.5, height=1.0, fill_color="#070a12", fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=1.5).move_to(UP*2.0)
        form_math = MathTex(
            r"P\left( \bar{X} - 1.96\frac{\sigma}{\sqrt{n}} \le \mu \le \bar{X} + 1.96\frac{\sigma}{\sqrt{n}} \right) = 0.95",
            font_size=20, color=AMBER_GOLD
        ).move_to(form_card.get_center())

        # Animation locked to 23.00s
        # 0 - 5.5s: Draw Normal Curve & Shaded 95% Confidence Band
        self.play(Create(axes), Create(curve), FadeIn(central_area), FadeIn(lbl_center), run_time=4.0)

        # 5.5 - 9.5s: Vertical Bounds & Tails
        self.play(
            Create(line_l), Create(line_r),
            FadeIn(tail_left), FadeIn(tail_right),
            FadeIn(lbl_zl), FadeIn(lbl_zr),
            run_time=4.0
        )

        # 9.5 - 13.0s: Master Coverage Formula
        self.play(FadeIn(form_card), Write(form_math), run_time=3.5)

        # 13.0 - 23.00s: Hold
        self.wait(10.00)  # Total = 1.5 + 4.0 + 4.0 + 3.5 + 10.00 = 23.00s
