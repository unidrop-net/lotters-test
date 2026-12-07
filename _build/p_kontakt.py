from chrome import *

body = hero(
    'Reden wir über Ihre Terrasse.',
    'Anruf, E-Mail oder ein Besuch in der Ausstellung in Stockach: Sie erreichen direkt das Team, das später auch bei Ihnen montiert.',
    'img/pages/kontakt.webp', 'Blick vom Wohnraum auf die beleuchtete Terrasse am Abend',
    [('index.html', 'Start'), ('kontakt.html', 'Kontakt')],
    btn('tel:+4977718068325', 'Anrufen: 07771 80 68 325', 'light') + btn('#nachricht', 'Nachricht schreiben', 'ghost'),
    eyebrow='Kontakt', short=True)

body += f'''
<section class="band" data-nav="light">
  <div class="wrap">
    <div class="contact" data-stagger>
      <div class="bezel ct-w"><div class="core ct"><span class="mono">Telefon</span><a class="v" id="vTel" href="tel:+4977718068325">07771 80 68 325</a><span style="font-size:14px;color:var(--ink-3)">Mobil: <a href="tel:+491775070907" style="text-decoration:underline;text-underline-offset:3px">0177 50 70 907</a></span><button type="button" data-copy="vTel">Nummer kopieren</button></div></div>
      <div class="bezel ct-w"><div class="core ct"><span class="mono">E-Mail</span><a class="v" id="vMail" href="mailto:info@emb-bodensee.de">info@emb-bodensee.de</a><span style="font-size:14px;color:var(--ink-3)">Antwort in der Regel am nächsten Werktag.</span><button type="button" data-copy="vMail">Adresse kopieren</button></div></div>
      <div class="bezel ct-w"><div class="core ct"><span class="mono">Ausstellung</span><span class="v" id="vAdr">Radolfzeller Str. 3a<br>78333 Stockach</span>
        <dl class="hours" style="margin:4px 0 0"><dt>Mo. bis Fr.</dt><dd>08:00 bis 17:00 Uhr</dd><dt>Samstag</dt><dd>08:00 bis 13:00 Uhr</dd></dl>
        <a class="btn-quiet" href="https://www.google.com/maps/dir/?api=1&destination=Radolfzeller+Stra%C3%9Fe+3a%2C+78333+Stockach" rel="noopener" target="_blank">Route planen</a></div></div>
    </div>
  </div>
</section>

<section class="band" id="nachricht" data-nav="light" style="padding-top:0">
  <div class="wrap two mid">
    <div class="rv" style="display:grid;gap:22px;align-content:start"><span class="eyebrow"><i></i>Nachricht</span><h2 class="h2">Schreiben Sie uns, was Sie vorhaben.</h2>
      <p class="lead">Ein paar Sätze zur Fläche reichen: Wo liegt sie, wie groß ist sie, was ist der Untergrund? Fotos helfen. Wenn Sie schon im Konfigurator waren, hängen Sie den Link zu Ihrer Konfiguration an.</p>
      <div class="prose"><p>Für eine Musterbox nutzen Sie am besten die <a href="musterbox.html" style="text-decoration:underline;text-underline-offset:3px;color:var(--ink)">Musterbox-Seite</a>, für ein Angebot mit Stückliste den <a href="konfigurator.html" style="text-decoration:underline;text-underline-offset:3px;color:var(--ink)">Konfigurator</a>.</p></div></div>
    <div class="bezel rv"><div class="core form-card">
      <form class="form" data-form novalidate>
        <label>Vorname<input type="text" name="vorname" autocomplete="given-name" required></label>
        <label>Nachname<input type="text" name="name" autocomplete="family-name" required></label>
        <label>E-Mail<input type="email" name="email" autocomplete="email" required></label>
        <label>Telefon <span class="opt-l">(optional)</span><input type="tel" name="tel" autocomplete="tel"></label>
        <label>PLZ<input type="text" name="plz" inputmode="numeric" autocomplete="postal-code" required></label>
        <label>Anliegen<select name="topic"><option>Beratung und Aufmaß</option><option>Angebot zu meiner Konfiguration</option><option>Musterbox</option><option>Bestehende Terrasse erweitern</option><option>Sonstiges</option></select></label>
        <label class="full">Nachricht<textarea name="msg" rows="5" required placeholder="Zum Beispiel: Terrasse 6 × 4 m an der Südseite, bestehende Betonplatte, Belag WPC, Konfiguration LT-…"></textarea></label>
        <label class="chk full"><input type="checkbox" name="ds" required> <span>Ich habe die <a href="datenschutz.html">Datenschutzhinweise</a> gelesen.</span></label>
        <span class="err full" aria-live="polite"></span>
        <div class="full"><button class="btn btn-dark" type="submit" style="width:100%;justify-content:space-between">Nachricht senden<span class="ico">{ARROW}</span></button></div>
      </form>
      <div class="done" hidden>
        <span class="ok"><svg viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 11.5l4 4 8-9"/></svg></span>
        <h3 class="h3">Danke.</h3>
        <p style="color:var(--ink-2)">Ihre Nachricht ist angekommen. LOTTERS meldet sich in der Regel am nächsten Werktag.</p>
      </div>
    </div></div>
  </div>
</section>

<section class="band on-night" data-nav="dark">
  <div class="wrap two mid">
    <div class="bezel dark rv"><div class="core" style="aspect-ratio:16/10"><img src="img/pages/terrasse-abend.webp" alt="WPC-Terrasse am Abend vor beleuchteten Fenstern" width="1280" height="720" loading="lazy" style="width:100%;height:100%;object-fit:cover"></div></div>
    <div class="rv" style="display:grid;gap:22px;align-content:start"><span class="eyebrow dark"><i></i>Vor Ort</span><h2 class="h2">Die Ausstellung in Stockach.</h2>
      <p class="lead">In der Radolfzeller Straße 3a steht das komplette System aufgebaut: Profile, Stellfüße, beide Beläge in allen neun Farbtönen. Kommen Sie vorbei, barfuß ausprobieren ausdrücklich erlaubt. Ein kurzer Anruf vorher stellt sicher, dass jemand Zeit für Sie hat.</p>
      <div style="display:flex;gap:12px;flex-wrap:wrap">{btn('tel:+4977718068325', 'Termin vereinbaren', 'light')}</div></div>
  </div>
</section>
''' + cta_band('Lieber erst selbst planen?', 'Im Konfigurator legen Sie Maße, Belag und Extras fest und sehen die Terrasse in vier Perspektiven. Die Anfrage geht mit allen Ansichten direkt an uns.', secondary=None)

ld = '{"@context":"https://schema.org","@type":"LocalBusiness","name":"LOTTERS Terrassensysteme · EMB-Bodensee GmbH","image":"https://www.lotters-terrassen.de/img/pages/ablauf.webp","telephone":"+49 7771 8068325","email":"info@emb-bodensee.de","url":"https://www.lotters-terrassen.de/kontakt.html","address":{"@type":"PostalAddress","streetAddress":"Radolfzeller Straße 3a","postalCode":"78333","addressLocality":"Stockach","addressCountry":"DE"},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"08:00","closes":"13:00"}],"areaServed":"Bodensee, Hegau, Oberschwaben"}'

write('kontakt', page('kontakt', 'Kontakt und Ausstellung in Stockach · LOTTERS', 'LOTTERS Terrassensysteme erreichen: Telefon 07771 80 68 325, info@emb-bodensee.de, Ausstellung Radolfzeller Straße 3a in Stockach am Bodensee. Öffnungszeiten, Anfahrt und Kontaktformular.', body, ld=ld))
