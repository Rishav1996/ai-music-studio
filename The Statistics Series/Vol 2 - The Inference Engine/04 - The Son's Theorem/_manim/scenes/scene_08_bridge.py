"""Scene 08: Philosophy of Inductive Behavior.
Bridge: Three visions of statistics and accepting human fallibility.
Duration: 12.24s.
"""

from manim import *
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from theme import *
from audio_sync import audio_sync


class Scene08Bridge(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header and Background Panel
        panel = create_content_panel()
        header = create_header("Three Visions of Truth", "The Philosophical Culmination of 20th Century Statistics", color=AMBER_GOLD)
        badge = create_badge("INDUCTIVE BEHAVIOR", color=AMBER_GOLD)

        self.play(FadeIn(panel, run_time=0.5), FadeIn(header, run_time=0.5), FadeIn(badge, run_time=0.5))

        # 2. Three Pillars of Philosophy
        box_w, box_h = 3.5, 2.7

        # Karl Pearson (Pillar 1)
        p1 = RoundedRectangle(corner_radius=0.12, width=box_w, height=box_h, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=PURPLE_TITAN, stroke_width=1.5).shift(LEFT * 3.7 + DOWN * 0.1)
        t1 = Text("Karl Pearson", font=FONT_TITLE, font_size=13, color=PURPLE_TITAN)
        s1 = Text('"Absolute Proof"\n\nScience must describe\nthe universe completely\nthrough correlation.', font=FONT_BODY, font_size=11, color=TEXT_MUTED, line_spacing=0.85)
        group1 = VGroup(p1, VGroup(t1, s1).arrange(DOWN, buff=0.15).move_to(p1))

        # R. A. Fisher (Pillar 2)
        p2 = RoundedRectangle(corner_radius=0.12, width=box_w, height=box_h, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=ALPHA_RED, stroke_width=1.5).shift(DOWN * 0.1)
        t2 = Text("R. A. Fisher", font=FONT_TITLE, font_size=13, color=ALPHA_RED)
        s2 = Text('"Personal Truth"\n\nInductive inference\nis solitary and absolute\nin each distinct test.', font=FONT_BODY, font_size=11, color=TEXT_MUTED, line_spacing=0.85)
        group2 = VGroup(p2, VGroup(t2, s2).arrange(DOWN, buff=0.15).move_to(p2))

        # Egon & Jerzy (Pillar 3)
        p3 = RoundedRectangle(corner_radius=0.12, width=box_w, height=box_h, fill_color=BG_CARD, fill_opacity=0.9, stroke_color=AMBER_GOLD, stroke_width=2.0).shift(RIGHT * 3.7 + DOWN * 0.1)
        t3 = Text("Egon & Jerzy", font=FONT_TITLE, font_size=13, color=AMBER_GOLD)
        s3 = Text('"Human Decisions"\n\nWe accept humans err.\nWe design rules of action\nto guide choices and\nminimize regret.', font=FONT_BODY, font_size=11, color=TEXT_MAIN, line_spacing=0.85)
        group3 = VGroup(p3, VGroup(t3, s3).arrange(DOWN, buff=0.15).move_to(p3))

        self.play(FadeIn(group1, shift=UP * 0.2), FadeIn(group2, shift=UP * 0.2), FadeIn(group3, shift=UP * 0.2), run_time=2.2)

        # 3. Bottom Resolution Banner
        bottom_box = RoundedRectangle(corner_radius=0.1, width=11.2, height=0.8, fill_color="#0f172a", fill_opacity=0.95, stroke_color=CYAN_RATIO, stroke_width=1.5).shift(DOWN * 2.1)
        bottom_txt = Text('"A quiet truth is enough to keep a cold world warm."', font=FONT_TITLE, font_size=13, slant=ITALIC, color=AMBER_GOLD).move_to(bottom_box)
        bottom_group = VGroup(bottom_box, bottom_txt)

        self.play(FadeIn(bottom_group, shift=UP * 0.15), run_time=1.5)
        self.wait(4.5)

        # Fade out
        self.play(FadeOut(group1), FadeOut(group2), FadeOut(group3), FadeOut(bottom_group), run_time=1.2)
        self.wait(0.24)
