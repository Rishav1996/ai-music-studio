"""Scene 07: Hypothesis Testing & The F-Distribution (Chorus 3).
Exact Duration: 22.00s.
Snedecor-Fisher F-Distribution curve, critical rejection region, Reject H0 significance.
"""

from manim import *
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene07Chorus3(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=AMBER_GOLD)
        self.add(card)

        header = create_header("HYPOTHESIS TESTING", "The F-Distribution Rejection Region · α = 0.05", color=AMBER_GOLD)
        badge = create_badge("SIGNIFICANCE TEST", color=AMBER_GOLD)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Coordinate Axes for F-Distribution (skewed right)
        axes = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 0.7, 0.2],
            x_length=9.5,
            y_length=4.0,
            axis_config={"color": TEXT_MUTED, "stroke_width": 1.5},
            tips=False
        ).move_to(DOWN*0.5)

        # F-Distribution PDF approx (df1=4, df2=20)
        def f_pdf(x):
            if x <= 0.01:
                return 0.0
            return (x**1.0) * np.exp(-0.85 * x) * 1.6

        curve = axes.plot(f_pdf, x_range=[0.05, 5.8], color=SIGNAL_CYAN, stroke_width=3.5)

        f_crit = 2.87
        line_crit = axes.get_vertical_line(axes.c2p(f_crit, f_pdf(f_crit)), color=FISHER_RED, stroke_width=2.5)
        tail_area = axes.get_area(curve, x_range=[f_crit, 5.8], color=FISHER_RED, opacity=0.45)
        null_area = axes.get_area(curve, x_range=[0.05, f_crit], color=SIGNAL_CYAN, opacity=0.15)

        # Calculated Test Statistic: F_calc = 4.35 (Deep in rejection region)
        f_calc = 4.35
        line_calc = axes.get_vertical_line(axes.c2p(f_calc, f_pdf(f_calc)), color=SUCCESS_GREEN, stroke_width=3)
        dot_calc = Dot(axes.c2p(f_calc, f_pdf(f_calc)), color=SUCCESS_GREEN, radius=0.09)
        lbl_calc = MathTex(r"F_{\text{calc}} = 4.35", font_size=18, color=SUCCESS_GREEN).next_to(dot_calc, UP, buff=0.18)

        lbl_crit = MathTex(r"F_{\text{crit}} = 2.87", font_size=16, color=FISHER_RED).next_to(line_crit, UP, buff=0.1)

        result_card = RoundedRectangle(corner_radius=0.12, width=9.0, height=0.75, fill_color="#000000", fill_opacity=0.85, stroke_color=SUCCESS_GREEN, stroke_width=1.5).move_to(UP*2.35)
        result_text = MathTex(r"F_{\text{calc}} > F_{\text{crit}} \implies p < 0.05 \implies \text{Reject } H_0 \text{ (Treatment is Real!)}", font_size=19, color=SUCCESS_GREEN).move_to(result_card.get_center())

        # Animation locked to 22.00s
        # 0 - 6s: Draw F-Curve & Null Region
        self.play(Create(axes), Create(curve), FadeIn(null_area), run_time=3.5)
        self.play(Create(line_crit), FadeIn(tail_area), Write(lbl_crit), run_time=2.5)

        # 6s - 13s: Calculated F lands in rejection region
        self.play(Create(line_calc), Create(dot_calc), Write(lbl_calc), run_time=2.5)
        self.play(FadeIn(result_card), Write(result_text), run_time=2.5)

        # 13s - 18s: Pulsing success glow
        self.play(Indicate(result_card, color=AMBER_GOLD), run_time=2.5)

        # 18s - 22.00s: Resolve
        self.wait(7.00)  # Total = 1.5 + 3.5 + 2.5 + 2.5 + 2.5 + 2.5 + 7.00 = 22.00s
