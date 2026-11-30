---
name: analytics-planner
description: Guide for running the _tools/analytics/ Python pipeline to ingest YouTube Studio CSV exports, analyze track performance against creative metadata (SERIES_PLAN.md), and generate data-driven lyrics briefs.
---

# Channel Performance Analytics & Content Planning Framework (analytics-planner)

## Pipeline Position & Handoff
- **Phase:** `Phase 0` *(Optional Pre-Production)*
- **Entry Gate:** YouTube Studio CSV exports placed in `_tools/analytics/exports/`
- **Exit Gate:** Data-driven creative brief generated in `_tools/analytics/reports/`
- **Next Phase Handoff:** `Phase 1` → [`lyrics-creator`](../lyrics-creator/SKILL.md)

This skill documents the execution workflow for the Python-based analytics toolkit (`_tools/analytics/`) used to analyze YouTube Studio performance data and inform future track songwriting.

## 1. Setup & Environment
- **Path**: `_tools/analytics/`
- **Venv/Tool**: `uv` (managed Python environment)
- **Key Dependencies**: `pandas`

## 2. Execution Workflow

### Step 1: Ingest YouTube Studio CSVs
1. Go to YouTube Studio -> Analytics -> Advanced mode.
2. Export per-video performance metrics and traffic source breakdown CSVs.
3. Place exported CSV files into `_tools/analytics/exports/`.
4. Run the ingestion script:
   ```bash
   cd _tools\analytics
   uv run python import_csv.py
   ```
   *Outputs*: `raw/<date>/videos.csv`, `raw/<date>/traffic_sources.json`, `raw/<date>/manifest.json`.

### Step 2: Correlate Performance Metrics
Run the analysis script to match YouTube video metrics against `STATUS.md` and `SERIES_PLAN.md` creative parameters (genre blend, emotional arc, topics):
```bash
uv run python analyze.py
```
*Outputs*: 
- `reports/<date>_analytics.md` (Human-readable performance analysis report)
- `reports/<date>_findings.json` (Machine-readable top/bottom performers, winning genres)

### Step 3: Generate Ranked Content Plan & Lyrics Brief
Run the planner script to re-rank unreleased tracks by audience performance data and produce a structured brief:
```bash
uv run python plan.py
```
*Outputs*:
- `reports/<date>_content_plan.md` (Ranked queue of upcoming series tracks)
- `reports/<date>_lyrics_brief.md` (Target genre blend, emotional arc, and pedagogical requirements for the next track)
