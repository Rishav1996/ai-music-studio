"""
Reference Manim Python Scene Script
Demonstrates fundamental Manim concepts:
1. MathTex & LaTeX equation transformations
2. Geometric objects & styling
3. Graph plotting with Axes
4. Dynamic updaters using ValueTracker
5. 3D Scene camera controls
"""

from manim import *


class MathAnimationDemo(Scene):
    def construct(self):
        # -------------------------------------------------------------
        # 1. Title & Intro Text
        # -------------------------------------------------------------
        title = Text("Python Manim Demonstration", font_size=40, color=BLUE)
        subtitle = Text("Mathematical Animations Made Simple", font_size=24, color=GRAY)
        header = VGroup(title, subtitle).arrange(DOWN, buff=0.2).to_edge(UP)

        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.3))
        self.wait(1)

        # -------------------------------------------------------------
        # 2. LaTeX Equation Transformation
        # -------------------------------------------------------------
        eq1 = MathTex(r"f(x) = \int_0^x 2t \, dt")
        eq2 = MathTex(r"f(x) = \left[ t^2 \right]_0^x")
        eq3 = MathTex(r"f(x) = x^2")

        eq_group = VGroup(eq1, eq2, eq3).arrange(DOWN, buff=0.5).move_to(LEFT * 3)

        self.play(Write(eq1))
        self.wait(0.5)

        self.play(TransformMatchingTex(eq1.copy(), eq2))
        self.wait(0.5)

        self.play(TransformMatchingTex(eq2.copy(), eq3))
        self.wait(1)

        # Highlight final equation
        box = SurroundingRectangle(eq3, color=YELLOW, buff=0.15)
        self.play(Create(box))
        self.wait(1)

        # -------------------------------------------------------------
        # 3. Axes & Graph Plotting
        # -------------------------------------------------------------
        axes = Axes(
            x_range=[-0.5, 3.5, 1],
            y_range=[-0.5, 9.5, 2],
            x_length=5,
            y_length=4,
            axis_config={"color": BLUE_D, "include_numbers": True},
        ).move_to(RIGHT * 3.5 + DOWN * 0.5)

        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")

        graph = axes.plot(lambda x: x**2, x_range=[0, 3], color=GREEN)
        graph_label = axes.get_graph_label(graph, label=r"y = x^2", x_val=2.5, direction=UR)

        self.play(Create(axes), Write(axes_labels))
        self.play(Create(graph), FadeIn(graph_label))
        self.wait(1)

        # -------------------------------------------------------------
        # 4. Dynamic Updaters & ValueTracker
        # -------------------------------------------------------------
        tracker = ValueTracker(1)

        dot = always_redraw(
            lambda: Dot(
                axes.c2p(tracker.get_value(), tracker.get_value() ** 2),
                color=RED,
                radius=0.1,
            )
        )

        tangent_line = always_redraw(
            lambda: axes.get_tangent_line(
                x=tracker.get_value(), graph=graph, length=3, color=ORANGE
            )
        )

        coord_label = always_redraw(
            lambda: MathTex(
                f"({tracker.get_value():.2f}, {tracker.get_value()**2:.2f})",
                color=RED,
                font_size=28,
            ).next_to(dot, UR, buff=0.1)
        )

        self.play(FadeIn(dot), Create(tangent_line), FadeIn(coord_label))
        self.wait(0.5)

        # Animate tracker across the graph
        self.play(tracker.animate.set_value(2.8), run_time=3, rate_func=smooth)
        self.wait(0.5)

        self.play(tracker.animate.set_value(0.5), run_time=2, rate_func=smooth)
        self.wait(1)

        # -------------------------------------------------------------
        # 5. Clean up & Conclusion
        # -------------------------------------------------------------
        self.play(
            FadeOut(eq_group),
            FadeOut(box),
            FadeOut(axes),
            FadeOut(axes_labels),
            FadeOut(graph),
            FadeOut(graph_label),
            FadeOut(dot),
            FadeOut(tangent_line),
            FadeOut(coord_label),
            FadeOut(header),
        )

        outro_text = Text("Ready to animate mathematics!", color=GOLD, font_size=36)
        self.play(GrowFromCenter(outro_text))
        self.wait(2)


class ThreeDSceneDemo(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()
        sphere = Surface(
            lambda u, v: np.array([
                1.5 * np.cos(u) * np.cos(v),
                1.5 * np.cos(u) * np.sin(v),
                1.5 * np.sin(u)
            ]),
            u_range=[-PI / 2, PI / 2],
            v_range=[0, TAU],
            resolution=(16, 32),
        )
        sphere.set_color_by_gradient(BLUE, GREEN)

        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        self.play(Create(axes), Create(sphere))
        self.begin_ambient_camera_rotation(rate=0.2)
        self.wait(3)
