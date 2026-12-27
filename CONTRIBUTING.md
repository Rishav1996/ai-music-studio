# Contributing to AI Music Studio

Thank you for your interest in contributing to **AI Music Studio (*Algorhythm Chronicles*)**! All source code, rendering engines (`_tools/`), and agent skills (`.agents/`) are MIT-licensed and welcome community improvements.

---

## Ways to Contribute

- **3D Point-Cloud Sculptures & Shaders:** Add new deterministic `@njit` ModernGL sculptures in `_tools/videogen/` or procedural `gl_VertexID` WebGL2 shapes in `_tools/hyperframes/engine/`.
- **HyperFrames Composition Tooling:** Improve telemetry extraction, typography pacing, or cross-platform (macOS/Linux/Windows) render automation in `_tools/hyperframes/`.
- **QA & Automation:** Extend `_tools/qa/audit_volume.py`, `_tools/qa/audit_medium_article.py`, `_tools/youtube/`, or `_tools/analytics/` with stronger validation and tests.
- **Agent Skills & Documentation:** Refine prompts, examples, or portability in `.agents/skills/` and `README.md`, or propose new ideas in [GitHub Discussions](https://github.com/Rishav1996/ai-music-studio/discussions).

> **Note on Creative Catalog Assets:** Official lyrics (`LYRICS.md`), cover art, and published release metadata in `The Statistics Series/` represent published releases by Rishav Saigal and are governed by [`CONTENT_LICENSE.md`](CONTENT_LICENSE.md). Bug fixes for broken links or typos in documentation are welcome; do not modify published lyrics or artwork without opening an issue first.

---

## Pull Request Checklist

1. **Fork & Branch:** Create a descriptive feature or fix branch off `main` (e.g., `feat/add-lorenz-sculpture` or `fix/hyperframes-linux-path`).
2. **Keep Git Lightweight & Secret-Free:**
   - Never commit `.env`, API keys, OAuth client secrets (`*client_secret*.json`), cached tokens (`youtube_token.json`), or binary media (`*.mp3`, `*.wav`, `*.mp4`).
   - Never commit machine-specific absolute paths (always use repo-relative paths).
3. **Verify Locally Before Opening a PR:**
   ```bash
   python -m compileall -q -x "(\.venv|node_modules)" _tools
   python _tools/qa/audit_medium_article.py docs/MEDIUM_ARTICLE.md
   ```
   Confirm any modified JSON manifests parse cleanly and all relative Markdown links resolve.
4. **Update `CHANGELOG.md`:** Add a brief bullet under `## [Unreleased]` for notable features or fixes.
5. **Open a Pull Request:** Fill out the PR template describing what changed and how you tested it.
