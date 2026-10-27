"""Scene 04: Building Berkeley from Nothing (Verse 2).
Exact Duration: 19.00s.
1938 crossing the Atlantic, building UC Berkeley Statistics from an empty basement,
answering Fisher's bitterness with mentorship, tea, and mathematical community.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene04Verse2(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=BERKELEY_BLUE)
        self.add(card)

        header = create_header("BUILDING BERKELEY FROM NOTHING", "University of California, Berkeley · 1938", color=BERKELEY_BLUE)
        badge = create_badge("VERSE 2", color=BERKELEY_BLUE)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Left Visual: Network Tree of Berkeley Statistical Laboratory
        center_node = Dot(point=LEFT*3.5 + UP*0.2, radius=0.15, color=AMBER_GOLD)
        center_label = Text("Jerzy Neyman (1938)", font=FONT_BODY, font_size=12, weight=BOLD, color=AMBER_GOLD).next_to(center_node, UP, buff=0.15)

        # Student / Faculty Nodes
        n1 = Dot(point=LEFT*5.0 + DOWN*1.5, radius=0.10, color=NEYMAN_BLUE)
        lbl1 = Text("Erich Lehmann", font=FONT_BODY, font_size=11, color=TEXT_MAIN).next_to(n1, DOWN, buff=0.1)
        l1 = Line(center_node.get_center(), n1.get_center(), color=SLATE_ACCENT, stroke_width=1.5)

        n2 = Dot(point=LEFT*3.5 + DOWN*1.8, radius=0.10, color=SUCCESS_GREEN)
        lbl2 = Text("David Blackwell", font=FONT_BODY, font_size=11, color=TEXT_MAIN).next_to(n2, DOWN, buff=0.1)
        l2 = Line(center_node.get_center(), n2.get_center(), color=SLATE_ACCENT, stroke_width=1.5)

        n3 = Dot(point=LEFT*2.0 + DOWN*1.5, radius=0.10, color=WARSAW_SEPIA)
        lbl3 = Text("Elizabeth Scott", font=FONT_BODY, font_size=11, color=TEXT_MAIN).next_to(n3, DOWN, buff=0.1)
        l3 = Line(center_node.get_center(), n3.get_center(), color=SLATE_ACCENT, stroke_width=1.5)

        tree_group = VGroup(center_node, center_label, l1, l2, l3, n1, lbl1, n2, lbl2, n3, lbl3)

        # Right Milestones
        m1 = VGroup(
            Dot(color=BERKELEY_BLUE, radius=0.08),
            Text("1938: Arrival in California", font=FONT_BODY, font_size=15, weight=BOLD, color=TEXT_MAIN),
            Text("Found only an empty basement with dust upon the chalkboards", font=FONT_BODY, font_size=13, color=TEXT_MUTED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        m1[1:].next_to(m1[0], RIGHT, buff=0.18)

        m2 = VGroup(
            Dot(color=AMBER_GOLD, radius=0.08),
            Text("1955: A Global Center of Statistics", font=FONT_BODY, font_size=15, weight=BOLD, color=TEXT_MAIN),
            Text("Turned personal exile into the world's finest research powerhouse", font=FONT_BODY, font_size=13, color=TEXT_MUTED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        m2[1:].next_to(m2[0], RIGHT, buff=0.18)

        m3 = VGroup(
            Dot(color=SUCCESS_GREEN, radius=0.08),
            Text("The Philosophy of Mentorship", font=FONT_BODY, font_size=15, weight=BOLD, color=TEXT_MAIN),
            Text('"I never answered hate with hate; I poured the tea and smiled."', font=FONT_BODY, font_size=13, color=WARSAW_SEPIA, slant=ITALIC)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        m3[1:].next_to(m3[0], RIGHT, buff=0.18)

        milestones = VGroup(m1, m2, m3).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT*2.8 + DOWN*0.3)

        # Animation locked to 19.00s
        # 0 - 5.5s: Mentorship Tree emerges
        self.play(Create(tree_group), run_time=4.0)

        # 5.5 - 9.5s: Milestones
        self.play(FadeIn(milestones, shift=UP*0.2), run_time=4.0)

        # 9.5 - 13.0s: Highlight Philosophy Quote
        self.play(Indicate(m3, color=AMBER_GOLD, scale_factor=1.05), run_time=3.5)

        # 13.0 - 19.00s: Hold
        self.wait(6.00)  # Total = 1.5 + 4.0 + 4.0 + 3.5 + 6.00 = 19.00s
