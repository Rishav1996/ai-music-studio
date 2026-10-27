"""Scene 01: Intro — Dublin 1899 & The Six Grains
Duration: 15.07 seconds (00:00.00 -> 00:15.07)
"""

from manim import *
import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from theme import *

class Scene01Intro(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # Background Subtle Vignette / Ambient Card
        bg_card = create_glass_card(width=13, height=7.2, fill_opacity=0.4)
        self.add(bg_card)

        # Ambient Rain Particles
        np.random.seed(42)
        raindrops = VGroup(*[
            Line(
                start=[np.random.uniform(-6.5, 6.5), np.random.uniform(2.5, 3.8), 0],
                end=[np.random.uniform(-6.5, 6.5) - 0.15, np.random.uniform(2.5, 3.8) - 0.4, 0],
                color=TEXT_MUTED,
                stroke_width=1.2,
                stroke_opacity=np.random.uniform(0.15, 0.45)
            )
            for _ in range(45)
        ])

        # Header
        header = create_header("The Brewery Theorem", "Dublin, 1899 · St. James's Gate Brewery")

        # 1. Opening Rain Atmosphere (0.00s -> 3.04s = 3.04s)
        self.play(
            FadeIn(raindrops, lag_ratio=0.05),
            FadeIn(header),
            run_time=2.0
        )
        self.wait(1.04)

        # 2. "A wooden desk, a batch of barley. Six small grains upon the tray." (3.04s -> 10.52s = 7.48s)
        tray = RoundedRectangle(
            corner_radius=0.25,
            width=5.6,
            height=3.2,
            fill_color=STOUT_DARK,
            fill_opacity=0.85,
            stroke_color=AMBER_GOLD,
            stroke_width=2.0
        ).shift(LEFT * 3.2 + DOWN * 0.5)

        tray_label = Text("Sample Tray (n = 6)", font=FONT_BODY, font_size=18, color=AMBER_GOLD).next_to(tray, UP, buff=0.2)

        # Six Golden Barley Grains centered in tray
        t_c = tray.get_center()
        grain_offsets = [
            [-1.3, 0.4, 0], [0.0, 0.6, 0], [1.3, 0.3, 0],
            [-1.1, -0.5, 0], [0.1, -0.4, 0], [1.2, -0.6, 0]
        ]
        grain_coords = [t_c + np.array(off) for off in grain_offsets]
        grains = VGroup(*[
            Dot(point=coord, radius=0.18, color=BARLEY_GOLD)
            for coord in grain_coords
        ])

        # Glow rings around grains
        grain_glows = VGroup(*[
            Circle(radius=0.28, color=AMBER_GOLD, stroke_width=1.5, stroke_opacity=0.6).move_to(coord)
            for coord in grain_coords
        ])

        grain_count_text = MathTex(r"n = 6 \text{ grains}", font_size=26, color=TEXT_MAIN).next_to(tray, DOWN, buff=0.2)

        self.play(
            Create(tray),
            Write(tray_label),
            run_time=1.8
        )
        self.play(
            LaggedStart(*[FadeIn(g, scale=1.5) for g in grains], lag_ratio=0.15),
            LaggedStart(*[Create(gw) for gw in grain_glows], lag_ratio=0.15),
            Write(grain_count_text),
            run_time=3.2
        )
        self.wait(2.48)

        # 3. "The textbook rules demanded hundreds in a row — so I built a better way." (10.52s -> 15.07s = 4.55s)
        contrast_box = RoundedRectangle(
            corner_radius=0.2,
            width=5.6,
            height=3.2,
            fill_color=BG_CARD,
            fill_opacity=0.9,
            stroke_color=FISHER_RED,
            stroke_width=1.8
        ).shift(RIGHT * 3.2 + DOWN * 0.5)

        rule_title = Text("Classic Z-Theory Demands", font=FONT_TITLE, font_size=18, color=FISHER_RED).next_to(contrast_box, UP, buff=0.2)
        large_n_req = MathTex(r"N \ge 100 \text{ (Large Crowd)}", font_size=24, color=FISHER_RED).move_to(contrast_box.get_center() + UP * 0.5)
        cross_out = Line(start=large_n_req.get_left() + LEFT*0.15, end=large_n_req.get_right() + RIGHT*0.15, color=FISHER_RED, stroke_width=3)
        
        better_way_text = Text("“I built a better way”", font=FONT_BODY, font_size=20, weight=BOLD, color=SUCCESS_GREEN).move_to(contrast_box.get_center() + DOWN * 0.5)

        self.play(
            Create(contrast_box),
            Write(rule_title),
            Write(large_n_req),
            run_time=1.8
        )
        self.play(
            Create(cross_out),
            FadeIn(better_way_text, scale=1.2),
            Flash(better_way_text, color=SUCCESS_GREEN, line_length=0.2),
            run_time=1.8
        )
        self.wait(0.95)
