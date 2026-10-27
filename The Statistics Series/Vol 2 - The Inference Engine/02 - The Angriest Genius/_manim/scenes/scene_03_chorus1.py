"""Scene 03: The Armor of Proof (Chorus 1).
Exact Duration: 26.82s.
Setting the p = 0.05 threshold line, separating signal from noise, the fortress of certainty.
"""

from manim import *
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene03Chorus1(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=AMBER_GOLD)
        self.add(card)

        header = create_header("THE ARMOR OF PROOF", "The Significance Threshold · p = 0.05", color=AMBER_GOLD)
        badge = create_badge("CHORUS", color=AMBER_GOLD)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Coordinate Axes for Normal/Null Distribution
        axes = Axes(
            x_range=[-3.5, 3.5, 1],
            y_range=[0, 0.45, 0.1],
            x_length=10.5,
            y_length=4.2,
            axis_config={"color": TEXT_MUTED, "stroke_width": 1.5},
            tips=False
        ).move_to(DOWN*0.5)

        # Standard Normal Curve
        def norm_pdf(x):
            return (1.0 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * x**2)

        curve = axes.plot(norm_pdf, color=SIGNAL_CYAN, stroke_width=3.5)

        # Critical threshold: z = 1.96 (for two-tailed p=0.05) or z=1.645 (one-tailed)
        z_crit = 1.645
        line_crit = axes.get_vertical_line(axes.c2p(z_crit, norm_pdf(z_crit)), color=FISHER_RED, stroke_width=3)
        
        # Shaded Rejection Tail (p < 0.05)
        tail_area = axes.get_area(curve, x_range=[z_crit, 3.5], color=FISHER_RED, opacity=0.45)
        null_area = axes.get_area(curve, x_range=[-3.5, z_crit], color=SIGNAL_CYAN, opacity=0.15)

        # Labels
        lbl_null = Text("CHANCE / NOISE (95% Bulk)", font=FONT_BODY, font_size=13, color=SIGNAL_CYAN).move_to(axes.c2p(-0.8, 0.15))
        lbl_tail = Text("SIGNAL / EVIDENCE (p = 0.05)", font=FONT_BODY, font_size=13, weight=BOLD, color=FISHER_RED).move_to(axes.c2p(2.4, 0.28))
        
        thresh_card = RoundedRectangle(corner_radius=0.12, width=4.2, height=0.7, fill_color="#000000", fill_opacity=0.85, stroke_color=AMBER_GOLD, stroke_width=1.5).move_to(UP*2.3 + RIGHT*2.5)
        thresh_math = MathTex(r"\alpha = 0.05 \quad \left(1 \text{ chance in } 20\right)", font_size=20, color=AMBER_GOLD).move_to(thresh_card.get_center())

        rule_text = Text('"One chance in twenty is the standard line where doubt gives way."', font=FONT_BODY, font_size=13, color=WHEAT_GOLD, slant=ITALIC).next_to(axes, DOWN, buff=0.2)

        # Animation locked to 26.82s
        # 0 - 6s: Draw axes & curve
        self.play(Create(axes), Create(curve), run_time=3.5)
        self.play(FadeIn(null_area), FadeIn(lbl_null), run_time=2.0)

        # 6s - 14s: Draw threshold & tail
        self.play(Create(line_crit), FadeIn(tail_area), run_time=2.5)
        self.play(FadeIn(thresh_card), Write(thresh_math), FadeIn(lbl_tail), run_time=3.5)
        self.play(Indicate(line_crit, color=WHEAT_GOLD, scale_factor=1.1), run_time=2.0)

        # 14s - 20s: Pulsing rejection zone
        self.play(tail_area.animate.set_fill(opacity=0.7), run_time=2.0)
        self.play(tail_area.animate.set_fill(opacity=0.45), Write(rule_text), run_time=2.5)

        # 20s - 26.82s: Resolve
        self.wait(7.32)  # Total = 1.5 + 3.5 + 2.0 + 2.5 + 3.5 + 2.0 + 2.0 + 2.5 + 7.32 = 26.82s
