"""Scene 08: Interlude — The Royal Statistical Society Intervention (October 2001).
Duration: 11.50s (01:44.02 - 01:55.52).
Depicts the historic public intervention by the Royal Statistical Society condemning the misuse of probability in court.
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


class Scene08Interlude(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header("THE STATISTICIANS REVOLT", "The Royal Statistical Society Public Letter to the Lord Chancellor (2001)")
        badge = create_badge("INTERLUDE · OCTOBER 2001", AMBER_GOLD)
        self.play(FadeIn(header, shift=DOWN * 0.2), FadeIn(badge, shift=DOWN * 0.2), run_time=1.0)

        # 2. Main Content Panel
        panel = create_content_panel(width=12.6, height=5.2)
        self.play(FadeIn(panel), run_time=0.5)

        # 3. RSS Letter Scroll Display
        letter_box = RoundedRectangle(corner_radius=0.15, width=11.6, height=3.6, fill_color="#090d16", fill_opacity=0.85, stroke_color=EMERALD_TRUTH, stroke_width=1.5).shift(DOWN * 0.45)
        
        rss_crest = CleanText("THE ROYAL STATISTICAL SOCIETY · LONDON", font=FONT_TITLE, font_size=15, color=EMERALD_TRUTH)
        rss_date = CleanText("Official Communique to the Lord Chancellor · 23 October 2001", font_size=11, color=TEXT_MUTED)
        
        quote_p1 = CleanText('"The calculation leading to the 1 in 73 million figure has no statistical basis."', font_size=14, color=AMBER_GOLD)
        quote_p2 = CleanText('"The approach would, in statistical terms, be regarded as a major error.', font_size=13, color=TEXT_MAIN)
        quote_p3 = CleanText('It is not valid to multiply the two frequencies together without proving independence."', font_size=13, color=TEXT_MAIN)
        quote_sig = CleanText("— Professor Peter Green, President of the Royal Statistical Society", font_size=11, color=TEXT_MUTED)

        rss_content = VGroup(rss_crest, rss_date, quote_p1, quote_p2, quote_p3, quote_sig).arrange(DOWN, buff=0.18).move_to(letter_box.get_center())
        rss_grp = VGroup(letter_box, rss_content)

        self.play(FadeIn(rss_grp, scale=0.96), run_time=2.2)

        # Total elapsed: 1.0 + 0.5 + 2.2 = 3.7s -> wait 7.80s
        self.wait(7.80)


if __name__ == "__main__":
    pass
