"""Scene 08: Inductive Behavior (Bridge).
Exact Duration: 10.00s.
Neyman's core philosophy: Statistics as a guide for ethical human action under uncertainty,
not infallible dogma. '95% of hope is enough to make it right.'
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene08Bridge(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=WARSAW_SEPIA)
        self.add(card)

        header = create_header("INDUCTIVE BEHAVIOR", "Action Under Uncertainty · Neyman's Philosophy", color=WARSAW_SEPIA)
        badge = create_badge("BRIDGE", color=WARSAW_SEPIA)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Center philosophical card
        quote_card = RoundedRectangle(corner_radius=0.18, width=10.5, height=4.2, fill_color="#070a12", fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=2).move_to(DOWN*0.3)
        
        q1 = Text('"Statistics is not about what we are forced to believe.', font=FONT_BODY, font_size=15, color=TEXT_MAIN, slant=ITALIC).move_to(quote_card.get_top() + DOWN*0.7)
        q2 = Text('It is about how we must act under uncertainty."', font=FONT_BODY, font_size=15, color=TEXT_MAIN, slant=ITALIC).move_to(quote_card.get_top() + DOWN*1.15)
        
        div = Line(quote_card.get_left() + RIGHT*0.8 + DOWN*0.3, quote_card.get_right() + LEFT*0.8 + DOWN*0.3, color=SLATE_ACCENT, stroke_width=1)

        q3 = Text('"We live inside the interval between the dark and light...', font=FONT_BODY, font_size=15, weight=BOLD, color=NEYMAN_BLUE).move_to(quote_card.get_top() + DOWN*2.3)
        q4 = Text('and ninety-five percent of hope is enough to make it right."', font=FONT_BODY, font_size=16, weight=BOLD, color=AMBER_GOLD).move_to(quote_card.get_top() + DOWN*2.85)
        
        author = Text("— Jerzy Neyman (1894–1981)", font=FONT_BODY, font_size=13, color=TEXT_MUTED).move_to(quote_card.get_bottom() + UP*0.45)

        quote_group = VGroup(quote_card, q1, q2, div, q3, q4, author)

        # Animation locked to 10.00s
        # 0 - 5.0s: Display Quote Card
        self.play(FadeIn(quote_group, shift=UP*0.2), run_time=3.5)

        # 5.0 - 7.5s: Pulse 95% of Hope Line
        self.play(Indicate(q4, color=WHEAT_GOLD, scale_factor=1.05), run_time=2.5)

        # 7.5 - 10.00s: Hold
        self.wait(2.50)  # Total = 1.5 + 3.5 + 2.5 + 2.50 = 10.00s
