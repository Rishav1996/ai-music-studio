"""Scene 02: Verse 1A (00:24.50 - 00:40.50, Duration: 16.00s)
The Anatomy of Selection Bias & Confounding by Indication.
Why observational comparisons mislead physicians and policy makers.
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


class Scene02Verse1(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header(
            "THE PATHOLOGY OF SELECTION BIAS",
            "Why Observational Medicine Fails: Confounding by Indication"
        )
        badge = create_badge("EPIDEMIOLOGY 101", ERROR_CRIMSON)

        # 2. Main Content Panel
        panel = create_content_panel(width=13.0, height=5.2)

        self.play(FadeIn(panel), FadeIn(header), FadeIn(badge), run_time=1.0)

        # 3. Left Card: The Observational Trap (x = -3.2, y = 0.25)
        card_left_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=ERROR_CRIMSON, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([-3.2, 0.25, 0])

        card_left_title = CleanText("THE OBSERVATIONAL TRAP", font_size=15, color=ERROR_CRIMSON)
        card_left_title.move_to([-3.2, 1.95, 0])

        left_lines = VGroup(
            CleanText("• Physicians naturally allocate drugs based on patient state", font_size=11.5, color=TEXT_MAIN),
            CleanText("• Severe patients receive aggressive experimental therapy", font_size=11.5, color=ERROR_CRIMSON),
            CleanText("• Mild patients receive standard bed rest or placebos", font_size=11.5, color=CLINICAL_EMERALD),
            CleanText("• Flawed Conclusion: Drug group suffers higher mortality!", font_size=11.5, color=ERROR_CRIMSON),
            CleanText("• The drug did not cause death; baseline severity did", font_size=11.5, color=TEXT_MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        left_lines.move_to([-3.2, 0.45, 0])

        formula_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.95,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=ERROR_CRIMSON, stroke_width=1
        ).move_to([-3.2, -1.40, 0])
        formula_txt = CleanText(
            "SPURIOUS BIAS:\nP(Mortality | Treated) > P(Mortality | Untreated)\nbecause treatment is confounded by baseline severity.",
            font_size=9.5, color=ERROR_CRIMSON
        ).move_to(formula_bg.get_center())

        left_group = VGroup(card_left_bg, card_left_title, left_lines, formula_bg, formula_txt)

        # 4. Right Card: The Confounded Causal Triad (x = +3.2, y = 0.25)
        card_right_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=AMBER_GOLD, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([3.2, 0.25, 0])

        card_right_title = CleanText("CONFOUNDER TRIAD (OBSERVATIONAL)", font_size=14, color=AMBER_GOLD)
        card_right_title.move_to([3.2, 1.95, 0])

        # DAG Nodes in Right Card
        # Z (Severity) at top: [3.2, 1.1, 0]
        # X (Treatment) at bottom-left: [1.6, -0.25, 0]
        # Y (Outcome/Mortality) at bottom-right: [4.8, -0.25, 0]
        node_z = VGroup(
            RoundedRectangle(corner_radius=0.08, width=2.4, height=0.55, fill_color="#334155", fill_opacity=0.8, stroke_color=AMBER_GOLD),
            CleanText("Z: Severity / Age", font_size=11, color=AMBER_GOLD)
        ).move_to([3.2, 1.05, 0])

        node_x = VGroup(
            RoundedRectangle(corner_radius=0.08, width=1.8, height=0.55, fill_color="#334155", fill_opacity=0.8, stroke_color=STREPTOMYCIN_CYAN),
            CleanText("X: Treatment", font_size=10, color=STREPTOMYCIN_CYAN)
        ).move_to([1.6, -0.25, 0])

        node_y = VGroup(
            RoundedRectangle(corner_radius=0.08, width=1.8, height=0.55, fill_color="#334155", fill_opacity=0.8, stroke_color=CLINICAL_EMERALD),
            CleanText("Y: Recovery", font_size=10, color=CLINICAL_EMERALD)
        ).move_to([4.8, -0.25, 0])

        # Arrows: Z -> X, Z -> Y, X -> Y
        arr_zx = Arrow(node_z.get_bottom() + LEFT * 0.3, node_x.get_top(), buff=0.1, color=ERROR_CRIMSON, stroke_width=2.5)
        arr_zy = Arrow(node_z.get_bottom() + RIGHT * 0.3, node_y.get_top(), buff=0.1, color=ERROR_CRIMSON, stroke_width=2.5)
        arr_xy = Arrow(node_x.get_right(), node_y.get_left(), buff=0.08, color=TEXT_MAIN, stroke_width=2.5)

        arr_labels = VGroup(
            CleanText("Indication", font_size=10, color=ERROR_CRIMSON).next_to(arr_zx, LEFT, buff=0.08),
            CleanText("Prognosis", font_size=10, color=ERROR_CRIMSON).next_to(arr_zy, RIGHT, buff=0.08),
            CleanText("True Causal?", font_size=10, color=TEXT_MAIN).next_to(arr_xy, UP, buff=0.10)
        )

        right_bot_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.95,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=SLATE_BORDER, stroke_width=1
        ).move_to([3.2, -1.40, 0])
        right_bot_txt = CleanText(
            "BACKDOOR PATH: X <- Z -> Y contaminates correlation.\nObservational medicine cannot distinguish X -> Y from Z.",
            font_size=9.8, color=WARM_PARCHMENT
        ).move_to(right_bot_bg.get_center())

        dag_group = VGroup(node_z, node_x, node_y, arr_zx, arr_zy, arr_xy, arr_labels)
        right_group = VGroup(card_right_bg, card_right_title, dag_group, right_bot_bg, right_bot_txt)

        # Animation Timeline (Total: 16.00s)
        self.play(FadeIn(left_group, shift=RIGHT * 0.2), run_time=1.5)
        self.wait(1.5)

        self.play(FadeIn(right_group, shift=LEFT * 0.2), run_time=1.5)
        self.wait(2.0)

        # Pulse the confounding arrows in red
        self.play(
            arr_zx.animate.set_stroke(ERROR_CRIMSON, width=4.0),
            arr_zy.animate.set_stroke(ERROR_CRIMSON, width=4.0),
            run_time=1.2
        )
        self.wait(2.0)

        # Bottom summary callout
        bottom_bar = RoundedRectangle(
            corner_radius=0.08, width=11.6, height=0.55,
            fill_color="#0b1329", fill_opacity=0.95,
            stroke_color=ERROR_CRIMSON, stroke_width=1.5
        ).move_to([0, -2.4, 0])
        bottom_txt = CleanText(
            "Bradford Hill realized: Only an artificial lottery could sever the link between doctor preference and patient fate.",
            font_size=12, color=TEXT_MAIN
        ).move_to(bottom_bar.get_center())

        self.play(FadeIn(bottom_bar), FadeIn(bottom_txt), run_time=1.2)
        self.wait(4.1)
