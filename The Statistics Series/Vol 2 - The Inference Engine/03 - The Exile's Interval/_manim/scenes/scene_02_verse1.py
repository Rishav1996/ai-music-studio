"""Scene 02: Rules of Inductive Action (Verse 1).
Exact Duration: 19.89s.
London 1934, collaboration with Egon Pearson, Decision Matrix, Type I (alpha) and Type II (beta) errors.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene02Verse1(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=NEYMAN_BLUE)
        self.add(card)

        header = create_header("RULES OF INDUCTIVE ACTION", "Neyman-Pearson Framework · London 1934", color=NEYMAN_BLUE)
        badge = create_badge("VERSE 1", color=NEYMAN_BLUE)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # 2x2 Decision Table Layout
        table_box = RoundedRectangle(corner_radius=0.15, width=9.5, height=4.5, fill_color="#070a12", fill_opacity=0.85, stroke_color=SLATE_ACCENT, stroke_width=1.5).move_to(DOWN*0.3)
        
        # Grid lines inside
        h_line = Line(table_box.get_left() + UP*0.6, table_box.get_right() + UP*0.6, color=SLATE_ACCENT, stroke_width=1.5)
        v_line = Line(table_box.get_top() + RIGHT*0.4, table_box.get_bottom() + RIGHT*0.4, color=SLATE_ACCENT, stroke_width=1.5)

        # Labels
        col1_lbl = Text("DECISION: RETAIN H₀", font=FONT_BODY, font_size=13, weight=BOLD, color=TEXT_MAIN).move_to(table_box.get_top() + LEFT*2.2 + DOWN*0.4)
        col2_lbl = Text("DECISION: REJECT H₀", font=FONT_BODY, font_size=13, weight=BOLD, color=TEXT_MAIN).move_to(table_box.get_top() + RIGHT*2.6 + DOWN*0.4)

        row1_lbl = Text("TRUTH: H₀ TRUE", font=FONT_BODY, font_size=12, weight=BOLD, color=TEXT_MUTED).move_to(table_box.get_left() + RIGHT*1.0 + UP*1.2)
        row2_lbl = Text("TRUTH: H₀ FALSE", font=FONT_BODY, font_size=12, weight=BOLD, color=TEXT_MUTED).move_to(table_box.get_left() + RIGHT*1.0 + DOWN*1.1)

        # Cell contents
        c_correct1 = VGroup(
            Text("Correct Decision (Confidence)", font=FONT_BODY, font_size=13, color=SUCCESS_GREEN, weight=BOLD),
            MathTex(r"\text{Probability } = 1 - \alpha \quad (0.95)", font_size=17, color=AMBER_GOLD)
        ).arrange(DOWN, buff=0.1).move_to(table_box.get_center() + LEFT*2.2 + UP*0.0)

        c_type1 = VGroup(
            Text("Type I Error (False Alarm)", font=FONT_BODY, font_size=13, color=REJECT_RED, weight=BOLD),
            MathTex(r"\text{Significance } = \alpha \quad (0.05)", font_size=17, color=REJECT_RED)
        ).arrange(DOWN, buff=0.1).move_to(table_box.get_center() + RIGHT*2.6 + UP*0.0)

        c_type2 = VGroup(
            Text("Type II Error (Missed Effect)", font=FONT_BODY, font_size=13, color=AMBER_GOLD, weight=BOLD),
            MathTex(r"\text{Probability } = \beta", font_size=17, color=AMBER_GOLD)
        ).arrange(DOWN, buff=0.1).move_to(table_box.get_center() + LEFT*2.2 + DOWN*1.4)

        c_correct2 = VGroup(
            Text("Statistical Power (Detection)", font=FONT_BODY, font_size=13, color=NEYMAN_BLUE, weight=BOLD),
            MathTex(r"\text{Power } = 1 - \beta", font_size=17, color=NEYMAN_BLUE)
        ).arrange(DOWN, buff=0.1).move_to(table_box.get_center() + RIGHT*2.6 + DOWN*1.4)

        grid_group = VGroup(table_box, h_line, v_line, col1_lbl, col2_lbl)

        # Animation locked to 19.89s
        # 0 - 5.0s: Display Matrix Framework
        self.play(FadeIn(grid_group), FadeIn(row1_lbl), FadeIn(row2_lbl), run_time=3.5)

        # 5.0 - 8.5s: Type I & Confidence Cells
        self.play(FadeIn(c_correct1), FadeIn(c_type1), run_time=3.5)

        # 8.5 - 12.0s: Type II & Power Cells
        self.play(FadeIn(c_type2), FadeIn(c_correct2), run_time=3.5)

        # 12.0 - 14.5s: Emphasize 1 - alpha = 0.95 (The core foundation of Confidence Intervals)
        self.play(Indicate(c_correct1, color=AMBER_GOLD, scale_factor=1.1), run_time=2.5)

        # 14.5 - 19.89s: Wait out the verse
        self.wait(5.39)  # Total = 1.5 + 3.5 + 3.5 + 3.5 + 2.5 + 5.39 = 19.89s
