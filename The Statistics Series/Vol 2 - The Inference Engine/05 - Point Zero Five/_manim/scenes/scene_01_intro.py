"""Scene 01: Atmospheric Introduction & The Legal Docket.
Duration: 11.70s (00:00.00 - 00:11.70).
Establishes the historical setting: The Sally Clark trial (1999) and the fatal statistical confusion.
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


class Scene01Intro(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header("POINT ZERO FIVE", "The Sally Clark Trial, Type I Error & The Prosecutor's Fallacy (1999)")
        badge = create_badge("ACT I · THE DOCKET", AMBER_GOLD)
        self.play(FadeIn(header, shift=DOWN * 0.2), FadeIn(badge, shift=DOWN * 0.2), run_time=1.2)

        # 2. Main Archival Legal Dossier Panel
        panel = create_content_panel(width=12.6, height=5.2)
        self.play(FadeIn(panel), run_time=0.8)

        # 3. Archival Docket Title & Subtext
        docket_title = CleanText("THE CENTRAL CRIMINAL COURT OF ENGLAND", font=FONT_TITLE, font_size=24, color=AMBER_GOLD)
        docket_sub = CleanText("CASE NO. 1999-SCC-0842 · R v SALLY CLARK", font=FONT_BODY, font_size=15, color=TEXT_MUTED)
        title_grp = VGroup(docket_title, docket_sub).arrange(DOWN, buff=0.15).shift(UP * 1.5)

        self.play(Write(title_grp), run_time=1.4)

        # 4. Two Judicial Pillars: Law vs Statistics
        col_w = 5.6
        col_h = 2.8

        # Left Column: The Legal Accusation
        left_box = RoundedRectangle(corner_radius=0.12, width=col_w, height=col_h, fill_color=BG_DARK, fill_opacity=0.6, stroke_color=CRIMSON_ERROR, stroke_width=1.2)
        left_head = CleanText("THE MEDICAL TESTIMONY", font=FONT_TITLE, font_size=16, color=CRIMSON_ERROR)
        left_t1 = CleanText("• Dr. Roy Meadow takes the stand", font_size=13, color=TEXT_MAIN)
        left_t2 = CleanText("• Asserts two sudden infant cot deaths", font_size=13, color=TEXT_MAIN)
        left_t3 = CleanText("• Declares odds are 1 in 73 Million", font_size=13, color=AMBER_GOLD)
        left_t4 = CleanText("• Jury assumes: Rare Data = Guilt", font_size=13, color=TEXT_MUTED)
        left_content = VGroup(left_head, left_t1, left_t2, left_t3, left_t4).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(left_box.get_center())
        left_grp = VGroup(left_box, left_content).shift(LEFT * 3.1 + DOWN * 0.5)

        # Right Column: The Mathematical Reality
        right_box = RoundedRectangle(corner_radius=0.12, width=col_w, height=col_h, fill_color=BG_DARK, fill_opacity=0.6, stroke_color=CYAN_BAYES, stroke_width=1.2)
        right_head = CleanText("THE STATISTICAL CATASTROPHE", font=FONT_TITLE, font_size=16, color=CYAN_BAYES)
        right_t1 = CleanText("• Fatal Assumption: Independent Events", font_size=13, color=TEXT_MAIN)
        right_t2 = CleanText("• Ignoring shared environmental & genetic risks", font_size=13, color=TEXT_MAIN)
        right_t3 = CleanText("• P(Data | Innocent) != P(Innocent | Data)", font_size=13, color=AMBER_GOLD)
        right_t4 = CleanText("• Arbitrary cutoff: alpha = 0.05 threshold", font_size=13, color=TEXT_MUTED)
        right_content = VGroup(right_head, right_t1, right_t2, right_t3, right_t4).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(right_box.get_center())
        right_grp = VGroup(right_box, right_content).shift(RIGHT * 3.1 + DOWN * 0.5)

        self.play(FadeIn(left_grp, shift=RIGHT * 0.3), FadeIn(right_grp, shift=LEFT * 0.3), run_time=2.0)

        # 5. Core Mathematical Dilemma Banner
        banner_box = RoundedRectangle(corner_radius=0.08, width=12.0, height=0.7, fill_color="#1e1b4b", fill_opacity=0.8, stroke_color=AMBER_GOLD, stroke_width=1.0).shift(DOWN * 2.5)
        banner_txt = CleanText("PROSECUTOR'S FALLACY: CONFUSING THE RARITY OF AN EVENT WITH THE PROBABILITY OF GUILT", font_size=12, color=AMBER_GOLD).move_to(banner_box)
        banner = VGroup(banner_box, banner_txt)

        self.play(FadeIn(banner, shift=UP * 0.2), run_time=1.4)

        # Wait remaining duration to hit exact 11.70s
        # Total elapsed: 1.2 + 0.8 + 1.4 + 2.0 + 1.4 = 6.8s -> wait 4.90s
        self.wait(4.90)


if __name__ == "__main__":
    pass
