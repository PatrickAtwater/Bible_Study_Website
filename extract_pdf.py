#!/usr/bin/env python3
"""
extract_pdf.py

Extracts all text from 'Revelation 6 - Copy.pdf'.

This PDF is a slide deck (960x540 per slide — 16:9 format).
Each page = one slide. Total: 193 slides.

Uses PyMuPDF (fitz) for font-aware extraction so we can distinguish
slide titles (large font) from body text and footnotes (smaller font).

Outputs pdf_extracted.json:
  {
    "source": "...",
    "total_slides": 193,
    "slides": [
      {
        "page": 1,
        "heading": "...",       # largest-font text block(s) on the slide
        "subheading": "...",    # second-tier text if present
        "body": [...],          # remaining text lines
        "footnotes": [...],     # small-font text (citations, references)
        "all_text": "...",      # full plain text concatenation
        "font_sizes_found": [...] # for debug / structure verification
      },
      ...
    ]
  }
"""

import json
from pathlib import Path

import fitz  # PyMuPDF

PDF_PATH = Path(__file__).parent / "Revelation 6 - Copy.pdf"
OUTPUT_FILE = Path(__file__).parent / "pdf_extracted.json"


# ── Extraction ──────────────────────────────────────────────────────────────────


def extract_slide(page: fitz.Page, page_num: int) -> dict:
    """
    Extract structured text from a single slide page.

    Strategy:
      - Pull all spans with font size and position.
      - Cluster by font size: top = heading, second = subheading,
        middle = body, bottom-small = footnote.
      - Preserve reading order (top-to-bottom, left-to-right by bbox.y0).
    """
    raw = page.get_text(
        "dict", flags=fitz.TEXT_PRESERVE_LIGATURES | fitz.TEXT_PRESERVE_WHITESPACE
    )

    # Collect all text spans with metadata
    spans: list[dict] = []
    for block in raw.get("blocks", []):
        if block.get("type") != 0:  # skip image blocks
            continue
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                text = span.get("text", "").strip()
                if not text:
                    continue
                flags = span.get("flags", 0)
                spans.append(
                    {
                        "text": text,
                        "size": round(span.get("size", 0), 1),
                        "bold": bool(flags & 16),
                        "y0": span.get("bbox", [0, 0, 0, 0])[1],  # top of span
                        "x0": span.get("bbox", [0, 0, 0, 0])[0],
                    }
                )

    if not spans:
        return {
            "page": page_num,
            "heading": None,
            "subheading": None,
            "body": [],
            "footnotes": [],
            "all_text": "",
            "font_sizes_found": [],
        }

    # Sort by vertical position (reading order)
    spans.sort(key=lambda s: (s["y0"], s["x0"]))

    # Identify font size tiers
    sizes = sorted(set(s["size"] for s in spans), reverse=True)
    font_sizes_found = sizes

    max_size = sizes[0]

    # Heading: spans at or near the largest font size (within 10%)
    heading_threshold = max_size * 0.90

    # Footnote heuristic: font size <= 12pt or <= 40% of max
    footnote_threshold = min(12.0, max_size * 0.40) if max_size > 20 else 0

    heading_spans: list[str] = []
    subheading_spans: list[str] = []
    body_spans: list[str] = []
    footnote_spans: list[str] = []

    # Determine second-tier size for subheadings (second distinct size group)
    sub_size = sizes[1] if len(sizes) > 1 else None
    sub_threshold = sub_size * 0.90 if sub_size else 0

    for span in spans:
        sz = span["size"]
        text = span["text"]

        if sz >= heading_threshold:
            heading_spans.append(text)
        elif sub_size and sz >= sub_threshold and sz < heading_threshold:
            subheading_spans.append(text)
        elif footnote_threshold > 0 and sz <= footnote_threshold:
            footnote_spans.append(text)
        else:
            body_spans.append(text)

    heading = " ".join(heading_spans).strip() or None
    subheading = " ".join(subheading_spans).strip() or None

    all_text_parts = []
    if heading:
        all_text_parts.append(heading)
    if subheading:
        all_text_parts.append(subheading)
    all_text_parts.extend(body_spans)
    all_text_parts.extend(footnote_spans)
    all_text = "\n".join(all_text_parts)

    return {
        "page": page_num,
        "heading": heading,
        "subheading": subheading,
        "body": body_spans,
        "footnotes": footnote_spans,
        "all_text": all_text,
        "font_sizes_found": font_sizes_found,
    }


# ── Main ────────────────────────────────────────────────────────────────────────


def main() -> None:
    print("=" * 60)
    print("PDF Extractor — Revelation 6 Slide Deck")
    print("=" * 60)

    if not PDF_PATH.exists():
        print(f"ERROR: File not found: {PDF_PATH}")
        return

    doc = fitz.open(str(PDF_PATH))
    total = len(doc)
    print(f"Opened: {PDF_PATH.name}")
    print(f"Total slides: {total}")
    print(
        f"Page size (first slide): {doc[0].rect.width:.0f} x {doc[0].rect.height:.0f}"
    )
    print("\nExtracting slides...")

    slides: list[dict] = []
    empty_count = 0

    for i in range(total):
        slide = extract_slide(doc[i], i + 1)
        slides.append(slide)

        if not slide["all_text"].strip():
            empty_count += 1

        # Progress indicator every 25 slides
        if (i + 1) % 25 == 0 or (i + 1) == total:
            print(f"  Processed {i + 1}/{total} slides...")

    doc.close()

    output = {
        "source": PDF_PATH.name,
        "total_slides": total,
        "empty_slides": empty_count,
        "slides": slides,
    }

    OUTPUT_FILE.write_text(json.dumps(output, indent=2, ensure_ascii=False))

    print(f"\n✓ Extraction complete")
    print(f"  Total slides: {total}")
    print(f"  Empty slides: {empty_count}")
    print(f"  Non-empty slides: {total - empty_count}")
    print(f"  Output: {OUTPUT_FILE}")

    # Print a sample of the first 10 non-empty slides for verification
    print("\n" + "=" * 60)
    print("SAMPLE — First 10 non-empty slides:")
    print("=" * 60)
    shown = 0
    for slide in slides:
        if slide["all_text"].strip() and shown < 10:
            print(f"\n[Slide {slide['page']}]  font sizes: {slide['font_sizes_found']}")
            if slide["heading"]:
                print(f"  HEADING:    {slide['heading']}")
            if slide["subheading"]:
                print(f"  SUBHEADING: {slide['subheading']}")
            for line in slide["body"][:4]:
                print(f"  body:       {line}")
            if slide["footnotes"]:
                print(f"  footnotes:  {slide['footnotes'][:2]}")
            shown += 1


if __name__ == "__main__":
    main()
