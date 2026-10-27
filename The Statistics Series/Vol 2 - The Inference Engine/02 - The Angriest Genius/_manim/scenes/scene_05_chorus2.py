"""Scene 05: The Partition of Chaos (Chorus 2).
Exact Duration: 21.98s.
Visual Decomposition of Total Variance into Signal (Between) and Noise (Within).
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene05Chorus2(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=AMBER_GOLD)
        self.add(card)

        header = create_header("THE PARTITION OF CHAOS", "Decomposition of Total Variance · ANOVA", color=AMBER_GOLD)
        badge = create_badge("VARIANCE PARTITIONING", color=AMBER_GOLD)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Main Total Variance Bar
        total_bar = Rectangle(width=10.0, height=1.2, fill_color=EARTH_BROWN, fill_opacity=0.8, stroke_color=AMBER_GOLD, stroke_width=2).move_to(UP*1.2)
        total_label = Text("TOTAL SUM OF SQUARES (SS_Total)", font=FONT_TITLE, font_size=18, weight=BOLD, color=TEXT_MAIN).move_to(total_bar.get_center())
        total_group = VGroup(total_bar, total_label)

        # Splitting Arrow
        arrow_left = Arrow(start=UP*0.4 + LEFT*2.5, end=DOWN*0.5 + LEFT*2.5, color=SIGNAL_CYAN, stroke_width=3)
        arrow_right = Arrow(start=UP*0.4 + RIGHT*2.5, end=DOWN*0.5 + RIGHT*2.5, color=NOISE_GREY, stroke_width=3)

        # Split Sub-Bars
        # 1. Between-Group (Signal) - 65% width
        sig_bar = Rectangle(width=6.0, height=1.4, fill_color=SIGNAL_CYAN, fill_opacity=0.35, stroke_color=SIGNAL_CYAN, stroke_width=2.5).move_to(LEFT*2.0 + DOWN*1.5)
        sig_title = Text("TREATMENT EFFECT (SS_Between)", font=FONT_TITLE, font_size=14, weight=BOLD, color=SIGNAL_CYAN).move_to(sig_bar.get_center() + UP*0.25)
        sig_sub = Text("Real effect of varied agricultural fertilizers / factors", font=FONT_BODY, font_size=11, color=TEXT_MAIN).move_to(sig_bar.get_center() + DOWN*0.25)
        sig_group = VGroup(sig_bar, sig_title, sig_sub)

        # 2. Within-Group (Noise) - 35% width
        noise_bar = Rectangle(width=3.6, height=1.4, fill_color=NOISE_GREY, fill_opacity=0.35, stroke_color=NOISE_GREY, stroke_width=2.5).move_to(RIGHT*3.2 + DOWN*1.5)
        noise_title = Text("RANDOM ERROR (SS_Within)", font=FONT_TITLE, font_size=14, weight=BOLD, color=NOISE_GREY).move_to(noise_bar.get_center() + UP*0.25)
        noise_sub = Text("Uncontrolled soil & weather noise", font=FONT_BODY, font_size=11, color=TEXT_MUTED).move_to(noise_bar.get_center() + DOWN*0.25)
        noise_group = VGroup(noise_bar, noise_title, noise_sub)

        math_identity = MathTex(
            r"\text{SS}_{\text{Total}} = \text{SS}_{\text{Between}} + \text{SS}_{\text{Within}}",
            font_size=24, color=AMBER_GOLD
        ).move_to(DOWN*2.6)

        # Animation locked to 21.98s
        # 0 - 5s: Draw Total Bar
        self.play(Create(total_bar), Write(total_label), run_time=2.5)
        self.play(Indicate(total_group, color=WHEAT_GOLD), run_time=1.5)

        # 5s - 12s: Splitting into Signal and Noise
        self.play(Create(arrow_left), Create(arrow_right), run_time=1.5)
        self.play(FadeIn(sig_group, shift=DOWN*0.2), FadeIn(noise_group, shift=DOWN*0.2), run_time=2.5)

        # 12s - 17s: Mathematical identity
        self.play(Write(math_identity), run_time=2.0)
        self.play(Indicate(sig_group, color=SIGNAL_CYAN), run_time=2.0)

        # 17s - 21.98s: Resolve
        self.wait(7.98)  # Total = 1.5 + 2.5 + 1.5 + 1.5 + 2.5 + 2.0 + 2.0 + 7.98 = 21.98s
