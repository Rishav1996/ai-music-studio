"""Batch generate Option A Architectural Monochrome Origami Covers for all 5 Vol 4 tracks."""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "origami_video")))
from render_origami_cover import generate_cover_bundle


BASE = r"e:\Workspace\AI Music Studio\The Statistics Series\Vol 4 - The Bayesian Mind"

TRACKS = [
    {
        "folder": os.path.join(BASE, "01 - What the Minister Didn't Publish"),
        "track": "What the Minister Didn't Publish",
        "subtitle": "Thomas Bayes (1701–1761) · Prior & Posterior",
        "shape": "sealed_envelope",
    },
    {
        "folder": os.path.join(BASE, "02 - The Friend Who Told the World"),
        "track": "The Friend Who Told the World",
        "subtitle": "Richard Price (1723–1791) · Bayesian Updating",
        "shape": "unfurling_scroll",
    },
    {
        "folder": os.path.join(BASE, "03 - Napoleon's Mathematician"),
        "track": "Napoleon's Mathematician",
        "subtitle": "Pierre-Simon Laplace (1749–1827) · Rule of Succession",
        "shape": "compass_star",
    },
    {
        "folder": os.path.join(BASE, "04 - Solitaire"),
        "track": "Solitaire",
        "subtitle": "Stanisław Ulam & John von Neumann · Monte Carlo Simulation",
        "shape": "paper_lantern",
    },
    {
        "folder": os.path.join(BASE, "05 - Ninety-Eight Years of Being Right"),
        "track": "Ninety-Eight Years of Being Right",
        "subtitle": "Harold Jeffreys (1891–1989) · Objective Bayesianism",
        "shape": "soaring_bird",
    },
]


def main():
    for idx, t in enumerate(TRACKS, 1):
        print(f"\n[{idx}/5] Rendering 3 cover formats for '{t['track']}' ({t['shape']})...", flush=True)
        generate_cover_bundle(t["folder"], t["track"], t["subtitle"], t["shape"])
    print("\n[DONE] All 15 Vol 4 cover & poster PNGs generated.", flush=True)


if __name__ == "__main__":
    main()
