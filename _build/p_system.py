from chrome import *

body = hero(
    'Ein System. Für Generationen.',
    'Unter jeder LOTTERS-Terrasse liegt ein Aluminium-Profil, das Regenwasser ableitet und jede Schraube versteckt. Was trägt, sieht man später nicht. Darum zeigen wir es hier, Schicht für Schicht.',
    'img/pages/system.webp', 'Terrasse am Abend, der Belag ist angehoben und gibt den Blick auf die LOTTERS-Profile und die Unterkonstruktion frei',
    [('index.html', 'Start'), ('system.html', 'Das System')],
    btn('konfigurator.html', 'Terrasse planen', 'light') + btn('#aufbau', 'Aufbau ansehen', 'ghost'),
    eyebrow='Das LOTTERS-Bodensystem')

body += f'''
<section class="band" id="aufbau" data-nav="light">
  <div class="wrap">
    <div class="sec-head"><div class="stack"><span class="eyebrow"><i></i>Der Aufbau</span><h2 class="h2">Vier Schichten. Eine Terrasse, die bleibt.</h2>
      <p class="lead">Von unten nach oben: Stellfüße, Alu-Rechteckrohr, das patentierte LOTTERS-Profil und darauf Ihr Belag. Profile und Rohre sind aus Aluminium, die Stellfüße aus Kunststoff. Alle Teile sind aufeinander abgestimmt, der Belag wird in verdeckter Klemmtechnik gehalten, ohne sichtbare Schraubenköpfe.</p></div></div>
    <div class="facts" data-stagger>
      <div class="bezel"><div class="core fact"><b>0</b><span>sichtbare Schraubenköpfe auf der gesamten Fläche</span></div></div>
      <div class="bezel"><div class="core fact"><b>2</b><span>Rinnen in jedem Profil leiten Regenwasser ab, statt es unter dem Belag stehen zu lassen</span></div></div>
      <div class="bezel"><div class="core fact"><b>60<small>bis 80 cm</small></b><span>Raster der Unterkonstruktion, abgestimmt auf Belag und Last</span></div></div>
      <div class="bezel"><div class="core fact"><b>2</b><span>Beläge auf demselben System: WPC-Dielen oder Feinsteinzeug</span></div></div>
    </div>
  </div>
</section>

<section class="band" data-nav="light" style="padding-top:0">
  <div class="wrap">
    <div class="chap">
      <div class="copy rv"><span class="num">01 · Das Profil</span><h3 class="h2" style="font-size:clamp(1.7rem,2.8vw,2.5rem)">Das Herzstück: Nut, Feder und Rinne</h3>
        <p>Das LOTTERS-Profil ist ein stranggepresstes Aluminium-Profil mit Nut und Feder. Die Dielen oder Platten werden in die Klemmlippen eingelegt, nicht verschraubt. Zwischen den Belägen bleibt eine schmale Fuge. Regen läuft durch diese Fuge in zwei Rinnen im Profil und wird zur Seite abgeleitet.</p>
        <ul>
          <li><span><b>Keine Staunässe.</b> Wasser steht nicht unter dem Belag, Moos und Algen finden keinen Nährboden.</span></li>
          <li><span><b>Keine Frostschäden.</b> Wo kein Wasser steht, kann nichts aufsprengen.</span></li>
          <li><span><b>Geschlossenes Fugenbild.</b> Ohne Schraubenköpfe, ohne Klappern, ohne Nacharbeit.</span></li>
        </ul></div>
      {clip('img/clips/profil.mp4', 'img/clips/profil-poster.webp', 'Animation: Regentropfen laufen durch die Fuge zwischen zwei Dielen in die Rinne des LOTTERS-Profils, dann zieht die Kamera zurück auf die Terrassenkante.', 'Wasserableitung im Profil')}
    </div>
    <div class="chap">
      <div class="copy rv"><span class="num">02 · Die Unterkonstruktion</span><h3 class="h2" style="font-size:clamp(1.7rem,2.8vw,2.5rem)">Dauerhaft eben, auf jedem Untergrund</h3>
        <p>Die Profile liegen auf Alu-Rechteckrohren, die wiederum auf höhenverstellbaren Stellfüßen stehen. So gleicht das System Unebenheiten, Gefälle und spätere Setzungen aus. Die Fläche bleibt plan, auch nach Jahren.</p>
        <ul>
          <li><span><b>Flachdach und Balkon.</b> Punktlasten statt Flächenlast, die Abdichtung bleibt unberührt.</span></li>
          <li><span><b>Beton und Pflaster.</b> Direkt auf die bestehende Fläche, ohne Abriss.</span></li>
          <li><span><b>Erdreich und Kies.</b> Auf Fundamentplatten, Aufbauhöhe wählbar.</span></li>
        </ul></div>
      {clip('img/clips/fuss.mp4', 'img/clips/fuss-poster.webp', 'Animation: ein höhenverstellbarer Stellfuß unter der Terrassenkante, der Untergrund wechselt von Flachdach über Betonplatte zu Kies, dann zieht die Kamera zurück auf die Terrasse.', 'Stellfuß auf drei Untergründen')}
    </div>
    <div class="chap">
      <div class="copy rv"><span class="num">03 · Die Klemmtechnik</span><h3 class="h2" style="font-size:clamp(1.7rem,2.8vw,2.5rem)">Eingelegt statt verschraubt</h3>
        <p>Jede Diele und jede Platte wird in das Profil eingelegt und von den Klemmlippen gehalten. Das ergibt ein ruhiges Trittgefühl und ein gleichmäßiges Fugenbild. Ein einzelner Belag lässt sich später herausnehmen und tauschen, ohne die Terrasse zu öffnen.</p>
        <ul>
          <li><span><b>Beläge austauschbar.</b> Jahre später auf eine andere Farbe oder von WPC auf Stein wechseln.</span></li>
          <li><span><b>Erweiterbar.</b> Das System wächst mit, wenn die Terrasse größer werden soll.</span></li>
          <li><span><b>Montage vor Ort.</b> Zuschnitt in der Werkstatt in Stockach, Einbau durch das LOTTERS-Team.</span></li>
        </ul></div>
      {clip('img/clips/klemme.mp4', 'img/clips/klemme-poster.webp', 'Animation: eine Diele senkt sich auf das LOTTERS-Profil und rastet ohne Schrauben in die Klemmlippen ein, dann zieht die Kamera zurück auf die Terrasse.', 'Diele rastet ins Profil')}
    </div>
    <div class="chap">
      <div class="copy rv"><span class="num">04 · Das Material</span><h3 class="h2" style="font-size:clamp(1.7rem,2.8vw,2.5rem)">Aluminium statt Holz im Unterbau</h3>
        <p>Profile und Unterkonstruktion sind aus pulverbeschichtetem Aluminium. Es rostet nicht, verzieht sich nicht und hält seine Form über Jahrzehnte, deutlich länger als eine Unterkonstruktion aus Holz. Nebel im März, Frost im Januar, Sonne im Juli: dem System ist das gleich.</p>
        <ul>
          <li><span><b>Beständig</b> gegen UV-Strahlung, Frost und Feuchtigkeit.</span></li>
          <li><span><b>Formstabil</b> bei Hitze und Kälte, kein Quellen, kein Schwinden.</span></li>
          <li><span><b>Leicht</b> genug für Balkon und Dachterrasse, stark genug für Esstisch und Grill.</span></li>
        </ul></div>
      {pic('img/pages/aufbau-fertig.webp', 'Fertige WPC-Terrasse am Abend vor einem beleuchteten Haus', 1280, 720, 'Fertig: nur noch die Terrasse ist zu sehen')}
    </div>
  </div>
</section>

<section class="band on-night" data-nav="dark">
  <div class="wrap two">
    <div class="stack rv" style="display:grid;gap:22px"><span class="eyebrow dark"><i></i>Technische Daten</span><h2 class="h2">Die Bauteile im Überblick</h2>
      <p class="lead">Beide Varianten teilen sich Stellfüße, Rohr und Befestigung. Hauptprofil, Randwinkel und Entkopplung sind auf den jeweiligen Belag abgestimmt. Die Stückliste für Ihre Fläche rechnet der <a href="konfigurator.html" style="text-decoration:underline;text-underline-offset:3px">Konfigurator</a>.</p>
      <div class="prose"><h3 class="h3">Planungshinweise</h3>
        <ul>
          <li>Unterbodenschienen auf höhenverstellbaren Stellfüßen im Achsabstand von 60 bis 80 cm verlegen.</li>
          <li>Bei Feinsteinzeug Gummi C-förmig und Gummi gerade beidseitig je Hauptprofil einplanen.</li>
          <li>Randabschluss mit Eckstange, offene Terrassenseiten mit Alu-Winkel verkleiden.</li>
          <li>Die Menge je Bauteil ergibt sich aus Fläche, Abmessungen und Verlegeraster und wird je Projekt ermittelt.</li>
        </ul></div>
      <a class="btn-quiet" href="downloads/lotters-technisches-datenblatt.pdf" target="_blank" rel="noopener">Technisches Datenblatt als PDF · Stand 10/2026</a></div>
    <div class="bezel dark rv"><div class="core tbl-wrap">
      <table class="tbl">
        <thead><tr><th>Bauteil</th><th>WPC-Dielen</th><th>Feinsteinzeug</th></tr></thead>
        <tbody>
          <tr><td>Hauptprofil</td><td>Stange WPC, Nut und Feder mit zwei Rinnen</td><td>Stange Stein, 89 mm hoch</td></tr>
          <tr><td>Unterkonstruktion</td><td colspan="2">Alu-Rechteckrohr 60 × 40 mm (Standard) oder 50 × 30 mm (leichte Ausführung), Stange 6 m, Raster 60 bis 80 cm</td></tr>
          <tr><td>Stellfüße</td><td colspan="2">Kunststoff, höhenverstellbar, Typ nach Aufbauhöhe (8 bis 14 cm und mehr)</td></tr>
          <tr><td>Abschlussprofil</td><td>Eckstange WPC, mittig halbiertes Hauptprofil</td><td>Eckstange Stein, mittig halbiertes Hauptprofil</td></tr>
          <tr><td>Randwinkel</td><td>40 × 30 mm, RAL 7016 anthrazit oder Alu natur</td><td>40 × 20 mm, RAL 7016 anthrazit oder Alu natur</td></tr>
          <tr><td>Entkopplung</td><td>–</td><td>Gummi C-förmig (Einlage) und Gummi gerade (Auflage), beidseitig je Hauptprofil</td></tr>
          <tr><td>Belag</td><td>WPC-Diele im Klicksystem, fünf Farbtöne</td><td>Platte 60 × 60 cm, vier Farbtöne</td></tr>
          <tr><td>Befestigung</td><td colspan="2">Belag in verdeckter Klemmtechnik, keine sichtbaren Schraubenköpfe. Profile mit Bohrschraube DIN 7504 P, Senkkopf TX, 4,2 × 19 mm, Stahl verzinkt</td></tr>
          <tr><td>Material</td><td colspan="2">Profile und Rohre aus Aluminium, pulverbeschichtet, beständig gegen UV-Strahlung, Frost und Feuchtigkeit</td></tr>
          <tr><td>Untergründe</td><td colspan="2">Flachdach, Balkon, Beton, Pflaster, Erdreich und Kies</td></tr>
          <tr><td>Extras</td><td colspan="2">Stufen, LED-Lichtlinie an der Kante, Bautenschutzmatten (optional), L-Form</td></tr>
        </tbody>
      </table>
    </div></div>
  </div>
</section>

<section class="band" data-nav="light">
  <div class="wrap two">
    <div class="sticky rv" style="display:grid;gap:22px"><span class="eyebrow"><i></i>Im Vergleich</span><h2 class="h2">Warum kein Holz im Unterbau?</h2>
      <p class="lead">Die meisten Terrassen gehen nicht am Belag kaputt, sondern darunter. Holzbalken auf dem Boden nehmen Wasser auf, quellen, faulen und verziehen sich. Beim LOTTERS-System liegt der Belag auf Aluminium, und das Wasser hat einen Weg nach draußen.</p></div>
    <div class="bezel rv"><div class="core tbl-wrap">
      <table class="tbl">
        <thead><tr><th>Eigenschaft</th><th>LOTTERS-Bodensystem</th><th>Holz-Unterkonstruktion</th></tr></thead>
        <tbody>
          <tr><td>Wasser unter dem Belag</td><td>wird im Profil abgeleitet</td><td>bleibt stehen, Holz nimmt es auf</td></tr>
          <tr><td>Lebensdauer des Unterbaus</td><td>Jahrzehnte, formstabil</td><td>meist 10 bis 15 Jahre</td></tr>
          <tr><td>Schraubenköpfe</td><td>keine</td><td>sichtbar, rosten, lockern sich</td></tr>
          <tr><td>Belag später tauschen</td><td>einzelne Dielen oder Platten</td><td>meist nur komplett</td></tr>
          <tr><td>Ebenheit nach Jahren</td><td>Stellfüße nachjustierbar</td><td>Setzungen bleiben</td></tr>
          <tr><td>Pflege</td><td>gelegentlich reinigen</td><td>ölen, prüfen, nacharbeiten</td></tr>
        </tbody>
      </table>
    </div></div>
  </div>
</section>

<section class="band" data-nav="light" style="padding-top:0">
  <div class="wrap two">
    <div class="rv" style="display:grid;gap:22px;align-content:start"><span class="eyebrow"><i></i>Fragen zum System</span><h2 class="h2">Was Sie uns oft fragen</h2></div>
    <div class="rv">{faq([
      ('Wie hoch ist der Aufbau?', '<p>Je nach Stellfuß zwischen etwa 8 und 14 cm Belagoberkante über dem Untergrund, bei Bedarf auch höher. So lässt sich die Terrasse bündig mit der Türschwelle planen. Die Aufbauhöhe stellen Sie im Konfigurator ein.</p>'),
      ('Geht das auf meinem Balkon oder Flachdach?', '<p>Ja. Die Stellfüße verteilen die Last auf Punkte, die Abdichtung bleibt unangetastet. Mit Bautenschutzmatten unter den Füßen ist die Dachhaut zusätzlich geschützt. Das geringe Gewicht des Aluminiums hilft bei der Statik.</p>'),
      ('Kann ich später von WPC auf Stein wechseln?', '<p>Stellfüße, Rohre und Befestigung bleiben gleich. Für den Wechsel werden Hauptprofil und Randwinkel auf den neuen Belag umgestellt. Wir beraten Sie, was bei Ihrer Fläche sinnvoll ist.</p>'),
      ('Wie läuft das Wasser ab, wenn die Terrasse an der Hauswand liegt?', '<p>Die Rinnen im Profil führen das Wasser zur offenen Kante oder in einen Ablauf. Beim Aufmaß legen wir die Richtung fest. Ein leichtes Gefälle vom Haus weg ist im System eingeplant.</p>'),
      ('Muss ich die Terrasse pflegen?', '<p>WPC-Dielen gelegentlich mit Wasser und Bürste reinigen, Feinsteinzeug ist praktisch wartungsfrei. Ölen, Streichen oder Nachziehen von Schrauben entfällt.</p>'),
      ('Ist das Profil wirklich patentiert?', '<p>Ja, das LOTTERS-Profil mit Nut, Feder und Rinne ist geschützt und kommt aus der eigenen Werkstatt in Stockach am Bodensee.</p>'),
    ])}</div>
  </div>
</section>
''' + cta_band('Jetzt die eigene Fläche planen.', 'Maße, Untergrund und Belag wählen, die Terrasse in vier Perspektiven sehen und die Stückliste mit allen Bauteilen erhalten. Kostenlos und unverbindlich.')

ld = '{"@context":"https://schema.org","@type":"Product","name":"LOTTERS Bodensystem","brand":{"@type":"Brand","name":"LOTTERS"},"manufacturer":{"@type":"Organization","name":"EMB-Bodensee GmbH"},"description":"Patentiertes Aluminium-Terrassensystem mit integrierter Wasserableitung für WPC-Dielen und Feinsteinzeug. Ohne sichtbare Schrauben, auf jedem Untergrund.","material":"Aluminium","url":"https://www.lotters-terrassen.de/system.html"}'

write('system', page('system', 'Das System · LOTTERS Bodensystem', 'So funktioniert das LOTTERS-Bodensystem: patentiertes Aluminium-Profil mit Wasserableitung, höhenverstellbare Stellfüße, verdeckte Klemmtechnik. Alle Bauteile, technische Daten und Antworten auf häufige Fragen.', body, ld=ld))
