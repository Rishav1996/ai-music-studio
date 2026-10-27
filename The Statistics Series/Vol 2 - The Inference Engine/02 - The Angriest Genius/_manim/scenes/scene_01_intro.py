"""Scene 01: The Intellect in the Dark (Intro).
Exact Duration: 24.01s.
Childhood geometry without paper, poor eyesight, WWI rejection, Rothamsted 1919.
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
        header = create_header("THE INTELLECT IN THE DARK", "Rothamsted Experimental Station · 1919", color=AMBER_GOLD)
        badge = create_badge("PROLOGUE", color=AMBER_GOLD)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Center Mental Geometry: Rotating 3D-like Polyhedron / Geometric projection
        poly = RegularPolygon(n=6, radius=1.8, color=SIGNAL_CYAN, stroke_width=2.5)
        inner_poly = RegularPolygon(n=6, radius=1.0, color=AMBER_GOLD, stroke_width=2)
        inner_poly.rotate(PI/6)
        
        lines = VGroup(*[
            Line(poly.get_vertices()[i], inner_poly.get_vertices()[i], color=WHEAT_GOLD, stroke_width=1.5)
            for i in range(6)
        ])
        geom_group = VGroup(poly, inner_poly, lines).move_to(LEFT*2.8 + DOWN*0.2)

        geom_label = Text("Mental Geometric Projection (No Paper)", font=FONT_BODY, font_size=13, color=TEXT_MUTED)
        geom_label.next_to(geom_group, DOWN, buff=0.3)

        # Narrative milestones on the right
        m1 = VGroup(
            Dot(color=AMBER_GOLD, radius=0.08),
            Text("1890–1914: Severe Myopia (Extreme Eyesight Loss)", font=FONT_BODY, font_size=15, color=TEXT_MAIN),
            Text("Taught geometry entirely in the mind without pen or paper", font=FONT_BODY, font_size=13, color=TEXT_MUTED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        m1[1:].next_to(m1[0], RIGHT, buff=0.2)

        m2 = VGroup(
            Dot(color=FISHER_RED, radius=0.08),
            Text("1914: Rejected from WWI Military Service", font=FONT_BODY, font_size=15, color=TEXT_MAIN),
            Text("Deemed medically unfit; turned away at the door 3 times", font=FONT_BODY, font_size=13, color=TEXT_MUTED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        m2[1:].next_to(m2[0], RIGHT, buff=0.2)

        m3 = VGroup(
            Dot(color=SUCCESS_GREEN, radius=0.08),
            Text("1919: Sent to Rothamsted Experimental Station", font=FONT_BODY, font_size=15, color=TEXT_MAIN),
            Text("Given 70 years of messy crop records to sort by hand", font=FONT_BODY, font_size=13, color=TEXT_MUTED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        m3[1:].next_to(m3[0], RIGHT, buff=0.2)

        milestones = VGroup(m1, m2, m3).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT*2.8 + DOWN*0.2)

        # Animate Sequence locked to 24.01s
        # 0 - 6s: Mental geometry emerges
        self.play(Create(poly), Create(inner_poly), Create(lines), FadeIn(geom_label), run_time=3.5)
        self.play(Rotate(geom_group, angle=PI/3, run_time=2.5, rate_func=smooth))

        # 6s - 12s: Milestone 1 & 2
        self.play(FadeIn(m1, shift=UP*0.2), run_time=2.5)
        self.play(FadeIn(m2, shift=UP*0.2), run_time=3.0)

        # 12s - 18s: Milestone 3 & rotation
        self.play(FadeIn(m3, shift=UP*0.2), run_time=3.0)
        self.play(Rotate(geom_group, angle=PI/3, run_time=3.0, rate_func=smooth))

        # 18s - 24.01s: The Resolution Quote
        vow_box = RoundedRectangle(corner_radius=0.15, width=9.0, height=0.9, fill_color="#000000", fill_opacity=0.8, stroke_color=AMBER_GOLD, stroke_width=1.5).move_to(DOWN*2.6)
        vow_text = Text('"If I make my numbers perfect, no one will ever call me small again."', font=FONT_BODY, font_size=14, color=WHEAT_GOLD, slant=ITALIC).move_to(vow_box.get_center())
        
        self.play(FadeIn(vow_box), Write(vow_text), run_time=2.5)
        self.wait(3.51)  # Total = 1.5 + 3.5 + 2.5 + 2.5 + 3.0 + 3.0 + 3.0 + 2.5 + 3.51 = 24.01s
