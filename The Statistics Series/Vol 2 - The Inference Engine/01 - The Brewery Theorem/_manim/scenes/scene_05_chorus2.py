"""Scene 05: Chorus 2 — Degrees of Freedom Sweep
Duration: 18.54 seconds (94.14s -> 112.68s)
"""

from manim import *
import numpy as np
import scipy.stats as stats
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *

class Scene05Chorus2(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # Card Container
        bg_card = create_glass_card(width=13, height=7.2, fill_opacity=0.4)
        self.add(bg_card)

        # Header
        header = create_header("Convergence of Freedom", "Degrees of Freedom: df = n - 1")
        self.add(header)

        # Axes
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 0.45, 0.1],
            x_length=9.0,
            y_length=3.8,
            axis_config={"include_numbers": True, "color": ACCENT_CYAN, "font_size": 18},
            tips=False
        ).shift(DOWN * 0.3)

        # Normal curve reference
        z_curve = axes.plot(lambda x: stats.norm.pdf(x), x_range=[-3.8, 3.8], color=TEXT_MUTED)
        z_lbl = MathTex(r"\mathcal{N}(0,1) \text{ (Limit as } df \to \infty\text{)}", font_size=18, color=TEXT_MUTED).next_to(axes.c2p(2.2, 0.18), UR)

        # ValueTracker for Degrees of Freedom df
        df_tracker = ValueTracker(1.0)

        # Dynamic t-curve
        dynamic_t = always_redraw(
            lambda: axes.plot(
                lambda x: stats.t.pdf(x, df=max(df_tracker.get_value(), 0.5)),
                x_range=[-3.8, 3.8],
                color=BARLEY_GOLD,
                stroke_width=3.5
            )
        )

        df_box = RoundedRectangle(corner_radius=0.15, width=4.0, height=0.75, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=1.2).move_to(RIGHT * 3.2 + UP * 2.4)
        df_title = Text("Degrees of Freedom: ν = ", font=FONT_TITLE, font_size=16, color=TEXT_MAIN).move_to(df_box.get_left() + RIGHT * 1.5)
        df_num = DecimalNumber(1.0, num_decimal_places=1, font_size=20, color=BARLEY_GOLD).next_to(df_title, RIGHT, buff=0.1)
        df_num.add_updater(lambda d: d.set_value(df_tracker.get_value()))
        df_display = VGroup(df_box, df_title, df_num)

        # 1. Anthem explosion (94.14s -> 101.08s = 6.94s)
        self.play(
            Create(axes),
            Create(z_curve),
            Write(z_lbl),
            FadeIn(df_display),
            Create(dynamic_t),
            run_time=3.5
        )
        self.wait(3.44)

        # 2. Dynamic df sweep 1 -> 30 (101.08s -> 112.68s = 11.60s)
        self.play(
            df_tracker.animate.set_value(2.0),
            run_time=2.0,
            rate_func=linear
        )
        self.play(
            df_tracker.animate.set_value(5.0),
            run_time=2.5,
            rate_func=linear
        )
        self.play(
            df_tracker.animate.set_value(15.0),
            run_time=2.5,
            rate_func=linear
        )
        self.play(
            df_tracker.animate.set_value(30.0),
            run_time=2.5,
            rate_func=smooth
        )

        converge_text = Text("As df increases, Student's t converges to Normal!", font=FONT_BODY, font_size=16, color=SUCCESS_GREEN).move_to(DOWN * 2.7)
        self.play(
            Write(converge_text),
            run_time=1.5
        )
        self.wait(0.60)
