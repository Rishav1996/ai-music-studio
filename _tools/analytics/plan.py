"""Turn analytics findings into a content plan + a lyrics brief.

Reads the latest ``reports/<date>_findings.json`` (from analyze.py) plus the SERIES_PLAN
creative metadata, then writes:
  * ``reports/<date>_content_plan.md`` — planned (unreleased) tracks re-ranked by how
    well their genre blend matches the genres that are currently over-performing.
  * ``reports/<date>_lyrics_brief.md``  — a structured brief for the single highest-fit
    next track, formatted to drop straight into the ``lyrics-creator`` skill (Phase 1).

It deliberately does **not** write final lyrics: authoring stays with the agent + skill,
and AGENTS.md rule 7 (explicit per-song consent) is preserved.

Run:  uv run python plan.py
"""

from __future__ import annotations

import io
import json
import sys
from datetime import date
from pathlib import Path

import config
import metadata
from analyze import GENRE_KEYWORDS, genres_of

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_PATH = (config.REPO_ROOT / ".agents" / "skills" / "lyrics-creator" / "SKILL.md")


def latest_findings() -> dict | None:
    if not config.REPORTS_DIR.exists():
        return None
    files = sorted(config.REPORTS_DIR.glob("*_findings.json"))
    if not files:
        return None
    return json.loads(files[-1].read_text(encoding="utf-8"))


def released_track_names() -> set[str]:
    """Normalized names of tracks already released (from STATUS.md)."""
    return {metadata._norm(r["track"]) for r in metadata.parse_status().values()
            if r.get("track")}


def genre_fit_score(blend: str, genre_perf: dict[str, float]) -> float:
    """Mean performance score of the genre elements present in this blend.

    Falls back to 0 when a track shares no genre element with released data.
    """
    gs = genres_of(blend)
    scores = [genre_perf[g] for g in gs if g in genre_perf]
    return round(sum(scores) / len(scores), 2) if scores else 0.0


def rank_planned_tracks(findings: dict, limit: int = 15) -> list[dict]:
    genre_perf = findings.get("genre_performance", {})
    released = released_track_names()
    all_meta = metadata.load_all_series_meta()

    candidates: list[dict] = []
    for series, tracks in all_meta.items():
        for norm_name, meta in tracks.items():
            if norm_name in released:
                continue  # already out
            blend = meta.get("genre_blend", "")
            candidates.append({
                "series": series,
                "track": meta.get("track", ""),
                "inventor": meta.get("inventor", ""),
                "concept": meta.get("concept", ""),
                "genre_blend": blend,
                "emotional_arc": meta.get("emotional_arc", ""),
                "real_life_scenario": meta.get("real_life_scenario", ""),
                "matched_genres": genres_of(blend),
                "fit_score": genre_fit_score(blend, genre_perf),
            })
    candidates.sort(key=lambda c: c["fit_score"], reverse=True)
    return candidates[:limit]


def write_content_plan(findings: dict, ranked: list[dict]) -> Path:
    genre_perf = findings.get("genre_performance", {})
    top_genres = sorted(genre_perf.items(), key=lambda kv: kv[1], reverse=True)[:5]
    rank_metric = findings.get("rank_metric") or "(none)"

    lines = ["# Algorhythm Chronicles — Data-Driven Content Plan",
             f"> Generated {date.today().isoformat()} · ranking metric: "
             f"**{rank_metric}** · mode: {findings.get('mode','?')}\n"]

    if not genre_perf:
        lines.append("> ⚠️ **No performance signal yet.** This ranking is a neutral "
                     "placeholder until the exported CSV provides retention data. "
                     "Export from YouTube Studio, run `import_csv.py`, then re-run.\n")

    lines.append("## Winning genre elements (emulate these)")
    if top_genres:
        for g, v in top_genres:
            lines.append(f"- **{g}** — avg {rank_metric} {v:.2f}")
    else:
        lines.append("- _pending data_")
    lines.append("")

    lines.append("## Next tracks to produce (ranked by genre fit)")
    lines.append("| Rank | Track | Series | Fit | Matched genres |")
    lines.append("|---|---|---|---|---|")
    for i, c in enumerate(ranked, 1):
        mg = ", ".join(c["matched_genres"]) or "—"
        lines.append(f"| {i} | {c['track']} | {c['series'].replace('The ','')} "
                     f"| {c['fit_score']:.2f} | {mg} |")
    lines.append("")
    lines.append("_Fit = mean performance of the genre elements this track's blend "
                 "shares with your released catalogue. Ties keep SERIES_PLAN order; "
                 "editorial judgement still applies on top of the ranking._")

    path = config.REPORTS_DIR / f"{date.today().isoformat()}_content_plan.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def write_lyrics_brief(findings: dict, ranked: list[dict]) -> Path | None:
    if not ranked:
        return None
    pick = ranked[0]
    genre_perf = findings.get("genre_performance", {})
    top_genres = [g for g, _ in sorted(genre_perf.items(),
                                       key=lambda kv: kv[1], reverse=True)[:3]]
    weak_genres = [g for g, _ in sorted(genre_perf.items(),
                                        key=lambda kv: kv[1])[:2]]
    traffic = findings.get("traffic", {})
    top_track = (findings.get("top_tracks") or [{}])[0]

    lean = ", ".join(g for g in pick["matched_genres"] if g in top_genres) \
        or ", ".join(top_genres) or "the track's native genre blend"

    lines = [
        f"# Lyrics Brief — \"{pick['track']}\"",
        f"> Data-informed brief for the **`lyrics-creator`** skill (Phase 1). "
        f"Generated {date.today().isoformat()}. "
        f"This is guidance for the agent — not final lyrics.\n",
        "## Target track",
        f"- **Track:** {pick['track']}",
        f"- **Series:** {pick['series']}",
        f"- **Inventor:** {pick['inventor']}",
        f"- **Concept:** {pick['concept']}",
        f"- **Planned genre blend:** {pick['genre_blend']}",
        f"- **Emotional arc:** {pick['emotional_arc']}",
        f"- **Real-life scenario:** {pick['real_life_scenario']}\n",
        "## What the data says to do",
        f"- **Lean into:** {lean}. These genre elements currently hold the highest "
        f"{findings.get('rank_metric','retention')} in the released catalogue.",
    ]
    if weak_genres:
        lines.append(f"- **Go lighter on:** {', '.join(weak_genres)} — currently the "
                     "weakest-retaining elements; keep such sections short/transitional.")
    if top_track:
        lines.append(f"- **Emulate the structure of:** \"{top_track.get('track','')}\" "
                     f"({top_track.get('genre_blend','')}) — the current best performer. "
                     "Match its hook cadence and chorus payoff timing.")
    if traffic:
        top_src = max(traffic.items(), key=lambda kv: kv[1])[0]
        lines.append(f"- **Discovery surface:** most views come via **{top_src}** — "
                     "front-load a strong, search/browse-friendly title concept and make "
                     "the first 15 seconds (intro + first hook) immediately gripping.")
    lines += [
        "",
        "## Writing checklist (from the lyrics-creator skill)",
        "- Draw story beats **only** from the Verified Biography + Fact Corrections in "
        f"the {pick['series']} SERIES_PLAN. No invented history.",
        "- First-person perspective; align narrative to the emotional arc above.",
        "- Syllable-match parallel lines; use slant/internal rhyme; open-vowel chorus "
        "endings for singability.",
        "- Formula-to-flow: translate the concept step-by-step with analogies and active "
        "verbs — no formal notation.",
        "- Tag for Flow Music: `[Intro]`, `[Verse]`, `[Pre-Chorus]`, `[Chorus: style]`, "
        "`[Bridge]`, `[Outro]`, vocal guides in `(parentheses)`.",
        "",
        f"> Full skill: `{SKILL_PATH.relative_to(config.REPO_ROOT)}` — read it in full "
        "before writing. Confirm with the user before generating the actual song "
        "(AGENTS.md rule 7).",
    ]
    path = config.REPORTS_DIR / f"{date.today().isoformat()}_lyrics_brief.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def main() -> int:
    findings = latest_findings()
    if findings is None:
        print("[plan] No findings found. Run analyze.py first.")
        return 1
    config.REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    ranked = rank_planned_tracks(findings)
    cp = write_content_plan(findings, ranked)
    lb = write_lyrics_brief(findings, ranked)
    print(f"[plan] wrote {cp.relative_to(config.HERE)}")
    if lb:
        print(f"[plan] wrote {lb.relative_to(config.HERE)}  (next track: "
              f"{ranked[0]['track']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
