from chrome import *

COVERS = [
  ('wa', 'wpc', 'WPC Anthrazit', 'Dunkel, ruhig, modern. Wird in der Mittagssonne spürbar warm.', True),
  ('wl', 'wpc', 'WPC Silbergrau', 'Helles Grau mit feiner Maserung, bleibt auch im Sommer angenehm.', False),
  ('wg', 'wpc', 'WPC Steingrau', 'Mittleres Grau, passt zu Putz, Klinker und Glas.', False),
  ('wt', 'wpc', 'WPC Teak', 'Warmer Holzton ohne Vergrauen, ohne Ölen.', False),
  ('ws', 'wpc', 'WPC Sand', 'Hell und freundlich, nimmt wenig Wärme auf.', False),
  ('sh', 'stein', 'Stein Hellgrau', 'Feinsteinzeug in Betonoptik, 60 × 60 cm, kratzfest.', False),
  ('sz', 'stein', 'Stein Zement', 'Zementgrau mit leichter Struktur, unempfindlich gegen Flecken.', False),
  ('sb', 'stein', 'Stein Basalt', 'Tiefes Anthrazit in Natursteinoptik. Wird in der Sonne warm.', True),
  ('st', 'stein', 'Stein Travertin', 'Beige-heller Naturstein-Look, mediterran und zeitlos.', False),
]

def tone(id_, typ, name, text, hot):
    h = '<span class="hot">warm in der Sonne</span>' if hot else ''
    return (f'<button type="button" class="tone" data-id="{id_}" data-type="{typ}" aria-label="{name} in der großen Ansicht zeigen">'
            f'<span class="sw bezel" style="padding:4px;border-radius:1.4rem"><span class="core" style="border-radius:calc(1.4rem - 4px)"><img src="img/deck/{id_}.webp" alt="" width="1200" height="800" loading="lazy" decoding="async">{h}</span></span>'
            f'<span class="t"><b>{name}</b><span>{"WPC" if typ == "wpc" else "Feinsteinzeug"}</span></span><span class="sr">{text}</span></button>')

tones_wpc = ''.join(tone(*c) for c in COVERS if c[1] == 'wpc')
tones_stein = ''.join(tone(*c) for c in COVERS if c[1] == 'stein')

body = hero(
    'WPC oder Feinsteinzeug. Sie entscheiden.',
    'Zwei Beläge, ein System. Stellfüße, Unterkonstruktion und Befestigung sind gleich, nur Hauptprofil und Randwinkel sind auf den Belag abgestimmt. Neun Farbtöne, alle im Musterkoffer.',
    'img/pages/belaege.webp', 'Nahaufnahme einer WPC-Terrasse mit Regentropfen in der Fuge zwischen zwei Dielen',
    [('index.html', 'Start'), ('belaege.html', 'Beläge')],
    btn('musterbox.html', 'Musterbox anfordern', 'light') + btn('konfigurator.html', 'Im Konfigurator ansehen', 'ghost'),
    eyebrow='Beläge')

body += f'''
<section class="band" data-nav="light">
  <div class="wrap">
    <div class="sec-head"><div class="stack"><span class="eyebrow"><i></i>Neun Farbtöne</span><h2 class="h2">Tippen Sie sich durch die Beläge.</h2>
      <p class="lead">Jede Fläche unten ist eine gerenderte Oberfläche aus unserem Katalog. Wählen Sie einen Farbton, und die große Ansicht wechselt. Die echten Muster halten Sie mit der Musterbox in der Hand.</p></div>
      <div class="seg" role="radiogroup" aria-label="Belagart" id="typeSeg" style="--n:2"><span class="thumb" aria-hidden="true"></span><button type="button" role="radio" aria-checked="true" data-t="wpc">WPC-Dielen</button><button type="button" role="radio" aria-checked="false" data-t="stein">Feinsteinzeug</button></div>
    </div>
    <div class="big rv" id="big"><div class="layer" id="bigL1"></div><div class="layer" id="bigL2" style="opacity:0"></div><div class="tag" aria-hidden="true"><span class="mono" id="bigNo">Muster 01</span><strong id="bigName">WPC Anthrazit</strong></div></div>
    <p class="mono rv" id="bigText" style="margin:16px 4px 0;color:var(--ink-3)" aria-live="polite">Dunkel, ruhig, modern. Wird in der Mittagssonne spürbar warm.</p>
    <div class="tones" id="tonesWpc" data-stagger style="margin-top:40px">{tones_wpc}</div>
    <div class="tones" id="tonesStein" data-stagger style="margin-top:40px" hidden>{tones_stein}</div>
  </div>
</section>

<section class="band" data-nav="light" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><div class="stack"><span class="eyebrow"><i></i>Im Vergleich</span><h2 class="h2">Was passt zu Ihnen?</h2></div></div>
    <div class="cmp" data-stagger>
      <article class="bezel"><div class="core">
        <div class="pic"><img src="img/lotters-wpc.webp" alt="Großzügige WPC-Terrasse mit Glasgeländer, ein LOTTERS-Projekt" width="1500" height="1125" loading="lazy"></div>
        <h3 class="h3">WPC-Dielen</h3>
        <p style="color:var(--ink-2)">Die Optik von Echtholz ohne dessen Nachteile: splitterfrei, formstabil und ganzjährig angenehm auf nackten Füßen. Die Dielen liegen im Klicksystem auf dem LOTTERS-Profil. Ideal für moderne Häuser mit viel Sonne.</p>
        <dl><dt>Oberfläche</dt><dd>Holzstruktur, fünf Farbtöne</dd><dt>Barfuß</dt><dd>angenehm, helle Töne bleiben kühler</dd><dt>Pflege</dt><dd>gelegentlich mit Wasser reinigen</dd><dt>Hauptprofil</dt><dd>Stange WPC</dd><dt>Randwinkel</dt><dd>40 × 30 mm, RAL 7016 oder Alu</dd></dl>
      </div></article>
      <article class="bezel"><div class="core">
        <div class="pic"><img src="img/lotters-pool.webp" alt="Terrasse aus hellgrauem Feinsteinzeug am Pool, ein LOTTERS-Projekt" width="1080" height="1440" loading="lazy" style="object-position:50% 62%"></div>
        <h3 class="h3">Feinsteinzeug-Platten</h3>
        <p style="color:var(--ink-2)">Natursteinoptik, besonders kratzfest, farbecht und praktisch wartungsfrei über Jahrzehnte. Die Platten liegen auf Gummi-Entkopplung im Rahmen und lassen sich einzeln entnehmen, etwa für eine Leitung darunter.</p>
        <dl><dt>Oberfläche</dt><dd>Stein- und Betonoptik, 60 × 60 cm, vier Farbtöne</dd><dt>Barfuß</dt><dd>glatt und rutschhemmend, dunkle Töne werden warm</dd><dt>Pflege</dt><dd>minimal, fleckenunempfindlich</dd><dt>Hauptprofil</dt><dd>Stange Stein, 89 mm hoch</dd><dt>Randwinkel</dt><dd>40 × 20 mm, RAL 7016 oder Alu</dd></dl>
      </div></article>
    </div>
  </div>
</section>

<section class="band on-night" data-nav="dark">
  <div class="wrap two">
    <div class="rv" style="display:grid;gap:22px;align-content:start"><span class="eyebrow dark"><i></i>Gut zu wissen</span><h2 class="h2">Hell oder dunkel? Eine Frage der Sonne.</h2>
      <p class="lead">Dunkle Beläge wie Anthrazit und Basalt sehen auf dem Bild am edelsten aus und werden in der Mittagssonne spürbar wärmer als helle. Liegt Ihre Terrasse nach Süden und wird barfuß genutzt, lohnt ein Blick auf Silbergrau, Sand oder Hellgrau. Der Konfigurator zeigt Ihnen jeden Ton bei Tag und am Abend.</p>
      <div class="actions" style="display:flex;gap:12px;flex-wrap:wrap">{btn('konfigurator.html', 'Farbtöne am Haus ansehen', 'light')}</div></div>
    <div class="bezel dark rv"><div class="core" style="aspect-ratio:16/10;position:relative"><img src="img/pages/terrasse-abend.webp" alt="WPC-Terrasse am Abend, der Belag spiegelt das Licht aus dem Haus" width="1280" height="720" loading="lazy" style="width:100%;height:100%;object-fit:cover"></div></div>
  </div>
</section>

<section class="band" data-nav="light">
  <div class="wrap two">
    <div class="rv" style="display:grid;gap:22px;align-content:start"><span class="eyebrow"><i></i>Fragen zu den Belägen</span><h2 class="h2">Was Sie uns oft fragen</h2></div>
    <div class="rv">{faq([
      ('Vergraut WPC mit der Zeit?', '<p>Die Dielen hellen in den ersten Wochen minimal auf und bleiben dann farbstabil. Ein Vergrauen wie bei Holz gibt es nicht, ölen oder streichen entfällt.</p>'),
      ('Wie rutschfest ist Feinsteinzeug bei Nässe?', '<p>Die Platten haben eine rutschhemmende Oberfläche für den Außenbereich. Durch die Wasserableitung im Profil bleibt zudem kein Wasser auf der Fläche stehen.</p>'),
      ('Kann ich beide Beläge auf einer Terrasse kombinieren?', '<p>Ja, zum Beispiel eine Stufe oder ein Streifen in Stein neben WPC. Beim Aufmaß legen wir fest, wo das Hauptprofil wechselt.</p>'),
      ('Welche Farbe hat der Rand?', '<p>Der Randwinkel kommt in Anthrazit RAL 7016 oder in Aluminium natur. Beides sehen Sie im Konfigurator unter „Rand &amp; Extras“.</p>'),
      ('Bekomme ich die Muster nach Hause?', '<p>Ja. Wählen Sie in der <a href="musterbox.html" style="text-decoration:underline;text-underline-offset:3px">Musterbox</a> bis zu vier Beläge, ein Stück LOTTERS-Profil liegt immer bei.</p>'),
    ])}</div>
  </div>
</section>
''' + cta_band('Erst fühlen, dann entscheiden.', 'Bis zu vier Beläge aus dem Koffer wählen. Wir schicken Ihnen die Muster und ein Stück Profil nach Hause.', primary=('musterbox.html', 'Musterbox anfordern'), secondary=('konfigurator.html', 'Terrasse planen'))

js = '''<script>
addEventListener('DOMContentLoaded', function(){
  var C = %s;
  var byId = {}; C.forEach(function(c){ byId[c[0]] = c; });
  var L1 = document.getElementById('bigL1'), L2 = document.getElementById('bigL2'), cur = 1, RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function show(id, instant){
    var c = byId[id], next = cur === 1 ? L2 : L1, old = cur === 1 ? L1 : L2;
    next.style.backgroundImage = 'url(img/deck/' + id + '.webp)';
    if (instant || RM || !window.gsap) { next.style.opacity = 1; old.style.opacity = 0; }
    else { gsap.fromTo(next, { opacity: 0 }, { opacity: 1, duration: .9, ease: 'expo.out' }); gsap.to(old, { opacity: 0, duration: .6 }); }
    cur = cur === 1 ? 2 : 1;
    document.getElementById('bigName').textContent = c[2];
    document.getElementById('bigNo').textContent = 'Muster ' + String(C.indexOf(c) + 1).padStart(2, '0');
    document.getElementById('bigText').textContent = c[3];
    document.querySelectorAll('.tone').forEach(function(b){ b.setAttribute('aria-pressed', b.dataset.id === id ? 'true' : 'false'); });
  }
  document.querySelectorAll('.tone').forEach(function(b){ b.addEventListener('click', function(){ show(b.dataset.id); document.getElementById('big').scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'nearest' }); }); });
  var seg = document.getElementById('typeSeg'), W = document.getElementById('tonesWpc'), S = document.getElementById('tonesStein');
  seg.querySelectorAll('[role=radio]').forEach(function(b, i){ b.addEventListener('click', function(){
    seg.style.setProperty('--i', i); seg.querySelectorAll('[role=radio]').forEach(function(x, j){ x.setAttribute('aria-checked', i === j ? 'true' : 'false'); });
    W.hidden = i !== 0; S.hidden = i !== 1; (i === 0 ? W : S).querySelectorAll('.rv').forEach(function(e){ e.classList.add('in'); });
    show(i === 0 ? 'wa' : 'sh');
  }); });
  show('wa', true);
});
</script>''' % str([[c[0], c[1], c[2], c[3]] for c in COVERS]).replace("'", '"')

head = '<style>.tone[aria-pressed="true"] .sw{box-shadow:0 0 0 2px #fff,0 0 0 4px var(--ink)}.tone[aria-pressed="true"] .t b::after{content:" ·";color:var(--accent)}</style>'

write('belaege', page('belaege', 'Beläge: WPC-Dielen und Feinsteinzeug · LOTTERS', 'Neun Farbtöne auf einem System: fünf WPC-Dielen und vier Feinsteinzeug-Platten für das LOTTERS-Bodensystem. Vergleich, Pflege, Barfuß-Gefühl und Muster für zu Hause.', body, extra_head=head, extra_js=js))
