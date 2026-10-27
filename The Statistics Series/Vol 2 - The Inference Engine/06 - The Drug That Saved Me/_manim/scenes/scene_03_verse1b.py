"""Scene 03: Verse 1B (00:40.50 - 00:56.42, Duration: 15.92s)
1948: The Streptomycin Trial & The Numbered Sealed Envelopes.
How ethical scarcity forced the creation of the first randomized controlled trial.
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


class Scene03Verse1B(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header(
            "1948: THE STREPTOMYCIN TRIAL",
            "The World's First Double-Blind Randomized Controlled Trial"
        )
        badge = create_badge("MRC PROTOCOL", STREPTOMYCIN_CYAN)

        # 2. Main Content Panel
        panel = create_content_panel(width=13.0, height=5.2)

        self.play(FadeIn(panel), FadeIn(header), FadeIn(badge), run_time=1.0)

        # 3. Left Card: The Scarcity Dilemma (x = -3.2, y = 0.25)
        card_left_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=AMBER_GOLD, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([-3.2, 0.25, 0])

        card_left_title = CleanText("POST-WAR SCARCITY & ETHICS", font_size=15, color=AMBER_GOLD)
        card_left_title.move_to([-3.2, 1.95, 0])

        left_lines = VGroup(
            CleanText("• Streptomycin isolated in 1943 by Selman Waksman", font_size=11.2, color=TEXT_MAIN),
            CleanText("• Post-war UK treasury had only 50 kilograms of drug", font_size=11.2, color=AMBER_GOLD),
            CleanText("• Not enough for thousands dying of pulmonary TB", font_size=11.2, color=ERROR_CRIMSON),
            CleanText("• Ethical dilemma: Giving it arbitrarily favors the connected", font_size=11.2, color=TEXT_MAIN),
            CleanText("• Hill's insight: Random allocation is the ONLY ethical answer", font_size=11.2, color=CLINICAL_EMERALD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        left_lines.move_to([-3.2, 0.45, 0])

        left_footer_bg = RoundedRectangle(
            corner_radius=0.08, width=5.4, height=0.85,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=AMBER_GOLD, stroke_width=1
        ).move_to([-3.2, -1.35, 0])
        left_footer_txt = CleanText(
            '"When there is not enough medicine for all,\nequal lottery is more moral than physician favoritism."',
            font_size=10.5, color=WARM_PARCHMENT
        ).move_to(left_footer_bg.get_center())

        left_group = VGroup(card_left_bg, card_left_title, left_lines, left_footer_bg, left_footer_txt)

        # 4. Right Card: The Envelope Protocol (x = +3.2, y = 0.25)
        card_right_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=STREPTOMYCIN_CYAN, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([3.2, 0.25, 0])

        card_right_title = CleanText("THE CONCEALED RANDOMIZATION", font_size=15, color=STREPTOMYCIN_CYAN)
        card_right_title.move_to([3.2, 1.95, 0])

        # Envelopes visual representation
        env_1 = RoundedRectangle(corner_radius=0.05, width=1.5, height=0.9, fill_color="#334155", fill_opacity=0.9, stroke_color=AMBER_GOLD)
        t_1 = CleanText("ENV #01\n[S]", font_size=10, color=AMBER_GOLD)
        e1_grp = VGroup(env_1, t_1)

        env_2 = RoundedRectangle(corner_radius=0.05, width=1.5, height=0.9, fill_color="#334155", fill_opacity=0.9, stroke_color=TEXT_MUTED)
        t_2 = CleanText("ENV #02\n[C]", font_size=10, color=TEXT_MUTED)
        e2_grp = VGroup(env_2, t_2)

        env_3 = RoundedRectangle(corner_radius=0.05, width=1.5, height=0.9, fill_color="#334155", fill_opacity=0.9, stroke_color=AMBER_GOLD)
        t_3 = CleanText("ENV #03\n[S]", font_size=10, color=AMBER_GOLD)
        e3_grp = VGroup(env_3, t_3)

        env_row = VGroup(e1_grp, e2_grp, e3_grp).arrange(RIGHT, buff=0.25).move_to([3.2, 1.05, 0])

        right_lines = VGroup(
            CleanText("1. Sequentially numbered opaque envelopes kept at MRC", font_size=10.8, color=TEXT_MAIN),
            CleanText("2. Doctor registers patient BEFORE envelope is opened", font_size=10.8, color=CLINICAL_EMERALD),
            CleanText("3. Arm S: Streptomycin + Bed Rest (N = 55)", font_size=10.8, color=STREPTOMYCIN_CYAN),
            CleanText("4. Arm C: Bed Rest Alone (N = 52)", font_size=10.8, color=TEXT_MUTED),
            CleanText("5. Blinded independent chest radiograph readings", font_size=10.8, color=AMBER_GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        right_lines.move_to([3.2, -0.2, 0])

        right_footer_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.85,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=STREPTOMYCIN_CYAN, stroke_width=1
        ).move_to([3.2, -1.35, 0])
        right_footer_txt = CleanText(
            "DOUBLE BLINDING & RANDOM ALLOCATION: Eliminating\nallocation bias, observer bias, and treatment preference.",
            font_size=10.0, color=STREPTOMYCIN_CYAN
        ).move_to(right_footer_bg.get_center())

        right_group = VGroup(card_right_bg, card_right_title, env_row, right_lines, right_footer_bg, right_footer_txt)

        # Animation Timeline (Total: 15.92s)
        self.play(FadeIn(left_group, shift=RIGHT * 0.2), run_time=1.5)
        self.wait(1.5)

        self.play(FadeIn(right_group, shift=LEFT * 0.2), run_time=1.5)
        self.wait(2.0)

        # Pulse the envelope row
        self.play(
            e1_grp.animate.scale(1.08),
            e2_grp.animate.scale(1.08),
            e3_grp.animate.scale(1.08),
            run_time=1.0
        )
        self.play(
            e1_grp.animate.scale(1/1.08),
            e2_grp.animate.scale(1/1.08),
            e3_grp.animate.scale(1/1.08),
            run_time=0.8
        )
        self.wait(1.5)

        # Bottom summary callout
        bottom_bar = RoundedRectangle(
            corner_radius=0.08, width=11.6, height=0.55,
            fill_color="#0b1329", fill_opacity=0.95,
            stroke_color=CLINICAL_EMERALD, stroke_width=1.5
        ).move_to([0, -2.4, 0])
        bottom_txt = CleanText(
            "October 1948, British Medical Journal: The modern clinical trial protocol is born.",
            font_size=12, color=CLINICAL_EMERALD
        ).move_to(bottom_bar.get_center())

        self.play(FadeIn(bottom_bar), FadeIn(bottom_txt), run_time=1.2)
        # Remaining time to reach 15.92s:
        # 1.0 + 1.5 + 1.5 + 1.5 + 2.0 + 1.0 + 0.8 + 1.5 + 1.2 = 12.00s.
        # 15.92 - 12.00 = 3.92s.
        self.wait(3.92)
