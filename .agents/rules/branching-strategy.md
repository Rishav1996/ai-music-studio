# Git Branching & Contribution Strategy

> **Authoritative Workspace Rule**
> Applies to: All contributors and AI agents operating in `AI Music Studio`.

---

## 1. Branch Architecture

| Branch | Role | Permitted Activities |
|---|---|---|
| **`main`** | Public Source of Truth | Certified published volumes, open-source engines (`_tools/`), agent skills (`.agents/`), QA checks, and documentation. |
| **Feature / Fix PR Branches** | Open-Source Contributions | Bug fixes, new 3D point-cloud sculptures, HyperFrames shaders, QA/CLI improvements, and documentation updates — merged into `main` via Pull Request after CI passes. |

---

## 2. Contribution & Release Gates

1. **Zero Secrets & Zero Hardcoded Paths:** Never commit `.env`, OAuth client secrets (`*client_secret*.json`), cached tokens (`youtube_token.json`), binary audio/video files (`*.mp3`, `*.wav`, `*.mp4`), or machine-specific absolute paths.
2. **Skill-First Discipline:** Follow [`.agents/rules/skill-first-gate.md`](skill-first-gate.md) for all studio pipeline changes.
3. **Automated Verification Before Merge:** All changes to `_tools/` or published volume metadata must pass GitHub Actions CI (`python -m compileall -q -x "(\.venv|node_modules)" _tools`, secret/path guard, JSON schema checks, and relative Markdown link checks), `_tools/qa/audit_volume.py` for volume releases, and `_tools/qa/audit_medium_article.py` for Medium articles.
4. **Changelog Discipline:** Record all notable changes under `CHANGELOG.md` following [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
