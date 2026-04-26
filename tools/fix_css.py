#!/usr/bin/env python3
"""
fix_css.py
Rebuilds style.css:
  1. Keeps the clean portion (lines 1-912)
  2. Applies typography changes (font, line-height, letter-spacing)
  3. Removes .tc and .section-time rules
  4. Replaces the two corrupted NEW COMPONENTS blocks with clean CSS
"""

import re

CSS_PATH = "/Users/patrickatwater/Documents/Revelation Review/style.css"

with open(CSS_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# ── 1. Truncate at first NEW COMPONENTS comment ──────────────────────────────
# Everything from the first ═══ NEW COMPONENTS comment onwards is corrupted/duplicate
marker = "/* ═══════════════════════════════════════════════════════\n   NEW COMPONENTS"
idx = content.find(marker)
assert idx != -1, "Could not find NEW COMPONENTS marker"
clean = content[:idx].rstrip()

# ── 2. Font: Georgia → Baskerville system stack ───────────────────────────────
clean = clean.replace(
    "font-family: 'Georgia', 'Times New Roman', serif;",
    "font-family: 'Baskerville', 'Baskerville Old Face', 'Hoefler Text', 'Palatino Linotype', Georgia, serif;",
)

# ── 3. Body line-height: 1.75 → 1.65 ─────────────────────────────────────────
# Only the body block has line-height: 1.75 in the clean section
clean = clean.replace(
    "    line-height: 1.75;\n    -webkit-font-smoothing: antialiased;",
    "    line-height: 1.65;\n    -webkit-font-smoothing: antialiased;",
)

# ── 4. .section-title: add letter-spacing ────────────────────────────────────
clean = clean.replace(
    "    font-size: 34px;\n    font-weight: normal;\n    color: var(--text);\n    margin-bottom: 8px;\n    line-height: 1.2;\n}",
    "    font-size: 34px;\n    font-weight: normal;\n    color: var(--text);\n    margin-bottom: 8px;\n    line-height: 1.2;\n    letter-spacing: 0.04em;\n}",
)

# ── 5. Remove .tc { ... } block (timestamps in nav) ───────────────────────────
clean = re.sub(r"\n\.tc \{[^}]+\}\n", "\n", clean)

# ── 6. Remove .section-time { ... } block ────────────────────────────────────
clean = re.sub(r"\n\.section-time \{[^}]+\}\n", "\n", clean)

# ── 7. Clean component CSS ────────────────────────────────────────────────────
new_components = r"""

/* ═══════════════════════════════════════════════════════
   COMPONENTS — synthesis, drill-down, Q&A, scripture
   ═══════════════════════════════════════════════════════ */

/* ── Synthesis card ────────────────────────────────────── */

.synth-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 28px 32px;
    margin-bottom: 24px;
    max-width: var(--content-max);
}

.synth-text {
    font-size: 17px;
    line-height: 1.8;
    color: var(--text);
    margin-bottom: 20px;
}

.synth-text strong {
    color: var(--text);
}

/* ── Key points list ───────────────────────────────────── */

.key-pts {
    list-style: none;
    padding: 0;
    margin: 0;
    border-top: 1px solid var(--border-dim);
    padding-top: 14px;
}

.key-pts li {
    padding: 9px 0;
    position: relative;
    padding-left: 20px;
    line-height: 1.65;
    font-size: 16px;
    border-bottom: 1px solid var(--border-dim);
}

.key-pts li:last-child {
    border-bottom: none;
}

.key-pts li::before {
    content: '\2192';
    position: absolute;
    left: 0;
    color: var(--gold-dim);
}

.key-pts strong {
    color: var(--text);
}

/* ── Pull quote ────────────────────────────────────────── */

.pull-quote {
    background: var(--surface);
    border-left: 3px solid var(--gold-dim);
    padding: 18px 24px;
    margin: 0 0 28px;
    font-style: italic;
    font-size: 16px;
    color: var(--text-muted);
    line-height: 1.9;
    border-radius: 0 var(--radius) var(--radius) 0;
    max-width: var(--content-max);
}

.pull-quote em {
    color: var(--text);
    font-style: normal;
}

.pull-quote cite {
    display: block;
    font-size: 13px;
    color: var(--text-dim);
    font-style: italic;
    margin-top: 10px;
}

/* ── Q&A grid ──────────────────────────────────────────── */

.qa-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
    margin-bottom: 28px;
    max-width: var(--content-max);
}

.qa-item {
    background: var(--card);
    border: 1px solid var(--border);
    border-left: 3px solid var(--s5);
    border-radius: var(--radius);
    padding: 16px 20px;
}

.qa-q {
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--s5);
    margin-bottom: 8px;
    font-style: normal;
}

.qa-a {
    font-size: 15px;
    color: var(--text-muted);
    line-height: 1.7;
}

.qa-a strong {
    color: var(--text);
}

.qa-a em {
    color: var(--text-muted);
}

/* ── Drill-down ────────────────────────────────────────── */

details.drill-down {
    background: var(--surface);
    border: 1px solid var(--border-dim);
    border-radius: var(--radius);
    margin-bottom: 24px;
    max-width: var(--content-max);
}

details.drill-down > summary {
    list-style: none;
    padding: 11px 18px;
    cursor: pointer;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--text-dim);
    user-select: none;
}

details.drill-down > summary::-webkit-details-marker {
    display: none;
}

details.drill-down > summary::marker {
    display: none;
}

details.drill-down > summary::after {
    content: ' \25be';
    color: var(--text-dim);
}

details.drill-down[open] > summary::after {
    content: ' \25b4';
}

.drill-body {
    padding: 12px 20px 20px;
    font-size: 14px;
    color: var(--text-muted);
    line-height: 1.75;
}

.drill-body p {
    margin-bottom: 10px;
}

.drill-body ul {
    list-style: none;
    padding: 0;
    margin: 8px 0;
}

.drill-body ul li {
    padding: 5px 0 5px 18px;
    position: relative;
    line-height: 1.65;
}

.drill-body li:last-child {
    border-bottom: none;
}

.drill-body li::before {
    content: '\2022';
    position: absolute;
    left: 2px;
    color: var(--text-dim);
}

.drill-body strong {
    color: var(--text);
}

.drill-body em {
    color: var(--text-muted);
}

.drill-body blockquote {
    border-left: 2px solid var(--border);
    padding-left: 14px;
    margin: 10px 0;
    color: var(--text-dim);
    font-style: italic;
    font-size: 13px;
    line-height: 1.75;
}

/* ── Scripture group labels ────────────────────────────── */

.seal-group-label {
    display: block;
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 0.18em;
    color: var(--text-dim);
    padding-top: 22px;
    padding-bottom: 8px;
    margin-bottom: 10px;
    border-bottom: 1px solid var(--border-dim);
}

/* ── Responsive ─────────────────────────────────────────── */

@media (max-width: 820px) {
    .qa-grid {
        grid-template-columns: 1fr;
    }

    .synth-card {
        padding: 20px 20px;
    }

    .synth-text {
        font-size: 15.5px;
    }
}
"""

final = clean + new_components

with open(CSS_PATH, "w", encoding="utf-8") as f:
    f.write(final)

line_count = final.count("\n")
print(f"Done. {line_count} lines written to {CSS_PATH}")

# Quick sanity checks
assert ".synth-card {" in final
assert ".key-pts li {" in final
assert ".pull-quote {" in final
assert ".qa-grid {" in final
assert "details.drill-down {" in final
assert ".seal-group-label {" in final
assert ".tc {" not in final
assert ".section-time {" not in final
assert "Baskerville" in final
assert "line-height: 1.65;" in final
assert "letter-spacing: 0.04em;" in final
print("All sanity checks passed.")
