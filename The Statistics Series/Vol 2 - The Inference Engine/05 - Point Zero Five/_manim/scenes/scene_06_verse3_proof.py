"""Scene 06: Verse 3 Proof — The Prosecutor's Fallacy & Bayesian Inversion.
Duration: 26.08s (00:95.62 - 01:21.70).
Formal pedagogical derivation: P(Evidence | Innocent) != P(Innocent | Evidence) and the overwhelming base-rate ratio.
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


class Scene06Verse3Proof(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header("THE PROSECUTOR'S FALLACY", "Bayes' Inversion & Conditional Confusion: P(E | H0) != P(H0 | E)")
        badge = create_badge("VERSE 3 · BAYESIAN PROOF", CYAN_BAYES)
        self.play(FadeIn(header, shift=DOWN * 0.2), FadeIn(badge, shift=DOWN * 0.2), run_time=1.0)

        # 2. Main Content Panel
        panel = create_content_panel(width=12.6, height=5.2)
        self.play(FadeIn(panel), run_time=0.6)

        # 3. Lyric Banner: "They confused the evidence with guilt inside..."
        lyric_box = RoundedRectangle(corner_radius=0.08, width=11.6, height=0.7, fill_color=BG_DARK, fill_opacity=0.7, stroke_color=AMBER_GOLD, stroke_width=1.0).shift(UP * 1.7)
        lyric_txt = CleanText('"They confused the evidence with guilt inside... The chance of data when the innocent are tried"', font_size=13, color=AMBER_GOLD).move_to(lyric_box)
        self.play(FadeIn(VGroup(lyric_box, lyric_txt), shift=DOWN * 0.2), run_time=1.4)

        # 4. Core Fallacy Inversion Inequality
        fallacy_box = RoundedRectangle(corner_radius=0.12, width=11.6, height=1.1, fill_color="#1e1b4b", fill_opacity=0.8, stroke_color=CRIMSON_ERROR, stroke_width=1.5).shift(UP * 0.6)
        
        inequality = MathTex(
            r"\underbrace{P(\text{Double Death} \mid \text{Innocent})}_{\text{Rarity of Unexplained SIDS } (\approx 1 / 850\text{k})} \quad \boldsymbol{\neq} \quad \underbrace{P(\text{Innocent} \mid \text{Double Death})}_{\text{Probability of Guilt Given the Deaths}}",
            font_size=23, color=TEXT_MAIN
        ).move_to(fallacy_box.get_center())
        inequality[0][21].set_color(CRIMSON_ERROR)  # \neq sign

        self.play(FadeIn(fallacy_box), Write(inequality), run_time=2.4)

        # 5. Bayes' Theorem & The Prior Base-Rate Comparison
        card_w = 5.6
        card_h = 2.1

        # Left Card: Natural Tragedy
        card_l = RoundedRectangle(corner_radius=0.1, width=card_w, height=card_h, fill_color=BG_DARK, fill_opacity=0.8, stroke_color=EMERALD_TRUTH, stroke_width=1.2).shift(LEFT * 3.1 + DOWN * 1.25)
        cl_title = CleanText("HYPOTHESIS 1: NATURAL COT DEATH (SIDS)", font_size=12, color=EMERALD_TRUTH)
        cl_eq = MathTex(r"P(\text{Double SIDS}) \approx 1 \text{ in } 850{,}000", font_size=18, color=TEXT_MAIN)
        cl_desc = CleanText("Extremely rare, yet biological reality", font_size=11, color=TEXT_MUTED)
        cl_grp = VGroup(cl_title, cl_eq, cl_desc).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(card_l.get_center())

        # Right Card: Double Homicide Prior
        card_r = RoundedRectangle(corner_radius=0.1, width=card_w, height=card_h, fill_color=BG_DARK, fill_opacity=0.8, stroke_color=CRIMSON_ERROR, stroke_width=1.2).shift(RIGHT * 3.1 + DOWN * 1.25)
        cr_title = CleanText("HYPOTHESIS 2: DOUBLE MATERNAL MURDER", font_size=12, color=CRIMSON_ERROR)
        cr_eq = MathTex(r"P(\text{Double Murder}) \approx 1 \text{ in } 2{,}000{,}000{,}000", font_size=18, color=TEXT_MAIN)
        cr_desc = CleanText("Astronomically rarer in non-violent family", font_size=11, color=TEXT_MUTED)
        cr_grp = VGroup(cr_title, cr_eq, cr_desc).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(card_r.get_center())

        self.play(FadeIn(VGroup(card_l, cl_grp), shift=RIGHT * 0.2), FadeIn(VGroup(card_r, cr_grp), shift=LEFT * 0.2), run_time=2.0)

        # 6. Bottom Verdict Ratio
        bottom_lbl = CleanText("ODDS RATIO: Natural cot death is roughly 9x to 10x MORE LIKELY than double homicide!", font_size=12, color=AMBER_GOLD).shift(DOWN * 2.5)
        self.play(FadeIn(bottom_lbl, shift=UP * 0.1), run_time=1.4)

        # Total elapsed: 1.0 + 0.6 + 1.4 + 2.4 + 2.0 + 1.4 = 8.8s -> wait 17.28s
        self.wait(17.28)


if __name__ == "__main__":
    pass
