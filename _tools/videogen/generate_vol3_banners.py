import os
import sys

# Ensure _tools/coverart is importable
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "coverart")))
from generate_point_cloud_cover import render_cover_image

VOL3_DIR = r"The Statistics Series/Vol 3 - The Pattern Seekers"

CONFIGS = [
    {
        "fmt": "16x9",
        "res": "4k",
        "out": os.path.join(VOL3_DIR, "The Pattern Seekers - Article Banner (16x9 4K).png"),
        "label": "Master 16:9 4K Article Banner (3840x2160)"
    },
    {
        "fmt": "16x9",
        "res": "1080p",
        "out": os.path.join(VOL3_DIR, "The Pattern Seekers - Article Banner (16x9 1080p).png"),
        "label": "Web 16:9 1080p Article Banner (1920x1080)"
    },
    {
        "fmt": "1x1",
        "res": "4k",
        "out": os.path.join(VOL3_DIR, "The Pattern Seekers - Unified Poster (Square 4K).png"),
        "label": "Square 1:1 4K Master Poster (3000x3000)"
    },
    {
        "fmt": "poster",
        "res": "4k",
        "out": os.path.join(VOL3_DIR, "The Pattern Seekers - Unified Poster (Portrait).png"),
        "label": "Vertical Fine-Art Portrait Poster (2400x3400)"
    },
]

def generate_banner_suite():
    print("=" * 80)
    print("VOLUME 3 ('THE PATTERN SEEKERS') — MASTER ARTICLE BANNER & POSTER SUITE")
    print("Palette: STRICTLY PURE WHITE (#FFFFFF) & PURE BLACK (#000000) — ZERO GRAYSCALE")
    print("=" * 80)

    for item in CONFIGS:
        print(f"\nRendering: {item['label']} -> {item['out']}...")
        render_cover_image(
            motif_key="murmuration",
            fmt=item["fmt"],
            res_tier=item["res"],
            title="The Pattern Seekers",
            subtitle="Regression, Correlation & Prediction",
            quote="When the search for patterns consumed the searchers",
            artist="Composed & Produced by Rishav Saigal",
            series="THE STATISTICS SERIES — VOLUME 3",
            camera_azim=25.0,
            camera_elev=15.0,
            zoom=1.0,
            out_path=item["out"]
        )
        print(f"Successfully generated: {item['out']}")

    print("\n" + "=" * 80)
    print("ALL VOLUME 3 BANNERS & POSTERS GENERATED SUCCESSFULLY!")
    print("=" * 80)

if __name__ == "__main__":
    generate_banner_suite()
