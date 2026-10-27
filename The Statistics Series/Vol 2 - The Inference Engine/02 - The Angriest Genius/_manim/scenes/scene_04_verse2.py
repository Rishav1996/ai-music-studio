"""Scene 04: Maximum Likelihood & The Wars of Truth (Verse 2).
Exact Duration: 15.00s.
Inventing Maximum Likelihood Estimation, fitting the curve to reality, Neyman rivalry.
"""

from manim import *
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene04Verse2(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=AMBER_GOLD)
        self.add(card)

        header = create_header("MAXIMUM LIKELIHOOD ESTIMATION", "Finding the Most Probable Parameter · L(θ)", color=AMBER_GOLD)
        badge = create_badge("PARAMETRIC INFERENCE", color=AMBER_GOLD)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.2)

        # Coordinate Axes for Likelihood Function
        axes = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 1.1, 0.2],
            x_length=6.2,
            y_length=3.8,
            axis_config={"color": TEXT_MUTED, "stroke_width": 1.5},
            tips=False
        ).move_to(LEFT*2.8 + DOWN*0.4)

        # Likelihood curve: peaks at theta = 3.0
        def like_func(theta):
            return np.exp(-0.8 * (theta - 3.0)**2)

        curve = axes.plot(like_func, color=WHEAT_GOLD, stroke_width=3.5)
        
        # Peak point and MLE indicator
        theta_mle = 3.0
        peak_pt = axes.c2p(theta_mle, like_func(theta_mle))
        peak_dot = Dot(point=peak_pt, color=FISHER_RED, radius=0.1)
        mle_line = axes.get_vertical_line(peak_pt, color=FISHER_RED, stroke_width=2)
        mle_label = MathTex(r"\hat{\theta}_{\text{MLE}} = \arg\max \ln L(\theta)", font_size=18, color=FISHER_RED).next_to(peak_dot, UP, buff=0.18)

        # Right Panel: Formulas & Intellectual War
        r_box = RoundedRectangle(corner_radius=0.15, width=5.5, height=4.2, fill_color=BG_CARD, fill_opacity=0.7, stroke_color=TEXT_MUTED, stroke_width=1.0).move_to(RIGHT*3.0 + DOWN*0.2)
        r_title = Text("Fisher's Maximum Likelihood", font=FONT_TITLE, font_size=16, weight=BOLD, color=AMBER_GOLD).next_to(r_box.get_top(), DOWN, buff=0.25)

        eq1 = MathTex(r"L(\theta; \mathbf{x}) = \prod_{i=1}^n f(x_i; \theta)", font_size=20, color=TEXT_MAIN)
        eq2 = MathTex(r"\ell(\theta) = \sum_{i=1}^n \ln f(x_i; \theta)", font_size=20, color=SIGNAL_CYAN)
        eq3 = MathTex(r"\frac{\partial \ell(\theta)}{\partial \theta} = 0 \implies \hat{\theta}_{\text{MLE}}", font_size=20, color=SUCCESS_GREEN)

        formula_group = VGroup(eq1, eq2, eq3).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(r_title, DOWN, buff=0.3)
        right_panel = VGroup(r_box, r_title, formula_group)

        # Animation locked to 15.00s
        # 0 - 5s: Draw Axes & Likelihood Curve
        self.play(Create(axes), Create(curve), run_time=2.5)
        self.play(Create(peak_dot), Create(mle_line), Write(mle_label), run_time=2.0)

        # 5s - 10s: Right panel formulas
        self.play(FadeIn(right_panel), run_time=2.0)
        self.play(Indicate(eq1, color=AMBER_GOLD), run_time=1.5)
        self.play(Indicate(eq3, color=SUCCESS_GREEN), run_time=1.5)

        # 10s - 15.00s: Resolve
        self.wait(4.30)  # Total = 1.2 + 2.5 + 2.0 + 2.0 + 1.5 + 1.5 + 4.30 = 15.00s
