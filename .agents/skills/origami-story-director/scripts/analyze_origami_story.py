"""Automated Lyrics + Acoustic Beat Telemetry Story Analyzer for origami-story-director.

Derives dynamic object count N from semantic lyric phrases, idioms, and instrumental
drops, computes a baseline time/beat budget (T_total / N), warps slots elastically to
real phrase/idiom durations snapped to Librosa beats, and outputs causal single-sheet
origami transition windows and beat-synced hero animation cues.
"""

import argparse
from difflib import SequenceMatcher
import json
import math
import os
import re

import librosa
import numpy as np


LEXICON = [
    {
        "id": "sealed_envelope",
        "name": "Sealed Envelope",
        "keywords": ["whole truth", "secret", "drawer", "locked", "pages wait", "hide", "unmarked", "don't need"],
        "role": "containment",
        "default_fold": "square_corner_seal",
    },
    {
        "id": "open_book",
        "name": "Open Two-Page Book",
        "keywords": ["learn", "way to", "book", "pages", "read", "write", "wrote", "story", "somehow"],
        "role": "inquiry",
        "default_fold": "unseal_flap_180",
    },
    {
        "id": "balance_scale_split",
        "name": "Tilting Balance Scale + Light-Split Fulcrum",
        "keywords": ["weight", "shift", "balance", "scale", "break through", "compare", "odds"],
        "role": "tension",
        "default_fold": "spine_lift_fulcrum",
    },
    {
        "id": "chapel_doors",
        "name": "Parting Chapel Doors",
        "keywords": ["door", "knock", "stone", "open", "enter", "threshold", "chapel"],
        "role": "breakthrough",
        "default_fold": "fulcrum_vertical_split",
    },
    {
        "id": "twin_peaks",
        "name": "Converging Prior-to-Posterior Twin Peaks",
        "keywords": ["old belief", "meets", "something new", "prior", "posterior", "before", "rise", "step", "grow"],
        "role": "convergence",
        "default_fold": "fold_to_twin_ridges",
    },
    {
        "id": "paper_lantern",
        "name": "Glowing Folded Paper Lantern",
        "keywords": ["glow", "shadows", "candlelight", "candle", "light", "spark", "lantern", "shine", "bright", "watch"],
        "role": "illumination",
        "default_fold": "cylindrical_pleat_wrap",
    },
    {
        "id": "compass_star",
        "name": "Four-Point Compass Star",
        "keywords": ["update", "think you know", "mind", "direction", "north", "clears", "clarity", "true"],
        "role": "orientation",
        "default_fold": "radial_bellows_flare",
    },
    {
        "id": "soaring_bird",
        "name": "Soaring Origami Bird / Crane",
        "keywords": ["drop", "fly", "soar", "future", "free", "wing", "let it glow", "sky", "tomorrow"],
        "role": "liberation",
        "default_fold": "bird_base_diagonal_snap",
    },
    {
        "id": "paper_boat",
        "name": "Origami Paper Boat",
        "keywords": ["sail", "sea", "wave", "drift", "float", "cross", "storm"],
        "role": "journey",
        "default_fold": "diamond_hull_fold",
    },
    {
        "id": "hourglass_sundial",
        "name": "Folded Hourglass / Sundial",
        "keywords": ["out of time", "late", "wait", "memory", "years", "hour", "time"],
        "role": "time",
        "default_fold": "wasp_waist_pinch",
    },
    {
        "id": "folded_crown",
        "name": "Folded Crown / Spire",
        "keywords": ["theorem", "prove", "crown", "triumph", "victory", "fame", "win"],
        "role": "triumph",
        "default_fold": "radial_crown_pleat",
    },
    {
        "id": "unfurling_scroll",
        "name": "Unfurling Scroll",
        "keywords": ["publish", "equation", "formula", "record", "line", "name", "signal"],
        "role": "declaration",
        "default_fold": "radial_flatten_curl",
    },
]

TRANSITION_MAP = {
    ("sealed_envelope", "open_book"): ("unseal_flap_180", "Top wax flap stays anchored at center edge and snaps open 180° along the horizontal crease while side flaps flatten out."),
    ("open_book", "balance_scale_split"): ("spine_lift_fulcrum", "Center spine crease lifts upward into a tall weighing fulcrum while left/right pages narrow into suspended scale pans."),
    ("balance_scale_split", "twin_peaks"): ("fold_to_twin_ridges", "Light-split fulcrum folds into rising diagonal ridges as outer scale pans anchor and sharpen into Prior & Posterior peaks."),
    ("balance_scale_split", "chapel_doors"): ("fulcrum_vertical_split", "Horizontal balance beam pivots vertical 90° and parts down its center spine crease."),
    ("chapel_doors", "twin_peaks"): ("wing_accordion_collapse", "Upright door wings hinge down toward the rear edge and accordion-fold into opposing mountain slopes."),
    ("twin_peaks", "paper_lantern"): ("cylindrical_pleat_wrap", "Outer mountain flanks curl smoothly behind the vertical axis and accordion-pleat into glowing cylindrical lantern ribs."),
    ("paper_lantern", "compass_star"): ("radial_bellows_flare", "Lantern cylinder uncurls outward along horizontal creases as diagonal valleys pinch tight into four cardinal needle points."),
    ("compass_star", "soaring_bird"): ("bird_base_diagonal_snap", "Traditional Bird-Base continuation: front cardinal needle stretches into neck/beak, rear flares to tail, left/right points sweep into flapping wings."),
}


def clean_word(w):
    return re.sub(r"[^a-z0-9']+", "", w.lower())


def parse_lyrics_md(lyrics_path):
    """Extract canonical vocal lines and drop tags from LYRICS.md."""
    with open(lyrics_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    entries = []
    cur_section = "Verse"
    in_table = False
    for raw in lines:
        s = raw.strip()
        if not s:
            in_table = False
            continue
        if s.startswith("#") or s.startswith("**") or s == "---":
            continue
        if s.startswith("|"):
            in_table = True
            continue
        if in_table:
            continue
        m_sec = re.match(r"^\[([^\]]+)\]$", s)
        if m_sec:
            cur_section = m_sec.group(1).strip()
            continue
        if re.match(r"^\(Tone:.*\)$", s, flags=re.IGNORECASE):
            continue
        # Parenthetical drop/outro vocal chops
        m_chop = re.match(r"^\((.+)\)$", s)
        if m_chop:
            entries.append({"section": cur_section, "text": m_chop.group(1).strip(), "is_chop": True})
        else:
            entries.append({"section": cur_section, "text": s, "is_chop": False})
    return entries


def similarity(a, b):
    wa = [clean_word(x) for x in a.split() if clean_word(x)]
    wb = [clean_word(x) for x in b.split() if clean_word(x)]
    sa = " ".join(wa)
    sb = " ".join(wb)
    r_seq = SequenceMatcher(None, sa, sb).ratio()
    if not wa or not wb:
        return r_seq
    # Soundex-like initial + length phonetic assist for Whisper drift
    pa = " ".join(w[:2] for w in wa)
    pb = " ".join(w[:2] for w in wb)
    r_phon = SequenceMatcher(None, pa, pb).ratio()
    return 0.65 * r_seq + 0.35 * r_phon


def split_long_whisper_segment(seg):
    """Break long multi-clause Whisper segments (>6.5s or >10 words) using word timestamps."""
    words = seg.get("words", [])
    s0, s1 = float(seg["start"]), float(seg["end"])
    w_list = [w for w in words if str(w.get("word", "")).strip()]
    if (s1 - s0) <= 6.5 and len(w_list) <= 10:
        return [seg]
    if len(w_list) < 8:
        return [seg]

    chunks = []
    cur_words = []
    for idx, w in enumerate(w_list):
        cur_words.append(w)
        txt_w = str(w.get("word", "")).strip()
        chunk_start = float(cur_words[0].get("start", s0))
        chunk_end = float(w.get("end", s1))
        chunk_dur = chunk_end - chunk_start
        next_gap = (float(w_list[idx + 1].get("start", chunk_end)) - chunk_end) if idx + 1 < len(w_list) else 0.0
        rem_dur = s1 - chunk_end
        is_punct = txt_w.endswith((".", "!", "?", ",", ";"))
        if (len(cur_words) >= 4 and chunk_dur >= 2.2 and rem_dur >= 2.2) and (is_punct or next_gap >= 0.45 or len(cur_words) >= 9):
            chunks.append({
                "start": chunk_start,
                "end": chunk_end,
                "text": " ".join(str(x.get("word", "")).strip() for x in cur_words),
                "words": cur_words,
            })
            cur_words = []
    if cur_words:
        if chunks and (float(cur_words[-1].get("end", s1)) - float(cur_words[0].get("start", s1))) < 2.2:
            chunks[-1]["end"] = float(cur_words[-1].get("end", s1))
            chunks[-1]["text"] += " " + " ".join(str(x.get("word", "")).strip() for x in cur_words)
            chunks[-1]["words"].extend(cur_words)
        else:
            chunks.append({
                "start": float(cur_words[0].get("start", s0)),
                "end": float(cur_words[-1].get("end", s1)),
                "text": " ".join(str(x.get("word", "")).strip() for x in cur_words),
                "words": cur_words,
            })
    return chunks if chunks else [seg]


def align_segments_with_lyrics(segments, lyrics_entries, clip_start, clip_end):
    """Map Whisper segments inside [clip_start, clip_end] onto canonical LYRICS.md lines."""
    vocal_lines = [e for e in lyrics_entries if not e["is_chop"]]
    drop_chops = [e for e in lyrics_entries if e["is_chop"] and "drop" in e["section"].lower()]
    outro_chops = [e for e in lyrics_entries if e["is_chop"] and "outro" in e["section"].lower()]

    filler_texts = {"music", "instrumental", "applause", "thank you", "you", ""}
    raw_in_clip = []
    for seg in segments:
        s0, s1 = float(seg["start"]), float(seg["end"])
        if s1 <= clip_start + 0.25 or s0 >= clip_end - 0.25:
            continue
        w_text = seg.get("text", "").strip()
        w_clean = re.sub(r"[^a-z0-9']+", " ", w_text.lower()).strip()
        words = seg.get("words", [])
        avg_prob = (sum(float(w.get("probability", 1.0)) for w in words) / max(1, len(words))) if words else 1.0
        if w_clean in filler_texts or (len(w_clean.split()) <= 2 and avg_prob < 0.15):
            continue
        for sub in split_long_whisper_segment(seg):
            sub0, sub1 = float(sub["start"]), float(sub["end"])
            if sub1 > clip_start + 0.25 and sub0 < clip_end - 0.25:
                raw_in_clip.append(sub)

    # Start search index near clip offset ratio for clips beginning mid-song
    search_idx = 0
    if clip_start > 10.0 and segments:
        first_raw_idx = 0
        for si, seg in enumerate(segments):
            if float(seg["end"]) > clip_start + 0.25:
                first_raw_idx = si
                break
        search_idx = min(max(0, first_raw_idx - 2), max(0, len(vocal_lines) - 1))

    # Sequential monotonic best alignment from Whisper lines to canonical LYRICS.md lines
    aligned = []
    # For full-track runs (clip_start <= 2.0), begin matching from index 0
    if clip_start <= 2.0:
        search_idx = 0
    else:
        # Match earliest vocal lines from index 0 with broader window on short clips
        search_idx = 0

    for seg in raw_in_clip:
        w_text = seg.get("text", "").strip()
        best_idx = None
        best_score = -1.0
        max_look = min(len(vocal_lines), search_idx + 12)
        for j in range(search_idx, max_look):
            sc = similarity(w_text, vocal_lines[j]["text"])
            sc -= 0.025 * max(0, j - search_idx - 1)
            if sc > best_score:
                best_score = sc
                best_idx = j

        if best_idx is not None and best_score >= 0.46:
            canon = vocal_lines[best_idx]["text"]
            section = vocal_lines[best_idx]["section"]
            search_idx = best_idx + 1
        else:
            # Global fallback across all canonical lines (catches Flow Music chorus reprises or section reordering)
            g_idx, g_score = None, -1.0
            for j, vl in enumerate(vocal_lines):
                sc = similarity(w_text, vl["text"])
                if sc > g_score:
                    g_score = sc
                    g_idx = j
            if g_idx is not None and g_score >= 0.44:
                canon = vocal_lines[g_idx]["text"]
                section = vocal_lines[g_idx]["section"]
                best_score = g_score
                if search_idx <= g_idx < search_idx + 12:
                    search_idx = g_idx + 1
            elif best_idx is not None and best_score >= 0.34:
                canon = vocal_lines[best_idx]["text"]
                section = vocal_lines[best_idx]["section"]
                search_idx = best_idx + 1
            else:
                canon = w_text
                section = "Vocal"

        t0 = max(0.0, float(seg["start"]) - clip_start)
        t1 = min(clip_end - clip_start, float(seg["end"]) - clip_start)
        aligned.append({
            "kind": "vocal",
            "section": section,
            "raw_whisper_text": w_text,
            "lyric": canon,
            "start": round(t0, 3),
            "end": round(t1, 3),
            "match_score": round(max(0.0, best_score), 3),
        })

    drop_text = " / ".join(e["text"] for e in drop_chops) if drop_chops else ""
    outro_text = " / ".join(e["text"] for e in outro_chops) if outro_chops else ""
    return aligned, drop_text, outro_text


def extract_acoustic_telemetry(audio_path, clip_start, clip_duration):
    """Extract Librosa beat grid, downbeats, onset peaks, RMS, spectral centroid, sub-bass, vocal ratio."""
    y, sr = librosa.load(audio_path, sr=22050, mono=True, offset=clip_start, duration=clip_duration)
    actual_dur = len(y) / sr if clip_duration is None else float(clip_duration)
    hop = 512

    tempo_raw, beat_frames = librosa.beat.beat_track(y=y, sr=sr, hop_length=hop)
    tempo = float(np.atleast_1d(tempo_raw)[0])
    if tempo < 40.0 or tempo > 220.0:
        tempo = 120.0
    beat_sec = 60.0 / tempo

    measured_beats = librosa.frames_to_time(beat_frames, sr=sr, hop_length=hop).tolist()
    # Extrapolate missing leading/trailing edge beats smoothly so edges are covered
    beats = sorted(set(round(float(b), 4) for b in measured_beats if 0.0 <= b <= actual_dur))
    if beats:
        first_b = beats[0]
        while first_b - beat_sec >= 0.0:
            first_b -= beat_sec
            beats.insert(0, round(first_b, 4))
        last_b = beats[-1]
        while last_b + beat_sec <= actual_dur:
            last_b += beat_sec
            beats.append(round(last_b, 4))
    else:
        beats = [round(i * beat_sec, 4) for i in range(int(actual_dur / beat_sec) + 1)]

    onset_env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
    onset_times = librosa.frames_to_time(np.arange(len(onset_env)), sr=sr, hop_length=hop)
    if onset_env.max() > 0:
        onset_env = onset_env / onset_env.max()

    rms = librosa.feature.rms(y=y, hop_length=hop)[0]
    rms_times = librosa.frames_to_time(np.arange(len(rms)), sr=sr, hop_length=hop)
    rms_norm = rms / rms.max() if rms.max() > 0 else rms

    centroid = librosa.feature.spectral_centroid(y=y, sr=sr, hop_length=hop)[0]
    stft = np.abs(librosa.stft(y, n_fft=2048, hop_length=hop)) ** 2
    freqs = librosa.fft_frequencies(sr=sr, n_fft=2048)
    stft_times = librosa.frames_to_time(np.arange(stft.shape[1]), sr=sr, hop_length=hop)

    sub_mask = (freqs >= 25.0) & (freqs <= 150.0)
    voc_mask = (freqs >= 300.0) & (freqs <= 3400.0)
    tot_energy = np.maximum(1e-9, stft.sum(axis=0))
    sub_bass = stft[sub_mask].sum(axis=0) / tot_energy
    sub_bass_norm = sub_bass / max(1e-6, sub_bass.max())
    vocal_ratio = stft[voc_mask].sum(axis=0) / tot_energy

    # Strongest onset hits spaced >= 0.25s
    onset_peaks = []
    for k in range(1, len(onset_env) - 1):
        if onset_env[k] >= 0.45 and onset_env[k] > onset_env[k - 1] and onset_env[k] >= onset_env[k + 1]:
            t_pk = float(onset_times[k])
            if not onset_peaks or (t_pk - onset_peaks[-1]) >= 0.25:
                onset_peaks.append(round(t_pk, 3))

    return {
        "duration_sec": round(actual_dur, 3),
        "bpm": round(tempo, 2),
        "beat_sec": round(beat_sec, 4),
        "bar_sec": round(beat_sec * 4.0, 4),
        "beat_timestamps": beats,
        "downbeat_timestamps": [beats[i] for i in range(0, len(beats), 4)],
        "onset_peaks": onset_peaks,
        "rms_times": rms_times,
        "rms_raw": rms,
        "rms_norm": rms_norm,
        "centroid": centroid,
        "stft_times": stft_times,
        "sub_bass_norm": sub_bass_norm,
        "vocal_ratio": vocal_ratio,
    }


def detect_clauses(text):
    parts = [p.strip() for p in re.split(r"\s*[,;—–]+\s*", text) if p.strip()]
    return parts


def _append_instrumental_chunks(units, t0, t1, kind, section, lyric_txt):
    """Split long instrumental breaks (> 9.5s) into balanced visual folds (<= 7.5s)."""
    dur = t1 - t0
    n_chunks = 1 if dur <= 9.5 else max(2, int(math.ceil(dur / 7.5)))
    step = dur / n_chunks
    for k in range(n_chunks):
        c0 = round(t0 + k * step, 3)
        c1 = round(t0 + (k + 1) * step, 3) if k + 1 < n_chunks else round(t1, 3)
        units.append({
            "kind": kind,
            "section": section,
            "lyric": lyric_txt if (k == n_chunks - 1 or n_chunks == 1) else "",
            "start": c0,
            "end": c1,
            "compound_clauses": [],
        })


def build_dynamic_units(aligned_vocals, drop_text, outro_text, clip_dur, beat_sec, target_objects=None):
    """Apply the 3 Dynamic N Derivation rules:
    1) Collect vocal phrases + instrumental drops >= 2.5s (splitting breaks > 9.5s)
    2) Dual-Idiom Split (> 6.0s and dual clause)
    3) Min-Readability Merge (< 2.5s -> merge / compound-action)
    """
    units = []
    cursor = 0.0
    mid_break_idx = 0
    for idx, v in enumerate(aligned_vocals):
        gap = v["start"] - cursor
        if gap >= 2.5:
            if idx == 0:
                _append_instrumental_chunks(units, cursor, v["start"], "instrumental_intro", "Intro", "")
            else:
                # Only first mid-song Chorus drop carries Drop vocal chops; Dance Breaks stay silent ""
                is_first_drop = (mid_break_idx == 0) and bool(drop_text)
                br_lyric = drop_text if is_first_drop else ""
                _append_instrumental_chunks(units, cursor, v["start"], "instrumental_drop", "Drop / Instrumental Break", br_lyric)
                mid_break_idx += 1
            start_adj = v["start"]
        elif units:
            mid = round(0.5 * (units[-1]["end"] + v["start"]), 3)
            units[-1]["end"] = mid
            start_adj = mid
        else:
            start_adj = 0.0

        u_start = start_adj if units else (0.0 if v["start"] < 2.5 else v["start"])
        units.append({
            "kind": "vocal",
            "section": v["section"],
            "lyric": v["lyric"],
            "start": round(u_start, 3),
            "end": round(v["end"], 3),
            "compound_clauses": detect_clauses(v["lyric"]) if len(detect_clauses(v["lyric"])) >= 2 else [],
        })
        cursor = v["end"]

    tail_gap = clip_dur - cursor
    if tail_gap >= 2.5:
        tail_lyric = drop_text if (mid_break_idx == 0 and drop_text) else outro_text
        tail_sec = "Drop" if (mid_break_idx == 0 and drop_text) else "Outro"
        _append_instrumental_chunks(units, cursor, clip_dur, "instrumental_drop", tail_sec, tail_lyric)
    elif units:
        units[-1]["end"] = round(clip_dur, 3)

    # Rule 2: Dual-Idiom Split ONLY when unit > 6.0s (>= ~12 beats) AND has 2 distinct clauses
    split_units = []
    for u in units:
        dur = u["end"] - u["start"]
        clauses = u["compound_clauses"]
        if dur > 6.0 and len(clauses) >= 2:
            mid = round(u["start"] + dur * 0.5, 3)
            if (mid - u["start"]) >= 2.5 and (u["end"] - mid) >= 2.5:
                split_units.append({**u, "lyric": clauses[0], "end": mid, "compound_clauses": []})
                split_units.append({**u, "lyric": ", ".join(clauses[1:]), "start": mid, "compound_clauses": []})
                continue
        split_units.append(u)
    units = split_units

    # Rule 3: Minimum-Readability Merge (< 2.5s units merge with neighbor into compound object)
    merged = True
    while merged and len(units) > 1:
        merged = False
        for i, u in enumerate(units):
            if (u["end"] - u["start"]) < 2.5:
                if i + 1 < len(units):
                    nxt = units[i + 1]
                    units[i] = {
                        "kind": "compound" if u["kind"] != nxt["kind"] else u["kind"],
                        "section": u["section"],
                        "lyric": f"{u['lyric']} / {nxt['lyric']}",
                        "start": u["start"],
                        "end": nxt["end"],
                        "compound_clauses": [u["lyric"], nxt["lyric"]],
                    }
                    units.pop(i + 1)
                else:
                    prv = units[i - 1]
                    units[i - 1] = {
                        "kind": "compound" if prv["kind"] != u["kind"] else prv["kind"],
                        "section": prv["section"],
                        "lyric": f"{prv['lyric']} / {u['lyric']}",
                        "start": prv["start"],
                        "end": u["end"],
                        "compound_clauses": [prv["lyric"], u["lyric"]],
                    }
                    units.pop(i)
                merged = True
                break

    # Optional manual override (--target-objects)
    if target_objects is not None and target_objects >= 1:
        while len(units) > target_objects and len(units) > 1:
            # Merge shortest adjacent pair
            pair_durs = [(units[i + 1]["end"] - units[i]["start"], i) for i in range(len(units) - 1)]
            _, idx = min(pair_durs)
            a, b = units[idx], units[idx + 1]
            units[idx] = {
                "kind": "compound",
                "section": a["section"],
                "lyric": f"{a['lyric']} / {b['lyric']}",
                "start": a["start"],
                "end": b["end"],
                "compound_clauses": [a["lyric"], b["lyric"]],
            }
            units.pop(idx + 1)
        while len(units) < target_objects:
            # Split longest unit
            idx = max(range(len(units)), key=lambda i: units[i]["end"] - units[i]["start"])
            u = units[idx]
            dur = u["end"] - u["start"]
            if dur < 2.0:
                break
            mid = round(u["start"] + dur * 0.5, 3)
            clauses = u["compound_clauses"]
            l_a = clauses[0] if len(clauses) >= 2 else u["lyric"]
            l_b = clauses[1] if len(clauses) >= 2 else f"{u['lyric']} (cont.)"
            units[idx] = {**u, "lyric": l_a, "end": mid, "compound_clauses": []}
            units.insert(idx + 1, {**u, "lyric": l_b, "start": mid, "compound_clauses": []})

    return units


def snap_boundaries_to_beats(units, beats, min_slot_sec=2.5):
    """Snap internal boundaries [1..N-1] to the closest measured Librosa beat."""
    beats_arr = np.asarray(beats, dtype=float)
    for i in range(1, len(units)):
        raw_t = units[i]["start"]
        prev_s = units[i - 1]["start"]
        next_e = units[i]["end"]
        cands = beats_arr[(beats_arr >= prev_s + min_slot_sec) & (beats_arr <= next_e - min_slot_sec)]
        cands = cands[np.abs(cands - raw_t) <= 0.45]
        if len(cands) > 0:
            snapped = float(cands[np.argmin(np.abs(cands - raw_t))])
            snapped = round(snapped, 3)
            units[i - 1]["end"] = snapped
            units[i]["start"] = snapped
    return units


def choose_shape_for_unit(unit, idx, total_n, recent_ids):
    """Score shape lexicon by lyric keywords + narrative arc position, avoiding immediate repeats."""
    text_l = unit["lyric"].lower()
    is_drop = unit["kind"] == "instrumental_drop"
    is_intro = unit["kind"] == "instrumental_intro"
    cooldown = set(recent_ids[-4:])

    if idx == 0:
        arc_pref = ["sealed_envelope", "unfurling_scroll", "hourglass_sundial"]
    elif is_intro:
        arc_pref = ["unfurling_scroll", "sealed_envelope", "open_book"]
    elif idx == total_n - 1:
        arc_pref = ["soaring_bird", "folded_crown"]
    elif idx == 1:
        arc_pref = ["open_book", "unfurling_scroll"]
    else:
        arc_pref = []

    best_entry = None
    best_score = -1e9
    for cand in LEXICON:
        cid = cand["id"]
        if cid in cooldown:
            continue
        score = 0.0
        for kw in cand["keywords"]:
            if kw in text_l:
                score += 10.0 + len(kw) * 0.4
        if cid in arc_pref:
            score += 4.5 - arc_pref.index(cid)
        if unit["compound_clauses"] and cid == "balance_scale_split":
            score += 6.0
        if is_drop and cid == "soaring_bird":
            score += 12.0
        if score > best_score:
            best_score = score
            best_entry = cand

    if best_entry is None:
        for cand in LEXICON:
            if not recent_ids or cand["id"] != recent_ids[-1]:
                best_entry = cand
                break
    return best_entry


def window_mean(times, vals, t0, t1):
    mask = (times >= t0) & (times <= t1)
    if not np.any(mask):
        return float(np.interp(0.5 * (t0 + t1), times, vals))
    return float(vals[mask].mean())


def classify_energy(rms_norm_val):
    if rms_norm_val < 0.36:
        return "whisper"
    if rms_norm_val < 0.56:
        return "tension"
    if rms_norm_val < 0.78:
        return "drive"
    return "peak"


def main():
    parser = argparse.ArgumentParser(description="Analyze lyrics and beats into dynamic single-sheet origami story slots.")
    parser.add_argument("--audio", required=True, help="Path to MP3/WAV audio file")
    parser.add_argument("--lyrics", required=True, help="Path to canonical LYRICS.md")
    parser.add_argument("--timeline", default=None, help="Optional path to audio_timeline.json")
    parser.add_argument("--start", type=float, default=0.0, help="Clip start offset in seconds")
    parser.add_argument("--duration", type=float, default=None, help="Clip duration in seconds (omit for full track)")
    parser.add_argument("--target-objects", type=int, default=None, help="Optional manual override for object count N")
    parser.add_argument("--out", required=True, help="Output directory for JSON + Markdown brief")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    telem = extract_acoustic_telemetry(args.audio, args.start, args.duration)
    clip_dur = telem["duration_sec"]
    clip_end = args.start + clip_dur

    lyrics_entries = parse_lyrics_md(args.lyrics)
    segments = []
    if args.timeline and os.path.exists(args.timeline):
        with open(args.timeline, "r", encoding="utf-8") as f:
            segments = json.load(f).get("segments", [])
    else:
        # Synthesize even vocal segments from LYRICS.md if audio_timeline.json isn't present
        vocs = [e for e in lyrics_entries if not e["is_chop"]]
        step = clip_dur / max(1, len(vocs))
        for i, e in enumerate(vocs):
            segments.append({"start": args.start + i * step, "end": args.start + (i + 1) * step, "text": e["text"]})

    aligned_vocals, drop_text, outro_text = align_segments_with_lyrics(segments, lyrics_entries, args.start, clip_end)
    units = build_dynamic_units(aligned_vocals, drop_text, outro_text, clip_dur, telem["beat_sec"], args.target_objects)
    units = snap_boundaries_to_beats(units, telem["beat_timestamps"])

    n_obj = len(units)
    baseline_sec = round(clip_dur / max(1, n_obj), 3)
    baseline_beats = round(baseline_sec / telem["beat_sec"], 2)

    recent_ids = []
    slots = []
    prev_shape = None
    for idx, u in enumerate(units):
        shape = choose_shape_for_unit(u, idx, n_obj, recent_ids)
        recent_ids.append(shape["id"])

        s0, s1 = u["start"], u["end"]
        dur = round(s1 - s0, 3)
        slot_beats = round(dur / telem["beat_sec"], 2)

        if idx == 0:
            t_beats = 0.0
            freeze_s = 0.0
            tr_start = 0.0
            tr_end = round(min(0.85, s0 + dur * 0.22), 3)
            fold_name = "initial_sheet_fold"
            because = f"Flat single square folds on opening beats into {shape['name']} to establish containment around '{u['lyric']}'."
        else:
            t_beats = 2.0 if slot_beats >= 6.5 else 1.5
            tr_dur = min(dur * 0.42, t_beats * telem["beat_sec"])
            freeze_s = round(max(0.0, s0 - 0.14), 3)
            tr_start = s0
            tr_end = round(s0 + tr_dur, 3)
            pair = (prev_shape["id"], shape["id"])
            if pair in TRANSITION_MAP:
                fold_name, crease_desc = TRANSITION_MAP[pair]
            else:
                fold_name = shape["default_fold"]
                crease_desc = f"Continuous sheet relaxes {prev_shape['name']} creases and refolds along shared center hinges into {shape['name']}."
            because = (
                f"Folds from {prev_shape['name']} into {shape['name']} ({t_beats} beats) "
                f"BECAUSE story shifts to '{u['lyric']}'. {crease_desc}"
            )

        hero_start = tr_end
        hero_end = s1
        hero_beats = [b for b in telem["beat_timestamps"] if hero_start - 0.02 <= b <= hero_end + 0.02]
        rms_n = window_mean(telem["rms_times"], telem["rms_norm"], s0, s1)
        rms_r = window_mean(telem["rms_times"], telem["rms_raw"], s0, s1)
        cent = window_mean(telem["rms_times"], telem["centroid"], s0, s1)
        sub_pk = float(np.max(telem["sub_bass_norm"][(telem["stft_times"] >= s0) & (telem["stft_times"] <= s1)])) if np.any((telem["stft_times"] >= s0) & (telem["stft_times"] <= s1)) else 0.0
        voc_r = window_mean(telem["stft_times"], telem["vocal_ratio"], s0, s1)

        slots.append({
            "index": idx + 1,
            "shape_id": shape["id"],
            "shape_name": shape["name"],
            "story_role": shape["role"],
            "kind": u["kind"],
            "section": u["section"],
            "lyric": u["lyric"],
            "compound_clauses": u["compound_clauses"],
            "slot_start": round(s0, 3),
            "slot_end": round(s1, 3),
            "slot_duration": dur,
            "slot_beats": slot_beats,
            "elastic_ratio_vs_avg": round(dur / max(1e-6, baseline_sec), 2),
            "freeze_start": freeze_s,
            "transition_in_start": round(tr_start, 3),
            "transition_in_end": round(tr_end, 3),
            "transition_beats": t_beats,
            "transition_fold_name": fold_name,
            "hero_anim_start": round(hero_start, 3),
            "hero_anim_end": round(hero_end, 3),
            "hero_beat_timestamps": hero_beats,
            "avg_rms_raw": round(rms_r, 4),
            "avg_rms_norm": round(rms_n, 3),
            "energy_tier": classify_energy(rms_n),
            "spectral_centroid_hz": round(cent, 1),
            "vocal_band_ratio": round(voc_r, 3),
            "sub_bass_peak": round(sub_pk, 3),
            "because_link": because,
        })
        prev_shape = shape

    analysis = {
        "source": {
            "audio_path": args.audio,
            "lyrics_path": args.lyrics,
            "timeline_path": args.timeline,
            "clip_offset_sec": args.start,
            "clip_duration_sec": clip_dur,
        },
        "global_acoustics": {
            "bpm": telem["bpm"],
            "beat_sec": telem["beat_sec"],
            "bar_sec": telem["bar_sec"],
            "total_beats_in_clip": round(clip_dur / telem["beat_sec"], 2),
            "beat_timestamps": telem["beat_timestamps"],
            "downbeat_timestamps": telem["downbeat_timestamps"],
            "onset_peaks": telem["onset_peaks"],
        },
        "budget_summary": {
            "derivation_mode": "manual_override" if args.target_objects else "dynamic_semantic_beat_rules",
            "total_objects": n_obj,
            "baseline_sec_per_object": baseline_sec,
            "baseline_beats_per_object": baseline_beats,
        },
        "slots": slots,
    }

    json_path = os.path.join(args.out, "origami_story_analysis.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(analysis, f, indent=2)

    # Human-readable Director's Story Brief
    md = [
        "# Origami Story Director — Automated Lyrics & Beat Storyboard Brief",
        "",
        f"- **Audio:** `{os.path.basename(args.audio)}` (`{args.start:.2f}s` -> `{args.start + clip_dur:.2f}s`, duration `{clip_dur:.2f}s`)",
        f"- **Tempo & Grid:** `{telem['bpm']:.2f} BPM` (`1 beat = {telem['beat_sec']:.4f}s`, `1 bar = {telem['bar_sec']:.3f}s`, total `~{clip_dur / telem['beat_sec']:.1f} beats`)",
        f"- **Dynamically Derived Objects (`N`):** `{n_obj}` (`mode: {analysis['budget_summary']['derivation_mode']}`)",
        f"- **Baseline Slot Budget (`T_total / N`):** `{baseline_sec:.2f}s` (`~{baseline_beats:.1f} beats`) per object — elastically warped per phrase/idiom on the beat grid",
        "",
        "## Beat-Budgeted Single-Sheet Story Slots",
        "",
        "| # | Window (Beats) | Transition In | Hero Window (Beat Pulses) | Shape | Energy | Lyric / Drop |",
        "| :-: | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for s in slots:
        tr_str = "Opening Settle" if s["index"] == 1 else f"`{s['transition_in_start']:.2f}s->{s['transition_in_end']:.2f}s` (`{s['transition_beats']}b` {s['transition_fold_name']})"
        md.append(
            f"| **{s['index']}** | `{s['slot_start']:.2f}s-{s['slot_end']:.2f}s` (`{s['slot_beats']}b`, {s['elastic_ratio_vs_avg']}x avg) | "
            f"{tr_str} | `{s['hero_anim_start']:.2f}s->{s['hero_anim_end']:.2f}s` ({len(s['hero_beat_timestamps'])} beats) | "
            f"**{s['shape_name']}** | `{s['energy_tier']}` (RMS {s['avg_rms_raw']:.3f}) | {s['lyric']} |"
        )
    md.extend(["", "## Causal Single-Sheet Continuity ('Because' Chain)", ""])
    for s in slots:
        md.append(f"- **Stage {s['index']} — {s['shape_name']}:** {s['because_link']}")

    brief_path = os.path.join(args.out, "origami_story_brief.md")
    with open(brief_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")

    print(f"[OK] Derived N={n_obj} dynamic objects | Baseline={baseline_sec:.2f}s ({baseline_beats:.1f}b) @ {telem['bpm']:.2f} BPM", flush=True)
    print(f"[OK] Wrote {json_path}", flush=True)
    print(f"[OK] Wrote {brief_path}", flush=True)


if __name__ == "__main__":
    main()
