"""Scene 07: The Climax of Inference (Chorus 3).
Exact Duration: 22.00s.
Multi-tiered confidence intervals (90%, 95%, 99%):
Visualizing the fundamental trade-off between precision (width) and confidence (coverage).
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene07Chorus3(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=NEYMAN_BLUE)
        self.add(card)

        header = create_header("THE CLIMAX OF INFERENCE", "Precision vs. Confidence · Nested Interval Tiers", color=NEYMAN_BLUE)
        badge = create_badge("CHORUS 3", color=NEYMAN_BLUE)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Center Parameter Line
        axes = Axes(
            x_range=[-4.0, 4.0, 1.0],
            y_range=[0, 4, 1],
            x_length=9.0,
            y_length=3.5,
            axis_config={"color": TEXT_MUTED, "stroke_width": 1.2},
            tips=False
        ).move_to(DOWN*0.6)

        mu_line = DashedLine(axes.c2p(0, 0), axes.c2p(0, 4), color=AMBER_GOLD, stroke_width=3)
        mu_lbl = MathTex(r"\text{True Parameter } \mu", font_size=16, color=AMBER_GOLD).next_to(mu_line, UP, buff=0.15)

        # 3 Nested Intervals:
        # 1. 90% CI (width = 2 * 1.645 = 3.29)
        int_90 = Line(axes.c2p(-1.645, 1), axes.c2p(1.645, 1), color=AMBER_GOLD, stroke_width=4)
        lbl_90 = Text("90% CI (z* = 1.645) · Narrowest Width", font=FONT_BODY, font_size=12, color=AMBER_GOLD).next_to(int_90, UP, buff=0.1)

        # 2. 95% CI (width = 2 * 1.96 = 3.92)
        int_95 = Line(axes.c2p(-1.96, 2), axes.c2p(1.96, 2), color=NEYMAN_BLUE, stroke_width=4)
        lbl_95 = Text("95% CI (z* = 1.960) · The Scientific Standard", font=FONT_BODY, font_size=12, weight=BOLD, color=NEYMAN_BLUE).next_to(int_95, UP, buff=0.1)

        # 3. 99% CI (width = 2 * 2.576 = 5.15)
        int_99 = Line(axes.c2p(-2.576, 3), axes.c2p(2.576, 3), color=SUCCESS_GREEN, stroke_width=4)
        lbl_99 = Text("99% CI (z* = 2.576) · Widest & Most Conservative", font=FONT_BODY, font_size=12, color=SUCCESS_GREEN).next_to(int_99, UP, buff=0.1)

        # Banner at Top
        banner_card = RoundedRectangle(corner_radius=0.12, width=9.0, height=0.8, fill_color="#070a12", fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=1.5).move_to(UP*2.0)
        banner_text = Text('"To gain higher certainty, we must widen our net across the unknown."', font=FONT_BODY, font_size=13, color=WARSAW_SEPIA, slant=ITALIC).move_to(banner_card.get_center())

        # Animation locked to 22.00s
        # 0 - 6.0s: Setup Axes & 3 Expanding Interval Levels
        self.play(Create(axes), Create(mu_line), FadeIn(mu_lbl), run_time=2.0)
        self.play(Create(int_90), FadeIn(lbl_90), run_time=1.0)
        self.play(Create(int_95), FadeIn(lbl_95), run_time=1.5)
        self.play(Create(int_99), FadeIn(lbl_99), run_time=1.5)

        # 6.0 - 9.5s: Display Trade-off Banner
        self.play(FadeIn(banner_card), Write(banner_text), run_time=3.5)

        # 9.5 - 13.0s: Highlight 95% Standard Line
        self.play(Indicate(int_95, color=AMBER_GOLD, scale_factor=1.15), run_time=3.5)

        # 13.0 - 22.00s: Hold
        self.wait(9.00)  # Total = 1.5 + 2.0 + 1.0 + 1.5 + 1.5 + 3.5 + 3.5 + 9.00 = 22.00s
