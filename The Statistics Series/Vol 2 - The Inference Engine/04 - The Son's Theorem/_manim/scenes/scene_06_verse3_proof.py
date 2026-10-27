"""Scene 06: The Neyman-Pearson Lemma (Step-by-Step Proof).
Verse 3: The Likelihood Ratio Test, fixing Alpha, and maximizing Power (1 - Beta).
Duration: 18.56s.
"""

from manim import *
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from theme import *
from audio_sync import audio_sync


class Scene06Verse3Proof(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header and Background Panel
        panel = create_content_panel()
        header = create_header("The Neyman-Pearson Lemma (1933)", "Mathematical Proof of the Most Powerful Decision Rule", color=AMBER_GOLD)
        badge = create_badge("FORMULA-TO-FLOW PROOF", color=AMBER_GOLD)

        self.play(FadeIn(panel, run_time=0.6), FadeIn(header, run_time=0.6), FadeIn(badge, run_time=0.6))

        # 2. Step 1: Competing Hypotheses
        step1_box = RoundedRectangle(corner_radius=0.1, width=10.8, height=0.9, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=PURPLE_TITAN, stroke_width=1.5).shift(UP * 1.4)
        step1_lbl = Text("Step 1: Competing Hypotheses", font=FONT_TITLE, font_size=11, color=PURPLE_TITAN)
        step1_math = MathTex(r"H_0: \theta = \theta_0 \quad (\text{Null State}) \qquad \text{vs.} \qquad H_1: \theta = \theta_1 \quad (\text{Alternative Discovery})", font_size=15, color=TEXT_MAIN)
        group_step1 = VGroup(step1_box, VGroup(step1_lbl, step1_math).arrange(DOWN, buff=0.08).move_to(step1_box))

        self.play(FadeIn(group_step1, shift=DOWN * 0.15), run_time=2.0)

        # 3. Step 2: Likelihood Ratio Test Statistic
        step2_box = RoundedRectangle(corner_radius=0.1, width=10.8, height=1.05, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=CYAN_RATIO, stroke_width=1.5).shift(UP * 0.3)
        step2_lbl = Text("Step 2: The Likelihood Ratio Test Criterion", font=FONT_TITLE, font_size=11, color=CYAN_RATIO)
        step2_math = MathTex(r"\Lambda(\mathbf{x}) = \frac{L(\theta_0 \mid \mathbf{x})}{L(\theta_1 \mid \mathbf{x})} = \frac{\prod_{i=1}^n f(x_i \mid \theta_0)}{\prod_{i=1}^n f(x_i \mid \theta_1)} \le k", font_size=16, color=CYAN_RATIO)
        group_step2 = VGroup(step2_box, VGroup(step2_lbl, step2_math).arrange(DOWN, buff=0.08).move_to(step2_box))

        self.play(FadeIn(group_step2, shift=DOWN * 0.15), run_time=2.5)

        # 4. Step 3: Calibrating for Fixed Alpha
        step3_box = RoundedRectangle(corner_radius=0.1, width=10.8, height=0.95, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=1.5).shift(DOWN * 0.85)
        step3_lbl = Text("Step 3: Calibrating Cutoff for Fixed Alpha", font=FONT_TITLE, font_size=11, color=AMBER_GOLD)
        step3_math = MathTex(r"R = \left\{ \mathbf{x} : \Lambda(\mathbf{x}) \le k \right\}, \quad \text{where } k \text{ satisfies } P(\mathbf{x} \in R \mid H_0) = \alpha", font_size=16, color=AMBER_GOLD)
        group_step3 = VGroup(step3_box, VGroup(step3_lbl, step3_math).arrange(DOWN, buff=0.08).move_to(step3_box))

        self.play(FadeIn(group_step3, shift=DOWN * 0.15), run_time=2.5)

        # 5. Step 4: The Theorem (Power Maximization)
        step4_box = RoundedRectangle(corner_radius=0.1, width=10.8, height=0.85, fill_color="#064e3b", fill_opacity=0.95, stroke_color=POWER_GREEN, stroke_width=2.0).shift(DOWN * 2.0)
        step4_txt = Text("Theorem: This Likelihood Ratio test maximizes Statistical Power (1 - Beta) for size Alpha!", font=FONT_BODY, font_size=11, color=TEXT_MAIN).move_to(step4_box)
        group_step4 = VGroup(step4_box, step4_txt)

        self.play(FadeIn(group_step4, shift=UP * 0.15), run_time=2.0)
        self.wait(6.0)

        # Fade out
        self.play(
            FadeOut(group_step1), FadeOut(group_step2), FadeOut(group_step3), FadeOut(group_step4),
            run_time=1.5
        )
        self.wait(0.46)
