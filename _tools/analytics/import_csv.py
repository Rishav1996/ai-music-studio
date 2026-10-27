"""Import YouTube Studio CSV exports (no OAuth) into the analytics pipeline.

This is the Advanced-Protection-proof path. Instead of calling the API, it reads the
CSVs you export from YouTube Studio and produces the same ``raw/<date>/`` artifacts that
``analyze.py`` consumes — so ``analyze.py`` and ``plan.py`` then run unchanged.

How to get the CSVs (once per refresh):
  1. studio.youtube.com -> Analytics -> tab "Advanced mode" (top-right).
  2. Set the date range to "Since published" (or Lifetime).
  3. On the default per-video view (rows = individual videos), click the download /
     export icon -> "Comma-separated values (.csv)". You get a ZIP; unzip it.
     Use the file whose rows are videos (usually "Table data.csv").
  4. (Optional but recommended) Switch the primary dimension to "Traffic source",
     export again, and keep that "Table data.csv" too.
  5. Drop all the CSVs into  _tools/analytics/exports/  and run this script.

The importer is tolerant about column names (YouTube changes them); it matches on
lowercased header substrings.

Run:  uv run python import_csv.py            # reads ./exports/
      uv run python import_csv.py <folder>   # or a folder you point it at
"""

from __future__ import annotations

import io
import json
import sys
from datetime import date, datetime
from pathlib import Path

import pandas as pd

import config
import metadata

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

EXPORTS_DIR = config.EXPORTS_DIR
VIDEO_ID_LEN = 11


# --- column matching -------------------------------------------------------------
def _find_col(cols: list[str], *needles: str) -> str | None:
    """Return the first column whose lowercased name contains all needles."""
    for c in cols:
        lc = c.lower()
        if all(n in lc for n in needles):
            return c
    return None


def _to_seconds(val) -> float | None:
    """Parse '0:47' / '1:03:22' / '47' / 47.0 into seconds."""
    if val is None or (isinstance(val, float) and pd.isna(val)):
        return None
    s = str(val).strip()
    if not s:
        return None
    if ":" in s:
        parts = [float(p) for p in s.split(":")]
        sec = 0.0
        for p in parts:
            sec = sec * 60 + p
        return sec
    try:
        return float(s)
    except ValueError:
        return None


def _num(val) -> float | None:
    if val is None or (isinstance(val, float) and pd.isna(val)):
        return None
    s = str(val).replace(",", "").replace("%", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


# --- CSV classification ----------------------------------------------------------
def _looks_like_video_id(x) -> bool:
    s = str(x).strip()
    return len(s) == VIDEO_ID_LEN and all(
        c.isalnum() or c in "-_" for c in s)


def _col(cols: list[str], exact: tuple[str, ...] = (),
         contains: tuple[tuple[str, ...], ...] = ()) -> str | None:
    """Resolve a column: exact (case-insensitive) name first, then substring sets."""
    low = {c.lower().strip(): c for c in cols}
    for name in exact:
        if name.lower() in low:
            return low[name.lower()]
    for needles in contains:
        hit = _find_col(cols, *needles)
        if hit:
            return hit
    return None


def _id_column(df: pd.DataFrame) -> tuple[str, int]:
    """Return the column holding the most video IDs, and that count."""
    best, best_hits = None, 0
    for c in df.columns:
        hits = int(df[c].map(_looks_like_video_id).sum())
        if hits > best_hits:
            best, best_hits = c, hits
    return best, best_hits


def find_video_table(csv_paths: list[Path]) -> pd.DataFrame | None:
    """Return the aggregated per-video table.

    Several CSVs may contain video IDs (e.g. YouTube exports both a per-day
    "Chart data.csv" and an aggregated "Table data.csv"). Pick the richest one:
    it has a real "Views" column and one row per video.
    """
    candidates = []
    for p in csv_paths:
        try:
            df = pd.read_csv(p)
        except Exception:  # noqa: BLE001
            continue
        if df.empty:
            continue
        id_col, hits = _id_column(df)
        if not id_col or hits < 1:
            continue
        has_views = _col(list(df.columns), exact=("Views",)) is not None
        # Richness score: real Views column dominates, then column count.
        score = (1000 if has_views else 0) + len(df.columns)
        candidates.append((score, p, df, id_col))

    if not candidates:
        return None
    _, p, df, id_col = max(candidates, key=lambda t: t[0])
    df = df[df[id_col].map(_looks_like_video_id)].copy()
    df.rename(columns={id_col: "_video_id"}, inplace=True)
    df.drop_duplicates(subset="_video_id", keep="first", inplace=True)
    print(f"  video table: {p.name} ({len(df)} unique videos)")
    return df


def find_traffic_table(csv_paths: list[Path]) -> pd.DataFrame | None:
    """Return a traffic-source table (has a 'Traffic source' column + Views)."""
    for p in csv_paths:
        try:
            df = pd.read_csv(p)
        except Exception:  # noqa: BLE001
            continue
        src_col = _find_col(list(df.columns), "traffic")
        views_col = _col(list(df.columns), exact=("Views",))
        if src_col and views_col:
            out = df[[src_col, views_col]].rename(
                columns={src_col: "source", views_col: "views"})
            out = out[out["source"].astype(str).str.strip().str.lower() != "total"]
            print(f"  traffic table: {p.name} ({len(out)} sources)")
            return out
    return None


# --- assembly --------------------------------------------------------------------
def build_rows(vdf: pd.DataFrame) -> list[dict]:
    status_map = metadata.parse_status()
    all_meta = metadata.load_all_series_meta()
    cols = list(vdf.columns)

    # Exact YouTube Studio column names first, with tolerant fallbacks.
    c_views = _col(cols, exact=("Views",), contains=(("engaged", "views"),))
    c_watch = _col(cols, exact=("Watch time (hours)",), contains=(("watch", "hour"),))
    c_avgdur = _col(cols, exact=("Average view duration",),
                    contains=(("average", "duration"),))
    c_avgpct = _col(cols, exact=("Average percentage viewed (%)",
                                 "Average percentage viewed"),
                    contains=(("average", "percentage"),))
    c_stayed = _col(cols, exact=("Stayed to watch (%)",))
    c_subs = _col(cols, exact=("Subscribers gained",),
                  contains=(("subscribers", "gained"),)) or _col(
                      cols, exact=("Subscribers",))
    c_likes = _col(cols, exact=("Likes",))
    c_comments = _col(cols, exact=("Comments added", "Comments"))
    c_shares = _col(cols, exact=("Shares",))
    c_impr = _col(cols, exact=("Impressions",))
    c_ctr = _col(cols, exact=("Impressions click-through rate (%)",),
                 contains=(("click-through",),))
    c_dur = _col(cols, exact=("Duration",))
    c_title = _col(cols, exact=("Video title",), contains=(("video", "title"),))

    rows = []
    for _, r in vdf.iterrows():
        vid = str(r["_video_id"]).strip()
        rec = status_map.get(vid, {})
        cmeta = metadata.creative_meta_for(rec.get("series", ""),
                                           rec.get("track", ""), all_meta)
        views = _num(r.get(c_views)) if c_views else None
        watch_hours = _num(r.get(c_watch)) if c_watch else None
        published = rec.get("release_date")
        days_live = None
        if published:
            try:
                pub = datetime.fromisoformat(published).date()
                days_live = max((date.today() - pub).days, 1)
            except ValueError:
                pass

        def _int(col):
            v = _num(r.get(col)) if col else None
            return int(v) if v is not None else None

        rows.append({
            "video_id": vid,
            "series": rec.get("series", ""),
            "volume": rec.get("volume", ""),
            "track_no": rec.get("track_no", ""),
            "track": rec.get("track", ""),
            "title": (r.get(c_title) if c_title else "") or "",
            "published_at": published,
            "days_live": days_live,
            "views": int(views) if views is not None else None,
            "likes": _int(c_likes),
            "comments": _int(c_comments),
            "shares": _int(c_shares),
            "impressions": _int(c_impr),
            "impressions_ctr_pct": _num(r.get(c_ctr)) if c_ctr else None,
            "duration_s": _num(r.get(c_dur)) if c_dur else None,
            "views_per_day": (round(views / days_live, 2)
                              if views is not None and days_live else None),
            "est_minutes_watched": (round(watch_hours * 60, 1)
                                    if watch_hours is not None else None),
            "avg_view_duration_s": _to_seconds(r.get(c_avgdur)) if c_avgdur else None,
            "avg_view_pct": _num(r.get(c_avgpct)) if c_avgpct else None,
            "stayed_to_watch_pct": _num(r.get(c_stayed)) if c_stayed else None,
            "subscribers_gained": _int(c_subs),
            "inventor": cmeta.get("inventor", ""),
            "concept": cmeta.get("concept", ""),
            "genre_blend": cmeta.get("genre_blend", ""),
            "emotional_arc": cmeta.get("emotional_arc", ""),
            "youtube_url": rec.get("youtube_url", ""),
        })
    return rows


def main() -> int:
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else EXPORTS_DIR
    if not src.exists():
        src.mkdir(parents=True, exist_ok=True)
        print(f"[import] Created {src.relative_to(config.HERE)}/. Drop your YouTube "
              "Studio CSV exports there and re-run. See README / this file's docstring.")
        return 1

    csv_paths = sorted(src.rglob("*.csv"))
    if not csv_paths:
        print(f"[import] No CSVs found in {src}. Export from YouTube Studio "
              "(Advanced mode -> download CSV) and drop them in, then re-run.")
        return 1

    print(f"[import] scanning {len(csv_paths)} CSV file(s) in {src}")
    vdf = find_video_table(csv_paths)
    if vdf is None:
        print("[import] Could not find a per-video table (a CSV whose rows are "
              "11-char video IDs). Make sure you exported the per-video view.")
        return 1

    rows = build_rows(vdf)
    matched = [r for r in rows if r["track"]]
    print(f"[import] {len(rows)} videos parsed, {len(matched)} matched to tracks "
          "in STATUS.md")

    out_dir = config.RAW_DIR / date.today().isoformat()
    out_dir.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows)
    df.to_csv(out_dir / "videos.csv", index=False, encoding="utf-8")
    print(f"  wrote {(out_dir / 'videos.csv').relative_to(config.HERE)}")

    traffic = find_traffic_table(csv_paths)
    if traffic is not None:
        payload = {
            "columnHeaders": [{"name": "insightTrafficSourceType"},
                              {"name": "views"}],
            "rows": [[str(s), int(_num(v) or 0)]
                     for s, v in zip(traffic["source"], traffic["views"])],
        }
        (out_dir / "traffic_sources.json").write_text(
            json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"  wrote {(out_dir / 'traffic_sources.json').relative_to(config.HERE)}")

    (out_dir / "manifest.json").write_text(json.dumps({
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "mode": "CSV", "channel_id": None,
        "video_count": len(df),
        "analytics_available": bool(df["avg_view_pct"].notna().any()),
        "source_files": [p.name for p in csv_paths],
    }, indent=2), encoding="utf-8")
    print("[import] done (CSV). Now run:  uv run python analyze.py  &&  "
          "uv run python plan.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
