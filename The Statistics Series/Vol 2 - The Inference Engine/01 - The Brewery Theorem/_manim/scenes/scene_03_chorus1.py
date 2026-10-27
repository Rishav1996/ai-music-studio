"""Scene 03: Chorus 1 — Signed by Student
Duration: 22.40 seconds (47.46s -> 69.86s)
"""

from manim import *
import numpy as np
import scipy.stats as stats
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *

class Scene03Chorus1(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # Card Container
        bg_card = create_glass_card(width=13, height=7.2, fill_opacity=0.4)
        self.add(bg_card)

        # Header
        header = create_header("Signed by Student", "1908 · The Birth of Student's t-Distribution")
        self.add(header)

        # 1. Anthemic Explosion: Coordinate System & Curves (47.46s -> 55.18s = 7.72s)
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 0.45, 0.1],
            x_length=9.0,
            y_length=3.8,
            axis_config={"include_numbers": True, "color": ACCENT_CYAN, "font_size": 18},
            tips=False
        ).shift(DOWN * 0.4)

        # Plot Normal Gaussian Curve N(0,1)
        z_curve = axes.plot(
            lambda x: stats.norm.pdf(x),
            x_range=[-3.8, 3.8],
            color=TEXT_MUTED
        )
        z_label = MathTex(r"\mathcal{N}(0,1) \text{ (Normal)}", font_size=18, color=TEXT_MUTED).next_to(axes.c2p(2.2, 0.15), UR)

        # Plot Student's t-Distribution Curve (df = 2, very heavy tails!)
        t_curve = axes.plot(
            lambda x: stats.t.pdf(x, df=2),
            x_range=[-3.8, 3.8],
            color=BARLEY_GOLD,
            stroke_width=3.5
        )
        t_label = MathTex(r"\text{Student's } t \text{ Curve } (\nu = 2)", font_size=20, color=BARLEY_GOLD).move_to(axes.c2p(0, 0.38) + UP * 0.3)

        anthem_title = Text("“Call me Student on the page!”", font=FONT_TITLE, font_size=22, weight=BOLD, color=AMBER_GOLD).move_to(UP * 2.4)

        self.play(
            FadeIn(anthem_title, scale=1.1),
            Create(axes),
            run_time=2.2
        )
        self.play(
            Create(z_curve),
            Write(z_label),
            run_time=2.0
        )
        self.play(
            Create(t_curve),
            Write(t_label),
            Flash(t_label, color=BARLEY_GOLD, line_length=0.25),
            run_time=2.5
        )
        self.wait(0.98)

        # 2. Heavy Tails Demonstration (55.18s -> 63.20s = 8.02s)
        tail_left = axes.get_area(t_curve, x_range=[-3.8, -2.0], color=FISHER_RED, opacity=0.5)
        tail_right = axes.get_area(t_curve, x_range=[2.0, 3.8], color=FISHER_RED, opacity=0.5)
        tail_text = Text("Heavy Tails: Captures Small-Sample Extreme Risk", font=FONT_BODY, font_size=16, color=FISHER_RED).move_to(UP * 1.8)

        self.play(
            FadeIn(tail_left),
            FadeIn(tail_right),
            Write(tail_text),
            run_time=3.5
        )
        self.wait(4.52)

        # 3. The Pseudonym Signature (63.20s -> 69.86s = 6.66s)
        signature_box = RoundedRectangle(
            corner_radius=0.2,
            width=8.5,
            height=2.2,
            fill_color=BG_CARD,
            fill_opacity=0.98,
            stroke_color=AMBER_GOLD,
            stroke_width=2
        ).move_to(DOWN * 0.2)

        sig_line1 = Text("“The most-used proof in history, written in the shade”", font=FONT_BODY, font_size=17, color=TEXT_MUTED)
        sig_student = Text("— Student (1908)", font=FONT_TITLE, font_size=30, weight=BOLD, color=AMBER_GOLD)
        sig_paper = Text("Biometrika · Vol. 6, No. 1", font=FONT_BODY, font_size=14, color=OXFORD_BLUE)
        
        sig_group = VGroup(sig_line1, sig_student, sig_paper).arrange(DOWN, buff=0.15).move_to(signature_box.get_center())

        self.play(
            FadeOut(axes),
            FadeOut(z_curve),
            FadeOut(z_label),
            FadeOut(t_curve),
            FadeOut(t_label),
            FadeOut(tail_left),
            FadeOut(tail_right),
            FadeOut(tail_text),
            FadeIn(signature_box, scale=1.05),
            Write(sig_group),
            run_time=3.2
        )
        self.play(
            Indicate(sig_student, color=BARLEY_GOLD),
            run_time=2.0
        )
        self.wait(1.46)
