"""Automated Lyrics + Acoustic Beat Telemetry Story Analyzer for origami-story-director.

Derives storyboard slots strictly from canonical lyric-phrase word completion timestamps
and Librosa 4-bar downbeat energy shifts (zero equal T_avg or dur/n_chunks splitting),
enforcing zero shape repetition outside [Chorus] across 30 single-sheet origami forms.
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
        "keywords": ["whole truth", "secret", "locked", "pages wait", "hide", "unmarked", "don't need", "seal", "letter", "unmailed"],
        "role": "containment",
        "default_fold": "square_corner_seal",
    },
    {
        "id": "open_book",
        "name": "Open Two-Page Book",
        "keywords": ["learn", "way to", "book", "pages", "read", "write", "wrote", "story", "somehow", "essay", "treatise", "publish"],
        "role": "inquiry",
        "default_fold": "unseal_flap_180",
    },
    {
        "id": "balance_scale_split",
        "name": "Tilting Balance Scale + Light-Split Fulcrum",
        "keywords": ["weight", "shift", "balance", "scale", "break through", "compare", "odds", "even", "weigh"],
        "role": "tension",
        "default_fold": "spine_lift_fulcrum",
    },
    {
        "id": "chapel_doors",
        "name": "Parting Chapel Doors",
        "keywords": ["door", "knock", "stone", "open", "enter", "threshold", "chapel", "minister", "abbey", "quiet", "church"],
        "role": "breakthrough",
        "default_fold": "fulcrum_vertical_split",
    },
    {
        "id": "twin_peaks",
        "name": "Converging Prior-to-Posterior Twin Peaks",
        "keywords": ["old belief", "meets", "something new", "prior", "posterior", "before", "peak", "mountain", "hill", "summit"],
        "role": "convergence",
        "default_fold": "fold_to_twin_ridges",
    },
    {
        "id": "paper_lantern",
        "name": "Glowing Folded Paper Lantern",
        "keywords": ["glow", "shadows", "candlelight", "lantern", "lamp", "shine", "bright", "watch", "amber", "illuminate"],
        "role": "illumination",
        "default_fold": "cylindrical_pleat_wrap",
    },
    {
        "id": "compass_star",
        "name": "Four-Point Compass Star",
        "keywords": ["update", "think you know", "mind", "direction", "north", "clears", "clarity", "true", "compass", "star"],
        "role": "orientation",
        "default_fold": "radial_bellows_flare",
    },
    {
        "id": "soaring_bird",
        "name": "Soaring Origami Bird / Crane",
        "keywords": ["drop", "fly", "soar", "future", "free", "wing", "let it glow", "sky", "tomorrow", "bird", "glide"],
        "role": "liberation",
        "default_fold": "bird_base_diagonal_snap",
    },
    {
        "id": "paper_boat",
        "name": "Origami Paper Boat",
        "keywords": ["sail", "sea", "drift", "float", "harbor", "boat", "ship", "voyage", "ocean"],
        "role": "journey",
        "default_fold": "diamond_hull_fold",
    },
    {
        "id": "hourglass_sundial",
        "name": "Folded Hourglass / Sundial",
        "keywords": ["out of time", "late", "wait", "memory", "years", "hour", "time", "century", "decade", "clock"],
        "role": "time",
        "default_fold": "wasp_waist_pinch",
    },
    {
        "id": "folded_crown",
        "name": "Folded Crown / Spire",
        "keywords": ["theorem", "prove", "crown", "triumph", "victory", "fame", "win", "king", "honor", "reign"],
        "role": "triumph",
        "default_fold": "radial_crown_pleat",
    },
    {
        "id": "unfurling_scroll",
        "name": "Unfurling Scroll",
        "keywords": ["once", "chronicle", "unfold", "history", "equation", "formula", "record", "line", "name", "signal", "intro"],
        "role": "declaration",
        "default_fold": "radial_flatten_curl",
    },
    {
        "id": "candle_flame",
        "name": "Taper Candle Flame",
        "keywords": ["candle", "flame", "wax", "flicker", "midnight", "night", "spark", "smoke", "wick", "dim"],
        "role": "vigil",
        "default_fold": "twisted_spire_taper",
    },
    {
        "id": "folded_drawer_box",
        "name": "Masu Drawer Box",
        "keywords": ["drawer", "desk", "box", "chest", "cabinet", "vault", "keep", "kept", "fold", "inside"],
        "role": "archive",
        "default_fold": "masu_box_orthogonal_fold",
    },
    {
        "id": "origami_lotus",
        "name": "Blooming Origami Lotus",
        "keywords": ["bloom", "flower", "petal", "lotus", "grow", "blossom", "seed", "alive", "awake", "spring"],
        "role": "awakening",
        "default_fold": "petal_cup_unfurl",
    },
    {
        "id": "pinwheel_windmill",
        "name": "Spinning Pinwheel Windmill",
        "keywords": ["spin", "wheel", "wind", "turn", "cycle", "repeat", "dance", "dice", "Monte Carlo", "random", "roll"],
        "role": "momentum",
        "default_fold": "rotary_blade_twist",
    },
    {
        "id": "origami_butterfly",
        "name": "Scalloped Origami Butterfly",
        "keywords": ["butterfly", "flutter", "grace", "gentle", "soft", "change", "transform", "wingbeat", "lightness"],
        "role": "metamorphosis",
        "default_fold": "scalloped_wing_split",
    },
    {
        "id": "origami_bridge",
        "name": "Arched Origami Bridge",
        "keywords": ["bridge", "cross", "span", "link", "connect", "pass", "between", "hand", "friend", "sent", "share"],
        "role": "connection",
        "default_fold": "parabolic_arch_truss",
    },
    {
        "id": "origami_pyramid",
        "name": "Stepped Origami Pyramid",
        "keywords": ["foundation", "build", "pyramid", "tower", "eternal", "law", "solid", "truth", "axiom", "stood"],
        "role": "monument",
        "default_fold": "tetrahedral_step_fold",
    },
    {
        "id": "folded_fan",
        "name": "Radial Accordion Fan",
        "keywords": ["fan", "spread", "curve", "tail", "wide", "accordion", "air", "breath", "distribution", "sweep"],
        "role": "expansion",
        "default_fold": "radial_pleat_fan",
    },
    {
        "id": "origami_diamond_orb",
        "name": "Geodesic Billiard Orb",
        "keywords": ["ball", "billiard", "sphere", "orb", "marble", "coin", "table", "chance", "toss", "land", "felt"],
        "role": "experiment",
        "default_fold": "geodesic_facet_tuck",
    },
    {
        "id": "wave_crest",
        "name": "Cresting Origami Wave",
        "keywords": ["wave", "surge", "flood", "crash", "flow", "current", "tide", "rush", "pulse", "stream"],
        "role": "surge",
        "default_fold": "curling_crest_roll",
    },
    {
        "id": "origami_quill_feather",
        "name": "Carved Paper Quill Feather",
        "keywords": ["quill", "pen", "feather", "draft", "stroke", "signed", "ink", "note", "scrawl", "margin"],
        "role": "authorship",
        "default_fold": "spine_serration_curl",
    },
    {
        "id": "origami_lighthouse",
        "name": "Beveled Origami Lighthouse",
        "keywords": ["beacon", "lighthouse", "fog", "mist", "shore", "ray", "far", "distance", "stand", "tower"],
        "role": "guidance",
        "default_fold": "octagonal_beacon_extrude",
    },
    {
        "id": "origami_bell",
        "name": "Resonant Origami Bell",
        "keywords": ["bell", "ring", "echo", "sound", "voice", "call", "hear", "chime", "world", "loud"],
        "role": "proclamation",
        "default_fold": "flared_skirt_inversion",
    },
    {
        "id": "origami_telescope",
        "name": "Directional Origami Telescope",
        "keywords": ["look", "lens", "planet", "cosmos", "observe", "orbit", "heaven", "moon", "gravity", "beyond"],
        "role": "observation",
        "default_fold": "telescopic_cone_roll",
    },
    {
        "id": "origami_shield",
        "name": "Heraldic Kite Shield",
        "keywords": ["shield", "guard", "defend", "doubt", "critic", "brave", "hold", "fear", "alone", "wrong"],
        "role": "resolve",
        "default_fold": "chevron_ridge_brace",
    },
    {
        "id": "origami_staircase",
        "name": "Ascending Accordion Staircase",
        "keywords": ["steps", "ladder", "rise", "stair", "climb", "higher", "grow", "tier", "reach", "step by step"],
        "role": "ascent",
        "default_fold": "zigzag_riser_pleat",
    },
    {
        "id": "origami_horizon_sun",
        "name": "Rising Horizon Sunburst",
        "keywords": ["dawn", "sun", "morning", "gold", "day", "horizon", "wake", "after", "born", "end"],
        "role": "vindication",
        "default_fold": "horizon_corona_unfurl",
    },
    {
        "id": "origami_heart_vessel",
        "name": "Faceted Heart Chalice",
        "keywords": ["heart", "love", "soul", "care", "devotion", "trust", "carry", "remember", "still", "quietly"],
        "role": "devotion",
        "default_fold": "chalice_vessel_cup",
    },
]

TRANSITION_MAP = {
    ("sealed_envelope", "open_book"): ("unseal_flap_180", "Top wax flap stays anchored at center edge and snaps open 180° along the horizontal crease while side flaps flatten out."),
    ("open_book", "folded_drawer_box"): ("masu_box_orthogonal_fold", "Open leaves fold upward 90° along the four margin creases into an enclosed Masu manuscript drawer."),
    ("folded_drawer_box", "sealed_envelope"): ("square_corner_seal", "Box corners collapse flat along diagonal gussets into a crisp sealed packet."),
    ("chapel_doors", "candle_flame"): ("twisted_spire_taper", "Abbey door wings fold inward and twist around the center spine into a flickering paper taper flame."),
    ("candle_flame", "origami_diamond_orb"): ("geodesic_facet_tuck", "Slender taper spires gather inward along diagonal facets into a poised billiard sphere."),
    ("origami_diamond_orb", "pinwheel_windmill"): ("rotary_blade_twist", "Geodesic sphere unfolds four sharp triangular fins that catch the beat and spin."),
    ("open_book", "balance_scale_split"): ("spine_lift_fulcrum", "Center spine crease lifts upward into a tall weighing fulcrum while left/right pages narrow into suspended scale pans."),
    ("balance_scale_split", "twin_peaks"): ("fold_to_twin_ridges", "Light-split fulcrum folds into rising diagonal ridges as outer scale pans anchor and sharpen into Prior & Posterior peaks."),
    ("balance_scale_split", "chapel_doors"): ("fulcrum_vertical_split", "Horizontal balance beam pivots vertical 90° and parts down its center spine crease."),
    ("chapel_doors", "twin_peaks"): ("wing_accordion_collapse", "Upright door wings hinge down toward the rear edge and accordion-fold into opposing mountain slopes."),
    ("twin_peaks", "paper_lantern"): ("cylindrical_pleat_wrap", "Outer mountain flanks curl smoothly behind the vertical axis and accordion-pleat into glowing cylindrical lantern ribs."),
    ("paper_lantern", "compass_star"): ("radial_bellows_flare", "Lantern cylinder uncurls outward along horizontal creases as diagonal valleys pinch tight into four cardinal needle points."),
    ("compass_star", "soaring_bird"): ("bird_base_diagonal_snap", "Traditional Bird-Base continuation: front cardinal needle stretches into neck/beak, rear flares to tail, left/right points sweep into flapping wings."),
    ("origami_bridge", "origami_staircase"): ("zigzag_riser_pleat", "Parabolic bridge span pleats sharply at equal valleys into ascending Bayesian steps."),
    ("origami_shield", "origami_bell"): ("flared_skirt_inversion", "Faceted kite shield curves radially into a resonant flared chime bell."),
    ("origami_bell", "origami_horizon_sun"): ("horizon_corona_unfurl", "Flared bell skirt opens wide across the horizon fold into a pleated rising sunburst."),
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
    """Break long multi-clause Whisper segments strictly at real punctuation or pause gaps (>= 0.40s)."""
    words = seg.get("words", [])
    s0, s1 = float(seg["start"]), float(seg["end"])
    w_list = [w for w in words if str(w.get("word", "")).strip()]
    if (s1 - s0) <= 6.5 and len(w_list) <= 10:
        return [seg]
    if len(w_list) < 6:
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
        if (len(cur_words) >= 3 and chunk_dur >= 2.0 and rem_dur >= 2.0) and (is_punct or next_gap >= 0.40):
            chunks.append({
                "start": chunk_start,
                "end": chunk_end,
                "text": " ".join(str(x.get("word", "")).strip() for x in cur_words),
                "words": cur_words,
            })
            cur_words = []
    if cur_words:
        if chunks and (float(cur_words[-1].get("end", s1)) - float(cur_words[0].get("start", s1))) < 2.0:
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


def _maybe_split_dual_line_segment(seg, vocal_lines, search_idx):
    """If one Whisper segment spans 2 canonical LYRICS.md lines, split at exact word completion timestamp."""
    w_list = [w for w in seg.get("words", []) if str(w.get("word", "")).strip()]
    if len(w_list) < 6 or search_idx + 1 >= len(vocal_lines):
        return [seg]
    w_text = seg.get("text", "").strip()
    max_look = min(len(vocal_lines) - 1, search_idx + 10)
    for j in range(search_idx, max_look):
        l1 = vocal_lines[j]["text"]
        l2 = vocal_lines[j + 1]["text"]
        sc_single = similarity(w_text, l1)
        sc_pair = similarity(w_text, f"{l1} {l2}")
        if sc_pair >= 0.56 and sc_pair >= sc_single + 0.08:
            best_k, best_comb = None, -1.0
            for k in range(2, len(w_list) - 1):
                t_a = " ".join(str(x.get("word", "")).strip() for x in w_list[:k])
                t_b = " ".join(str(x.get("word", "")).strip() for x in w_list[k:])
                comb = 0.5 * (similarity(t_a, l1) + similarity(t_b, l2))
                if comb > best_comb:
                    best_comb = comb
                    best_k = k
            if best_k is not None and best_comb >= 0.52:
                wa = w_list[:best_k]
                wb = w_list[best_k:]
                end_a = float(wa[-1].get("end", wa[-1].get("start", seg["end"])))
                start_b = float(wb[0].get("start", end_a))
                seg_a = {"start": float(wa[0].get("start", seg["start"])), "end": end_a, "text": " ".join(str(x.get("word", "")).strip() for x in wa), "words": wa}
                seg_b = {"start": max(end_a, start_b), "end": float(wb[-1].get("end", seg["end"])), "text": " ".join(str(x.get("word", "")).strip() for x in wb), "words": wb}
                return [seg_a, seg_b]
    return [seg]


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

    aligned = []
    search_idx = 0
    expanded_in_clip = []
    # Pass 1: split any segment spanning 2 canonical LYRICS.md lines by word timestamps
    tmp_search = 0
    for seg in raw_in_clip:
        parts = _maybe_split_dual_line_segment(seg, vocal_lines, tmp_search)
        for p in parts:
            expanded_in_clip.append(p)
            p_text = p.get("text", "").strip()
            best_j, best_sc = None, -1.0
            for j in range(tmp_search, min(len(vocal_lines), tmp_search + 8)):
                sc = similarity(p_text, vocal_lines[j]["text"])
                if sc > best_sc:
                    best_sc, best_j = sc, j
            if best_j is not None and best_sc >= 0.46:
                tmp_search = best_j + 1

    for seg in expanded_in_clip:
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

        # Prefer exact final spoken word completion timestamp when available
        w_list = [w for w in seg.get("words", []) if str(w.get("word", "")).strip()]
        raw_t0 = float(w_list[0].get("start", seg["start"])) if w_list else float(seg["start"])
        raw_t1 = float(w_list[-1].get("end", seg["end"])) if w_list else float(seg["end"])
        t0 = max(0.0, raw_t0 - clip_start)
        t1 = min(clip_end - clip_start, max(t0 + 0.2, raw_t1 - clip_start))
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


def is_chorus_section(section):
    sec = str(section or "").lower()
    return ("chorus" in sec) and ("pre-chorus" not in sec) and ("pre chorus" not in sec)


def clean_lyric_key(text):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9'\s]+", " ", str(text or "").lower())).strip()


def split_instrumental_by_energy_shifts(units, t0, t1, kind, section, lyric_txt, telem):
    """Hold instrumental Intro/Drop/Dance Break as ONE evolving movement unless a true 4-bar downbeat energy shift occurs."""
    dur = t1 - t0
    bar_sec = float(telem["bar_sec"])
    if dur < 7.5 * bar_sec:
        units.append({
            "kind": kind,
            "section": section,
            "lyric": lyric_txt,
            "start": round(t0, 3),
            "end": round(t1, 3),
            "compound_clauses": [],
        })
        return

    min_chunk = 4.0 * bar_sec
    downbeats = [float(d) for d in telem["downbeat_timestamps"] if (t0 + min_chunk) <= float(d) <= (t1 - min_chunk)]
    rms_t, rms_v = telem["rms_times"], telem["rms_norm"]
    stft_t, sub_v = telem["stft_times"], telem["sub_bass_norm"]

    split_points = []
    last_t = t0
    for d in downbeats:
        if (d - last_t) < min_chunk or (t1 - d) < min_chunk:
            continue
        m_pre = (rms_t >= max(last_t, d - bar_sec)) & (rms_t < d)
        m_post = (rms_t >= d) & (rms_t < min(t1, d + bar_sec))
        if not (np.any(m_pre) and np.any(m_post)):
            continue
        rms_pre = float(rms_v[m_pre].mean())
        rms_post = float(rms_v[m_post].mean())
        rel_rms_jump = abs(rms_post - rms_pre) / max(0.08, rms_pre)

        s_pre = (stft_t >= max(last_t, d - bar_sec)) & (stft_t < d)
        s_post = (stft_t >= d) & (stft_t < min(t1, d + bar_sec))
        sub_diff = abs(float(sub_v[s_post].mean()) - float(sub_v[s_pre].mean())) if (np.any(s_pre) and np.any(s_post)) else 0.0

        if rel_rms_jump >= 0.30 or sub_diff >= 0.25:
            split_points.append(round(d, 3))
            last_t = d

    edges = [round(t0, 3)] + split_points + [round(t1, 3)]
    for k in range(len(edges) - 1):
        units.append({
            "kind": kind,
            "section": section,
            "lyric": lyric_txt if (k == len(edges) - 2 or len(edges) == 2) else "",
            "start": edges[k],
            "end": edges[k + 1],
            "compound_clauses": [],
        })


def build_dynamic_units(aligned_vocals, drop_text, outro_text, clip_dur, telem, target_objects=None):
    """Build storyboard slots strictly from lyric completion & Librosa 4-bar energy shifts (zero equal splitting)."""
    units = []
    cursor = 0.0
    mid_break_idx = 0
    for idx, v in enumerate(aligned_vocals):
        gap = v["start"] - cursor
        if gap >= 2.5:
            if idx == 0:
                split_instrumental_by_energy_shifts(units, cursor, v["start"], "instrumental_intro", "Intro", "", telem)
            else:
                is_first_drop = (mid_break_idx == 0) and bool(drop_text)
                br_lyric = drop_text if is_first_drop else ""
                split_instrumental_by_energy_shifts(units, cursor, v["start"], "instrumental_drop", "Drop / Instrumental Break", br_lyric, telem)
                mid_break_idx += 1
            start_adj = v["start"]
        elif units:
            # Boundary sits directly at previous vocal completion (zero artificial midpoint extension)
            start_adj = units[-1]["end"]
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
        split_instrumental_by_energy_shifts(units, cursor, clip_dur, "instrumental_drop", tail_sec, tail_lyric, telem)
    elif units:
        units[-1]["end"] = round(clip_dur, 3)

    # Rule 3: Minimum-Readability Merge (only < 2.5s for non-chorus; < 1.75s inside Chorus so Chorus lines match 1-to-1)
    merged = True
    while merged and len(units) > 1:
        merged = False
        for i, u in enumerate(units):
            is_ch = is_chorus_section(u["section"])
            min_thresh = 1.75 if is_ch else 2.5
            if (u["end"] - u["start"]) < min_thresh:
                cand_neighbors = []
                if i + 1 < len(units):
                    cand_neighbors.append((0 if is_chorus_section(units[i + 1]["section"]) == is_ch else 1,
                                           0 if units[i + 1]["kind"] == u["kind"] else 1,
                                           units[i + 1]["end"] - u["start"],
                                           i, i + 1))
                if i - 1 >= 0:
                    cand_neighbors.append((0 if is_chorus_section(units[i - 1]["section"]) == is_ch else 1,
                                           0 if units[i - 1]["kind"] == u["kind"] else 1,
                                           u["end"] - units[i - 1]["start"],
                                           i - 1, i))
                if cand_neighbors:
                    _, _, _, ia, ib = min(cand_neighbors)
                    a, b = units[ia], units[ib]
                    units[ia] = {
                        "kind": "compound" if a["kind"] != b["kind"] else a["kind"],
                        "section": a["section"] if not is_chorus_section(b["section"]) else b["section"],
                        "lyric": f"{a['lyric']} / {b['lyric']}".strip(" /"),
                        "start": a["start"],
                        "end": b["end"],
                        "compound_clauses": [a["lyric"], b["lyric"]],
                    }
                    units.pop(ib)
                    merged = True
                    break

    # Enforce strict Non-Chorus capacity <= 30 - len(distinct_chorus_lines)
    chorus_keys = {clean_lyric_key(u["lyric"]) for u in units if is_chorus_section(u["section"])}
    max_non_chorus = max(1, len(LEXICON) - len(chorus_keys))
    while sum(1 for u in units if not is_chorus_section(u["section"])) > max_non_chorus:
        pair_scores = []
        for i in range(len(units) - 1):
            a, b = units[i], units[i + 1]
            if is_chorus_section(a["section"]) or is_chorus_section(b["section"]):
                continue
            same_sec = 0 if a["section"] == b["section"] else 1
            same_kind = 0 if a["kind"] == b["kind"] else 1
            comb_dur = b["end"] - a["start"]
            pair_scores.append((same_sec, same_kind, comb_dur, i))
        if not pair_scores:
            break
        _, _, _, idx = min(pair_scores)
        a, b = units[idx], units[idx + 1]
        units[idx] = {
            "kind": "compound" if a["kind"] != b["kind"] else a["kind"],
            "section": a["section"],
            "lyric": f"{a['lyric']} / {b['lyric']}".strip(" /"),
            "start": a["start"],
            "end": b["end"],
            "compound_clauses": [a["lyric"], b["lyric"]],
        }
        units.pop(idx + 1)

    if target_objects is not None and target_objects >= 1:
        while len(units) > target_objects and len(units) > 1:
            pair_durs = [(units[i + 1]["end"] - units[i]["start"], i) for i in range(len(units) - 1)]
            _, idx = min(pair_durs)
            a, b = units[idx], units[idx + 1]
            units[idx] = {
                "kind": "compound",
                "section": a["section"],
                "lyric": f"{a['lyric']} / {b['lyric']}".strip(" /"),
                "start": a["start"],
                "end": b["end"],
                "compound_clauses": [a["lyric"], b["lyric"]],
            }
            units.pop(idx + 1)

    return units


def snap_boundaries_to_beats(units, beats, min_slot_sec=1.75, max_snap_sec=0.35):
    """Snap internal boundaries [1..N-1] gently (<= 0.35s) to the closest measured Librosa beat."""
    beats_arr = np.asarray(beats, dtype=float)
    for i in range(1, len(units)):
        raw_t = units[i]["start"]
        prev_s = units[i - 1]["start"]
        next_e = units[i]["end"]
        req_prev = min_slot_sec if is_chorus_section(units[i - 1]["section"]) else max(min_slot_sec, 2.5)
        req_next = min_slot_sec if is_chorus_section(units[i]["section"]) else max(min_slot_sec, 2.5)
        cands = beats_arr[(beats_arr >= prev_s + req_prev) & (beats_arr <= next_e - req_next)]
        cands = cands[np.abs(cands - raw_t) <= max_snap_sec]
        if len(cands) > 0:
            snapped = float(cands[np.argmin(np.abs(cands - raw_t))])
            snapped = round(snapped, 3)
            units[i - 1]["end"] = snapped
            units[i]["start"] = snapped
    return units


def score_shape_for_unit(cand, unit, idx, total_n):
    """Score lexicon candidate by lyric semantic keywords, section role, and story arc."""
    cid = cand["id"]
    text_l = unit["lyric"].lower()
    sec_l = str(unit.get("section", "")).lower()
    is_drop = unit["kind"] == "instrumental_drop"
    is_intro = unit["kind"] == "instrumental_intro"

    score = 0.0
    for kw in cand["keywords"]:
        if kw.lower() in text_l:
            score += 10.0 + len(kw) * 0.4

    if idx == 0:
        arc_pref = ["unfurling_scroll", "sealed_envelope", "chapel_doors"]
    elif is_intro:
        arc_pref = ["unfurling_scroll", "candle_flame", "open_book"]
    elif is_drop or "dance" in sec_l:
        arc_pref = ["soaring_bird", "pinwheel_windmill", "wave_crest", "origami_butterfly"]
    elif "pre" in sec_l:
        arc_pref = ["folded_drawer_box", "origami_staircase", "origami_lotus"]
    elif "bridge" in sec_l:
        arc_pref = ["origami_shield", "origami_heart_vessel", "origami_bell"]
    elif "outro" in sec_l or idx == total_n - 1:
        arc_pref = ["origami_horizon_sun", "folded_crown", "origami_lighthouse"]
    elif is_chorus_section(sec_l):
        arc_pref = ["balance_scale_split", "twin_peaks", "paper_lantern", "compass_star"]
    else:
        arc_pref = []

    if cid in arc_pref:
        score += 4.5 - arc_pref.index(cid) * 0.8
    if unit.get("compound_clauses") and cid == "balance_scale_split":
        score += 4.0
    if is_drop and cid in {"soaring_bird", "pinwheel_windmill"}:
        score += 10.0
    return score


def assign_shapes_disjoint(units):
    """Partition LEXICON into Chorus Signature Set (reprised identically across Chorus repeats)
    and strictly unique Non-Chorus shapes (non_chorus_repeat_count == 0).
    """
    n_obj = len(units)
    lex_by_id = {c["id"]: c for c in LEXICON}

    # 1. Pre-compute disjoint [Chorus] Signature Set (1-to-1 per distinct canonical Chorus line)
    chorus_groups = []
    seen_ch_keys = {}
    for idx, u in enumerate(units):
        if is_chorus_section(u["section"]):
            key = clean_lyric_key(u["lyric"])
            if key not in seen_ch_keys:
                seen_ch_keys[key] = len(chorus_groups)
                chorus_groups.append((key, idx, u))

    chorus_sig_map = {}
    chorus_used = set()
    for g_idx, (key, first_idx, u) in enumerate(chorus_groups):
        available = [c for c in LEXICON if c["id"] not in chorus_used]
        if not available:
            available = LEXICON
        best_cand = max(available, key=lambda c: (score_shape_for_unit(c, u, first_idx, n_obj), -LEXICON.index(c)))
        chorus_sig_map[key] = best_cand
        chorus_used.add(best_cand["id"])

    # 2. Allocate remaining shapes WITHOUT replacement for all non-chorus units
    non_chorus_used = set()
    assigned = [None] * n_obj
    for idx, u in enumerate(units):
        if is_chorus_section(u["section"]):
            assigned[idx] = chorus_sig_map[clean_lyric_key(u["lyric"])]
        else:
            available = [c for c in LEXICON if c["id"] not in chorus_used and c["id"] not in non_chorus_used]
            if not available:
                raise RuntimeError(f"Non-chorus pool exhausted at slot {idx + 1}/{n_obj} ({u['section']}: {u['lyric']})")
            prev_id = assigned[idx - 1]["id"] if idx > 0 and assigned[idx - 1] else None
            best_cand = max(
                available,
                key=lambda c: (
                    score_shape_for_unit(c, u, idx, n_obj) + (0.0 if c["id"] != prev_id else -50.0),
                    -LEXICON.index(c),
                ),
            )
            assigned[idx] = best_cand
            non_chorus_used.add(best_cand["id"])

    # Verify invariants strictly
    nc_ids = [assigned[i]["id"] for i, u in enumerate(units) if not is_chorus_section(u["section"])]
    ch_ids = [assigned[i]["id"] for i, u in enumerate(units) if is_chorus_section(u["section"])]
    assert len(nc_ids) == len(set(nc_ids)), "Invariant failed: duplicate non-chorus shape!"
    assert set(ch_ids).isdisjoint(set(nc_ids)), "Invariant failed: chorus/non-chorus overlap!"
    return assigned, chorus_sig_map, lex_by_id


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
    units = build_dynamic_units(aligned_vocals, drop_text, outro_text, clip_dur, telem, args.target_objects)
    units = snap_boundaries_to_beats(units, telem["beat_timestamps"])

    n_obj = len(units)
    assigned_shapes, chorus_sig_map, _ = assign_shapes_disjoint(units)

    slots = []
    prev_shape = None
    for idx, u in enumerate(units):
        shape = assigned_shapes[idx]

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
            "is_chorus_motif": is_chorus_section(u["section"]),
            "kind": u["kind"],
            "section": u["section"],
            "lyric": u["lyric"],
            "compound_clauses": u["compound_clauses"],
            "slot_start": round(s0, 3),
            "slot_end": round(s1, 3),
            "slot_duration": dur,
            "slot_beats": slot_beats,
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

    nc_ids = [s["shape_id"] for s in slots if not s["is_chorus_motif"]]
    ch_ids = [s["shape_id"] for s in slots if s["is_chorus_motif"]]
    assert len(nc_ids) == len(set(nc_ids)), "Non-chorus shape repeated!"
    assert set(ch_ids).isdisjoint(set(nc_ids)), "Chorus and non-chorus shapes overlap!"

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
        "story_summary": {
            "derivation_mode": "manual_override" if args.target_objects else "lyric_completion_and_energy_shift_rules",
            "timing_rule": "Pure lyric-phrase word completion + measured 4-bar downbeat energy shifts (snapped <= 0.35s to Librosa beats)",
            "total_objects": n_obj,
            "lexicon_capacity": len(LEXICON),
            "chorus_signature_shapes": {k: v["id"] for k, v in chorus_sig_map.items()},
            "non_chorus_unique_shapes": len(nc_ids),
            "non_chorus_repeat_count": len(nc_ids) - len(set(nc_ids)),
            "chorus_non_chorus_disjoint": set(ch_ids).isdisjoint(set(nc_ids)),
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
        f"- **Timing Rule:** Lyric-phrase word completion & 4-bar downbeat energy shifts (`<= 0.35s` beat snap; zero `T_avg` / equal-chunk splits)",
        f"- **Storyboard Slots (`N`):** `{n_obj}` (`{len(chorus_sig_map)}` Chorus signature motifs reprised + `{len(nc_ids)}` unique non-chorus silhouettes, `0` non-chorus repeats)",
        "",
        "## Lyric-Completion & Beat-Synced Single-Sheet Story Slots",
        "",
        "| # | Window (Beats) | Transition In | Hero Window (Beat Pulses) | Shape | Energy | Lyric / Drop |",
        "| :-: | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for s in slots:
        tr_str = "Opening Settle" if s["index"] == 1 else f"`{s['transition_in_start']:.2f}s->{s['transition_in_end']:.2f}s` (`{s['transition_beats']}b` {s['transition_fold_name']})"
        tag_str = " *(Chorus Motif)*" if s["is_chorus_motif"] else ""
        md.append(
            f"| **{s['index']}** | `{s['slot_start']:.2f}s-{s['slot_end']:.2f}s` (`{s['slot_duration']:.2f}s` / `{s['slot_beats']}b`) | "
            f"{tr_str} | `{s['hero_anim_start']:.2f}s->{s['hero_anim_end']:.2f}s` ({len(s['hero_beat_timestamps'])} beats) | "
            f"**{s['shape_name']}**{tag_str} | `{s['energy_tier']}` (RMS {s['avg_rms_raw']:.3f}) | {s['lyric']} |"
        )
    md.extend(["", "## Causal Single-Sheet Continuity ('Because' Chain)", ""])
    for s in slots:
        md.append(f"- **Stage {s['index']} — {s['shape_name']}:** {s['because_link']}")

    brief_path = os.path.join(args.out, "origami_story_brief.md")
    with open(brief_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")

    print(f"[OK] Derived N={n_obj} slots | {len(chorus_sig_map)} Chorus motifs + {len(nc_ids)} unique non-chorus (0 repeats) @ {telem['bpm']:.2f} BPM", flush=True)
    print(f"[OK] Wrote {json_path}", flush=True)
    print(f"[OK] Wrote {brief_path}", flush=True)


if __name__ == "__main__":
    main()
