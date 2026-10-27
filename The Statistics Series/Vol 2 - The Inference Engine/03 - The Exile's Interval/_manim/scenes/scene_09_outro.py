"""Scene 09: The Eternal Interval (Outro).
Exact Duration: 12.19s.
Berkeley 1981, 87 years of life, the academic feuds have faded to dust,
the confidence intervals outlive all battles of significance.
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

        header = create_header("THE ETERNAL INTERVAL", "Berkeley, California · 1981", color=AMBER_GOLD)
        badge = create_badge("EPILOGUE", color=AMBER_GOLD)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Legacy Card
        legacy_card = RoundedRectangle(corner_radius=0.18, width=10.5, height=4.2, fill_color="#070a12", fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=1.5).move_to(DOWN*0.3)

        t1 = Text("Jerzy Neyman (1894–1981)", font=FONT_TITLE, font_size=20, weight=BOLD, color=AMBER_GOLD).move_to(legacy_card.get_top() + DOWN*0.65)
        t2 = Text("87 Years of Life · Across Three Different Worlds", font=FONT_BODY, font_size=13, color=TEXT_MUTED).move_to(legacy_card.get_top() + DOWN*1.15)

        # Final Resolving Interval Graphic
        center_line = Line(LEFT*3.5 + DOWN*0.2, RIGHT*3.5 + DOWN*0.2, color=NEYMAN_BLUE, stroke_width=3.5)
        cap_l = Line(LEFT*3.5 + DOWN*0.5, LEFT*3.5 + UP*0.1, color=NEYMAN_BLUE, stroke_width=3.5)
        cap_r = Line(RIGHT*3.5 + DOWN*0.5, RIGHT*3.5 + UP*0.1, color=NEYMAN_BLUE, stroke_width=3.5)
        true_dot = Dot(DOWN*0.2, radius=0.1, color=AMBER_GOLD)
        dot_lbl = MathTex(r"\mu \text{ (Truth)}", font_size=16, color=AMBER_GOLD).next_to(true_dot, UP, buff=0.15)

        final_interval = VGroup(center_line, cap_l, cap_r, true_dot, dot_lbl).move_to(legacy_card.get_center() + DOWN*0.1)

        t3 = Text('"We cast our nets into the dark... and the intervals held true."', font=FONT_BODY, font_size=13, color=WARSAW_SEPIA, slant=ITALIC).move_to(legacy_card.get_bottom() + UP*0.5)

        legacy_group = VGroup(legacy_card, t1, t2, final_interval, t3)

        # Animation locked to 12.19s
        # 0 - 5.0s: Legacy card & resolving interval
        self.play(FadeIn(legacy_group, shift=UP*0.2), run_time=3.5)

        # 5.0 - 8.0s: Golden Pulse on True Dot
        self.play(Indicate(true_dot, color=WHEAT_GOLD, scale_factor=1.3), run_time=3.0)

        # 8.0 - 12.19s: Fade into peaceful silence
        self.wait(4.19)  # Total = 1.5 + 3.5 + 3.0 + 4.19 = 12.19s
