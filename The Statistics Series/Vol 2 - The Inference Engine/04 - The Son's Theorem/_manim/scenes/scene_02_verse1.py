"""Scene 02: The Academic Crossfire & The Need for Rules of Action.
The Pearson vs. Fisher war at UCL and the birth of decision theory.
Duration: 30.34s.
"""

from manim import *
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from theme import *
from audio_sync import audio_sync


class Scene02Verse1(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header and Background Panel
        panel = create_content_panel()
        header = create_header("The Academic Crossfire", "UCL Hallways • The Pearson-Fisher War vs. The Quiet Room", color=AMBER_GOLD)
        badge = create_badge("HISTORICAL CONTEXT", color=AMBER_GOLD)

        self.play(FadeIn(panel, run_time=0.8), FadeIn(header, run_time=0.6), FadeIn(badge, run_time=0.6))

        # 2. Karl vs Fisher Cards (Top Row)
        karl_card = RoundedRectangle(corner_radius=0.12, width=4.8, height=2.1, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=PURPLE_TITAN, stroke_width=1.5).shift(LEFT * 3.4 + UP * 0.8)
        karl_t = Text("Karl Pearson", font=FONT_TITLE, font_size=14, color=PURPLE_TITAN)
        karl_sub = Text("Dogmatic Correlation\nTotal Inductive Philosophy", font=FONT_BODY, font_size=12, color=TEXT_MUTED, line_spacing=0.85)
        karl_node = VGroup(karl_card, VGroup(karl_t, karl_sub).arrange(DOWN, buff=0.15).move_to(karl_card))

        fisher_card = RoundedRectangle(corner_radius=0.12, width=4.8, height=2.1, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=ALPHA_RED, stroke_width=1.5).shift(RIGHT * 3.4 + UP * 0.8)
        fisher_t = Text("R. A. Fisher", font=FONT_TITLE, font_size=14, color=ALPHA_RED)
        fisher_sub = Text("Fierce Polemicist\nIsolated p-Value Significance", font=FONT_BODY, font_size=12, color=TEXT_MUTED, line_spacing=0.85)
        fisher_node = VGroup(fisher_card, VGroup(fisher_t, fisher_sub).arrange(DOWN, buff=0.15).move_to(fisher_card))

        vs_text = Text("VS", font=FONT_TITLE, font_size=16, color=TEXT_MAIN).shift(UP * 0.8)
        feud_arrow = DoubleArrow(karl_card.get_right(), fisher_card.get_left(), color=ALPHA_RED, stroke_width=2.5, buff=0.25)

        self.play(FadeIn(karl_node, shift=RIGHT * 0.2), FadeIn(fisher_node, shift=LEFT * 0.2), FadeIn(vs_text), Create(feud_arrow), run_time=2.5)

        # 3. Insights Card (Bottom Row)
        center_card = RoundedRectangle(corner_radius=0.12, width=11.2, height=1.9, fill_color=BG_CARD, fill_opacity=0.95, stroke_color=AMBER_GOLD, stroke_width=1.5).shift(DOWN * 1.5)
        center_title = Text("The Core Dilemma: Significance is Not Enough", font=FONT_TITLE, font_size=13, color=AMBER_GOLD)

        bullet1 = Text("• Fisher's test: Only checks data under H0 — no concept of an Alternative Hypothesis.", font=FONT_BODY, font_size=11, color=TEXT_MAIN)
        bullet2 = Text("• Neyman & Pearson: Science requires CHOOSING between competing models (H0 vs H1).", font=FONT_BODY, font_size=11, color=CYAN_RATIO)
        bullet3 = Text("• Every choice carries cost: You can commit TWO distinct errors, not just one.", font=FONT_BODY, font_size=11, color=WARM_SEPIA)
        
        bullets = VGroup(bullet1, bullet2, bullet3).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        center_content = VGroup(center_title, bullets).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(center_card)
        center_group = VGroup(center_card, center_content)

        self.play(FadeIn(center_group, shift=UP * 0.2), run_time=2.5)
        self.wait(8.0)

        # 4. Transform to Quote Banner
        quote_card = RoundedRectangle(corner_radius=0.12, width=11.2, height=1.6, fill_color="#0f172a", fill_opacity=0.95, stroke_color=AMBER_GOLD, stroke_width=1.5).shift(DOWN * 1.5)
        quote_txt = Text('"We are not seeking absolute truth... we are guiding human behavior."', font=FONT_TITLE, font_size=14, slant=ITALIC, color=AMBER_GOLD)
        quote_author = Text("— Jerzy Neyman & Egon S. Pearson (1933)", font=FONT_BODY, font_size=12, color=TEXT_MUTED)
        quote_content = VGroup(quote_txt, quote_author).arrange(DOWN, buff=0.12).move_to(quote_card)
        quote_group = VGroup(quote_card, quote_content)

        self.play(ReplacementTransform(center_group, quote_group), run_time=1.5)
        self.wait(12.0)

        # Fade out
        self.play(FadeOut(karl_node), FadeOut(fisher_node), FadeOut(vs_text), FadeOut(feud_arrow), FadeOut(quote_group), run_time=1.5)
        self.wait(0.54)
