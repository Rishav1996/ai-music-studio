"""Scene 02: The Latin Square & The Mud (Verse 1).
Exact Duration: 24.19s.
Messy Hertfordshire crop fields, Pearson's dismissal, 4x4 Latin Square experimental design.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *


class Scene02Verse1(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        card = create_glass_card(width=13, height=7.2, stroke_color=AMBER_GOLD)
        self.add(card)

        header = create_header("THE LATIN SQUARE & THE MUD", "Experimental Design & Randomization · Rothamsted", color=AMBER_GOLD)
        badge = create_badge("EXPERIMENTAL DESIGN", color=AMBER_GOLD)
        self.play(FadeIn(header, shift=RIGHT*0.3), FadeIn(badge, shift=LEFT*0.3), run_time=1.5)

        # Left Panel: Latin Square 4x4 Grid
        grid_group = VGroup()
        colors = {"A": SIGNAL_CYAN, "B": WHEAT_GOLD, "C": SUCCESS_GREEN, "D": FISHER_RED}
        treatments = [
            ["A", "B", "C", "D"],
            ["B", "C", "D", "A"],
            ["C", "D", "A", "B"],
            ["D", "A", "B", "C"]
        ]
        
        cells = VGroup()
        labels = VGroup()
        for r in range(4):
            for c in range(4):
                t_label = treatments[r][c]
                sq = Square(side_length=0.9, fill_color=colors[t_label], fill_opacity=0.25, stroke_color=colors[t_label], stroke_width=1.5)
                sq.move_to(LEFT*3.2 + UP*1.35 + RIGHT*c*0.95 + DOWN*r*0.95)
                txt = Text(t_label, font=FONT_TITLE, font_size=18, weight=BOLD, color=colors[t_label]).move_to(sq.get_center())
                cells.add(sq)
                labels.add(txt)
        
        grid_title = Text("4×4 Balanced Latin Square Design", font=FONT_BODY, font_size=14, color=TEXT_MAIN).next_to(cells, UP, buff=0.25)
        grid_sub = Text("Each treatment (A, B, C, D) appears exactly once per row & column", font=FONT_BODY, font_size=12, color=TEXT_MUTED).next_to(cells, DOWN, buff=0.25)
        grid_full = VGroup(grid_title, cells, labels, grid_sub)

        # Right Panel: Why Simple Averages Fail (Soil Confounding)
        r_box = RoundedRectangle(corner_radius=0.15, width=5.8, height=4.2, fill_color=BG_CARD, fill_opacity=0.7, stroke_color=TEXT_MUTED, stroke_width=1.0).move_to(RIGHT*3.0 + DOWN*0.1)
        r_title = Text("Eliminating Soil & Weather Confounding", font=FONT_TITLE, font_size=16, weight=BOLD, color=AMBER_GOLD).next_to(r_box.get_top(), DOWN, buff=0.25)

        f1 = VGroup(
            Text("1. Soil Gradient Bias:", font=FONT_BODY, font_size=14, weight=BOLD, color=TEXT_MAIN),
            Text("Moisture & fertility vary across raw farm plots.", font=FONT_BODY, font_size=12, color=TEXT_MUTED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)

        f2 = VGroup(
            Text("2. Randomized Allocation:", font=FONT_BODY, font_size=14, weight=BOLD, color=TEXT_MAIN),
            Text("Random assignment uncouples treatment from location.", font=FONT_BODY, font_size=12, color=TEXT_MUTED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)

        f3 = VGroup(
            Text("3. Orthogonal Blocking:", font=FONT_BODY, font_size=14, weight=BOLD, color=TEXT_MAIN),
            Text("Rows block fertility; columns block drainage gradients.", font=FONT_BODY, font_size=12, color=TEXT_MUTED)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)

        facts = VGroup(f1, f2, f3).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(r_title, DOWN, buff=0.25).align_to(r_box, LEFT).shift(RIGHT*0.35)
        right_panel = VGroup(r_box, r_title, facts)

        # Animation locked to 24.19s
        # 0 - 6s: Grid appearance
        self.play(FadeIn(grid_title), Create(cells), Write(labels), run_time=3.5)
        self.play(FadeIn(grid_sub), run_time=1.5)

        # 6s - 14s: Right panel analysis
        self.play(FadeIn(right_panel), run_time=2.5)
        self.play(Indicate(f1, color=SIGNAL_CYAN), run_time=2.0)
        self.play(Indicate(f2, color=WHEAT_GOLD), run_time=2.0)

        # 14s - 20s: Row/Col highlighting
        self.play(Indicate(f3, color=SUCCESS_GREEN), run_time=2.0)
        row_highlights = VGroup(*[cells[i] for i in range(4)])
        self.play(row_highlights.animate.set_fill(opacity=0.6), run_time=1.5)
        self.play(row_highlights.animate.set_fill(opacity=0.25), run_time=1.5)

        # 20s - 24.19s: Resolve
        self.wait(6.19)  # Total = 1.5 + 3.5 + 1.5 + 2.5 + 2.0 + 2.0 + 2.0 + 1.5 + 1.5 + 6.19 = 24.19s
