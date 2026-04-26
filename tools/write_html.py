#!/usr/bin/env python3
"""Write the synthesized index.html for the Revelation 6 review app."""

HTML = """\
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Revelation 6 \u2014 1-Hour Review</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>

<div id="progress-bar" role="progressbar" aria-label="Reading progress"></div>
<button id="sidebar-toggle" aria-label="Open navigation" aria-expanded="false">&#9776;</button>

<nav id="sidebar" aria-label="Session navigation">
  <div id="sidebar-inner">
    <p class="nav-title">Rev 6 &middot; 1-Hour Review</p>
    <ul class="nav-links">
      <li><a href="#scripture">The Text (ESV)</a></li>
      <li class="nav-supp"><a href="#supplement-a">&darr; Supp A: Our Approach</a></li>
      <li class="nav-supp"><a href="#supplement-b">&darr; Supp B: Chs 1&ndash;5</a></li>
      <li class="nav-sep"></li>
      <li><a href="#section-1">&sect;1 Setting the Scene <span class="tc">0:08</span></a></li>
      <li><a href="#section-2">&sect;2 Zechariah <span class="tc">0:13</span></a></li>
      <li><a href="#section-3">&sect;3 Four Horsemen <span class="tc">0:20</span></a>
        <ul class="nav-sub">
          <li><a href="#ot-grounding">OT Grounding</a></li>
          <li><a href="#seal-table">Seal by Seal</a></li>
          <li><a href="#seals-synthesis">Synthesis</a></li>
        </ul>
      </li>
      <li><a href="#section-4">&sect;4 Fifth Seal <span class="tc">0:35</span></a></li>
      <li><a href="#section-5">&sect;5 Sixth Seal <span class="tc">0:47</span></a></li>
      <li><a href="#synthesis">Synthesis + Discussion <span class="tc">0:57</span></a></li>
    </ul>
    <button id="presenter-toggle">Presenter Mode <kbd>P</kbd></button>
  </div>
</nav>

<main id="content">

  <header class="page-header">
    <h1>Revelation 6</h1>
    <p class="page-sub">1-Hour Review</p>
  </header>

  <!-- ═══════════════════════════════════════════
       THE TEXT
       ═══════════════════════════════════════════ -->
  <section id="scripture" class="section">
    <h2 class="section-title">The Text: Revelation 6 (ESV)</h2>
    <div class="scripture-block">
      <p class="sv"><sup class="vn">1</sup>Now I watched when the Lamb opened one of the seven seals, and I heard one of the four living creatures say with a voice like thunder, &ldquo;Come!&rdquo;</p>
      <p class="sv"><sup class="vn">2</sup>And I looked, and behold, a white horse! And its rider had a bow, and a crown was given to him, and he came out conquering, and to conquer.</p>
      <p class="sv"><sup class="vn">3</sup>When he opened the second seal, I heard the second living creature say, &ldquo;Come!&rdquo;</p>
      <p class="sv"><sup class="vn">4</sup>And out came another horse, bright red. Its rider was permitted to take peace from the earth, so that people should slay one another, and he was given a great sword.</p>
      <p class="sv"><sup class="vn">5</sup>When he opened the third seal, I heard the third living creature say, &ldquo;Come!&rdquo; And I looked, and behold, a black horse! And its rider had a pair of scales in his hand.</p>
      <p class="sv"><sup class="vn">6</sup>And I heard what seemed to be a voice in the midst of the four living creatures, saying, &ldquo;A quart of wheat for a denarius, and three quarts of barley for a denarius, and do not harm the oil and wine!&rdquo;</p>
      <p class="sv"><sup class="vn">7</sup>When he opened the fourth seal, I heard the voice of the fourth living creature say, &ldquo;Come!&rdquo;</p>
      <p class="sv"><sup class="vn">8</sup>And I looked, and behold, a pale horse! And its rider&rsquo;s name was Death, and Hades followed him. And they were given authority over a fourth of the earth, to kill with sword and with famine and with pestilence and by wild beasts of the earth.</p>
      <p class="sv"><sup class="vn">9</sup>When he opened the fifth seal, I saw under the altar the souls of those who had been slain for the word of God and for the witness they had borne.</p>
      <p class="sv"><sup class="vn">10</sup>They cried out with a loud voice, &ldquo;O Sovereign Lord, holy and true, how long before you will judge and avenge our blood on those who dwell on the earth?&rdquo;</p>
      <p class="sv"><sup class="vn">11</sup>Then they were each given a white robe and told to rest a little longer, until the number of their fellow servants and their brothers should be complete, who were to be killed as they themselves had been.</p>
      <p class="sv"><sup class="vn">12</sup>When he opened the sixth seal, I looked, and behold, there was a great earthquake, and the sun became black as sackcloth, the full moon became like blood,</p>
      <p class="sv"><sup class="vn">13</sup>and the stars of the sky fell to the earth as the fig tree sheds its winter fruit when shaken by a gale.</p>
      <p class="sv"><sup class="vn">14</sup>The sky vanished like a scroll that is being rolled up, and every mountain and island was removed from its place.</p>
      <p class="sv"><sup class="vn">15</sup>Then the kings of the earth and the great ones and the generals and the rich and the powerful, and everyone, slave and free, hid themselves in the caves and among the rocks of the mountains,</p>
      <p class="sv"><sup class="vn">16</sup>calling to the mountains and rocks, &ldquo;Fall on us and hide us from the face of him who is seated on the throne, and from the wrath of the Lamb,</p>
      <p class="sv"><sup class="vn">17</sup>for the great day of their wrath has come, and who can stand?&rdquo;</p>
    </div>
  </section>

  <!-- ═══════════════════════════════════════════
       SUPPLEMENT A
       ═══════════════════════════════════════════ -->
  <details class="supplement" id="supplement-a">
    <summary><span class="supp-badge">Supplement A</span><h2>How We Approach This Text</h2></summary>
    <span class="supp-note">Reference only &mdash; mention briefly at the start.</span>
    <div class="supplement-body">
      <ul class="key-pts">
        <li><strong>Goal:</strong> Understand what God has communicated to his people &mdash; as an act of worship and discipleship, not merely intellectual exercise (2 Tim 2:15; Hos 4:6)</li>
        <li><strong>Context principle:</strong> Read in historical, cultural, and literary context &mdash; the context of the biblical writers, not the Reformation, not modern evangelicalism, not the Church Fathers</li>
        <li><strong>Heiser:</strong> &ldquo;Christian history and Christian thought are not the context of the biblical writers, so they cannot be the correct context for interpreting what the writers wrote.&rdquo;</li>
      </ul>
    </div>
  </details>

  <!-- ═══════════════════════════════════════════
       SUPPLEMENT B
       ═══════════════════════════════════════════ -->
  <details class="supplement" id="supplement-b">
    <summary><span class="supp-badge">Supplement B</span><h2>What Chapters 1&ndash;5 Established</h2></summary>
    <span class="supp-note">These themes are load-bearing for Ch 6 &mdash; key concept per chapter.</span>
    <div class="supplement-body">
      <ul class="key-pts">
        <li><strong>Ch 1 &mdash; High Christology:</strong> Jesus is sovereign over history, death, and the unseen realm. He holds the keys of Death and Hades (Rev 1:18) &mdash; those keys get used in Ch 6. &ldquo;Fear not&rdquo; is grounded in who he is, not our circumstances.</li>
        <li><strong>Chs 2&ndash;3 &mdash; The Conquering Ones:</strong> Real suffering, real persecution. &ldquo;Conquering&rdquo; (&nu;&iota;&kappa;&#940;&nu;) doesn&rsquo;t require physical survival &mdash; it means faithful endurance. White robes = heavenly rulership. God is long-suffering, not eternally patient with evil.</li>
        <li><strong>Ch 4 &mdash; The Throne Room:</strong> Covenant lawsuit genre &mdash; Chs 1&ndash;3 as indictment, Ch 4 setting the scene for judgment. Timing language doesn&rsquo;t lock us into Dispensationalism.</li>
        <li><strong>Ch 5 &mdash; Investiture of the Lamb:</strong> Not enthronement but investiture &mdash; formal authorization to execute God&rsquo;s plan (Aune). Modeled on Daniel 7. The events of Ch 6 flow directly from this moment.</li>
      </ul>
    </div>
  </details>

  <!-- ═══════════════════════════════════════════
       SECTION 1: SETTING THE SCENE
       ═══════════════════════════════════════════ -->
  <section id="section-1" class="section">
    <h2 class="section-title">&sect;1 &mdash; Setting the Scene</h2>
    <div class="section-time">0:08 &ndash; 0:13</div>
    <div class="section-divider"></div>

    <div class="synth-card gold">
      <p class="synth-text">Chapter 6 opens in the same heavenly throne room established in Chs 4&ndash;5. The Lamb &mdash; uniquely worthy by virtue of his death, resurrection, and investiture &mdash; begins opening the scroll. These events don&rsquo;t happen <em>in spite of</em> Christ; they happen <em>through</em> him. Every seal is a Christological act.</p>
      <ul class="key-pts">
        <li><strong>Ch 6 structure:</strong> Seals 1&ndash;4 (the four horsemen: conquest, war, famine, death) &middot; Seal 5 (souls under the altar) &middot; Seal 6 (cosmic upheaval). The chapter moves from historical process to eschatological horizon.</li>
        <li><strong>First-century anchor:</strong> &ldquo;Whatever we say is going on in the text, the people of the first century need to be able to parse this.&rdquo; That constraint governs every interpretive decision we make.</li>
        <li><strong>The Anthropomorphic Lamb:</strong> Is John seeing a literal lamb, or using lamb-language for Jesus? Most likely the latter (cf. John 1:29&ndash;34). Either way: Jesus alone has the authority to initiate what follows.</li>
        <li><strong>Christological thread:</strong> The Lamb holds the keys of Death and Hades (Rev 1:18). Chapter 6 is the first public exercise of that authority &mdash; the keys are in use.</li>
      </ul>
    </div>
  </section>

  <!-- ═══════════════════════════════════════════
       SECTION 2: ZECHARIAH
       ═══════════════════════════════════════════ -->
  <section id="section-2" class="section">
    <h2 class="section-title">&sect;2 &mdash; The OT Background: Zechariah</h2>
    <div class="section-time">0:13 &ndash; 0:20</div>
    <div class="section-divider"></div>

    <div class="synth-card teal">
      <p class="synth-text">John&rsquo;s horses have a direct OT template: Zechariah&rsquo;s bookend visions (Zech 1 &amp; 6). The progression is intentional &mdash; covert horse patrols (God knows) to overt chariot patrols (God acts). In Revelation, the role of the Angel of the Lord who commands the emissaries is occupied entirely by the Lamb. This is a Christological claim embedded in the imagery itself.</p>
      <ul class="key-pts">
        <li><strong>Zech 1 (Vision 1) &mdash; Omniscience:</strong> Covert horse patrols, &ldquo;in the night, among the myrtles.&rdquo; God knows what&rsquo;s happening in every nation. Message to post-exilic Israel: keep rebuilding.</li>
        <li><strong>Zech 6 (Vision 8) &mdash; Omnipotence:</strong> Overt chariot patrols sent from between bronze mountains &mdash; sovereign military action. The shift from horses to chariots signals a move from intelligence to power.</li>
        <li><strong>Universal scope:</strong> Both visions stress &ldquo;all the earth&rdquo; &mdash; God&rsquo;s dominion is never limited to Israel alone. Four riders = universal mission.</li>
        <li><strong>The Passover Reversal:</strong> In Passover, a lamb is slain to protect from the destroyer. In Revelation, the Slain Lamb <em>is</em> the destroyer &mdash; unleashing judgment on the enemies of God (Matt 10:34). Heiser: &ldquo;Part of Christology is Jesus is not just the gentle savior. He is the destroying judge.&rdquo;</li>
      </ul>
    </div>

    <blockquote class="pull-quote">
      &ldquo;The chariots of chapter 6 contribute a new dimension to the global imagery, that of divine omnipotence. The chariot was a vehicle associated with political sovereignty &mdash; as the quintessential war vehicle, it was part of a ruler&rsquo;s military equipment.&rdquo;
      <cite>&mdash; Meyer, <em>Word Biblical Commentary</em> on Zechariah</cite>
    </blockquote>

    <details class="drill-down">
      <summary>Detail: Zech 1 vs. Zech 6 comparison + Christology</summary>
      <div class="drill-body">
        <table class="data-table">
          <thead>
            <tr><th>Feature</th><th>Vision 1 &mdash; Zech 1</th><th>Vision 8 &mdash; Zech 6</th></tr>
          </thead>
          <tbody>
            <tr><td>Emphasis</td><td>God&rsquo;s omniscience</td><td>God&rsquo;s omnipotence</td></tr>
            <tr><td>Agents</td><td>Horses with riders (covert)</td><td>Chariots with horses (overt)</td></tr>
            <tr><td>Setting</td><td>Myrtle thicket, in the night</td><td>Between shining bronze mountains</td></tr>
            <tr><td>Scope</td><td>&ldquo;All the earth&rdquo; &times; 3</td><td>&ldquo;All the earth&rdquo; &times; 4 + directional lands</td></tr>
            <tr><td>Literary role</td><td>Opens the vision cycle</td><td>Closes the vision cycle</td></tr>
          </tbody>
        </table>
        <p style="margin-top:14px;"><strong>The Angel of the Lord:</strong> In both visions the Angel of the Lord serves as intermediary &mdash; commanding the horse/chariot emissaries and interceding for Israel. In Revelation, this role falls to the Lamb: &ldquo;Come!&rdquo; is his command, and the horsemen respond. In the OT, the Angel of the Lord is the Destroyer (<em>mash&#7717;&#238;t</em>); in Revelation, that slot is occupied by Jesus.</p>
        <blockquote>&ldquo;Rev. 6:1&ndash;8 is intended to show that Christ rules over such an apparently chaotic world and that suffering does not occur indiscriminately or by chance.&rdquo; &mdash; Beale</blockquote>
        <blockquote>Meyer (on Zechariah&rsquo;s post-exile context): &ldquo;No matter how powerful the Persian imperial domination may seem, the cosmic power of Yahweh, symbolized by the chariot patrols, lies behind Persian political decisions.&rdquo;</blockquote>
      </div>
    </details>
  </section>

  <!-- ═══════════════════════════════════════════
       SECTION 3: FOUR HORSEMEN
       ═══════════════════════════════════════════ -->
  <section id="section-3" class="section">
    <h2 class="section-title">&sect;3 &mdash; Seals 1&ndash;4: The Four Horsemen</h2>
    <div class="section-time">0:20 &ndash; 0:35</div>
    <div class="section-divider"></div>

    <div class="synth-card gold" id="ot-grounding">
      <p class="synth-text">John is not inventing new imagery &mdash; he is escalating an established OT tradition. Three texts lay the groundwork: Deuteronomy 32, Ezekiel 14, and Matthew 24 all deploy the same fourfold judgment pattern (sword, famine, pestilence, wild beasts) as God&rsquo;s response to covenant violation. When John sends out four horsemen, his first-century readers knew exactly which tradition he was invoking.</p>
      <ul class="key-pts">
        <li><strong>Deut 32:</strong> Fourfold judgment on Israel&rsquo;s idolatry &mdash; no one exempt. God withholds total destruction so enemies don&rsquo;t misread Israel&rsquo;s discipline as their own victory.</li>
        <li><strong>Ezek 14:</strong> Same four judgments. <em>Dual purpose:</em> punish the majority for sin; simultaneously purify the righteous remnant through testing (14:14&ndash;23). Both goals operate at the same time.</li>
        <li><strong>Matt 24:</strong> Jesus frames these as &ldquo;birth pains&rdquo; &mdash; events that must happen before the end. False Christs, wars, famine, persecution of disciples. &ldquo;The one who endures to the end will be saved.&rdquo;</li>
      </ul>
    </div>

    <div class="slide-card gold" id="seal-table">
      <h4>The Four Seals &mdash; At a Glance</h4>
      <div class="slide-body">
        <table class="data-table">
          <thead>
            <tr><th>Seal</th><th>Horse</th><th>What It Brings</th><th>Key Detail</th></tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1st</strong></td>
              <td>White</td>
              <td>Conquest</td>
              <td>Rider with bow + crown (<em>stephanos</em>). Most likely human wars of conquest &mdash; the bow = Parthian mounted archers, Rome&rsquo;s greatest external threat. &ldquo;The conqueror went out in order to conquer.&rdquo;</td>
            </tr>
            <tr>
              <td><strong>2nd</strong></td>
              <td>Red</td>
              <td>War / removal of peace</td>
              <td>&ldquo;Great sword&rdquo; appears in only three OT passages (Isa 27; Jer 25; Ezek 21) &mdash; all judgment contexts. Challenges Pax Romana as false security (cf. 1 Thess 5:3).</td>
            </tr>
            <tr>
              <td><strong>3rd</strong></td>
              <td>Black</td>
              <td>Famine</td>
              <td>A denarius normally bought ~16 quarts of wheat; here it buys 1. That is 8&ndash;16&times; inflation. The unidentified voice in Revelation is always God. OT precedent: Ezek 4:16.</td>
            </tr>
            <tr>
              <td><strong>4th</strong></td>
              <td>Pale (&chi;&lambda;&omega;&rho;&#972;&sigmaf;)</td>
              <td>Death</td>
              <td>Death + Hades follow. Authority over a fourth of the earth. Fourfold OT judgment of Ezek 14:21 restated: sword, famine, pestilence, wild beasts. Christ holds the keys (Rev 1:18).</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="synth-card gold" id="seals-synthesis">
      <p class="synth-text">Two questions define the interpretive stakes of the horsemen: <em>when</em> do they operate, and <em>who</em> is the target? The answers reshape how we read history and suffering.</p>
      <ul class="key-pts">
        <li><strong>Sequential or simultaneous?</strong> The evidence favors simultaneous. The 4th seal summarizes the prior three. The OT precedents (Ezek 14, Zech 6, Matt 24) portray these events concurrently. The saints in 6:9&ndash;11 appear to have suffered under all four.</li>
        <li><strong>Who is targeted?</strong> Both groups &mdash; dual purpose. Calamities punish those who reject Christ and persecute his people, and simultaneously purify the faithful remnant. Beale: &ldquo;Believers need to understand the dual role of these calamities so that they can accept them in a positive manner as tools of sanctification.&rdquo;</li>
        <li><strong>When?</strong> Already &mdash; since the Ch 5 investiture. These events &ldquo;are not reserved exclusively for a period of severe trial immediately preceding Christ&rsquo;s final coming.&rdquo;</li>
        <li><strong>Christ&rsquo;s role:</strong> He <em>summons</em> the horsemen. Suffering here is not indiscriminate or accidental &mdash; it is authorized, purposed, and Christologically bounded.</li>
      </ul>
    </div>

    <blockquote class="pull-quote">
      &ldquo;It is natural for us to wish that God had designed for us a less glorious and less arduous destiny; but then we are wishing not for more love but for less.&rdquo;
      <cite>&mdash; C.S. Lewis, <em>The Problem of Pain</em></cite>
    </blockquote>
  </section>

  <!-- ═══════════════════════════════════════════
       SECTION 4: FIFTH SEAL
       ═══════════════════════════════════════════ -->
  <section id="section-4" class="section">
    <h2 class="section-title">&sect;4 &mdash; The Fifth Seal: Souls Under the Altar</h2>
    <div class="section-time">0:35 &ndash; 0:47</div>
    <div class="section-divider"></div>

    <div class="synth-card s5">
      <p class="synth-text">The fifth seal shifts from cosmic action to a heavenly scene: martyred believers crying for justice beneath the altar. Six exegetical questions drove the study. Here is where it landed on each one.</p>
    </div>

    <div class="qa-grid">
      <div class="qa-item">
        <p class="qa-q">Which altar?</p>
        <p class="qa-a"><strong>The Altar of Incense.</strong> Christ&rsquo;s once-for-all sacrifice (Heb 10:11&ndash;13) means the Bronze Altar is not in view. The Incense Altar is linked to the throne of God via the Ark of the Covenant &mdash; placing the souls at the center of divine presence and protection.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Why &ldquo;under&rdquo; the altar?</p>
        <p class="qa-a"><strong>Blood imagery + divine protection.</strong> In the OT, blood was poured at the base of the altar. Their position portrays their lives as sacrificial offerings. It also signals that physical death does not remove them from God&rsquo;s protection (Matt 10:28).</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Who are the souls?</p>
        <p class="qa-a"><strong>YHWH-worshippers physically slain for faithfulness.</strong> &epsilon;&sigma;&phi;&alpha;&gamma;&mu;&#941;&nu;&omega;&nu; (slain) in Revelation <em>always</em> refers to physical death. Note the root fallacy: &mu;&alpha;&rho;&tau;&upsilon;&rho;&#943;&alpha; means testimony &mdash; etymology doesn&rsquo;t determine meaning. Context does, and context here confirms literal death.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">What does &ldquo;How long?&rdquo; mean?</p>
        <p class="qa-a"><strong>An OT imprecatory appeal.</strong> &ldquo;How long?&rdquo; (&epsilon;&#788;&omega;&sigmaf; &pi;&#972;&tau;&epsilon;) appears across the Psalms (7, 35, 55, 58, 69, 79&hellip;) as a cry for God to act consistently with his own character. &ldquo;Holy and true&rdquo; = calling on his righteousness to act. Paralleled in 4 Ezra 4:33&ndash;43 and 1 Enoch 9:10.</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">What do white robes mean?</p>
        <p class="qa-a"><strong>Heavenly rulership &mdash; not merely cleansing.</strong> White in Revelation signals membership in the heavenly realm. Heiser: &ldquo;Those who overcome are members of God&rsquo;s ruling family-body, the divine council.&rdquo; The souls are already vindicated (robes now) but not yet resurrected (Rev 20:4).</p>
      </div>
      <div class="qa-item">
        <p class="qa-q">Why must they wait?</p>
        <p class="qa-a"><strong><em>Numerus praedestinatorum.</em></strong> A predetermined number must be complete (Gen 15:16; Dan 8:23; Rom 11:25; Col 1:24). &ldquo;The prayer of the martyrs cannot alter the predetermined plan of God.&rdquo; Final judgment begins when all whom God has decreed to suffer have fulfilled their destiny.</p>
      </div>
    </div>

    <blockquote class="pull-quote">
      &ldquo;Christian suffering does not hinder the fulfillment of the eschaton but rather inevitably leads to its inauguration.&rdquo;
      <cite>&mdash; Beale, on Rev 6:11</cite>
    </blockquote>

    <details class="drill-down">
      <summary>Detail: 4 Ezra parallel, 1 Enoch, intermediate state</summary>
      <div class="drill-body">
        <p><strong>4 Ezra 4:33&ndash;43 parallel:</strong> The same structure appears in a Jewish apocalyptic text contemporary with Revelation &mdash; righteous dead asking &ldquo;how long?&rdquo;, an archangel answering &ldquo;when the number is complete.&rdquo; Key difference: Revelation places the Slain Lamb at the center; 4 Ezra is distinctly Jewish in framing.</p>
        <blockquote>&ldquo;Did not the souls of the righteous in their chambers ask, &lsquo;How long are we to remain here?&rsquo;&hellip; &lsquo;When the number of those like yourselves is completed; for he has weighed the age in the balance, and numbered the times by number.&rsquo;&rdquo; &mdash; 4 Ezra 4:35&ndash;36</blockquote>
        <p><strong>1 Enoch 9:10:</strong> &ldquo;The souls which have died cry out and complain unto the gate of heaven, and their lament has ascended, and they cannot go out in the face of the iniquity which is being committed on the earth.&rdquo;</p>
        <p><strong>The intermediate state:</strong> The white robe does not imply a resurrection body yet &mdash; that comes at Rev 20:4. The souls are in God&rsquo;s presence in an intermediate state, protected in what Jewish texts call the &ldquo;treasury of souls&rdquo; (1 Enoch 39:4&ndash;5). Already vindicated; not yet resurrected.</p>
      </div>
    </details>
  </section>

  <!-- ═══════════════════════════════════════════
       SECTION 5: SIXTH SEAL
       ═══════════════════════════════════════════ -->
  <section id="section-5" class="section">
    <h2 class="section-title">&sect;5 &mdash; The Sixth Seal: Cosmic Upheaval</h2>
    <div class="section-time">0:47 &ndash; 0:57</div>
    <div class="section-divider"></div>

    <div class="synth-card s6">
      <p class="synth-text">John&rsquo;s method is <strong>prophetic recapitulation</strong> &mdash; he assembles and escalates from centuries of &ldquo;Day of the LORD&rdquo; language. What was said of Babylon (Isa 13), Egypt (Ezek 32), and Judah (Joel 2) is now applied universally, finally, and irreversibly. He is not inventing; he is culminating. And the Lamb shares the divine throne of judgment.</p>
      <ul class="key-pts">
        <li><strong>OT sources woven together:</strong> Isa 13:10&ndash;13 &middot; Isa 24:1&ndash;23 &middot; Isa 34:4 (most verbally precise: &ldquo;skies roll like a scroll, stars fall like figs&rdquo;) &middot; Ezek 32:6&ndash;8 &middot; Joel 2:10, 30&ndash;31 &middot; Joel 3:15&ndash;16 &middot; Hab 3:6&ndash;11</li>
        <li><strong>Three interlocking themes:</strong> <em>Cosmic unraveling</em> (the created order dissolves before divine holiness) &middot; <em>Universal accountability</em> (all six social classes hide &mdash; no one exempt) &middot; <em>Unanswerable wrath</em> (&ldquo;Who can stand?&rdquo; is rhetorical &mdash; Joel 2:11)</li>
        <li><strong>Supernatural scope:</strong> Isa 34&rsquo;s <em>tseva&rsquo;am</em> (host of heaven) is rendered in the LXX as <em>dynamis</em> &mdash; Paul&rsquo;s word for supernatural powers. &ldquo;Falling stars&rdquo; in Second Temple literature (1 Enoch) = Watcher rebellion. This is not only physical catastrophe.</li>
        <li><strong>Christology:</strong> OT &ldquo;wrath of YHWH&rdquo; is reframed as &ldquo;wrath of the Lamb.&rdquo; Jesus shares the divine judicial seat. Every Day-of-YHWH text now includes him.</li>
        <li><strong>Interpretive debate:</strong> Beale argues this is the final judgment &mdash; the sixth seal answers the fifth seal&rsquo;s &ldquo;how long?&rdquo;; parallels to Rev 16:18&ndash;20 and 20:11 point to culmination; sun/moon/stars affected wholly (not one-third as in the trumpets).</li>
      </ul>
    </div>

    <blockquote class="pull-quote">
      &ldquo;When Scripture uses metaphorical, symbolic, figurative language, the point is not that we&rsquo;re talking about something that is less than real. We&rsquo;re talking about something <strong>more than real</strong>, in a physical, earthly sense.&rdquo;
      <cite>&mdash; Heiser, on Beale&rsquo;s &ldquo;figurative&rdquo; reading of the sixth seal</cite>
    </blockquote>

    <details class="drill-down">
      <summary>Detail: verse-by-verse imagery map with OT sources</summary>
      <div class="drill-body">
        <table class="data-table">
          <thead>
            <tr><th>Imagery</th><th>Verse</th><th>Primary OT Source</th></tr>
          </thead>
          <tbody>
            <tr><td>Great earthquake</td><td>v. 12</td><td>Isa 13:13; Hab 3:6</td></tr>
            <tr><td>Sun black as sackcloth</td><td>v. 12</td><td>Joel 2:31; Isa 50:3</td></tr>
            <tr><td>Moon like blood</td><td>v. 12</td><td>Joel 2:31; Isa 34:3&ndash;4</td></tr>
            <tr><td>Stars fall like figs from a shaken tree</td><td>v. 13</td><td>Isa 34:4 (most verbally precise echo)</td></tr>
            <tr><td>Sky rolls up like a scroll</td><td>v. 14</td><td>Isa 34:4 (LXX: &ldquo;heaven rolled up like a scroll&rdquo;)</td></tr>
            <tr><td>Every mountain and island removed</td><td>v. 14</td><td>Isa 24:19&ndash;20; Hab 3:6</td></tr>
            <tr><td>All humanity hides in caves (sixfold sweep: kings to slaves)</td><td>v. 15</td><td>Isa 24:1&ndash;6; Isa 2:19&ndash;21</td></tr>
            <tr><td>&ldquo;Fall on us and hide us from his face&rdquo;</td><td>v. 16</td><td>Hos 10:8; Gen 3:9 (Adam hides &mdash; typological)</td></tr>
            <tr><td>&ldquo;Who can stand?&rdquo; &mdash; great day of wrath</td><td>v. 17</td><td>Joel 2:11; Nah 1:5&ndash;6</td></tr>
          </tbody>
        </table>
        <p style="margin-top:14px;"><strong>The sixfold social sweep (v. 15):</strong> Kings / great ones / generals / rich / powerful / slave &amp; free &mdash; Aune: &ldquo;a complex way of saying: no one is exempt.&rdquo; In Rev 13, these same groups bear the mark of the beast. In Rev 19:18&ndash;19 they appear as allies of the beast. Their flight is not merely fear of disaster &mdash; it is flight from divine presence.</p>
        <p><strong>Gen 3:9 typology (v. 16):</strong> Behind the cry &ldquo;hide us from the face of him who is seated on the throne&rdquo; stands an allusion to Adam and Eve hiding from the presence of the LORD. Beale: John understands Genesis as typological prophecy &mdash; sinful history must end the same way it began.</p>
      </div>
    </details>
  </section>

  <!-- ═══════════════════════════════════════════
       SYNTHESIS + DISCUSSION
       ═══════════════════════════════════════════ -->
  <section id="synthesis" class="section">
    <h2 class="section-title">Synthesis + Discussion</h2>
    <div class="section-time">0:57 &ndash; 1:00</div>
    <div class="section-divider"></div>

    <div class="arc-grid">
      <div class="arc-card a14">
        <span class="arc-label">Seals 1&ndash;4</span>
        <p>Christ sovereignly summons the horsemen. Not random chaos &mdash; ongoing, overlapping, divinely-authorized judgments drawn from OT template. Dual purpose: punish / purify. Already in motion since Ch 5.</p>
      </div>
      <div class="arc-card a5">
        <span class="arc-label">Seal 5</span>
        <p>Martyred faithful cry &ldquo;How Long?&rdquo; God answers: white robes (vindication now) + &ldquo;wait a little longer&rdquo; (the number is not yet complete). His plan will not be altered by their plea.</p>
      </div>
      <div class="arc-card a6">
        <span class="arc-label">Seal 6</span>
        <p>The Day of the LORD arrives &mdash; cosmic upheaval assembled from Isaiah, Joel, Ezekiel, Habakkuk. &ldquo;Who can stand?&rdquo; is the chapter&rsquo;s final word. The Lamb is the answer the book implies.</p>
      </div>
    </div>

    <div class="subsection">
      <p class="subsection-title">Discussion Questions</p>

      <div class="disc-card">
        <h4>&sect;2 &mdash; Zechariah / Christology</h4>
        <ul>
          <li>What does it mean that Christ now occupies the role of the Angel of the Lord &mdash; the one who commands the emissaries of judgment? How does that expand your Christology?</li>
          <li>The Passover reversal: the Slain Lamb as the destroyer. How does this image sit alongside &ldquo;gentle savior&rdquo;? Do they conflict, or complete each other?</li>
        </ul>
      </div>

      <div class="disc-card">
        <h4>&sect;3 &mdash; Seals 1&ndash;4</h4>
        <ul>
          <li>If these events are already ongoing since the Ch 5 investiture &mdash; not reserved for a future tribulation &mdash; how does that change how you interpret current world events? Personal suffering?</li>
          <li>The dual purpose: calamities as both sanctification for the faithful and punishment for unbelievers. Do you experience calamity as a tool of sanctification? What would it look like if you did?</li>
        </ul>
      </div>

      <div class="disc-card">
        <h4>&sect;4 &mdash; Fifth Seal</h4>
        <ul>
          <li>The souls cry &ldquo;How Long?&rdquo; and God says &ldquo;wait a little longer.&rdquo; What does it do to your faith to know that God&rsquo;s plan cannot be altered even by the prayers of martyrs?</li>
          <li>White robes as heavenly rulership &mdash; membership in God&rsquo;s ruling family. How does that identity reshape what it means to be a believer who perseveres under persecution?</li>
        </ul>
      </div>

      <div class="disc-card">
        <h4>&sect;5 &mdash; Sixth Seal</h4>
        <ul>
          <li>Literal dissolution or OT-style metaphor for holy-war judgment? Does the interpretive question change the practical weight of the passage for you?</li>
          <li>&ldquo;The great day of their wrath has come, and who can stand?&rdquo; Who can? What is the answer the book implies, and how does it land for you personally?</li>
        </ul>
      </div>
    </div>
  </section>

</main>

<script src="script.js"></script>
</body>
</html>
"""

out = "/Users/patrickatwater/Documents/Revelation Review/index.html"
with open(out, "w", encoding="utf-8") as f:
    f.write(HTML)

import subprocess

result = subprocess.run(["wc", "-l", out], capture_output=True, text=True)
print(result.stdout.strip())
print("Done.")
