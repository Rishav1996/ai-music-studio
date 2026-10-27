"""Scene 09: Outro (02:47.00 - 03:01.91, Duration: 14.91s)
1991: The Stopping of the Cough & Global Clinical Trial Legacy.
The full biographical resolution of Sir Austin Bradford Hill (1897-1991).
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


class Scene09Outro(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header(
            "1991: THE PASSING OF THE AIRMAN",
            "Sir Austin Bradford Hill (1897–1991) & The Foundation of Modern Medicine"
        )
        badge = create_badge("ETERNAL LEGACY", AMBER_GOLD)

        # 2. Main Content Panel
        panel = create_content_panel(width=13.0, height=5.2)

        self.play(FadeIn(panel), FadeIn(header), FadeIn(badge), run_time=1.0)

        # 3. Left Card: The Century Arc (x = -3.2, y = 0.25)
        card_left_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=AMBER_GOLD, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([-3.2, 0.25, 0])

        card_left_title = CleanText("THE CENTURY ARC (1897-1991)", font_size=15, color=AMBER_GOLD)
        card_left_title.move_to([-3.2, 1.95, 0])

        left_lines = VGroup(
            CleanText("• 1916: Diagnosed with terminal TB, given months to live", font_size=11.2, color=TEXT_MAIN),
            CleanText("• 1948: Designed the world's first modern randomized trial", font_size=11.2, color=STREPTOMYCIN_CYAN),
            CleanText("• 1950: Proved the link between smoking and lung cancer", font_size=11.2, color=ERROR_CRIMSON),
            CleanText("• 1965: Formulated the 9 canonical criteria of causation", font_size=11.2, color=VIOLET_CAUSAL),
            CleanText("• 1991: Passed away at 93, outliving his prognosis by 74 years", font_size=11.2, color=CLINICAL_EMERALD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.20)
        left_lines.move_to([-3.2, 0.45, 0])

        left_footer_bg = RoundedRectangle(
            corner_radius=0.08, width=5.4, height=0.85,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=AMBER_GOLD, stroke_width=1
        ).move_to([-3.2, -1.40, 0])
        left_footer_txt = CleanText(
            '"The young pilot who was not expected to see 1917\nlived to see his statistical principles govern world medicine."',
            font_size=10.5, color=WARM_PARCHMENT
        ).move_to(left_footer_bg.get_center())

        left_group = VGroup(card_left_bg, card_left_title, left_lines, left_footer_bg, left_footer_txt)

        # 4. Right Card: The Global Living Legacy (x = +3.2, y = 0.25)
        card_right_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=CLINICAL_EMERALD, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([3.2, 0.25, 0])

        card_right_title = CleanText("THE LIVING LEGACY", font_size=15, color=CLINICAL_EMERALD)
        card_right_title.move_to([3.2, 1.95, 0])

        right_lines = VGroup(
            CleanText("1. Every drug approved by FDA, EMA, or MHRA requires an RCT", font_size=10.5, color=TEXT_MAIN),
            CleanText("2. Billions of patients treated with verified therapeutics", font_size=10.5, color=TEXT_MAIN),
            CleanText("3. Eradication of superstitious medical practices", font_size=10.5, color=AMBER_GOLD),
            CleanText("4. Millions of lives saved by anti-smoking public policy", font_size=10.5, color=CLINICAL_EMERALD),
            CleanText("5. Causal inference remains the bedrock of science and AI", font_size=10.5, color=STREPTOMYCIN_CYAN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        right_lines.move_to([3.2, 0.45, 0])

        right_footer_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.95,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=CLINICAL_EMERALD, stroke_width=1
        ).move_to([3.2, -1.40, 0])
        right_footer_txt = CleanText(
            "EVIDENCE OVER OPINION:\nAustin Bradford Hill gave medicine the rigor to\ndistinguish genuine healing from coincidence.",
            font_size=9.5, color=CLINICAL_EMERALD
        ).move_to(right_footer_bg.get_center())

        right_group = VGroup(card_right_bg, card_right_title, right_lines, right_footer_bg, right_footer_txt)

        # Animation Timeline (Total: 14.91s)
        self.play(FadeIn(left_group, shift=RIGHT * 0.2), run_time=1.5)
        self.wait(1.5)

        self.play(FadeIn(right_group, shift=LEFT * 0.2), run_time=1.5)
        self.wait(2.0)

        # Bottom summary callout
        bottom_bar = RoundedRectangle(
            corner_radius=0.08, width=11.6, height=0.55,
            fill_color="#0b1329", fill_opacity=0.95,
            stroke_color=CLINICAL_EMERALD, stroke_width=1.5
        ).move_to([0, -2.4, 0])
        bottom_txt = CleanText(
            "“And the coughing is stopping, the envelopes torn — mathematics has healed the world.”",
            font_size=12, color=CLINICAL_EMERALD
        ).move_to(bottom_bar.get_center())

        self.play(FadeIn(bottom_bar), FadeIn(bottom_txt), run_time=1.2)
        # Timing calculation:
        # 1.0 + 1.5 + 1.5 + 1.5 + 2.0 + 1.2 = 8.70s.
        # 14.91 - 8.70 = 6.21s.
        self.wait(6.21)
