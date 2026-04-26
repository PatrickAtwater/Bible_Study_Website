#!/usr/bin/env python3
"""
fix_html.py
All changes to index.html in a single pass:
  Phase 2 — Remove timestamps (nav spans, section-time divs)
  Phase 3 — Section titles, supp labels, em-dash pass, language register
  Phase 4 — Content corrections (audit) + additions
"""

HTML_PATH = "/Users/patrickatwater/Documents/Revelation Review/index.html"

with open(HTML_PATH, "r", encoding="utf-8") as f:
    html = f.read()

original_len = len(html)

# ── PHASE 2: REMOVE TIMESTAMPS ────────────────────────────────────────────────

# Nav sidebar: remove <span class="tc">...</span> from each link
timestamps = [
    (' <span class="tc">0:08</span>', ""),
    (' <span class="tc">0:13</span>', ""),
    (' <span class="tc">0:20</span>', ""),
    (' <span class="tc">0:35</span>', ""),
    (' <span class="tc">0:47</span>', ""),
    (' <span class="tc">0:57</span>', ""),
]
for old, new in timestamps:
    html = html.replace(old, new)

# Section headers: remove entire section-time div lines
section_times = [
    '\n    <div class="section-time">0:08 &ndash; 0:13</div>',
    '\n    <div class="section-time">0:13 &ndash; 0:20</div>',
    '\n    <div class="section-time">0:20 &ndash; 0:35</div>',
    '\n    <div class="section-time">0:35 &ndash; 0:47</div>',
    '\n    <div class="section-time">0:47 &ndash; 0:57</div>',
    '\n    <div class="section-time">0:57 &ndash; 1:00</div>',
]
for t in section_times:
    html = html.replace(t, "")

# ── PHASE 3A: SECTION TITLES — &mdash; → colon ───────────────────────────────

section_title_fixes = [
    ("&sect;1 &mdash; Setting the Scene", "&sect;1: Setting the Scene"),
    (
        "&sect;2 &mdash; The OT Background: Zechariah",
        "&sect;2: The OT Background: Zechariah",
    ),
    (
        "&sect;3 &mdash; Seals 1&ndash;4: The Four Horsemen",
        "&sect;3: Seals 1&ndash;4: The Four Horsemen",
    ),
    (
        "&sect;4 &mdash; The Fifth Seal: Souls Under the Altar",
        "&sect;4: The Fifth Seal: Souls Under the Altar",
    ),
    (
        "&sect;5 &mdash; The Sixth Seal: Cosmic Upheaval",
        "&sect;5: The Sixth Seal: Cosmic Upheaval",
    ),
    # Discussion card headers (h4)
    ("&sect;2 &mdash; Zechariah / Christology", "&sect;2: Zechariah / Christology"),
    ("&sect;3 &mdash; Seals 1&ndash;4", "&sect;3: Seals 1&ndash;4"),
    ("&sect;4 &mdash; Fifth Seal", "&sect;4: Fifth Seal"),
    ("&sect;5 &mdash; Sixth Seal", "&sect;5: Sixth Seal"),
]
for old, new in section_title_fixes:
    html = html.replace(old, new)

# ── PHASE 3B: SUPPLEMENT B LABELS — &mdash; → period ─────────────────────────

supp_label_fixes = [
    (
        "<strong>Ch 1 &mdash; High Christology:</strong>",
        "<strong>Ch 1. High Christology:</strong>",
    ),
    (
        "<strong>Chs 2&ndash;3 &mdash; The Conquering Ones:</strong>",
        "<strong>Chs 2&ndash;3. The Conquering Ones:</strong>",
    ),
    (
        "<strong>Ch 4 &mdash; The Throne Room:</strong>",
        "<strong>Ch 4. The Throne Room:</strong>",
    ),
    (
        "<strong>Ch 5 &mdash; Investiture of the Lamb:</strong>",
        "<strong>Ch 5. Investiture of the Lamb:</strong>",
    ),
]
for old, new in supp_label_fixes:
    html = html.replace(old, new)

# ── PHASE 3C: SUPPLEMENT NOTES ───────────────────────────────────────────────

html = html.replace(
    "Reference only &mdash; mention briefly at the start.",
    "Reference only. Mention briefly at the start.",
)
html = html.replace(
    "These themes are load-bearing for Ch 6 &mdash; key concept per chapter.",
    "These themes are load-bearing for Ch 6. Key concept per chapter.",
)

# ── PHASE 3D: SUPPLEMENT B CONTENT — em-dashes ───────────────────────────────

html = html.replace(
    "He holds the keys of Death and Hades (Rev 1:18) &mdash; those keys get used in Ch 6.",
    "He holds the keys of Death and Hades (Rev 1:18); those keys get used in Ch 6.",
)
html = html.replace(
    "doesn&rsquo;t require physical survival &mdash; it means faithful endurance.",
    "doesn&rsquo;t require physical survival; it means faithful endurance.",
)
html = html.replace(
    "Covenant lawsuit genre &mdash; Chs 1&ndash;3 as indictment",
    "Covenant lawsuit genre: Chs 1&ndash;3 as indictment",
)
html = html.replace(
    "Not enthronement but investiture &mdash; formal authorization to execute God&rsquo;s plan (Aune).",
    "Not enthronement but investiture: formal authorization to execute God&rsquo;s plan (Aune).",
)

# ── PHASE 3E: §1 SETTING THE SCENE ───────────────────────────────────────────

html = html.replace(
    "The Lamb &mdash; uniquely worthy by virtue of his death, resurrection, and investiture &mdash; begins opening the scroll. "
    "These events don&rsquo;t happen <em>in spite of</em> Christ; they happen <em>through</em> him. "
    "Every seal is a Christological act.",
    "The Lamb, uniquely worthy by virtue of his death, resurrection, and investiture, begins opening the scroll. "
    "These events do not happen <em>in spite of</em> Christ; they happen <em>through</em> him. "
    "Beale: &ldquo;Christ rules over such an apparently chaotic world and suffering does not occur indiscriminately or by chance.&rdquo;",
)
html = html.replace(
    "Chapter 6 is the first public exercise of that authority &mdash; the keys are in use.",
    "Chapter 6 is the first public exercise of that authority; the keys are now in use.",
)

# ── PHASE 3F: §2 ZECHARIAH ───────────────────────────────────────────────────

html = html.replace(
    "The progression is intentional &mdash; covert horse patrols (God knows) to overt chariot patrols (God acts). "
    "In Revelation, the role of the Angel of the Lord who commands the emissaries is occupied entirely by the Lamb. "
    "This is a Christological claim embedded in the imagery itself.",
    "The progression is intentional: covert horse patrols in Zechariah 1 (God knows) give way to overt chariot "
    "patrols in Zechariah 6 (God acts). In Revelation, the Lamb takes over the role the Angel of the Lord plays "
    "in Zechariah. John is making a Christological claim with the structure of the imagery itself.",
)
html = html.replace(
    "<strong>Zech 1 (Vision 1) &mdash; Omniscience:</strong>",
    "<strong>Zech 1, Vision 1. Omniscience:</strong>",
)
html = html.replace(
    "<strong>Zech 6 (Vision 8) &mdash; Omnipotence:</strong> Overt chariot patrols sent from between bronze mountains &mdash; sovereign military action.",
    "<strong>Zech 6, Vision 8. Omnipotence:</strong> Overt chariot patrols sent from between bronze mountains. Sovereign military action.",
)
html = html.replace(
    "Both visions stress &ldquo;all the earth&rdquo; &mdash; God&rsquo;s dominion is never limited to Israel alone. Four riders = universal mission.",
    "Both visions stress &ldquo;all the earth&rdquo; repeatedly. God&rsquo;s dominion is never limited to Israel alone; four riders = universal mission.",
)
html = html.replace(
    "the Slain Lamb <em>is</em> the destroyer &mdash; unleashing judgment on the enemies of God",
    "the Slain Lamb <em>is</em> the destroyer, unleashing judgment on the enemies of God",
)
# Zechariah drill-down table headers
html = html.replace(
    "<th>Vision 1 &mdash; Zech 1</th><th>Vision 8 &mdash; Zech 6</th>",
    "<th>Vision 1 (Zech 1)</th><th>Vision 8 (Zech 6)</th>",
)
# Angel of the Lord paragraph in drill-down
html = html.replace(
    "In both visions the Angel of the Lord serves as intermediary &mdash; commanding the horse/chariot emissaries",
    "In both visions the Angel of the Lord serves as intermediary, commanding the horse/chariot emissaries",
)

# ── PHASE 3G: §3 FOUR HORSEMEN ───────────────────────────────────────────────

html = html.replace(
    "John is not inventing new imagery &mdash; he is escalating an established OT tradition.",
    "John is not inventing; he is escalating an established OT tradition.",
)
html = html.replace(
    "Fourfold judgment on Israel&rsquo;s idolatry &mdash; no one exempt. God withholds total destruction so enemies don&rsquo;t misread Israel&rsquo;s discipline as their own victory.",
    "Fourfold judgment on Israel&rsquo;s idolatry. No one is exempt. God withholds total destruction so that enemies do not misread Israel&rsquo;s discipline as their own victory.",
)
# Seal table header
html = html.replace("The Four Seals &mdash; At a Glance", "The Four Seals: At a Glance")
# 1st seal: bow explanation
html = html.replace(
    "Most likely human wars of conquest &mdash; the bow = Parthian mounted archers, Rome&rsquo;s greatest external threat.",
    "Most likely human wars of conquest (three possible identities, per the study). The bow = Parthian mounted archers, Rome&rsquo;s greatest external threat.",
)
# 2nd seal: great sword OT passages
html = html.replace(
    '"great sword&rdquo; appears in only three OT passages (Isa 27; Jer 25; Ezek 21) &mdash; all judgment contexts.',
    '"great sword&rdquo; appears in only three OT passages (Isa 27; Jer 25; Ezek 21), all judgment contexts.',
)
# 3rd seal: unidentified voice — source says "assumed" not "always"
html = html.replace(
    "The unidentified voice in Revelation is always God. OT precedent: Ezek 4:16.",
    "Both author and first-century readers would have assumed it was God speaking. OT precedent: Ezek 4:16.",
)
# §3 synthesis — "Who is targeted?" bullet
html = html.replace(
    "<li><strong>Who is targeted?</strong> Both groups &mdash; dual purpose.",
    "<li><strong>Who is targeted?</strong> Both groups, dual purpose.",
)
# §3 synthesis — "When?" bullet
html = html.replace(
    "<li><strong>When?</strong> Already &mdash; since the Ch 5 investiture. These events &ldquo;are not reserved exclusively for a period of severe trial immediately preceding Christ&rsquo;s final coming.&rdquo;</li>",
    "<li><strong>When?</strong> Already operative since the Ch 5 investiture. These events &ldquo;are not reserved exclusively for a period of severe trial immediately preceding Christ&rsquo;s final coming&rdquo; (Beale).</li>",
)
# §3 synthesis — "Christ's role" bullet
html = html.replace(
    "Suffering here is not indiscriminate or accidental &mdash; it is authorized, purposed, and Christologically bounded.",
    "Suffering here is not indiscriminate or accidental. It is authorized, purposed, and Christologically bounded.",
)

# ── PHASE 3H: §4 FIFTH SEAL ───────────────────────────────────────────────────

# Synth-card: rewrite the placeholder sentence with genuine synthesis
html = html.replace(
    '<p class="synth-text">The fifth seal shifts from cosmic action to a heavenly scene: martyred believers crying for justice beneath the altar. Six exegetical questions drove the study. Here is where it landed on each one.</p>',
    '<p class="synth-text">The fifth seal is the theological hinge of the chapter. The martyred faithful cry &ldquo;How long?&rdquo; to a God who has already vindicated them (white robes, given now) but has not yet avenged them (the number is not complete). Their imprecatory prayer appeals to God&rsquo;s own character, &ldquo;holy and true,&rdquo; calling him to act consistently with his promises and his justice. The answer is not a refusal but a calling: a predetermined number of those who will share their fate must first be complete. Six exegetical questions shaped how the study read this scene.</p>',
)
# Altar QA — Ark association em-dash
html = html.replace(
    "the Ark of the Covenant &mdash; placing the souls at the center of divine presence and protection.",
    "the Ark of the Covenant, placing the souls at the center of divine presence and protection.",
)
# Who are the souls — root fallacy em-dash
html = html.replace(
    "&mu;&alpha;&rho;&tau;&upsilon;&rho;&#943;&alpha; means testimony &mdash; etymology doesn&rsquo;t determine meaning.",
    "&mu;&alpha;&rho;&tau;&upsilon;&rho;&#943;&alpha; means testimony; etymology does not determine meaning.",
)
# White robes — em-dash
html = html.replace(
    "<strong>Heavenly rulership &mdash; not merely cleansing.</strong>",
    "<strong>Heavenly rulership, not merely cleansing.</strong>",
)
# Drill-down: 4 Ezra paragraph — rephrase and fix archangel name + full quote
html = html.replace(
    "<p><strong>4 Ezra 4:33&ndash;43 parallel:</strong> The same structure appears in a Jewish apocalyptic text contemporary with Revelation &mdash; righteous dead asking &ldquo;how long?&rdquo;, an archangel answering &ldquo;when the number is complete.&rdquo; Key difference: Revelation places the Slain Lamb at the center; 4 Ezra is distinctly Jewish in framing.</p>",
    "<p><strong>4 Ezra 4:33&ndash;43 parallel:</strong> The same structure appears in a Jewish apocalyptic text contemporary with Revelation: righteous dead asking &ldquo;how long?&rdquo;, the archangel Jeremiel answering &ldquo;when the number is complete.&rdquo; Key difference: Revelation places the Slain Lamb at the center; 4 Ezra is distinctly Jewish in framing.</p>",
)
# 4 Ezra quote: restore full text (add "and measured the times by measure,")
html = html.replace(
    "&lsquo;When the number of those like yourselves is completed; for he has weighed the age in the balance, and numbered the times by number.&rsquo;",
    "&lsquo;When the number of those like yourselves is completed; for he has weighed the age in the balance, and measured the times by measure, and numbered the times by number.&rsquo;",
)
# Intermediate state: em-dash
html = html.replace(
    "The white robe does not imply a resurrection body yet &mdash; that comes at Rev 20:4.",
    "The white robe does not imply a resurrection body yet; that comes at Rev 20:4.",
)

# ── PHASE 3I: §5 SIXTH SEAL ──────────────────────────────────────────────────

# Synth-text: recapitulation em-dash → colon
html = html.replace(
    "John&rsquo;s method is <strong>prophetic recapitulation</strong> &mdash; he assembles and escalates from centuries of &ldquo;Day of the LORD&rdquo; language.",
    "John&rsquo;s method is <strong>prophetic recapitulation</strong>: he assembles and escalates from centuries of &ldquo;Day of the LORD&rdquo; language.",
)
# OT sources: correct Isa 24 reference
html = html.replace("Isa 24:1&ndash;23", "Isa 24:1&ndash;6, 19&ndash;23")
# Three themes: no one exempt em-dash
html = html.replace(
    "<em>Universal accountability</em> (all six social classes hide &mdash; no one exempt)",
    "<em>Universal accountability</em> (all six social classes hide; no one exempt)",
)
# Three themes: rhetorical em-dash
html = html.replace(
    "<em>Unanswerable wrath</em> (&ldquo;Who can stand?&rdquo; is rhetorical &mdash; Joel 2:11)",
    "<em>Unanswerable wrath</em> (&ldquo;Who can stand?&rdquo; is rhetorical; Joel 2:11)",
)
# Supernatural scope: dynamis em-dash
html = html.replace(
    "is rendered in the LXX as <em>dynamis</em> &mdash; Paul&rsquo;s word for supernatural powers.",
    "is rendered in the LXX as <em>dynamis</em>, Paul&rsquo;s word for supernatural powers.",
)
# Interpretive debate: final judgment em-dash
html = html.replace(
    "Beale argues this is the final judgment &mdash; the sixth seal answers the fifth seal&rsquo;s &ldquo;how long?&rdquo;;",
    "Beale argues this is the final judgment: the sixth seal answers the fifth seal&rsquo;s &ldquo;how long?&rdquo;;",
)
# Closing sentence of synth-text: AI-ism → source language
html = html.replace(
    "And the Lamb shares the divine throne of judgment.",
    "The OT &ldquo;wrath of YHWH&rdquo; is now explicitly &ldquo;the wrath of the Lamb&rdquo; (Rev 6:16&ndash;17).",
)
# Drill-down table: "Who can stand?" cell
html = html.replace(
    "<td>&ldquo;Who can stand?&rdquo; &mdash; great day of wrath</td>",
    "<td>&ldquo;Who can stand?&rdquo; Great day of wrath</td>",
)
# Drill-down table: Gen 3:9 cell
html = html.replace(
    "Gen 3:9 (Adam hides &mdash; typological)", "Gen 3:9 (Adam hides; typological)"
)
# Sixfold social sweep paragraph
html = html.replace(
    "Kings / great ones / generals / rich / powerful / slave &amp; free &mdash; Aune: &ldquo;a complex way of saying: no one is exempt.&rdquo;",
    "Kings / great ones / generals / rich / powerful / slave &amp; free. Aune: &ldquo;a complex way of saying: no one is exempt.&rdquo;",
)
html = html.replace(
    "Their flight is not merely fear of disaster &mdash; it is flight from divine presence.",
    "Their flight is not merely fear of disaster; it is flight from divine presence.",
)
# Gen 3:9 paragraph
html = html.replace(
    "Beale: John understands Genesis as typological prophecy &mdash; sinful history must end the same way it began.",
    "Beale: John understands Genesis as typological prophecy: sinful history must end the same way it began.",
)

# ── PHASE 3J: SYNTHESIS SECTION ──────────────────────────────────────────────

html = html.replace(
    "Not random chaos &mdash; ongoing, overlapping, divinely-authorized judgments drawn from OT template.",
    "Not random chaos but ongoing, overlapping, divinely-authorized judgments drawn from OT template.",
)

# ── PHASE 4A: SCRIPTURE BLOCK — add structural dividers ──────────────────────

# Add group label before verse 1 (inside scripture-block, before first <p class="sv">)
html = html.replace(
    '    <div class="scripture-block">\n      <p class="sv"><sup class="vn">1</sup>',
    '    <div class="scripture-block">\n'
    '      <span class="seal-group-label">Seals 1&ndash;4 &middot; The Four Horsemen (vv. 1&ndash;8)</span>\n'
    '      <p class="sv"><sup class="vn">1</sup>',
)
# Add group label before verse 9 (after verse 8 paragraph)
html = html.replace(
    '      <p class="sv"><sup class="vn">9</sup>When he opened the fifth seal',
    '      <span class="seal-group-label">Seal 5 &middot; Souls Under the Altar (vv. 9&ndash;11)</span>\n'
    '      <p class="sv"><sup class="vn">9</sup>When he opened the fifth seal',
)
# Add group label before verse 12 (after verse 11 paragraph)
html = html.replace(
    '      <p class="sv"><sup class="vn">12</sup>When he opened the sixth seal',
    '      <span class="seal-group-label">Seal 6 &middot; Cosmic Upheaval (vv. 12&ndash;17)</span>\n'
    '      <p class="sv"><sup class="vn">12</sup>When he opened the sixth seal',
)

# ── PHASE 4B: §3 OIL AND WINE — add to 3rd seal Key Detail ──────────────────

# The 3rd seal row Key Detail currently ends with "OT precedent: Ezek 4:16."
# Add the oil and wine boundary note
html = html.replace(
    "Both author and first-century readers would have assumed it was God speaking. OT precedent: Ezek 4:16.",
    "Both author and first-century readers would have assumed it was God speaking. "
    "The boundary &ldquo;do not harm the oil and wine&rdquo; limits the scope of the famine: "
    "luxury goods remain, which signals this is not total annihilation but measured judgment. OT precedent: Ezek 4:16.",
)

# ── PHASE 4C: SYNTHESIS — add overarching Christological synthesis card ───────

# Insert before the <div class="arc-grid">
html = html.replace(
    '    <div class="arc-grid">',
    '    <div class="synth-card">\n'
    '      <p class="synth-text">The chapter&rsquo;s unifying thread is Christological. The one who opens the seals, commands the horsemen, holds the keys of Death and Hades, and sits at the center of the divine throne of judgment is the Slain Lamb. Every judgment in Ch 6 flows from Ch 5&rsquo;s investiture. Christ is not a bystander to history&rsquo;s suffering; he initiates it, governs it, and will bring it to its conclusion. The destroying judge and the gentle savior are the same person &mdash; and that is the point.</p>\n'
    "    </div>\n"
    '    <div class="arc-grid">',
)

# ── SANITY CHECKS ─────────────────────────────────────────────────────────────

remaining_mdash = html.count("&mdash;")
# Allowed &mdash; instances are only in <cite> tags and verbatim quotations
# Print them so we can verify
import re

mdash_contexts = re.findall(r".{0,60}&mdash;.{0,60}", html)

print(f"Original length: {original_len}")
print(f"New length:      {len(html)}")
print(f"Remaining &mdash; instances: {remaining_mdash}")
print("\nRemaining &mdash; contexts (should all be <cite> or verbatim quotes):")
for ctx in mdash_contexts:
    print(f"  {ctx.strip()}")

# Write result
with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(html)

print(f"\nDone. Written to {HTML_PATH}")
