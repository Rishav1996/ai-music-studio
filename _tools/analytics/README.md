# Algorhythm Chronicles — Analytics Toolkit (CSV-based)

Closes the loop on the release pipeline: take the **YouTube Studio analytics you export**,
correlate each video's performance with its track's creative metadata (genre blend,
concept, inventor — from the `SERIES_PLAN.md` files), and produce a **data-driven content
plan** plus a **lyrics brief** that feeds the `lyrics-creator` skill (AGENTS.md Phase 1).

The toolkit produces the *brief*, not the final lyrics — songwriting stays with the agent
+ skill, and per-song consent (AGENTS.md rule 7) is preserved.

> **Why CSV, not OAuth?** CSV export from YouTube Studio requires zero OAuth setup (important for accounts enrolled in Google's Advanced Protection Program or local offline analysis) while delivering the full per-video and traffic-source telemetry.

See [`.agents/skills/analytics-planner/SKILL.md`](../../.agents/skills/analytics-planner/SKILL.md) for the full Phase 0 workflow contract.

## Pipeline

```
YouTube Studio export  →  exports/*.csv
import_csv.py          →  raw/<date>/videos.csv (+ traffic_sources.json)   (raw data)
analyze.py             →  reports/<date>_analytics.md + _findings.json      (insights)
plan.py                →  reports/<date>_content_plan.md + _lyrics_brief.md (action)
```

- **`config.py`** — paths, channel handle, seed video→track map.
- **`metadata.py`** — parses `STATUS.md` (video→track) and every `SERIES_PLAN.md`
  (inventor/concept/genre blend/emotional arc). No project data is duplicated; it joins.
- **`import_csv.py`** — reads the exports, tolerant of YouTube's column-name changes.
- **`analyze.py` / `plan.py`** — insights + planning; identical regardless of catalogue size.

## Weekly workflow

**1. Export from YouTube Studio** (see the exact breakdown to grab below)
Drop every exported `.csv` into **`_tools/analytics/exports/`**.

**2. Run the three steps** (from `_tools/analytics/`):
```
uv run python import_csv.py
uv run python analyze.py
uv run python plan.py
```
If `uv run` ever stalls on a network sync, invoke your virtualenv Python directly (Windows: `.venv\Scripts\python.exe import_csv.py`; macOS/Linux: `.venv/bin/python import_csv.py`), or pass `uv run --offline`.

**3. Read the outputs** in `reports/` and hand the latest `_lyrics_brief.md` to the agent
for the next track.

## What to export (the breakdown)

From [studio.youtube.com](https://studio.youtube.com) → **Analytics** → **Advanced mode**
(top-right), date range **"Since published"**, then export each of these as
**Comma-separated values (.csv)** (unzip; keep the `Table data.csv` from each):

| # | In Advanced mode, set the primary dimension to… | Gives |
|---|---|---|
| 1 | **Video** (default per-video view) | Per-video: Views, Watch time (hours), Average view duration, Average percentage viewed, Impressions, Subscribers — **required** |
| 2 | **Traffic source** | Where views come from (Browse, Search, Suggested, External) — enables the traffic section |
| 3 | *(optional)* **Geography** / **Age & gender** | Audience context (not yet charted, safe to include) |

Only #1 is required; #2 is strongly recommended. The importer figures out which file is
which by its columns, so you can drop them all in together.

## Outputs

- **`raw/<date>/videos.csv`** — flattened per-video metrics joined to track/creative
  metadata. This is the raw data record. `manifest.json` notes the source files + date.
- **`reports/<date>_analytics.md`** — per-video table, genre-blend performance ranking,
  top/bottom performers, traffic sources, key findings.
- **`reports/<date>_content_plan.md`** — planned (unreleased) tracks re-ranked by how well
  their genre blend matches the currently over-performing genres.
- **`reports/<date>_lyrics_brief.md`** — a brief for the highest-fit next track: which
  genres to lean into / go light on, which released track to emulate, discovery-surface
  guidance, and the `lyrics-creator` writing checklist.

## Notes
- Every number in the reports is traceable to the CSV you exported — nothing is fetched or
  invented.
- The video→track mapping auto-discovers from `STATUS.md`, so new releases are picked up
  without editing `config.py`.
- With only a few released videos the genre-fit ranking is directional, not statistical;
  it sharpens as the catalogue grows.
- All reads of project files are read-only; no audio/video/image assets are touched.
