"""Scene 04: The 1936 UCL Succession & Weathering Fisher's Attacks.
Verse 2: Taking the chair, Fisher's bitter attacks, and mathematical dignity.
Duration: 30.40s.
"""

from manim import *
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from theme import *
from audio_sync import audio_sync


class Scene04Verse2(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header and Background Panel
        panel = create_content_panel()
        header = create_header("The 1936 UCL Succession", "Karl Pearson's Passing • The Partition of the Department • The War of Words", color=AMBER_GOLD)
        badge = create_badge("HISTORICAL NARRATIVE", color=AMBER_GOLD)

        self.play(FadeIn(panel, run_time=0.8), FadeIn(header, run_time=0.6), FadeIn(badge, run_time=0.6))

        # 2. Historical Context (Top Banner)
        split_card = RoundedRectangle(corner_radius=0.12, width=11.2, height=1.0, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=PURPLE_TITAN, stroke_width=1.5).shift(UP * 1.45)
        split_title = Text("1936: UCL Partitions the Empire", font=FONT_TITLE, font_size=13, color=PURPLE_TITAN)
        split_desc = Text("Department of Statistics (Chaired by Egon Pearson)  •  Department of Eugenics (Chaired by R. A. Fisher)", font=FONT_BODY, font_size=11, color=TEXT_MAIN)
        split_content = VGroup(split_title, split_desc).arrange(DOWN, buff=0.08).move_to(split_card)
        split_group = VGroup(split_card, split_content)

        self.play(FadeIn(split_group, shift=DOWN * 0.2), run_time=2.5)

        # 3. Middle Comparison Boxes (Fisher vs Egon)
        box_w, box_h = 5.2, 2.0
        
        # Fisher Attack Box (Left)
        fisher_box = RoundedRectangle(corner_radius=0.12, width=box_w, height=box_h, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=ALPHA_RED, stroke_width=1.5).shift(LEFT * 3.1 + DOWN * 0.35)
        f_title = Text("Fisher's Onslaught", font=FONT_TITLE, font_size=14, color=ALPHA_RED)
        f_quote1 = Text('"A mechanical factory of logic..."', font=FONT_BODY, font_size=11, slant=ITALIC, color=TEXT_MAIN)
        f_desc = Text("Attacked the lemma in print and lecture halls,\nattempting to provoke Egon into a bitter feud.", font=FONT_BODY, font_size=11, color=TEXT_MUTED, line_spacing=0.85)
        fisher_content = VGroup(f_title, f_quote1, f_desc).arrange(DOWN, buff=0.10).move_to(fisher_box)
        fisher_group = VGroup(fisher_box, fisher_content)

        # Egon Defense Box (Right)
        egon_box = RoundedRectangle(corner_radius=0.12, width=box_w, height=box_h, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=1.5).shift(RIGHT * 3.1 + DOWN * 0.35)
        e_title = Text("Egon's Quiet Dignity", font=FONT_TITLE, font_size=14, color=AMBER_GOLD)
        e_quote1 = Text('"I never felt the urge to trade insults."', font=FONT_BODY, font_size=11, slant=ITALIC, color=TEXT_MAIN)
        e_desc = Text("Protected Biometrika's neutral editorial integrity,\nrefusing personal attacks and letting proofs speak.", font=FONT_BODY, font_size=11, color=TEXT_MUTED, line_spacing=0.85)
        egon_content = VGroup(e_title, e_quote1, e_desc).arrange(DOWN, buff=0.10).move_to(egon_box)
        egon_group = VGroup(egon_box, egon_content)

        self.play(FadeIn(fisher_group, shift=RIGHT * 0.2), FadeIn(egon_group, shift=LEFT * 0.2), run_time=3.0)
        self.wait(6.0)

        # 4. Bottom Resolution Quote
        bottom_box = RoundedRectangle(corner_radius=0.1, width=11.2, height=0.8, fill_color="#0f172a", fill_opacity=0.95, stroke_color=CYAN_RATIO, stroke_width=1.5).shift(DOWN * 2.15)
        bottom_txt = Text('"True intellectual strength is not thunderous rage — it is proof that stands the test of time."', font=FONT_TITLE, font_size=12, slant=ITALIC, color=CYAN_RATIO).move_to(bottom_box)
        bottom_group = VGroup(bottom_box, bottom_txt)

        self.play(FadeIn(bottom_group, shift=UP * 0.2), run_time=1.8)
        self.wait(10.0)

        # Fade out
        self.play(FadeOut(split_group), FadeOut(fisher_group), FadeOut(egon_group), FadeOut(bottom_group), run_time=1.5)
        self.wait(0.60)
