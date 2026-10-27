"""Scene 08: The Cold Steel (Bridge).
Exact Duration: 9.36s.
The famous experimental post-mortem quote and the tragic human isolation of infallibility.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene08Bridge(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=FISHER_RED, stroke_opacity=0.4)
        self.add(card)

        header = create_header("THE COLD STEEL", "The Tragedy of Infallibility · 1938–1958", color=FISHER_RED)
        badge = create_badge("REFLECTION", color=FISHER_RED)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.0)

        # Center Quote Card
        q_box = RoundedRectangle(corner_radius=0.2, width=11.2, height=3.2, fill_color="#000000", fill_opacity=0.85, stroke_color=AMBER_GOLD, stroke_width=1.5).move_to(UP*0.3)
        
        q_text1 = Text('"To consult the statistician after an experiment is finished', font=FONT_TITLE, font_size=18, color=TEXT_MAIN, slant=ITALIC)
        q_text2 = Text('is often merely to ask him to conduct a post-mortem examination.', font=FONT_TITLE, font_size=18, color=TEXT_MAIN, slant=ITALIC)
        q_text3 = Text('He can perhaps say what the experiment died of."', font=FONT_TITLE, font_size=18, color=WHEAT_GOLD, slant=ITALIC)
        q_author = Text('— Sir Ronald A. Fisher (1938)', font=FONT_BODY, font_size=14, color=AMBER_GOLD)

        quote_group = VGroup(q_text1, q_text2, q_text3, q_author).arrange(DOWN, buff=0.18).move_to(q_box.get_center())

        sub_reflect = Text('"God, I was right about the math. I was just wrong about what matters."', font=FONT_BODY, font_size=15, color=FISHER_RED, slant=ITALIC).move_to(DOWN*2.3)

        # Animation locked to 9.36s
        # 0 - 4s: Quote appears
        self.play(FadeIn(q_box), Write(quote_group), run_time=3.0)

        # 4s - 7s: Reflection
        self.play(FadeIn(sub_reflect, shift=UP*0.2), run_time=2.0)

        # 7s - 9.36s: Resolve
        self.wait(3.36)  # Total = 1.0 + 3.0 + 2.0 + 3.36 = 9.36s
