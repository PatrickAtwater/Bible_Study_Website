#!/usr/bin/env python3
"""
fix_content.py — comprehensive content + structure pass
  1. CSS: fix dim text colors
  2. §1: add initial read-through observations (slide 77); remove Beale quote from opening synth
  3. §2 Zechariah: trim to essentials; broaden OT background framing
  4. §3: remove C.S. Lewis pull-quote
  5. "John's" language → "in Revelation / the text / the imagery"
  6. Move discussion questions: each seal's questions follow that seal's section
  7. Strip the now-empty discussion subsection at the bottom (leave Synthesis arc-cards + christo card)
"""

BASE = "/Users/patrickatwater/Documents/Revelation Review"
HTML_PATH = f"{BASE}/index.html"
CSS_PATH = f"{BASE}/style.css"

# ─────────────────────────────────────────────────────────────────────────────
# 1. CSS — fix dim text colors
# ─────────────────────────────────────────────────────────────────────────────
with open(CSS_PATH, "r", encoding="utf-8") as f:
    css = f.read()

# --text-dim was #3e3830 — nearly invisible on dark bg. Lighten to #6a6258
css = css.replace("--text-dim: #3e3830;", "--text-dim: #6a6258;")
# --text-muted was #7a7060 — passable but push it slightly lighter for readability
css = css.replace("--text-muted: #7a7060;", "--text-muted: #9a907e;")
# --border-dim was #1e1c18 — used for table lines, push a touch lighter
css = css.replace("--border-dim: #1e1c18;", "--border-dim: #2e2c28;")

with open(CSS_PATH, "w", encoding="utf-8") as f:
    f.write(css)
print("CSS colors updated.")

# ─────────────────────────────────────────────────────────────────────────────
# 2. HTML rewrites
# ─────────────────────────────────────────────────────────────────────────────
with open(HTML_PATH, "r", encoding="utf-8") as f:
    html = f.read()


# ── 2a. §1: Replace opening synth-card (remove Beale quote, add initial read-through) ──

OLD_S1_SYNTH = """      <div class="synth-card gold">
        <p class="synth-text">Chapter 6 opens in the same heavenly throne room established in Chs 4&ndash;5. The Lamb,
          uniquely worthy by virtue of his death, resurrection, and investiture, begins opening the scroll. These events
          do not happen <em>in spite of</em> Christ; they happen <em>through</em> him. Beale: &ldquo;Christ rules over
          such an apparently chaotic world and suffering does not occur indiscriminately or by chance.&rdquo;</p>
        <ul class="key-pts">
          <li><strong>Ch 6 structure:</strong> Seals 1&ndash;4 (the four horsemen: conquest, war, famine, death)
            &middot; Seal 5 (souls under the altar) &middot; Seal 6 (cosmic upheaval). The chapter moves from historical
            process to eschatological horizon.</li>
          <li><strong>First-century anchor:</strong> &ldquo;Whatever we say is going on in the text, the people of the
            first century need to be able to parse this.&rdquo; That constraint governs every interpretive decision we
            make.</li>
          <li><strong>The Anthropomorphic Lamb:</strong> Is John seeing a literal lamb, or using lamb-language for
            Jesus? Most likely the latter (cf. John 1:29&ndash;34). Either way: Jesus alone has the authority to
            initiate what follows.</li>
          <li><strong>Christological thread:</strong> The Lamb holds the keys of Death and Hades (Rev 1:18). Chapter 6
            is the first public exercise of that authority; the keys are now in use.</li>
        </ul>
      </div>"""

NEW_S1_SYNTH = """      <div class="synth-card gold">
        <p class="synth-text">Chapter 6 opens in the same heavenly throne room established in Chs 4&ndash;5. The Lamb,
          uniquely worthy by virtue of his death, resurrection, and investiture, begins opening the scroll. These events
          do not happen <em>in spite of</em> Christ; they happen <em>through</em> him. Every seal is a Christological act.</p>
        <ul class="key-pts">
          <li><strong>Ch 6 structure:</strong> Seals 1&ndash;4 (the four horsemen: conquest, war, famine, death)
            &middot; Seal 5 (souls under the altar) &middot; Seal 6 (cosmic upheaval). The chapter moves from historical
            process to eschatological horizon.</li>
          <li><strong>First-century anchor:</strong> &ldquo;Whatever we say is going on in the text, the people of the
            first century need to be able to parse this.&rdquo; That constraint governs every interpretive decision we
            make.</li>
          <li><strong>The Lamb:</strong> The imagery presents a twofold figure: a mighty ruler and a sacrificial lamb.
            Is the Lamb a literal animal, or lamb-language for Jesus? Most likely the latter (cf. John 1:29&ndash;34).
            Either way: the Lamb alone has the authority to initiate what follows.</li>
          <li><strong>Christological thread:</strong> The Lamb holds the keys of Death and Hades (Rev 1:18). Chapter 6
            is the first public exercise of that authority; the keys are now in use.</li>
        </ul>
      </div>

      <div class="slide-card gold">
        <h4>Initial Read-Through: What the Group Noticed</h4>
        <div class="slide-body">
          <p>Before diving into the background, the group read Chapter 6 and recorded first responses. These questions
            drove the study agenda:</p>
          <ul>
            <li><strong>Nothing overtly visible on earth at the time</strong> &mdash; there is a covert component to all
              of this. We do not see the horses. How does that impact your inner narrative about the world?</li>
            <li><strong>Run around with intensity</strong> &mdash; if this is the ongoing reality, what does that demand
              of us? The &ldquo;frog in boiling water&rdquo; problem: do we feel the weight of what the text is
              describing?</li>
            <li><strong>Removal of the governor / restrainer?</strong> What is being removed or released, and by
              whom?</li>
            <li><strong>What is the meaning of the colors</strong> of the horses?</li>
            <li><strong>What is the significance of the denarius language</strong> in the third seal?</li>
          </ul>
        </div>
      </div>"""

html = html.replace(OLD_S1_SYNTH, NEW_S1_SYNTH)


# ── 2b. §2 Zechariah: trim synth-card and expand OT framing ──────────────────

OLD_S2_SYNTH = """      <div class="synth-card teal">
        <p class="synth-text">John&rsquo;s horses have a direct OT template: Zechariah&rsquo;s bookend visions (Zech 1
          &amp; 6). The progression is intentional: covert horse patrols in Zechariah 1 (God knows) give way to overt
          chariot patrols in Zechariah 6 (God acts). In Revelation, the Lamb takes over the role the Angel of the Lord
          plays in Zechariah. John is making a Christological claim with the structure of the imagery itself.</p>
        <ul class="key-pts">
          <li><strong>Zech 1, Vision 1. Omniscience:</strong> Covert horse patrols, &ldquo;in the night, among the
            myrtles.&rdquo; God knows what&rsquo;s happening in every nation. Message to post-exilic Israel: keep
            rebuilding.</li>
          <li><strong>Zech 1, Vision 1. Omniscience:</strong> Covert horse patrols, &ldquo;in the night, among the
            myrtles.&rdquo; God knows what&rsquo;s happening in every nation. Message to post-exilic Israel: keep
            rebuilding.</li>
          <li><strong>Zech 6, Vision 8. Omnipotence:</strong> Overt chariot patrols sent from between bronze mountains.
            Sovereign military action. The shift from horses to chariots signals a move from intelligence to power.</li>
          <li><strong>Universal scope:</strong> Both visions stress &ldquo;all the earth&rdquo; repeatedly. God&rsquo;s
            dominion is never limited to Israel alone; four riders = universal mission.</li>
          <li><strong>The Passover Reversal:</strong> In Passover, a lamb is slain to protect from the destroyer. In
            Revelation, the Slain Lamb <em>is</em> the destroyer, unleashing judgment on the enemies of God (Matt
            10:34). Heiser: &ldquo;Part of Christology is Jesus is not just the gentle savior. He is the destroying
            judge.&rdquo;</li>
        </ul>
      </div>"""

NEW_S2_SYNTH = """      <div class="synth-card teal">
        <p class="synth-text">The horses of Revelation 6 have a direct OT template in Zechariah&rsquo;s bookend visions
          (Zech 1 &amp; 6). The shift is intentional: covert horse patrols in Zechariah 1 (God knows) give way to overt
          chariot patrols in Zechariah 6 (God acts). In Revelation, the role played by the Angel of the Lord in
          Zechariah is filled by the Lamb &mdash; a Christological claim embedded in the structure of the imagery.</p>
        <ul class="key-pts">
          <li><strong>Zech 1, Vision 1. Omniscience:</strong> Covert horse patrols, &ldquo;in the night, among the
            myrtles.&rdquo; God knows what is happening in every nation. Message to post-exilic Israel: keep
            rebuilding.</li>
          <li><strong>Zech 6, Vision 8. Omnipotence:</strong> Overt chariot patrols from between bronze mountains.
            Sovereign military action. The shift from horses to chariots signals a move from intelligence to power.</li>
          <li><strong>Universal scope:</strong> Both visions stress &ldquo;all the earth&rdquo; repeatedly &mdash;
            God&rsquo;s dominion is never limited to Israel alone.</li>
          <li><strong>The Passover Reversal:</strong> In Passover, a lamb is slain to protect from the destroyer. In
            Revelation, the Slain Lamb <em>is</em> the destroyer, unleashing judgment on the enemies of God (Matt
            10:34). Heiser: &ldquo;Part of Christology is Jesus is not just the gentle savior. He is the destroying
            judge.&rdquo;</li>
        </ul>
      </div>"""

html = html.replace(OLD_S2_SYNTH, NEW_S2_SYNTH)


# ── 2c. §3: remove C.S. Lewis pull-quote ─────────────────────────────────────

OLD_LEWIS = """
      <blockquote class="pull-quote">
        &ldquo;It is natural for us to wish that God had designed for us a less glorious and less arduous destiny; but
        then we are wishing not for more love but for less.&rdquo;
        <cite>&mdash; C.S. Lewis, <em>The Problem of Pain</em></cite>
      </blockquote>
    </section>

    <!-- ═══════════════════════════════════════════
       SECTION 4: FIFTH SEAL"""

NEW_LEWIS = """
    </section>

    <!-- ═══════════════════════════════════════════
       SECTION 4: FIFTH SEAL"""

html = html.replace(OLD_LEWIS, NEW_LEWIS)


# ── 2d. "John's" language pass ───────────────────────────────────────────────

replacements_lang = [
    ("John&rsquo;s horses have", "The horses of Revelation 6 have"),
    ("John&rsquo;s method is", "The method throughout Revelation is"),
    ("John&rsquo;s use of", "The use of"),
    ("John weaves together", "The text weaves together"),
    ("John is not inventing", "The imagery is not invented"),
    (
        "John is making a Christological claim",
        "The imagery makes a Christological claim",
    ),
    ("John understands Genesis", "The text reads Genesis"),
    ("John sends out four horsemen", "the four horsemen are sent out"),
    ("John blends stock", "the text blends stock"),
    ("John adds", "the text adds"),
]
for old, new in replacements_lang:
    html = html.replace(old, new)


# ── 2e. Discussion questions: move each seal's questions after its section ────
# Remove the old discussion subsection block (everything from <div class="subsection"> to its close)
# and insert per-seal disc-cards directly after each seal section.

OLD_DISC_SUBSECTION = """      <div class="subsection">
        <p class="subsection-title">Discussion Questions</p>

        <div class="disc-card">
          <h4>&sect;2: Zechariah / Christology</h4>
          <ul>
            <li>What does it mean that Christ now occupies the role of the Angel of the Lord, the one who commands the
              emissaries of judgment? How does that expand your Christology?</li>
            <li>The Passover reversal: the Slain Lamb as the destroyer. How does this image sit alongside &ldquo;gentle
              savior&rdquo;? Do they conflict, or complete each other?</li>
          </ul>
        </div>

        <div class="disc-card">
          <h4>&sect;3: Seals 1&ndash;4</h4>
          <ul>
            <li>If these events are already ongoing since the Ch 5 investiture, not reserved for a future tribulation,
              how does that change how you interpret current world events? Personal suffering?</li>
            <li>The dual purpose: calamities as both sanctification for the faithful and punishment for unbelievers. Do
              you experience calamity as a tool of sanctification? What would it look like if you did?</li>
          </ul>
        </div>

        <div class="disc-card">
          <h4>&sect;4: Fifth Seal</h4>
          <ul>
            <li>The souls cry &ldquo;How Long?&rdquo; and God says &ldquo;wait a little longer.&rdquo; What does it do
              to your faith to know that God&rsquo;s plan cannot be altered even by the prayers of martyrs?</li>
            <li>White robes as heavenly rulership: membership in God&rsquo;s ruling family. How does that identity
              reshape what it means to be a believer who perseveres under persecution?</li>
          </ul>
        </div>

        <div class="disc-card">
          <h4>&sect;5: Sixth Seal</h4>
          <ul>
            <li>Literal dissolution or OT-style metaphor for holy-war judgment? Does the interpretive question change
              the practical weight of the passage for you?</li>
            <li>&ldquo;The great day of their wrath has come, and who can stand?&rdquo; Who can? What is the answer the
              book implies, and how does it land for you personally?</li>
          </ul>
        </div>
      </div>
    </section>"""

NEW_DISC_SUBSECTION = """    </section>"""

html = html.replace(OLD_DISC_SUBSECTION, NEW_DISC_SUBSECTION)


# ── Insert §2 discussion questions after §2 section (before §3 comment) ──────

S2_DISC = """
      <div class="disc-card">
        <h4>Reflection: Zechariah &amp; Christology</h4>
        <ul>
          <li>What does it mean that Christ now occupies the role of the Angel of the Lord &mdash; the one who commands
            the emissaries of judgment? How does that expand your Christology?</li>
          <li>The Passover reversal: the Slain Lamb as the destroyer. How does that image sit alongside
            &ldquo;gentle savior&rdquo;? Do they conflict, or complete each other?</li>
        </ul>
      </div>
    </section>

    <!-- ═══════════════════════════════════════════
       SECTION 3: FOUR HORSEMEN"""

html = html.replace(
    """    </section>

    <!-- ═══════════════════════════════════════════
       SECTION 3: FOUR HORSEMEN""",
    S2_DISC,
)


# ── Insert §3 discussion questions after §3 section (before §4 comment) ──────

S3_DISC = """
      <div class="disc-card">
        <h4>Reflection: The Four Horsemen</h4>
        <ul>
          <li>If these events are already ongoing since the Ch 5 investiture &mdash; not reserved for a future
            tribulation &mdash; how does that change how you interpret current world events? Personal suffering?</li>
          <li>The dual purpose: calamities as both sanctification for the faithful and punishment for unbelievers.
            Do you experience calamity as a tool of sanctification? What would that look like?</li>
          <li>How would a first-century reader have understood these images? How does that reading challenge or
            confirm your assumptions?</li>
        </ul>
      </div>
    </section>

    <!-- ═══════════════════════════════════════════
       SECTION 4: FIFTH SEAL"""

html = html.replace(
    """    </section>

    <!-- ═══════════════════════════════════════════
       SECTION 4: FIFTH SEAL""",
    S3_DISC,
)


# ── Insert §4 discussion questions after §4 section (before §5 comment) ──────

S4_DISC = """
      <div class="disc-card">
        <h4>Reflection: The Fifth Seal</h4>
        <ul>
          <li>The souls cry &ldquo;How long?&rdquo; and God says &ldquo;wait a little longer.&rdquo; What does it
            do to your faith to know that God&rsquo;s plan cannot be altered even by the prayers of martyrs?</li>
          <li>White robes as heavenly rulership: membership in God&rsquo;s ruling family. How does that reshape
            what it means to persevere under persecution?</li>
          <li>Given the picture of the souls under the altar, what are some ways this impacts your daily walk?</li>
        </ul>
      </div>
    </section>

    <!-- ═══════════════════════════════════════════
       SECTION 5: SIXTH SEAL"""

html = html.replace(
    """    </section>

    <!-- ═══════════════════════════════════════════
       SECTION 5: SIXTH SEAL""",
    S4_DISC,
)


# ── Insert §5 discussion questions after §5 section (before Synthesis comment) ─

S5_DISC = """
      <div class="disc-card">
        <h4>Reflection: The Sixth Seal</h4>
        <ul>
          <li>Literal dissolution of the cosmos, or OT-style metaphor for holy-war judgment? Does the
            interpretive question change the practical weight of the passage?</li>
          <li>How do the OT passages (Isaiah, Joel, Ezekiel, Habakkuk) inform your reading of Rev 6:12&ndash;17?
            What is gained by tracing those sources?</li>
          <li>&ldquo;The great day of their wrath has come, and who can stand?&rdquo; What is the answer the
            book implies, and how does it land for you personally?</li>
        </ul>
      </div>
    </section>

    <!-- ═══════════════════════════════════════════
       SYNTHESIS + DISCUSSION"""

html = html.replace(
    """    </section>

    <!-- ═══════════════════════════════════════════
       SYNTHESIS + DISCUSSION""",
    S5_DISC,
)


# ── 2f. Update nav: add sub-links for discussion and trim Zechariah sub-nav ──
# (no structural nav changes needed; disc-cards are now in-flow)


# ── 2g. Synthesis section: update heading and remove now-redundant sub-label ──
html = html.replace(
    '<h2 class="section-title">Synthesis + Discussion</h2>',
    '<h2 class="section-title">Synthesis</h2>',
)


# ─────────────────────────────────────────────────────────────────────────────
# SANITY CHECKS
# ─────────────────────────────────────────────────────────────────────────────
checks = [
    ("Beale quote removed from §1", "apparently chaotic world" not in html),
    ("Initial read-through card added", "Initial Read-Through" in html),
    ("C.S. Lewis removed", "C.S. Lewis" not in html),
    ("Old disc subsection removed", "Discussion Questions</p>" not in html),
    ("§2 disc-card in-place", "Reflection: Zechariah" in html),
    ("§3 disc-card in-place", "Reflection: The Four Horsemen" in html),
    ("§4 disc-card in-place", "Reflection: The Fifth Seal" in html),
    ("§5 disc-card in-place", "Reflection: The Sixth Seal" in html),
    ("No Johns method phrasing", "John&rsquo;s method is" not in html),
    ("No Johns horses phrasing", "John&rsquo;s horses have" not in html),
    ("Synthesis heading updated", "Synthesis + Discussion" not in html),
    ("CSS text-dim updated", "#6a6258" in css),
    ("CSS text-muted updated", "#9a907e" in css),
]

print(f"\nHTML length: {len(html)}")
for name, result in checks:
    print(f"  {'PASS' if result else 'FAIL'}  {name}")

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(html)

print(f"\nDone. Written to {HTML_PATH}")
