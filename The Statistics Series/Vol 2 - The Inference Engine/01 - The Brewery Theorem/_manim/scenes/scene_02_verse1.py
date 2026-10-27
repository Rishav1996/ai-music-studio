"""Scene 02: Verse 1 — The Brewery & Six Grains
Duration: 32.39 seconds (15.07s -> 47.46s)
"""

from manim import *
import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *

class Scene02Verse1(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # Background Card
        bg_card = create_glass_card(width=13, height=7.2, fill_opacity=0.3)
        self.add(bg_card)

        # Header
        header = create_header("The Oxford Chemist at Guinness", "1899 · The Small Sample Dilemma")
        self.add(header)

        # 1. Oxford & Crop Yields (15.07s -> 23.09s = 8.02s)
        axes = Axes(
            x_range=[10, 20, 2],
            y_range=[0, 8, 2],
            x_length=5.6,
            y_length=3.4,
            axis_config={"include_numbers": True, "color": ACCENT_CYAN, "font_size": 18},
            tips=False
        ).shift(LEFT * 3.3 + DOWN * 0.5)
        
        axes_label = axes.get_axis_labels(
            x_label=Text("Barley Moisture (%)", font_size=14, color=TEXT_MAIN),
            y_label=Text("Freq", font_size=14, color=TEXT_MAIN)
        )

        # Draw histogram bars for moisture yield
        bar_data = [
            (11, 2, BARLEY_GOLD),
            (13, 5, AMBER_GOLD),
            (15, 7, ALE_GLOW),
            (17, 4, STOUT_DARK),
            (19, 1, TEXT_MUTED)
        ]
        bars = VGroup()
        for x_val, height_val, col in bar_data:
            b = Rectangle(
                width=0.7,
                height=height_val * (3.4 / 8.0),
                fill_color=col,
                fill_opacity=0.85,
                stroke_color=TEXT_MAIN,
                stroke_width=1
            )
            pt = axes.c2p(x_val, 0)
            b.move_to(pt + UP * (b.height / 2))
            bars.add(b)

        yield_label = Text("Guinness Malt Quality Control", font=FONT_BODY, font_size=18, color=AMBER_GOLD).next_to(axes, UP, buff=0.2)

        self.play(
            Create(axes),
            Write(axes_label),
            Write(yield_label),
            run_time=2.5
        )
        self.play(
            LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.2),
            run_time=3.0
        )
        self.wait(2.52)

        # 2. Large Sample Z-Test Requirement (23.09s -> 31.11s = 8.02s)
        formula_box = RoundedRectangle(
            corner_radius=0.2,
            width=5.6,
            height=4.2,
            fill_color=BG_CARD,
            fill_opacity=0.95,
            stroke_color=AMBER_GOLD,
            stroke_width=1.5
        ).shift(RIGHT * 3.3 + DOWN * 0.4)

        z_title = Text("Classical Large-Sample Formula", font=FONT_TITLE, font_size=18, color=OXFORD_BLUE).move_to(formula_box.get_top() + DOWN * 0.4)
        z_formula = MathTex(
            r"Z = \frac{\bar{X} - \mu}{\sigma / \sqrt{n}}",
            font_size=32,
            color=TEXT_MAIN
        ).next_to(z_title, DOWN, buff=0.35)

        z_problem = VGroup(
            Text("Fatal Flaw in Small Samples:", font_size=14, weight=BOLD, color=FISHER_RED),
            MathTex(r"\sigma \text{ (True Variance) is UNKNOWN!}", font_size=17, color=FISHER_RED)
        ).arrange(DOWN, buff=0.12).next_to(z_formula, DOWN, buff=0.35)

        self.play(
            Create(formula_box),
            Write(z_title),
            Write(z_formula),
            run_time=3.2
        )
        self.play(
            FadeIn(z_problem, shift=UP*0.2),
            run_time=2.8
        )
        self.wait(2.02)

        # 3. Brewery Reality: n=6, n=4 (31.11s -> 39.13s = 8.02s)
        brewery_sample_box = VGroup(
            Text("Brewery Trial Batches:", font_size=16, color=AMBER_GOLD),
            MathTex(r"n = 6 \quad \text{or} \quad n = 4", font_size=28, color=BARLEY_GOLD),
            Text("Standard Z underestimates uncertainty!", font_size=13, color=FISHER_RED)
        ).arrange(DOWN, buff=0.15).next_to(z_formula, DOWN, buff=0.3)

        self.play(
            FadeOut(z_problem),
            FadeIn(brewery_sample_box, scale=1.05),
            Indicate(bars, color=BARLEY_GOLD),
            run_time=3.5
        )
        self.wait(4.52)

        # 4. Mapping the Small Sample Variance (39.13s -> 47.46s = 8.33s)
        new_label = Text("“Mapping the Variance of the Small”", font=FONT_TITLE, font_size=17, color=SUCCESS_GREEN).move_to(z_title.get_center())
        s_formula = MathTex(
            r"s^2 = \frac{\sum (X_i - \bar{X})^2}{n - 1}",
            font_size=32,
            color=SUCCESS_GREEN
        ).move_to(formula_box.get_center() + UP * 0.3)

        df_callout = VGroup(
            Text("Degrees of Freedom:", font_size=14, color=TEXT_MUTED),
            MathTex(r"df = n - 1", font_size=24, color=BARLEY_GOLD)
        ).arrange(DOWN, buff=0.1).next_to(s_formula, DOWN, buff=0.3)

        self.play(
            Transform(z_title, new_label),
            FadeOut(brewery_sample_box),
            ReplacementTransform(z_formula, s_formula),
            FadeIn(df_callout),
            run_time=2.8
        )
        self.play(
            Circumscribe(s_formula, color=SUCCESS_GREEN, buff=0.15),
            run_time=2.5
        )
        self.wait(3.03)
