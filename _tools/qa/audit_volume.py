"""
Reusable 8-Pillar Production Sanity-Check Auditor for AI Music Studio Volumes.

Runs programmatic checks across every numbered track folder (`NN - <Title>`) in a Volume:
  Pillar 1: Audio & Ground-Truth Lyric Alignment (`audio_timeline.json` vs `LYRICS.md`)
  Pillar 2: 30-Sculpture Storyboard & Zero Non-Chorus Repetition (`point_cloud_story_analysis.json`)
  Pillar 3: 1080p60 Master Video (`(Official Video 1080p60).mp4`)
  Pillar 4: Web 320kbps Distribution Copy (`[Web 320kbps].mp4` + `+faststart`)
  Pillar 5: 16-Frame QA Stills Pixel-Level Monochrome Integrity (`qa_frames_1m_v2/`)
  Pillar 6: 4K Binary Cover Art & Posters (`16x9 4K <= 2MB`, `1x1 Square`, `Vertical Fine Art`)
  Pillar 7: YouTube Metadata (`YOUTUBE_METADATA.md`) & `upload_youtube.py --dry-run`
  Pillar 8: Git & Secret Hygiene (zero `.mp4`, OAuth secrets, tokens, or `.env` tracked)

Usage:
  _tools\\videogen\\.venv\\Scripts\\python.exe _tools\\qa\\audit_volume.py \\
      --vol-dir "The Statistics Series\\Vol 4 - The Bayesian Mind" \\
      --playlist-title "Statistics | Vol 4 - The Bayesian Mind" \\
      --vol-tag TheBayesianMind
"""

import argparse
import importlib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parents[2]
KNOWN_VOL_TAGS = {
    "TheFoundation",
    "TheArchitectureOfError",
    "ThePatternSeekers",
    "TheBayesianMind",
}


def load_atlas_samplers(vol_dir: Path, atlas_module: str | None) -> tuple[str, dict]:
    sys.path.insert(0, str(REPO_ROOT / "_tools" / "videogen"))
    candidates = []
    if atlas_module:
        candidates.append(atlas_module)
    m = re.search(r"Vol\s*(\d+)", vol_dir.name, flags=re.I)
    if m:
        candidates.append(f"point_cloud_atlas_vol{m.group(1)}")
    candidates.extend(["point_cloud_atlas", "point_cloud_atlas_vol4"])

    for mod_name in candidates:
        try:
            mod = importlib.import_module(mod_name)
            samplers = getattr(mod, "SCULPTURE_SAMPLERS", None)
            if isinstance(samplers, dict) and samplers:
                return mod_name, samplers
        except Exception:
            continue
    return "none", {}


def parse_yt_md(meta_path: Path) -> tuple[str, str, list[str]]:
    raw = meta_path.read_text(encoding="utf-8")

    def grab(h: str) -> str:
        m = re.search(
            rf"##\s+{re.escape(h)}[^\n]*\n+```text\r?\n(.*?)\r?\n```",
            raw,
            flags=re.S,
        )
        if not m:
            raise ValueError(f"Missing ## {h} block")
        return m.group(1).strip()

    return (
        grab("VIDEO TITLE"),
        grab("VIDEO DESCRIPTION"),
        [t.strip() for t in grab("TAGS").split(",") if t.strip()],
    )


def ffprobe_json(path: Path) -> dict:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration,size,bit_rate:format_tags:stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,bit_rate,sample_rate,channels",
            "-of",
            "json",
            str(path),
        ],
        text=True,
    )
    return json.loads(out)


def check_moov_front(mp4_path: Path) -> bool:
    """Checks whether the MP4 'moov' atom appears before 'mdat' (+faststart)."""
    with open(mp4_path, "rb") as f:
        head = f.read(1024 * 1024)
    moov_pos = head.find(b"moov")
    mdat_pos = head.find(b"mdat")
    if moov_pos == -1:
        return False
    return mdat_pos == -1 or moov_pos < mdat_pos


def parse_timestamp_sec(ts: str) -> int:
    parts = ts.split(":")
    return int(parts[0]) * 60 + int(parts[1])


def discover_tracks(vol_dir: Path) -> list[tuple[int, str, str]]:
    tracks = []
    for entry in sorted(vol_dir.iterdir()):
        if not entry.is_dir():
            continue
        m = re.match(r"^(\d{2})\s*-\s*(.+)$", entry.name)
        if m:
            tracks.append((int(m.group(1)), entry.name, m.group(2).strip()))
    return sorted(tracks, key=lambda x: x[0])


def find_audio_master(tdir: Path, title: str) -> Path | None:
    for ext in (".wav", ".mp3", ".m4a"):
        candidate = tdir / f"{title}{ext}"
        if candidate.is_file():
            return candidate
    for ext in ("*.wav", "*.mp3"):
        found = sorted(tdir.glob(ext))
        if found:
            return found[0]
    return None


def audit_track(
    vol_dir: Path,
    num: int,
    folder: str,
    title: str,
    vol_label: str,
    playlist_title: str,
    vol_tag: str,
    excluded_tags: set[str],
    samplers: dict,
) -> dict:
    tdir = vol_dir / folder
    res = {
        "track": num,
        "folder": folder,
        "title": title,
        "checks": {},
        "warnings": [],
        "failures": [],
    }

    def record(cid: str, ok: bool, detail: str):
        res["checks"][cid] = {"pass": ok, "detail": detail}
        if not ok:
            res["failures"].append(f"{cid}: {detail}")

    # --- PILLAR 1: Audio & Ground-Truth Lyric Alignment ---
    audio_path = find_audio_master(tdir, title)
    audio_dur = 0.0
    if audio_path and audio_path.is_file():
        a_info = ffprobe_json(audio_path)
        audio_dur = float(a_info["format"]["duration"])
        record(
            "C1.1_audio_readable",
            audio_dur > 60.0,
            f"{audio_path.name}: {audio_dur:.2f}s ({audio_path.stat().st_size // 1024} KB)",
        )
    else:
        record("C1.1_audio_readable", False, "Missing master audio (.wav/.mp3)")

    tl_path = tdir / "audio_timeline.json"
    if tl_path.is_file():
        tl = json.loads(tl_path.read_text(encoding="utf-8"))
        segs = tl.get("segments", [])
        bad_halluc = [
            s["text"]
            for s in segs
            if not s.get("text", "").strip()
            or s["text"].strip().lower() == "music"
            or "he's gone, he's gone" in s["text"].lower()
            or "lost the limo" in s["text"].lower()
            or "outlives the mall" in s["text"].lower()
        ]
        record(
            "C1.2_zero_hallucinations",
            len(bad_halluc) == 0 and len(segs) >= 20,
            f"{len(segs)} segments, bad={len(bad_halluc)}",
        )

        mono_issues = []
        for i, s in enumerate(segs):
            if s["end"] <= s["start"]:
                mono_issues.append(f"seg{i+1} non-positive")
            if audio_dur > 0 and s["end"] > audio_dur + 0.25:
                mono_issues.append(f"seg{i+1} end {s['end']} > dur {audio_dur:.2f}")
            if i > 0 and s["start"] < segs[i - 1]["end"] - 0.05:
                mono_issues.append(f"seg{i+1} overlap {s['start']} < {segs[i-1]['end']}")
        record(
            "C1.3_monotonic_timestamps",
            len(mono_issues) == 0,
            "OK" if not mono_issues else "; ".join(mono_issues[:3]),
        )

        word_flags_ok = all(
            len(s.get("words", [])) > 0
            and isinstance(s.get("is_chorus"), bool)
            and isinstance(s.get("is_hero"), bool)
            for s in segs
        )
        record(
            "C1.4_words_and_flags",
            word_flags_ok,
            f"all {len(segs)} segments have words + is_chorus/is_hero",
        )

        lyrics_path = tdir / "LYRICS.md"
        if lyrics_path.is_file():
            lyrics_raw = lyrics_path.read_text(encoding="utf-8")
            norm = lambda x: re.sub(r"[^a-z0-9 ]", "", x.lower()).strip()
            lyrics_norm = norm(lyrics_raw)
            missing_lines = [s["text"] for s in segs if norm(s["text"]) not in lyrics_norm]
            record(
                "C1.5_verbatim_lyrics",
                len(missing_lines) == 0,
                "100% verbatim LYRICS.md" if not missing_lines else f"drift: {missing_lines[:3]}",
            )
        else:
            record("C1.5_verbatim_lyrics", False, "Missing LYRICS.md")
    else:
        for cid in (
            "C1.2_zero_hallucinations",
            "C1.3_monotonic_timestamps",
            "C1.4_words_and_flags",
            "C1.5_verbatim_lyrics",
        ):
            record(cid, False, "Missing audio_timeline.json")

    # --- PILLAR 2: Storyboard & Manifest (HyperFrames scenes.json OR legacy point_cloud_story_analysis.json) ---
    hf_scenes_path = tdir / "scenes.json"
    sb_path = tdir / "point_cloud_story_analysis.json"
    is_hf_monochrome = True
    if hf_scenes_path.is_file():
        hf = json.loads(hf_scenes_path.read_text(encoding="utf-8"))
        hf_scenes = hf.get("scenes", [])
        bpm = float(hf.get("bpm", 0))
        fps = int(hf.get("fps", 0))
        provisional = bool(hf.get("provisional", False))
        has_grid_md = (tdir / "STORYBOARD.md").is_file()
        record(
            "C2.1_scenes_and_bpm",
            len(hf_scenes) >= 6 and bpm > 60 and fps in (30, 60) and not provisional,
            f"scenes={len(hf_scenes)}, BPM={bpm:.2f}, fps={fps}, provisional={provisional}",
        )
        record(
            "C2.2_storyboard_blueprint",
            has_grid_md,
            "STORYBOARD.md present" if has_grid_md else "Missing STORYBOARD.md",
        )
        fields_ok = all(
            "start" in sc and "end" in sc and "mode" in sc and "palette" in sc
            for sc in hf_scenes
        )
        record(
            "C2.3_scene_schema_valid",
            fields_ok and len(hf_scenes) > 0,
            f"all {len(hf_scenes)} scenes have start/end/mode/palette"
            if fields_ok
            else "Missing required scene fields",
        )
        cont_ok = (
            len(hf_scenes) > 0
            and abs(float(hf_scenes[0]["start"]) - 0.0) < 0.05
            and float(hf_scenes[-1]["end"]) >= audio_dur - 0.25
            and all(
                abs(float(hf_scenes[i]["end"]) - float(hf_scenes[i + 1]["start"])) < 0.05
                for i in range(len(hf_scenes) - 1)
            )
        )
        record(
            "C2.4_continuous_coverage",
            cont_ok,
            f"{hf_scenes[0]['start']}s..{hf_scenes[-1]['end']}s vs audio {audio_dur:.2f}s"
            if hf_scenes
            else "No scenes",
        )
        pal_text = json.dumps([sc.get("palette", "") for sc in hf_scenes]).lower()
        is_hf_monochrome = ("monochrome" in pal_text or "b&w" in pal_text or "bw" in pal_text)
    elif sb_path.is_file():
        sb = json.loads(sb_path.read_text(encoding="utf-8"))
        slots = sb.get("slots", [])
        ga = sb.get("global_acoustics", {})
        bpm = ga.get("bpm", ga.get("tempo_bpm", 0))
        nc_repeats = sb.get("story_summary", {}).get("non_chorus_repeat_count", -1)
        nc_shapes = [sl["shape_id"] for sl in slots if not sl.get("is_chorus_motif")]
        recomputed_repeats = len(nc_shapes) - len(set(nc_shapes))
        record(
            "C2.1_slot_count_and_bpm",
            len(slots) >= 20 and bpm > 60,
            f"N={len(slots)}, BPM={bpm:.2f}",
        )
        record(
            "C2.2_zero_non_chorus_repeats",
            nc_repeats == 0 and recomputed_repeats == 0,
            f"reported={nc_repeats}, recomputed={recomputed_repeats}, unique_nc={len(set(nc_shapes))}",
        )

        if samplers:
            unknown_shapes = [sl["shape_id"] for sl in slots if sl["shape_id"] not in samplers]
            record(
                "C2.3_all_shapes_in_atlas",
                len(unknown_shapes) == 0,
                f"all {len(set(sl['shape_id'] for sl in slots))} unique shapes in {len(samplers)}-shape atlas"
                if not unknown_shapes
                else f"unknown: {unknown_shapes}",
            )
        else:
            record("C2.3_all_shapes_in_atlas", False, "No sculpture atlas module found")

        cont_ok = (
            len(slots) > 0
            and abs(slots[0]["slot_start"] - 0.0) < 0.05
            and slots[-1]["slot_end"] >= audio_dur - 0.20
            and all(
                abs(slots[i]["slot_end"] - slots[i + 1]["slot_start"]) < 0.05
                for i in range(len(slots) - 1)
            )
        )
        record(
            "C2.4_continuous_coverage",
            cont_ok,
            f"{slots[0]['slot_start']:.2f}s..{slots[-1]['slot_end']:.2f}s vs audio {audio_dur:.2f}s"
            if slots
            else "No slots",
        )
    else:
        for cid in (
            "C2.1_slot_count_and_bpm",
            "C2.2_zero_non_chorus_repeats",
            "C2.3_all_shapes_in_atlas",
            "C2.4_continuous_coverage",
        ):
            record(cid, False, "Missing scenes.json or point_cloud_story_analysis.json")

    # --- PILLAR 3: 1080p60 Master Video ---
    master_mp4 = tdir / f"{title} (Official Video 1080p60).mp4"
    if master_mp4.is_file():
        m_info = ffprobe_json(master_mp4)
        v_st = [s for s in m_info["streams"] if s["codec_name"] == "h264"]
        a_st = [s for s in m_info["streams"] if s["codec_name"] == "aac"]
        m_dur = float(m_info["format"]["duration"])
        v = v_st[0] if v_st else {}
        a = a_st[0] if a_st else {}
        record(
            "C3.1_master_video_spec",
            bool(v)
            and v.get("width") == 1920
            and v.get("height") == 1080
            and v.get("r_frame_rate") == "60/1"
            and v.get("pix_fmt") == "yuv420p",
            f"{v.get('codec_name')} {v.get('width')}x{v.get('height')} @ {v.get('r_frame_rate')} {v.get('pix_fmt')}",
        )
        v_mbps = int(v.get("bit_rate", 0)) / 1e6
        a_kbps = int(a.get("bit_rate", 0)) / 1e3
        record(
            "C3.2_master_bitrates",
            v_mbps >= 35.0
            and a_kbps >= 290.0
            and int(a.get("sample_rate", 0)) == 48000
            and int(a.get("channels", 0)) == 2,
            f"video={v_mbps:.2f} Mbps, audio={a_kbps:.1f} kbps {a.get('sample_rate')}Hz {a.get('channels')}ch",
        )
        record(
            "C3.3_master_av_sync_dur",
            abs(m_dur - audio_dur) <= 0.15,
            f"mp4={m_dur:.3f}s vs audio={audio_dur:.3f}s (delta={abs(m_dur - audio_dur):.3f}s)",
        )
        tags = m_info["format"].get("tags", {})
        meta_ok = (
            tags.get("artist") == "Rishav Saigal"
            and (not vol_label or vol_label in tags.get("album", ""))
            and "Rishav Saigal" in tags.get("copyright", "")
            and title in tags.get("title", "")
        )
        record(
            "C3.4_master_metadata_tags",
            meta_ok,
            f"title='{tags.get('title')}', artist='{tags.get('artist')}', album='{tags.get('album')}'",
        )
    else:
        for cid in (
            "C3.1_master_video_spec",
            "C3.2_master_bitrates",
            "C3.3_master_av_sync_dur",
            "C3.4_master_metadata_tags",
        ):
            record(cid, False, "Missing master MP4")

    # --- PILLAR 4: [Web 320kbps].mp4 Distribution Copy ---
    web_mp4 = tdir / f"{title} (Official Video 1080p60) [Web 320kbps].mp4"
    if web_mp4.is_file():
        w_info = ffprobe_json(web_mp4)
        wv = [s for s in w_info["streams"] if s["codec_name"] == "h264"][0]
        wa = [s for s in w_info["streams"] if s["codec_name"] == "aac"][0]
        w_dur = float(w_info["format"]["duration"])
        wv_mbps = int(wv.get("bit_rate", 0)) / 1e6
        wa_kbps = int(wa.get("bit_rate", 0)) / 1e3
        record(
            "C4.1_web_video_spec",
            wv.get("width") == 1920
            and wv.get("height") == 1080
            and wv.get("r_frame_rate") == "60/1"
            and wv.get("profile") == "Main"
            and 9.0 <= wv_mbps <= 16.0
            and wa_kbps >= 290.0,
            f"h264 {wv.get('profile')} {wv_mbps:.2f} Mbps, aac {wa_kbps:.1f} kbps, size={int(w_info['format']['size'])/(1024*1024):.1f} MB",
        )
        faststart = check_moov_front(web_mp4)
        wtags = w_info["format"].get("tags", {})
        record(
            "C4.2_web_dur_faststart_tags",
            abs(w_dur - audio_dur) <= 0.15
            and faststart
            and wtags.get("artist") == "Rishav Saigal",
            f"dur={w_dur:.3f}s, faststart={faststart}, artist='{wtags.get('artist')}'",
        )
    else:
        record("C4.1_web_video_spec", False, "Missing Web 320kbps MP4")
        record("C4.2_web_dur_faststart_tags", False, "Missing Web 320kbps MP4")

    # --- PILLAR 5: QA Stills Pixel-Level Integrity (qa_frames_hf/ OR legacy qa_frames_1m_v2/) ---
    hf_qa_dir = tdir / "qa_frames_hf"
    legacy_qa_dir = tdir / "qa_frames_1m_v2"
    qa_dir = hf_qa_dir if hf_qa_dir.is_dir() else legacy_qa_dir
    qa_pngs = sorted(qa_dir.glob("*.png")) if qa_dir.is_dir() else []
    min_stills = 12 if qa_dir == hf_qa_dir else 16
    record(
        "C5.1_qa_stills",
        len(qa_pngs) >= min_stills,
        f"{len(qa_pngs)} PNGs in {qa_dir.name}/ (min={min_stills})",
    )
    max_chroma_diff = 0
    blank_frames = []
    min_density_pct = 100.0
    max_density_pct = 0.0
    is_hf_qa = qa_dir == hf_qa_dir
    for idx, p in enumerate(qa_pngs):
        arr = np.array(Image.open(p).convert("RGB"))
        c_diff = int(
            max(
                np.abs(arr[:, :, 0].astype(int) - arr[:, :, 1].astype(int)).max(),
                np.abs(arr[:, :, 1].astype(int) - arr[:, :, 2].astype(int)).max(),
            )
        )
        max_chroma_diff = max(max_chroma_diff, c_diff)
        if is_hf_qa:
            # Dark-mode / mixed HyperFrames stills: verify non-black luminous coverage, skipping intentional final fade-out still
            lum_pct = float((arr[:, :, 0] > 12).mean() * 100.0)
            is_end_fade = idx == len(qa_pngs) - 1 and lum_pct < 0.25
            if not is_end_fade:
                min_density_pct = min(min_density_pct, lum_pct)
                max_density_pct = max(max_density_pct, lum_pct)
                if lum_pct < 1.5 or lum_pct > 98.0:
                    blank_frames.append(f"{p.name} (lum={lum_pct:.1f}%)")
        else:
            black_pct = float((arr[:, :, 0] < 128).mean() * 100.0)
            min_density_pct = min(min_density_pct, black_pct)
            max_density_pct = max(max_density_pct, black_pct)
            if black_pct < 2.0 or black_pct > 98.0:
                blank_frames.append(f"{p.name} ({black_pct:.1f}%)")
    chroma_ok = (max_chroma_diff <= 10) if is_hf_monochrome else True
    density_label = "lum_coverage" if is_hf_qa else "black_density"
    record(
        "C5.2_qa_pixel_nonblank",
        len(qa_pngs) >= min_stills and chroma_ok and len(blank_frames) == 0,
        f"max_rgb_chroma_diff={max_chroma_diff} (mono_required={is_hf_monochrome}), {density_label}={min_density_pct:.1f}%..{max_density_pct:.1f}%, anomalies={len(blank_frames)}",
    )

    # --- PILLAR 6: 4K Binary Cover Art & Posters ---
    expected_covers = [
        (f"{title} - Cover (16x9 4K).png", (3840, 2160)),
        (f"{title} - Cover (1x1 Square).png", (3000, 3000)),
        (f"{title} - Poster (Vertical Fine Art).png", (2400, 3400)),
    ]
    dim_ok = True
    bin_ok = True
    dim_details = []
    thumb_bytes = 0
    for fname, (ew, eh) in expected_covers:
        cp = tdir / fname
        if not cp.is_file():
            dim_ok = False
            bin_ok = False
            dim_details.append(f"MISSING {fname}")
            continue
        im = Image.open(cp)
        if im.size != (ew, eh):
            dim_ok = False
        arr = np.array(im)
        uniq = set(int(x) for x in np.unique(arr))
        if not uniq.issubset({0, 255}):
            bin_ok = False
        dim_details.append(f"{im.size[0]}x{im.size[1]}({cp.stat().st_size // 1024}KB)")
        if "16x9 4K" in fname:
            thumb_bytes = cp.stat().st_size
    record("C6.1_covers_3formats_dims", dim_ok, ", ".join(dim_details))
    record(
        "C6.2_covers_strict_binary",
        bin_ok,
        "100% pure [0, 255] across all 3 PNGs" if bin_ok else "Non-binary pixels detected!",
    )
    record(
        "C6.3_thumb_under_2mb",
        0 < thumb_bytes <= 2_097_152,
        f"{thumb_bytes / 1024:.1f} KB <= 2048 KB",
    )

    # --- PILLAR 7: YouTube Metadata & Upload Readiness ---
    meta_path = tdir / "YOUTUBE_METADATA.md"
    if meta_path.is_file():
        yt_title, yt_desc, yt_tags = parse_yt_md(meta_path)
        dry = subprocess.run(
            [
                "python",
                str(REPO_ROOT / "_tools" / "youtube" / "upload_youtube.py"),
                "--track-dir",
                str(tdir),
                "--playlist-title",
                playlist_title,
                "--privacy",
                "unlisted",
                "--dry-run",
            ],
            capture_output=True,
            text=True,
            cwd=str(REPO_ROOT),
        )
        yt_eff = (
            sum(len(t) + (2 if " " in t else 0) + 1 for t in yt_tags) - 1 if yt_tags else 0
        )
        record(
            "C7.1_yt_title_tags_dryrun",
            dry.returncode == 0 and "DRY-RUN PASSED" in dry.stdout,
            f"title={len(yt_title)}/100, tags={len(yt_tags)} ({yt_eff}/500), dry_run={'PASS' if dry.returncode == 0 else dry.stderr.strip()[:120]}",
        )

        leaked_tags = sorted(t for t in excluded_tags if t in yt_tags)
        has_vol_tag = (
            vol_tag in yt_tags and "RishavSaigal" in yt_tags and len(leaked_tags) == 0
        )
        record(
            "C7.2_vol_tag_separation",
            has_vol_tag,
            f"{vol_tag} present, leaked={leaked_tags}",
        )

        ts_matches = re.findall(r"^(\d+:\d{2})\s*-", yt_desc, flags=re.M)
        ts_secs = [parse_timestamp_sec(x) for x in ts_matches]
        ts_ok = (
            len(ts_secs) >= 6
            and ts_secs[0] == 0
            and all(ts_secs[i] < ts_secs[i + 1] for i in range(len(ts_secs) - 1))
            and (audio_dur <= 0 or ts_secs[-1] < audio_dur)
        )
        record(
            "C7.3_yt_chapters_valid",
            ts_ok,
            f"{len(ts_secs)} chapters (0:00..{ts_matches[-1] if ts_matches else '?'})",
        )

        if "flowmusic.app/song/" not in yt_desc:
            res["warnings"].append(
                "Flow Music URL not present in YOUTUBE_METADATA.md (ensure Rule 9 compliance)"
            )
    else:
        record("C7.1_yt_title_tags_dryrun", False, "Missing YOUTUBE_METADATA.md")
        record("C7.2_vol_tag_separation", False, "Missing YOUTUBE_METADATA.md")
        record("C7.3_yt_chapters_valid", False, "Missing YOUTUBE_METADATA.md")

    return res


def main() -> int:
    parser = argparse.ArgumentParser(
        description="8-Pillar Production Sanity-Check Auditor for AI Music Studio Volumes."
    )
    parser.add_argument("--vol-dir", required=True, help="Path to Volume folder (relative to repo root or absolute)")
    parser.add_argument("--playlist-title", required=True, help="Expected YouTube playlist title")
    parser.add_argument("--vol-tag", required=True, help="Required volume-specific YouTube tag (e.g. TheBayesianMind)")
    parser.add_argument("--exclude-tags", default="", help="Comma-separated tags from other volumes to forbid")
    parser.add_argument("--atlas-module", default=None, help="Optional sculpture atlas module name in _tools/videogen")
    parser.add_argument("--json-out", default=None, help="Optional path to write JSON audit report")
    args = parser.parse_args()

    vol_dir = Path(args.vol_dir)
    if not vol_dir.is_absolute():
        vol_dir = REPO_ROOT / vol_dir
    if not vol_dir.is_dir():
        print(f"[ERROR] Volume directory not found: {vol_dir}", file=sys.stderr)
        return 2

    tracks = discover_tracks(vol_dir)
    if not tracks:
        print(f"[ERROR] No numbered track directories (NN - Title) found in: {vol_dir}", file=sys.stderr)
        return 2

    m_vol = re.search(r"(Vol\s*\d+)", vol_dir.name, flags=re.I)
    vol_label = m_vol.group(1) if m_vol else ""

    excluded_tags = {t.strip() for t in args.exclude_tags.split(",") if t.strip()}
    excluded_tags |= (KNOWN_VOL_TAGS - {args.vol_tag})

    atlas_name, samplers = load_atlas_samplers(vol_dir, args.atlas_module)

    report = {
        "volume_dir": str(vol_dir),
        "playlist_title": args.playlist_title,
        "vol_tag": args.vol_tag,
        "atlas_module": atlas_name,
        "tracks": [],
        "repo_hygiene": {},
        "summary": {},
    }
    total_checks = 0
    total_pass = 0
    total_fail = 0

    for num, folder, title in tracks:
        tr = audit_track(
            vol_dir=vol_dir,
            num=num,
            folder=folder,
            title=title,
            vol_label=vol_label,
            playlist_title=args.playlist_title,
            vol_tag=args.vol_tag,
            excluded_tags=excluded_tags,
            samplers=samplers,
        )
        report["tracks"].append(tr)
        for c in tr["checks"].values():
            total_checks += 1
            if c["pass"]:
                total_pass += 1
            else:
                total_fail += 1

    # --- PILLAR 8: Git & Secret Hygiene ---
    tracked = subprocess.check_output(
        ["git", "ls-files"], cwd=str(REPO_ROOT), text=True
    ).splitlines()
    bad_tracked = [
        f
        for f in tracked
        if f.endswith(".mp4")
        or "client_secret" in f.lower()
        or "youtube_token" in f.lower()
        or f == ".env"
    ]
    report["repo_hygiene"] = {
        "C8.1_zero_secrets_or_mp4_tracked": len(bad_tracked) == 0,
        "bad_tracked": bad_tracked,
    }
    total_checks += 1
    if len(bad_tracked) == 0:
        total_pass += 1
    else:
        total_fail += 1

    report["summary"] = {
        "total_checks": total_checks,
        "passed": total_pass,
        "failed": total_fail,
    }

    if args.json_out:
        out_path = Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    print(
        f"=== {vol_dir.name} SANITY AUDIT SUMMARY: {total_pass}/{total_checks} PASSED ({total_fail} FAILED) ==="
    )
    print(f"Atlas: {atlas_name} ({len(samplers)} shapes) | Tracks: {len(tracks)}")
    for tr in report["tracks"]:
        fails = len(tr["failures"])
        warns = len(tr["warnings"])
        print(
            f"Track {tr['track']:02d} ({tr['title']}): {len(tr['checks']) - fails}/{len(tr['checks'])} PASS | {fails} FAIL | {warns} WARN"
        )
        for f in tr["failures"]:
            print(f"  [FAIL] {f}")
        for w in tr["warnings"]:
            print(f"  [WARN] {w}")
    print(
        f"Repo Hygiene C8.1: {'PASS' if len(bad_tracked) == 0 else 'FAIL ' + str(bad_tracked)}"
    )

    return 0 if total_fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
