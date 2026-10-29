"""
Batch generate master 1-Million Dot Pure Black & White covers & posters for Volume 3.
Generates all 3 formats (16:9 4K, 1:1 4K Square, and Vertical Poster) for all 6 tracks.
"""

import os
import sys
import time

# Ensure _tools/coverart is importable
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "coverart")))
from generate_point_cloud_cover import render_cover_image

BASE_DIR = r"The Statistics Series/Vol 3 - The Pattern Seekers"

TRACKS = [
    {
        "id": "01",
        "motif": "scatter_regression",
        "title": "Regression to Mediocrity",
        "subtitle": "Francis Galton & The Line of Best Fit",
        "quote": "The universe pulls every king back to the plain",
        "folder": os.path.join(BASE_DIR, "01 - Regression to Mediocrity"),
        "camera_azim": 25.0,
        "camera_elev": 15.0,
        "zoom": 1.0,
    },
    {
        "id": "02",
        "motif": "scales",
        "title": "The Average Body",
        "subtitle": "Adolphe Quetelet & L'Homme Moyen",
        "quote": "What if my center became your design, and we are all broken outside of the line?",
        "folder": os.path.join(BASE_DIR, "02 - The Average Body"),
        "camera_azim": 15.0,
        "camera_elev": 12.0,
        "zoom": 1.05,
    },
    {
        "id": "03",
        "motif": "coxcomb_rose",
        "title": "The Lamp and the Graph",
        "subtitle": "Florence Nightingale & The Polar Area Diagram",
        "quote": "You remember my lamp in the dark of the hall, but it was my math that tore down the wall",
        "folder": os.path.join(BASE_DIR, "03 - The Lamp and the Graph"),
        "camera_azim": 0.0,
        "camera_elev": 35.0,
        "zoom": 1.0,
    },
    {
        "id": "04",
        "motif": "sigmoid_curve",
        "title": "The Binary of Being",
        "subtitle": "David Cox, Joseph Berkson & Logistic Regression",
        "quote": "A straight line says you could be less than alive; I needed an S-curve to hold your life",
        "folder": os.path.join(BASE_DIR, "04 - The Binary of Being"),
        "camera_azim": 35.0,
        "camera_elev": 20.0,
        "zoom": 1.0,
    },
    {
        "id": "05",
        "motif": "response_surface",
        "title": "Fisher's Son-in-Law",
        "subtitle": "George Box & Response Surface Methodology",
        "quote": "All models are wrong, but some are useful",
        "folder": os.path.join(BASE_DIR, "05 - Fisher's Son-in-Law"),
        "camera_azim": 30.0,
        "camera_elev": 25.0,
        "zoom": 1.05,
    },
    {
        "id": "06",
        "motif": "confusion_matrix",
        "title": "Your Score",
        "subtitle": "Predictive Classifiers & Algorithmic Reality",
        "quote": "Galton drew the line, Quetelet built the wall, but I am the outlier breaking the fall",
        "folder": os.path.join(BASE_DIR, "06 - Your Score"),
        "camera_azim": 20.0,
        "camera_elev": 18.0,
        "zoom": 1.0,
    },
]


def main():
    print("=" * 80)
    print("VOLUME 3 ('THE PATTERN SEEKERS') — BATCH 1-MILLION DOT PURE B&W COVER GENERATOR")
    print("Palette: STRICTLY PURE WHITE (#FFFFFF) & PURE BLACK (#000000) — ZERO GRAYSCALE")
    print("=" * 80)

    total_t0 = time.time()
    formats = ["16x9", "1x1", "poster"]

    for idx, t in enumerate(TRACKS, 1):
        print(f"\n[{idx}/6] Generating Cover Art Suite for Track {t['id']}: {t['title']}...")
        out_dir = t["folder"]
        os.makedirs(out_dir, exist_ok=True)

        for fmt in formats:
            suffix = {
                "16x9": "Cover (16x9 4K).png",
                "1x1": "Cover (1x1 Square).png",
                "poster": "Poster (Vertical Fine Art).png",
            }[fmt]
            safe_title = t["title"].replace("/", "_").replace("\\", "_")
            out_path = os.path.join(out_dir, f"{safe_title} - {suffix}")

            render_cover_image(
                motif_key=t["motif"],
                fmt=fmt,
                res_tier="4k",
                title=t["title"],
                subtitle=t["subtitle"],
                quote=t["quote"],
                artist="Composed & Produced by Rishav Saigal",
                series="The Statistics Series",
                camera_azim=t["camera_azim"],
                camera_elev=t["camera_elev"],
                zoom=t["zoom"],
                out_path=out_path
            )

    total_dt = time.time() - total_t0
    print("\n" + "=" * 80)
    print(f"ALL 18 MASTER COVERS & POSTERS GENERATED IN {total_dt:.2f}s ({total_dt/60.0:.2f} min)")
    print("=" * 80)


if __name__ == "__main__":
    main()

