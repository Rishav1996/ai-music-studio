"""Scene 08: Bridge — The Unmarked Page
Duration: 13.96 seconds (153.52s -> 167.48s)
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *

class Scene08Bridge(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # Card Container
        bg_card = create_glass_card(width=13, height=7.2, fill_opacity=0.3)
        self.add(bg_card)

        # Header
        header = create_header("The Unmarked Page", "Philosophical Peace with Anonymity")
        self.add(header)

        # 1. The Quiet Question (153.52s -> 157.98s = 4.46s)
        question_text = Text(
            "“Do I mind that they don't know my face?\nI sit with the question like a small-sample case.”",
            font=FONT_TITLE,
            font_size=21,
            color=TEXT_MAIN,
            line_spacing=1.3
        ).move_to(UP * 1.4)

        self.play(
            FadeIn(question_text, shift=DOWN*0.15),
            run_time=2.8
        )
        self.wait(1.66)

        # 2. The Three Truths (157.98s -> 162.46s = 4.48s)
        t1 = VGroup(
            Text("✓", font_size=20, color=SUCCESS_GREEN),
            Text("The Work Was Done", font=FONT_BODY, font_size=16, color=TEXT_MAIN)
        ).arrange(RIGHT, buff=0.15)

        t2 = VGroup(
            Text("✓", font_size=20, color=ALE_GLOW),
            Text("The Beer Was Clear", font=FONT_BODY, font_size=16, color=TEXT_MAIN)
        ).arrange(RIGHT, buff=0.15)

        t3 = VGroup(
            Text("✓", font_size=20, color=BARLEY_GOLD),
            Text("The Math Was True", font=FONT_BODY, font_size=16, color=TEXT_MAIN)
        ).arrange(RIGHT, buff=0.15)

        truths_group = VGroup(t1, t2, t3).arrange(RIGHT, buff=0.5).move_to(ORIGIN)

        self.play(
            LaggedStart(*[FadeIn(t, shift=UP*0.15) for t in [t1, t2, t3]], lag_ratio=0.3),
            run_time=3.0
        )
        self.wait(1.48)

        # 3. The Lasting Truth (162.46s -> 167.48s = 5.02s)
        quote_box = RoundedRectangle(
            corner_radius=0.15,
            width=8.8,
            height=1.3,
            fill_color=BG_CARD,
            fill_opacity=0.95,
            stroke_color=AMBER_GOLD,
            stroke_width=1.5
        ).move_to(DOWN * 1.8)

        quote_text = Text(
            "“The name was just a wrapper on the trade...\nThe truth remains in every test they made.”",
            font=FONT_BODY,
            font_size=15,
            color=BARLEY_GOLD,
            line_spacing=1.2
        ).move_to(quote_box.get_center())

        self.play(
            Create(quote_box),
            Write(quote_text),
            run_time=3.2
        )
        self.wait(1.82)
