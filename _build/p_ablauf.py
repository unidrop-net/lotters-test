from chrome import *

def step(no, when, title, text, you):
    y = ''.join(f'<span>{t}</span>' for t in you)
    return f'<li class="tl-step rv"><span class="when">{when}</span><span class="dot">{no}</span><div class="body"><h3 class="h3">{title}</h3><p>{text}</p><div class="you">{y}</div></div></li>'

body = hero(
    'Von der Beratung bis zur Übergabe. Aus einer Hand.',
    'Ein fester Ansprechpartner, kurze Wege, klare Termine. So läuft ein LOTTERS-Projekt ab, vom ersten Gespräch bis zum ersten Abend auf der neuen Terrasse.',
    'img/pages/ablauf.webp', 'Modernes Haus am Abend mit beleuchteter Terrasse und Garten',
    [('index.html', 'Start'), ('ablauf.html', 'Ablauf')],
    btn('konfigurator.html', 'Mit der Planung beginnen', 'light') + btn('kontakt.html', 'Direkt anrufen', 'ghost'),
    eyebrow='Ablauf')

body += f'''
<section class="band" data-nav="light">
  <div class="wrap two">
    <div class="sticky rv" style="display:grid;gap:22px"><span class="eyebrow"><i></i>Fünf Schritte</span><h2 class="h2">So entsteht Ihre Terrasse.</h2>
      <p class="lead">Die Zeiten sind Erfahrungswerte aus unseren Projekten. Je nach Jahreszeit und Umfang kann es schneller gehen oder etwas länger dauern. Was Sie beitragen, steht bei jedem Schritt dabei.</p></div>
    <ol class="tl" style="list-style:none;margin:0;padding:0">
      {step('01', 'Tag 1', 'Beratung', 'Sie planen im Konfigurator vor oder rufen direkt an. Im Gespräch klären wir Untergrund, Höhe, Belag und Wünsche wie Stufen oder Licht. Danach wissen Sie, ob das System zu Ihrer Fläche passt und was es ungefähr kostet.', ['Konfiguration oder Skizze', 'Fotos der Fläche', 'Wunschtermin'])}
      {step('02', 'Woche 1 bis 2', 'Aufmaß vor Ort', 'Wir kommen vorbei, messen die Fläche, prüfen Untergrund, Türschwelle und Entwässerung und legen Aufbauhöhe und Ablaufrichtung fest. Dabei sehen Sie die Muster an Ihrer Hauswand und im Licht Ihres Gartens.', ['Zugang zur Fläche', 'etwa eine Stunde Zeit'])}
      {step('03', 'Woche 2 bis 3', 'Angebot mit Stückliste', 'Sie erhalten ein Angebot mit der genauen Stückliste für Ihre Terrasse: Profile, Rohre, Stellfüße, Randwinkel, Belag und Reserve. Jeder Posten ist nachvollziehbar, keine Pauschalen.', ['Angebot prüfen', 'Belag und Rand festlegen', 'Auftrag erteilen'])}
      {step('04', 'Woche 4 bis 12', 'Fertigung und Montage', 'Die Profile werden in der Werkstatt in Stockach millimetergenau zugeschnitten. Die Montage vor Ort erfolgt durch das LOTTERS-Team, bei den meisten Flächen innerhalb eines Tages. Die Lieferzeit liegt je nach Saison meist zwischen vier und zwölf Wochen.', ['Fläche frei räumen', 'Strom und Wasser in der Nähe'])}
      {step('05', 'Übergabe', 'Abnahme und Einweisung', 'Wir gehen die Terrasse mit Ihnen ab, zeigen, wie ein Belag herausgenommen wird und wie Sie die Fläche pflegen. Ihr Ansprechpartner bleibt derselbe, auch wenn Jahre später eine Erweiterung ansteht.', ['Gemeinsame Abnahme', 'Pflegehinweise', 'Garantieunterlagen'])}
    </ol>
  </div>
</section>

<section class="band on-night" data-nav="dark">
  <div class="wrap">
    <div class="sec-head"><div class="stack"><span class="eyebrow dark"><i></i>Verlässlich</span><h2 class="h2">Was wir zusagen.</h2></div></div>
    <div class="facts" data-stagger>
      <div class="bezel dark"><div class="core fact"><b>10<small>Jahre</small></b><span>Garantie auf die Aluminium-Profile des Systems</span></div></div>
      <div class="bezel dark"><div class="core fact"><b>2<small>Jahre</small></b><span>Gewährleistung auf die fachgerechte Montage</span></div></div>
      <div class="bezel dark"><div class="core fact"><b>1<small>Tag</small></b><span>Montage vor Ort bei den meisten Terrassen</span></div></div>
      <div class="bezel dark"><div class="core fact"><b>1</b><span>Ansprechpartner von der Beratung bis zur Übergabe</span></div></div>
    </div>
  </div>
</section>

<section class="band" data-nav="light">
  <div class="wrap">
    <div class="sec-head"><div class="stack"><span class="eyebrow"><i></i>Referenzen</span><h2 class="h2">Gebaut am Bodensee und darüber hinaus.</h2>
      <p class="lead">LOTTERS ist auf echten Baustellen entstanden, nicht am Reißbrett. Eine Auswahl aus den letzten Jahren.</p></div></div>
    <div class="refs" data-stagger>
      <a class="ref a" href="belaege.html"><img src="img/lotters-wpc.webp" alt="Großzügige WPC-Terrasse mit Glasgeländer" width="1500" height="1125" loading="lazy"><span class="lab"><span>Dachterrasse · WPC Silbergrau</span><span>Bodensee</span></span></a>
      <a class="ref b" href="belaege.html"><img src="img/lotters-pool.webp" alt="Terrasse aus hellgrauem Feinsteinzeug am Pool" width="1080" height="1440" loading="lazy"><span class="lab"><span>Poolterrasse · Feinsteinzeug Hellgrau</span></span></a>
      <a class="ref c" href="system.html"><img src="img/see-nebel.webp" alt="Terrasse über einem See im Morgennebel" width="1200" height="1800" loading="lazy"><span class="lab"><span>Seeterrasse</span></span></a>
      <a class="ref d" href="konfigurator.html"><img src="img/pages/aufbau-fertig.webp" alt="WPC-Terrasse am Abend vor einem beleuchteten Haus" width="1280" height="720" loading="lazy"><span class="lab"><span>Hausterrasse · WPC Teak</span><span>Visualisierung</span></span></a>
    </div>
    <p class="mono rv" style="margin-top:16px;color:var(--ink-3)">Weitere Projekte zeigen wir Ihnen gern in der Ausstellung in Stockach.</p>
  </div>
</section>

<section class="band" data-nav="light" style="padding-top:0">
  <div class="wrap two">
    <div class="rv" style="display:grid;gap:22px;align-content:start"><span class="eyebrow"><i></i>Fragen zum Ablauf</span><h2 class="h2">Was Sie uns oft fragen</h2></div>
    <div class="rv">{faq([
      ('Was kostet eine LOTTERS-Terrasse?', '<p>Das hängt von Größe, Belag, Aufbauhöhe und Untergrund ab. Nach dem Aufmaß bekommen Sie ein Angebot mit der genauen Stückliste. Im Konfigurator sehen Sie vorab, welche Bauteile Ihre Fläche braucht.</p>'),
      ('In welcher Region montieren Sie?', '<p>Unser Sitz ist in Stockach am Bodensee. Wir montieren in der Region Bodensee, Hegau und Oberschwaben. Für Projekte weiter weg sprechen Sie uns an, oft finden wir eine Lösung.</p>'),
      ('Kann ich die Terrasse selbst montieren?', '<p>Das System ist für die Montage durch unser Team ausgelegt. So können wir die Garantie geben und die Entwässerung richtig einstellen. Bei kleineren Flächen und handwerklicher Erfahrung sprechen wir gern über eine Lieferung mit Anleitung.</p>'),
      ('Muss die alte Terrasse weg?', '<p>Nicht unbedingt. Auf tragfähigem Beton, Pflaster oder einem Flachdach kommt das System direkt auf die bestehende Fläche. Morsche Holzkonstruktionen müssen raus, das übernehmen wir auf Wunsch.</p>'),
      ('Wann ist die beste Zeit für die Montage?', '<p>Montiert wird ganzjährig, solange der Untergrund frostfrei ist. Wer im Frühjahr auf der Terrasse sitzen will, plant am besten im Winter, dann sind die Lieferzeiten kurz.</p>'),
    ])}</div>
  </div>
</section>
''' + cta_band('Der erste Schritt dauert fünf Minuten.', 'Fläche im Konfigurator anlegen, Belag wählen, Anfrage senden. Wir melden uns für den Aufmaß-Termin.')

ld = '{"@context":"https://schema.org","@type":"HowTo","name":"So entsteht eine LOTTERS-Terrasse","step":[{"@type":"HowToStep","name":"Beratung","text":"Vorplanung im Konfigurator oder Anruf, Klärung von Untergrund, Höhe und Belag."},{"@type":"HowToStep","name":"Aufmaß vor Ort","text":"Messen der Fläche, Prüfung von Untergrund, Türschwelle und Entwässerung."},{"@type":"HowToStep","name":"Angebot mit Stückliste","text":"Angebot mit allen Bauteilen und Reserve."},{"@type":"HowToStep","name":"Fertigung und Montage","text":"Zuschnitt in der Werkstatt in Stockach, Montage vor Ort durch das LOTTERS-Team."},{"@type":"HowToStep","name":"Übergabe","text":"Gemeinsame Abnahme, Pflegehinweise, Garantieunterlagen."}]}'

write('ablauf', page('ablauf', 'Ablauf: Beratung, Aufmaß, Montage · LOTTERS', 'So läuft Ihr LOTTERS-Projekt: Beratung, Aufmaß vor Ort, Angebot mit Stückliste, Fertigung in Stockach, Montage meist an einem Tag, Übergabe. Mit Zeiten, Garantie und Referenzen.', body, ld=ld))
