"""Scene 07: The Most Powerful Test in Action.
Chorus 3: Optimal critical rejection region and peak statistical power.
Duration: 17.72s.
"""

from manim import *
import numpy as np
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from theme import *
from audio_sync import audio_sync


class Scene07Chorus3(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header and Background Panel
        panel = create_content_panel()
        header = create_header("The Optimal Decision Rule", "Critical Rejection Region • Maximizing Power (1 - Beta) for Fixed Alpha", color=AMBER_GOLD)
        badge = create_badge("MOST POWERFUL TEST", color=AMBER_GOLD)

        self.play(FadeIn(panel, run_time=0.6), FadeIn(header, run_time=0.6), FadeIn(badge, run_time=0.6))

        # 2. Dual Curves Plot
        axes = Axes(
            x_range=[-3, 6, 1],
            y_range=[0, 0.45, 0.1],
            x_length=9.2,
            y_length=2.6,
            axis_config={"color": TEXT_MUTED, "stroke_width": 1.2},
            tips=False
        ).shift(UP * 0.1)

        curve0 = axes.plot(lambda x: np.exp(-0.5 * x**2) / np.sqrt(2 * np.pi), color=PURPLE_TITAN, stroke_width=2.5)
        curve1 = axes.plot(lambda x: np.exp(-0.5 * (x - 2.8)**2) / np.sqrt(2 * np.pi), color=CYAN_RATIO, stroke_width=2.5)

        # Critical value c = 1.645 (alpha = 0.05)
        c_val = 1.645
        line_crit = DashedLine(axes.c2p(c_val, 0), axes.c2p(c_val, 0.36), color=AMBER_GOLD, stroke_width=2.5, dash_length=0.1)
        bg_crit = RoundedRectangle(corner_radius=0.08, width=2.3, height=0.40, fill_color=BG_CARD, fill_opacity=0.92, stroke_color=AMBER_GOLD, stroke_width=1.0)
        t_crit = MathTex(r"k^* \text{ (Optimal Cutoff)}", font_size=13, color=AMBER_GOLD)
        lbl_crit = VGroup(bg_crit, t_crit).move_to(axes.c2p(c_val, 0.40))

        # Shaded areas
        area_alpha = axes.get_area(curve0, x_range=[c_val, 3], color=ALPHA_RED, opacity=0.45)
        area_power = axes.get_area(curve1, x_range=[c_val, 6], color=POWER_GREEN, opacity=0.4)

        alpha_bg = RoundedRectangle(corner_radius=0.08, width=1.6, height=0.42, fill_color=BG_CARD, fill_opacity=0.92, stroke_color=ALPHA_RED, stroke_width=1.0)
        alpha_t = MathTex(r"\alpha = 0.05", font_size=14, color=ALPHA_RED)
        group_alpha = VGroup(alpha_bg, alpha_t).move_to(axes.c2p(2.2, 0.08))

        power_bg = RoundedRectangle(corner_radius=0.08, width=2.4, height=0.42, fill_color=BG_CARD, fill_opacity=0.92, stroke_color=POWER_GREEN, stroke_width=1.0)
        power_t = MathTex(r"\text{Power } (1 - \beta) = 0.88", font_size=14, color=POWER_GREEN)
        group_power = VGroup(power_bg, power_t).move_to(axes.c2p(3.6, 0.28))

        self.play(Create(axes), Create(curve0), Create(curve1), run_time=2.2)
        self.play(Create(line_crit), FadeIn(lbl_crit), FadeIn(area_alpha), FadeIn(area_power), FadeIn(group_alpha), FadeIn(group_power), run_time=2.8)

        # 3. Dynamic Bottom Banner
        pulse_box = RoundedRectangle(corner_radius=0.1, width=11.2, height=0.8, fill_color="#0f172a", fill_opacity=0.95, stroke_color=POWER_GREEN, stroke_width=1.5).shift(DOWN * 2.15)
        pulse_txt = CleanText("No other test can achieve higher power at this significance level. The lemma is proven.", font_size=12, color=TEXT_MAIN).move_to(pulse_box)
        pulse_group = VGroup(pulse_box, pulse_txt)

        self.play(FadeIn(pulse_group, shift=UP * 0.15), run_time=1.5)
        self.wait(8.7)

        # Fade out
        self.play(
            FadeOut(axes), FadeOut(curve0), FadeOut(curve1), FadeOut(line_crit), FadeOut(lbl_crit),
            FadeOut(area_alpha), FadeOut(area_power), FadeOut(group_alpha), FadeOut(group_power),
            FadeOut(pulse_group),
            run_time=1.5
        )
        self.wait(0.42)
