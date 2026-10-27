"""Turn the latest imported CSV data into insights.

Reads the most recent ``raw/<date>/`` produced by ``import_csv.py`` and writes:
  * ``reports/<date>_analytics.md``  — human-readable channel report
  * ``reports/<date>_findings.json`` — machine-readable summary consumed by plan.py

Everything degrades gracefully: if a metric is missing from the export it is flagged as
"insufficient data" rather than invented.

Run:  uv run python analyze.py
"""

from __future__ import annotations

import io
import json
import sys
from datetime import date
from pathlib import Path

import pandas as pd

import config

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Canonical genre keywords we scan for inside each track's "genre_blend" string.
GENRE_KEYWORDS = [
    "Metal", "Rock", "Blues", "Folk", "Orchestral", "Electronic", "Pop",
    "Ballad", "Hip-Hop", "Rap", "Gothic", "Baroque", "Ambient", "Cinematic",
    "Choir", "Strings", "Synth", "Industrial", "Jazz", "Country", "Punk",
    "Classical", "Acoustic", "Symphonic", "Trap", "Lo-fi",
]


def latest_raw_dir() -> Path | None:
    if not config.RAW_DIR.exists():
        return None
    dirs = sorted(p for p in config.RAW_DIR.iterdir() if p.is_dir())
    return dirs[-1] if dirs else None


def _load_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def genres_of(blend: str) -> list[str]:
    if not isinstance(blend, str):
        return []
    return [g for g in GENRE_KEYWORDS if g.lower() in blend.lower()]


def _fmt(v, nd=1):
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return "—"
    if isinstance(v, float):
        return f"{v:.{nd}f}"
    return str(v)


def build_report(raw_dir: Path) -> tuple[str, dict]:
    manifest = _load_json(raw_dir / "manifest.json") or {}
    mode = manifest.get("mode", "?")
    has_analytics = bool(manifest.get("analytics_available"))
    df = pd.read_csv(raw_dir / "videos.csv")

    channel = _load_json(raw_dir / "channel.json")
    traffic = _load_json(raw_dir / "traffic_sources.json")

    # Which performance metric can we rank on?
    if has_analytics and df["avg_view_pct"].notna().any():
        rank_metric, rank_label = "avg_view_pct", "Avg view %"
    elif df["views_per_day"].notna().any():
        rank_metric, rank_label = "views_per_day", "Views/day"
    elif df["views"].notna().any():
        rank_metric, rank_label = "views", "Views"
    else:
        rank_metric, rank_label = None, None

    lines: list[str] = []
    lines.append("# Algorhythm Chronicles — Analytics Report")
    lines.append(f"> Generated {date.today().isoformat()} · data mode: **{mode}** · "
                 f"{len(df)} released video(s)\n")

    # --- Channel snapshot ---
    lines.append("## Channel snapshot")
    if channel and channel.get("items"):
        s = channel["items"][0].get("statistics", {})
        snip = channel["items"][0].get("snippet", {})
        lines.append(f"- **Channel:** {snip.get('title','?')}")
        lines.append(f"- **Subscribers:** {s.get('subscriberCount','?')}")
        lines.append(f"- **Total views:** {s.get('viewCount','?')}")
        lines.append(f"- **Videos:** {s.get('videoCount','?')}\n")
    else:
        total_views = int(df["views"].sum()) if df["views"].notna().any() else "—"
        lines.append(f"- **Total views (released tracks in export):** {total_views}")
        lines.append("- _Channel-level totals (subscribers, lifetime views) aren't in "
                     "the per-video export._\n")

    # --- Per-video table ---
    lines.append("## Per-video performance")
    cols = ["track", "views", "views_per_day", "avg_view_pct",
            "avg_view_duration_s", "duration_s", "subscribers_gained"]
    header = "| Track | Views | Views/day | Avg view % | Avg dur (s) | Length (s) | Subs |"
    lines.append(header)
    lines.append("|" + "---|" * 7)
    sort_df = df.sort_values(rank_metric, ascending=False) if rank_metric else df
    for _, r in sort_df.iterrows():
        lines.append("| " + " | ".join([
            str(r["track"]), _fmt(r.get("views"), 0), _fmt(r.get("views_per_day")),
            _fmt(r.get("avg_view_pct")), _fmt(r.get("avg_view_duration_s"), 0),
            _fmt(r.get("duration_s"), 0), _fmt(r.get("subscribers_gained"), 0),
        ]) + " |")
    lines.append("")

    findings: dict = {
        "mode": mode, "rank_metric": rank_metric,
        "genre_performance": {}, "top_tracks": [], "bottom_tracks": [],
        "traffic": {}, "notes": [],
    }

    # --- Genre performance ---
    lines.append("## Genre-blend performance")
    if rank_metric:
        genre_rows: dict[str, list[float]] = {}
        for _, r in df.iterrows():
            val = r.get(rank_metric)
            if val is None or pd.isna(val):
                continue
            for g in genres_of(r.get("genre_blend", "")):
                genre_rows.setdefault(g, []).append(float(val))
        if genre_rows:
            lines.append(f"Average **{rank_label}** by genre element "
                         "(only genres appearing in released tracks):\n")
            lines.append(f"| Genre element | Tracks | Avg {rank_label} |")
            lines.append("|---|---|---|")
            ranked = sorted(genre_rows.items(),
                            key=lambda kv: sum(kv[1]) / len(kv[1]), reverse=True)
            for g, vals in ranked:
                avg = sum(vals) / len(vals)
                findings["genre_performance"][g] = round(avg, 2)
                lines.append(f"| {g} | {len(vals)} | {avg:.2f} |")
            lines.append("")
        else:
            lines.append("_No rankable metric values yet._\n")
    else:
        lines.append("_Insufficient data — export the per-video CSV and run "
                     "import_csv.py first._\n")
        findings["notes"].append("no_metrics")

    # --- Top / bottom ---
    if rank_metric and df[rank_metric].notna().any():
        ranked_df = df.dropna(subset=[rank_metric]).sort_values(
            rank_metric, ascending=False)
        findings["top_tracks"] = ranked_df.head(3)[
            ["track", "genre_blend", rank_metric]].to_dict("records")
        findings["bottom_tracks"] = ranked_df.tail(3)[
            ["track", "genre_blend", rank_metric]].to_dict("records")
        lines.append("## Top performers")
        for r in findings["top_tracks"]:
            lines.append(f"- **{r['track']}** ({rank_label} {r[rank_metric]:.2f}) "
                         f"— {r['genre_blend']}")
        lines.append("\n## Weakest performers")
        for r in findings["bottom_tracks"]:
            lines.append(f"- **{r['track']}** ({rank_label} {r[rank_metric]:.2f}) "
                         f"— {r['genre_blend']}")
        lines.append("")

    # --- Traffic sources ---
    lines.append("## Traffic sources")
    if traffic and traffic.get("rows"):
        headers = [h["name"] for h in traffic["columnHeaders"]]
        tdf = pd.DataFrame(traffic["rows"], columns=headers)
        total = tdf["views"].sum() if "views" in tdf else 0
        lines.append("| Source | Views | Share |")
        lines.append("|---|---|---|")
        for _, r in tdf.sort_values("views", ascending=False).iterrows():
            share = (r["views"] / total * 100) if total else 0
            src = r.get("insightTrafficSourceType", "?")
            findings["traffic"][src] = round(share, 1)
            lines.append(f"| {src} | {int(r['views'])} | {share:.1f}% |")
        lines.append("")
    else:
        lines.append("_No traffic data — export the **Traffic source** view as CSV "
                     "and re-run import_csv.py._\n")

    # --- Findings narrative ---
    lines.append("## Key findings")
    narrative = derive_findings(findings, rank_label)
    for i, f in enumerate(narrative, 1):
        lines.append(f"{i}. {f}")
    findings["narrative"] = narrative
    lines.append("")

    return "\n".join(lines), findings


def derive_findings(findings: dict, rank_label: str | None) -> list[str]:
    out: list[str] = []
    gp = findings.get("genre_performance", {})
    if gp:
        best = max(gp.items(), key=lambda kv: kv[1])
        worst = min(gp.items(), key=lambda kv: kv[1])
        out.append(f"**{best[0]}**-flavoured tracks lead on {rank_label} "
                   f"({best[1]:.2f}); **{worst[0]}** trails ({worst[1]:.2f}). "
                   "Lean the next releases toward the stronger genre elements.")
    if findings.get("top_tracks"):
        t = findings["top_tracks"][0]
        out.append(f"Top track **{t['track']}** ({t['genre_blend']}) is the current "
                   "template to emulate for hook density and emotional arc.")
    tr = findings.get("traffic", {})
    if tr:
        top_src = max(tr.items(), key=lambda kv: kv[1])
        out.append(f"**{top_src[0]}** drives {top_src[1]:.0f}% of views — optimise "
                   "titles/thumbnails for that surface.")
    if not out:
        out.append("Not enough performance data yet to draw conclusions. Export the "
                   "per-video and Traffic-source CSVs from YouTube Studio (see README) "
                   "and re-run; this report will then fill in automatically.")
    return out


def main() -> int:
    raw_dir = latest_raw_dir()
    if raw_dir is None:
        print("[analyze] No raw data found. Run import_csv.py first.")
        return 1
    config.REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    report_md, findings = build_report(raw_dir)

    stamp = date.today().isoformat()
    md_path = config.REPORTS_DIR / f"{stamp}_analytics.md"
    json_path = config.REPORTS_DIR / f"{stamp}_findings.json"
    md_path.write_text(report_md, encoding="utf-8")
    json_path.write_text(json.dumps(findings, indent=2, ensure_ascii=False,
                                    default=str), encoding="utf-8")
    print(f"[analyze] wrote {md_path.relative_to(config.HERE)}")
    print(f"[analyze] wrote {json_path.relative_to(config.HERE)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
