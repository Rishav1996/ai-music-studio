#!/usr/bin/env python3
"""
AI Music Studio — 8-Pillar Famous Medium Article & Towards AI Deterministic Auditor.

Enforces Stage 1 of `.agents/skills/medium-editorial-gate/SKILL.md`:
  1. Word Count & Read-Time Sweet Spot (850..1550 prose words + header accuracy)
  2. Title, Subtitle, SEO Metadata & Exact 5 Medium Tags
  3. Visual Integrity & Zero Raw Mermaid (disk existence, width >= 1200px, alt text, credits)
  4. Context-First Opening & Mobile Skimmability (no early lists/code, <= 65 avg words/para)
  5. Anti-AI-Slop & Boost-Killer Detector (em-dash ceiling, cliché bans, < 10% quoted ratio)
  6. Live Repo & Catalog Parity (Vol 1-4 YouTube links, live CITATION.cff DOI, skill count, descriptive links)
  7. Inline [N] Citation to ## References 1:1 Integrity
  8. Towards AI Content Policy & Publishing Pack Completeness

Zero third-party dependencies (pure Python 3.10+ standard library).
Exit code 0 = 0 FAILED and 0 WARN (ready for Stage 2 Independent Boost Curator review).
"""

from __future__ import annotations

import argparse
import re
import struct
import sys
from pathlib import Path
from typing import List, Optional, Tuple


# Acronyms permitted in ALL-CAPS inside titles
ALLOWED_TITLE_ACRONYMS = {
    "AI", "GPU", "DOI", "QA", "3D", "4K", "1M", "LLM", "LLMS", "API", "ASR",
    "CPU", "CLI", "OSS", "MIT", "GLSL", "WEBGL", "WEBGL2", "FPS", "MP4", "SEO",
    "CTR", "II", "III", "IV", "V", "VI", "BPM", "FFT", "RMS", "WCAG", "AA",
    "ANOVA", "CI", "CD", "PR", "ID", "URL", "JSON", "YAML", "HTML", "CSS",
}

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
    """Return (comment_pack, body_without_comments)."""
    comments = re.findall(r"<!--(.*?)-->", text, flags=re.DOTALL)
    body = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL).strip()
    return "\n".join(comments), body


def count_words(text: str) -> int:
    # Remove markdown link URLs while preserving link display text
    cleaned = re.sub(r"!\[[^\]]*\]\([^)]+\)", " ", text)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    cleaned = re.sub(r"[`*_>#|]", " ", cleaned)
    return len(re.findall(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*", cleaned))


def audit_article(article_path: Path, repo_root: Path) -> AuditResult:
    res = AuditResult()
    raw = article_path.read_text(encoding="utf-8")
    comment_pack, body = strip_html_comments(raw)

    # Split references section from main body
    ref_split = re.split(r"^##\s+References\s*$", body, maxsplit=1, flags=re.MULTILINE)
    main_body = ref_split[0].strip()
    refs_section = ref_split[1].strip() if len(ref_split) > 1 else ""

    # Separate code fences from prose
    code_blocks = re.findall(r"```([^\n]*)\n(.*?)```", main_body, flags=re.DOTALL)
    prose_only = re.sub(r"```.*?```", "", main_body, flags=re.DOTALL)

    # ------------------------------------------------------------------
    # PILLAR 1: Word Count & Read-Time Sweet Spot
    # ------------------------------------------------------------------
    p1 = "P1-WordCount"
    body_words = count_words(prose_only)
    if body_words < 850:
        res.fail(p1, f"Body prose has {body_words} words (below Towards AI >= 850-word floor).")
    elif body_words > 1550:
        res.warn(p1, f"Body prose has {body_words} words (above lean 1,550-word read-ratio ceiling).")
    else:
        res.ok(p1, f"Body prose is {body_words} words (~{round(body_words / 215, 1)} min read, within 850–1,550 sweet spot).")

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
    # PILLAR 2: Title, Subtitle, SEO Metadata & Exact 5 Medium Tags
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
        all_caps = [
            w for w in re.findall(r"\b[A-Z]{2,}\b", h1)
            if w not in ALLOWED_TITLE_ACRONYMS
        ]
        if all_caps:
            res.fail(p2, f"H1 title contains disallowed ALL-CAPS words: {all_caps}.")
        else:
            res.ok(p2, f"H1 title clean ({len(h1)} chars, no ALL-CAPS, no trailing period).")

    if not h2_match:
        res.fail(p2, "Missing H2 subtitle.")
    else:
        res.ok(p2, f"H2 subtitle present ({len(h2_match.group(1).strip())} chars).")

    seo_title_m = re.search(r"SEO Title[^\n]*:\s*\n\s*(.+)", comment_pack)
    seo_desc_m = re.search(r"SEO Meta Description[^\n]*:\s*\n\s*(.+)", comment_pack)
    if seo_title_m:
        st = seo_title_m.group(1).strip()
        if len(st) > 60:
            res.fail(p2, f"SEO Title exceeds 60 chars ({len(st)} chars): '{st}'.")
        else:
            res.ok(p2, f"SEO Title valid ({len(st)}/60 chars).")
    else:
        res.fail(p2, "Missing SEO Title in Publishing Pack.")

    if seo_desc_m:
        sd = seo_desc_m.group(1).strip()
        if not (135 <= len(sd) <= 160):
            res.fail(p2, f"SEO Meta Description must be 135–160 chars (got {len(sd)}): '{sd}'.")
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
    # PILLAR 3: Visual Integrity & Zero Raw Mermaid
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
                res.ok(p3, f"Image #{img_count} ({rel_src}) verified on disk ({dims[0]}x{dims[1]}px, Alt={len(alt_text)} chars).")

        # Check immediately following caption line
        caption_line = lines[idx + 1].strip() if idx + 1 < len(lines) else ""
        if not (caption_line.startswith("*Image by author") and caption_line.endswith("*")):
            res.fail(p3, f"Image #{img_count} ({rel_src}) missing immediately following '*Image by author...*' caption.")
        elif img_count == 1 and "hero" in rel_src.lower() and "ai-generated" not in caption_line.lower():
            res.warn(p3, f"Hero image ({rel_src}) should clarify provenance ('AI-generated' or 'programmatic') in caption.")

    if img_count < 2:
        res.fail(p3, f"Only {img_count} embedded image(s) found; Boost-ready technical stories need >= 2 custom visuals.")

    # ------------------------------------------------------------------
    # PILLAR 4: Context-First Opening & Mobile Skimmability
    # ------------------------------------------------------------------
    p4 = "P4-Rhythm"
    # Extract non-heading, non-image, non-caption paragraphs from main_body
    raw_blocks = [b.strip() for b in re.split(r"\n\s*\n", main_body) if b.strip()]
    content_blocks = []
    for b in raw_blocks:
        if b.startswith("#") or b.startswith("![") or b.startswith("*Image by author") or b == "---":
            continue
        content_blocks.append(b)

    early_violation = False
    for i, b in enumerate(content_blocks[:2]):
        if b.startswith("```") or re.match(r"^([-*]|\d+\.)\s+", b):
            res.fail(p4, f"Opening block #{i + 1} starts with a list or code block (violates Context-First Opening rule).")
            early_violation = True
    if not early_violation and len(content_blocks) >= 2:
        res.ok(p4, "Context-first narrative opening verified (zero lists or code in first 2 paragraphs).")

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
        if avg_len > 65:
            res.fail(p4, f"Average prose paragraph length is {avg_len:.1f} words (ceiling <= 65 for mobile readability).")
        elif max_len > 115:
            res.warn(p4, f"Longest prose paragraph is {max_len} words (break up paragraphs > 115 words).")
        else:
            res.ok(p4, f"Paragraph rhythm clean (avg {avg_len:.1f} words, max {max_len} words across {len(prose_paras)} prose paragraphs).")

    total_code_lines = sum(len(code.strip().splitlines()) for lang, code in code_blocks if lang.strip().lower() != "mermaid")
    if total_code_lines > 15:
        res.fail(p4, f"Total embedded code lines = {total_code_lines} (keep <= 15 lines so readers click through to GitHub).")
    else:
        res.ok(p4, f"Lean code footprint verified ({total_code_lines}/15 lines).")

    # ------------------------------------------------------------------
    # PILLAR 5: Anti-AI-Slop & Boost-Killer Detector
    # ------------------------------------------------------------------
    p5 = "P5-HumanVoice"
    em_dashes = prose_only.count("—")
    em_per_1k = em_dashes / max(body_words, 1) * 1000.0
    if em_per_1k > 6.0:
        res.fail(p5, f"Em-dash overload: {em_dashes} em-dashes ({em_per_1k:.1f}/1k words; hard ceiling <= 6.0/1k).")
    else:
        res.ok(p5, f"Em-dash discipline clean: {em_dashes} total ({em_per_1k:.1f}/1k words <= 6.0).")

    cliche_hits = []
    for pat in BANNED_AI_CLICHES:
        m = re.search(pat, prose_only, flags=re.IGNORECASE | re.DOTALL)
        if m:
            cliche_hits.append(m.group(0).strip()[:40])
    if cliche_hits:
        res.fail(p5, f"Detected AI-slop cliché phrase(s): {cliche_hits}.")
    else:
        res.ok(p5, "Zero banned AI-cliché phrases detected.")

    quoted_words = sum(count_words(b) for b in content_blocks if b.startswith(">"))
    quoted_pct = quoted_words / max(body_words, 1) * 100.0
    if quoted_pct >= 10.0:
        res.fail(p5, f"Quoted text ratio is {quoted_pct:.1f}% (Towards AI limit < 10%).")
    else:
        res.ok(p5, f"Quoted text ratio is {quoted_pct:.1f}% (< 10% limit).")

    # ------------------------------------------------------------------
    # PILLAR 6: Live Repo & Catalog Parity
    # ------------------------------------------------------------------
    p6 = "P6-RepoParity"
    # Check Vol 1..4 presence
    missing_vols = [v for v in ("Volume 1", "Volume 2", "Volume 3", "Volume 4") if v not in main_body]
    if missing_vols:
        res.fail(p6, f"Missing published volume coverage: {missing_vols}.")
    else:
        res.ok(p6, "All 4 published volumes (Volume 1–4) explicitly covered.")

    # Check YouTube showcase links (at least 4 video links + channel link)
    yt_videos = set(re.findall(r"https://(?:youtu\.be/[A-Za-z0-9_-]+|www\.youtube\.com/watch\?v=[A-Za-z0-9_-]+)", main_body))
    if len(yt_videos) < 4:
        res.fail(p6, f"Expected >= 4 curated YouTube video links across Vols 1–4, found {len(yt_videos)}.")
    elif "https://www.youtube.com/@algorythmchronicles" not in main_body:
        res.fail(p6, "Missing live YouTube channel link (@algorythmchronicles).")
    else:
        res.ok(p6, f"Live YouTube channel + {len(yt_videos)} curated video links verified.")

    # Check CITATION.cff DOI parity
    cff_path = repo_root / "CITATION.cff"
    if cff_path.exists():
        cff_text = cff_path.read_text(encoding="utf-8")
        doi_m = re.search(r'^\s*doi:\s*"?([^"\s]+)"?', cff_text, flags=re.MULTILINE)
        if doi_m:
            live_doi = doi_m.group(1)
            in_main = live_doi in main_body
            in_refs = live_doi in refs_section
            if not (in_main and in_refs):
                res.fail(p6, f"Minted Zenodo DOI '{live_doi}' from CITATION.cff must appear in BOTH article body/CTA ({in_main}) and References ({in_refs}).")
            else:
                res.ok(p6, f"Minted Zenodo DOI '{live_doi}' synced in both body/CTA and References.")

    # Check live workspace skill count parity
    skills_dir = repo_root / ".agents" / "skills"
    if skills_dir.exists():
        live_skills = sorted(p.parent.name for p in skills_dir.glob("*/SKILL.md"))
        live_count = len(live_skills)
        # Look for claims like "10 agent skills" or "11 modular agent skills"
        claimed_counts = [
            int(n) for n in re.findall(r"\b(\d+)\s+(?:modular\s+|active\s+)?agent\s+skills\b", main_body, flags=re.IGNORECASE)
        ]
        if claimed_counts and any(c != live_count for c in claimed_counts):
            res.fail(p6, f"Article claims {claimed_counts} agent skills, but .agents/skills/ currently has {live_count} ({', '.join(live_skills)}).")
        else:
            res.ok(p6, f"Workspace skill count parity verified ({live_count} active skills).")

    # Check descriptive hyperlinks (no "click here", no bare URLs in prose)
    if re.search(r"\[click here\]|\[here\]|\[link\]", prose_only, flags=re.IGNORECASE):
        res.fail(p6, "Found non-descriptive hyperlink label ('click here' / 'here' / 'link').")
    # Strip markdown links before checking bare URLs
    no_md_links = re.sub(r"\[[^\]]+\]\([^)]+\)", "", prose_only)
    bare_urls = re.findall(r"https?://\S+", no_md_links)
    if bare_urls:
        res.fail(p6, f"Found bare raw URL(s) in prose (must use descriptive Markdown hyperlinks): {bare_urls}.")
    else:
        res.ok(p6, "All prose hyperlinks are descriptive (zero bare URLs or 'click here').")

    # ------------------------------------------------------------------
    # PILLAR 7: Citation & Reference Integrity
    # ------------------------------------------------------------------
    p7 = "P7-Citations"
    inline_cites = sorted({int(x) for x in re.findall(r"(?<!\!)\[(\d+)\](?!\()", prose_only)})
    ref_items = re.findall(r"^(\d+)\.\s+\[([^\]]+)\]\((https?://[^)]+)\)", refs_section, flags=re.MULTILINE)
    ref_nums = sorted(int(n) for n, _, _ in ref_items)
    if not refs_section:
        res.fail(p7, "Missing '## References' section.")
    elif not inline_cites:
        res.fail(p7, "No inline numbered citations ([1], [2], ...) found in article prose.")
    else:
        missing_in_refs = [n for n in inline_cites if n not in ref_nums]
        uncited_refs = [n for n in ref_nums if n not in inline_cites]
        if missing_in_refs:
            res.fail(p7, f"Inline citation(s) missing from References: {missing_in_refs}.")
        elif uncited_refs:
            res.warn(p7, f"Reference(s) never cited inline in prose: {uncited_refs}.")
        else:
            res.ok(p7, f"1:1 inline citation parity verified across {len(ref_nums)} references ([1]..[{max(ref_nums)}]).")

    # ------------------------------------------------------------------
    # PILLAR 8: Towards AI Policy & Publishing Pack
    # ------------------------------------------------------------------
    p8 = "P8-PolicyPack"
    topic_hits = [pat for pat in BANNED_TOWARDS_AI_TOPICS if re.search(pat, main_body, flags=re.IGNORECASE)]
    if topic_hits:
        res.fail(p8, f"Found prohibited Towards AI topic/profanity pattern(s): {topic_hits}.")
    else:
        res.ok(p8, "Zero prohibited topics or profanity.")

    required_pack_markers = [
        ("UNPUBLISHED", "unpublished-draft reminder"),
        ("AI-generated", "AI-policy disclosure reminder"),
        ("5-Step Towards AI Submission Checklist", "5-step submission checklist"),
    ]
    missing_pack = [label for token, label in required_pack_markers if token.lower() not in comment_pack.lower()]
    if missing_pack:
        res.fail(p8, f"Publishing Pack missing: {missing_pack}.")
    else:
        res.ok(p8, "Publishing Pack complete (unpublished draft rule, AI disclosure note, 5-step checklist).")

    return res


def main() -> int:
    parser = argparse.ArgumentParser(description="8-Pillar Famous Medium Article & Towards AI Auditor")
    parser.add_argument("article", nargs="?", default="docs/MEDIUM_ARTICLE.md", help="Path to Medium Markdown draft")
    parser.add_argument("--repo-root", default=".", help="Repository root directory")
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve()
    article_path = (repo_root / args.article).resolve() if not Path(args.article).is_absolute() else Path(args.article).resolve()

    if not article_path.exists():
        print(f"[FAIL] Article not found: {article_path}")
        return 2

    res = audit_article(article_path, repo_root)
    print(f"=== MEDIUM EDITORIAL GATE AUDIT: {article_path.relative_to(repo_root)} ===")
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
        print("GATE_VERDICT: BLOCKED (Fix all FAIL/WARN items before Stage 2 Boost Curator review)")
        return 1
    print("GATE_VERDICT: STAGE_1_PASS (Ready for Stage 2 Independent Boost Curator review)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
