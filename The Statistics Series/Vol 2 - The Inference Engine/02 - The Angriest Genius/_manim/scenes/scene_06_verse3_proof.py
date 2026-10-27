"""Scene 06: The ANOVA Formula-to-Flow Proof (Verse 3).
Exact Duration: 22.00s.
Step-by-step mathematical derivation of the ANOVA Table, Mean Squares, and F-Statistic.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene06Verse3Proof(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=AMBER_GOLD)
        self.add(card)

        header = create_header("ANALYSIS OF VARIANCE (ANOVA)", "The Complete Formula-to-Flow Derivation", color=AMBER_GOLD)
        badge = create_badge("MATHEMATICAL PROOF", color=AMBER_GOLD)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Step 1: Sum of Squares
        step1_title = Text("Step 1: Partition Sum of Squares", font=FONT_TITLE, font_size=15, weight=BOLD, color=WHEAT_GOLD).move_to(UP*1.8 + LEFT*3.2)
        step1_math = MathTex(
            r"\text{SS}_{\text{Between}} = \sum_{j=1}^k n_j (\bar{x}_j - \bar{x})^2, \quad \text{SS}_{\text{Within}} = \sum_{j=1}^k \sum_{i=1}^{n_j} (x_{ij} - \bar{x}_j)^2",
            font_size=17, color=TEXT_MAIN
        ).next_to(step1_title, DOWN, buff=0.15)
        step1_group = VGroup(step1_title, step1_math)

        # Step 2: Degrees of Freedom & Mean Squares
        step2_title = Text("Step 2: Divide by Degrees of Freedom to find Mean Squares", font=FONT_TITLE, font_size=15, weight=BOLD, color=SIGNAL_CYAN).move_to(UP*0.2 + LEFT*1.8)
        step2_math = MathTex(
            r"\text{MS}_{\text{Between}} = \frac{\text{SS}_{\text{Between}}}{k - 1}, \qquad \text{MS}_{\text{Within}} = \frac{\text{SS}_{\text{Within}}}{N - k}",
            font_size=19, color=SIGNAL_CYAN
        ).next_to(step2_title, DOWN, buff=0.15)
        step2_group = VGroup(step2_title, step2_math)

        # Step 3: The Grand F-Ratio
        f_box = RoundedRectangle(corner_radius=0.15, width=9.5, height=1.6, fill_color="#000000", fill_opacity=0.85, stroke_color=FISHER_RED, stroke_width=2).move_to(DOWN*1.9)
        f_title = Text("Step 3: The Fisher F-Ratio (Signal / Noise)", font=FONT_TITLE, font_size=15, weight=BOLD, color=FISHER_RED).next_to(f_box.get_top(), DOWN, buff=0.18)
        f_math = MathTex(
            r"F = \frac{\text{MS}_{\text{Between}}}{\text{MS}_{\text{Within}}} = \frac{\text{Treatment Signal Variance}}{\text{Random Uncontrolled Noise}}",
            font_size=21, color=AMBER_GOLD
        ).next_to(f_title, DOWN, buff=0.15)
        f_group = VGroup(f_box, f_title, f_math)

        # Animation locked to 22.00s
        # 0 - 6s: Step 1
        self.play(FadeIn(step1_group, shift=UP*0.2), run_time=2.5)
        self.play(Indicate(step1_math, color=AMBER_GOLD), run_time=1.5)

        # 6s - 13s: Step 2 Mean Squares
        self.play(FadeIn(step2_group, shift=UP*0.2), run_time=2.5)
        self.play(Indicate(step2_math, color=WHEAT_GOLD), run_time=2.0)

        # 13s - 20s: Step 3 F-Ratio
        self.play(FadeIn(f_group, shift=UP*0.3), run_time=2.5)
        self.play(Indicate(f_math, color=SUCCESS_GREEN, scale_factor=1.05), run_time=2.5)

        # 20s - 22.00s: Resolve
        self.wait(7.00)  # Total = 1.5 + 2.5 + 1.5 + 2.5 + 2.0 + 2.5 + 2.5 + 7.00 = 22.00s
