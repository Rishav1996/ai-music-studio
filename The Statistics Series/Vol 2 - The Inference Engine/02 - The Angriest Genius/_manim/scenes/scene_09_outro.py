"""Scene 09: The Immortal Foundation (Outro).
Exact Duration: 14.78s.
Adelaide 1962, the enduring monument of modern inference across all of human science.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene09Outro(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=AMBER_GOLD)
        self.add(card)

        header = create_header("THE IMMORTAL FOUNDATION", "Ronald Aylmer Fisher · 1890–1962", color=AMBER_GOLD)
        badge = create_badge("LEGACY", color=AMBER_GOLD)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.2)

        # Center Summary Card
        center_box = RoundedRectangle(corner_radius=0.18, width=10.8, height=4.2, fill_color=BG_CARD, fill_opacity=0.85, stroke_color=AMBER_GOLD, stroke_width=1.5).move_to(DOWN*0.1)

        t_monument = Text("THE INFERENCE ENGINE OF MODERN SCIENCE", font=FONT_TITLE, font_size=18, weight=BOLD, color=WHEAT_GOLD).next_to(center_box.get_top(), DOWN, buff=0.3)

        pillars = VGroup(
            VGroup(Dot(color=SIGNAL_CYAN), Text("Analysis of Variance (ANOVA) & F-Test", font=FONT_BODY, font_size=14, color=TEXT_MAIN)).arrange(RIGHT, buff=0.2),
            VGroup(Dot(color=WHEAT_GOLD), Text("Maximum Likelihood Estimation (MLE)", font=FONT_BODY, font_size=14, color=TEXT_MAIN)).arrange(RIGHT, buff=0.2),
            VGroup(Dot(color=SUCCESS_GREEN), Text("Randomized Controlled Trials & Latin Squares", font=FONT_BODY, font_size=14, color=TEXT_MAIN)).arrange(RIGHT, buff=0.2),
            VGroup(Dot(color=FISHER_RED), Text("Formalization of the Null Hypothesis & p-Values", font=FONT_BODY, font_size=14, color=TEXT_MAIN)).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(t_monument, DOWN, buff=0.25)

        closing_line = Text("Every laboratory in the world runs on the grids he drew.", font=FONT_BODY, font_size=14, color=TEXT_MUTED, slant=ITALIC).next_to(center_box, DOWN, buff=0.25)

        # Animation locked to 14.78s
        # 0 - 5s: Center Box & Title
        self.play(FadeIn(center_box), Write(t_monument), run_time=2.5)

        # 5s - 10s: Pillars emerge
        self.play(FadeIn(pillars, shift=UP*0.2), run_time=3.0)
        self.play(Write(closing_line), run_time=2.0)

        # 10s - 14.78s: Final fade & resolve
        self.wait(6.08)  # Total = 1.2 + 2.5 + 3.0 + 2.0 + 6.08 = 14.78s
