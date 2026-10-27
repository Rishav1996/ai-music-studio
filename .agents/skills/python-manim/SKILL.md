---
name: python-manim
description: >-
  Use this skill when creating, editing, debugging, or rendering mathematical animations,
  LaTeX equations, geometric diagrams, graph plotting, 2D/3D visual proofs, or video scenes
  using Python Manim (Manim Community Edition).
---

# Python Manim (Mathematical Animation Engine) Guide

This skill provides instructions, code patterns, best practices, and CLI workflows for creating production-quality mathematical animations using **Manim Community Edition** (`manim`).

---

## 1. Environment & Setup

### Prerequisites
- **Python**: 3.8+
- **Manim Community**: `pip install manim`
- **System Dependencies**:
  - **FFmpeg**: Required for video rendering.
  - **LaTeX** (optional but recommended for LaTeX rendering): TeX Live / MiKTeX with `standalone`, `preview`, `doublestroke`, `relsize`.
  - **SoX / Pango / Cairo**: Render backends (auto-resolved by platform installers).

### Verification
Check installation and version:
```bash
manim --version
```

---

## 2. Core Scene Structure

All Manim animations inherit from a `Scene` class (or specialized subclasses) and define their animation sequence inside the `construct` method.

```python
from manim import *

class MyScene(Scene):
    def construct(self):
        # 1. Create Mobjects
        circle = Circle(radius=1.5, color=BLUE)
        
        # 2. Play Animations
        self.play(Create(circle))
        self.wait(1)
```

### Key Scene Types
- **`Scene`**: Standard 2D animations.
- **`ThreeDScene`**: 3D space with camera angle controls (`set_camera_orientation`).
- **`MovingCameraScene`**: Enables camera zoom and movement frame control (`self.camera.frame`).
- **`VectorScene`**: Helper methods for linear algebra and vector fields.

---

## 3. Mathematical Objects (Mobjects)

### MathTex & Text
Always use Python **raw strings** (`r"..."`) for LaTeX expressions to prevent escaping issues.

```python
# Math Equation (LaTeX)
equation = MathTex(r"e^{i\pi} + 1 = 0", font_size=48, color=YELLOW)

# Multi-line / Align Environment
system = MathTex(
    r"\begin{cases} "
    r"x + y = 5 \\ "
    r"2x - y = 1 "
    r"\end{cases}"
)

# Standard Plain Text
title = Text("Fourier Transform", font_weight=BOLD, color=WHITE)
```

### Geometric Shapes
```python
circle = Circle(radius=1.0, color=RED, fill_opacity=0.5)
square = Square(side_length=2.0, color=BLUE)
rect = Rectangle(width=4.0, height=2.0, color=GREEN)
dot = Dot(point=ORIGIN, radius=0.08, color=WHITE)
arrow = Arrow(start=LEFT, end=RIGHT, color=GOLD)
box = SurroundingRectangle(equation, color=YELLOW, buff=0.15)
```

### Coordinate Systems & Function Graphs
```python
axes = Axes(
    x_range=[-3, 3, 1],
    y_range=[-2, 8, 2],
    x_length=6,
    y_length=4,
    axis_config={"include_numbers": True, "color": BLUE_D}
)
labels = axes.get_axis_labels(x_label="x", y_label="f(x)")

# Plot Function
graph = axes.plot(lambda x: x**2, x_range=[-2, 2], color=GREEN)
graph_label = axes.get_graph_label(graph, label=r"f(x) = x^2", x_val=1.5, direction=UR)

# Area under curve
area = axes.get_area(graph, x_range=[0, 2], color=BLUE, opacity=0.4)
```

### Grouping Mobjects
Use `VGroup` (Vector Group) for vector objects:
```python
group = VGroup(title, equation, box).arrange(DOWN, buff=0.4)
```

---

## 4. Positioning & Layout Rules

Manim uses relative positioning to keep layouts responsive:

```python
# Positioning relative to screen
mobj.to_edge(UP, buff=0.5)
mobj.to_corner(UL)
mobj.move_to(ORIGIN)

# Positioning relative to other Mobjects
obj_b.next_to(obj_a, RIGHT, buff=0.3)
obj_b.align_to(obj_a, UP)

# Group Layouts
vgroup.arrange(RIGHT, buff=0.5)
grid.arrange_in_grid(rows=2, cols=3, buff=0.4)

# Manual Coordinate Shifts
mobj.shift(RIGHT * 2 + UP * 1)
mobj.scale(1.2)
mobj.rotate(PI / 4)
```

---

## 5. Animation Primitives

### Creation & Deletion
- `Create(mobject)`: Draws vector paths.
- `Write(text_or_tex)`: Simulates writing text/math.
- `Uncreate(mobject)` / `Unwrite(text_or_tex)`: Erases elements.
- `FadeIn(mobject)` / `FadeOut(mobject)`: Opacity transitions.
- `GrowFromCenter(mobject)`: Scales up from center.

### Transformations
- `Transform(a, b)`: Morph `a` into target `b` (modifies `a`).
- `ReplacementTransform(a, b)`: Morphs `a` into `b` and replaces `a` in scene with `b`.
- `TransformMatchingTex(tex1, tex2)`: Automatically morphs matching LaTeX symbols across steps.
- `TransformMatchingShapes(mob1, mob2)`: Morphs matching geometric shapes.

### Indication & Attention
- `Indicate(mobject)`: Momentarily enlarges and recolors.
- `SurroundingRectangle(mobject)` + `Create()`: Draws a bounding box.
- `Circumscribe(mobject)`: Draws a temporary circle/rect outline.
- `Flash(point_or_mobject)`: Spawns radial lines outwards.
- `Wiggle(mobject)`: Shakes element.

---

## 6. Dynamic Updaters & Trackers

Use `ValueTracker` combined with `always_redraw()` or `.add_updater()` for continuous/interactive mathematical dependencies.

```python
tracker = ValueTracker(0)

# Redrawn every frame as tracker value updates
dot = always_redraw(
    lambda: Dot(axes.c2p(tracker.get_value(), tracker.get_value()**2), color=RED)
)

# Animate tracker in scene
self.play(tracker.animate.set_value(2), run_time=3, rate_func=smooth)
```

---

## 7. 3D Animations & Camera

Subclass `ThreeDScene` for 3D surfaces, axes, and camera rotations.

```python
class Demo3D(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()
        surface = Surface(
            lambda u, v: np.array([u, v, np.sin(u * v)]),
            u_range=[-2, 2],
            v_range=[-2, 2],
        )
        
        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)
        self.play(Create(axes), Create(surface))
        
        # Continuous camera rotation
        self.begin_ambient_camera_rotation(rate=0.15)
        self.wait(3)
```

---

## 8. CLI Commands & Rendering Workflows

> [!IMPORTANT]
> **Mandatory Production Master Standard: 1K (Full HD 1080p60)**
> Every production release, final music video, and master assembly MUST be rendered at Full HD 1080p60 (`-pqh`, 1920×1080 @ 60fps).
> Lower quality presets (480p15 `-pql`, 720p30 `-pqm`) are strictly permitted only for quick local prototyping, scene framing tests, and timing verification. All production build scripts (`build_full_movie.py`) must default to `--quality high`.

Render scenes from the terminal:

```bash
# MANDATORY PRODUCTION MASTER (1080p, 60fps) - Official Release Standard
manim -pqh scene_script.py SceneClassName

# Quick preview low quality (480p, 15fps) - Rapid local testing only
manim -pql scene_script.py SceneClassName

# Medium quality (720p, 30fps) - Local review only
manim -pqm scene_script.py SceneClassName

# 4K resolution (2160p, 60fps) - Ultra HD archival
manim -pqk scene_script.py SceneClassName

# Render last frame as static PNG image (1080p)
manim -s -pqh scene_script.py SceneClassName

# Render transparent background video / PNG sequence (1080p)
manim -pqh --transparent scene_script.py SceneClassName

# Render specific section / animation index range (preview)
manim -pql -n 2,4 scene_script.py SceneClassName
```

---

## 9. Mandatory Post-Generation Quality Assurance & Typography Test Criteria (Zero-Overlap Standard)

> [!CRITICAL]
> **Zero-Overlap & Glyph Integrity Standard:**
> A video render is **strictly non-releasable** until it passes automated and visual post-generation frame verification. No character collisions, merged glyphs (e.g., `ca`, `co`, `se`, `ct`, `is`, `ff`, `rn`), or card bounding box overflows are permitted anywhere in the video.

### A. Typography Architecture Rule (High-DPI CleanText)
1. **The Root Cause:** Manim's core `Text` class calculates Pango font size as $\text{font\_size} / 4.8$. For body text, callout boxes, and footnotes ($9.5\text{pt} \dots 15\text{pt}$), Pango receives $1.9\text{pt} \dots 3.1\text{pt}$. Cairo/Pango on Windows quantizes character advances at this low DPI to integer pixels (e.g., a fractional advance of $1.23\text{px}$ rounds down to $1\text{px}$), causing adjacent characters to collide when scaled back up to canvas dimensions.
2. **The CleanText Pattern:** Always subclass `Text` in `theme.py` to render in Pango at `BASE_RENDER_FONT_SIZE = 48.0` (or `64.0`), then downscale via vector scaling:
   ```python
   BASE_RENDER_FONT_SIZE = 48.0

   class CleanText(Text):
       def __init__(self, text, font="Verdana", font_size=DEFAULT_FONT_SIZE, color=None, **kwargs):
           kwargs.pop("letter_spacing", None)
           target_size = float(font_size)
           super().__init__(
               str(text),
               font=font,
               font_size=BASE_RENDER_FONT_SIZE,
               color=color,
               **kwargs
           )
           self.target_font_size = target_size
           self.scale(target_size / BASE_RENDER_FONT_SIZE)

   # Alias Text to CleanText so all scenes inherit sub-pixel precision
   Text = CleanText
   ```
3. **Approved Fonts:** Use fonts with wide open counters and generous aperture geometry (e.g., `Verdana`). Avoid fonts prone to `rn` $\to$ `m` squishing under video compression. Never use Pango `<span letter_spacing="...">` markup on small font sizes as HarfBuzz tracking induces negative kerning collisions.

### B. Container & Layout Clearance Standards
1. **Card Widths & Padding:** Ensure all cards have minimum $0.5$ units of inner padding. Multi-line bullet points or callout sentences must never touch or cross container borders.
2. **Animation Buffers:** When scaling elements during animations (e.g., pulse effects, highlights), ensure adjacent elements have sufficient spacing ($>0.25$ units buffer) so the expansion does not cause momentary collisions.

### C. Post-Generation Verification Test Protocol
Immediately following final video assembly (`build_full_movie.py` or FFmpeg muxing), execute this mandatory verification protocol:
1. **Extract Verification Stills Across Every Scene:**
   Extract high-resolution stills from the actual final `.mp4` video across all key narrative sections:
   ```bash
   ffmpeg -y -ss [timestamp] -i "[Video Path].mp4" -vframes 1 "[Out Path].png"
   ```
   Extract frames covering:
   - Early scene setups / bullet points
   - Dense formula derivations / proofs / tables
   - Multi-node DAG graphs and parameter sweeps
   - Dense grids (e.g., $3 \times 3$ cards)
   - Outro and historical resolution text
2. **Frame Inspection Checklist:**
   - [ ] **Character Integrity:** Inspect character pairs prone to collisions (`se`, `ct`, `is`, `ff`, `ca`, `co`, `rn`) — verify they are cleanly separated with crisp sub-pixel kerning.
   - [ ] **Boundary Clearances:** Verify all text lines remain fully enclosed within their cards, badges, and callout boxes with generous margin.
   - [ ] **Dynamic States:** Verify intermediate animation states (scaling, transformations, fades) do not cross paths or overlap adjacent objects.
   - [ ] **Tabular & Diagram Alignments:** Verify table columns, DAG nodes, and axis labels maintain clear separation.
3. **Sign-off Gate:** A track's video is certified complete only after every extracted frame passes this checklist.

---

## 10. Reference Code Example

For a complete runnable scene demonstrating equations, graphs, updaters, and 3D scenes, see:
- [math_animation_example.py](./examples/math_animation_example.py)

