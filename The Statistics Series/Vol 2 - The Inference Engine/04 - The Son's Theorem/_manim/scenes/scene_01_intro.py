"""Scene 01: Atmospheric Prologue & The Towering Shadow.
Living in Karl Pearson's shadow, Egon's quiet nature, and meeting Jerzy Neyman.
Duration: 18.01s.
"""

from manim import *
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from theme import *
from audio_sync import audio_sync


class Scene01Intro(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header and Background Panel
        panel = create_content_panel()
        header = create_header("The Quiet Son's Shadow", "University College London • 1920s", color=AMBER_GOLD)
        badge = create_badge("PROLOGUE", color=AMBER_GOLD)

        self.play(FadeIn(panel, run_time=0.8), FadeIn(header, run_time=0.6), FadeIn(badge, run_time=0.6))

        # 2. Karl Pearson Card (Left)
        karl_box = RoundedRectangle(corner_radius=0.12, width=5.2, height=2.9, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=PURPLE_TITAN, stroke_width=1.5).shift(LEFT * 3.3 + UP * 0.4)
        karl_title = Text("Karl Pearson (1857–1936)", font=FONT_TITLE, font_size=14, color=PURPLE_TITAN)
        karl_desc = Text("The Iron Titan of UCL\nFounder of Biometrics & Correlation", font=FONT_BODY, font_size=12, color=TEXT_MUTED, line_spacing=0.85)
        corr_formula = MathTex(r"r = \frac{\sum (x - \bar{x})(y - \bar{y})}{\sqrt{\sum (x - \bar{x})^2 \sum (y - \bar{y})^2}}", font_size=21, color=PURPLE_TITAN)
        
        karl_content = VGroup(karl_title, karl_desc, corr_formula).arrange(DOWN, buff=0.18).move_to(karl_box)
        karl_group = VGroup(karl_box, karl_content)

        # 3. Egon Pearson Card (Right)
        egon_box = RoundedRectangle(corner_radius=0.12, width=5.2, height=2.9, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=1.5).shift(RIGHT * 3.3 + UP * 0.4)
        egon_title = Text("Egon S. Pearson (1895–1980)", font=FONT_TITLE, font_size=14, color=AMBER_GOLD)
        egon_desc = Text("Quiet, reflective, seeking truth\nRefusing the mantle of conflict", font=FONT_BODY, font_size=12, color=TEXT_MUTED, line_spacing=0.85)
        quote = Text('"Significant or not was not enough...\nwe needed rules of action."', font=FONT_BODY, font_size=11, slant=ITALIC, color=AMBER_GOLD, line_spacing=0.85)
        
        egon_content = VGroup(egon_title, egon_desc, quote).arrange(DOWN, buff=0.18).move_to(egon_box)
        egon_group = VGroup(egon_box, egon_content)

        conn_arrow = DoubleArrow(karl_box.get_right(), egon_box.get_left(), buff=0.25, color=TEXT_MUTED, stroke_width=2)

        self.play(FadeIn(karl_group, shift=UP * 0.2), FadeIn(egon_group, shift=UP * 0.2), Create(conn_arrow), run_time=3.0)
        self.wait(2.5)

        # 4. Partnership Banner (Bottom)
        collab_banner = RoundedRectangle(corner_radius=0.12, width=11.2, height=1.0, fill_color="#0f172a", fill_opacity=0.95, stroke_color=CYAN_RATIO, stroke_width=1.5).shift(DOWN * 2.15)
        collab_txt = Text("1926–1933: Jerzy Neyman Arrives in London • Late-Night UCL Partnership", font=FONT_BODY, font_size=12, color=TEXT_MAIN)
        collab_sub = Text("Building the Mathematics of Choice: Balancing False Alarms and Missed Truths", font=FONT_BODY, font_size=11, color=CYAN_RATIO)
        collab_content = VGroup(collab_txt, collab_sub).arrange(DOWN, buff=0.08).move_to(collab_banner)
        collab_group = VGroup(collab_banner, collab_content)

        self.play(FadeIn(collab_group, shift=UP * 0.2), run_time=2.0)
        self.wait(7.0)

        # Fade out
        self.play(FadeOut(karl_group), FadeOut(egon_group), FadeOut(conn_arrow), FadeOut(collab_group), run_time=1.5)
        self.wait(0.41)
