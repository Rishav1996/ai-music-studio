"""Scene 06: Verse 3 — The Small Sample Proof (Formula-to-Flow)
Duration: 14.60 seconds (112.68s -> 127.28s)
High-octane mathematical speed (300 -> 472 WPM).
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *

class Scene06Verse3Proof(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # Card Container
        bg_card = create_glass_card(width=13, height=7.2, fill_opacity=0.35)
        self.add(bg_card)

        # Header
        header = create_header("Formula-to-Flow Proof", "The Exact Derivation of Student's t-Statistic")
        self.add(header)

        # Step 1: Sample Mean X-Bar (112.68s -> 115.44s = 2.76s)
        step1_box = RoundedRectangle(corner_radius=0.15, width=5.6, height=1.35, fill_color=BG_CARD, fill_opacity=0.92, stroke_color=OXFORD_BLUE, stroke_width=1.5).move_to(LEFT * 3.3 + UP * 0.7)
        step1_lbl = Text("1. Sample Mean:", font_size=14, color=OXFORD_BLUE).move_to(step1_box.get_top() + DOWN * 0.22)
        step1_tex = MathTex(r"\bar{X} = \frac{1}{n}\sum_{i=1}^n X_i", font_size=24, color=TEXT_MAIN).next_to(step1_lbl, DOWN, buff=0.1)

        self.play(
            Create(step1_box),
            Write(step1_lbl),
            Write(step1_tex),
            run_time=2.0
        )
        self.wait(0.76)

        # Step 2: Distance from Hypothesized Mean (X-bar - mu) (115.44s -> 118.64s = 3.20s)
        step2_box = RoundedRectangle(corner_radius=0.15, width=5.6, height=1.35, fill_color=BG_CARD, fill_opacity=0.92, stroke_color=AMBER_GOLD, stroke_width=1.5).move_to(RIGHT * 3.3 + UP * 0.7)
        step2_lbl = Text("2. Hypothesized Deviation:", font_size=14, color=AMBER_GOLD).move_to(step2_box.get_top() + DOWN * 0.22)
        step2_tex = MathTex(r"\text{Numerator} = (\bar{X} - \mu)", font_size=24, color=BARLEY_GOLD).next_to(step2_lbl, DOWN, buff=0.1)

        self.play(
            Create(step2_box),
            Write(step2_lbl),
            Write(step2_tex),
            run_time=2.2
        )
        self.wait(1.00)

        # Step 3: Standard Error of the Mean s / sqrt(n) (118.64s -> 121.28s = 2.64s)
        step3_box = RoundedRectangle(corner_radius=0.15, width=5.6, height=1.35, fill_color=BG_CARD, fill_opacity=0.92, stroke_color=SUCCESS_GREEN, stroke_width=1.5).move_to(LEFT * 3.3 + DOWN * 1.1)
        step3_lbl = Text("3. Sample Standard Error (SE):", font_size=14, color=SUCCESS_GREEN).move_to(step3_box.get_top() + DOWN * 0.22)
        step3_tex = MathTex(r"SE = \frac{s}{\sqrt{n}} = \frac{\sqrt{\frac{\sum (X_i - \bar{X})^2}{n-1}}}{\sqrt{n}}", font_size=20, color=TEXT_MAIN).next_to(step3_lbl, DOWN, buff=0.1)

        self.play(
            Create(step3_box),
            Write(step3_lbl),
            Write(step3_tex),
            run_time=2.0
        )
        self.wait(0.64)

        # Step 4: Degrees of Freedom df = n - 1 (121.28s -> 124.60s = 3.32s)
        step4_box = RoundedRectangle(corner_radius=0.15, width=5.6, height=1.35, fill_color=BG_CARD, fill_opacity=0.92, stroke_color=ACCENT_CYAN, stroke_width=1.5).move_to(RIGHT * 3.3 + DOWN * 1.1)
        step4_lbl = Text("4. Degrees of Freedom:", font_size=14, color=ACCENT_CYAN).move_to(step4_box.get_top() + DOWN * 0.22)
        step4_tex = MathTex(r"df = n - 1 \quad \text{(Tail Spreading Parameter)}", font_size=19, color=ACCENT_CYAN).next_to(step4_lbl, DOWN, buff=0.1)

        self.play(
            Create(step4_box),
            Write(step4_lbl),
            Write(step4_tex),
            run_time=2.2
        )
        self.wait(1.12)

        # Step 5: Master Climax — The Boxed t-Statistic (124.60s -> 127.28s = 2.68s)
        final_t_box = RoundedRectangle(
            corner_radius=0.25,
            width=8.8,
            height=2.4,
            fill_color=STOUT_DARK,
            fill_opacity=0.98,
            stroke_color=BARLEY_GOLD,
            stroke_width=3
        ).move_to(DOWN * 0.2)

        final_t_tex = MathTex(
            r"t = \frac{\bar{X} - \mu}{\frac{s}{\sqrt{n}}} \sim t_{n-1}",
            font_size=42,
            color=BARLEY_GOLD
        ).move_to(final_t_box.get_center())

        self.play(
            FadeOut(step1_box), FadeOut(step1_lbl), FadeOut(step1_tex),
            FadeOut(step2_box), FadeOut(step2_lbl), FadeOut(step2_tex),
            FadeOut(step3_box), FadeOut(step3_lbl), FadeOut(step3_tex),
            FadeOut(step4_box), FadeOut(step4_lbl), FadeOut(step4_tex),
            FadeIn(final_t_box, scale=1.15),
            Write(final_t_tex),
            Flash(final_t_box, color=BARLEY_GOLD, line_length=0.4),
            run_time=1.8
        )
        self.wait(0.88)
