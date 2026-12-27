#!/usr/bin/env python3
"""
AI Music Studio — 10-Pillar Towards AI Anti-Decline & Boost Editorial Auditor (v2).

Enforces Stage 1 of `.agents/skills/medium-editorial-gate/SKILL.md`:
  P1  Word Count & Engineering Depth (1,000..2,100 prose words + pack alignment)
  P2  Title, Subtitle, SEO & Exact 5 Tags (anti-clickbait <= 78c H1, zero YouTube in H2)
  P3  Engineering Visuals Only (0 Mermaid, >= 1200px, credits, NO AI-generated abstract hero)
  P4  Real Executable Code Depth (>= 2 real code blocks, 25..120 lines of python/glsl/js/yaml/json)
  P5  Anti-Promotion & Outbound-Link Ceiling (<= 4 author/project self-links, <= 1 YouTube link)
  P6  Context-First Opening, Skimmability & Medium Paste Safety (0 MD tables, 0 backticks in links)
  P7  Anti-AI-Slop & Syntactic Cadence Detector (<= 4 em-dashes/1k, 0 clichés, < 10% quotes)
  P8  Live Repo, DOI & Skill Parity (CITATION.cff DOI synced, live skill count, descriptive links)
  P9  1:1 Inline [N] Citation Integrity (>= 4 references, 100% cited)
  P10 Towards AI Policy & Pre-Flight Pack (profile check, Grammarly, AI disclosure, paywall rule)

Zero third-party dependencies (pure Python 3.10+ standard library).
Exit code 0 = 0 FAILED and 0 WARN (ready for Stage 2 Towards AI Gatekeeper review).
"""

from __future__ import annotations

import argparse
import re
import struct
import sys
from pathlib import Path
from typing import List, Optional, Tuple


ALLOWED_TITLE_ACRONYMS = {
    "AI", "GPU", "DOI", "QA", "3D", "4K", "1M", "LLM", "LLMS", "API", "ASR",
    "CPU", "CLI", "OSS", "MIT", "GLSL", "WEBGL", "WEBGL2", "FPS", "MP4", "SEO",
    "CTR", "II", "III", "IV", "V", "VI", "BPM", "FFT", "RMS", "WCAG", "AA",
    "ANOVA", "CI", "CD", "PR", "ID", "URL", "JSON", "YAML", "HTML", "CSS",
    "PCG", "RAG", "ML", "AAC",
}

REAL_CODE_LANGS = {
    "python", "py", "glsl", "javascript", "js", "typescript", "ts",
    "yaml", "yml", "json", "bash", "sh", "markdown", "md", "sql", "cpp", "c",
}

CLICKBAIT_TITLE_PATTERNS = [
    r"^stop\s+prompting",
    r"^stop\s+using",
    r"you['’]re\s+doing\s+.+\s+wrong",
    r"this\s+changes\s+everything",
    r"you\s+won['’]t\s+believe",
    r"\binsane\b",
    r"\bmind[- ]blowing\b",
]

BANNED_AI_CLICHES = [
    r"\bdelve\b",
    r"\bdelving\b",
    r"\bunapologetically\b",
    r"\btapestry\b",
    r"\bgame[- ]changer\b",
    r"\brevolutionize\b",
    r"\brevolutionizing\b",
    r"\bin conclusion\b",
    r"\blet['’]s dive in\b",
    r"\bit['’]s worth noting\b",
    r"\bin today['’]s fast[- ]paced\b",
    r"\bpayoff compounds dramatically\b",
    r"\bon paper,\b.{0,160}\bin reality,\b",
    r"\bnavigating the intersection\b",
    r"\bparadigm shift\b",
    r"\bunlock the power of\b",
    r"\bseamless(?:ly)?\b",
    r"\btestament to\b",
    r"\bfoster(?:ing)?\s+innovation\b",
]

BANNED_TOWARDS_AI_TOPICS = [
    r"\bcrypto(?:currency|currencies)?\b",
    r"\bnfts?\b",
    r"\bstock[- ]market\b",
    r"\bday[- ]trading\b",
    r"\bfuck\b",
    r"\bshit\b",
    r"\bbullshit\b",
]


class AuditResult:
    def __init__(self) -> None:
        self.passed: List[str] = []
        self.warned: List[str] = []
        self.failed: List[str] = []

    def ok(self, pillar: str, msg: str) -> None:
        self.passed.append(f"[PASS] {pillar}: {msg}")

    def warn(self, pillar: str, msg: str) -> None:
        self.warned.append(f"[WARN] {pillar}: {msg}")

    def fail(self, pillar: str, msg: str) -> None:
        self.failed.append(f"[FAIL] {pillar}: {msg}")


def get_image_dimensions(path: Path) -> Optional[Tuple[int, int]]:
    """Read PNG or JPEG width/height using pure Python stdlib."""
    data = path.read_bytes()
    if len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", data[16:24])
        return int(w), int(h)
    if len(data) >= 4 and data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3):
                h, w = struct.unpack(">HH", data[i + 5 : i + 9])
                return int(w), int(h)
            if i + 4 > len(data):
                break
            seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
            if seg_len < 2:
                break
            i += 2 + seg_len
    return None


def strip_html_comments(text: str) -> Tuple[str, str]:
    comments = re.findall(r"<!--(.*?)-->", text, flags=re.DOTALL)
    body = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL).strip()
    return "\n".join(comments), body


def count_words(text: str) -> int:
    cleaned = re.sub(r"!\[[^\]]*\]\([^)]+\)", " ", text)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    cleaned = re.sub(r"[`*_>#|]", " ", cleaned)
    return len(re.findall(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*", cleaned))


def audit_article(article_path: Path, repo_root: Path) -> AuditResult:
    res = AuditResult()
    raw = article_path.read_text(encoding="utf-8")
    comment_pack, body = strip_html_comments(raw)

    ref_split = re.split(r"^##\s+References\s*$", body, maxsplit=1, flags=re.MULTILINE)
    main_body = ref_split[0].strip()
    refs_section = ref_split[1].strip() if len(ref_split) > 1 else ""

    code_blocks = re.findall(r"```([^\n]*)\n(.*?)```", main_body, flags=re.DOTALL)
    prose_only = re.sub(r"```.*?```", "", main_body, flags=re.DOTALL)

    # ------------------------------------------------------------------
    # P1: Word Count & Engineering Depth
    # ------------------------------------------------------------------
    p1 = "P1-WordCount"
    body_words = count_words(prose_only)
    if body_words < 1000:
        res.fail(p1, f"Body prose has {body_words} words (Towards AI engineering deep dives need >= 1,000 prose words).")
    elif body_words > 2100:
        res.warn(p1, f"Body prose has {body_words} words (above 2,100-word read-ratio ceiling).")
    else:
        res.ok(p1, f"Body prose is {body_words} words (~{round(body_words / 215, 1)} min read, within 1,000–2,100 sweet spot).")

    est_match = re.search(r"~?([\d,]+)\s+prose\s+words", comment_pack, flags=re.IGNORECASE)
    if est_match:
        claimed = int(est_match.group(1).replace(",", ""))
        diff_pct = abs(claimed - body_words) / max(body_words, 1) * 100.0
        if diff_pct > 15.0:
            res.warn(p1, f"Publishing Pack claims ~{claimed} prose words, actual is {body_words} ({diff_pct:.1f}% drift).")
        else:
            res.ok(p1, f"Publishing Pack word estimate (~{claimed}) aligns with actual ({body_words}).")
    else:
        res.warn(p1, "Publishing Pack missing '~N prose words' estimate.")

    # ------------------------------------------------------------------
    # P2: Title, Subtitle, SEO & Exact 5 Tags (Anti-Clickbait)
    # ------------------------------------------------------------------
    p2 = "P2-TitleSEO"
    h1_match = re.search(r"^#\s+(.+)$", main_body, flags=re.MULTILINE)
    h2_match = re.search(r"^##\s+(.+)$", main_body, flags=re.MULTILINE)
    if not h1_match:
        res.fail(p2, "Missing H1 title.")
    else:
        h1 = h1_match.group(1).strip()
        if h1.endswith("."):
            res.fail(p2, f"H1 title must not end with a trailing period: '{h1}'.")
        elif len(h1) > 78:
            res.fail(p2, f"H1 title too long ({len(h1)} chars > 78 ceiling; truncates in Medium/Towards AI feeds): '{h1}'.")
        elif any(re.search(pat, h1, flags=re.IGNORECASE) for pat in CLICKBAIT_TITLE_PATTERNS):
            res.fail(p2, f"H1 title matches clickbait/bro-copy pattern (use grounded engineering title): '{h1}'.")
        else:
            all_caps = [
                w for w in re.findall(r"\b[A-Z]{2,}\b", h1)
                if w not in ALLOWED_TITLE_ACRONYMS
            ]
            if all_caps:
                res.fail(p2, f"H1 title contains disallowed ALL-CAPS words: {all_caps}.")
            else:
                res.ok(p2, f"H1 title grounded & crisp ({len(h1)}/78 chars, no ALL-CAPS, no clickbait).")

    if not h2_match:
        res.fail(p2, "Missing H2 subtitle.")
    else:
        h2 = h2_match.group(1).strip()
        if len(h2) > 125:
            res.fail(p2, f"H2 subtitle too long ({len(h2)} chars > 125 ceiling).")
        elif "youtube" in h2.lower():
            res.fail(p2, "H2 subtitle mentions YouTube (triggers promotional funnel rejection — keep subtitle engineering-focused).")
        else:
            res.ok(p2, f"H2 subtitle clean & non-promotional ({len(h2)}/125 chars).")

    seo_title_m = re.search(r"SEO Title[^\n]*:\s*\n\s*(.+)", comment_pack)
    seo_desc_m = re.search(r"SEO Meta Description[^\n]*:\s*\n\s*(.+)", comment_pack)
    if seo_title_m:
        st = seo_title_m.group(1).strip()
        if len(st) > 60:
            res.fail(p2, f"SEO Title exceeds 60 chars ({len(st)} chars).")
        else:
            res.ok(p2, f"SEO Title valid ({len(st)}/60 chars).")
    else:
        res.fail(p2, "Missing SEO Title in Publishing Pack.")

    if seo_desc_m:
        sd = seo_desc_m.group(1).strip()
        if not (135 <= len(sd) <= 160):
            res.fail(p2, f"SEO Meta Description must be 135–160 chars (got {len(sd)}).")
        else:
            res.ok(p2, f"SEO Meta Description valid ({len(sd)} chars).")
    else:
        res.fail(p2, "Missing SEO Meta Description in Publishing Pack.")

    tags_block = re.search(r"Exact 5 Medium Topics / Tags:\s*\n((?:\s*\d+\.\s+.+\n?)+)", comment_pack)
    if tags_block:
        tags = re.findall(r"^\s*\d+\.\s+(.+)$", tags_block.group(1), flags=re.MULTILINE)
        if len(tags) != 5:
            res.fail(p2, f"Expected exact 5 Medium tags, found {len(tags)}.")
        else:
            res.ok(p2, f"Exact 5 Medium tags configured: {', '.join(t.strip() for t in tags)}.")
    else:
        res.fail(p2, "Missing 'Exact 5 Medium Topics / Tags:' block in Publishing Pack.")

    # ------------------------------------------------------------------
    # P3: Engineering Visuals Only (0 Mermaid, No AI-Abstract Hero)
    # ------------------------------------------------------------------
    p3 = "P3-Visuals"
    mermaid_blocks = [lang for lang, _ in code_blocks if lang.strip().lower() == "mermaid"]
    if mermaid_blocks:
        res.fail(p3, f"Found {len(mermaid_blocks)} raw ```mermaid block(s) — Medium does not render Mermaid natively.")
    else:
        res.ok(p3, "Zero raw Mermaid blocks.")

    lines = main_body.splitlines()
    img_count = 0
    for idx, line in enumerate(lines):
        m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", line.strip())
        if not m:
            continue
        img_count += 1
        alt_text, rel_src = m.group(1).strip(), m.group(2).strip()
        if len(alt_text) < 30:
            res.fail(p3, f"Image #{img_count} ({rel_src}) Alt Text too short ({len(alt_text)} chars, need >= 30).")
        img_file = (article_path.parent / rel_src).resolve()
        if not img_file.exists():
            res.fail(p3, f"Image #{img_count} file not found on disk: {img_file}")
        else:
            dims = get_image_dimensions(img_file)
            if not dims:
                res.fail(p3, f"Image #{img_count} ({rel_src}) could not be parsed as PNG/JPEG.")
            elif dims[0] < 1200:
                res.fail(p3, f"Image #{img_count} ({rel_src}) width {dims[0]}px < 1200px high-DPI minimum.")
            else:
                res.ok(p3, f"Image #{img_count} ({rel_src}) verified ({dims[0]}x{dims[1]}px, Alt={len(alt_text)} chars).")

        caption_line = lines[idx + 1].strip() if idx + 1 < len(lines) else ""
        if not (caption_line.startswith("*Image by author") and caption_line.endswith("*")):
            res.fail(p3, f"Image #{img_count} ({rel_src}) missing immediately following '*Image by author...*' caption.")
        if img_count == 1 and ("ai-generated" in caption_line.lower() or "01_hero" in rel_src.lower()):
            res.fail(p3, f"Hero image ({rel_src}) is AI-generated abstract art — use an engineering diagram or plot as Hero to avoid AI-slop rejection.")

    if img_count < 2:
        res.fail(p3, f"Only {img_count} embedded image(s) found; need >= 2 engineering diagrams/plots.")

    # ------------------------------------------------------------------
    # P4: Real Executable Code Depth (Towards AI Core Requirement)
    # ------------------------------------------------------------------
    p4 = "P4-RealCode"
    real_blocks = [
        (lang.strip().lower(), code.strip())
        for lang, code in code_blocks
        if lang.strip().lower() in REAL_CODE_LANGS
    ]
    real_code_lines = sum(len(code.splitlines()) for _, code in real_blocks)
    if len(real_blocks) < 2:
        res.fail(p4, f"Only {len(real_blocks)} real code block(s) found; Towards AI engineering articles require >= 2 real code blocks (python/glsl/js/yaml/json).")
    elif real_code_lines < 25:
        res.fail(p4, f"Only {real_code_lines} lines of real code found (minimum 25 lines so the article stands on its own without funneling readers off-site).")
    elif real_code_lines > 120:
        res.warn(p4, f"Total code lines = {real_code_lines} (> 120 ceiling; trim boilerplate and link GitHub for full scripts).")
    else:
        langs_used = sorted({lang for lang, _ in real_blocks})
        res.ok(p4, f"Substantive executable code verified ({len(real_blocks)} blocks, {real_code_lines} lines across {', '.join(langs_used)}).")

    # ------------------------------------------------------------------
    # P5: Anti-Promotion & Outbound-Link Ceiling
    # ------------------------------------------------------------------
    p5 = "P5-AntiPromo"
    all_body_urls = re.findall(r"\[[^\]]+\]\((https?://[^)]+)\)", prose_only)
    yt_links = [u for u in all_body_urls if "youtube.com" in u.lower() or "youtu.be" in u.lower()]
    self_links = [
        u for u in all_body_urls
        if any(dom in u.lower() for dom in (
            "github.com/rishav1996",
            "youtube.com/@algorythmchronicles",
            "youtu.be/",
            "youtube.com/watch",
            "doi.org/10.5281/zenodo.25677525",
        ))
    ]
    if len(yt_links) > 1:
        res.fail(p5, f"Found {len(yt_links)} YouTube links in article body (hard cap <= 1 — multi-video lists trigger Towards AI YouTube-funnel rejection).")
    else:
        res.ok(p5, f"YouTube link restraint verified ({len(yt_links)}/1 max in body).")

    if len(self_links) > 4:
        res.fail(p5, f"Found {len(self_links)} author/project self-links in article body (hard cap <= 4 to avoid self-promotion rejection).")
    else:
        res.ok(p5, f"Self-promotional link ceiling clean ({len(self_links)}/4 max in body).")

    # ------------------------------------------------------------------
    # P6: Context-First Opening, Skimmability & Medium Paste Safety
    # ------------------------------------------------------------------
    p6 = "P6-MediumSafety"
    raw_blocks = [b.strip() for b in re.split(r"\n\s*\n", main_body) if b.strip()]
    content_blocks = [
        b for b in raw_blocks
        if not (b.startswith("#") or b.startswith("![") or b.startswith("*Image by author") or b == "---")
    ]

    early_violation = False
    for i, b in enumerate(content_blocks[:2]):
        if b.startswith("```") or re.match(r"^([-*]|\d+\.)\s+", b):
            res.fail(p6, f"Opening block #{i + 1} starts with a list or code block (violates Context-First Opening rule).")
            early_violation = True
    if not early_violation and len(content_blocks) >= 2:
        res.ok(p6, "Context-first narrative opening verified (zero lists or code in first 2 paragraphs).")

    prose_paras = [
        b for b in content_blocks
        if not b.startswith("```")
        and not b.startswith("|")
        and not b.startswith(">")
        and not re.match(r"^([-*]|\d+\.)\s+", b)
    ]
    if prose_paras:
        para_lens = [count_words(p) for p in prose_paras]
        avg_len = sum(para_lens) / len(para_lens)
        max_len = max(para_lens)
        if avg_len > 75:
            res.fail(p6, f"Average prose paragraph length is {avg_len:.1f} words (ceiling <= 75).")
        elif max_len > 130:
            res.warn(p6, f"Longest prose paragraph is {max_len} words (break up > 130 words).")
        else:
            res.ok(p6, f"Paragraph rhythm clean (avg {avg_len:.1f} words, max {max_len} words across {len(prose_paras)} paragraphs).")

    # Medium does not render Markdown tables natively
    if re.search(r"^\s*\|.+\|\s*\n\s*\|[\s:-]+\|", main_body, flags=re.MULTILINE):
        res.fail(p6, "Found Markdown table in body — Medium does NOT render Markdown tables (use clean bullet lists or PNG charts).")
    else:
        res.ok(p6, "Zero raw Markdown tables (Medium-paste safe).")

    # Backticks inside Markdown link labels break Medium paste formatting
    if re.search(r"\[[^\]]*`[^\]]*\]\([^)]+\)", prose_only):
        res.fail(p6, "Found inline backticks inside a Markdown hyperlink label (breaks cleanly on Medium paste — use plain text inside link labels).")
    else:
        res.ok(p6, "Zero backticks inside hyperlink labels (Medium-paste safe).")

    # ------------------------------------------------------------------
    # P7: Anti-AI-Slop & Syntactic Cadence Detector
    # ------------------------------------------------------------------
    p7 = "P7-HumanVoice"
    em_dashes = prose_only.count("—")
    em_per_1k = em_dashes / max(body_words, 1) * 1000.0
    if em_per_1k > 4.0:
        res.fail(p7, f"Em-dash overload: {em_dashes} em-dashes ({em_per_1k:.1f}/1k words; hard ceiling <= 4.0/1k).")
    else:
        res.ok(p7, f"Em-dash discipline clean: {em_dashes} total ({em_per_1k:.1f}/1k words <= 4.0).")

    cliche_hits = []
    for pat in BANNED_AI_CLICHES:
        m = re.search(pat, prose_only, flags=re.IGNORECASE | re.DOTALL)
        if m:
            cliche_hits.append(m.group(0).strip()[:40])
    if cliche_hits:
        res.fail(p7, f"Detected AI-slop cliché phrase(s): {cliche_hits}.")
    else:
        res.ok(p7, "Zero banned AI-cliché phrases detected.")

    instead_count = len(re.findall(r"\binstead of\b", prose_only, flags=re.IGNORECASE))
    if instead_count > 1:
        res.fail(p7, f"Detected repeated 'Instead of ...' LLM antithesis crutch ({instead_count} times; cap <= 1).")
    else:
        res.ok(p7, f"Low antithesis repetition ('Instead of' count = {instead_count}/1).")

    quoted_words = sum(count_words(b) for b in content_blocks if b.startswith(">"))
    quoted_pct = quoted_words / max(body_words, 1) * 100.0
    if quoted_pct >= 10.0:
        res.fail(p7, f"Quoted text ratio is {quoted_pct:.1f}% (Towards AI limit < 10%).")
    else:
        res.ok(p7, f"Quoted text ratio is {quoted_pct:.1f}% (< 10% limit).")

    # ------------------------------------------------------------------
    # P8: Live Repo, DOI & Skill Parity
    # ------------------------------------------------------------------
    p8 = "P8-RepoParity"
    cff_path = repo_root / "CITATION.cff"
    if cff_path.exists():
        cff_text = cff_path.read_text(encoding="utf-8")
        doi_m = re.search(r'^\s*doi:\s*"?([^"\s]+)"?', cff_text, flags=re.MULTILINE)
        if doi_m:
            live_doi = doi_m.group(1)
            in_main = live_doi in main_body
            in_refs = live_doi in refs_section
            if not (in_main and in_refs):
                res.fail(p8, f"Minted Zenodo DOI '{live_doi}' from CITATION.cff must appear in BOTH body ({in_main}) and References ({in_refs}).")
            else:
                res.ok(p8, f"Minted Zenodo DOI '{live_doi}' synced in body and References.")

    skills_dir = repo_root / ".agents" / "skills"
    if skills_dir.exists():
        live_skills = sorted(p.parent.name for p in skills_dir.glob("*/SKILL.md"))
        live_count = len(live_skills)
        claimed_counts = [
            int(n) for n in re.findall(r"\b(\d+)\s+(?:modular\s+|active\s+)?agent\s+skills\b", main_body, flags=re.IGNORECASE)
        ]
        if claimed_counts and any(c != live_count for c in claimed_counts):
            res.fail(p8, f"Article claims {claimed_counts} agent skills, but .agents/skills/ has {live_count}.")
        else:
            res.ok(p8, f"Workspace skill count parity verified ({live_count} active skills).")

    if re.search(r"\[click here\]|\[here\]|\[link\]", prose_only, flags=re.IGNORECASE):
        res.fail(p8, "Found non-descriptive hyperlink label ('click here' / 'here' / 'link').")
    no_md_links = re.sub(r"\[[^\]]+\]\([^)]+\)", "", prose_only)
    bare_urls = re.findall(r"https?://\S+", no_md_links)
    if bare_urls:
        res.fail(p8, f"Found bare raw URL(s) in prose: {bare_urls}.")
    else:
        res.ok(p8, "All prose hyperlinks are descriptive (zero bare URLs or 'click here').")

    # ------------------------------------------------------------------
    # P9: 1:1 Inline Citation Integrity
    # ------------------------------------------------------------------
    p9 = "P9-Citations"
    inline_cites = sorted({int(x) for x in re.findall(r"(?<!\!)\[(\d+)\](?!\()", prose_only)})
    ref_items = re.findall(r"^(\d+)\.\s+\[([^\]]+)\]\((https?://[^)]+)\)", refs_section, flags=re.MULTILINE)
    ref_nums = sorted(int(n) for n, _, _ in ref_items)
    if not refs_section:
        res.fail(p9, "Missing '## References' section.")
    elif len(ref_nums) < 4:
        res.fail(p9, f"Only {len(ref_nums)} reference(s) found (need >= 4 grounded technical references).")
    else:
        missing_in_refs = [n for n in inline_cites if n not in ref_nums]
        uncited_refs = [n for n in ref_nums if n not in inline_cites]
        if missing_in_refs:
            res.fail(p9, f"Inline citation(s) missing from References: {missing_in_refs}.")
        elif uncited_refs:
            res.warn(p9, f"Reference(s) never cited inline in prose: {uncited_refs}.")
        else:
            res.ok(p9, f"1:1 inline citation parity verified across {len(ref_nums)} references ([1]..[{max(ref_nums)}]).")

    # ------------------------------------------------------------------
    # P10: Towards AI Policy & Pre-Flight Submission Pack
    # ------------------------------------------------------------------
    p10 = "P10-PolicyPack"
    topic_hits = [pat for pat in BANNED_TOWARDS_AI_TOPICS if re.search(pat, main_body, flags=re.IGNORECASE)]
    if topic_hits:
        res.fail(p10, f"Found prohibited Towards AI topic/profanity pattern(s): {topic_hits}.")
    else:
        res.ok(p10, "Zero prohibited topics or profanity.")

    required_pack_markers = [
        ("UNPUBLISHED", "unpublished-draft reminder"),
        ("Grammarly", "Grammarly proofreading check"),
        ("profile", "Medium author profile (real name/photo/bio) check"),
        ("first two paragraphs", "Medium AI-disclosure rule"),
        ("paywall", "Partner Program paywall AI-policy reminder"),
        ("Submission Checklist", "step-by-step Towards AI submission checklist"),
    ]
    missing_pack = [label for token, label in required_pack_markers if token.lower() not in comment_pack.lower()]
    if missing_pack:
        res.fail(p10, f"Publishing Pack missing: {missing_pack}.")
    else:
        res.ok(p10, "Publishing Pack complete (unpublished draft, profile, Grammarly, AI disclosure/paywall, checklist).")

    return res


def main() -> int:
    parser = argparse.ArgumentParser(description="10-Pillar Towards AI Anti-Decline & Boost Editorial Auditor (v2)")
    parser.add_argument("article", nargs="?", default="docs/MEDIUM_ARTICLE.md", help="Path to Medium Markdown draft")
    parser.add_argument("--repo-root", default=".", help="Repository root directory")
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve()
    article_path = (repo_root / args.article).resolve() if not Path(args.article).is_absolute() else Path(args.article).resolve()

    if not article_path.exists():
        print(f"[FAIL] Article not found: {article_path}")
        return 2

    res = audit_article(article_path, repo_root)
    print(f"=== TOWARDS AI ANTI-DECLINE AUDIT (v2): {article_path.relative_to(repo_root)} ===")
    for line in res.passed:
        print(line)
    for line in res.warned:
        print(line)
    for line in res.failed:
        print(line)

    print(
        f"\nSUMMARY: {len(res.passed)} PASSED | {len(res.warned)} WARN | {len(res.failed)} FAILED"
    )
    if res.failed or res.warned:
        print("GATE_VERDICT: BLOCKED (Fix all FAIL/WARN items before Stage 2 Towards AI Gatekeeper review)")
        return 1
    print("GATE_VERDICT: STAGE_1_PASS (Ready for Stage 2 Independent Towards AI Gatekeeper review)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
