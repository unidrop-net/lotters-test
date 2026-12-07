from chrome import *

MCSS = open(os.path.join(HERE, 'muster.css'), encoding='utf-8').read()

body = hero(
    'Erst fühlen. Dann entscheiden.',
    'Ein Belag sieht auf jedem Bildschirm anders aus. Darum schicken wir Ihnen bis zu vier Muster nach Hause, dazu ein Stück LOTTERS-Profil, damit Sie Nut, Feder und Rinne selbst in der Hand halten.',
    'img/pages/musterbox.webp', 'Nahaufnahme: eine WPC-Diele wird in das LOTTERS-Profil eingelegt',
    [('index.html', 'Start'), ('musterbox.html', 'Musterbox')],
    btn('#koffer', 'Muster wählen', 'light') + btn('belaege.html', 'Alle Beläge', 'ghost'),
    eyebrow='Musterbox')

body += f'''
<section class="band" id="koffer" data-nav="light" style="background:var(--surface-2)">
  <div class="wrap muster">
    <div class="muster-copy">
      <span class="eyebrow"><i></i>Ihr Koffer</span>
      <h2 class="h2">Tippen Sie auf die Muster, die Sie sehen möchten.</h2>
      <p class="lead">Bis zu vier Beläge aus neun Farbtönen. Ein Stück LOTTERS-Profil liegt immer bei. Der Versand ist kostenlos.</p>
      <div>
        <div class="tray" id="tray" aria-label="Ihre Musterbox"></div>
        <p class="tray-note" id="trayNote" aria-live="polite">Tippen Sie auf ein Muster im Koffer.</p>
      </div>
      <div><a class="btn btn-dark" id="boxCta" href="#anfrage" aria-disabled="true">Musterbox anfordern<span class="ico">{ARROW}</span></a></div>
    </div>
    <div class="case">
      <img class="case-img" src="img/koffer.webp" alt="Aufgeklappter LOTTERS-Musterkoffer mit neun Belagmustern und einem Stück Profil im Schaumstoffeinsatz" width="1400" height="1683" loading="lazy" decoding="async">
      <div class="case-in" id="caseGrid" role="group" aria-label="Musterkoffer"></div>
    </div>
  </div>
</section>

<section class="band" data-nav="light">
  <div class="wrap">
    <div class="sec-head"><div class="stack"><span class="eyebrow"><i></i>So läuft es</span><h2 class="h2">Drei Schritte bis zum Muster auf Ihrem Tisch.</h2></div></div>
    <div class="facts" data-stagger style="grid-template-columns:repeat(3,minmax(0,1fr))">
      <div class="bezel"><div class="core fact"><b>01</b><span><strong style="color:var(--ink);display:block;margin-bottom:4px">Auswählen</strong>Tippen Sie oben im Koffer auf bis zu vier Beläge und senden Sie die Anfrage ab.</span></div></div>
      <div class="bezel"><div class="core fact"><b>02</b><span><strong style="color:var(--ink);display:block;margin-bottom:4px">Versand</strong>Wir packen die Muster und ein Stück Profil ein. Die Box geht in der Regel innerhalb weniger Werktage raus.</span></div></div>
      <div class="bezel"><div class="core fact"><b>03</b><span><strong style="color:var(--ink);display:block;margin-bottom:4px">Anfassen</strong>Legen Sie die Muster an Ihre Hauswand, in die Sonne, in den Schatten. Dann wissen Sie, was passt.</span></div></div>
    </div>
  </div>
</section>

<section class="band" id="anfrage" data-nav="light" style="padding-top:0">
  <div class="wrap two mid">
    <div class="rv" style="display:grid;gap:22px;align-content:start"><span class="eyebrow"><i></i>Anfrage</span><h2 class="h2">Wohin dürfen wir die Box schicken?</h2>
      <p class="lead">Ihre Auswahl steht rechts in der Liste. Nach dem Absenden bekommen Sie eine Bestätigung, LOTTERS meldet sich mit dem Versandtermin.</p>
      <div class="prose"><p>Sie möchten die Muster lieber vor Ort sehen? In der Ausstellung in Stockach liegen alle neun Beläge und das komplette System bereit. <a href="kontakt.html" style="text-decoration:underline;text-underline-offset:3px;color:var(--ink)">Zu den Öffnungszeiten.</a></p></div></div>
    <div class="bezel rv"><div class="core form-card">
      <div class="sheet-list" id="sheetList"><div><span>Noch keine Muster gewählt</span><span><a href="#koffer" style="text-decoration:underline">Zum Koffer</a></span></div></div>
      <form class="form" id="boxForm" data-form novalidate>
        <label>Vorname<input type="text" name="vorname" autocomplete="given-name" required></label>
        <label>Nachname<input type="text" name="name" autocomplete="family-name" required></label>
        <label class="full">Straße und Hausnummer<input type="text" name="strasse" autocomplete="street-address" required></label>
        <label>PLZ<input type="text" name="plz" inputmode="numeric" autocomplete="postal-code" required></label>
        <label>Ort<input type="text" name="ort" autocomplete="address-level2" required></label>
        <label>E-Mail<input type="email" name="email" autocomplete="email" required></label>
        <label>Telefon <span class="opt-l">(optional)</span><input type="tel" name="tel" autocomplete="tel"></label>
        <label class="full">Nachricht <span class="opt-l">(optional)</span><textarea name="note" rows="3" placeholder="Zum Beispiel: Terrasse nach Süden, etwa 25 m², bestehende Betonplatte"></textarea></label>
        <label class="chk full"><input type="checkbox" name="ds" required> <span>Ich habe die <a href="datenschutz.html">Datenschutzhinweise</a> gelesen.</span></label>
        <span class="err full" aria-live="polite"></span>
        <div class="full"><button class="btn btn-dark" type="submit" style="width:100%;justify-content:space-between">Musterbox anfordern<span class="ico">{ARROW}</span></button></div>
      </form>
      <div class="done" hidden>
        <span class="ok"><svg viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 11.5l4 4 8-9"/></svg></span>
        <h3 class="h3">Danke.</h3>
        <p style="color:var(--ink-2)">Ihre Musterbox ist angefragt. LOTTERS meldet sich mit dem Versandtermin.</p>
      </div>
    </div></div>
  </div>
</section>
''' + cta_band('Die Muster passen? Dann planen wir die Fläche.', 'Im Konfigurator sehen Sie jeden Belag an einem Haus, bei Tag und am Abend, mit Maßen und Stückliste.', primary=('konfigurator.html', 'Terrasse planen'), secondary=('system.html', 'Das System verstehen'))

js = '''<script>
addEventListener('DOMContentLoaded', function(){
  var COVERS = {"wa":"WPC Anthrazit","wl":"WPC Silbergrau","wg":"WPC Steingrau","wt":"WPC Teak","ws":"WPC Sand","sh":"Stein Hellgrau","sz":"Stein Zement","sb":"Stein Basalt","st":"Stein Travertin"};
  var SHORT = {"wa":"Anthrazit","wl":"Silbergrau","wg":"Steingrau","wt":"Teak","ws":"Sand","sh":"Hellgrau","sz":"Zement","sb":"Basalt","st":"Travertin"};
  var ORDER = ['wa','wl','wg','wt','ws','sh','sz','sb','st'];
  var HOTSPOTS = {"wa":[23.21,46.14,13.72,9.64],"wl":[38.65,46.14,13.3,9.64],"wg":[53.67,46.14,13.72,9.64],"wt":[22.18,55.65,14.36,10.37],"ws":[38.34,55.65,13.92,10.37],"sh":[54.04,56.3,14.26,9.72],"sz":[21.16,66.69,14.98,10.56],"sb":[38.03,66.69,14.54,10.56],"st":[54.45,66.69,14.98,10.56],"profil":[24.49,76.27,41.61,4.91]};
  var RM = matchMedia('(prefers-reduced-motion: reduce)').matches, $ = function(s, r){ return (r || document).querySelector(s); }, $$ = function(s, r){ return [].slice.call((r || document).querySelectorAll(s)); };
  var ic = { plus: '<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M9 3v12M3 9h12"/></svg>', x: '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M2 2l8 8M10 2l-8 8"/></svg>', ck: '<svg viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 7.5l2.6 2.6L11 4.5"/></svg>' };
  var box = [], MAX = 4, grid = $('#caseGrid'), tray = $('#tray'), url = function(id){ return 'img/muster/' + id + '.webp'; };
  ORDER.forEach(function(id, i){
    var b = document.createElement('button'); b.type = 'button'; b.className = 'smp'; b.dataset.id = id; b.setAttribute('aria-pressed', 'false');
    var h = HOTSPOTS[id]; b.style.cssText = 'left:' + h[0] + '%;top:' + h[1] + '%;width:' + h[2] + '%;height:' + h[3] + '%';
    b.setAttribute('aria-label', 'Muster ' + String(i + 1).padStart(2, '0') + ', ' + COVERS[id]);
    b.innerHTML = '<span class="tg" aria-hidden="true"><span class="mono">' + String(i + 1).padStart(2, '0') + '</span><b class="full">' + COVERS[id] + '</b><b class="short">' + SHORT[id] + '</b></span><span class="ck">' + ic.ck + '</span>';
    b.addEventListener('click', function(){ toggle(id); }); grid.appendChild(b);
  });
  (function(){ var h = HOTSPOTS.profil, p = document.createElement('div'); p.className = 'case-profil'; p.style.cssText = 'left:' + h[0] + '%;top:' + h[1] + '%;width:' + h[2] + '%;height:' + h[3] + '%'; p.innerHTML = '<span class="tg">LOTTERS-Profil<small>liegt immer bei</small></span>'; grid.appendChild(p); })();
  function render(){
    tray.innerHTML = '';
    var alu = document.createElement('div'); alu.className = 'slot alu'; alu.innerHTML = '<span>PROFIL</span>'; alu.setAttribute('aria-label', 'Stück LOTTERS-Profil, immer dabei'); tray.appendChild(alu);
    for (var i = 0; i < MAX; i++) { (function(i){ var id = box[i], s = document.createElement('div'); s.className = 'slot' + (id ? ' filled' : ''); s.dataset.slot = i;
      if (id) { s.innerHTML = '<span class="fill" style="background-image:url(' + url(id) + ')"></span><button class="rm" type="button" aria-label="' + COVERS[id] + ' entfernen">' + ic.x + '</button>'; $('.rm', s).addEventListener('click', function(){ toggle(id); }); }
      else s.innerHTML = ic.plus; tray.appendChild(s); })(i); }
    $$('.smp', grid).forEach(function(b){ b.setAttribute('aria-pressed', box.indexOf(b.dataset.id) >= 0 ? 'true' : 'false'); });
    var cta = $('#boxCta'); cta.setAttribute('aria-disabled', box.length ? 'false' : 'true'); cta.style.opacity = box.length ? '' : '.38'; cta.style.pointerEvents = box.length ? '' : 'none';
    $('#trayNote').textContent = box.length ? box.length + ' von ' + MAX + ' Belägen gewählt, dazu ein Stück Profil.' : 'Tippen Sie auf ein Muster im Koffer.';
    var list = $('#sheetList'); list.innerHTML = box.length ? box.map(function(id){ return '<div><span>Muster ' + String(ORDER.indexOf(id) + 1).padStart(2, '0') + '</span><span>' + COVERS[id] + '</span></div>'; }).join('') + '<div><span>Immer dabei</span><span>Stück LOTTERS-Profil</span></div>' : '<div><span>Noch keine Muster gewählt</span><span><a href="#koffer" style="text-decoration:underline">Zum Koffer</a></span></div>';
  }
  function fly(from, to, u, back){
    if (RM || !window.gsap || !from || !to) return Promise.resolve();
    var a = from.getBoundingClientRect(), b = to.getBoundingClientRect(), f = document.createElement('div'); f.className = 'flyer'; f.style.backgroundImage = 'url(' + u + ')';
    f.style.width = a.width + 'px'; f.style.height = a.height + 'px'; f.style.transform = 'translate(' + a.left + 'px,' + a.top + 'px)'; document.body.appendChild(f);
    return new Promise(function(res){ gsap.timeline({ onComplete: function(){ f.remove(); res(); } })
      .to(f, { x: b.left, duration: .75, ease: 'power3.inOut' }, 0).to(f, { y: b.top, duration: .75, ease: back ? 'power2.out' : 'back.in(1.1)' }, 0)
      .to(f, { width: b.width, height: b.height, rotation: back ? 0 : -6, duration: .75, ease: 'power3.inOut' }, 0); });
  }
  function toggle(id){
    var el = $('.smp[data-id="' + id + '"]'), i = box.indexOf(id);
    if (i >= 0) { var slot = $('.slot[data-slot="' + i + '"]', tray); box.splice(i, 1); render(); fly(slot, el, url(id), true); return; }
    if (box.length >= MAX) { $('#trayNote').textContent = 'Die Box ist voll. Entfernen Sie zuerst ein Muster.'; if (!RM && window.gsap) gsap.fromTo(tray, { x: -6 }, { x: 0, duration: .5, ease: 'elastic.out(1,0.35)' }); return; }
    var target = $('.slot[data-slot="' + box.length + '"]', tray); box.push(id);
    $$('.smp', grid).forEach(function(b){ b.setAttribute('aria-pressed', box.indexOf(b.dataset.id) >= 0 ? 'true' : 'false'); });
    fly(el, target, url(id)).then(function(){ render(); if (!RM && window.gsap) gsap.fromTo('.slot[data-slot="' + box.indexOf(id) + '"]', { scale: .86 }, { scale: 1, duration: .6, ease: 'back.out(2)' }); });
  }
  render();
  // Muster nacheinander einlegen, wenn der Koffer ins Bild kommt
  if (!RM && window.gsap && 'IntersectionObserver' in window) {
    gsap.set('.smp', { y: 22, opacity: 0, transition: 'none' });
    var io = new IntersectionObserver(function(es){ if (es[0].isIntersecting) { io.disconnect(); gsap.to('.smp', { y: 0, opacity: 1, duration: .9, ease: 'expo.out', stagger: { each: .055, grid: [3, 3], from: 'start' }, clearProps: 'transform,opacity,transition' }); } }, { rootMargin: '0px 0px -16% 0px' });
    io.observe($('.case'));
  }
  $('#boxForm').addEventListener('submit', function(e){ if (!box.length) { e.preventDefault(); e.stopImmediatePropagation(); $('.err', this).textContent = 'Bitte wählen Sie zuerst oben im Koffer mindestens ein Muster.'; } }, true);
});
</script>'''

head = '<style>' + MCSS + '\n.muster-copy .btn[aria-disabled="true"]{opacity:.38;pointer-events:none}</style>'

write('musterbox', page('musterbox', 'Musterbox: Beläge zum Anfassen · LOTTERS', 'Bis zu vier Beläge aus dem LOTTERS-Musterkoffer kostenlos nach Hause bestellen. Ein Stück des patentierten Profils liegt immer bei. Neun Farbtöne in WPC und Feinsteinzeug.', body, extra_head=head, extra_js=js))
