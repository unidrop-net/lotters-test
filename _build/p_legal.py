from chrome import *

def legal_hero(title, lead, slug, name):
    return hero(title, lead, '', '', [('index.html', 'Start'), (slug + '.html', name)], short=True)

# ---------- Impressum ----------
imp = legal_hero('Impressum', 'Angaben gemäß § 5 DDG und § 18 Abs. 2 MStV.', 'impressum', 'Impressum') + '''
<section class="band" data-nav="light"><div class="wrap"><div class="legal">
  <h2 style="margin-top:0">Anbieter</h2>
  <address>EMB-Bodensee GmbH<br>LOTTERS Terrassensysteme<br>Radolfzeller Straße 3a<br>78333 Stockach<br>Deutschland</address>
  <p>Telefon: <a href="tel:+4977718068325">07771 80 68 325</a><br>Mobil: <a href="tel:+491775070907">0177 50 70 907</a><br>E-Mail: <a href="mailto:info@emb-bodensee.de">info@emb-bodensee.de</a></p>
  <h2>Vertretungsberechtigter Geschäftsführer</h2>
  <p>Andreas Vogel</p>
  <h2>Registereintrag</h2>
  <p>Eintragung im Handelsregister.<br>Registergericht: Amtsgericht Freiburg i. Br.<br>Registernummer: HRB 705894</p>
  <h2>Umsatzsteuer-Identifikationsnummer</h2>
  <p>Umsatzsteuer-Identifikationsnummer gemäß § 27a Umsatzsteuergesetz: DE279492636</p>
  <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
  <p>Andreas Vogel, Radolfzeller Straße 3a, 78333 Stockach</p>
  <h2>Streitschlichtung</h2>
  <p>Die Europäische Kommission stellt eine Plattform zur Online-Streitbeilegung (OS) bereit: <a href="https://ec.europa.eu/consumers/odr/" rel="noopener" target="_blank">https://ec.europa.eu/consumers/odr/</a>. Unsere E-Mail-Adresse finden Sie oben im Impressum.</p>
  <p>Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
  <h2>Haftung für Inhalte</h2>
  <p>Als Diensteanbieter sind wir gemäß § 7 Abs. 1 DDG für eigene Inhalte auf diesen Seiten nach den allgemeinen Gesetzen verantwortlich. Nach §§ 8 bis 10 DDG sind wir als Diensteanbieter jedoch nicht verpflichtet, übermittelte oder gespeicherte fremde Informationen zu überwachen oder nach Umständen zu forschen, die auf eine rechtswidrige Tätigkeit hinweisen. Verpflichtungen zur Entfernung oder Sperrung der Nutzung von Informationen nach den allgemeinen Gesetzen bleiben hiervon unberührt. Eine diesbezügliche Haftung ist jedoch erst ab dem Zeitpunkt der Kenntnis einer konkreten Rechtsverletzung möglich. Bei Bekanntwerden von entsprechenden Rechtsverletzungen werden wir diese Inhalte umgehend entfernen.</p>
  <h2>Haftung für Links</h2>
  <p>Unser Angebot enthält Links zu externen Websites Dritter, auf deren Inhalte wir keinen Einfluss haben. Deshalb können wir für diese fremden Inhalte auch keine Gewähr übernehmen. Für die Inhalte der verlinkten Seiten ist stets der jeweilige Anbieter oder Betreiber der Seiten verantwortlich. Die verlinkten Seiten wurden zum Zeitpunkt der Verlinkung auf mögliche Rechtsverstöße überprüft. Rechtswidrige Inhalte waren zum Zeitpunkt der Verlinkung nicht erkennbar. Bei Bekanntwerden von Rechtsverletzungen werden wir derartige Links umgehend entfernen.</p>
  <h2>Urheberrecht</h2>
  <p>Die durch die Seitenbetreiber erstellten Inhalte und Werke auf diesen Seiten unterliegen dem deutschen Urheberrecht. Die Vervielfältigung, Bearbeitung, Verbreitung und jede Art der Verwertung außerhalb der Grenzen des Urheberrechtes bedürfen der schriftlichen Zustimmung des jeweiligen Autors bzw. Erstellers. Downloads und Kopien dieser Seite sind nur für den privaten, nicht kommerziellen Gebrauch gestattet.</p>
  <h2>Bildnachweis</h2>
  <p>Produktvisualisierungen, Animationen und Konfigurator-Ansichten: EMB-Bodensee GmbH. Projektfotos: EMB-Bodensee GmbH.</p>
  <h2>Gestaltung und Umsetzung</h2>
  <p><a href="https://unidrop.net" rel="noopener" target="_blank">Unidrop</a>, Weiterstadt</p>
</div></div></section>
'''

write('impressum', page('impressum', 'Impressum · LOTTERS Terrassensysteme', 'Impressum der EMB-Bodensee GmbH, LOTTERS Terrassensysteme, Radolfzeller Straße 3a, 78333 Stockach.', imp))

# ---------- Datenschutz ----------
ds = legal_hero('Datenschutzerklärung', 'Welche Daten diese Website verarbeitet, wofür und wie lange. Stand: Dezember 2026.', 'datenschutz', 'Datenschutz') + '''
<section class="band" data-nav="light"><div class="wrap"><div class="legal">
  <h2 style="margin-top:0">1. Verantwortlicher</h2>
  <address>EMB-Bodensee GmbH<br>Radolfzeller Straße 3a<br>78333 Stockach<br>Telefon: 07771 80 68 325<br>E-Mail: <a href="mailto:info@emb-bodensee.de">info@emb-bodensee.de</a></address>
  <p>Verantwortlicher im Sinne der Datenschutz-Grundverordnung (DSGVO) ist die EMB-Bodensee GmbH, vertreten durch den Geschäftsführer Andreas Vogel.</p>

  <h2>2. Das Wichtigste in Kürze</h2>
  <ul>
    <li>Diese Website setzt keine Cookies und keine Analyse- oder Werbedienste ein.</li>
    <li>Schriften, Skripte und Bilder werden von unserem eigenen Webspace geladen, nicht von Google oder anderen Drittanbietern.</li>
    <li>Personenbezogene Daten verarbeiten wir nur, wenn Sie uns über ein Formular, per E-Mail oder telefonisch kontaktieren.</li>
    <li>Der Konfigurator funktioniert ohne Anmeldung. Ihre Konfiguration liegt als Code in der Adresszeile Ihres Browsers und wird erst übertragen, wenn Sie eine Anfrage senden.</li>
  </ul>

  <h2>3. Hosting</h2>
  <p>Diese Website wird bei Vercel Inc., 440 N Barranca Ave #4133, Covina, CA 91723, USA, gehostet. Beim Aufruf einer Seite verarbeitet Vercel in unserem Auftrag technische Zugriffsdaten (IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, übertragene Datenmenge, Browsertyp und Betriebssystem). Diese Daten sind für die Auslieferung der Website technisch erforderlich und werden in Server-Logs für kurze Zeit gespeichert. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einer sicheren und schnellen Bereitstellung der Website). Mit Vercel besteht ein Vertrag zur Auftragsverarbeitung; die Übermittlung in die USA erfolgt auf Grundlage der EU-Standardvertragsklauseln sowie der Zertifizierung von Vercel nach dem EU-US Data Privacy Framework. Weitere Informationen: <a href="https://vercel.com/legal/privacy-policy" rel="noopener" target="_blank">vercel.com/legal/privacy-policy</a>.</p>

  <h2>4. Kontaktformular, Musterbox und Anfrage aus dem Konfigurator</h2>
  <p>Wenn Sie uns über das Kontaktformular, die Musterbox-Anfrage oder die Anfrage im Konfigurator schreiben, verarbeiten wir die von Ihnen eingegebenen Daten (Name, Anschrift, E-Mail-Adresse, Telefonnummer, Nachricht, Angaben zu Ihrer Terrasse sowie hochgeladene Fotos und die gewählte Konfiguration), um Ihre Anfrage zu bearbeiten, Muster zu versenden, ein Angebot zu erstellen oder einen Termin zu vereinbaren.</p>
  <p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (Durchführung vorvertraglicher Maßnahmen auf Ihre Anfrage) und, soweit es um allgemeine Anfragen geht, Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an der Beantwortung von Anfragen). Die Daten werden per E-Mail an unser Postfach übermittelt und dort sowie in unserer Kundenverwaltung gespeichert. Wir löschen sie, sobald Ihre Anfrage abschließend bearbeitet ist und keine gesetzlichen Aufbewahrungspflichten entgegenstehen; kommt ein Vertrag zustande, gelten die handels- und steuerrechtlichen Fristen von sechs bzw. zehn Jahren.</p>
  <p>Der Konfigurator kann Ihren Anfrage-Entwurf in Ihrem Browser zwischenspeichern (Local Storage), damit nichts verloren geht, wenn die Verbindung abbricht. Diese Daten verlassen Ihr Gerät nicht und können jederzeit über die Browser-Einstellungen gelöscht werden.</p>

  <h2>5. Kontakt per E-Mail oder Telefon</h2>
  <p>Schreiben Sie uns eine E-Mail oder rufen Sie an, verarbeiten wir Ihre Kontaktdaten und den Inhalt des Gesprächs zur Bearbeitung Ihres Anliegens (Art. 6 Abs. 1 lit. b und f DSGVO). E-Mails werden gelöscht, wenn der Vorgang abgeschlossen ist und keine Aufbewahrungspflicht besteht.</p>

  <h2>6. Externe Links</h2>
  <p>Die Website enthält Links zu externen Angeboten, zum Beispiel zur Routenplanung bei Google Maps. Erst wenn Sie einen solchen Link anklicken, werden Daten an den jeweiligen Anbieter übertragen; es gelten dessen Datenschutzhinweise. Auf unserer Website selbst sind keine Karten, Videos oder Schriften von Drittanbietern eingebunden.</p>

  <h2>7. Empfänger und Weitergabe</h2>
  <p>Ihre Daten geben wir nur weiter, wenn das zur Erfüllung Ihrer Anfrage nötig ist, etwa an einen Versanddienstleister für die Musterbox, oder wenn wir gesetzlich dazu verpflichtet sind. Eine Weitergabe zu Werbezwecken findet nicht statt.</p>

  <h2>8. Ihre Rechte</h2>
  <p>Sie haben gegenüber uns folgende Rechte hinsichtlich der Sie betreffenden personenbezogenen Daten:</p>
  <ul>
    <li>Recht auf Auskunft (Art. 15 DSGVO),</li>
    <li>Recht auf Berichtigung (Art. 16 DSGVO),</li>
    <li>Recht auf Löschung (Art. 17 DSGVO),</li>
    <li>Recht auf Einschränkung der Verarbeitung (Art. 18 DSGVO),</li>
    <li>Recht auf Datenübertragbarkeit (Art. 20 DSGVO),</li>
    <li>Recht auf Widerspruch gegen Verarbeitungen, die auf Art. 6 Abs. 1 lit. f DSGVO beruhen (Art. 21 DSGVO).</li>
  </ul>
  <p>Zur Ausübung Ihrer Rechte genügt eine E-Mail an <a href="mailto:info@emb-bodensee.de">info@emb-bodensee.de</a>. Sie haben zudem das Recht, sich bei einer Datenschutz-Aufsichtsbehörde zu beschweren. Zuständig für uns ist der Landesbeauftragte für den Datenschutz und die Informationsfreiheit Baden-Württemberg, Lautenschlagerstraße 20, 70173 Stuttgart, <a href="https://www.baden-wuerttemberg.datenschutz.de" rel="noopener" target="_blank">www.baden-wuerttemberg.datenschutz.de</a>.</p>

  <h2>9. Sicherheit</h2>
  <p>Die Website wird ausschließlich verschlüsselt über HTTPS ausgeliefert. Formulardaten werden verschlüsselt übertragen. Bitte beachten Sie, dass die Übertragung per E-Mail Sicherheitslücken aufweisen kann; ein lückenloser Schutz der Daten vor dem Zugriff durch Dritte ist nicht möglich.</p>

  <h2>10. Änderungen</h2>
  <p>Wir passen diese Datenschutzerklärung an, wenn sich die Website oder die Rechtslage ändert. Es gilt die jeweils hier veröffentlichte Fassung.</p>
</div></div></section>
'''

write('datenschutz', page('datenschutz', 'Datenschutzerklärung · LOTTERS Terrassensysteme', 'Datenschutzerklärung der EMB-Bodensee GmbH für lotters-terrassen.de: Hosting, Kontaktformulare, Konfigurator, Ihre Rechte. Keine Cookies, keine Drittanbieter-Dienste.', ds))
