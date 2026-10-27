"""Scene 04: Verse 2 — The Quiet Head Brewer
Duration: 24.28 seconds (69.86s -> 94.14s)
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *

class Scene04Verse2(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # Card Container
        bg_card = create_glass_card(width=13, height=7.2, fill_opacity=0.35)
        self.add(bg_card)

        # Header
        header = create_header("The Quiet Head Brewer", "38 Years at St. James's Gate · Dublin & London")
        self.add(header)

        # 1. 38 Years Timeline (69.86s -> 76.48s = 6.62s)
        timeline_line = Line(start=LEFT * 4.6, end=RIGHT * 4.6, color=AMBER_GOLD, stroke_width=2.5).shift(UP * 0.2)
        t_start = Dot(point=LEFT * 4.6 + UP * 0.2, color=BARLEY_GOLD, radius=0.15)
        t_end = Dot(point=RIGHT * 4.6 + UP * 0.2, color=BARLEY_GOLD, radius=0.15)
        
        lbl_1899 = Text("1899 (Hired from Oxford)", font_size=15, color=TEXT_MAIN).next_to(t_start, DOWN, buff=0.25)
        lbl_1937 = Text("1937 (Head Brewer)", font_size=15, color=TEXT_MAIN).next_to(t_end, DOWN, buff=0.25)
        lbl_span = Text("38 Long Years Inside the Brewery", font=FONT_TITLE, font_size=20, weight=BOLD, color=BARLEY_GOLD).next_to(timeline_line, UP, buff=0.35)

        self.play(
            Create(timeline_line),
            FadeIn(t_start),
            FadeIn(t_end),
            Write(lbl_1899),
            Write(lbl_1937),
            Write(lbl_span),
            run_time=3.5
        )
        self.wait(3.12)

        # 2. Pearson - Gosset - Fisher Network (76.48s -> 82.56s = 6.08s)
        gosset_node = VGroup(
            Circle(radius=0.7, color=AMBER_GOLD, fill_color=BG_CARD, fill_opacity=0.95, stroke_width=2),
            Text("Gosset\n(Student)", font=FONT_BODY, font_size=15, color=AMBER_GOLD)
        ).move_to(DOWN * 0.2)

        pearson_node = VGroup(
            Circle(radius=0.6, color=OXFORD_BLUE, fill_color=BG_CARD, fill_opacity=0.95, stroke_width=2),
            Text("Karl\nPearson", font=FONT_BODY, font_size=13, color=OXFORD_BLUE)
        ).move_to(LEFT * 3.6 + DOWN * 0.2)

        fisher_node = VGroup(
            Circle(radius=0.6, color=FISHER_RED, fill_color=BG_CARD, fill_opacity=0.95, stroke_width=2),
            Text("Ronald\nFisher", font=FONT_BODY, font_size=13, color=FISHER_RED)
        ).move_to(RIGHT * 3.6 + DOWN * 0.2)

        edge_p_g = Line(start=pearson_node.get_right(), end=gosset_node.get_left(), color=OXFORD_BLUE, stroke_width=2)
        edge_g_f = Line(start=gosset_node.get_right(), end=fisher_node.get_left(), color=FISHER_RED, stroke_width=2)
        edge_rivalry = DashedLine(start=pearson_node.get_top(), end=fisher_node.get_top(), color=TEXT_MUTED, stroke_width=1.5)
        
        lbl_rivalry = Text("Fierce Academic Feud", font_size=13, color=TEXT_MUTED).next_to(edge_rivalry, UP, buff=0.1)
        lbl_friend = Text("“He kept a quiet friendship sitting by my side”", font=FONT_BODY, font_size=15, color=SUCCESS_GREEN).next_to(gosset_node, DOWN, buff=0.45)

        self.play(
            FadeOut(timeline_line),
            FadeOut(t_start),
            FadeOut(t_end),
            FadeOut(lbl_1899),
            FadeOut(lbl_1937),
            FadeOut(lbl_span),
            FadeIn(gosset_node, scale=1.1),
            FadeIn(pearson_node),
            FadeIn(fisher_node),
            Create(edge_p_g),
            Create(edge_g_f),
            Create(edge_rivalry),
            Write(lbl_rivalry),
            run_time=3.5
        )
        self.play(
            Write(lbl_friend),
            run_time=2.0
        )
        self.wait(0.58)

        # 3. William Gosset Real Name vs Student Curve (82.56s -> 94.14s = 11.58s)
        nameplate_box = RoundedRectangle(
            corner_radius=0.15,
            width=8.0,
            height=2.0,
            fill_color=BG_CARD,
            fill_opacity=0.98,
            stroke_color=BARLEY_GOLD,
            stroke_width=2
        ).move_to(DOWN * 0.2)

        real_name = Text("William Sealy Gosset (Private Scholar)", font=FONT_TITLE, font_size=19, color=TEXT_MAIN)
        world_sees = Text("Global Textbooks: “Student's t-Test”", font=FONT_TITLE, font_size=23, weight=BOLD, color=AMBER_GOLD)
        name_group = VGroup(real_name, world_sees).arrange(DOWN, buff=0.2).move_to(nameplate_box.get_center())

        self.play(
            FadeOut(pearson_node),
            FadeOut(fisher_node),
            FadeOut(edge_p_g),
            FadeOut(edge_g_f),
            FadeOut(edge_rivalry),
            FadeOut(lbl_rivalry),
            FadeOut(lbl_friend),
            FadeOut(gosset_node),
            Create(nameplate_box),
            Write(name_group),
            run_time=4.0
        )
        self.play(
            Circumscribe(world_sees, color=BARLEY_GOLD, buff=0.15),
            run_time=2.5
        )
        self.wait(5.08)
