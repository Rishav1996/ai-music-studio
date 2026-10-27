"""Scene 03: Verse 2 — The Independence Fallacy.
Duration: 13.88s (00:35.82 - 00:49.70).
Exposes the mathematical error: Multiplying probabilities requires independence: P(A and B) = P(A) * P(B | A) != P(A) * P(B).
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


class Scene03Verse2(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header("THE INDEPENDENCE FALLACY", "Unmeasured Confounding: Genetics & Environmental Correlation")
        badge = create_badge("VERSE 2 · THE BROKEN ASSUMPTION", CRIMSON_ERROR)
        self.play(FadeIn(header, shift=DOWN * 0.2), FadeIn(badge, shift=DOWN * 0.2), run_time=0.8)

        # 2. Main Content Panel
        panel = create_content_panel(width=12.6, height=5.2)
        self.play(FadeIn(panel), run_time=0.5)

        # 3. Axiom Comparison: Independence vs Reality
        card_w = 5.7
        card_h = 2.7

        # False Assumption Card (Left)
        left_card = RoundedRectangle(corner_radius=0.12, width=card_w, height=card_h, fill_color=BG_DARK, fill_opacity=0.7, stroke_color=CRIMSON_ERROR, stroke_width=1.5).shift(LEFT * 3.1 + UP * 0.4)
        l_title = CleanText("THE FLAWED PROSECUTION AXIOM", font_size=13, color=CRIMSON_ERROR)
        l_eq = MathTex(r"P(A \cap B) = P(A) \times P(B)", color=CRIMSON_ERROR, font_size=24)
        l_note1 = CleanText("• Assumes coin tosses with zero connection", font_size=11, color=TEXT_MAIN)
        l_note2 = CleanText("• Ignores biology, inherited genes & home", font_size=11, color=TEXT_MUTED)
        l_content = VGroup(l_title, l_eq, l_note1, l_note2).arrange(DOWN, aligned_edge=LEFT, buff=0.16).move_to(left_card.get_center())
        left_grp = VGroup(left_card, l_content)

        # Statistical Reality Card (Right)
        right_card = RoundedRectangle(corner_radius=0.12, width=card_w, height=card_h, fill_color=BG_DARK, fill_opacity=0.7, stroke_color=EMERALD_TRUTH, stroke_width=1.5).shift(RIGHT * 3.1 + UP * 0.4)
        r_title = CleanText("THE BIOLOGICAL REALITY", font_size=13, color=EMERALD_TRUTH)
        r_eq = MathTex(r"P(A \cap B) = P(A) \times P(B \mid A)", color=EMERALD_TRUTH, font_size=24)
        r_note1 = CleanText("• Given Child 1 died, Child 2 risk jumps to ~1/100", font_size=11, color=AMBER_GOLD)
        r_note2 = CleanText("• True Joint Odds: ~1 in 850,000 (NOT 73 Million!)", font_size=11, color=TEXT_MAIN)
        r_content = VGroup(r_title, r_eq, r_note1, r_note2).arrange(DOWN, aligned_edge=LEFT, buff=0.16).move_to(right_card.get_center())
        right_grp = VGroup(right_card, r_content)

        self.play(FadeIn(left_grp, shift=RIGHT * 0.2), FadeIn(right_grp, shift=LEFT * 0.2), run_time=1.8)

        # 4. Bottom Contrast Equation & Lyric Reflection
        bottom_box = RoundedRectangle(corner_radius=0.1, width=11.6, height=1.1, fill_color="#18181b", fill_opacity=0.85, stroke_color=AMBER_GOLD, stroke_width=1.2).shift(DOWN * 1.95)
        b_lyric = CleanText('"No doctor asked if bloodlines share the strain, or if the dice were independent in their pain"', font_size=12, color=AMBER_GOLD)
        b_summary = CleanText("Multiplying dependent probabilities creates artificial near-zero impossibilities.", font_size=12, color=TEXT_MAIN)
        b_content = VGroup(b_lyric, b_summary).arrange(DOWN, buff=0.12).move_to(bottom_box.get_center())
        bottom_grp = VGroup(bottom_box, b_content)

        self.play(FadeIn(bottom_grp, shift=UP * 0.2), run_time=1.4)

        # Total elapsed: 0.8 + 0.5 + 1.8 + 1.4 = 4.5s -> wait 9.38s
        self.wait(9.38)


if __name__ == "__main__":
    pass
