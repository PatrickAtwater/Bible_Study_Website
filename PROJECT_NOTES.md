# Revelation 6 — 1-Hour Review: Project Notes

> Last updated: April 19, 2026

---

## What This Is

A single-page scrollytelling web app for presenting a 1-hour synthesis/review of a multi-week Revelation 6 Bible study. It opens by double-clicking `index.html` — no server, no build tools, no npm. Works both projected on a screen and on a phone (local file).

---

## Files

| File                  | Purpose                                                     | Lines |
| --------------------- | ----------------------------------------------------------- | ----- |
| `index.html`          | The presentation — all content                              | ~405  |
| `style.css`           | All styling — dark manuscript aesthetic                     | ~1045 |
| `script.js`           | Progress bar, scroll-reveal, nav, Presenter Mode            | 134   |
| `review_outline.md`   | Source outline (79 slides, 78 KB) — approved content source | —     |
| `tools/write_html.py` | Helper script used to write index.html (can delete)         | —     |

---

## Design & Technical Decisions

### Aesthetic
- Dark manuscript: `--bg: #0d0c0a`, Georgia serif, `--gold: #c4981e`
- Seal color system: `--s1` through `--s6` (one per seal), used on section cards and borders
- Fixed 230px sidebar with section jump links, timing stamps, and active-section highlighting via IntersectionObserver

### Fonts (bumped for projection legibility)
- Section titles: 34px
- Body text: 17px
- Slide-body: 16px
- Presenter Mode base: **21px** (toggled via `body.presenter` class)

### Presenter Mode
- Toggle with keyboard shortcut **`P`**
- Hides sidebar, expands content to full width
- Bumps base font size to 21px, `.slide-body` to 18px
- Implemented in `script.js` — `body.presenter` CSS class switches layout

### Scroll Reveal
- `.slide-card`, `.notion-card`, `.arc-card`, `.disc-card` start at `opacity: 0` and animate in via `IntersectionObserver`
- `.synth-card` is **intentionally excluded** — starts fully visible, no animation
- Do not add `.synth-card` to the `revealTargets` selector in `script.js`

---

## Component System (CSS Classes)

All new components were appended to `style.css` after the prior component definitions.

| Class                | What it renders                                                                                                           |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| `.synth-card`        | Synthesis lead card for each section. Always visible. Can be modified with `.gold`, `.teal`, `.s5`, `.s6` color variants. |
| `.synth-text`        | Large synthesis paragraph inside `.synth-card`                                                                            |
| `.key-pts`           | Arrow-prefixed (`→`) bullet list. Used inside `.synth-card` and supplement panels.                                        |
| `.pull-quote`        | Block quote with gold left border + `<cite>` attribution                                                                  |
| `.qa-grid`           | 2-column CSS grid for Q&A pairs. Collapses to 1-col at ≤820px.                                                            |
| `.qa-item`           | Individual Q&A card with violet left border                                                                               |
| `.qa-q`              | Question label — small caps, colored by seal                                                                              |
| `.qa-a`              | Answer body — 15px, muted color                                                                                           |
| `details.drill-down` | Collapsible deep-dive panel. Summary shows "Expand" / "Collapse".                                                         |
| `.drill-body`        | Content area inside drill-down. Has its own bullet and blockquote sub-styles.                                             |

---

## Content Philosophy

### The Shift (why the HTML was rewritten)

The original version was a **slide dump** — 2156 lines of verbatim bullet points reproduced slide-by-slide. The rewrite moved to **synthesis + drill-down**:

> "I need to synthesize, not restate. Look at the whole structure of the study, then drill down. Should be at the summary/synthesis level with key text from the slides retained."

### Structure per section
1. **Synthesis paragraph** (`.synth-text`) — agent-authored condensation of the section's argument
2. **Key insights** (`.key-pts`) — 3–5 distilled takeaways
3. **Pull quotes** (`.pull-quote`) — verbatim scholar quotes retained where they carry weight
4. **Drill-down** (`details.drill-down`) — deeper detail for those who want it, collapsed by default

### Fidelity rule
- Key quotes from Heiser, Beale, Meyer, Lewis, 4 Ezra are **verbatim**
- Synthesis paragraphs are authored condensations — every claim traces to the source material
- No AI filler

---

## Section-by-Section Content Summary

### Scripture (`#scripture`)
Full ESV text of Revelation 6 — verbatim, unchanged from prior version.

### Supplement A (`#supplement-a`) — *How We Approach This Text*
Collapsed `<details>` panel. Three key-pts:
- Goal: worship + discipleship, not intellectual exercise
- Context principle: read in the context of the biblical writers
- Heiser quote on the hermeneutical principle

### Supplement B (`#supplement-b`) — *What Chs 1–5 Established*
Collapsed `<details>` panel. Four key-pts (one per chapter):
- Ch 1: High Christology — Jesus holds the keys of Death and Hades
- Chs 2–3: The Conquering Ones — *nikān* doesn't require physical survival
- Ch 4: Throne Room as Covenant Lawsuit genre
- Ch 5: Investiture (not enthronement) of the Lamb — authorization to execute God's plan (Aune / Daniel 7)

### §1 Setting the Scene (`#section-1`) — *0:08–0:13*
Single `.synth-card.gold`. Four key-pts:
- Ch 6 structure overview
- First-century interpretive anchor
- The Anthropomorphic Lamb question
- Christological thread: the keys of Death and Hades are in use

### §2 Zechariah (`#section-2`) — *0:13–0:20*
`.synth-card.teal` + Meyer pull-quote + drill-down.
- Core argument: Zech 1 (omniscience, covert horses) → Zech 6 (omnipotence, overt chariots) → Rev 6 (Lamb commands the emissaries)
- The Passover Reversal: the Slain Lamb *is* the destroyer
- Heiser: "Part of Christology is Jesus is not just the gentle savior. He is the destroying judge."
- Drill-down: Zech 1 vs. Zech 6 comparison table + Beale quote + Meyer quote on Persian imperial context

### §3 Four Horsemen (`#section-3`) — *0:20–0:35*
Three cards + Lewis pull-quote:

**OT Grounding card** (`#ot-grounding`): Deut 32, Ezek 14, Matt 24 — the fourfold judgment template (sword, famine, pestilence, wild beasts). John is escalating a tradition, not inventing one.

**Seal table** (`#seal-table`): `.slide-card.gold` with a 4-row table:
- 1st (White): Conquest — Parthian bow, *stephanos*
- 2nd (Red): War — "great sword" appears only in Isa 27, Jer 25, Ezek 21 (all judgment contexts)
- 3rd (Black): Famine — 8–16× inflation; the unidentified voice = God
- 4th (Pale/*chlōros*): Death — Death + Hades; authority over ¼ of the earth; Ezek 14:21 restated

**Synthesis card** (`#seals-synthesis`): Two interpretive stakes:
- Sequential or simultaneous? → Simultaneous (4th seal summarizes; OT precedents; saints in 6:9–11 suffered under all four)
- Who is targeted? → Both groups, dual purpose (Beale: tools of sanctification AND punishment)
- When? → Already, since Ch 5 investiture. Not reserved for a future tribulation.
- Christ's role: he *summons* the horsemen — suffering is authorized and purposed

**Lewis pull-quote**: "It is natural for us to wish that God had designed for us a less glorious and less arduous destiny; but then we are wishing not for more love but for less." (*The Problem of Pain*)

### §4 Fifth Seal (`#section-4`) — *0:35–0:47*
Brief `.synth-card.s5` + **6-item Q&A grid** + Beale pull-quote + drill-down.

The six Q&A pairs and where the study landed:

| Question                    | Answer                                                                                                                      |
| --------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Which altar?                | Altar of Incense (not Bronze — Christ's sacrifice is once-for-all, Heb 10:11–13)                                            |
| Why "under" the altar?      | Blood imagery (poured at base) + divine protection (Matt 10:28)                                                             |
| Who are the souls?          | YHWH-worshippers physically slain — *ἐσφαγμένων* always = physical death in Revelation; note the root fallacy on *martyria* |
| What does "How long?" mean? | OT imprecatory appeal — "holy and true" calls on God's own character to act; paralleled in 4 Ezra 4:33–43 and 1 Enoch 9:10  |
| What do white robes mean?   | Heavenly rulership, not merely cleansing — membership in God's ruling family-body (Heiser / divine council)                 |
| Why must they wait?         | *Numerus praedestinatorum* — a predetermined number must be complete (Gen 15:16; Dan 8:23; Rom 11:25; Col 1:24)             |

Beale pull-quote: "Christian suffering does not hinder the fulfillment of the eschaton but rather inevitably leads to its inauguration."

Drill-down: 4 Ezra 4:35–36 parallel, 1 Enoch 9:10, intermediate state (white robe ≠ resurrection body; that's Rev 20:4; treasury of souls language from 1 Enoch 39:4–5).

### §5 Sixth Seal (`#section-5`) — *0:47–0:57*
`.synth-card.s6` + Heiser pull-quote + drill-down.

Five key-pts:
- **OT sources**: Isa 13, 24, 34:4 (most verbally precise), Ezek 32, Joel 2–3, Hab 3
- **Three interlocking themes**: Cosmic unraveling · Universal accountability (sixfold sweep) · Unanswerable wrath ("Who can stand?" = rhetorical)
- **Supernatural scope**: Isa 34's *tseva'am* = LXX *dynamis* (Paul's word for supernatural powers); falling stars in 1 Enoch = Watcher rebellion
- **Christology**: OT "wrath of YHWH" reframed as "wrath of the Lamb" — "their wrath"
- **Interpretive debate**: Beale argues final judgment (answers Seal 5 cry; parallels Rev 16:18–20 and 20:11; totality vs. ⅓ in trumpets)

Heiser pull-quote: "When Scripture uses metaphorical, symbolic, figurative language, the point is not that we're talking about something that is less than real. We're talking about something **more than real**, in a physical, earthly sense."

Drill-down: Verse-by-verse imagery table with OT sources (9 rows: earthquake → "Who can stand?") + note on the sixfold social sweep (Aune) + Gen 3:9 typology (Beale: sinful history must end the way it began).

### Synthesis + Discussion (`#synthesis`) — *0:57–1:00*
Three `.arc-card` summary grid + four `.disc-card` discussion questions.

Arc cards:
- Seals 1–4: Christ summons the horsemen — authorized, purposeful, dual-use judgments
- Seal 5: "How Long?" → white robes (vindication now) + wait (the number is not complete)
- Seal 6: Day of the LORD arrives — "Who can stand?" is the chapter's final word

Discussion questions grouped by section (§2 Christology · §3 Four Horsemen · §4 Fifth Seal · §5 Sixth Seal).

---

## Known Issues / Watch Points

- **Shell heredocs are broken** in the active terminal session — use `tools/write_html.py` (Python direct file write) any time the full HTML needs to be regenerated. Do not use `python3 << 'EOF'` in the terminal.
- The `tools/write_html.py` helper script can be deleted once the content is stable.
- If adding new animated components, check `script.js` line ~15 — the `revealTargets` selector must **not** include `.synth-card`.
- `style.css` was appended to (not replaced) — if the file gets duplicated component blocks, search for `.synth-card` to find where the new block starts (~line 910).
