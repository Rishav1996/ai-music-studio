---
name: youtube-uploader
description: End-to-end YouTube Data API v3 workflow for auditing @algorythmchronicles, validating Vol 3/Vol 4 metadata parity, running --dry-run checks, and uploading 1080p60 videos + 4K thumbnails to separate Volume playlists with resumable exponential backoff.
---

# YouTube Uploader Workflow (`youtube-uploader`)

## Pipeline Position & Handoff
- **Phase:** `Phase 7B` (Pre-Flight `--dry-run` & 8-Pillar Sanity Gate) → `Phase 8` (Live Resumable YouTube Deployment)
- **Entry Gate:** `Phase 7A` `YOUTUBE_METADATA.md` complete + `_tools/qa/audit_volume.py` `100% PASS` + `upload_youtube.py --dry-run` `PASS`
- **Exit Gate:** All volume tracks uploaded with 4K thumbnails into a **separate** `Statistics | Vol N - <Title>` playlist, live URLs written into each `YOUTUBE_METADATA.md`, and live channel verified via `audit_channel.py --summary`
- **Next Phase Handoff:** `Phase 9A` [`point-cloud-cover-artist`](../point-cloud-cover-artist/SKILL.md) (Volume Article Banner) → `Phase 9B` [`article-writer`](../article-writer/SKILL.md)

Production runbook for auditing the **Algorhythm Chronicles (`@algorythmchronicles`)** channel and pushing track releases via YouTube Data API v3 (`_tools/youtube/`).

---

## 1. Credential Hygiene (Mandatory)

- **Read-only audit (`GOOGLE_CLOUD_API`):** Stored in `.env` (`AIza...`). Never print secret values.
- **Write/upload OAuth 2.0:** Stored in `_tools/youtube/client_secret*.json` and cached in `_tools/youtube/youtube_token.json`.
- **Always verify `.gitignore`** protects `*client_secret*.json`, `_tools/youtube/youtube_token.json`, and `*_oauth*.json` before staging or committing anything.
- **OAuth Consent Screen:** While in Testing mode, ensure the channel owner account is added under **Google Cloud Console → Audience → Test users**. Note that **Advanced Protection Program (APP)** blocks unverified desktop OAuth apps (`Error 400: policy_enforced`).

---

## 2. Step-by-Step Release Pipeline

### Step 1 — Audit Live Channel State (Read-Only)
```bat
cmd /c "python _tools\youtube\audit_channel.py --summary"
```
Confirm existing Volume playlists and verify the target Volume playlist is **separate** from previous volumes (e.g. `Statistics | Vol 4 - The Bayesian Mind`, never Vol 3 `PLRUVgOZPsbf8`).

### Step 2 — Verify `YOUTUBE_METADATA.md` Parity
Each track's `YOUTUBE_METADATA.md` must match the live channel standard documented in `_tools/youtube/YOUTUBE_CHANNEL_FORMAT_AUDIT.md`:
- **Title (`<= 100` chars):** `[Track Name] – [Subject & Concept] (Official [Genre])`
- **Category & Locale:** `categoryId="10"` (Music), `defaultLanguage="en-IN"`, `defaultAudioLanguage="en-IN"`, `madeForKids=False`, `license="youtube"`.
- **Description:** `🚀` hook → narrative/math paragraph → `⏱️ TIMESTAMPS:` → `🎵` real Flow Music URL (zero placeholders) → `🛠️ CREDITS & PRODUCTION:` → `© 2026 Rishav Saigal...` → `15` CamelCase `#Hashtags` (`0` `<` or `>` characters).
- **Tags (`<= 500` effective chars):** 20 channel defaults + 17 track CamelCase tags ending with `AIMusic`, `FlowMusic`, `AlgorhythmChronicles`, `<VolumeTag>`, `RishavSaigal`.
- **Thumbnail:** `3840x2160` 16:9 4K monochrome PNG (`<= 2 MB`).

### Step 3 — Mandatory `--dry-run` Validation
Always validate before pushing live:
```bat
cmd /c "python _tools\youtube\upload_youtube.py --track-dir ""The Statistics Series\Vol 4 - The Bayesian Mind\01 - What the Minister Didn't Publish"" --playlist-title ""Statistics | Vol 4 - The Bayesian Mind"" --privacy unlisted --chunk-mb 8 --dry-run"
```

### Step 4 — Live Resumable Upload
- Use `python -u` (unbuffered) so OAuth links and upload `%` flush immediately.
- Useful flags from Google's official Uploading a Video guide:
  - `--chunk-mb 8` (exact multiple of `0.25` MB / `256 KB`; use `1`–`2` on unstable links)
  - `--privacy unlisted` (recommended for Studio preview before switching to `public`)
  - `--no-notify` (sets `notifySubscribers=False` during batch/staging uploads)
  - `--publish-at "YYYY-MM-DDThh:mm:ssZ"` (requires `--privacy private`)
  - `--synthetic-media` (sets `status.containsSyntheticMedia=True`)

```bat
cmd /c "python -u _tools\youtube\upload_youtube.py --track-dir ""The Statistics Series\Vol 4 - The Bayesian Mind\01 - What the Minister Didn't Publish"" --playlist-title ""Statistics | Vol 4 - The Bayesian Mind"" --privacy unlisted"
```

---

## 3. Quota Budget Reference

Default YouTube Data API v3 quota is **`10,000` units/day**:
- `videos.insert` = `1,600` · `thumbnails.set` = `50` · `playlists.insert` = `50` · `playlistItems.insert` = `50`
- Budget **`~1,750` units per full track release** (~5 full track uploads/day).
