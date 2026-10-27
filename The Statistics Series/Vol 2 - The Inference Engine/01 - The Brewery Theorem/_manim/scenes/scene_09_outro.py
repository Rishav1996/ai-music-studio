"""Scene 09: Outro — 1937 & The Immortal Pseudonym
Duration: 12.91 seconds (167.48s -> 180.39s)
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *

class Scene09Outro(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # Card Container
        bg_card = create_glass_card(width=13, height=7.2, fill_opacity=0.35)
        self.add(bg_card)

        # Header
        header = create_header("The Immortal Legacy", "1937 · English Soil & Global Science")
        self.add(header)

        # 1. 1937 Memorial Lines (167.48s -> 175.18s = 7.70s)
        memorial_text = VGroup(
            Text("Nineteen thirty-seven.", font=FONT_TITLE, font_size=20, color=TEXT_MUTED),
            Text("They buried me in English soil as William Sealy Gosset.", font=FONT_BODY, font_size=18, color=TEXT_MAIN),
            Text("And in every classroom across the world...", font=FONT_BODY, font_size=18, color=TEXT_MUTED),
            Text("the printed page still says:", font=FONT_BODY, font_size=18, color=TEXT_MAIN)
        ).arrange(DOWN, buff=0.25).move_to(UP * 0.4)

        self.play(
            LaggedStart(*[FadeIn(line, shift=DOWN*0.15) for line in memorial_text], lag_ratio=0.25),
            run_time=5.0
        )
        self.wait(2.70)

        # 2. Final Pseudonym Flash: STUDENT (175.18s -> 180.39s = 5.21s)
        student_final = Text(
            "Student.",
            font=FONT_TITLE,
            font_size=60,
            weight=BOLD,
            color=BARLEY_GOLD
        )
        student_sub = Text("William Sealy Gosset · 1876 – 1937", font=FONT_BODY, font_size=17, color=AMBER_GOLD)
        student_paper = Text("Biometrika (1908) · The Probable Error of a Mean", font=FONT_BODY, font_size=14, color=TEXT_MUTED)

        student_box = RoundedRectangle(
            corner_radius=0.25,
            width=8.8,
            height=2.8,
            fill_color=STOUT_DARK,
            fill_opacity=0.98,
            stroke_color=BARLEY_GOLD,
            stroke_width=2.5
        ).move_to(DOWN * 0.2)

        student_group = VGroup(student_final, student_sub, student_paper).arrange(DOWN, buff=0.2).move_to(student_box.get_center())

        self.play(
            FadeOut(memorial_text),
            FadeIn(student_box, scale=1.15),
            FadeIn(student_group, scale=1.1),
            Flash(student_box, color=BARLEY_GOLD, line_length=0.4),
            run_time=2.2
        )
        self.wait(3.01)
