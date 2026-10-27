"""Scene 07: Chorus 2 (02:00.50 - 02:30.00, Duration: 29.50s)
The Causal DAG: Surgical Graph Mutilation & The do-Operator.
How randomization cuts the backdoor path between confounders and treatment.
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


class Scene07Chorus2(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header(
            "THE CAUSAL GRAPH: SURGICAL MUTILATION",
            "Breaking the Backdoor Path via Randomized Intervention do(X)"
        )
        badge = create_badge("PEARL-HILL SYNTHESIS", VIOLET_CAUSAL)

        # 2. Main Content Panel
        panel = create_content_panel(width=13.0, height=5.2)

        self.play(FadeIn(panel), FadeIn(header), FadeIn(badge), run_time=1.2)

        # 3. Left Card: Observational vs Interventional Graphs (x = -3.2, y = 0.25)
        card_left_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=VIOLET_CAUSAL, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([-3.2, 0.25, 0])

        card_left_title = CleanText("OBSERVATIONAL DAG (PASSIVE)", font_size=15, color=ERROR_CRIMSON)
        card_left_title.move_to([-3.2, 1.95, 0])

        # Nodes for Observational DAG
        u_box = VGroup(
            RoundedRectangle(corner_radius=0.06, width=2.0, height=0.5, fill_color="#334155", fill_opacity=0.8, stroke_color=ERROR_CRIMSON),
            CleanText("U: Confounders", font_size=10, color=ERROR_CRIMSON)
        ).move_to([-3.2, 1.1, 0])

        x_box = VGroup(
            RoundedRectangle(corner_radius=0.06, width=1.8, height=0.5, fill_color="#334155", fill_opacity=0.8, stroke_color=STREPTOMYCIN_CYAN),
            CleanText("X: Treatment", font_size=10, color=STREPTOMYCIN_CYAN)
        ).move_to([-4.4, -0.1, 0])

        y_box = VGroup(
            RoundedRectangle(corner_radius=0.06, width=1.8, height=0.5, fill_color="#334155", fill_opacity=0.8, stroke_color=CLINICAL_EMERALD),
            CleanText("Y: Survival", font_size=10, color=CLINICAL_EMERALD)
        ).move_to([-2.0, -0.1, 0])

        arr_ux = Arrow(u_box.get_bottom() + LEFT * 0.2, x_box.get_top(), buff=0.08, color=ERROR_CRIMSON, stroke_width=2.5)
        arr_uy = Arrow(u_box.get_bottom() + RIGHT * 0.2, y_box.get_top(), buff=0.08, color=ERROR_CRIMSON, stroke_width=2.5)
        arr_xy = Arrow(x_box.get_right(), y_box.get_left(), buff=0.08, color=TEXT_MAIN, stroke_width=2.5)

        obs_dag = VGroup(u_box, x_box, y_box, arr_ux, arr_uy, arr_xy)

        left_footer_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.85,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=ERROR_CRIMSON, stroke_width=1
        ).move_to([-3.2, -1.40, 0])
        left_footer_txt = CleanText(
            "BACKDOOR LEAK: Association flows along X <- U -> Y.\nP(Y | X) conflates true causal power with confounding.",
            font_size=10.0, color=ERROR_CRIMSON
        ).move_to(left_footer_bg.get_center())

        left_group = VGroup(card_left_bg, card_left_title, obs_dag, left_footer_bg, left_footer_txt)

        # 4. Right Card: Mutilated Randomized DAG (x = +3.2, y = 0.25)
        card_right_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=CLINICAL_EMERALD, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([3.2, 0.25, 0])

        card_right_title = CleanText("INTERVENTIONAL DAG: do(X)", font_size=15, color=CLINICAL_EMERALD)
        card_right_title.move_to([3.2, 1.95, 0])

        # Nodes for Interventional DAG: Spaced widely to prevent any overlap
        coin_box = VGroup(
            RoundedRectangle(corner_radius=0.06, width=1.6, height=0.5, fill_color="#334155", fill_opacity=0.8, stroke_color=AMBER_GOLD),
            CleanText("Lottery R", font_size=10, color=AMBER_GOLD)
        ).move_to([1.8, 1.1, 0])

        u2_box = VGroup(
            RoundedRectangle(corner_radius=0.06, width=1.8, height=0.5, fill_color="#334155", fill_opacity=0.8, stroke_color=TEXT_MUTED),
            CleanText("U: Confounders", font_size=10, color=TEXT_MUTED)
        ).move_to([4.4, 1.1, 0])

        x2_box = VGroup(
            RoundedRectangle(corner_radius=0.06, width=2.0, height=0.5, fill_color="#334155", fill_opacity=0.8, stroke_color=STREPTOMYCIN_CYAN),
            CleanText("X: do(Treatment)", font_size=10, color=STREPTOMYCIN_CYAN)
        ).move_to([1.8, -0.15, 0])

        y2_box = VGroup(
            RoundedRectangle(corner_radius=0.06, width=1.8, height=0.5, fill_color="#334155", fill_opacity=0.8, stroke_color=CLINICAL_EMERALD),
            CleanText("Y: Survival", font_size=10, color=CLINICAL_EMERALD)
        ).move_to([4.4, -0.15, 0])

        arr_rx = Arrow(coin_box.get_bottom(), x2_box.get_top(), buff=0.08, color=AMBER_GOLD, stroke_width=2.5)
        arr_u2y = Arrow(u2_box.get_bottom(), y2_box.get_top(), buff=0.08, color=TEXT_MUTED, stroke_width=2.0)
        arr_x2y = Arrow(x2_box.get_right(), y2_box.get_left(), buff=0.08, color=CLINICAL_EMERALD, stroke_width=3.0)

        # Severed arrow marked with red cross
        cut_mark = CleanText("SEVERED!", font_size=10, color=ERROR_CRIMSON).move_to([3.1, 0.48, 0])

        rct_dag = VGroup(coin_box, u2_box, x2_box, y2_box, arr_rx, arr_u2y, arr_x2y, cut_mark)

        right_footer_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.85,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=CLINICAL_EMERALD, stroke_width=1
        ).move_to([3.2, -1.40, 0])
        right_footer_txt = CleanText(
            "GRAPH SURGERY: Random assignment severs U -> X.\nTherefore: P(Y | do(X)) = P(Y | X) - Pure Causal Effect!",
            font_size=10.0, color=CLINICAL_EMERALD
        ).move_to(right_footer_bg.get_center())

        right_group = VGroup(card_right_bg, card_right_title, rct_dag, right_footer_bg, right_footer_txt)

        # Animation Timeline (Total: 29.50s)
        self.play(FadeIn(left_group, shift=RIGHT * 0.2), run_time=2.0)
        self.wait(2.5)

        self.play(FadeIn(right_group, shift=LEFT * 0.2), run_time=2.0)
        self.wait(3.0)

        # Pulse the severed arrow and causal arrow
        self.play(
            cut_mark.animate.scale(1.3),
            arr_x2y.animate.set_stroke(AMBER_GOLD, width=4.5),
            run_time=1.5
        )
        self.play(
            cut_mark.animate.scale(1/1.3),
            arr_x2y.animate.set_stroke(CLINICAL_EMERALD, width=3.0),
            run_time=1.2
        )
        self.wait(3.5)

        # Bottom summary callout
        bottom_bar = RoundedRectangle(
            corner_radius=0.08, width=11.6, height=0.55,
            fill_color="#0b1329", fill_opacity=0.95,
            stroke_color=CLINICAL_EMERALD, stroke_width=1.5
        ).move_to([0, -2.4, 0])
        bottom_txt = CleanText(
            "“By the toss of a coin, nature’s hidden confounders are stripped of their power.”",
            font_size=12, color=WARM_PARCHMENT
        ).move_to(bottom_bar.get_center())

        self.play(FadeIn(bottom_bar), FadeIn(bottom_txt), run_time=1.5)
        # Timing calculation:
        # 1.2 + 2.0 + 2.5 + 2.0 + 3.0 + 1.5 + 1.2 + 3.5 + 1.5 = 18.40s.
        # 29.50 - 18.40 = 11.10s.
        self.wait(11.10)
