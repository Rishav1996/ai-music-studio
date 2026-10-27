"""Scene 03: The 2x2 Decision Matrix & Type I / Type II Errors.
Chorus 1: Walking between giants and formalizing decision theory.
Duration: 23.85s.
"""

from manim import *
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from theme import *
from audio_sync import audio_sync


class Scene03Chorus1(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header and Background Panel
        panel = create_content_panel()
        header = create_header("The 2x2 Decision Matrix", "Reality vs. Human Action • The Foundation of Hypothesis Testing", color=AMBER_GOLD)
        badge = create_badge("DECISION THEORY", color=AMBER_GOLD)

        self.play(FadeIn(panel, run_time=0.8), FadeIn(header, run_time=0.6), FadeIn(badge, run_time=0.6))

        # 2. Table Column Headers (Top)
        col_h0 = Text("State of Nature: H0 is True", font=FONT_TITLE, font_size=12, color=PURPLE_TITAN).shift(LEFT * 1.4 + UP * 1.3)
        col_h1 = Text("State of Nature: H1 is True", font=FONT_TITLE, font_size=12, color=CYAN_RATIO).shift(RIGHT * 2.9 + UP * 1.3)

        # Row Headers (Left)
        row_acc = Text("Retain H0\n(No Action)", font=FONT_TITLE, font_size=11, color=TEXT_MAIN, line_spacing=0.85).shift(LEFT * 4.8 + UP * 0.45)
        row_rej = Text("Reject H0\n(Action)", font=FONT_TITLE, font_size=11, color=AMBER_GOLD, line_spacing=0.85).shift(LEFT * 4.8 + DOWN * 0.85)

        # 4 Cells
        cell_w, cell_h = 4.0, 1.15

        # TL: Correct Retention
        box_tl = RoundedRectangle(corner_radius=0.1, width=cell_w, height=cell_h, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=POWER_GREEN, stroke_width=1.5).shift(LEFT * 1.4 + UP * 0.45)
        txt_tl_1 = Text("Correct Retention", font=FONT_BODY, font_size=12, color=POWER_GREEN)
        txt_tl_2 = MathTex(r"1 - \alpha \quad \text{(Confidence Level)}", font_size=16, color=TEXT_MUTED)
        group_tl = VGroup(box_tl, VGroup(txt_tl_1, txt_tl_2).arrange(DOWN, buff=0.08).move_to(box_tl))

        # TR: Type II Error (Beta)
        box_tr = RoundedRectangle(corner_radius=0.1, width=cell_w, height=cell_h, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=BETA_BLUE, stroke_width=1.5).shift(RIGHT * 2.9 + UP * 0.45)
        txt_tr_1 = Text("Type II Error (Beta)", font=FONT_BODY, font_size=12, color=BETA_BLUE)
        txt_tr_2 = Text("False Negative • Missed Discovery", font=FONT_BODY, font_size=11, color=TEXT_MUTED)
        group_tr = VGroup(box_tr, VGroup(txt_tr_1, txt_tr_2).arrange(DOWN, buff=0.08).move_to(box_tr))

        # BL: Type I Error (Alpha)
        box_bl = RoundedRectangle(corner_radius=0.1, width=cell_w, height=cell_h, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=ALPHA_RED, stroke_width=1.5).shift(LEFT * 1.4 + DOWN * 0.85)
        txt_bl_1 = Text("Type I Error (Alpha)", font=FONT_BODY, font_size=12, color=ALPHA_RED)
        txt_bl_2 = Text("False Positive • False Alarm", font=FONT_BODY, font_size=11, color=TEXT_MUTED)
        group_bl = VGroup(box_bl, VGroup(txt_bl_1, txt_bl_2).arrange(DOWN, buff=0.08).move_to(box_bl))

        # BR: Power (1 - Beta)
        box_br = RoundedRectangle(corner_radius=0.1, width=cell_w, height=cell_h, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=1.5).shift(RIGHT * 2.9 + DOWN * 0.85)
        txt_br_1 = Text("Statistical Power", font=FONT_BODY, font_size=12, color=AMBER_GOLD)
        txt_br_2 = MathTex(r"1 - \beta \quad \text{(Correct Detection)}", font_size=16, color=TEXT_MAIN)
        group_br = VGroup(box_br, VGroup(txt_br_1, txt_br_2).arrange(DOWN, buff=0.08).move_to(box_br))

        matrix_group = VGroup(col_h0, col_h1, row_acc, row_rej, group_tl, group_tr, group_bl, group_br)
        self.play(FadeIn(matrix_group, shift=UP * 0.2), run_time=2.5)

        # 3. Dynamic Highlights
        glow_bl = box_bl.copy().set_stroke(color=ALPHA_RED, width=3.5).set_fill(color=ALPHA_RED, opacity=0.2)
        glow_br = box_br.copy().set_stroke(color=AMBER_GOLD, width=3.5).set_fill(color=AMBER_GOLD, opacity=0.2)

        self.play(Transform(box_bl, glow_bl), run_time=1.2)
        self.wait(2.0)
        self.play(Transform(box_br, glow_br), run_time=1.2)
        self.wait(3.0)

        # 4. Bottom Rule Banner
        bottom_banner = RoundedRectangle(corner_radius=0.1, width=11.2, height=0.8, fill_color="#0f172a", fill_opacity=0.95, stroke_color=AMBER_GOLD, stroke_width=1.5).shift(DOWN * 2.1)
        banner_txt = CleanText("Egon's Principle: Fix the acceptable false alarm (Alpha), then Maximize Detection Power (1 - Beta)!", font_size=12, color=AMBER_GOLD).move_to(bottom_banner)
        banner_group = VGroup(bottom_banner, banner_txt)

        self.play(FadeIn(banner_group, shift=UP * 0.2), run_time=1.5)
        self.wait(10.1)

        # Fade out
        self.play(FadeOut(matrix_group), FadeOut(banner_group), run_time=1.2)
        self.wait(0.35)
