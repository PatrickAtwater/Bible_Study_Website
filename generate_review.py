#!/usr/bin/env python3
"""
generate_review.py

Produces review_outline.md — the condensed 1-hour review blueprint.

APPROACH:
  The primary question driving selection: "What did we LEARN?"
  Structure is organized around themes and key insights, not slide order.
  Revelation 6 content is the focus (~80% of the time).
  The Bible study method and Ch 1-5 reviews are brief supplement sections —
  mentioned and accessible, but not dwelled on.

  Original language only. No paraphrase, no AI filler.
  Every word traces back to a source slide or Notion page.

1-Hour Arc:
  [0:00]  Prologue: How We Approach This Text          (3 min)  [SUPPLEMENT]
  [0:03]  Foundation: What Chapters 1–5 Established    (5 min)  [SUPPLEMENT]
  [0:08]  Revelation 6 — Setting the Scene             (5 min)
  [0:13]  The OT Background: Zechariah                 (7 min)
  [0:20]  Seals 1–4: The Four Horsemen                (15 min)
  [0:35]  The Fifth Seal: Souls Under the Altar        (12 min)
  [0:47]  The Sixth Seal: Cosmic Upheaval              (10 min)
  [0:57]  Synthesis + Discussion                        (3 min)
  [1:00]  End
"""

import json
from pathlib import Path

PDF_JSON = Path("pdf_extracted.json")
NOTION_JSON = Path("notion_catalog.json")
OUTPUT = Path("review_outline.md")


# ── Helpers ────────────────────────────────────────────────────────────────────


def load():
    slides_list = json.loads(PDF_JSON.read_text())["slides"]
    slides = {s["page"]: s for s in slides_list}
    catalog = json.loads(NOTION_JSON.read_text())["catalog"]
    return slides, catalog


def build_notion_index(catalog: list) -> dict[str, dict]:
    index: dict[str, dict] = {}

    def crawl(entries):
        for e in entries:
            index[e["title"]] = e
            crawl(e.get("child_pages", []))

    crawl(catalog)
    return index


def slide_text(s: dict, include_heading: bool = True) -> str:
    """Return the full original text of a slide."""
    parts = []
    if include_heading and s.get("heading"):
        parts.append(f"##### {s['heading']}")
    if s.get("subheading") and s["subheading"].strip():
        parts.append(s["subheading"].strip())
    for line in s.get("body", []):
        if line.strip():
            parts.append(line.strip())
    if s.get("footnotes"):
        fn = "  |  ".join(f for f in s["footnotes"] if f.strip())
        if fn:
            parts.append(f"*{fn}*")
    return "\n\n".join(parts)


def write_slide(f, slides: dict, page: int, label: str | None = None):
    s = slides.get(page)
    if not s or not s["all_text"].strip():
        return
    tag = label or f"Slide {page}"
    f.write(f"> *{tag} — p.{page}*\n\n")
    f.write(slide_text(s))
    f.write("\n\n")


def write_notion(f, ni: dict, title: str, note: str | None = None):
    page = ni.get(title)
    if not page:
        return
    content = page.get("content", "").strip()
    if not content:
        return
    label = note or title
    f.write(f"\n**✦ Notion — {label}**\n\n")
    f.write(content)
    f.write("\n\n")


# ── Main ───────────────────────────────────────────────────────────────────────


def main():
    print("Loading source data...")
    slides, catalog = load()
    ni = build_notion_index(catalog)
    print(f"  {len(slides)} slides | {len(ni)} Notion pages")

    with OUTPUT.open("w", encoding="utf-8") as f:

        # ── Header ─────────────────────────────────────────────────────────────
        f.write("# Revelation 6 — 1-Hour Review\n\n")
        f.write(
            "> All content drawn verbatim from source slides and Notion notes. "
            "Original language throughout — no paraphrase.\n\n"
        )

        # Scripture text — always present, always first
        esv = ni.get("Chapter 6 Full Text (ESV)")
        if esv:
            f.write("---\n\n## The Text: Revelation 6 (ESV)\n\n")
            f.write(esv.get("content", "").strip())
            f.write("\n\n")

        # ══════════════════════════════════════════════════════════════════════
        # SUPPLEMENT A — How We Approach This Text
        # Brief, 3 min. Not the focus — but sets why we study the way we do.
        # ══════════════════════════════════════════════════════════════════════
        f.write("---\n\n")
        f.write("> ### ↓ SUPPLEMENT A: How We Approach This Text\n")
        f.write("> *Reference — not primary session content. Mention briefly.*\n\n")

        # Purpose in one slide
        write_slide(f, slides, 5, "Purpose for Our Study")

        # The single most important methodological insight
        write_slide(f, slides, 10, "Context in Bible Study")

        # ══════════════════════════════════════════════════════════════════════
        # SUPPLEMENT B — What Chapters 1–5 Established
        # 5 min. Key themes that directly feed into Ch 6. Brief.
        # ══════════════════════════════════════════════════════════════════════
        f.write("---\n\n")
        f.write("> ### ↓ SUPPLEMENT B: What Chapters 1–5 Established\n")
        f.write(
            "> *The themes here are load-bearing for Ch 6. Mention the key insight per chapter — move on.*\n\n"
        )

        f.write("**Chapter 1 — High Christology**\n\n")
        write_slide(f, slides, 57, "Ch 1: Christology")

        f.write("**Chapters 2–3 — The Conquering Ones**\n\n")
        write_slide(f, slides, 62, "Ch 2: Suffering and Faithfulness")
        write_slide(f, slides, 64, "Ch 3: Book of Life, White Garments")

        f.write("**Chapter 4 — The Throne Room**\n\n")
        write_slide(f, slides, 67, "Ch 4 Main Points")

        f.write("**Chapter 5 — The Scroll and the Worthy Lamb**\n\n")
        write_slide(f, slides, 70, "Ch 5: The Scroll and Worthiness")

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 1 — Revelation 6: Setting the Scene
        # 0:08 – 0:13 (5 min)
        # ══════════════════════════════════════════════════════════════════════
        f.write("---\n\n## Section 1 — Setting the Scene `[0:08 – 0:13]`\n\n")

        # Goal and lens for reading
        write_slide(f, slides, 78, "Chapter 6: Goal")
        write_slide(f, slides, 79, "Chapter 6 Structure")
        write_slide(f, slides, 80, "Setting the Scene")

        # The Lamb — critical for understanding who is opening the seals
        write_slide(f, slides, 81, "Review: Terminology — The Lamb")

        # Transition: how Ch 5 investiture directly enables Ch 6
        write_slide(f, slides, 82, "Rev 6:1-8 — The Four Horsemen (Overview)")
        write_slide(f, slides, 83, "The Anthropomorphic Lamb")

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 2 — The OT Background: Zechariah
        # 0:13 – 0:20 (7 min)
        # What We Learned: God has precedent for sending out horsemen to patrol
        # the earth. Zechariah's two bookend visions frame exactly what John sees.
        # ══════════════════════════════════════════════════════════════════════
        f.write(
            "---\n\n## Section 2 — The OT Background: Zechariah `[0:13 – 0:20]`\n\n"
        )

        f.write("### Why Zechariah?\n\n")
        write_slide(f, slides, 85, "Zechariah: Context")
        write_slide(f, slides, 86, "Zechariah's Visions — Structure")

        f.write("### Vision 1 (Zech 1) and Vision 8 (Zech 6): The Bookend Visions\n\n")
        write_slide(f, slides, 89, "Vision 1: Characters and Meaning")
        write_slide(f, slides, 90, "Vision 8: Zechariah 6")
        write_slide(f, slides, 91, "Comparison Table: Vision 1 and Vision 8")

        f.write("### What This Means for Reading Revelation 6\n\n")
        write_slide(f, slides, 92, "Connecting Back to Revelation 6")
        write_slide(
            f, slides, 93, "Christology Revisited — The Lamb as Angel of the Lord"
        )
        write_slide(f, slides, 94, "The Lamb as the Destroyer")

        write_notion(
            f, ni, "Quotes to Read Aloud", "Meyer (WBC) — Quotes to Read Aloud"
        )

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 3 — Seals 1–4: The Four Horsemen
        # 0:20 – 0:35 (15 min)
        # What We Learned:
        #   - Christ is sovereign — He summons the horsemen; they do not act on their own
        #   - The four form a unified pattern: Conquest → War → Famine → Death
        #   - Rooted in OT fourfold judgment language (Ezek 14, Deut 32, Matt 24)
        #   - Partial judgment: "a fourth of the earth" — scope has limits
        #   - These may be ongoing, not sequential future eras
        # ══════════════════════════════════════════════════════════════════════
        f.write(
            "---\n\n## Section 3 — Seals 1–4: The Four Horsemen `[0:20 – 0:35]`\n\n"
        )

        f.write("### OT Grounding\n\n")
        write_slide(f, slides, 98, "Zechariah 1 & 6 Review")
        write_slide(f, slides, 99, "Deut 32:12-23 — Divine Judgment Pattern")
        write_slide(f, slides, 100, "Ezekiel 14:12-23 — Fourfold Judgment")
        write_slide(f, slides, 101, "Matthew 24:3-14 — Christ's Own Foretelling")

        f.write("### The First Seal — Conquest (Rev 6:1–2)\n\n")
        write_slide(f, slides, 106, "The White Horse")
        write_slide(f, slides, 111, "Identity of the Rider: Most Likely Reading")
        write_slide(f, slides, 112, "First Seal Summary")

        f.write("### The Second Seal — War (Rev 6:3–4)\n\n")
        write_slide(f, slides, 114, "Second Seal — 'Take Peace from the Earth'")
        write_slide(f, slides, 116, "Second Seal — 'A Great Sword' / Summary")

        f.write("### The Third Seal — Famine (Rev 6:5–6)\n\n")
        write_slide(f, slides, 118, "Third Seal — Famine Imagery")
        write_slide(f, slides, 121, "Third Seal Summary")

        f.write("### The Fourth Seal — Death (Rev 6:7–8)\n\n")
        write_slide(f, slides, 124, "Fourth Seal — 'Death and Hades'")
        write_slide(f, slides, 126, "Fourth Seal — Fourfold OT Judgement")

        f.write("### Synthesis: What Did We Learn?\n\n")
        write_slide(f, slides, 127, "Summary Table: Plagues of the Four Horsemen")
        write_slide(f, slides, 128, "Sequential vs. Simultaneous — Key Debate")
        write_slide(f, slides, 130, "Synthesizing the First Four Seals")
        write_slide(
            f, slides, 131, "Key Takeaway: Christ's Sovereignty over the Horsemen"
        )
        write_slide(f, slides, 132, "Key Takeaway: The Dual Purpose of the Trials")

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 4 — The Fifth Seal: Souls Under the Altar
        # 0:35 – 0:47 (12 min)
        # What We Learned:
        #   - The altar is the Altar of Incense — tied to the Throne of God
        #   - "Under" = blood poured at the base → their lives given as offering
        #   - Who they are: YHWH worshippers slain for faithfulness
        #   - "How Long?" is imprecatory prayer — deeply OT-rooted, not wrong to pray
        #   - God's answer: white robes (vindication) + wait (His plan will not be altered)
        #   - The predetermined number: martyrdom has cosmic weight in God's plan
        # ══════════════════════════════════════════════════════════════════════
        f.write(
            "---\n\n## Section 4 — The Fifth Seal: Souls Under the Altar `[0:35 – 0:47]`\n\n"
        )

        f.write("### The Three Key Questions\n\n")
        write_slide(f, slides, 134, "Questions to Explore: Rev 6:9-11")

        f.write("### Which Altar?\n\n")
        write_slide(f, slides, 135, "The Two Altars — Background")
        write_slide(f, slides, 141, "Conclusion: The Altar of Incense")
        write_slide(f, slides, 142, "Why Are the Souls 'Under' the Altar?")

        f.write("### Who Are the Souls?\n\n")
        write_slide(f, slides, 144, "Who Are the Souls? — Range of Interpretations")
        write_slide(
            f, slides, 145, "Word Study: μαρτυρία — What It Does and Doesn't Mean"
        )

        f.write("### The Plea: 'How Long?'\n\n")
        write_slide(f, slides, 146, "The Plea: 'How Long?' — OT Roots")
        write_slide(f, slides, 147, "'O Sovereign Lord, holy and true…'")
        write_slide(
            f, slides, 154, "The Cry for Vengeance — 'Blood Crying Out' Imagery"
        )

        f.write("### Parallel: 4 Ezra\n\n")
        write_slide(f, slides, 151, "4 Ezra 4:33-43 — Text")
        write_slide(
            f, slides, 152, "Insights from 4 Ezra — Themes Common to Rev 6:9-11"
        )
        write_slide(f, slides, 153, "Other Examples of 'How Long' — Zech 1:12, 1 Enoch")

        f.write("### The Response\n\n")
        write_slide(f, slides, 155, "The Response — White Robes Granted")
        write_slide(f, slides, 156, "'Given a White Robe' — Ch 3 Connection")
        write_slide(f, slides, 158, "How Do Souls Wear Robes? — The Intermediate State")
        write_slide(
            f, slides, 160, "'Wait a Little Longer' — God's Plan Will Not Be Altered"
        )
        write_slide(
            f, slides, 161, "'Until the Number Is Complete' — Numerus Praedestinatorum"
        )

        f.write("### Fifth Seal Summary\n\n")
        write_slide(f, slides, 163, "Fifth Seal Summary and Reflection")

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 5 — The Sixth Seal: Cosmic Upheaval
        # 0:47 – 0:57 (10 min)
        # What We Learned:
        #   - John is not predicting from scratch — he is weaving centuries of
        #     "Day of the LORD" prophetic language into one vision
        #   - Primary OT mosaic: Isaiah, Joel, Ezekiel, Habakkuk
        #   - Literal or metaphorical? Heiser: "not less than real — more than real"
        #   - The "falling stars" language carries a supernatural/cosmic horizon
        #   - Sixfold social sweep: no rank exempts anyone
        #   - Christological center: "wrath of the Lamb" — the Lamb and the Throne
        #     share the judicial role
        #   - "Who can stand?" — the question is rhetorical. Only those sheltered
        #     by the Lamb.
        # ══════════════════════════════════════════════════════════════════════
        f.write(
            "---\n\n## Section 5 — The Sixth Seal: Cosmic Upheaval `[0:47 – 0:57]`\n\n"
        )

        f.write("### John's Method: Prophetic Recapitulation\n\n")
        write_slide(
            f,
            slides,
            171,
            "OT 'Apocalyptic Quarry' — Heiser: 'Everything into the Blender'",
        )
        write_slide(f, slides, 173, "Isaiah: The Foundation Layer")
        write_slide(f, slides, 174, "Joel, Ezekiel, and Habakkuk")
        write_slide(f, slides, 177, "OT Quarry Synthesis — John's Method")

        f.write("### Cosmic and Supernatural Scope\n\n")
        write_slide(f, slides, 178, "Isa 34:4 — 'The Host of Heaven'")
        write_slide(f, slides, 179, "'Wandering/Falling Stars' as Rebellion Language")

        f.write("### Literal or Metaphorical?\n\n")
        write_slide(f, slides, 180, "Literal or Metaphorical? — The Question")
        write_slide(f, slides, 181, "Heiser on 'Figurative' Interpretation")
        write_slide(f, slides, 182, "Final Judgment or Pre-Tribulation Turmoil?")

        f.write("### The Vision, Verse by Verse\n\n")
        write_slide(f, slides, 172, "Imagery Map: Verses 12–17")
        write_slide(f, slides, 184, "v.12 — Earthquake, Sun Black, Moon Like Blood")
        write_slide(f, slides, 185, "v.13–14 — Stars Fall, Sky Rolls Up Like a Scroll")
        write_slide(f, slides, 186, "v.15 — Sixfold Social Sweep: No One Is Exempt")
        write_slide(
            f, slides, 187, "v.16 — 'Hide Us from the Face of Him on the Throne'"
        )
        write_slide(f, slides, 188, "v.17 — 'Who Can Stand?'")

        f.write("### Christology: The Throne and the Lamb\n\n")
        write_slide(
            f, slides, 189, "The Throne + The Lamb Share the Divine Judicial Role"
        )

        f.write("### Sixth Seal Summary\n\n")
        write_slide(f, slides, 190, "Sixth Seal Summary (I)")
        write_slide(f, slides, 191, "Sixth Seal Summary (II)")

        write_notion(
            f,
            ni,
            "Passage Tool Summary ",
            "OT Allusions — Passage Tool Summary (Rev 6:12-17)",
        )

        # ══════════════════════════════════════════════════════════════════════
        # SYNTHESIS + DISCUSSION
        # 0:57 – 1:00 (3 min)
        # ══════════════════════════════════════════════════════════════════════
        f.write("---\n\n## Synthesis + Discussion `[0:57 – 1:00]`\n\n")

        f.write("### The Arc of Chapter 6\n\n")
        f.write(
            "Seals 1–4: Christ sovereignly summons the horsemen — "
            "conquest, war, famine, death — as ongoing, overlapping judgments "
            "rooted in OT fourfold-judgment language.\n\n"
            "Seal 5: The martyred faithful cry 'How Long?' from beneath the "
            "altar — God answers with assurance (white robes) and a promise: "
            "His plan will not be altered by their plea.\n\n"
            "Seal 6: The Day of the LORD arrives — cosmic upheaval drawn from "
            "Isaiah, Joel, Ezekiel, Habakkuk — culminating in the unanswerable "
            "question: 'Who can stand?'\n\n"
        )

        # Discussion questions — one per major section
        f.write("### Discussion Questions\n\n")
        write_slide(f, slides, 95, "Seals Intro — Review Questions")
        write_slide(f, slides, 129, "Seals 1–4 — Questions to Consider")
        write_slide(f, slides, 164, "Fifth Seal — Questions for Reflection")
        write_slide(f, slides, 192, "Sixth Seal — Discussion Questions")

    print(f"\n✓ review_outline.md written")
    print(f"  Size: {OUTPUT.stat().st_size / 1024:.1f} KB")
    print(f"  Path: {OUTPUT.resolve()}")

    selected = [
        5,
        10,
        57,
        62,
        64,
        67,
        70,
        78,
        79,
        80,
        81,
        82,
        83,
        85,
        86,
        89,
        90,
        91,
        92,
        93,
        94,
        98,
        99,
        100,
        101,
        106,
        111,
        112,
        114,
        116,
        118,
        121,
        124,
        126,
        127,
        128,
        130,
        131,
        132,
        134,
        135,
        141,
        142,
        144,
        145,
        146,
        147,
        154,
        151,
        152,
        153,
        155,
        156,
        158,
        160,
        161,
        163,
        171,
        173,
        174,
        177,
        178,
        179,
        180,
        181,
        182,
        172,
        184,
        185,
        186,
        187,
        188,
        189,
        190,
        191,
        95,
        129,
        164,
        192,
    ]
    found = [p for p in selected if slides.get(p)]
    print(f"  Slides selected: {len(found)} (from 193 total)")


if __name__ == "__main__":
    main()
