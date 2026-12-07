# Baut konfigurator-entwurf.html aus konfigurator.html: Vollbild-Bühne, schwebender Container, animierter Richtpreis.
# Drei Richtungen über ?r=a|b|c. Die Live-Seite konfigurator.html bleibt unverändert.
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = open(os.path.join(ROOT, 'konfigurator.html'), encoding='utf-8').read()
css = open(os.path.join(HERE, 'entwurf.css'), encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    assert s.count(old) >= 1, 'nicht gefunden: ' + old[:90]
    s = s.replace(old, new, count)

ARROW_UP = '<svg viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 8.5v-7M2 4.5l3-3 3 3"/></svg>'

# ---------- Kopf ----------
rep('<title>Terrasse planen · LOTTERS Konfigurator</title>', '<title>Entwurf · LOTTERS Konfigurator</title>\n<meta name="robots" content="noindex,nofollow">')
rep('</style>\n</head>', css + '</style>\n</head>')
rep('<body>\n', '''<body>
<script>(function(){var r=(new URLSearchParams(location.search).get('r')||'a').toLowerCase();document.body.dataset.r=/^[abc]$/.test(r)?r:'a'})()</script>
<div class="draft" role="navigation" aria-label="Entwurf wählen"><span class="lab">Entwurf</span><a data-r="a" href="?r=a"><b>A</b>Atelier</a><a data-r="b" href="?r=b"><b>B</b>Kino</a><a data-r="c" href="?r=c"><b>C</b>Showroom</a><span class="hint">Preise sind Beispielwerte</span></div>
<script>document.querySelectorAll('.draft a').forEach(function(a){if(a.dataset.r===document.body.dataset.r)a.setAttribute('aria-current','true')})</script>
''')

# ---------- Bühne: Preisschild am Objekt (Richtung C) ----------
rep('      <div class="loading" id="loading"><i></i></div>', '''      <div class="ptag dock" id="ptag" aria-hidden="true"><div class="ptag-card"><span class="ptag-l">Richtpreis inkl. Montage</span><strong><span id="tagNum"></span><small>€</small></strong><span class="ptag-s" id="tagSub"></span><span class="delta" id="tagDelta">''' + ARROW_UP + '''<span></span></span></div><i class="ptag-line"></i><i class="ptag-dot"></i></div>
      <div class="loading" id="loading"><i></i></div>''')

# ---------- Container: Kopf, Fortschritt, Reiter ----------
rep('  <div class="panel" id="panel">\n    <div class="steps">', '''  <div class="panel" id="panel">
    <div class="pn-head"><div class="t"><span class="pn-eye">Konfigurator</span><strong class="pn-title">Ihre Terrasse</strong></div><span class="pn-step" id="pnStep">Schritt 1 von 6</span></div>
    <div class="pn-prog" aria-hidden="true"><i id="pnProg"></i></div>
    <div class="rail" id="rail" role="tablist" aria-label="Schritte"></div>
    <div class="steps">''')

# ---------- Preisblock ----------
rep('      <div class="price"><strong id="priceLbl">Preis mit dem Angebot</strong><span>nach Prüfung Ihrer Maße</span></div>', '''      <div class="pr" id="pr">
        <div class="pr-top"><span>Richtpreis inkl. Montage</span><span class="mono" id="prM2"></span></div>
        <div class="pr-line"><span class="pr-num" aria-hidden="true"><span class="pr-digits" id="prDigits"></span><span class="cur">€</span></span><span class="delta" id="prDelta" aria-hidden="true">''' + ARROW_UP + '''<span></span></span><span class="sr" id="prSr" aria-live="polite"></span></div>
        <button class="pr-more" type="button" id="prMore" aria-expanded="false" aria-controls="prBd">Zusammensetzung<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 6l4 4 4-4"/></svg></button>
        <div class="pr-bdw"><div class="pr-bd" id="prBd"><div data-k="belag"><span>Belag</span><i><b></b></i><span></span></div><div data-k="system"><span>System</span><i><b></b></i><span></span></div><div data-k="extras"><span>Extras</span><i><b></b></i><span></span></div><div data-k="montage"><span>Montage</span><i><b></b></i><span></span></div></div></div>
      </div>''')

# ---------- Bildausschnitt: Terrasse in der freien Fläche neben dem Container zentrieren ----------
rep('''    const ca = size.w / size.h, pa = META.FW / META.FH; let cw = (x1 - x0) * 1.08, ch = (y1 - y0) * 1.14;
    if (cw * pa / ch > ca) ch = cw * pa / ca; else cw = ch * ca / pa;
    cw = Math.min(1, Math.max(.42, cw)); ch = cw * pa / ca; if (ch > 1) { ch = 1; cw = ch * ca / pa; }
    const cx = clamp((x0 + x1) / 2, cw / 2, 1 - cw / 2), cy = clamp((y0 + y1) / 2 + .04, ch / 2, 1 - ch / 2);
    return [cx - cw / 2, cy - ch / 2, cw, ch];''', '''    const S = safeInsets(), fwp = S ? Math.max(200, size.w - S.l - S.r) : size.w, fhp = S ? Math.max(200, size.h - S.t - S.b) : size.h;
    const fx = S ? (S.l + fwp / 2) / size.w : .5, fy = S ? (S.t + fhp / 2) / size.h : .5;
    const ca = size.w / size.h, pa = META.FW / META.FH; let cw = (x1 - x0) * 1.08 * size.w / fwp, ch = (y1 - y0) * 1.14 * size.h / fhp;
    if (cw * pa / ch > ca) ch = cw * pa / ca; else cw = ch * ca / pa;
    cw = Math.min(1, Math.max(S ? S.min : .42, cw)); ch = cw * pa / ca; if (ch > 1) { ch = 1; cw = ch * ca / pa; }
    const ox = clamp((x0 + x1) / 2 - cw * fx, 0, 1 - cw), oy = clamp((y0 + y1) / 2 + (S ? 0 : .04) - ch * fy, 0, 1 - ch);
    return [ox, oy, cw, ch];''')

# ---------- Preisschild folgt der Terrasse ----------
rep('''  dhW.style.display = inside(hw) ? '' : 'none'; dhD.style.display = inside(hd) ? '' : 'none';
}''', '''  dhW.style.display = inside(hw) ? '' : 'none'; dhD.style.display = inside(hd) ? '' : 'none';
  if (document.body.dataset.r === 'c' && innerWidth > 960) {
    const a = P(w * .3, top, d * .42), S = safeInsets(), lim = cw - (S ? S.r : 0), ok = c.cam !== 'innen' && state.view === 'foto' && a.x > 60 && a.x < lim - 40 && a.y > 190 && a.y < ch - 20;
    ptag.classList.toggle('dock', !ok); ptag.classList.toggle('flip', ok && a.x + 320 > lim);
    if (ok) ptag.style.transform = `translate3d(${a.x.toFixed(1)}px,${a.y.toFixed(1)}px,0)`;
  }
}''')
rep("$$('#viewSeg [role=radio]').forEach(b => b.addEventListener('click', () => setView(b.dataset.v)));", "$$('#viewSeg [role=radio]').forEach(b => b.addEventListener('click', () => { setView(b.dataset.v); paintDims(); }));")

# ---------- Richtpreis ----------
rep('/* Eingaben */', r'''/* ---------------- Richtpreis ----------------
   BEISPIELWERTE für den Entwurf. Die echten Sätze kommen aus der Preisliste von LOTTERS und ersetzen dieses Objekt. */
const PR = { belag: { wpc: 89, stein: 139 }, uk: { 64: 13.5, 53: 10.5 }, main: { wpc: 14, stein: 32 }, edge: { wpc: 22, stein: 30 }, winkel: 8.5, fuss: h => h <= 8 ? 5.9 : h <= 14 ? 7.4 : 9.8,
  gummiC: 48, gummiG: 29, screws: 11.5, stufe: 26, stufeMontage: 180, led: 159, matte: 2.4, montage: 36, anfahrt: 290, erde: 22 };
function priceOf() {
  const I = info, S = I.st, t = I.stone ? 'stein' : 'wpc';
  const belag = (I.area + I.stepLen * .3) * 1.05 * PR.belag[t];
  const system = S.uk * 6 * PR.uk[I.uk] + S.main * 6 * PR.main[t] + S.edge * 6 * PR.edge[t] + S.winkel * 6 * PR.winkel + I.feet * PR.fuss(state.h) + S.gummiC * PR.gummiC + S.gummiG * PR.gummiG + S.screws * PR.screws;
  const extras = S.stufen * 6 * PR.stufe + state.steps * PR.stufeMontage + S.led * PR.led + S.matten * PR.matte;
  const montage = I.area * PR.montage + PR.anfahrt + (state.ground === 'erde' ? I.area * PR.erde : 0);
  const total = Math.round((belag + system + extras + montage) / 10) * 10;
  return { parts: { belag, system, extras, montage }, total, m2: Math.round(total / I.area) };
}
function safeInsets() {  // freie Bildfläche neben dem schwebenden Container, in Pixeln vom Rand
  const r = document.body.dataset.r; if (innerWidth < 961 || !r) return null; const pw = $('#panel').offsetWidth + 40;
  return r === 'b' ? { l: pw, r: 210, t: 70, b: 110, min: .74 } : { l: 20, r: pw, t: 110, b: 110, min: .9 };
}
const WIZ = () => innerWidth > 960 && /^[bc]$/.test(document.body.dataset.r || '');
const eur = v => Math.round(v).toLocaleString('de-DE'), r10 = v => Math.round(v / 10) * 10, sepH = t => t.replace(/[.,]/g, m => `<i class="sep">${m}</i>`);
const prDigits = $('#prDigits'), prDelta = $('#prDelta'), tagNum = $('#tagNum'), tagDelta = $('#tagDelta'), ptag = $('#ptag');
const ODO = () => document.body.dataset.r === 'a' && innerWidth > 960 && !RM;
function odo(el, str) {  // jede Ziffer rollt einzeln; gezählt wird von rechts, damit Stellen ihren Platz behalten
  const chars = [...str].reverse();
  chars.forEach((ch, i) => {
    let c = el.children[i]; const isD = /\d/.test(ch), k = isD ? 'd' : 's';
    if (!c || c.dataset.k !== k) {
      const n = document.createElement('span'); n.dataset.k = k; n.className = isD ? 'od' : 'od-s';
      if (isD) n.innerHTML = '<span class="od-c">' + [...'0123456789'].map(d => `<span>${d}</span>`).join('') + '</span>'; else n.textContent = ch;
      if (c) el.replaceChild(n, c); else el.appendChild(n); c = n; if (isD) c.offsetWidth;
    }
    if (isD) { c.firstChild.style.transitionDelay = (i * 45) + 'ms'; c.firstChild.style.transform = `translateY(${-ch * 10}%)`; }
  });
  while (el.children.length > chars.length) el.lastChild.remove();
}
const prTw = { v: 0 }; let prShown = null, prBase = null, prT = 0, srT = 0, bumpAt = 0;
function setDigits(v) { const t = eur(r10(v)), o = ODO(); prDigits.classList.toggle('odo', o); if (o) odo(prDigits, t); else prDigits.innerHTML = sepH(t); }
function updatePrice() {
  const p = priceOf(), first = prShown === null;
  $('#prM2').textContent = `ca. ${eur(p.m2)} €/m²`; $('#tagSub').textContent = `${fmt(info.area, 1)} m² · ca. ${eur(p.m2)} €/m²`;
  const max = Math.max(...Object.values(p.parts));
  $$('#prBd div').forEach(row => { const v = p.parts[row.dataset.k]; $('b', row).style.transform = `scaleX(${v ? Math.max(v / max, .03) : 0})`; $('span:last-child', row).textContent = v ? eur(r10(v)) + ' €' : '–'; });
  if (p.total === prShown) return;
  if (!first) {
    if (prBase === null) prBase = prShown; const df = p.total - prBase; clearTimeout(prT);
    [prDelta, tagDelta].forEach(el => { el.classList.toggle('on', df !== 0); el.classList.toggle('down', df < 0); $('span', el).textContent = `${df < 0 ? '−' : '+'} ${eur(Math.abs(df))} €`; });
    prT = setTimeout(() => { prBase = null; prDelta.classList.remove('on'); tagDelta.classList.remove('on'); }, 1900);
    const now = performance.now(); if (!RM && now - bumpAt > 600) { bumpAt = now; gsap.fromTo('.ptag-card', { scale: 1.06 }, { scale: 1, duration: .8, ease: 'elastic.out(1,.55)', overwrite: true }); }
  }
  prShown = p.total;
  if (first || RM) { prTw.v = p.total; setDigits(p.total); tagNum.innerHTML = sepH(eur(p.total)); }
  else { if (ODO()) setDigits(p.total); gsap.to(prTw, { v: p.total, duration: .7, ease: 'power3.out', overwrite: true, onUpdate: () => { const t = sepH(eur(r10(prTw.v))); tagNum.innerHTML = t; if (!ODO()) prDigits.innerHTML = t; } }); }
  clearTimeout(srT); srT = setTimeout(() => { $('#prSr').textContent = `Richtpreis ${eur(p.total)} Euro, etwa ${eur(p.m2)} Euro pro Quadratmeter`; }, 900);
}

/* Eingaben */''')
rep("  renderPos();\n}\nfunction updateHeat()", "  renderPos(); updatePrice();\n}\nfunction updateHeat()")

# ---------- Schritte: Assistent in B und C ----------
rep("  $('#ctaReq').hidden = n === 6;", '''  $('#ctaReq').hidden = n === 6;
  const ps = $('#pnStep'); if (ps) ps.textContent = `Schritt ${n} von 6`; $('#pnProg').style.transform = `scaleX(${n / 6})`;
  $$('#rail button').forEach(b => { const k = +b.dataset.n; b.setAttribute('aria-selected', k === n ? 'true' : 'false'); if (k < n) b.classList.add('done'); });
  if (WIZ()) $('.steps').scrollTop = 0;''')
rep("if (st.hasAttribute('data-open')) { st.removeAttribute('data-open');", "if (st.hasAttribute('data-open')) { if (WIZ()) return; st.removeAttribute('data-open');")

# ---------- Aufbau der Richtung ----------
rep('updateUI(); updateBom(); initCfg();', r'''/* Entwurf: Reiter, Zurück-Knöpfe, Preis-Ticket */
const DIR = document.body.dataset.r, STEP_L = ['Maße', 'Untergrund', 'Belag', 'Extras', 'Übersicht', 'Anfrage'];
$('#rail').innerHTML = STEP_L.map((t, i) => `<button type="button" role="tab" data-n="${i + 1}" aria-selected="${i ? 'false' : 'true'}" aria-label="Schritt ${i + 1}: ${t}"><b>${i + 1}</b><span class="t">${t}</span></button>`).join('');
$$('#rail button').forEach(b => b.addEventListener('click', () => openStep(+b.dataset.n)));
$$('.step').forEach(s => { const n = +s.dataset.step; if (n < 2) return; let nx = $('.step-next', s);
  if (!nx) { nx = document.createElement('div'); nx.className = 'step-next'; $('.step-pad', s).appendChild(nx); }
  const b = document.createElement('button'); b.type = 'button'; b.className = 'back'; b.innerHTML = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M13 8H3M7 4L3 8l4 4"/></svg>Zurück'; b.addEventListener('click', () => openStep(n - 1)); nx.prepend(b); });
if (innerWidth > 960) {
  [['copyLink', 'Link zur Konfiguration kopieren'], ['pdfBtn', 'PDF-Vorschau'], ['resetBtn', 'Zurücksetzen']].forEach(([id, l]) => { const b = $('#' + id); b.classList.add('ic'); b.setAttribute('aria-label', l); b.title = l; });
  if (DIR === 'a') { const c = $('#cfgCode'); c.className = 'pn-eye'; $('.pn-head .pn-eye').replaceWith(c); $('#pnStep').replaceWith($('.sum-tools')); $('.sum-row').remove(); }
  if (DIR === 'b') $('.app').appendChild($('.summary'));
}
const prBox = $('#pr'), prMore = $('#prMore');
prMore.addEventListener('click', () => { const on = !prBox.hasAttribute('data-open'); prBox.toggleAttribute('data-open', on); prMore.setAttribute('aria-expanded', on ? 'true' : 'false'); });
if (DIR === 'b' && innerWidth > 960 && innerHeight >= 800) prMore.click();
$$('.draft a').forEach(a => a.addEventListener('click', () => { a.href = '?r=' + a.dataset.r + location.hash; }));

updateUI(); updateBom(); initCfg();''')

open(os.path.join(ROOT, 'konfigurator-entwurf.html'), 'w', encoding='utf-8').write(s)
print('wrote konfigurator-entwurf.html', len(s))
