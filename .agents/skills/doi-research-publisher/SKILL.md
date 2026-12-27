---
name: doi-research-publisher
description: >-
  Prepare GitHub repositories for permanent scholarly DOI minting via Zenodo,
  DataCite, OpenAIRE, and Google Scholar by authoring CITATION.cff (v1.2.0),
  conflict-free .zenodo.json metadata, and a reproducible research software
  dossier. Use when preparing an open-source release for Zenodo DOI archival,
  academic citation, or JOSS/arXiv software publication.
---

# DOI Research Software Publisher (`doi-research-publisher`)

> Grounded in **Citation File Format (`CITATION.cff` v1.2.0)**, **Zenodo GitHub Integration**, **DataCite DOI**, **OpenAIRE**, and **Google Scholar** software indexing best practices.

## Pipeline Position & Handoff

- **Phase:** Scholarly Software Archival & Research Citation Release (Post-Open-Source Release on `main`).
- **Entry Gate:** Clean public-ready open-source `main` branch with OSI-approved root `LICENSE`, verified CI (`verify_oss_release.py` / `.github/workflows/ci.yml`), and clean SemVer tag (`v1.0.0-oss` or `v1.0.0`).
- **Exit Gate:** Validated `CITATION.cff` (`v1.2.0`), conflict-free `.zenodo.json` (no duplicate `version` field), `docs/RESEARCH_DOI_APPLICATION.md` (abstract, statement of need, contributions, empirical validation, Zenodo minting runbook, BibTeX), and `README.md` Citation section ready for the minted Concept DOI badge.
- **Next Phase Handoff:** User flips repo **Public** → enables Zenodo webhook (`zenodo.org/account/settings/github/`) → publishes GitHub Release → pastes minted **Concept DOI** back into `README.md` and `CITATION.cff`.

---

## 1. Non-Negotiable Zenodo & DataCite Rules

1. **Avoid `CITATION.cff` vs. `.zenodo.json` Version Conflicts:**
   - GitHub natively renders `CITATION.cff` as its **"Cite this repository"** sidebar widget (APA + BibTeX), and Zenodo natively ingests `CITATION.cff`.
   - When shipping `.zenodo.json` alongside `CITATION.cff` for Zenodo-exclusive DataCite/OpenAIRE enrichment (`upload_type`, HTML `description`, `related_identifiers`), **NEVER put a `version` field in `.zenodo.json`** — let Zenodo automatically read the GitHub Release tag so versions never conflict or go stale.
2. **Resource Type Strictly `"software"`:**
   - Always set `"upload_type": "software"` in `.zenodo.json` (never `"other"` or `"dataset"`) so **Google Scholar** and **OpenAIRE** index the deposit inside scholarly software graphs.
3. **Concept DOI vs. Version DOI Discipline:**
   - Zenodo mints **two DOIs** on Release #1:
     - **Concept DOI** (umbrella DOI always resolving to the latest release) — **ALWAYS use the Concept DOI** in `README.md`, `CITATION.cff` (`doi:` field after first mint), Medium articles, and general papers so citation metrics aggregate cleanly.
     - **Version DOI** (immutable pointer to a specific release ZIP snapshot) — cite only when strict reproduction of one exact historical snapshot is required.
4. **Zero Pre-Reservation Pitfall:**
   - You **cannot** pre-reserve a Zenodo Concept DOI via `.zenodo.json` before the first GitHub Release triggers Zenodo's webhook.
   - Always follow the exact lifecycle:
     1. Commit `CITATION.cff` + `.zenodo.json` + `LICENSE` on `main`.
     2. Flip the GitHub repository to **Public** (Zenodo only archives public repos).
     3. Link GitHub at `https://zenodo.org/account/settings/github/` and toggle the repository **ON**.
     4. Publish a new GitHub Release (e.g., `v1.0.0-oss`) — Zenodo archives the release ZIP and mints both DOIs within minutes.
     5. Paste the minted **Concept DOI** (`10.5281/zenodo.XXXXXXX`) into `README.md` (DOI badge) and `CITATION.cff` (`doi:` field) for all future releases.
5. **Google Scholar & OpenAIRE Metadata Quality:**
   - **Title:** Software Name + Core Scientific/Engineering Purpose (never bare repo slug).
   - **Abstract (`description`):** 4-part structure — (1) 1–2 sentence core contribution, (2) bulleted architectural capabilities, (3) technical stack, (4) GitHub & demo links.
   - **Keywords:** Combine scientific/domain terms (`agentic-ai`, `generative-media`, `statistics-education`) with technical stack tags (`python`, `webgl2`, `moderngl`, `open-source-software`).
   - **License:** Exact SPDX identifier (`mit`) matching root `LICENSE`.
   - **Authors:** Full name (`Family, Given` in `.zenodo.json`, `family-names` / `given-names` in `CITATION.cff`), plus ORCID iD if available for automatic ORCID/OpenAIRE citation credit.
   - **Related Identifiers:** Link upstream GitHub repository (`isIdenticalTo` / `isSupplementTo`) and public audiovisual/documentation corpus (`isDocumentedBy`).

---

## 2. Verification Gate Before Release

- Parse `.zenodo.json` with Python `json.loads()` → assert `upload_type == "software"`, `license == "mit"`, `"version" not in data`, non-empty `creators`, `keywords`, `related_identifiers`.
- Validate `CITATION.cff` contains `cff-version: 1.2.0`, `message`, `title`, `authors`, `version`, `license`, `repository-code`, `abstract`, and `keywords`.
- Verify zero placeholder DOIs are presented as live links before Zenodo mints the real ID.
- In `.zenodo.json` `related_identifiers`, only use valid Zenodo InvenioRDM `resource_type` vocabulary IDs (`"video"`, `"audio"`, `"software"`, `"dataset"`, `"other"`) — never DataCite-only strings like `"audiovisual"`, which trigger Zenodo's `"A reference in your repository's metadata, such as a funder or award ID, was not recognized."` webhook error.
