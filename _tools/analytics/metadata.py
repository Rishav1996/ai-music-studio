"""Parse project markdown into structured track metadata.

Two sources are joined:

* ``STATUS.md`` — the release dashboard. Rows carry the YouTube URL (=> video id),
  release date, and a link to each track's ``LYRICS.md`` whose path encodes
  series / volume / track folder.
* ``The <X> Series/SERIES_PLAN.md`` — per-track creative metadata (Inventor, Concept,
  Genre Blend, Emotional Arc, Real-Life Scenario).

The public helpers return plain dicts so the fetch/analyze/plan scripts can join
performance numbers against "why" this track is the way it is.
"""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote

import config

# --- Video id extraction ---------------------------------------------------------
_VIDEO_ID_PATTERNS = [
    re.compile(r"youtube\.com/watch\?v=([A-Za-z0-9_-]{6,})"),
    re.compile(r"youtu\.be/([A-Za-z0-9_-]{6,})"),
    re.compile(r"youtube\.com/shorts/([A-Za-z0-9_-]{6,})"),
]


def extract_video_id(text: str) -> str | None:
    for pat in _VIDEO_ID_PATTERNS:
        m = pat.search(text or "")
        if m:
            return m.group(1)
    return None


def _decode_lyrics_path(md_link_target: str) -> dict[str, str] | None:
    """From a LYRICS.md link, recover {series, volume, track_no, track_folder}.

    Example target:
      ./The%20Statistics%20Series/Vol%201%20-%20The%20Foundation/01%20-%20Poor%20Man's%20Prince/LYRICS.md
    """
    path = unquote(md_link_target).lstrip("./").strip()
    parts = [p for p in path.split("/") if p]
    # Expect [..., <Series>, <Volume>, <NN - Track>, LYRICS.md]
    if len(parts) < 4 or not parts[-1].lower().endswith("lyrics.md"):
        return None
    track_folder = parts[-2]
    volume = parts[-3]
    series = parts[-4]
    m = re.match(r"\s*(\d+)\s*-\s*(.+)", track_folder)
    track_no = m.group(1) if m else ""
    track = m.group(2).strip() if m else track_folder
    return {
        "series": series,
        "volume": volume,
        "track_no": track_no,
        "track": track,
        "track_folder": track_folder,
    }


# STATUS.md table cell splitter for pipe-delimited rows.
def _split_row(line: str) -> list[str]:
    cells = line.strip().strip("|").split("|")
    return [c.strip() for c in cells]


def parse_status() -> dict[str, dict]:
    """Return {video_id: {series, volume, track_no, track, release_date, status,
    youtube_url, linkedin_url}} for every released track found in STATUS.md."""
    if not config.STATUS_MD.exists():
        return {}

    lyrics_link_re = re.compile(r"\[[^\]]*\]\(([^)]*LYRICS\.md)\)", re.IGNORECASE)
    md_url_re = re.compile(r"\((https?://[^)]+)\)")

    out: dict[str, dict] = {}
    for line in config.STATUS_MD.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = _split_row(line)
        row_text = " ".join(cells)
        video_id = extract_video_id(row_text)
        if not video_id:
            continue

        rec: dict = {
            "series": "", "volume": "", "track_no": "", "track": "",
            "track_folder": "", "release_date": "", "status": "",
            "youtube_url": "", "linkedin_url": "",
        }

        lyr = lyrics_link_re.search(row_text)
        if lyr:
            decoded = _decode_lyrics_path(lyr.group(1))
            if decoded:
                rec.update(decoded)

        # Column heuristics: dates look like YYYY-MM-DD; urls captured per-cell.
        for cell in cells:
            date_m = re.search(r"\b(20\d{2}-\d{2}-\d{2})\b", cell)
            if date_m and not rec["release_date"]:
                rec["release_date"] = date_m.group(1)
            url_m = md_url_re.search(cell)
            if url_m:
                url = url_m.group(1)
                if "linkedin.com" in url:
                    rec["linkedin_url"] = url
                elif "youtu" in url:
                    rec["youtube_url"] = url
            if "Released" in cell:
                rec["status"] = "Released"

        # Fall back to seed map for anything STATUS.md didn't spell out.
        seed = config.SEED_VIDEO_TRACKS.get(video_id, {})
        for k, v in seed.items():
            if not rec.get(k):
                rec[k] = v

        out[video_id] = rec
    return out


# --- SERIES_PLAN per-track creative metadata -------------------------------------
_FIELD_RE = {
    "inventor": re.compile(r"\*\*Inventor:\*\*\s*(.+)"),
    "concept": re.compile(r"\*\*Concept:\*\*\s*(.+)"),
    "genre_blend": re.compile(r"\*\*Genre Blend:\*\*\s*(.+)"),
    "release_status": re.compile(r"\*\*Release Status:\*\*\s*(.+)"),
}
_TRACK_HEADER_RE = re.compile(r'^#{2,4}\s*Track\s+\d+\s*[—-]\s*"?([^"\n]+?)"?\s*$')
# Multi-line fields: capture text until the next bold field or blank/---.
_MULTILINE_FIELDS = {
    "emotional_arc": "Emotional Arc",
    "real_life_scenario": "Real-Life Scenario",
}


def _clean(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def parse_series_plan(plan_path: Path) -> dict[str, dict]:
    """Return {normalized_track_name: {inventor, concept, genre_blend, emotional_arc,
    real_life_scenario, release_status, series}} for one SERIES_PLAN.md."""
    series_name = plan_path.parent.name
    text = plan_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    tracks: dict[str, dict] = {}
    current: dict | None = None
    current_name: str | None = None

    def flush():
        if current_name and current is not None:
            tracks[_norm(current_name)] = current

    for i, line in enumerate(lines):
        header = _TRACK_HEADER_RE.match(line)
        if header:
            flush()
            current_name = header.group(1).strip()
            current = {"series": series_name, "track": current_name}
            continue
        if current is None:
            continue
        for key, rex in _FIELD_RE.items():
            m = rex.search(line)
            if m:
                current[key] = _clean(m.group(1))
        for key, label in _MULTILINE_FIELDS.items():
            if line.strip().startswith(f"**{label}:**"):
                val = line.split("**", 2)[-1].split(":**", 1)[-1]
                j = i + 1
                while j < len(lines):
                    nxt = lines[j].strip()
                    if not nxt or nxt.startswith("**") or nxt.startswith("---") \
                            or nxt.startswith("#"):
                        break
                    val += " " + nxt
                    j += 1
                current[key] = _clean(val)
    flush()
    return tracks


def _norm(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def load_all_series_meta() -> dict[str, dict[str, dict]]:
    """Return {series_name: {normalized_track_name: meta}} across all series plans."""
    out: dict[str, dict[str, dict]] = {}
    for plan in config.SERIES_PLANS:
        out[plan.parent.name] = parse_series_plan(plan)
    return out


def creative_meta_for(series: str, track: str,
                      all_meta: dict[str, dict[str, dict]]) -> dict:
    """Look up a track's creative metadata by series + name (normalized match)."""
    series_meta = all_meta.get(series, {})
    return series_meta.get(_norm(track), {})
