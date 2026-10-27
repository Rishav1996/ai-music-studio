"""Scene 07: Chorus 2 — Beyond Reasonable Doubt vs Alpha = 0.05.
Duration: 22.32s (01:21.70 - 01:44.02).
High-energy climax contrasting Fisher's scientific 5% error rate with Blackstone's legal formulation of reasonable doubt.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import (
    BG_DARK, BG_CARD, TEXT_MAIN, TEXT_MUTED, AMBER_GOLD, CRIMSON_ERROR,
    CYAN_BAYES, EMERALD_TRUTH, VIOLET_LEGAL, SLATE_BORDER, FONT_TITLE, FONT_BODY,
    CleanText, create_header, create_badge, create_content_panel
)


class Scene07Chorus2(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header("THE LEGAL STANDARDS COLLISION", "Statistical Significance (alpha = 0.05) vs Criminal Burden of Proof")
        badge = create_badge("CHORUS 2 · THE THRESHOLD", CRIMSON_ERROR)
        self.play(FadeIn(header, shift=DOWN * 0.2), FadeIn(badge, shift=DOWN * 0.2), run_time=1.0)

        # 2. Main Content Panel
        panel = create_content_panel(width=12.6, height=5.2)
        self.play(FadeIn(panel), run_time=0.6)

        # 3. Two Pillars Comparison
        card_w = 5.7
        card_h = 3.2

        # Left Pillar: Science (Fisher)
        card_sci = RoundedRectangle(corner_radius=0.12, width=card_w, height=card_h, fill_color=BG_DARK, fill_opacity=0.75, stroke_color=CRIMSON_ERROR, stroke_width=1.5).shift(LEFT * 3.1 + UP * 0.3)
        s_title = CleanText("THE LABORATORY STANDARD (p < 0.05)", font_size=13, color=CRIMSON_ERROR)
        s_line1 = CleanText("• Ronald Fisher's 1925 working convention", font_size=11, color=TEXT_MAIN)
        s_line2 = CleanText("• Tolerates a 1 in 20 False Positive Rate (5%)", font_size=11, color=AMBER_GOLD)
        s_line3 = CleanText("• In science: experiment is simply repeated", font_size=11, color=TEXT_MUTED)
        s_line4 = CleanText("• In court: an innocent life is stolen", font_size=11, color=CRIMSON_ERROR)
        s_grp = VGroup(s_title, s_line1, s_line2, s_line3, s_line4).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(card_sci.get_center())

        # Right Pillar: English Law (Blackstone)
        card_law = RoundedRectangle(corner_radius=0.12, width=card_w, height=card_h, fill_color=BG_DARK, fill_opacity=0.75, stroke_color=EMERALD_TRUTH, stroke_width=1.5).shift(RIGHT * 3.1 + UP * 0.3)
        l_title = CleanText("BLACKSTONE'S RATIO (ENGLISH LAW)", font_size=13, color=EMERALD_TRUTH)
        l_line1 = CleanText('• "Beyond All Reasonable Doubt"', font_size=11, color=TEXT_MAIN)
        l_line2 = CleanText('• "Better ten guilty persons escape', font_size=11, color=AMBER_GOLD)
        l_line3 = CleanText('   than that one innocent suffer."', font_size=11, color=AMBER_GOLD)
        l_line4 = CleanText("• Requires near-zero Type I error rate!", font_size=11, color=EMERALD_TRUTH)
        l_grp = VGroup(l_title, l_line1, l_line2, l_line3, l_line4).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(card_law.get_center())

        self.play(FadeIn(VGroup(card_sci, s_grp), shift=RIGHT * 0.3), FadeIn(VGroup(card_law, l_grp), shift=LEFT * 0.3), run_time=2.2)

        # 4. Center Golden Scale of Justice Banner
        scale_box = RoundedRectangle(corner_radius=0.1, width=11.6, height=1.0, fill_color="#18181b", fill_opacity=0.85, stroke_color=AMBER_GOLD, stroke_width=1.2).shift(DOWN * 2.1)
        sc_title = CleanText('"A number on the page, bold and steep, decided which life the cell will keep"', font_size=13, color=AMBER_GOLD)
        sc_sub = CleanText("5% False Rejection rate has NO PLACE in a murder trial.", font_size=12, color=TEXT_MAIN)
        sc_content = VGroup(sc_title, sc_sub).arrange(DOWN, buff=0.12).move_to(scale_box.get_center())

        self.play(FadeIn(VGroup(scale_box, sc_content), shift=UP * 0.2), run_time=1.6)

        # Total elapsed: 1.0 + 0.6 + 2.2 + 1.6 = 5.4s -> wait 16.92s
        self.wait(16.92)


if __name__ == "__main__":
    pass
