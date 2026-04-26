#!/usr/bin/env python3
"""
fix_typography.py
1. Switch body font from Baskerville serif → clean system sans-serif
2. Fix all bullet lists to use native list-style (disc/circle/square)
   instead of invisible ::before pseudo-elements
3. Increase bullet/arrow marker visibility
"""

CSS_PATH = "/Users/patrickatwater/Documents/Revelation Review/style.css"

with open(CSS_PATH, "r", encoding="utf-8") as f:
    css = f.read()

original_len = len(css)

# ── 1. FONT ──────────────────────────────────────────────────────────────────

css = css.replace(
    "font-family: 'Baskerville', 'Baskerville Old Face', 'Hoefler Text', 'Palatino Linotype', Georgia, serif;",
    "font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, 'Helvetica Neue', Arial, sans-serif;",
)

# Body line-height: sans needs a little less
css = css.replace(
    "body {\n    background: var(--bg);\n    color: var(--text);\n    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, 'Helvetica Neue', Arial, sans-serif;\n    line-height: 1.65;",
    "body {\n    background: var(--bg);\n    color: var(--text);\n    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, 'Helvetica Neue', Arial, sans-serif;\n    line-height: 1.6;",
)

# Section title: sans-serif works better with slightly heavier weight
css = css.replace(
    ".section-title {\n    font-size: 34px;\n    font-weight: normal;",
    ".section-title {\n    font-size: 34px;\n    font-weight: 600;",
)

# Page header h1: bump weight
css = css.replace(
    ".page-header h1 {\n    font-size: 52px;\n    font-weight: normal;",
    ".page-header h1 {\n    font-size: 52px;\n    font-weight: 700;",
)

# synth-text: adjust line-height for sans
css = css.replace(
    ".synth-text {\n    font-size: 17px;\n    line-height: 1.8;",
    ".synth-text {\n    font-size: 17px;\n    line-height: 1.7;",
)

# ── 2. SLIDE-BODY BULLETS ─────────────────────────────────────────────────────

# Top-level: switch from custom ::before to native disc
css = css.replace(
    """.slide-body ul {
    list-style: none;
    padding: 0;
}

.slide-body>ul>li {
    padding-left: 18px;
    position: relative;
    margin-bottom: 5px;
}

.slide-body>ul>li::before {
    content: '•';
    position: absolute;
    left: 2px;
    color: var(--text-dim);
}""",
    """.slide-body ul {
    list-style: disc;
    padding-left: 22px;
}

.slide-body>ul>li {
    margin-bottom: 5px;
}""",
)

# Second level: circle
css = css.replace(
    """.slide-body ul ul {
    padding-left: 20px;
    margin-top: 4px;
}

.slide-body ul ul li {
    position: relative;
    padding-left: 16px;
    margin-bottom: 3px;
    color: var(--text-muted);
    font-size: 15px;
    line-height: 1.75;
}

.slide-body ul ul li::before {
    content: '›';
    position: absolute;
    left: 2px;
    color: var(--text-dim);
}""",
    """.slide-body ul ul {
    list-style: circle;
    padding-left: 20px;
    margin-top: 4px;
}

.slide-body ul ul li {
    margin-bottom: 3px;
    color: var(--text-muted);
    font-size: 15px;
    line-height: 1.75;
}""",
)

# Third level: square
css = css.replace(
    """.slide-body ul ul ul {
    padding-left: 16px;
}

.slide-body ul ul ul li {
    font-size: 14.5px;
}

.slide-body ul ul ul li::before {
    content: '–';
}""",
    """.slide-body ul ul ul {
    list-style: square;
    padding-left: 16px;
}

.slide-body ul ul ul li {
    font-size: 14.5px;
}""",
)

# ── 3. DISC-CARD BULLETS (discussion questions) ───────────────────────────────
# Keep the "?" marker but make it visible and remove the need for position:relative

css = css.replace(
    """.disc-card ul li::before {
    content: '?';
    position: absolute;
    left: 3px;
    color: var(--text-dim);
    font-size: 11px;
    top: 9px;
}""",
    """.disc-card ul li::before {
    content: '?';
    position: absolute;
    left: 3px;
    color: var(--text-muted);
    font-size: 11px;
    top: 9px;
}""",
)

# ── 4. DRILL-BODY BULLETS ────────────────────────────────────────────────────

css = css.replace(
    """.drill-body ul {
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
    content: '\\2022';
    position: absolute;
    left: 2px;
    color: var(--text-dim);
}""",
    """.drill-body ul {
    list-style: disc;
    padding-left: 18px;
    margin: 8px 0;
}

.drill-body ul li {
    padding: 5px 0;
    line-height: 1.65;
}

.drill-body li:last-child {
    border-bottom: none;
}""",
)

# ── 5. KEY-PTS ARROWS — bump to gold (was gold-dim, nearly invisible) ─────────

css = css.replace(
    """.key-pts li::before {
    content: '\\2192';
    position: absolute;
    left: 0;
    color: var(--gold-dim);
}""",
    """.key-pts li::before {
    content: '\\2192';
    position: absolute;
    left: 0;
    color: var(--gold);
}""",
)

# ── SANITY CHECKS ────────────────────────────────────────────────────────────

checks = {
    "System font in body": "-apple-system" in css and "Baskerville" not in css,
    "No slide-body ::before bullets": ".slide-body>ul>li::before" not in css,
    "slide-body disc": "list-style: disc" in css,
    "drill-body disc": ".drill-body ul {\n    list-style: disc" in css,
    "disc-card ? visible": "color: var(--text-muted);\n    font-size: 11px;\n    top: 9px;"
    in css,
    "key-pts gold arrow": "color: var(--gold);\n}" in css,
    "No invisible text-dim bullets": css.count("content: '•'") == 0,
}

print(f"Original: {original_len} chars → New: {len(css)} chars")
for name, result in checks.items():
    print(f"  {'PASS' if result else 'FAIL'}  {name}")

with open(CSS_PATH, "w", encoding="utf-8") as f:
    f.write(css)

print(f"\nDone. Written to {CSS_PATH}")
