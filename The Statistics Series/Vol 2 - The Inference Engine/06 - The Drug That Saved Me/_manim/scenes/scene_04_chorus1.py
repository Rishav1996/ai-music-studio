"""Scene 04: Chorus 1 (00:56.42 - 01:27.50, Duration: 31.08s)
The Engine of Randomization: Orthogonal Balance Across Known & Unknown Confounders.
The anthemic chorus: How equal probability coin toss destroys selection bias.
"""

from manim import *
import sys
from pathlib import Path

MANIM_DIR = Path(__file__).resolve().parent.parent
if str(MANIM_DIR) not in sys.path:
    sys.path.insert(0, str(MANIM_DIR))

from theme import (
    BG_DARK, BG_CARD, TEXT_MAIN, TEXT_MUTED, AMBER_GOLD,
    STREPTOMYCIN_CYAN, CLINICAL_EMERALD, ERROR_CRIMSON, VIOLET_CAUSAL,
    SLATE_BORDER, WARM_PARCHMENT, CleanText, create_header, create_badge,
    create_content_panel
)


class Scene04Chorus1(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header(
            "THE ENGINE OF RANDOMIZATION",
            "Orthogonal Balance Across Known & Unknown Confounders"
        )
        badge = create_badge("GOLD STANDARD RCT", CLINICAL_EMERALD)

        # 2. Main Content Panel
        panel = create_content_panel(width=13.0, height=5.2)

        self.play(FadeIn(panel), FadeIn(header), FadeIn(badge), run_time=1.2)

        # 3. Left Card: The Randomization Mechanism (x = -3.2, y = 0.25)
        card_left_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=STREPTOMYCIN_CYAN, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([-3.2, 0.25, 0])

        card_left_title = CleanText("THE MATHEMATICAL MECHANISM", font_size=15, color=STREPTOMYCIN_CYAN)
        card_left_title.move_to([-3.2, 1.95, 0])

        # Interactive schematic: Patient Pool -> [Coin / Envelopes] -> Arm A / Arm B
        pool_box = VGroup(
            RoundedRectangle(corner_radius=0.06, width=2.4, height=0.6, fill_color="#1e293b", fill_opacity=0.8, stroke_color=TEXT_MUTED),
            CleanText("Patient Pool (N=107)", font_size=11, color=TEXT_MAIN)
        ).move_to([-3.2, 1.15, 0])

        rand_coin = VGroup(
            Circle(radius=0.32, fill_color="#334155", fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=2),
            CleanText("Pr=0.5", font_size=10, color=AMBER_GOLD)
        ).move_to([-3.2, 0.2, 0])

        arr_down = Arrow(pool_box.get_bottom(), rand_coin.get_top(), buff=0.08, color=AMBER_GOLD, stroke_width=2.5)

        arm_a_box = VGroup(
            RoundedRectangle(corner_radius=0.06, width=2.3, height=0.55, fill_color="#1e293b", fill_opacity=0.8, stroke_color=STREPTOMYCIN_CYAN),
            CleanText("Treated (N=55)", font_size=11, color=STREPTOMYCIN_CYAN)
        ).move_to([-4.4, -0.65, 0])

        arm_b_box = VGroup(
            RoundedRectangle(corner_radius=0.06, width=2.3, height=0.55, fill_color="#1e293b", fill_opacity=0.8, stroke_color=TEXT_MUTED),
            CleanText("Control (N=52)", font_size=11, color=TEXT_MUTED)
        ).move_to([-2.0, -0.65, 0])

        arr_to_a = Arrow(rand_coin.get_bottom() + LEFT * 0.1, arm_a_box.get_top(), buff=0.08, color=STREPTOMYCIN_CYAN, stroke_width=2.5)
        arr_to_b = Arrow(rand_coin.get_bottom() + RIGHT * 0.1, arm_b_box.get_top(), buff=0.08, color=TEXT_MUTED, stroke_width=2.5)

        left_footer_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.85,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=STREPTOMYCIN_CYAN, stroke_width=1
        ).move_to([-3.2, -1.35, 0])
        left_footer_txt = CleanText(
            "THE LAW OF LARGE NUMBERS: Every patient covariate U\nhas equal expectation in both groups: E[U | A] = E[U | B].",
            font_size=9.8, color=STREPTOMYCIN_CYAN
        ).move_to(left_footer_bg.get_center())

        left_group = VGroup(
            card_left_bg, card_left_title, pool_box, arr_down, rand_coin,
            arr_to_a, arr_to_b, arm_a_box, arm_b_box, left_footer_bg, left_footer_txt
        )

        # 4. Right Card: Baseline Covariate Balance Table (x = +3.2, y = 0.25)
        card_right_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=CLINICAL_EMERALD, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([3.2, 0.25, 0])

        card_right_title = CleanText("EMPIRICAL COVARIATE BALANCE (1948)", font_size=15, color=CLINICAL_EMERALD)
        card_right_title.move_to([3.2, 1.95, 0])

        # Table rows
        row_h = CleanText("Baseline Metric             Streptomycin    Control", font_size=10.2, color=AMBER_GOLD)
        row_1 = CleanText("Mean Patient Age             28.4 years      28.1 years", font_size=10.2, color=TEXT_MAIN)
        row_2 = CleanText("Acute Bilateral Disease      64% (35/55)     65% (34/52)", font_size=10.2, color=TEXT_MAIN)
        row_3 = CleanText("Gross Cavitation at Baseline 51% (28/55)     52% (27/52)", font_size=10.2, color=TEXT_MAIN)
        row_4 = CleanText("High Pyrexia / Fever         56% (31/55)     54% (28/52)", font_size=10.2, color=TEXT_MAIN)
        row_5 = CleanText("6-Month Marked Radiological Clearing: 51% vs 8%", font_size=10.0, color=CLINICAL_EMERALD)

        table_group = VGroup(row_h, row_1, row_2, row_3, row_4, row_5).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        table_group.move_to([3.2, 0.35, 0])

        right_footer_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.85,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=CLINICAL_EMERALD, stroke_width=1
        ).move_to([3.2, -1.35, 0])
        right_footer_txt = CleanText(
            "RESULT: P < 0.001 marked radiological clearing!\nDifference cannot be explained by baseline disparity.",
            font_size=9.8, color=CLINICAL_EMERALD
        ).move_to(right_footer_bg.get_center())

        right_group = VGroup(card_right_bg, card_right_title, table_group, right_footer_bg, right_footer_txt)

        # Animation Timeline (Total: 31.08s)
        self.play(FadeIn(left_group, shift=RIGHT * 0.2), run_time=2.0)
        self.wait(2.5)

        self.play(FadeIn(right_group, shift=LEFT * 0.2), run_time=2.0)
        self.wait(3.0)

        # Pulse the randomization coin and table outcome
        self.play(
            rand_coin.animate.scale(1.2),
            row_5.animate.scale(1.05),
            run_time=1.5
        )
        self.play(
            rand_coin.animate.scale(1/1.2),
            row_5.animate.scale(1/1.05),
            run_time=1.2
        )
        self.wait(4.0)

        # Bottom summary callout
        bottom_bar = RoundedRectangle(
            corner_radius=0.08, width=11.6, height=0.55,
            fill_color="#0b1329", fill_opacity=0.95,
            stroke_color=CLINICAL_EMERALD, stroke_width=1.5
        ).move_to([0, -2.4, 0])
        bottom_txt = CleanText(
            "“We randomize the trial — and where there was superstition and bias, mathematics reveals truth.”",
            font_size=12, color=WARM_PARCHMENT
        ).move_to(bottom_bar.get_center())

        self.play(FadeIn(bottom_bar), FadeIn(bottom_txt), run_time=1.5)
        # Timing calculation:
        # 1.2 + 2.0 + 2.5 + 2.0 + 3.0 + 1.5 + 1.2 + 4.0 + 1.5 = 18.90s.
        # 31.08 - 18.90 = 12.18s.
        self.wait(12.18)
