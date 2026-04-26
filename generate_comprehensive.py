#!/usr/bin/env python3
"""
generate_comprehensive.py

Produces comprehensive_content.md — a faithful, complete record of all
content from the Revelation 6 multi-week study, organized by the structure
that actually emerges from the material.

Sources:
  - pdf_extracted.json  (193 slides)
  - notion_catalog.json (33 Notion pages)

Content rule: original language is preserved throughout.
The job is to organize and present, not to rewrite.
"""

import json
from pathlib import Path

PDF_JSON = Path("pdf_extracted.json")
NOTION_JSON = Path("notion_catalog.json")
OUTPUT = Path("comprehensive_content.md")


# ── Data loading ──────────────────────────────────────────────────────────────


def load():
    slides = json.loads(PDF_JSON.read_text())["slides"]
    catalog = json.loads(NOTION_JSON.read_text())["catalog"]
    return slides, catalog


def build_notion_index(catalog: list) -> dict[str, dict]:
    """Flat title→entry index across all pages and sub-pages."""
    index: dict[str, dict] = {}

    def crawl(entries):
        for e in entries:
            index[e["title"]] = e
            crawl(e.get("child_pages", []))

    crawl(catalog)
    return index


# ── Slide rendering ───────────────────────────────────────────────────────────


def render_slide(slide: dict) -> str:
    """Return the full text of a slide preserving original language."""
    parts = []
    if slide.get("heading"):
        parts.append(f"##### {slide['heading']}")
    if slide.get("subheading") and slide["subheading"].strip():
        parts.append(slide["subheading"].strip())
    for line in slide.get("body", []):
        if line.strip():
            parts.append(line.strip())
    if slide.get("footnotes"):
        footnote_text = "  |  ".join(f for f in slide["footnotes"] if f.strip())
        if footnote_text:
            parts.append(f"*{footnote_text}*")
    return "\n\n".join(parts)


def slides_in(slides: list, start: int, end: int) -> list:
    return [s for s in slides if start <= s["page"] <= end and s["all_text"].strip()]


# ── Notion rendering ──────────────────────────────────────────────────────────


def render_notion_page(entry: dict, depth: int = 0) -> str:
    """Render a Notion page's content, recursing into children."""
    parts = []
    content = entry.get("content", "").strip()
    if content:
        parts.append(content)
    for child in entry.get("child_pages", []):
        child_content = child.get("content", "").strip()
        if child_content:
            parts.append(f"\n**{child['title']}**\n\n{child_content}")
    return "\n\n".join(parts)


# ── Section writer ────────────────────────────────────────────────────────────


def section(
    title: str,
    slides: list,
    slide_range: tuple[int, int],
    notion_pages: list[dict | None],
    f,
):
    f.write(f"\n---\n\n## {title}\n\n")

    # Write every non-empty slide in range
    for slide in slides_in(slides, *slide_range):
        f.write(f"> *Slide {slide['page']}*\n\n")
        f.write(render_slide(slide))
        f.write("\n\n")

    # Write Notion supplements
    for page in notion_pages:
        if not page:
            continue
        content = render_notion_page(page).strip()
        if content:
            f.write(f"\n### ✦ Notion: {page['title']}\n\n")
            f.write(content)
            f.write("\n\n")


# ── Main ──────────────────────────────────────────────────────────────────────


def main():
    print("Loading source data...")
    slides, catalog = load()
    ni = build_notion_index(catalog)
    print(f"  {len(slides)} slides | {len(ni)} Notion pages")

    # Helper: safe lookup
    def n(title: str) -> dict | None:
        page = ni.get(title)
        if not page:
            print(f"  [warn] Notion page not found: '{title}'")
        return page

    with OUTPUT.open("w", encoding="utf-8") as f:

        # ── Header ────────────────────────────────────────────────────────────
        f.write("# Revelation 6 — Comprehensive Study Content\n\n")
        f.write(
            "> **Source Material**: Faithful compilation of all content from the "
            "Revelation 6 multi-week slide deck (193 slides) and supplementary "
            "Notion study notes. Original language from the source materials is "
            "preserved throughout.\n"
        )
        f.write(f"> **PDF slides**: {len(slides)}  |  **Notion pages**: {len(ni)}\n\n")
        f.write("---\n\n")

        # ── Scripture Text ────────────────────────────────────────────────────
        f.write("## Scripture Text\n\n")
        esv = n("Chapter 6 Full Text (ESV)")
        if esv:
            f.write(render_notion_page(esv))
            f.write("\n\n")

        # ── Section 1: Foundation ─────────────────────────────────────────────
        section(
            "Section 1: Foundation — Why and How We Study (Sessions 1–3)",
            slides,
            (1, 53),
            [
                n("Context Discussion"),
                n("Bible Project Revelation"),
                n("Ancient Text Discoveries"),
                n("Apocalypse Overview (Baker)"),
                n("Reflection Question Notes"),
            ],
            f,
        )

        # ── Section 2: Past Chapter Reviews ───────────────────────────────────
        section(
            "Section 2: Past Chapter Reviews — Chapters 1–5 (Session 4)",
            slides,
            (54, 71),
            [
                n("Chapter 1 Presentation Summary "),
                n("Chapter 1 Study Detailed Summary"),
                n("Ch 2 Study Review Notes"),
                n("Chapter 3 Study Review"),
                n("Chapter 4 Study Review"),
                n("Chapter 5 Presentation Review"),
            ],
            f,
        )

        # ── Section 3: Chapter 6 Introduction ────────────────────────────────
        section(
            "Section 3: Revelation 6 — Setting the Scene & Background (Session 5)",
            slides,
            (72, 95),
            [
                n("Zechariah Notes"),
                n("Meyer on Zech Vision 1"),
                n("Meyer on Zechariah 6"),
                n("Quotes to Read Aloud"),
                n("Naked Bible Podcast Ch 6 notes"),
            ],
            f,
        )

        # ── Section 4: Seals 1–4 ─────────────────────────────────────────────
        section(
            "Section 4: The Four Horsemen — Seals 1–4 (Session 6)",
            slides,
            (96, 132),
            [
                n("Four Horsemen Chart"),
                n("Ezekiel Context"),
                n("Predominant views on Revelation"),
                n("Historical Interpretation of the 7 seals"),
            ],
            f,
        )

        # ── Section 5: Fifth Seal ─────────────────────────────────────────────
        section(
            "Section 5: The Fifth Seal — Souls Under the Altar (Session 7)",
            slides,
            (133, 165),
            [
                n("DDD Reference Entries"),
                n("Rev 3 White Garments Slides"),
                n("Lewis Problem of Pain"),
            ],
            f,
        )

        # ── Section 6: Sixth Seal ─────────────────────────────────────────────
        section(
            "Section 6: The Sixth Seal — Cosmic Upheaval (Session 8)",
            slides,
            (166, 193),
            [
                n("Passage Tool Summary "),
                n("Historical Interpretation of the 7 seals"),
            ],
            f,
        )

        # ── Appendix: Remaining Notion Pages ─────────────────────────────────
        f.write("\n---\n\n## Appendix: Additional Notion Material\n\n")
        appendix_pages = [
            "Quick notes",
            "1/11/26 Session outline",
            "The Great Tribulation",
        ]
        for title in appendix_pages:
            page = n(title)
            if page:
                content = render_notion_page(page).strip()
                if content:
                    f.write(f"### {page['title']}\n\n")
                    f.write(content)
                    f.write("\n\n")

    print(f"\n✓ comprehensive_content.md written")
    print(f"  Size: {OUTPUT.stat().st_size / 1024:.1f} KB")
    print(f"  Path: {OUTPUT.resolve()}")


if __name__ == "__main__":
    main()
