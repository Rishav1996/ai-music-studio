"""
1-Million Dot Pure Black & White (Monochrome Binary) Cover & Poster Generator

Renders master-grade, high-resolution cover art, YouTube thumbnails, streaming album artwork,
and fine-art posters using 1,000,000 discrete black mathematical particles on a pure white (#FFFFFF)
canvas, with zero grayscale, zero shades of gray, and kinetic typography negative-space shielding.

Supported formats:
  - 16x9: Landscape Widescreen (3840x2160 4K UHD or 1920x1080 Full HD)
  - 1x1:  Square Album Art (3000x3000 or 1500x1500)
  - poster: Vertical Fine-Art Poster (2400x3400 or 1200x1700)
  - all:   Renders all three formats in one unified execution
"""

import argparse
import math
import os
import sys
import time
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import moderngl
from numba import njit, prange

import point_cloud_atlas as pca

_VIDEOGEN_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "videogen"))
if _VIDEOGEN_DIR not in sys.path:
    sys.path.insert(0, _VIDEOGEN_DIR)
from point_cloud_atlas_vol4 import SCULPTURE_SAMPLERS as VOL4_SAMPLERS

N_POINTS = 1000000

# ==============================================================================
# RESOLUTION PRESETS
# ==============================================================================
PRESETS = {
    "16x9": {
        "4k": (3840, 2160),
        "1080p": (1920, 1080),
        "aspect": 16.0 / 9.0,
    },
    "1x1": {
        "4k": (3000, 3000),
        "1080p": (1500, 1500),
        "aspect": 1.0,
    },
    "poster": {
        "4k": (2400, 3400),
        "1080p": (1200, 1700),
        "aspect": 2400.0 / 3400.0,
    },
}

# ==============================================================================
# NUMBA CAMERA ROTATION & PERSPECTIVE PROJECTION
# ==============================================================================
@njit(fastmath=True, parallel=True)
def project_cover_points(
    in_xyz, out_vbo,
    azim_deg, elev_deg, zoom, aspect
):
    """
    Rotates 1,000,000 points around camera center and applies perspective projection.
    """
    n = in_xyz.shape[0]
    rad_azim = azim_deg * (math.pi / 180.0)
    rad_elev = elev_deg * (math.pi / 180.0)

    cos_a = math.cos(rad_azim)
    sin_a = math.sin(rad_azim)
    cos_e = math.cos(rad_elev)
    sin_e = math.sin(rad_elev)

    cam_dist = 3.35 / zoom
    fov = 1.35

    for i in prange(n):
        x0 = in_xyz[i, 0]
        y0 = in_xyz[i, 1]
        z0 = in_xyz[i, 2]

        # 1. Rotate around Y axis (Azimuth)
        x1 = x0 * cos_a + z0 * sin_a
        y1 = y0
        z1 = -x0 * sin_a + z0 * cos_a

        # 2. Rotate around X axis (Elevation)
        x2 = x1
        y2 = y1 * cos_e - z1 * sin_e
        z2 = y1 * sin_e + z1 * cos_e

        # 3. Perspective Projection
        depth = cam_dist - z2
        if depth < 0.20:
            depth = 0.20

        ndc_x = (x2 * fov / depth) / aspect
        ndc_y = y2 * fov / depth

        # Point size in pixels: scaled by depth
        psize = 2.4 * (1.5 / depth)
        if psize < 1.4:
            psize = 1.4
        elif psize > 4.5:
            psize = 4.5

        out_vbo[i, 0] = ndc_x
        out_vbo[i, 1] = ndc_y
        out_vbo[i, 2] = psize


# ==============================================================================
# GLSL SHADERS: STRICT BINARY BLACK DISC ON WHITE CANVAS
# ==============================================================================
POINT_VERT = """
#version 330
in vec2 in_pos;
in float in_size;

void main() {
    gl_Position = vec4(in_pos, 0.0, 1.0);
    gl_PointSize = in_size;
}
"""

POINT_FRAG = """
#version 330
out vec4 fragColor;

void main() {
    vec2 coord = gl_PointCoord - vec2(0.5);
    // Hard circular disc cutoff with zero feathering (pure binary edge)
    if (length(coord) > 0.5) discard;
    // PURE SOLID BLACK (#000000)
    fragColor = vec4(0.0, 0.0, 0.0, 1.0);
}
"""


# ==============================================================================
# TYPOGRAPHY BUILDER
# ==============================================================================
def find_system_font(names, size):
    """Finds available system font on Windows."""
    windir = os.environ.get("WINDIR", r"C:\Windows")
    fonts_dir = os.path.join(windir, "Fonts")
    for name in names:
        p = os.path.join(fonts_dir, name)
        if os.path.isfile(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def render_typography_plate(width, height, fmt, title, subtitle, quote, artist, series):
    """
    Renders pure 1-bit typography plate.
    Returns: Grayscale PIL image (255=text/lines, 0=background).
    """
    img = Image.new("L", (width, height), 0)
    draw = ImageDraw.Draw(img)

    scale = width / 1920.0

    # Fonts
    font_brand = find_system_font(["bahnschrift.ttf", "arialbd.ttf", "segoeuib.ttf"], int(20 * scale))
    font_title = find_system_font(["georgiab.ttf", "timesbd.ttf", "segoeuib.ttf"], int(54 * scale if fmt != "poster" else 68 * scale))
    font_sub = find_system_font(["segoeuisl.ttf", "segoeui.ttf", "arial.ttf"], int(24 * scale if fmt != "poster" else 28 * scale))
    font_quote = find_system_font(["georgiai.ttf", "timesi.ttf"], int(20 * scale if fmt != "poster" else 24 * scale))
    font_foot = find_system_font(["segoeuib.ttf", "bahnschrift.ttf", "arialbd.ttf"], int(16 * scale))

    if fmt == "16x9":
        # Landscape Layout:
        # Top-Left Brand Bar
        brand_text = f"ALGORHYTHM CHRONICLES  //  {series.upper()}"
        draw.text((int(100 * scale), int(80 * scale)), brand_text, fill=255, font=font_brand)
        draw.line([(int(100 * scale), int(115 * scale)), (int(700 * scale), int(115 * scale))], fill=255, width=max(1, int(2 * scale)))

        # Bottom-Left Title & Subtitle block
        y_bot = height - int(240 * scale)
        draw.text((int(100 * scale), y_bot), title, fill=255, font=font_title)
        draw.text((int(100 * scale), y_bot + int(72 * scale)), subtitle, fill=255, font=font_sub)

        # Bottom-Right Artist Credit
        draw.text((width - int(560 * scale), height - int(100 * scale)), artist.upper(), fill=255, font=font_foot)

    elif fmt == "1x1":
        # Square Album Cover Layout:
        # Top Centered Brand Mark
        brand_text = "ALGORHYTHM CHRONICLES"
        bb = draw.textbbox((0, 0), brand_text, font=font_brand)
        bw = bb[2] - bb[0]
        bx = (width - bw) // 2
        draw.text((bx, int(110 * scale)), brand_text, fill=255, font=font_brand)
        draw.line([(bx - int(40 * scale), int(145 * scale)), (bx + bw + int(40 * scale), int(145 * scale))], fill=255, width=max(1, int(2 * scale)))

        # Bottom Centered Title & Subtitle
        tb = draw.textbbox((0, 0), title, font=font_title)
        tw = tb[2] - tb[0]
        tx = (width - tw) // 2
        ty = height - int(340 * scale)
        draw.text((tx, ty), title, fill=255, font=font_title)

        sb = draw.textbbox((0, 0), subtitle, font=font_sub)
        sw = sb[2] - sb[0]
        sx = (width - sw) // 2
        sy = ty + int(75 * scale)
        draw.text((sx, sy), subtitle, fill=255, font=font_sub)

        # Dividing thin rule
        draw.line([(width // 2 - int(180 * scale), sy + int(45 * scale)), (width // 2 + int(180 * scale), sy + int(45 * scale))], fill=255, width=max(1, int(2 * scale)))

        # Footer Artist
        fb = draw.textbbox((0, 0), artist.upper(), font=font_foot)
        fw = fb[2] - fb[0]
        fx = (width - fw) // 2
        fy = sy + int(65 * scale)
        draw.text((fx, fy), artist.upper(), fill=255, font=font_foot)

    else:
        # Vertical Fine-Art Poster Layout:
        # Top Header: Brand & Series
        brand_text = f"ALGORHYTHM CHRONICLES  ·  {series.upper()}"
        bb = draw.textbbox((0, 0), brand_text, font=font_brand)
        bw = bb[2] - bb[0]
        bx = (width - bw) // 2
        draw.text((bx, int(130 * scale)), brand_text, fill=255, font=font_brand)
        draw.line([(int(120 * scale), int(170 * scale)), (width - int(120 * scale), int(170 * scale))], fill=255, width=max(1, int(2 * scale)))

        # Bottom Poster Block: Title, Subtitle, Quote, and Production Credits
        y_block = height - int(450 * scale)
        draw.line([(int(120 * scale), y_block), (width - int(120 * scale), y_block)], fill=255, width=max(1, int(2 * scale)))

        draw.text((int(120 * scale), y_block + int(30 * scale)), title, fill=255, font=font_title)
        draw.text((int(120 * scale), y_block + int(115 * scale)), subtitle, fill=255, font=font_sub)

        if quote:
            quote_text = f'"{quote}"'
            draw.text((int(120 * scale), y_block + int(170 * scale)), quote_text, fill=255, font=font_quote)

        draw.text((int(120 * scale), y_block + int(240 * scale)), artist.upper(), fill=255, font=font_foot)
        draw.text((width - int(560 * scale), y_block + int(240 * scale)), "1,000,000 DISCRETE POINT SIMULATION", fill=255, font=font_foot)

    return img


# ==============================================================================
# MASTER RENDER ENGINE
# ==============================================================================
def render_cover_image(
    motif_key: str,
    fmt: str,
    res_tier: str,
    title: str,
    subtitle: str,
    quote: str,
    artist: str,
    series: str,
    camera_azim: float,
    camera_elev: float,
    zoom: float,
    out_path: str
):
    """Renders a single master-grade 1-million dot pure B&W cover/poster image."""
    w, h = PRESETS[fmt][res_tier]
    aspect = PRESETS[fmt]["aspect"]

    print("-" * 70)
    print(f"Rendering Format: {fmt.upper()} ({w}x{h} @ {res_tier.upper()})")
    print(f"Motif: {motif_key} | Camera: azim={camera_azim}°, elev={camera_elev}°, zoom={zoom}")
    print(f"Output: {out_path}")

    t0 = time.time()

    # 1. Sample 3D object from point cloud atlas
    pos_3d = np.zeros((N_POINTS, 3), dtype=np.float32)

    motif_map = {
        "biplane": pca.sample_biplane_1m,
        "lungs": pca.sample_lungs_1m,
        "phoenix": pca.sample_phoenix_1m,
        "scales": pca.sample_scales_gaussian_1m,
        "envelopes_dice": pca.sample_envelopes_dice_1m,
        "murmuration": pca.sample_murmuration_1m,
        "cigarette_ukmap": pca.sample_cigarette_ukmap_1m,
        "globe": pca.sample_global_earth_1m,
        "mandala": pca.sample_nine_beacons_1m,
        "pocket_watch": pca.sample_watch_stillwater_1m,
        "scatter_regression": pca.sample_scatter_regression_1m,
        "coxcomb_rose": pca.sample_coxcomb_rose_1m,
        "sigmoid_curve": pca.sample_sigmoid_curve_1m,
        "response_surface": pca.sample_response_surface_1m,
        "confusion_matrix": pca.sample_confusion_matrix_1m,
    }
    for _k, _fn in VOL4_SAMPLERS.items():
        motif_map.setdefault(_k, _fn)

    if motif_key not in motif_map:
        raise ValueError(f"Unknown motif: '{motif_key}'. Available: {list(motif_map.keys())}")

    motif_fn = motif_map[motif_key]
    motif_fn(pos_3d, 12.0, 0.25, 0.5)

    # 2. Build Typography Plate
    typo_img = render_typography_plate(
        w, h, fmt, title, subtitle, quote, artist, series
    )

    # 3. Project 3D points
    point_vbo_np = np.zeros((N_POINTS, 3), dtype=np.float32)
    project_cover_points(
        pos_3d, point_vbo_np,
        camera_azim, camera_elev, zoom, aspect
    )

    # 4. Offscreen GPU ModernGL Point Rendering
    ctx = moderngl.create_context(standalone=True)
    ctx.enable(moderngl.PROGRAM_POINT_SIZE)
    ctx.disable(moderngl.BLEND)

    fbo_tex = ctx.texture((w, h), 3, dtype="f1")
    fbo = ctx.framebuffer(color_attachments=[fbo_tex])
    fbo.use()
    ctx.viewport = (0, 0, w, h)

    # Clear to PURE SOLID WHITE (#FFFFFF)
    ctx.clear(1.0, 1.0, 1.0, 1.0)

    prog = ctx.program(vertex_shader=POINT_VERT, fragment_shader=POINT_FRAG)
    vbo = ctx.buffer(point_vbo_np.tobytes())
    vao = ctx.vertex_array(prog, [(vbo, "2f 1f", "in_pos", "in_size")])
    vao.render(moderngl.POINTS)

    # Read back rendered points framebuffer (RGB) and flip OpenGL bottom-up rows to top-down image coords
    raw_bytes = fbo.read(components=3, dtype="f1")
    dots_arr = np.frombuffer(raw_bytes, dtype=np.uint8).reshape((h, w, 3))[::-1]

    # 5. Composite Typography onto Points with Elegant Laser-Cut Dilation Shield
    # Dots channel (0=Black dot, 255=White background)
    dots_gray = dots_arr[:, :, 0]

    # Typo mask (255=Text glyph / rule line, 0=Background)
    typo_mask = np.array(typo_img, dtype=np.uint8)

    # Elegant laser-cut halo dilation (e.g. 8-12 pixels around glyphs)
    # Clears any stray dots directly touching letters while keeping full cloud continuous
    halo_radius = max(3, int(8 * (w / 1920.0)))
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (halo_radius * 2 + 1, halo_radius * 2 + 1))
    halo_shield = cv2.dilate(typo_mask, kernel, iterations=1)

    # Where halo shield is active, clear dots to WHITE (255)
    dots_shielded = np.where(halo_shield > 120, 255, dots_gray)

    # Where actual typography glyphs exist, burn to PURE BLACK (0)
    final_gray = np.where(typo_mask > 120, 0, dots_shielded)

    # Strict Binary Thresholding: ZERO GRAYSCALE! (strictly 0 or 255)
    final_binary = np.where(final_gray > 127, 255, 0).astype(np.uint8)

    # Validate 100% Binary Palette
    unique_vals = np.unique(final_binary)
    if not np.all(np.isin(unique_vals, [0, 255])):
        raise RuntimeError(f"Binary palette check failed! Found intermediate values: {unique_vals}")

    # Convert to RGB and Save PNG
    final_rgb = np.stack([final_binary, final_binary, final_binary], axis=-1)
    out_dir = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(out_dir, exist_ok=True)

    img_out = Image.fromarray(final_rgb, mode="RGB")
    img_out.save(out_path, format="PNG", optimize=True)

    ctx.release()

    dt = time.time() - t0
    print(f"Master {fmt.upper()} Cover Generated in {dt:.2f}s | Strictly Binary (0 & 255 only)")
    print(f"Saved: {out_path}")


# ==============================================================================
# CLI DISPATCHER
# ==============================================================================
def main():
    parser = argparse.ArgumentParser(description="1-Million Dot Pure Black & White Cover & Poster Generator")
    parser.add_argument("--motif", required=True, help="3D sculpture motif name")
    parser.add_argument("--title", required=True, help="Track Title")
    parser.add_argument("--subtitle", default="", help="Track Subtitle / Statistical Concept")
    parser.add_argument("--quote", default="", help="Optional central quote or formula")
    parser.add_argument("--artist", default="Composed & Produced by Rishav Saigal", help="Artist credits")
    parser.add_argument("--series", default="The Statistics Series", help="Album / Series title")
    parser.add_argument("--format", default="all", choices=["16x9", "1x1", "poster", "all"], help="Output format")
    parser.add_argument("--res", default="4k", choices=["4k", "1080p"], help="Resolution tier")
    parser.add_argument("--camera-azim", type=float, default=25.0, help="Camera azimuth angle in degrees")
    parser.add_argument("--camera-elev", type=float, default=15.0, help="Camera elevation angle in degrees")
    parser.add_argument("--zoom", type=float, default=1.0, help="Zoom factor")
    parser.add_argument("--out", help="Output file path (for single format)")
    parser.add_argument("--out-dir", default=".", help="Output directory when generating 'all' formats")

    args = parser.parse_args()

    print("=" * 75)
    print("AI MUSIC STUDIO — 1-MILLION DOT PURE BLACK & WHITE COVER GENERATOR")
    print("Palette: STRICTLY PURE WHITE (#FFFFFF) & PURE BLACK (#000000) — ZERO GRAYSCALE")
    print("=" * 75)

    formats = ["16x9", "1x1", "poster"] if args.format == "all" else [args.format]

    for fmt in formats:
        if args.out and len(formats) == 1:
            dest = args.out
        else:
            suffix = {
                "16x9": "Cover (16x9 4K).png" if args.res == "4k" else "Cover (16x9 1080p).png",
                "1x1": "Cover (1x1 Square).png",
                "poster": "Poster (Vertical Fine Art).png",
            }[fmt]
            safe_title = args.title.replace("/", "_").replace("\\", "_")
            dest = os.path.join(args.out_dir, f"{safe_title} - {suffix}")

        render_cover_image(
            motif_key=args.motif,
            fmt=fmt,
            res_tier=args.res,
            title=args.title,
            subtitle=args.subtitle,
            quote=args.quote,
            artist=args.artist,
            series=args.series,
            camera_azim=args.camera_azim,
            camera_elev=args.camera_elev,
            zoom=args.zoom,
            out_path=dest
        )

    print("=" * 75)
    print("All cover art and poster generations completed successfully.")
    print("=" * 75)


if __name__ == "__main__":
    main()
