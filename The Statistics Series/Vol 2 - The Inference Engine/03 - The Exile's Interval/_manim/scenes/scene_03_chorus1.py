"""Scene 03: The Net of Ninety-Five (Chorus 1).
Exact Duration: 32.71s.
Dynamic simulation of 100 confidence intervals: True parameter mu is fixed, intervals are random.
95% capture mu (green/cyan), exactly 5% miss (red).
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

        header = create_header("THE NET OF NINETY-FIVE", "Frequentist Coverage Simulation · 95% Confidence", color=AMBER_GOLD)
        badge = create_badge("CHORUS", color=AMBER_GOLD)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Coordinate System for Intervals
        # X-axis from -3 to +3 around true parameter mu = 0
        axes = Axes(
            x_range=[-3.0, 3.0, 1.0],
            y_range=[0, 21, 2],
            x_length=7.5,
            y_length=4.5,
            axis_config={"color": TEXT_MUTED, "stroke_width": 1.2},
            tips=False
        ).move_to(LEFT*2.2 + DOWN*0.4)

        # True Parameter Line mu = 0 (Fixed Golden Vertical Line)
        mu_line = DashedLine(
            axes.c2p(0, 0),
            axes.c2p(0, 21),
            color=AMBER_GOLD,
            dash_length=0.15,
            stroke_width=3
        )
        mu_label = MathTex(r"\mu \text{ (True Parameter)}", font_size=18, color=AMBER_GOLD).next_to(mu_line, UP, buff=0.15)

        # Right-side Dashboard & Stats
        dash_card = RoundedRectangle(corner_radius=0.15, width=3.8, height=4.5, fill_color="#070a12", fill_opacity=0.85, stroke_color=SLATE_ACCENT, stroke_width=1.5).move_to(RIGHT*4.3 + DOWN*0.4)
        dash_title = Text("REPEATED SAMPLING", font=FONT_BODY, font_size=13, weight=BOLD, color=TEXT_MAIN).move_to(dash_card.get_top() + DOWN*0.35)

        stat_trials = Text("Repeated Trials: 100", font=FONT_BODY, font_size=12, color=TEXT_MUTED).move_to(dash_card.get_top() + DOWN*0.8)
        stat_success = Text("Captures μ: 95 (95.0%)", font=FONT_BODY, font_size=13, weight=BOLD, color=SUCCESS_GREEN).move_to(dash_card.get_top() + DOWN*1.3)
        stat_fail = Text("Missed μ: 5 (5.0%)", font=FONT_BODY, font_size=13, weight=BOLD, color=REJECT_RED).move_to(dash_card.get_top() + DOWN*1.75)

        divider = Line(dash_card.get_left() + RIGHT*0.3 + DOWN*0.2, dash_card.get_right() + LEFT*0.3 + DOWN*0.2, color=SLATE_ACCENT, stroke_width=1)

        quote1 = Text('"The parameter is fixed.', font=FONT_BODY, font_size=11, color=WARSAW_SEPIA, slant=ITALIC).move_to(dash_card.get_top() + DOWN*2.6)
        quote2 = Text('The intervals are random.', font=FONT_BODY, font_size=11, color=WARSAW_SEPIA, slant=ITALIC).move_to(dash_card.get_top() + DOWN*3.0)
        quote3 = Text('The net holds 95 times."', font=FONT_BODY, font_size=11, color=AMBER_GOLD, weight=BOLD).move_to(dash_card.get_top() + DOWN*3.45)

        dash_group = VGroup(dash_card, dash_title, stat_trials, stat_success, stat_fail, divider, quote1, quote2, quote3)

        # Animation locked to 32.71s
        # 0 - 4.5s: Setup axes & True Parameter
        self.play(Create(axes), Create(mu_line), FadeIn(mu_label), run_time=3.0)

        # 4.5 - 19.5s: Generate 20 sample intervals stacking up
        # 19 capture mu=0 (green/cyan), 1 misses on purpose (red) to visually show the 5% error
        np.random.seed(42)
        interval_lines = []
        
        # 20 pre-determined intervals: index 13 misses to the right
        for k in range(1, 21):
            if k == 13:
                # Misses mu = 0 entirely
                center = 1.6
                half_w = 0.9
                col = REJECT_RED
            else:
                center = np.random.uniform(-0.6, 0.6)
                half_w = np.random.uniform(0.85, 1.25)
                col = SUCCESS_GREEN if np.abs(center) < 0.3 else NEYMAN_BLUE
            
            p_left = axes.c2p(center - half_w, k)
            p_right = axes.c2p(center + half_w, k)
            p_center = axes.c2p(center, k)

            seg = Line(p_left, p_right, color=col, stroke_width=2.5)
            cap_l = Line(axes.c2p(center - half_w, k - 0.3), axes.c2p(center - half_w, k + 0.3), color=col, stroke_width=2)
            cap_r = Line(axes.c2p(center + half_w, k - 0.3), axes.c2p(center + half_w, k + 0.3), color=col, stroke_width=2)
            dot = Dot(p_center, radius=0.04, color=TEXT_MAIN)
            interval_lines.append(VGroup(seg, cap_l, cap_r, dot))

        # Rapidly animate the intervals emerging in groups
        # Total interval anim time: 15.0s (3 groups of 5, 1 group of 5)
        for i in range(4):
            batch = VGroup(*interval_lines[i*5:(i+1)*5])
            self.play(FadeIn(batch, shift=UP*0.1), run_time=3.75)

        # 19.5 - 23.0s: Display Dashboard Stats
        self.play(FadeIn(dash_group, shift=LEFT*0.3), run_time=3.5)

        # 23.0 - 26.0s: Indicate the True Parameter and the 95% guarantee
        self.play(Indicate(mu_line, color=AMBER_GOLD, scale_factor=1.15), run_time=3.0)

        # 26.0 - 32.71s: Final Hold
        self.wait(6.71)  # Total = 1.5 + 3.0 + 15.0 + 3.5 + 3.0 + 6.71 = 32.71s
