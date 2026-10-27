"""Configuration for the Algorhythm Chronicles analytics toolkit (CSV-only).

Paths and the seed video->track mapping live here. The seed map is a fallback / sanity
anchor; ``import_csv.py`` also auto-discovers the mapping by parsing ``STATUS.md`` so
newly released tracks are picked up without editing this file.
"""

from __future__ import annotations

from pathlib import Path

# --- Repo layout -----------------------------------------------------------------
# config.py lives in <repo>/_tools/analytics/ , so the workspace root is two up.
HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent

STATUS_MD = REPO_ROOT / "STATUS.md"
# All series master plans, e.g. "The Statistics Series/SERIES_PLAN.md".
SERIES_PLANS = sorted(REPO_ROOT.glob("The * Series/SERIES_PLAN.md"))

# Where you drop the YouTube Studio CSV exports.
EXPORTS_DIR = HERE / "exports"

# Output locations (gitignored).
RAW_DIR = HERE / "raw"
REPORTS_DIR = HERE / "reports"

# --- Channel identity ------------------------------------------------------------
CHANNEL_HANDLE = "@AlgorhythmChronicles"

# --- Seed mapping: released video id -> (series, volume, track no, track name) ----
# Source of truth is STATUS.md; this is a curated anchor for the first releases so the
# toolkit produces useful output even before a full STATUS.md parse.
SEED_VIDEO_TRACKS: dict[str, dict[str, str]] = {
    "550IwuUkNas": {
        "series": "The Statistics Series", "volume": "Vol 1 - The Foundation",
        "track_no": "01", "track": "Poor Man's Prince",
    },
    "TYNfjfAtjaQ": {
        "series": "The Statistics Series", "volume": "Vol 1 - The Foundation",
        "track_no": "02", "track": "The Weight of Everything",
    },
    "KpNMnBaFikI": {
        "series": "The Statistics Series", "volume": "Vol 1 - The Foundation",
        "track_no": "03", "track": "Sleep Fifteen More Minutes",
    },
    "AW1OhE7kd4Q": {
        "series": "The Statistics Series", "volume": "Vol 1 - The Foundation",
        "track_no": "04", "track": "The Reverend's Secret",
    },
    "LI4Oh8Bt0lE": {
        "series": "Archive", "volume": "Machine Minds Ignite",
        "track_no": "00", "track": "Machine Minds Ignite",
    },
}
