"""Scene 08: Bridge (02:30.00 - 02:47.00, Duration: 17.00s)
1965: The Nine Bradford Hill Criteria of Causation.
Presidential Address to the Section of Occupational Medicine, Royal Society of Medicine.
"""

from manim import *
import sys
from pathlib import Path

MANIM_DIR = Path(__file__).resolve().parent.parent
if str(MANIM_DIR) not in sys.path:
    sys.path.insert(0, str(MANIM_DIR))

from theme import (
    BG_DARK, BG_CARD, TEXT_MAIN, TEXT_MUTED, AMBER_GOLD,
    STREPTOMYCIN_CYAN, CLINICAL_EMERALD, ERROR_CRIMSON, VIOLET_CAUSAL,
    SLATE_BORDER, WARM_PARCHMENT, CleanText, create_header, create_badge,
    create_content_panel
)


class Scene08Bridge(Scene):
    def construct(self):
        self.camera.background_color = BG_DARK

        # 1. Header & Badge
        header = create_header(
            "1965: THE NINE BRADFORD HILL CRITERIA",
            "The Environment and Disease: Association or Causation?"
        )
        badge = create_badge("CANONICAL CAUSATION", VIOLET_CAUSAL)

        # 2. Main Content Panel
        panel = create_content_panel(width=13.0, height=5.2)

        self.play(FadeIn(panel), FadeIn(header), FadeIn(badge), run_time=1.0)

        # 3. 3x3 Grid of Criteria Cards
        # Panel center is [0, -0.45, 0].
        # We can place 3 rows x 3 columns in x in [-4.0, 0, 4.0], y in [1.1, 0.05, -1.0].
        criteria = [
            ("1. STRENGTH", "Massive odds ratio (OR > 20)"),
            ("2. CONSISTENCY", "Replicated across diverse cohorts"),
            ("3. SPECIFICITY", "Particular exposure -> site"),
            ("4. TEMPORALITY", "Exposure strictly precedes onset"),
            ("5. GRADIENT", "Monotonic dose-response curve"),
            ("6. PLAUSIBILITY", "Biologically rational mechanism"),
            ("7. COHERENCE", "Aligns with laboratory pathology"),
            ("8. EXPERIMENT", "Cessation & trial interventions"),
            ("9. ANALOGY", "Parallel toxicological models"),
        ]

        card_objects = []
        xs = [-3.8, 0.0, 3.8]
        ys = [1.1, 0.1, -0.9]

        idx = 0
        for r in range(3):
            for c in range(3):
                title, desc = criteria[idx]
                box = RoundedRectangle(
                    corner_radius=0.08, width=3.6, height=0.85,
                    fill_color=BG_CARD, fill_opacity=0.9,
                    stroke_color=VIOLET_CAUSAL if idx % 2 == 0 else STREPTOMYCIN_CYAN,
                    stroke_width=1.2
                ).move_to([xs[c], ys[r], 0])

                t_name = CleanText(title, font_size=11, color=AMBER_GOLD).move_to([xs[c], ys[r] + 0.18, 0])
                t_desc = CleanText(desc, font_size=10, color=TEXT_MAIN).move_to([xs[c], ys[r] - 0.18, 0])
                card_objects.append(VGroup(box, t_name, t_desc))
                idx += 1

        grid_group = VGroup(*card_objects)

        # Bottom summary callout
        bottom_bar = RoundedRectangle(
            corner_radius=0.08, width=11.6, height=0.55,
            fill_color="#0b1329", fill_opacity=0.95,
            stroke_color=CLINICAL_EMERALD, stroke_width=1.5
        ).move_to([0, -2.4, 0])
        bottom_txt = CleanText(
            "“None of my nine viewpoints can bring indisputable evidence for causation; but each brings weight.”",
            font_size=11, color=WARM_PARCHMENT
        ).move_to(bottom_bar.get_center())

        # Animation Timeline (Total: 17.00s)
        self.play(FadeIn(grid_group, lag_ratio=0.08), run_time=2.5)
        self.wait(2.5)

        # Wave highlight across rows
        self.play(
            card_objects[0].animate.scale(1.05),
            card_objects[4].animate.scale(1.05),
            card_objects[7].animate.scale(1.05),
            run_time=1.5
        )
        self.play(
            card_objects[0].animate.scale(1/1.05),
            card_objects[4].animate.scale(1/1.05),
            card_objects[7].animate.scale(1/1.05),
            run_time=1.2
        )
        self.wait(2.0)

        self.play(FadeIn(bottom_bar), FadeIn(bottom_txt), run_time=1.2)
        # Timing calculation:
        # 1.0 + 2.5 + 2.5 + 1.5 + 1.2 + 2.0 + 1.2 = 11.90s.
        # 17.00 - 11.90 = 5.10s.
        self.wait(5.10)
