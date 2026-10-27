"""Scene 01: Intro (00:00.00 - 00:24.50, Duration: 24.50s)
1916: The Sanitarium Ward & The Crisis of Medical Evidence.
Austin Bradford Hill struck down by tuberculosis as a WWI Royal Flying Corps airman.
"""

from manim import *
import sys
from pathlib import Path

# Add _manim directory to sys.path
MANIM_DIR = Path(__file__).resolve().parent.parent
if str(MANIM_DIR) not in sys.path:
    sys.path.insert(0, str(MANIM_DIR))

from theme import (
    BG_DARK, BG_CARD, TEXT_MAIN, TEXT_MUTED, AMBER_GOLD,
    STREPTOMYCIN_CYAN, CLINICAL_EMERALD, ERROR_CRIMSON, VIOLET_CAUSAL,
    SLATE_BORDER, WARM_PARCHMENT, CleanText, create_header, create_badge,
    create_content_panel
)


class Scene01Intro(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge (UL & UR with generous margins, y >= 3.0)
        header = create_header(
            "1916: THE SANITARIUM WARD",
            "Austin Bradford Hill & The Crisis of Medical Evidence"
        )
        badge = create_badge("BIOGRAPHICAL PROLOGUE", AMBER_GOLD)

        # 2. Main Content Panel
        panel = create_content_panel(width=13.0, height=5.2)

        self.play(FadeIn(panel), FadeIn(header), FadeIn(badge), run_time=1.2)

        # 3. Left Card: The Fallen Airman (x = -3.2, y = 0.25)
        card_left_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=AMBER_GOLD, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([-3.2, 0.25, 0])

        card_left_title = CleanText("THE ROYAL FLYING CORPS (1916)", font_size=15, color=AMBER_GOLD)
        card_left_title.move_to([-3.2, 1.95, 0])

        left_lines = VGroup(
            CleanText("• Flight Lieutenant in World War I, grounded by illness", font_size=11.5, color=TEXT_MAIN),
            CleanText("• Diagnosed with severe pulmonary tuberculosis at age 19", font_size=11.5, color=TEXT_MAIN),
            CleanText("• Confined to bed rest & artificial pneumothorax therapy", font_size=11.5, color=TEXT_MAIN),
            CleanText("• Prognosis: Physicians gave him less than one year to live", font_size=11.5, color=ERROR_CRIMSON),
            CleanText("• Observed doctors guessing treatments based on prestige", font_size=11.5, color=TEXT_MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        left_lines.move_to([-3.2, 0.45, 0])

        left_quote_bg = RoundedRectangle(
            corner_radius=0.08, width=5.4, height=0.85,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=SLATE_BORDER, stroke_width=1
        ).move_to([-3.2, -1.35, 0])
        left_quote = CleanText(
            '"In 1916, medicine had opinions, prestige, and hope —\nbut almost no rigorous mathematical proof of efficacy."',
            font_size=10.5, color=WARM_PARCHMENT
        ).move_to(left_quote_bg.get_center())

        left_group = VGroup(card_left_bg, card_left_title, left_lines, left_quote_bg, left_quote)

        # 4. Right Card: The Epistemological Vacuum (x = +3.2, y = 0.25)
        card_right_bg = RoundedRectangle(
            corner_radius=0.12, width=5.8, height=4.2,
            fill_color=BG_CARD, fill_opacity=0.85,
            stroke_color=STREPTOMYCIN_CYAN, stroke_opacity=0.6, stroke_width=1.5
        ).move_to([3.2, 0.25, 0])

        card_right_title = CleanText("MEDICINE BEFORE STATISTICS", font_size=15, color=STREPTOMYCIN_CYAN)
        card_right_title.move_to([3.2, 1.95, 0])

        right_lines = VGroup(
            CleanText("1. Anecdotal Authority: Cures claimed by clinical eminence", font_size=11.2, color=TEXT_MAIN),
            CleanText("2. Post Hoc Fallacy: Assuming recovery was caused by treatment", font_size=11.2, color=TEXT_MAIN),
            CleanText("3. No Control Groups: Untreated patients never measured", font_size=11.2, color=ERROR_CRIMSON),
            CleanText("4. Confounding by Indication: Sicker patients get drugs", font_size=11.2, color=ERROR_CRIMSON),
            CleanText("5. Natural Remission: Mild cases recover spontaneously", font_size=11.2, color=TEXT_MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        right_lines.move_to([3.2, 0.45, 0])

        right_metric_bg = RoundedRectangle(
            corner_radius=0.08, width=5.5, height=0.85,
            fill_color="#1e293b", fill_opacity=0.6,
            stroke_color=STREPTOMYCIN_CYAN, stroke_width=1
        ).move_to([3.2, -1.35, 0])
        right_metric = CleanText(
            "THE CORE QUESTION: How do we isolate the true drug effect\nfrom patient selection, doctor bias, and natural healing?",
            font_size=10.0, color=STREPTOMYCIN_CYAN
        ).move_to(right_metric_bg.get_center())

        right_group = VGroup(card_right_bg, card_right_title, right_lines, right_metric_bg, right_metric)

        # Animation Timeline (Total: 24.50s)
        self.play(FadeIn(left_group, shift=RIGHT * 0.3), run_time=2.0)
        self.wait(2.5)

        self.play(FadeIn(right_group, shift=LEFT * 0.3), run_time=2.0)
        self.wait(3.0)

        # Highlight pulse on core question
        self.play(
            right_metric_bg.animate.set_stroke(AMBER_GOLD, width=2.0),
            right_metric.animate.set_color(AMBER_GOLD),
            run_time=1.5
        )
        self.wait(3.5)

        # Lower transitional thesis banner
        thesis_bar = RoundedRectangle(
            corner_radius=0.08, width=11.6, height=0.6,
            fill_color="#0b1329", fill_opacity=0.95,
            stroke_color=CLINICAL_EMERALD, stroke_width=1.5
        ).move_to([0, -2.4, 0])
        thesis_txt = CleanText(
            "Surviving through self-study, Austin Bradford Hill mastered Pearson's mathematics to transform human medicine.",
            font_size=12, color=CLINICAL_EMERALD
        ).move_to(thesis_bar.get_center())

        self.play(FadeIn(thesis_bar), FadeIn(thesis_txt), run_time=1.5)
        self.wait(7.3)
