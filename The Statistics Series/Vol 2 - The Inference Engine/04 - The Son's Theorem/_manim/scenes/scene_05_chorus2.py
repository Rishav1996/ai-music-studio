"""Scene 05: The Error Trade-Off (Dynamic Threshold Sweep).
Chorus 2: Visualizing the inverse relationship between Type I (Alpha) and Type II (Beta) errors.
Duration: 17.28s.
"""

from manim import *
import numpy as np
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from theme import *
from audio_sync import audio_sync


class Scene05Chorus2(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header and Background Panel
        panel = create_content_panel()
        header = create_header("The Fundamental Error Trade-Off", "Shifting the Critical Threshold: You Cannot Minimize Both Simultaneously", color=AMBER_GOLD)
        badge = create_badge("ERROR DYNAMICS", color=AMBER_GOLD)

        self.play(FadeIn(panel, run_time=0.6), FadeIn(header, run_time=0.6), FadeIn(badge, run_time=0.6))

        # 2. Dual Normal Distribution Plot
        axes = Axes(
            x_range=[-4, 7, 1],
            y_range=[0, 0.45, 0.1],
            x_length=9.2,
            y_length=2.7,
            axis_config={"color": TEXT_MUTED, "stroke_width": 1.2},
            tips=False
        ).shift(UP * 0.05)

        # H0: Normal(0, 1), H1: Normal(2.6, 1)
        curve_h0 = axes.plot(lambda x: np.exp(-0.5 * x**2) / np.sqrt(2 * np.pi), color=PURPLE_TITAN, stroke_width=2.5)
        curve_h1 = axes.plot(lambda x: np.exp(-0.5 * (x - 2.6)**2) / np.sqrt(2 * np.pi), color=CYAN_RATIO, stroke_width=2.5)

        # Labels placed on the outer shoulders with clean glass cards (no collision with k* cutoff)
        bg_h0 = RoundedRectangle(corner_radius=0.08, width=2.4, height=0.42, fill_color=BG_CARD, fill_opacity=0.92, stroke_color=PURPLE_TITAN, stroke_width=1.0)
        t_h0 = MathTex(r"H_0: \text{Null } (\mu = 0)", font_size=13, color=PURPLE_TITAN)
        group_h0 = VGroup(bg_h0, t_h0).move_to(axes.c2p(-1.8, 0.32))

        bg_h1 = RoundedRectangle(corner_radius=0.08, width=2.8, height=0.42, fill_color=BG_CARD, fill_opacity=0.92, stroke_color=CYAN_RATIO, stroke_width=1.0)
        t_h1 = MathTex(r"H_1: \text{Alternative } (\mu = 2.6)", font_size=13, color=CYAN_RATIO)
        group_h1 = VGroup(bg_h1, t_h1).move_to(axes.c2p(4.4, 0.32))

        self.play(Create(axes), Create(curve_h0), Create(curve_h1), FadeIn(group_h0), FadeIn(group_h1), run_time=2.2)

        # 3. Critical Threshold Line c = 1.64
        c_val = 1.64
        crit_line = DashedLine(axes.c2p(c_val, 0), axes.c2p(c_val, 0.36), color=AMBER_GOLD, stroke_width=2.5, dash_length=0.1)
        bg_crit = RoundedRectangle(corner_radius=0.08, width=1.8, height=0.40, fill_color=BG_CARD, fill_opacity=0.92, stroke_color=AMBER_GOLD, stroke_width=1.0)
        t_crit = MathTex(r"k^* \text{ (Cutoff)}", font_size=13, color=AMBER_GOLD)
        crit_label = VGroup(bg_crit, t_crit).move_to(axes.c2p(c_val, 0.40))

        # Shaded Regions
        area_alpha = axes.get_area(curve_h0, x_range=[c_val, 4], color=ALPHA_RED, opacity=0.45)
        area_beta = axes.get_area(curve_h1, x_range=[-1, c_val], color=BETA_BLUE, opacity=0.35)
        area_power = axes.get_area(curve_h1, x_range=[c_val, 6], color=POWER_GREEN, opacity=0.4)

        bg_alpha = RoundedRectangle(corner_radius=0.08, width=1.7, height=0.40, fill_color=BG_CARD, fill_opacity=0.92, stroke_color=ALPHA_RED, stroke_width=1.0)
        t_alpha = MathTex(r"\alpha \text{ (Type I)}", font_size=13, color=ALPHA_RED)
        group_alpha = VGroup(bg_alpha, t_alpha).move_to(axes.c2p(2.8, 0.08))

        bg_beta = RoundedRectangle(corner_radius=0.08, width=1.7, height=0.40, fill_color=BG_CARD, fill_opacity=0.92, stroke_color=BETA_BLUE, stroke_width=1.0)
        t_beta = MathTex(r"\beta \text{ (Type II)}", font_size=13, color=BETA_BLUE)
        group_beta = VGroup(bg_beta, t_beta).move_to(axes.c2p(0.3, 0.08))

        self.play(
            Create(crit_line), FadeIn(crit_label),
            FadeIn(area_alpha), FadeIn(area_beta), FadeIn(area_power),
            FadeIn(group_alpha), FadeIn(group_beta),
            run_time=2.5
        )

        # 4. Insight Card: The Trade-off Rule
        info_card = RoundedRectangle(corner_radius=0.1, width=11.2, height=0.8, fill_color="#0f172a", fill_opacity=0.95, stroke_color=AMBER_GOLD, stroke_width=1.5).shift(DOWN * 2.15)
        info_txt = CleanText("If you push the boundary right to reduce Alpha (False Alarms), Beta (Missed Signals) surges!", font_size=12, color=AMBER_GOLD).move_to(info_card)
        info_group = VGroup(info_card, info_txt)

        self.play(FadeIn(info_group, shift=UP * 0.2), run_time=1.5)
        self.wait(8.8)

        # Fade out
        self.play(
            FadeOut(axes), FadeOut(curve_h0), FadeOut(curve_h1), FadeOut(group_h0), FadeOut(group_h1),
            FadeOut(crit_line), FadeOut(crit_label), FadeOut(area_alpha), FadeOut(area_beta), FadeOut(area_power),
            FadeOut(group_alpha), FadeOut(group_beta), FadeOut(info_group),
            run_time=1.5
        )
        self.wait(0.18)
