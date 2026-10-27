"""Scene 09: Outro — Exoneration & Eternal Epistemic Lesson.
Duration: 21.38s (01:55.52 - 01:76.90).
Sally Clark's exoneration (Jan 2003), Dr. Meadow struck off, and the permanent reform of statistical evidence in courts.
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


class Scene09Outro(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header("EXONERATION & ETERNAL LEGACY", "Court of Appeal Quashes Conviction (January 2003)")
        badge = create_badge("OUTRO · THE VERDICT OVERTURNED", EMERALD_TRUTH)
        self.play(FadeIn(header, shift=DOWN * 0.2), FadeIn(badge, shift=DOWN * 0.2), run_time=1.0)

        # 2. Main Content Panel
        panel = create_content_panel(width=12.6, height=5.2)
        self.play(FadeIn(panel), run_time=0.6)

        # 3. Two Outcome Columns
        card_w = 5.7
        card_h = 3.0

        # Left Column: The Historical Resolution
        card_l = RoundedRectangle(corner_radius=0.12, width=card_w, height=card_h, fill_color=BG_DARK, fill_opacity=0.8, stroke_color=EMERALD_TRUTH, stroke_width=1.5).shift(LEFT * 3.1 + UP * 0.4)
        t_l1 = CleanText("THE LEGAL RESOLUTION", font_size=13, color=EMERALD_TRUTH)
        t_l2 = CleanText("• January 2003: Unanimous exoneration", font_size=11, color=TEXT_MAIN)
        t_l3 = CleanText("• Sally Clark freed after 3+ years wrongful imprisonment", font_size=11, color=AMBER_GOLD)
        t_l4 = CleanText("• Dr. Meadow struck off GMC register for misconduct", font_size=11, color=TEXT_MUTED)
        t_l5 = CleanText("• Triggered review of hundreds of cot death cases", font_size=11, color=TEXT_MAIN)
        grp_l = VGroup(t_l1, t_l2, t_l3, t_l4, t_l5).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(card_l.get_center())

        # Right Column: The Eternal Statistical Law
        card_r = RoundedRectangle(corner_radius=0.12, width=card_w, height=card_h, fill_color=BG_DARK, fill_opacity=0.8, stroke_color=AMBER_GOLD, stroke_width=1.5).shift(RIGHT * 3.1 + UP * 0.4)
        t_r1 = CleanText("THE MATHEMATICAL AXIOM", font_size=13, color=AMBER_GOLD)
        t_r2 = CleanText("1. Never multiply without verifying independence", font_size=11, color=TEXT_MAIN)
        t_r3 = CleanText("2. P(Data | Innocent) is NOT P(Innocent | Data)", font_size=11, color=CYAN_BAYES)
        t_r4 = CleanText("3. Rare evidence does not imply criminal guilt", font_size=11, color=TEXT_MAIN)
        t_r5 = CleanText("4. Epistemic humility is the soul of justice", font_size=11, color=AMBER_GOLD)
        grp_r = VGroup(t_r1, t_r2, t_r3, t_r4, t_r5).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(card_r.get_center())

        self.play(FadeIn(VGroup(card_l, grp_l), shift=RIGHT * 0.25), FadeIn(VGroup(card_r, grp_r), shift=LEFT * 0.25), run_time=2.2)

        # 4. Decaying Final Banner
        final_box = RoundedRectangle(corner_radius=0.1, width=11.6, height=0.9, fill_color="#090d16", fill_opacity=0.9, stroke_color=SLATE_BORDER, stroke_width=1.2).shift(DOWN * 2.1)
        final_txt = CleanText("ALGORHYTHM CHRONICLES · THE STATISTICS SERIES: VOL 2 TRACK 05", font_size=12, color=TEXT_MUTED).move_to(final_box.get_center())
        final_grp = VGroup(final_box, final_txt)

        self.play(FadeIn(final_grp, shift=UP * 0.2), run_time=1.6)

        # Total elapsed: 1.0 + 0.6 + 2.2 + 1.6 = 5.4s -> wait 15.98s
        self.wait(15.98)


if __name__ == "__main__":
    pass
