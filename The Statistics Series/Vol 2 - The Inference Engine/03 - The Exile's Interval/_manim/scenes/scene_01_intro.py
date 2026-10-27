"""Scene 01: The Exile's Journey (Intro).
Exact Duration: 25.40s.
Bendery to Warsaw, London 1934, escaping revolution and war, answering Fisher's dogma with a net.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene01Intro(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # Background container
        card = create_glass_card(width=13, height=7.2, stroke_color=AMBER_GOLD)
        self.add(card)

        # Header
        header = create_header("THE EXILE'S JOURNEY", "Bendery · Warsaw · London · 1934", color=AMBER_GOLD)
        badge = create_badge("PROLOGUE", color=AMBER_GOLD)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Left Visual: The Unobservable Parameter and The Net
        space_box = RoundedRectangle(corner_radius=0.15, width=5.5, height=4.6, fill_color="#070a12", fill_opacity=0.9, stroke_color=SLATE_ACCENT, stroke_width=1.5).move_to(LEFT*3.2 + DOWN*0.3)
        space_label = Text("UNOBSERVABLE PARAMETER SPACE", font=FONT_BODY, font_size=12, weight=BOLD, color=TEXT_MUTED).next_to(space_box, UP, buff=0.15)
        
        # True parameter theta
        theta_dot = Dot(point=space_box.get_center() + UP*0.3, radius=0.12, color=AMBER_GOLD)
        theta_label = MathTex(r"\theta \text{ (True Unknown State)}", font_size=18, color=AMBER_GOLD).next_to(theta_dot, UP, buff=0.2)
        
        # The Net / Confidence interval bracket
        interval_bracket = BraceBetweenPoints(
            space_box.get_center() + LEFT*1.8 + DOWN*0.6,
            space_box.get_center() + RIGHT*1.8 + DOWN*0.6,
            color=NEYMAN_BLUE
        )
        interval_line = Line(
            space_box.get_center() + LEFT*1.8 + DOWN*0.2,
            space_box.get_center() + RIGHT*1.8 + DOWN*0.2,
            color=NEYMAN_BLUE, stroke_width=3.5
        )
        interval_cap_l = Line(space_box.get_center() + LEFT*1.8 + DOWN*0.4, space_box.get_center() + LEFT*1.8 + DOWN*0.0, color=NEYMAN_BLUE, stroke_width=3.5)
        interval_cap_r = Line(space_box.get_center() + RIGHT*1.8 + DOWN*0.4, space_box.get_center() + RIGHT*1.8 + DOWN*0.0, color=NEYMAN_BLUE, stroke_width=3.5)
        net_label = Text("The Interval: [ L(X), U(X) ]", font=FONT_BODY, font_size=14, color=NEYMAN_BLUE).next_to(interval_line, DOWN, buff=0.3)

        left_group = VGroup(space_box, space_label, theta_dot, theta_label)

        # Right Milestones: Journey & Philosophy
        m1 = VGroup(
            Dot(color=WARSAW_SEPIA, radius=0.08),
            Text("1894–1934: From Bendery to Warsaw", font=FONT_BODY, font_size=15, weight=BOLD, color=TEXT_MAIN),
            Text("Carried notebooks through Russian revolution, hunger & war", font=FONT_BODY, font_size=13, color=TEXT_MUTED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        m1[1:].next_to(m1[0], RIGHT, buff=0.18)

        m2 = VGroup(
            Dot(color=REJECT_RED, radius=0.08),
            Text("1934: Arrival in London & Fisher's Hostility", font=FONT_BODY, font_size=15, weight=BOLD, color=TEXT_MAIN),
            Text("Fisher attacked his proofs as a foreign mathematical trick", font=FONT_BODY, font_size=13, color=TEXT_MUTED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        m2[1:].next_to(m2[0], RIGHT, buff=0.18)

        m3 = VGroup(
            Dot(color=SUCCESS_GREEN, radius=0.08),
            Text("The Resolution: Action Over Dogma", font=FONT_BODY, font_size=15, weight=BOLD, color=TEXT_MAIN),
            Text('"I didn\'t answer him with shouts. I answered him with a net."', font=FONT_BODY, font_size=13, color=AMBER_GOLD, slant=ITALIC)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        m3[1:].next_to(m3[0], RIGHT, buff=0.18)

        milestones = VGroup(m1, m2, m3).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT*3.1 + DOWN*0.3)

        # Animation locked to 25.40s
        # 0s - 7s: Parameter space & journey
        self.play(FadeIn(left_group), FadeIn(m1), run_time=3.5)
        self.play(Indicate(theta_dot, color=AMBER_GOLD, scale_factor=1.2), run_time=2.0)
        self.wait(1.5)

        # 7s - 15s: Fisher attack and London
        self.play(FadeIn(m2), run_time=2.5)
        self.wait(3.5)

        # 15s - 22s: The Net appears around parameter
        self.play(
            Create(interval_line), Create(interval_cap_l), Create(interval_cap_r),
            FadeIn(net_label), FadeIn(m3),
            run_time=3.5
        )
        self.play(Indicate(interval_line, color=AMBER_GOLD, scale_factor=1.1), run_time=2.0)

        # 20s - 25.40s: Hold
        self.wait(5.40)  # Total: 1.5 + 3.5 + 2.0 + 1.5 + 2.5 + 3.5 + 3.5 + 2.0 + 5.40 = 25.40s
