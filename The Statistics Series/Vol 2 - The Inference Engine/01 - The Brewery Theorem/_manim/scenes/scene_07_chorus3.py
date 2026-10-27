"""Scene 07: Chorus 3 — Hypothesis Climax & Confidence Intervals
Duration: 26.24 seconds (127.28s -> 153.52s)
"""

from manim import *
import numpy as np
import scipy.stats as stats
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *

class Scene07Chorus3(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # Card Container
        bg_card = create_glass_card(width=13, height=7.2, fill_opacity=0.4)
        self.add(bg_card)

        # Header
        header = create_header("The Hypothesis Climax", "Two-Tailed Rejection & Confidence Intervals")
        self.add(header)

        # 1. Hypothesis Testing Distribution (127.28s -> 139.32s = 12.04s)
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 0.45, 0.1],
            x_length=9.0,
            y_length=3.8,
            axis_config={"include_numbers": True, "color": ACCENT_CYAN, "font_size": 18},
            tips=False
        ).shift(DOWN * 0.4)

        t_curve = axes.plot(lambda x: stats.t.pdf(x, df=5), x_range=[-3.8, 3.8], color=BARLEY_GOLD, stroke_width=3.5)
        
        # Shaded Rejection Regions alpha/2 = 0.025
        t_crit = stats.t.ppf(0.975, df=5)  # ~2.571
        left_crit_area = axes.get_area(t_curve, x_range=[-3.8, -t_crit], color=FISHER_RED, opacity=0.6)
        right_crit_area = axes.get_area(t_curve, x_range=[t_crit, 3.8], color=FISHER_RED, opacity=0.6)
        
        lbl_left_tail = MathTex(r"\alpha/2 = 0.025", font_size=16, color=FISHER_RED).next_to(axes.c2p(-3.0, 0.06), UP, buff=0.15)
        lbl_right_tail = MathTex(r"\alpha/2 = 0.025", font_size=16, color=FISHER_RED).next_to(axes.c2p(3.0, 0.06), UP, buff=0.15)
        lbl_center = MathTex(r"1 - \alpha = 0.95 \text{ (Acceptance Region)}", font_size=18, color=SUCCESS_GREEN).move_to(axes.c2p(0, 0.20))

        self.play(
            Create(axes),
            Create(t_curve),
            run_time=3.0
        )
        self.play(
            FadeIn(left_crit_area),
            FadeIn(right_crit_area),
            Write(lbl_left_tail),
            Write(lbl_right_tail),
            Write(lbl_center),
            run_time=4.5
        )
        self.wait(4.54)

        # 2. Confidence Interval Construction (139.32s -> 153.52s = 14.20s)
        ci_box = RoundedRectangle(
            corner_radius=0.2,
            width=9.2,
            height=2.2,
            fill_color=BG_CARD,
            fill_opacity=0.98,
            stroke_color=AMBER_GOLD,
            stroke_width=2
        ).move_to(DOWN * 0.3)

        ci_title = Text("Exact Small-Sample (1 - α) Confidence Interval:", font=FONT_TITLE, font_size=19, color=AMBER_GOLD)
        ci_formula = MathTex(
            r"\text{CI} = \bar{X} \pm t_{\alpha/2, \, n-1} \cdot \frac{s}{\sqrt{n}}",
            font_size=34,
            color=TEXT_MAIN
        )
        ci_group = VGroup(ci_title, ci_formula).arrange(DOWN, buff=0.25).move_to(ci_box.get_center())

        self.play(
            FadeOut(axes),
            FadeOut(t_curve),
            FadeOut(left_crit_area),
            FadeOut(right_crit_area),
            FadeOut(lbl_left_tail),
            FadeOut(lbl_right_tail),
            FadeOut(lbl_center),
            Create(ci_box),
            Write(ci_group),
            run_time=4.5
        )
        self.play(
            Circumscribe(ci_formula, color=BARLEY_GOLD, buff=0.15),
            run_time=3.0
        )
        self.wait(6.70)
