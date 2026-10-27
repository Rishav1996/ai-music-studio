"""Scene 05: Verse 2A (01:27.50 - 01:44.50, Duration: 17.00s)
1950: The Doll & Hill Tobacco Epidemic.
Retrospective Case-Control Design & The Dose-Response Gradient.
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


class Scene05Verse2A(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header(
            "1950: THE DOLL & HILL SMOKING STUDY",
            "Retrospective Case-Control Design & The Dose-Response Gradient"
        )
        badge = create_badge("CASE-CONTROL EVIDENCE", ERROR_CRIMSON)

        # 2. Main Content Panel
        panel = create_content_panel(width=13.0, height=5.2)

        self.play(FadeIn(panel), FadeIn(header), FadeIn(badge), run_time=1.0)

        # 3. Left Card: The Case-Control Design (x = -3.2, y = 0.25)
        card_left_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=ERROR_CRIMSON, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([-3.2, 0.25, 0])

        card_left_title = CleanText("LONDON HOSPITALS (N=1,465 PAIRS)", font_size=15, color=ERROR_CRIMSON)
        card_left_title.move_to([-3.2, 1.95, 0])

        left_lines = VGroup(
            CleanText("• Post-war UK lung carcinoma deaths rose six-fold", font_size=11.2, color=TEXT_MAIN),
            CleanText("• Suspected causes: Tarmac roads, motor exhaust, coal gas", font_size=11.2, color=TEXT_MUTED),
            CleanText("• Doll & Hill interviewed 1,465 lung cancer patients", font_size=11.2, color=TEXT_MAIN),
            CleanText("• Matched against 1,465 non-cancer hospital controls", font_size=11.2, color=AMBER_GOLD),
            CleanText("• Astonishing finding: Only 2 of 649 men were non-smokers!", font_size=11.2, color=ERROR_CRIMSON),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.20)
        left_lines.move_to([-3.2, 0.45, 0])

        left_footer_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.85,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=ERROR_CRIMSON, stroke_width=1
        ).move_to([-3.2, -1.35, 0])
        left_footer_txt = CleanText(
            "ODDS RATIO > 20: Lung carcinoma patients were\nheavy consumers of manufactured cigarettes.",
            font_size=10.0, color=ERROR_CRIMSON
        ).move_to(left_footer_bg.get_center())

        left_group = VGroup(card_left_bg, card_left_title, left_lines, left_footer_bg, left_footer_txt)

        # 4. Right Card: Biological Gradient (x = +3.2, y = 0.25)
        card_right_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=AMBER_GOLD, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([3.2, 0.25, 0])

        card_right_title = CleanText("THE DOSE-RESPONSE GRADIENT", font_size=15, color=AMBER_GOLD)
        card_right_title.move_to([3.2, 1.95, 0])

        # Dose-response visual bars
        b1 = RoundedRectangle(corner_radius=0.06, width=1.3, height=0.45, fill_color="#334155", fill_opacity=0.8, stroke_color=TEXT_MUTED)
        t1 = CleanText("1-14 cigs/day: 7.6x risk", font_size=10.5, color=TEXT_MAIN)
        g1 = VGroup(b1, t1).arrange(RIGHT, buff=0.2)

        b2 = RoundedRectangle(corner_radius=0.06, width=2.1, height=0.45, fill_color="#475569", fill_opacity=0.8, stroke_color=AMBER_GOLD)
        t2 = CleanText("15-24 cigs/day: 13.5x risk", font_size=10.5, color=AMBER_GOLD)
        g2 = VGroup(b2, t2).arrange(RIGHT, buff=0.2)

        b3 = RoundedRectangle(corner_radius=0.06, width=2.9, height=0.45, fill_color="#64748b", fill_opacity=0.8, stroke_color=ERROR_CRIMSON)
        t3 = CleanText("25+ cigs/day: 25.0x risk", font_size=10.5, color=ERROR_CRIMSON)
        g3 = VGroup(b3, t3).arrange(RIGHT, buff=0.2)

        dose_bars = VGroup(g1, g2, g3).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([3.2, 0.45, 0])

        right_footer_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.85,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=AMBER_GOLD, stroke_width=1
        ).move_to([3.2, -1.35, 0])
        right_footer_txt = CleanText(
            "MONOTONIC DOSE GRADIENT: As cigarette smoking climbed,\nrelative risk of lung malignancy soared exponentially.",
            font_size=9.8, color=WARM_PARCHMENT
        ).move_to(right_footer_bg.get_center())

        right_group = VGroup(card_right_bg, card_right_title, dose_bars, right_footer_bg, right_footer_txt)

        # Animation Timeline (Total: 17.00s)
        self.play(FadeIn(left_group, shift=RIGHT * 0.2), run_time=1.5)
        self.wait(1.5)

        self.play(FadeIn(right_group, shift=LEFT * 0.2), run_time=1.5)
        self.wait(2.0)

        # Pulse highest risk bar
        self.play(
            g3.animate.scale(1.08),
            run_time=1.0
        )
        self.play(
            g3.animate.scale(1/1.08),
            run_time=0.8
        )
        self.wait(2.0)

        # Bottom summary callout
        bottom_bar = RoundedRectangle(
            corner_radius=0.08, width=11.6, height=0.55,
            fill_color="#0b1329", fill_opacity=0.95,
            stroke_color=AMBER_GOLD, stroke_width=1.5
        ).move_to([0, -2.4, 0])
        bottom_txt = CleanText(
            "In 1951, Doll and Hill launched the British Doctors Study: Tracking 40,000 physicians prospectively.",
            font_size=12, color=AMBER_GOLD
        ).move_to(bottom_bar.get_center())

        self.play(FadeIn(bottom_bar), FadeIn(bottom_txt), run_time=1.2)
        # Timing calculation:
        # 1.0 + 1.5 + 1.5 + 1.5 + 2.0 + 1.0 + 0.8 + 2.0 + 1.2 = 12.50s.
        # 17.00 - 12.50 = 4.50s.
        self.wait(4.50)
