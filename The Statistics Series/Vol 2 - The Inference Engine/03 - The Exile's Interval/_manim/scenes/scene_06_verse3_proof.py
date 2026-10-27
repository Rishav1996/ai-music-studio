"""Scene 06: Formula-to-Flow Proof (Verse 3).
Exact Duration: 18.00s.
Rapid step-by-step mathematical derivation of the Confidence Interval:
Sample mean x-bar, Margin of Error z* * (sigma / sqrt(n)), and Student's t fallback.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene06Verse3Proof(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=AMBER_GOLD)
        self.add(card)

        header = create_header("THE ANATOMY OF THE INTERVAL", "Formula-to-Flow Proof · Statistical Derivation", color=AMBER_GOLD)
        badge = create_badge("VERSE 3 (PROOF)", color=AMBER_GOLD)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Step 1: Center
        step1_box = RoundedRectangle(corner_radius=0.1, width=10.5, height=1.0, fill_color="#070a12", fill_opacity=0.85, stroke_color=SLATE_ACCENT, stroke_width=1.2).move_to(UP*1.6)
        step1_math = MathTex(
            r"\text{1. Center Ground: } \quad \bar{x} = \frac{1}{n}\sum_{i=1}^n x_i \quad \text{(Point Estimate of Unknown } \mu\text{)}",
            font_size=17, color=AMBER_GOLD
        ).move_to(step1_box.get_center())

        # Step 2: Margin of Error
        step2_box = RoundedRectangle(corner_radius=0.1, width=10.5, height=1.0, fill_color="#070a12", fill_opacity=0.85, stroke_color=SLATE_ACCENT, stroke_width=1.2).move_to(UP*0.4)
        step2_math = MathTex(
            r"\text{2. Margin of Error: } \quad E = z^* \cdot \text{SE}(\bar{x}) = z^* \cdot \frac{\sigma}{\sqrt{n}} \quad \left(z^* = 1.96 \text{ for } 95\%\right)",
            font_size=17, color=NEYMAN_BLUE
        ).move_to(step2_box.get_center())

        # Step 3: Student's t Fallback
        step3_box = RoundedRectangle(corner_radius=0.1, width=10.5, height=1.0, fill_color="#070a12", fill_opacity=0.85, stroke_color=SLATE_ACCENT, stroke_width=1.2).move_to(DOWN*0.8)
        step3_math = MathTex(
            r"\text{3. Unknown } \sigma \text{ Fallback: } \quad E = t^*_{\nu} \cdot \frac{s}{\sqrt{n}} \quad \left(\text{Degrees of Freedom } \nu = n - 1\right)",
            font_size=17, color=WARSAW_SEPIA
        ).move_to(step3_box.get_center())

        # Final Master Formula
        final_box = RoundedRectangle(corner_radius=0.15, width=9.5, height=1.1, fill_color="#000000", fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=2).move_to(DOWN*2.1)
        final_math = MathTex(
            r"\mathbf{CI_{0.95} = \left[ \, \bar{x} - z^* \frac{\sigma}{\sqrt{n}}, \quad \bar{x} + z^* \frac{\sigma}{\sqrt{n}} \, \right]}",
            font_size=20, color=AMBER_GOLD
        ).move_to(final_box.get_center())

        # Animation locked to 18.00s
        # 0 - 5.0s: Step 1 (Center) & Step 2 (Margin of Error)
        self.play(FadeIn(step1_box), Write(step1_math), FadeIn(step2_box), Write(step2_math), run_time=3.5)

        # 5.0 - 8.0s: Step 3 (Student's t Fallback)
        self.play(FadeIn(step3_box), Write(step3_math), run_time=3.0)

        # 8.0 - 11.5s: Final Master Formula Climax
        self.play(FadeIn(final_box), Write(final_math), run_time=3.5)

        # 11.5 - 18.00s: Hold
        self.wait(6.50)  # Total = 1.5 + 3.5 + 3.0 + 3.5 + 6.50 = 18.00s
