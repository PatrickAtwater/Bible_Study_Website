html = open("index.html").read()
css = open("style.css").read()

checks = [
    ("No timestamps", "section-time" not in html and 'class="tc"' not in html),
    ("Scripture dividers 3x", html.count("seal-group-label") == 3),
    ("Oil and wine fix", "limits the scope of the famine" in html),
    ("Archangel Jeremiel", "archangel Jeremiel" in html),
    ("Full 4 Ezra quote", "measured the times by measure" in html),
    ("Isa 24 corrected", "24:1&ndash;6, 19&ndash;23" in html),
    ("Baskerville in CSS", "Baskerville" in css),
    ("No corrupted CSS", ".pull-q.pull-q" not in css),
    ("Sect 1 colon title", "&sect;1: Setting the Scene" in html),
    ("Sect 4 colon title", "&sect;4: The Fifth Seal" in html),
    ("Fifth seal hinge synth", "theological hinge of the chapter" in html),
    ("Christology synth card", "unifying thread is Christological" in html),
    ("Ch 1 period label", "Ch 1. High Christology" in html),
    ("Beale attribution", "(Beale)." in html),
    ("Disc card sect2 colon", "sect;2: Zechariah / Christology" in html),
    ("Arc card seal6 colon", "LORD arrives: cosmic upheaval" in html),
    ("No dash in synth card", "the same person, and that is exactly the point" in html),
]

for name, result in checks:
    print(("  PASS  " if result else "  FAIL  ") + name)
