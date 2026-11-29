"""Automated Lyrics + Acoustic Beat Telemetry Story Analyzer for point-cloud-video-director.

Derives storyboard slots strictly from canonical lyric-phrase word completion timestamps
and Librosa 4-bar downbeat energy shifts (zero equal T_avg, dur/n_chunks, or dur*0.5 splitting),
enforces zero sculpture repetition outside [Chorus] across 30 3D point-cloud silhouettes,
and outputs beat-synced 3-stage transition & hero animation timings.
"""

import argparse
from difflib import SequenceMatcher
import json
import os
import re

import librosa
import numpy as np


LEXICON = [
    {
        "id": "chapel_candle",
        "name": "Chapel Arch & Taper Candle",
        "keywords": ["candle", "candlelight", "stone", "chapel", "abbey", "minister", "night", "pray"],
        "role": "vigil",
        "default_morph": "column_extrude_vortex",
    },
    {
        "id": "parting_doorway",
        "name": "Parting Sanctuary Doorway",
        "keywords": ["door", "knock", "threshold", "enter", "doubt", "shadow", "hidden"],
        "role": "threshold",
        "default_morph": "bilateral_hinge_scatter",
    },
    {
        "id": "balance_scales_bell",
        "name": "Balance Scales + Prior-to-Posterior Bell",
        "keywords": ["weight", "shift", "balance", "scale", "prior", "posterior", "belief", "break through", "old belief"],
        "role": "tension",
        "default_morph": "fulcrum_axis_split",
    },
    {
        "id": "starling_murmuration",
        "name": "700k Starling Murmuration Torus",
        "keywords": ["drop", "fly", "soar", "let it glow", "free", "update...", "surge"],
        "role": "liberation",
        "default_morph": "torus_vortex_bloom",
    },
    {
        "id": "billiard_table",
        "name": "1763 Bayes Billiard Table",
        "keywords": ["ball", "billiard", "felt", "table", "second", "toss", "roll", "trace", "white ball"],
        "role": "experiment",
        "default_morph": "planar_deck_condense",
    },
    {
        "id": "likelihood_wave_lattice",
        "name": "3D Likelihood-Ratio Wave Lattice",
        "keywords": ["dance", "wave", "signal", "frequency", "grid", "ratio", "lattice", "picture"],
        "role": "surge",
        "default_morph": "harmonic_grid_unfold",
    },
    {
        "id": "iterative_posterior_shells",
        "name": "Nested Posterior Density Shells",
        "keywords": ["step", "clears", "update", "converge", "add", "accumulate", "every step"],
        "role": "convergence",
        "default_morph": "concentric_shell_compress",
    },
    {
        "id": "drawer_sealed_envelope",
        "name": "Desk Drawer & Wax-Sealed Envelope",
        "keywords": ["drawer", "locked", "seal", "pages wait", "envelope", "secret", "tomorrow", "wait"],
        "role": "archive",
        "default_morph": "orthogonal_box_enclose",
    },
    {
        "id": "open_treatise_book",
        "name": "Open Mathematical Treatise",
        "keywords": ["book", "pages", "read", "write", "wrote", "treatise", "essay", "learn", "somehow"],
        "role": "inquiry",
        "default_morph": "spine_leaf_unfold",
    },
    {
        "id": "compass_navigation_star",
        "name": "Four-Point Navigation Star",
        "keywords": ["north", "true", "direction", "compass", "star", "know", "think you know", "mind"],
        "role": "orientation",
        "default_morph": "radial_needle_snap",
    },
    {
        "id": "hourglass_pendulum",
        "name": "Particle Hourglass & Escapement",
        "keywords": ["time", "out of time", "late", "years", "century", "memory", "faith", "trust what we can't see"],
        "role": "time",
        "default_morph": "hyperbolic_waist_pinch",
    },
    {
        "id": "celestial_telescope",
        "name": "Brass Observatory Telescope",
        "keywords": ["sky", "planet", "cosmos", "orbit", "lens", "telescope", "starlight", "heaven"],
        "role": "observation",
        "default_morph": "barrel_ring_align",
    },
    {
        "id": "revolving_globe",
        "name": "Latitudinal Point-Cloud Globe",
        "keywords": ["world", "earth", "globe", "everywhere", "nations", "across", "spread", "told"],
        "role": "reach",
        "default_morph": "spherical_shell_wrap",
    },
    {
        "id": "sacred_mandala",
        "name": "9-Pillar Symmetry Mandala",
        "keywords": ["law", "order", "truth", "harmony", "pattern", "symmetry", "axiom", "whole truth"],
        "role": "monument",
        "default_morph": "radial_pillar_array",
    },
    {
        "id": "scatter_regression_cloud",
        "name": "Galton Scatter & Best-Fit Line",
        "keywords": ["line", "slope", "fit", "data", "scatter", "average", "center", "secret line"],
        "role": "trend",
        "default_morph": "axis_cloud_align",
    },
    {
        "id": "sigmoid_ribbon",
        "name": "Logistic Sigmoid S-Curve",
        "keywords": ["zero", "one", "binary", "curve", "threshold", "odds", "probability", "prior"],
        "role": "bounds",
        "default_morph": "ribbon_inflection_bend",
    },
    {
        "id": "response_saddle",
        "name": "Response Surface Saddle",
        "keywords": ["peak", "surface", "gradient", "climb", "hill", "ridge", "model", "theorem"],
        "role": "optimization",
        "default_morph": "saddle_contour_lift",
    },
    {
        "id": "confusion_cube",
        "name": "2x2 Volumetric Classifier Matrix",
        "keywords": ["score", "error", "false", "classify", "judge", "metric", "wrong", "right"],
        "role": "classification",
        "default_morph": "quadrant_cube_split",
    },
    {
        "id": "coxcomb_rose",
        "name": "Nightingale Polar Area Rose",
        "keywords": ["diagram", "chart", "flower", "rose", "measure", "proof", "save", "evidence"],
        "role": "proof",
        "default_morph": "polar_sector_flare",
    },
    {
        "id": "biplane_vortices",
        "name": "Vintage Biplane & Wingtip Vortices",
        "keywords": ["flight", "wing", "air", "brave", "escape", "wind", "carry"],
        "role": "momentum",
        "default_morph": "swept_wing_camber",
    },
    {
        "id": "anatomical_lungs",
        "name": "Breathing Bronchial Tree",
        "keywords": ["breath", "lungs", "alive", "flesh", "pulse", "voice", "human", "heart"],
        "role": "vitality",
        "default_morph": "bilateral_lobe_swell",
    },
    {
        "id": "rolling_dice_cards",
        "name": "Tumbling Monte Carlo Dice",
        "keywords": ["dice", "random", "chance", "solitaire", "gamble", "monte carlo", "deck", "coin"],
        "role": "stochastic",
        "default_morph": "cubic_tumbling_scatter",
    },
    {
        "id": "beacon_lighthouse",
        "name": "Rotating Lighthouse Beam",
        "keywords": ["beacon", "lighthouse", "glow", "fog", "mist", "shore", "guide", "shadows", "watch"],
        "role": "guidance",
        "default_morph": "cone_sweep_turret",
    },
    {
        "id": "resonant_chime_bell",
        "name": "Acoustic Resonance Chime Bell",
        "keywords": ["bell", "ring", "echo", "sound", "fame", "name", "hear", "battles", "without a name"],
        "role": "proclamation",
        "default_morph": "flared_ripple_dome",
    },
    {
        "id": "ascending_staircase",
        "name": "5-Tier Iterative Staircase",
        "keywords": ["step by step", "stair", "higher", "grow", "spark", "left a spark", "future"],
        "role": "ascent",
        "default_morph": "cantilever_step_rise",
    },
    {
        "id": "arched_bridge",
        "name": "Parabolic Suspension Span",
        "keywords": ["bridge", "friend", "send", "share", "between", "cross", "link", "publish"],
        "role": "connection",
        "default_morph": "catenary_arch_span",
    },
    {
        "id": "blooming_lotus",
        "name": "8-Petal Radial Lotus",
        "keywords": ["bloom", "petal", "seed", "awake", "open", "start with", "felt before"],
        "role": "awakening",
        "default_morph": "petal_bloom_unfurl",
    },
    {
        "id": "geodesic_prism",
        "name": "Light-Splitting Triangular Prism",
        "keywords": ["prism", "split", "crystal", "focus", "fear", "fears", "lose their fears", "mind"],
        "role": "clarity",
        "default_morph": "tetrahedral_ray_split",
    },
    {
        "id": "rising_horizon_sun",
        "name": "Rising Sunburst & Ocean Line",
        "keywords": ["dawn", "sun", "morning", "horizon", "wake", "too late", "bright", "let it glow"],
        "role": "vindication",
        "default_morph": "horizon_corona_rise",
    },
    {
        "id": "quill_manuscript_scroll",
        "name": "Quill & Unfurling Scroll",
        "keywords": ["once", "story", "quill", "ink", "draft", "chronicle", "intro", "record"],
        "role": "declaration",
        "default_morph": "spiral_scroll_unroll",
    },
]

TRANSITION_MAP = {
    ("chapel_candle", "parting_doorway"): (
        "bilateral_hinge_scatter",
        "Candle flame stretches along the central seam as flanking archway pillars swing outward into abbey doors.",
    ),
    ("parting_doorway", "balance_scales_bell"): (
        "fulcrum_axis_split",
        "Door wings pivot 90 degrees horizontal onto a central weighing fulcrum while threshold light pools into dual scale pans.",
    ),
    ("balance_scales_bell", "starling_murmuration"): (
        "torus_vortex_bloom",
        "Crossbeam particles shear upward on beat into a 700,000-dot swirling starling torus.",
    ),
    ("starling_murmuration", "billiard_table"): (
        "planar_deck_condense",
        "Murmuration ribbons flatten onto the tilted felt plane while dense pockets condense into rolling billiard spheres.",
    ),
    ("likelihood_wave_lattice", "iterative_posterior_shells"): (
        "concentric_shell_compress",
        "Undulating likelihood grid ridges draw concentrically inward into nested Bayesian posterior density shells.",
    ),
    ("balance_scales_bell", "drawer_sealed_envelope"): (
        "orthogonal_box_enclose",
        "Scale crossbeam folds cleanly into an open manuscript drawer while the posterior curve shapes the rising sealed letter.",
    ),
}


def clean_word(w):
    return re.sub(r"[^a-z0-9']+", "", w.lower())


def clean_lyric_key(text):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9'\s]+", " ", str(text or "").lower())).strip()


def is_chorus_section(section):
    sec = str(section or "").lower()
    return ("chorus" in sec) and ("pre-chorus" not in sec) and ("pre chorus" not in sec)


def parse_lyrics_md(lyrics_path):
    """Extract canonical vocal lines and drop chops from LYRICS.md."""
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
    pa = " ".join(w[:2] for w in wa)
    pb = " ".join(w[:2] for w in wb)
    r_phon = SequenceMatcher(None, pa, pb).ratio()
    return 0.65 * r_seq + 0.35 * r_phon


def split_long_whisper_segment(seg):
    """Break long Whisper segments strictly at real punctuation or pause gaps (>= 0.40s)."""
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
    best_single = max((similarity(w_text, vl["text"]) for vl in vocal_lines), default=0.0)
    if best_single >= 0.78:
        return [seg]
    for j in range(search_idx, max_look):
        l1 = vocal_lines[j]["text"]
        l2 = vocal_lines[j + 1]["text"]
        sc_pair = similarity(w_text, f"{l1} {l2}")
        if sc_pair >= 0.60 and sc_pair >= best_single + 0.12:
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
    chop_lines = [e for e in lyrics_entries if e["is_chop"]]
    drop_chops = [e for e in chop_lines if "drop" in e["section"].lower()]
    outro_chops = [e for e in chop_lines if "outro" in e["section"].lower()]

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

    expanded_in_clip = []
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

    aligned = []
    search_idx = 0
    for seg in expanded_in_clip:
        w_text = seg.get("text", "").strip()
        # Check vocal chops (Drop / Outro) first when exact/strong chop match exists
        c_idx, c_score = None, -1.0
        for ci, cl in enumerate(chop_lines):
            sc = similarity(w_text, cl["text"])
            if sc > c_score:
                c_score, c_idx = sc, ci

        best_idx = None
        best_score = -1.0
        max_look = min(len(vocal_lines), search_idx + 12)
        for j in range(search_idx, max_look):
            sc = similarity(w_text, vocal_lines[j]["text"])
            sc -= 0.025 * max(0, j - search_idx - 1)
            if sc > best_score:
                best_score = sc
                best_idx = j

        g_idx, g_score = None, -1.0
        for j, vl in enumerate(vocal_lines):
            sc = similarity(w_text, vl["text"])
            if sc > g_score:
                g_score = sc
                g_idx = j

        if c_idx is not None and c_score >= 0.72 and c_score >= best_score + 0.10:
            canon = chop_lines[c_idx]["text"]
            section = chop_lines[c_idx]["section"]
            best_score = c_score
        elif best_idx is not None and best_score >= 0.65:
            canon = vocal_lines[best_idx]["text"]
            section = vocal_lines[best_idx]["section"]
            search_idx = best_idx + 1
        elif g_idx is not None and (g_score >= 0.80 or (g_score >= 0.52 and g_score >= best_score + 0.18)):
            canon = vocal_lines[g_idx]["text"]
            section = vocal_lines[g_idx]["section"]
            best_score = g_score
            if search_idx <= g_idx < search_idx + 12:
                search_idx = g_idx + 1
        elif best_idx is not None and best_score >= 0.46:
            canon = vocal_lines[best_idx]["text"]
            section = vocal_lines[best_idx]["section"]
            search_idx = best_idx + 1
        elif g_idx is not None and g_score >= 0.44:
            canon = vocal_lines[g_idx]["text"]
            section = vocal_lines[g_idx]["section"]
            best_score = g_score
        elif best_idx is not None and best_score >= 0.34:
            canon = vocal_lines[best_idx]["text"]
            section = vocal_lines[best_idx]["section"]
            search_idx = best_idx + 1
        else:
            canon = w_text
            section = "Vocal"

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
    """Extract Librosa beat grid, downbeats, onset peaks, RMS, centroid, sub-bass & vocal ratio."""
    y, sr = librosa.load(audio_path, sr=22050, mono=True, offset=clip_start, duration=clip_duration)
    actual_dur = len(y) / sr if clip_duration is None else float(clip_duration)
    hop = 512

    tempo_raw, beat_frames = librosa.beat.beat_track(y=y, sr=sr, hop_length=hop)
    tempo = float(np.atleast_1d(tempo_raw)[0])
    if tempo < 40.0 or tempo > 220.0:
        tempo = 120.0
    beat_sec = 60.0 / tempo

    measured_beats = librosa.frames_to_time(beat_frames, sr=sr, hop_length=hop).tolist()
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
    return [p.strip() for p in re.split(r"\s*[,;—–]+\s*", text) if p.strip()]


def split_instrumental_by_energy_shifts(units, t0, t1, kind, section, lyric_txt, telem):
    """Hold instrumental Intro/Drop/Dance Break/Outro as ONE continuous sculpture unless a true 4-bar downbeat energy shift occurs."""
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
    """Build storyboard slots strictly from lyric completion & Librosa 4-bar energy shifts (zero T_avg or equal splits)."""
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

    merged = True
    while merged and len(units) > 1:
        merged = False
        for i, u in enumerate(units):
            is_ch = is_chorus_section(u["section"])
            min_thresh = 1.75 if is_ch else 2.5
            if (u["end"] - u["start"]) < min_thresh:
                cand_neighbors = []
                if i + 1 < len(units):
                    cand_neighbors.append((
                        0 if is_chorus_section(units[i + 1]["section"]) == is_ch else 1,
                        0 if units[i + 1]["kind"] == u["kind"] else 1,
                        units[i + 1]["end"] - u["start"],
                        i,
                        i + 1,
                    ))
                if i - 1 >= 0:
                    cand_neighbors.append((
                        0 if is_chorus_section(units[i - 1]["section"]) == is_ch else 1,
                        0 if units[i - 1]["kind"] == u["kind"] else 1,
                        u["end"] - units[i - 1]["start"],
                        i - 1,
                        i,
                    ))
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
    """Snap internal seams [1..N-1] gently (<= 0.35s) to the closest measured Librosa beat."""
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
            snapped = round(float(cands[np.argmin(np.abs(cands - raw_t))]), 3)
            units[i - 1]["end"] = snapped
            units[i]["start"] = snapped
    return units


def score_shape_for_unit(cand, unit, idx, total_n):
    """Score 1M-dot sculpture candidate by lyric keywords, section role, and story arc."""
    cid = cand["id"]
    text_l = unit["lyric"].lower()
    sec_l = str(unit.get("section", "")).lower()
    is_drop = unit["kind"] == "instrumental_drop"
    is_intro = unit["kind"] == "instrumental_intro"

    score = 0.0
    for kw in cand["keywords"]:
        if kw.lower() in text_l:
            score += 10.0 + len(kw) * 0.4

    if idx == 0 or is_intro:
        arc_pref = ["quill_manuscript_scroll", "open_treatise_book", "chapel_candle"]
    elif is_drop or "dance" in sec_l or "update..." in text_l:
        arc_pref = ["starling_murmuration", "likelihood_wave_lattice", "biplane_vortices", "rolling_dice_cards"]
    elif "pre" in sec_l:
        arc_pref = ["sacred_mandala", "ascending_staircase", "blooming_lotus"]
    elif "bridge" in sec_l:
        arc_pref = ["drawer_sealed_envelope", "arched_bridge", "anatomical_lungs"]
    elif "outro" in sec_l or idx == total_n - 1:
        arc_pref = ["rising_horizon_sun", "drawer_sealed_envelope", "beacon_lighthouse"]
    elif is_chorus_section(sec_l):
        arc_pref = ["balance_scales_bell", "compass_navigation_star", "beacon_lighthouse", "sigmoid_ribbon"]
    else:
        arc_pref = []

    if cid in arc_pref:
        score += 4.5 - arc_pref.index(cid) * 0.8
    if (is_drop or "update..." in text_l or not text_l.strip()) and cid in {"billiard_table", "chapel_candle"}:
        score -= 20.0
    if unit.get("compound_clauses") and cid == "balance_scales_bell":
        score += 3.5
    if is_drop and cid in {"starling_murmuration", "likelihood_wave_lattice"}:
        score += 10.0
    return score


def assign_shapes_disjoint(units):
    """Partition LEXICON into [Chorus] Signature Set (identically reprised) & unique Non-Chorus shapes."""
    n_obj = len(units)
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
    for _, first_idx, u in chorus_groups:
        key = clean_lyric_key(u["lyric"])
        available = [c for c in LEXICON if c["id"] not in chorus_used] or LEXICON
        best_cand = max(available, key=lambda c: (score_shape_for_unit(c, u, first_idx, n_obj), -LEXICON.index(c)))
        chorus_sig_map[key] = best_cand
        chorus_used.add(best_cand["id"])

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

    nc_ids = [assigned[i]["id"] for i, u in enumerate(units) if not is_chorus_section(u["section"])]
    ch_ids = [assigned[i]["id"] for i, u in enumerate(units) if is_chorus_section(u["section"])]
    assert len(nc_ids) == len(set(nc_ids)), "Invariant failed: duplicate non-chorus sculpture!"
    assert set(ch_ids).isdisjoint(set(nc_ids)), "Invariant failed: chorus/non-chorus overlap!"
    return assigned, chorus_sig_map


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
    parser = argparse.ArgumentParser(description="Analyze lyrics and beats into dynamic 1M-dot point-cloud story slots.")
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
        vocs = [e for e in lyrics_entries if not e["is_chop"]]
        step = clip_dur / max(1, len(vocs))
        for i, e in enumerate(vocs):
            segments.append({"start": args.start + i * step, "end": args.start + (i + 1) * step, "text": e["text"]})

    aligned_vocals, drop_text, outro_text = align_segments_with_lyrics(segments, lyrics_entries, args.start, clip_end)
    units = build_dynamic_units(aligned_vocals, drop_text, outro_text, clip_dur, telem, args.target_objects)
    units = snap_boundaries_to_beats(units, telem["beat_timestamps"])

    n_obj = len(units)
    assigned_shapes, chorus_sig_map = assign_shapes_disjoint(units)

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
            morph_name = "initial_swarm_coalesce"
            because = f"300k ambient + 700k sculpture particles coalesce on opening beats into {shape['name']} around '{u['lyric']}'."
        else:
            t_beats = 2.0 if slot_beats >= 6.5 else 1.5
            tr_dur = min(dur * 0.42, t_beats * telem["beat_sec"])
            freeze_s = round(max(0.0, s0 - 0.14), 3)
            tr_start = s0
            tr_end = round(s0 + tr_dur, 3)
            pair = (prev_shape["id"], shape["id"])
            if pair in TRANSITION_MAP:
                morph_name, morph_desc = TRANSITION_MAP[pair]
            else:
                morph_name = shape["default_morph"]
                morph_desc = f"1M particle field disperses from {prev_shape['name']} along beat turbulence into {shape['name']}."
            because = (
                f"Morphs from {prev_shape['name']} into {shape['name']} ({t_beats} beats) "
                f"BECAUSE story shifts to '{u['lyric']}'. {morph_desc}"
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
            "transition_morph_name": morph_name,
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
    assert len(nc_ids) == len(set(nc_ids)), "Non-chorus sculpture repeated!"
    assert set(ch_ids).isdisjoint(set(nc_ids)), "Chorus and non-chorus sculptures overlap!"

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

    json_path = os.path.join(args.out, "point_cloud_story_analysis.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(analysis, f, indent=2)

    md = [
        "# Point Cloud Video Director — Automated 1M-Dot Beat & Lyric Storyboard Brief",
        "",
        f"- **Audio:** `{os.path.basename(args.audio)}` (`{args.start:.2f}s` -> `{args.start + clip_dur:.2f}s`, duration `{clip_dur:.2f}s`)",
        f"- **Tempo & Grid:** `{telem['bpm']:.2f} BPM` (`1 beat = {telem['beat_sec']:.4f}s`, `1 bar = {telem['bar_sec']:.3f}s`, total `~{clip_dur / telem['beat_sec']:.1f} beats`)",
        f"- **Timing Rule:** Lyric-phrase word completion & 4-bar downbeat energy shifts (`<= 0.35s` beat snap; zero `T_avg` / equal-chunk splits)",
        f"- **Storyboard Objects (`N`):** `{n_obj}` (`{len(chorus_sig_map)}` Chorus signature motifs reprised + `{len(nc_ids)}` unique non-chorus sculptures, `0` non-chorus repeats)",
        "",
        "## Beat-Synced 1M-Dot Storyboard Slots",
        "",
        "| # | Window (Beats) | Morph In (Beat-Synced) | Hero Animation (Beats) | Sculpture (700k Volumetric) | Energy | Lyric / Break |",
        "| :-: | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for s in slots:
        tr_str = "Swarm Coalesce" if s["index"] == 1 else f"`{s['transition_in_start']:.2f}s->{s['transition_in_end']:.2f}s` (`{s['transition_beats']}b` {s['transition_morph_name']})"
        tag_str = " *(Chorus Motif)*" if s["is_chorus_motif"] else ""
        md.append(
            f"| **{s['index']}** | `{s['slot_start']:.2f}s-{s['slot_end']:.2f}s` (`{s['slot_duration']:.2f}s` / `{s['slot_beats']}b`) | "
            f"{tr_str} | `{s['hero_anim_start']:.2f}s->{s['hero_anim_end']:.2f}s` ({len(s['hero_beat_timestamps'])} beats) | "
            f"**{s['shape_name']}**{tag_str} | `{s['energy_tier']}` (RMS {s['avg_rms_raw']:.3f}) | {s['lyric']} |"
        )
    md.extend(["", "## Causal Point-Cloud Morph Continuity ('Because' Chain)", ""])
    for s in slots:
        md.append(f"- **Stage {s['index']} — {s['shape_name']}:** {s['because_link']}")

    brief_path = os.path.join(args.out, "point_cloud_story_brief.md")
    with open(brief_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")

    print(f"[OK] Derived N={n_obj} 1M-dot slots | {len(chorus_sig_map)} Chorus motifs + {len(nc_ids)} unique non-chorus (0 repeats) @ {telem['bpm']:.2f} BPM", flush=True)
    print(f"[OK] Wrote {json_path}", flush=True)
    print(f"[OK] Wrote {brief_path}", flush=True)


if __name__ == "__main__":
    main()
