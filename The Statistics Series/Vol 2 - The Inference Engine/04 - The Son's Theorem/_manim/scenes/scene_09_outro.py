"""Scene 09: 1980 London Hill & The Eternal Legacy.
Outro: The quiet theorem endures as the bedrock of modern decision theory.
Duration: 11.87s.
"""

from manim import *
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from theme import *
from audio_sync import audio_sync


class Scene09Outro(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header and Background Panel
        panel = create_content_panel()
        header = create_header("The Bedrock of Modern Choice", "University College London • 1980 • An Eternal Legacy", color=AMBER_GOLD)
        badge = create_badge("CODA", color=AMBER_GOLD)

        self.play(FadeIn(panel, run_time=0.5), FadeIn(header, run_time=0.5), FadeIn(badge, run_time=0.5))

        # 2. Tribute Monument
        tribute_box = RoundedRectangle(corner_radius=0.12, width=10.5, height=3.0, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=1.5).shift(DOWN * 0.05)
        
        name_txt = Text("Egon Sharpe Pearson", font=FONT_TITLE, font_size=18, color=AMBER_GOLD)
        dates_txt = Text("1895 – 1980", font=FONT_BODY, font_size=12, color=TEXT_MUTED)
        
        div_line = Line(LEFT * 3.5, RIGHT * 3.5, color=AMBER_GOLD, stroke_width=1.0)
        
        legacy1 = Text("• Co-inventor of the Neyman-Pearson Lemma (1933)", font=FONT_BODY, font_size=12, color=TEXT_MAIN)
        legacy2 = Text("• Creator of the Type I & Type II Error Framework (Alpha & Beta)", font=FONT_BODY, font_size=12, color=CYAN_RATIO)
        legacy3 = Text("• Editor of Biometrika for 30 Years (1936–1966)", font=FONT_BODY, font_size=12, color=TEXT_MAIN)
        legacy4 = Text("• The mathematical foundation of modern A/B testing, clinical trials, and AI decisions", font=FONT_BODY, font_size=11, color=POWER_GREEN)

        leg_group = VGroup(legacy1, legacy2, legacy3, legacy4).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        content = VGroup(name_txt, dates_txt, div_line, leg_group).arrange(DOWN, buff=0.12).move_to(tribute_box)
        tribute_group = VGroup(tribute_box, content)

        self.play(FadeIn(tribute_group, shift=UP * 0.2), run_time=2.0)

        # 3. Final Closing Quote
        closing_box = RoundedRectangle(corner_radius=0.1, width=10.5, height=0.8, fill_color="#0f172a", fill_opacity=0.95, stroke_color=CYAN_RATIO, stroke_width=1.5).shift(DOWN * 2.1)
        closing_txt = Text('"The quiet theorem of the son is the bedrock of modern choice."', font=FONT_TITLE, font_size=14, slant=ITALIC, color=AMBER_GOLD).move_to(closing_box)
        closing_group = VGroup(closing_box, closing_txt)

        self.play(FadeIn(closing_group, shift=UP * 0.15), run_time=1.5)
        self.wait(4.5)

        # Final fade out
        self.play(FadeOut(tribute_group), FadeOut(closing_group), FadeOut(panel), FadeOut(header), FadeOut(badge), run_time=1.8)
        self.wait(0.37)
