# Einmaliger Umbau: konfigurator.html auf die Richtung „Showroom“ (Vollbild-Bühne, schwebender Container mit Reitern,
# Preisschild an der Terrasse). Liest die Fassung aus Git (HEAD), schreibt konfigurator.html.
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = subprocess.run(['git', 'show', 'HEAD:konfigurator.html'], cwd=ROOT, capture_output=True, text=True, check=True).stdout
css = open(os.path.join(HERE, 'konfig_c.css'), encoding='utf-8').read()
assert 'id="ptag"' not in s, 'HEAD ist schon umgebaut'

def rep(old, new):
    global s
    assert s.count(old) == 1, f'{s.count(old)}x: ' + old[:90]
    s = s.replace(old, new)

# ---------- CSS: alte Breakpoints raus, neuer Aufbau rein ----------
a = s.index('@media (max-width:1180px){.app{'); b = s.index('@media (max-width:520px){.form{')
s = s[:a] + css + s[b:]

# ---------- Bühne ----------
P = {  # Symbole der Perspektiven (wie in der großen Leiste)
 'ueber': '<path d="M3 15l10-9 14 4-10 9z"/><path d="M13 6v3M3 15v3l14 4v-3"/>',
 'auge': '<path d="M2 16h26M6 16l4-6h14l4 6"/><circle cx="15" cy="6" r="2"/>',
 'innen': '<path d="M2 20l9-14h8l9 14z"/><path d="M6 20l5-9M24 20l-5-9M2 6h26"/>',
 'seite': '<path d="M2 14l16-6 10 3-16 7z"/><path d="M18 8v3M28 11v3l-16 7v-3"/><path d="M18 3v5"/>'}
L = {'ueber': 'Übersicht', 'auge': 'Augenhöhe', 'innen': 'Von der Terrasse', 'seite': 'Seitlich'}
ic = lambda d: f'<svg viewBox="0 0 30 22" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true">{d}</svg>'
mbar = '<div class="mbar glass-d" id="mbar" role="toolbar" aria-label="Ansicht">' + ''.join(
    f'<button type="button" data-v="{k}" aria-label="Perspektive: {L[k]}" aria-pressed="false">{ic(P[k])}</button>' for k in P) + '<span class="div" aria-hidden="true"></span>' + \
    f'<button type="button" id="mPlan" aria-label="Draufsicht" aria-pressed="false">{ic("<rect x=\'6\' y=\'3\' width=\'18\' height=\'16\' rx=\'1.5\'/><path d=\'M6 8.3h18M6 13.6h18M15 3v16\'/>")}</button>' + \
    f'<button type="button" id="mNight" aria-label="Abendansicht" aria-pressed="false">{ic("<path d=\'M20.5 13.6A7.2 7.2 0 0 1 12.4 4a7.2 7.2 0 1 0 8.1 9.6z\'/>")}</button>' + \
    f'<button type="button" id="mXray" aria-label="Unterbau zeigen" aria-pressed="false">{ic("<path d=\'M15 3l10 4.5-10 4.5L5 7.5z\'/><path d=\'M5 11.5l10 4.5 10-4.5M5 15.5L15 20l10-4.5\'/>")}</button></div>'
rep('      <div class="loading" id="loading"><i></i></div>', '''      ''' + mbar + '''
      <div class="ptag dock" id="ptag" aria-hidden="true"><div class="ptag-card"><span class="ptag-l">Richtpreis inkl. Montage</span><strong><span id="tagNum"></span><small>€</small></strong><span class="ptag-s" id="tagSub"></span><span class="delta" id="tagDelta"></span></div><i class="ptag-line"></i><i class="ptag-dot"></i></div>
      <div class="loading" id="loading"><i></i></div>''')

# ---------- Container ----------
rep('  <div class="panel" id="panel">\n    <div class="steps">', '''  <div class="panel" id="panel">
    <div class="rail" id="rail" role="tablist" aria-label="Schritte"></div>
    <div class="steps">''')
rep('      <div class="price"><strong id="priceLbl">Preis mit dem Angebot</strong><span>nach Prüfung Ihrer Maße</span></div>', '''      <div class="pr" id="pr">
        <div class="pr-bd" id="prBd" aria-hidden="true"><div data-k="belag"><span>Belag</span><i><b></b></i><span></span></div><div data-k="system"><span>System</span><i><b></b></i><span></span></div><div data-k="extras"><span>Extras</span><i><b></b></i><span></span></div><div data-k="montage"><span>Montage</span><i><b></b></i><span></span></div></div>
        <p class="pr-note">Unverbindlicher Richtpreis. Das verbindliche Angebot folgt nach Prüfung Ihrer Maße.</p>
        <span class="sr" id="prSr" aria-live="polite"></span>
      </div>''')

# ---------- Bildausschnitt: Terrasse in der freien Fläche zentrieren ----------
rep('''    if (innerWidth < 960) { y1 += (y1 - y0) * .62; y0 -= (y1 - y0) * .04; }  // Platz für die Bedienleiste unten
    const ca = size.w / size.h, pa = META.FW / META.FH; let cw = (x1 - x0) * 1.08, ch = (y1 - y0) * 1.14;
    if (cw * pa / ch > ca) ch = cw * pa / ca; else cw = ch * ca / pa;
    cw = Math.min(1, Math.max(.42, cw)); ch = cw * pa / ca; if (ch > 1) { ch = 1; cw = ch * ca / pa; }
    const cx = clamp((x0 + x1) / 2, cw / 2, 1 - cw / 2), cy = clamp((y0 + y1) / 2 + .04, ch / 2, 1 - ch / 2);
    return [cx - cw / 2, cy - ch / 2, cw, ch];''', '''    const S = safeInsets(), fwp = Math.max(160, size.w - S.l - S.r), fhp = Math.max(160, size.h - S.t - S.b), fx = (S.l + fwp / 2) / size.w, fy = (S.t + fhp / 2) / size.h;
    const ca = size.w / size.h, pa = META.FW / META.FH; let cw = (x1 - x0) * 1.08 * size.w / fwp, ch = (y1 - y0) * 1.14 * size.h / fhp;
    if (cw * pa / ch > ca) ch = cw * pa / ca; else cw = ch * ca / pa;
    cw = Math.min(1, Math.max(S.min, cw)); ch = cw * pa / ca; if (ch > 1) { ch = 1; cw = ch * ca / pa; }
    return [clamp((x0 + x1) / 2 - cw * fx, 0, 1 - cw), clamp((y0 + y1) / 2 - ch * fy, 0, 1 - ch), cw, ch];''')

# ---------- Preisschild folgt der Terrasse ----------
rep('''  dhW.style.display = inside(hw) ? '' : 'none'; dhD.style.display = inside(hd) ? '' : 'none';
}''', '''  dhW.style.display = inside(hw) ? '' : 'none'; dhD.style.display = inside(hd) ? '' : 'none';
  const tp = P(w * .3, top, d * .42), S = safeInsets(), lim = cw - S.r, need = S.t + (innerWidth > 960 ? 110 : 64);
  const ok = c.cam !== 'innen' && state.view === 'foto' && tp.x > 50 && tp.x < lim - 30 && tp.y > need && tp.y < ch - S.b + 20;
  ptag.classList.toggle('dock', !ok); ptag.classList.toggle('flip', ok && tp.x + (innerWidth > 960 ? 320 : 150) > lim);
  if (ok) ptag.style.transform = `translate3d(${tp.x.toFixed(1)}px,${tp.y.toFixed(1)}px,0)`;
}''')

# ---------- Ansicht umschalten: kleine Leiste auf dem Handy mitführen ----------
rep('''  $('#cfgNote').textContent = v === 'plan' ? 'Draufsicht im Maßstab Ihrer Eingabe' : 'Punkte ziehen, um die Größe zu ändern';
  updateHeat();
}''', '''  $('#cfgNote').textContent = v === 'plan' ? 'Draufsicht im Maßstab Ihrer Eingabe' : 'Punkte ziehen, um die Größe zu ändern';
  updateHeat();
}
function syncBar() {  // Zustand der kompakten Leiste (Handy)
  $$('#mbar [data-v]').forEach(b => b.setAttribute('aria-pressed', b.dataset.v === state.cam ? 'true' : 'false'));
  $('#mPlan').setAttribute('aria-pressed', state.view === 'plan' ? 'true' : 'false'); $('#mNight').setAttribute('aria-pressed', state.night ? 'true' : 'false'); $('#mXray').setAttribute('aria-pressed', state.xray ? 'true' : 'false');
}''')
rep("  updateHeat(); renderPos();\n}", "  updateHeat(); renderPos(); syncBar();\n}")
rep("$$('#viewSeg [role=radio]').forEach(b => b.addEventListener('click', () => setView(b.dataset.v)));", "$$('#viewSeg [role=radio]').forEach(b => b.addEventListener('click', () => { setView(b.dataset.v); syncBar(); paintDims(); }));")
rep("if (state.view === 'plan') renderPlan(); else if (comp) comp.xray(state.xray, state.night); });", "if (state.view === 'plan') renderPlan(); else if (comp) comp.xray(state.xray, state.night); syncBar(); });")
rep("function setView(v) {\n  state.view = v; setSeg(", "function setView(v) {\n  state.view = v; syncBar(); setSeg(")

# ---------- Richtpreis ----------
rep('/* Eingaben */', r'''/* ---------------- Richtpreis ----------------
   BEISPIELWERTE. Die echten Sätze kommen aus der Preisliste von LOTTERS und ersetzen dieses Objekt vor dem Livegang. */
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
function safeInsets() {  // freie Bildfläche neben Container und Bedienelementen, in Pixeln vom Rand
  return innerWidth > 960 ? { l: 20, r: $('#panel').offsetWidth + 40, t: 110, b: 110, min: .9 } : { l: 6, r: 6, t: 118, b: 70, min: .5 };
}
const eur = v => Math.round(v).toLocaleString('de-DE'), r10 = v => Math.round(v / 10) * 10, sepH = t => t.replace(/[.,]/g, m => `<i class="sep">${m}</i>`);
const tagNum = $('#tagNum'), tagDelta = $('#tagDelta'), ptag = $('#ptag');
const prTw = { v: 0 }; let prShown = null, prBase = null, prT = 0, srT = 0, bumpAt = 0;
function updatePrice() {
  const p = priceOf(), first = prShown === null;
  $('#tagSub').textContent = `${fmt(info.area, 1)} m² · ca. ${eur(p.m2)} €/m²`;
  const max = Math.max(...Object.values(p.parts));
  $$('#prBd div').forEach(row => { const v = p.parts[row.dataset.k]; $('b', row).style.transform = `scaleX(${v ? Math.max(v / max, .03) : 0})`; $('span:last-child', row).textContent = v ? eur(r10(v)) + ' €' : '–'; });
  if (p.total === prShown) return;
  if (!first) {  // Differenz zum Preis vor der laufenden Änderung kurz einblenden
    if (prBase === null) prBase = prShown; const df = p.total - prBase; clearTimeout(prT);
    tagDelta.classList.toggle('on', df !== 0); tagDelta.textContent = `${df < 0 ? '−' : '+'} ${eur(Math.abs(df))} €`;
    prT = setTimeout(() => { prBase = null; tagDelta.classList.remove('on'); }, 1900);
    const now = performance.now(); if (!RM && now - bumpAt > 600) { bumpAt = now; gsap.fromTo('.ptag-card', { scale: 1.06 }, { scale: 1, duration: .8, ease: 'elastic.out(1,.55)', overwrite: true }); }
  }
  prShown = p.total;
  if (first || RM) { prTw.v = p.total; tagNum.innerHTML = sepH(eur(p.total)); }
  else gsap.to(prTw, { v: p.total, duration: .7, ease: 'power3.out', overwrite: true, onUpdate: () => { tagNum.innerHTML = sepH(eur(r10(prTw.v))); } });
  clearTimeout(srT); srT = setTimeout(() => { $('#prSr').textContent = `Richtpreis ${eur(p.total)} Euro inklusive Montage, etwa ${eur(p.m2)} Euro pro Quadratmeter`; }, 900);
}

/* Eingaben */''')
rep("  renderPos();\n}\nfunction updateHeat()", "  renderPos(); updatePrice();\n}\nfunction updateHeat()")

# ---------- Schritte: einer zur Zeit, Wechsel über die Reiter ----------
rep('''  $('#ctaReq').hidden = n === 6;
  if (innerWidth < 960) { const el = $(`.step[data-step="${n}"]`); setTimeout(() => el.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'start' }), 60); }
}''', '''  $('#ctaReq').hidden = n === 6;
  $$('#rail button').forEach(b => { const k = +b.dataset.n, on = k === n; b.setAttribute('aria-selected', on ? 'true' : 'false'); if (k < n) b.classList.add('done'); if (on && b.scrollIntoView && innerWidth <= 960) b.scrollIntoView({ block: 'nearest', inline: 'center', behavior: RM ? 'auto' : 'smooth' }); });
  $('.steps').scrollTop = 0;
  if (innerWidth <= 960) { const y = $('.app').getBoundingClientRect().top + scrollY; if (scrollY > y) scrollTo({ top: y, behavior: RM ? 'auto' : 'smooth' }); }
}''')
rep("$$('.step-head').forEach(h => h.addEventListener('click', () => { const st = h.closest('.step'); if (st.hasAttribute('data-open')) { st.removeAttribute('data-open'); h.setAttribute('aria-expanded', 'false'); } else openStep(+st.dataset.step); }));",
    "$$('.step-head').forEach(h => { h.tabIndex = -1; });  // Überschrift des Schritts; gewechselt wird über die Reiter")

# ---------- Aufbau ----------
rep('updateUI(); updateBom(); initCfg();', r'''/* Reiter, Werkzeuge, kompakte Leiste */
const STEP_L = ['Maße', 'Untergrund', 'Belag', 'Extras', 'Übersicht', 'Anfrage'];
$('#rail').innerHTML = STEP_L.map((t, i) => `<button type="button" role="tab" data-n="${i + 1}" aria-selected="${i ? 'false' : 'true'}" aria-label="Schritt ${i + 1}: ${t}"><b>${i + 1}</b><span class="t">${t}</span></button>`).join('');
$$('#rail button').forEach(b => b.addEventListener('click', () => openStep(+b.dataset.n)));
[['copyLink', 'Link zur Konfiguration kopieren'], ['pdfBtn', 'PDF-Vorschau'], ['resetBtn', 'Zurücksetzen']].forEach(([id, l]) => { const b = $('#' + id); b.classList.add('ic'); b.setAttribute('aria-label', l); b.title = l; });
$$('#mbar [data-v]').forEach(b => b.addEventListener('click', () => $(`#persp [data-v="${b.dataset.v}"]`).click()));
$('#mPlan').addEventListener('click', () => $(`#viewSeg [data-v="${state.view === 'plan' ? 'foto' : 'plan'}"]`).click());
$('#mNight').addEventListener('click', () => $(`#dnSeg [data-v="${state.night ? 'd' : 'n'}"]`).click());
$('#mXray').addEventListener('click', () => $('#xrayTgl').click());
$('.nav-cta').addEventListener('click', e => { e.preventDefault(); openStep(6); });
new ResizeObserver(() => document.documentElement.style.setProperty('--sh', $('#stage').offsetHeight + 'px')).observe($('#stage'));

updateUI(); updateBom(); initCfg();''')

open(os.path.join(ROOT, 'konfigurator.html'), 'w', encoding='utf-8').write(s)
print('wrote konfigurator.html', len(s))
