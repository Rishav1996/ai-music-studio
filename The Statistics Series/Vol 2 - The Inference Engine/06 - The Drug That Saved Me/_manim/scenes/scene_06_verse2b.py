"""Scene 06: Verse 2B (01:44.50 - 02:00.50, Duration: 16.00s)
Fisher's Objection & The Constitutional Confounder Hypothesis.
How Austin Bradford Hill and Jerome Cornfield disproved Fisher's challenge.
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


class Scene06Verse2B(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header(
            "FISHER'S OBJECTION: THE GENETIC HYPOTHESIS",
            "Correlation vs Causation in Observational Epidemiology"
        )
        badge = create_badge("THE GREAT CAUSAL DEBATE", VIOLET_CAUSAL)

        # 2. Main Content Panel
        panel = create_content_panel(width=13.0, height=5.2)

        self.play(FadeIn(panel), FadeIn(header), FadeIn(badge), run_time=1.0)

        # 3. Left Card: Fisher's Objection (x = -3.2, y = 0.25)
        card_left_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=VIOLET_CAUSAL, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([-3.2, 0.25, 0])

        card_left_title = CleanText("RONALD FISHER'S SKEPTICISM", font_size=15, color=VIOLET_CAUSAL)
        card_left_title.move_to([-3.2, 1.95, 0])

        left_lines = VGroup(
            CleanText("• Sir Ronald Fisher: Smoking is not randomized!", font_size=11.2, color=TEXT_MAIN),
            CleanText("• The 'Constitutional Hypothesis': A hidden genetic trait", font_size=11.2, color=AMBER_GOLD),
            CleanText("• Gene causes both nicotine craving AND lung cancer", font_size=11.2, color=ERROR_CRIMSON),
            CleanText("• If true, smoking is merely an innocent correlated marker", font_size=11.2, color=TEXT_MAIN),
            CleanText("• Warning: Quitting would not save a single life if genetic", font_size=11.2, color=TEXT_MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.20)
        left_lines.move_to([-3.2, 0.45, 0])

        left_footer_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.95,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=VIOLET_CAUSAL, stroke_width=1
        ).move_to([-3.2, -1.40, 0])
        left_footer_txt = CleanText(
            "FISHER'S CHALLENGE:\nObservational studies cannot rule out hidden confounders\nwithout direct random allocation.",
            font_size=9.5, color=VIOLET_CAUSAL
        ).move_to(left_footer_bg.get_center())

        left_group = VGroup(card_left_bg, card_left_title, left_lines, left_footer_bg, left_footer_txt)

        # 4. Right Card: The Cornfield-Hill Refutation (x = +3.2, y = 0.25)
        card_right_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=CLINICAL_EMERALD, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([3.2, 0.25, 0])

        card_right_title = CleanText("THE MATHEMATICAL REFUTATION", font_size=15, color=CLINICAL_EMERALD)
        card_right_title.move_to([3.2, 1.95, 0])

        right_lines = VGroup(
            CleanText("1. Cornfield Inequality (1959): Mathematical bound on bias", font_size=10.5, color=AMBER_GOLD),
            CleanText("2. To explain a 25x risk, a gene must be 25x more frequent", font_size=10.5, color=TEXT_MAIN),
            CleanText("3. Requires 100% smokers & 0% non-smokers: Impossible", font_size=10.5, color=CLINICAL_EMERALD),
            CleanText("4. Cessation Data: Doctors who quit had their risk drop 50%", font_size=10.5, color=CLINICAL_EMERALD),
            CleanText("5. Biological Plausibility: Tar carcinogens isolated in lab", font_size=10.5, color=TEXT_MAIN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        right_lines.move_to([3.2, 0.40, 0])

        right_footer_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.95,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=CLINICAL_EMERALD, stroke_width=1
        ).move_to([3.2, -1.40, 0])
        right_footer_txt = CleanText(
            "CESSATION EFFECT:\nA fixed genetic constitution cannot magically repair itself\nsimply when a person stops smoking.",
            font_size=9.5, color=CLINICAL_EMERALD
        ).move_to(right_footer_bg.get_center())

        right_group = VGroup(card_right_bg, card_right_title, right_lines, right_footer_bg, right_footer_txt)

        # Animation Timeline (Total: 16.00s)
        self.play(FadeIn(left_group, shift=RIGHT * 0.2), run_time=1.5)
        self.wait(1.5)

        self.play(FadeIn(right_group, shift=LEFT * 0.2), run_time=1.5)
        self.wait(2.0)

        # Pulse cessation evidence
        self.play(
            right_footer_bg.animate.set_stroke(AMBER_GOLD, width=2.0),
            right_footer_txt.animate.set_color(AMBER_GOLD),
            run_time=1.0
        )
        self.wait(2.0)

        # Bottom summary callout
        bottom_bar = RoundedRectangle(
            corner_radius=0.08, width=11.6, height=0.55,
            fill_color="#0b1329", fill_opacity=0.95,
            stroke_color=CLINICAL_EMERALD, stroke_width=1.5
        ).move_to([0, -2.4, 0])
        bottom_txt = CleanText(
            "Hill demonstrated: Observational association, backed by consistency and cessation, proves causation.",
            font_size=12, color=TEXT_MAIN
        ).move_to(bottom_bar.get_center())

        self.play(FadeIn(bottom_bar), FadeIn(bottom_txt), run_time=1.2)
        # Timing calculation:
        # 1.0 + 1.5 + 1.5 + 1.5 + 2.0 + 1.0 + 2.0 + 1.2 = 11.70s.
        # 16.00 - 11.70 = 4.30s.
        self.wait(4.30)
