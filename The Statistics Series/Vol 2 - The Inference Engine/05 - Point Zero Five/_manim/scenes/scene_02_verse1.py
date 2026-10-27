"""Scene 02: Verse 1 — The Accusation & Squaring the Odds.
Duration: 24.12s (00:11.70 - 00:35.82).
Depicts Dr. Roy Meadow's flawed calculation presented to the jury: (1/8500)^2 = 1 in 73,000,000.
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


class Scene02Verse1(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header("THE ACCUSATION & SQUARING THE ODDS", "Dr. Roy Meadow's Testimony: 1 in 73 Million (R v Clark, 1999)")
        badge = create_badge("VERSE 1 · THE CALCULATION", CRIMSON_ERROR)
        self.play(FadeIn(header, shift=DOWN * 0.2), FadeIn(badge, shift=DOWN * 0.2), run_time=1.0)

        # 2. Main Content Panel
        panel = create_content_panel(width=12.6, height=5.2)
        self.play(FadeIn(panel), run_time=0.6)

        # 3. Lyric Cue 1: "In this court, they turned the math into a lock"
        quote_box = RoundedRectangle(corner_radius=0.08, width=11.6, height=0.7, fill_color=BG_DARK, fill_opacity=0.7, stroke_color=AMBER_GOLD, stroke_width=1.0).shift(UP * 1.7)
        quote_txt = CleanText('"In this court, they turned the math into a lock... Meadow stood before the jury box and spoke"', font_size=13, color=AMBER_GOLD).move_to(quote_box)
        quote_grp = VGroup(quote_box, quote_txt)
        self.play(FadeIn(quote_grp, shift=DOWN * 0.2), run_time=1.4)

        # 4. Dr. Meadow's Step-by-Step Multiplication
        step1 = MathTex(r"P(\text{First SIDS Death}) \approx \frac{1}{8{,}500}", color=TEXT_MAIN, font_size=28)
        step2 = MathTex(r"P(\text{Second SIDS Death}) \approx \frac{1}{8{,}500}", color=TEXT_MAIN, font_size=28)
        
        calc_grp = VGroup(step1, step2).arrange(DOWN, buff=0.25).shift(UP * 0.5 + LEFT * 3.2)
        self.play(Write(step1), run_time=1.2)
        self.play(Write(step2), run_time=1.2)

        # Squaring formula aligned on left side under step 1 and step 2
        square_formula = MathTex(
            r"P(\text{Both Deaths}) = \left(\frac{1}{8{,}500}\right) \times \left(\frac{1}{8{,}500}\right) = \frac{1}{72{,}250{,}000}",
            color=AMBER_GOLD, font_size=22
        ).shift(DOWN * 0.6 + LEFT * 3.1)
        self.play(Write(square_formula), run_time=2.0)

        # 5. Giant Dramatic Callout Card on Right
        callout_box = RoundedRectangle(corner_radius=0.15, width=4.8, height=2.8, fill_color="#450a0a", fill_opacity=0.7, stroke_color=CRIMSON_ERROR, stroke_width=2.0).shift(RIGHT * 3.4 + DOWN * 0.3)
        callout_lbl = CleanText("THE JURY HEADLINE", font_size=12, color=CRIMSON_ERROR)
        callout_num = CleanText("1 IN 73 MILLION", font=FONT_TITLE, font_size=24, color=TEXT_MAIN)
        callout_d1 = CleanText("Dr. Meadow: 'Happens once in a century'", font_size=11, color=TEXT_MUTED)
        callout_d2 = CleanText("'Chance of innocence is practically zero.'", font_size=11, color=TEXT_MUTED)
        callout_content = VGroup(callout_lbl, callout_num, callout_d1, callout_d2).arrange(DOWN, buff=0.14).move_to(callout_box.get_center())
        callout_grp = VGroup(callout_box, callout_content)

        self.play(FadeIn(callout_grp, scale=1.05), run_time=1.8)

        # 6. The Juror's Fatal Cognitive Leap
        leap_box = RoundedRectangle(corner_radius=0.08, width=11.6, height=0.85, fill_color=BG_DARK, fill_opacity=0.8, stroke_color=SLATE_BORDER, stroke_width=1.0).shift(DOWN * 2.35)
        leap_math = MathTex(
            r"\text{Fatal Confusion: } \underbrace{P(\text{Data} \mid \text{Innocent}) = \frac{1}{73\text{M}}}_{\text{Rarity of Unexplained Cot Death}} \quad \Longrightarrow \quad \underbrace{P(\text{Innocent} \mid \text{Data}) = \frac{1}{73\text{M}}}_{\text{FALSE: Presumption of Guilt}}",
            color=CYAN_BAYES, font_size=22
        ).move_to(leap_box.get_center())
        leap_grp = VGroup(leap_box, leap_math)

        self.play(FadeIn(leap_grp, shift=UP * 0.2), run_time=1.8)

        # Wait remaining duration to hit exact 24.12s
        # Total elapsed: 1.0 + 0.6 + 1.4 + 1.2 + 1.2 + 2.0 + 1.8 + 1.8 = 11.0s -> wait 13.12s
        self.wait(13.12)


if __name__ == "__main__":
    pass
