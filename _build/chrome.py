# Gemeinsamer Rahmen aller Unterseiten (Kopf, Navigation, Fuß). Seiteninhalte liegen in pages/*.py
import os, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LOGO = open(os.path.join(HERE, 'logo.html'), encoding='utf-8').read()

NAV = [('system.html', 'System'), ('belaege.html', 'Beläge'), ('musterbox.html', 'Musterbox'),
       ('konfigurator.html', 'Konfigurator'), ('ablauf.html', 'Ablauf'), ('kontakt.html', 'Kontakt')]

ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
REPLAY = '<span class="replay" aria-hidden="true"><svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"><path d="M10 6a4 4 0 1 1-1.2-2.9"/><path d="M9 1v2.5H6.5"/></svg>Noch einmal</span>'
CHECK = '<span class="ok"><svg viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 7.5l2.6 2.6L11 4.5"/></svg></span>'

def btn(href, label, kind='dark', extra=''):
    return f'<a class="btn btn-{kind}{(" " + extra) if extra else ""}" href="{href}">{label}<span class="ico">{ARROW}</span></a>'

def clip(src, poster, label, cap=''):
    c = f'<span class="cap">{cap}</span>' if cap else ''
    return (f'<div class="media bezel"><div class="core clip" data-clip tabindex="0" role="img" aria-label="{html.escape(label)}">'
            f'<video muted playsinline preload="metadata" poster="{poster}" src="{src}" disablepictureinpicture aria-hidden="true" tabindex="-1"></video>{REPLAY}{c}</div></div>')

def pic(src, alt, w, h, cap='', cls=''):
    c = f'<span class="cap">{cap}</span>' if cap else ''
    return f'<div class="media bezel {cls}"><div class="core"><img src="{src}" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">{c}</div></div>'

def hero(title, lead, img, alt, crumbs, actions='', short=False, eyebrow=''):
    cr = ''.join(f'<a href="{h}">{t}</a><i></i>' for h, t in crumbs[:-1]) + f'<span aria-current="page">{crumbs[-1][1]}</span>'
    eb = f'<span class="eyebrow dark"><i></i>{eyebrow}</span>' if eyebrow else ''
    im = f'<img class="bg" src="{img}" alt="{html.escape(alt)}" width="1280" height="720" fetchpriority="high" decoding="async">' if img else ''
    ac = f'<div class="actions">{actions}</div>' if actions else ''
    return (f'<section class="phero{" short" if short else ""}" data-nav="dark">{im}<div class="shade"></div>'
            f'<div class="wrap"><nav class="crumbs" aria-label="Sie sind hier">{cr}</nav>{eb}<h1 class="h1">{title}</h1>'
            f'<p class="lead">{lead}</p>{ac}</div></section>')

def cta_band(title, text, primary=('konfigurator.html', 'Terrasse planen'), secondary=('kontakt.html', 'Kontakt aufnehmen')):
    sec = btn(secondary[0], secondary[1], 'ghost') if secondary else ''
    return (f'<section class="band tight" data-nav="light"><div class="wrap"><div class="cta-band rv"><div><h2 class="h2">{title}</h2><p>{text}</p></div>'
            f'<div class="acts">{btn(primary[0], primary[1], "light")}{sec}</div></div></div></section>')

def faq(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in items) + '</div>'

def page(slug, title, desc, body, extra_head='', extra_js='', tone='dark', ld=None):
    cur = slug + '.html'
    links = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a>' for h, t in NAV)
    mlinks = ''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    ldj = f'<script type="application/ld+json">{ld}</script>' if ld else ''
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0B0E13">
<title>{title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="https://www.lotters-terrassen.de/{cur}">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="https://www.lotters-terrassen.de/{cur}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230B0E13'/%3E%3Cpath d='M7 10h18M7 16h18M7 22h18' stroke='%23F3F2EE' stroke-width='2.4'/%3E%3C/svg%3E">
<link rel="preload" href="fonts/schibsted-grotesk-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
{ldj}{extra_head}
</head>
<body>
{LOGO}
<a class="skip" href="#inhalt">Zum Inhalt springen</a>

<header class="nav" id="nav" data-tone="{tone}" data-tone-default="light">
  <div class="pill">
    <a class="brand" href="index.html" aria-label="LOTTERS, zur Startseite"><svg class="logo" viewBox="4 0 722 162" aria-hidden="true"><use href="#lotters-wm"/></svg></a>
    <nav class="nav-links" aria-label="Hauptnavigation">{links}</nav>
    <a class="btn nav-cta" href="konfigurator.html"><span class="t">Terrasse planen</span><span class="ico">{ARROW}</span></a>
    <button class="burger" id="burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Menü öffnen"><span></span><span></span></button>
  </div>
</header>
<div class="menu" id="menu" hidden>
  {mlinks}
  <div class="menu-foot"><span>LOTTERS · Stockach am Bodensee</span><a href="tel:+4977718068325">07771 80 68 325</a></div>
</div>

<main id="inhalt">
{body}
</main>

<footer class="foot" data-nav="dark">
  <div class="wrap foot-grid">
    <div class="fg"><span class="fg-h">LOTTERS</span><a href="system.html">Das System</a><a href="belaege.html">Beläge</a><a href="musterbox.html">Musterbox</a><a href="konfigurator.html">Konfigurator</a><a href="ablauf.html">Ablauf</a></div>
    <div class="fg"><span class="fg-h">Kontakt</span><a href="tel:+4977718068325">07771 80 68 325</a><a href="mailto:info@emb-bodensee.de">info@emb-bodensee.de</a><span>Radolfzeller Str. 3a<br>78333 Stockach</span></div>
    <div class="fg"><span class="fg-h">Rechtliches</span><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a></div>
  </div>
  <div class="wrap foot-row"><span>© EMB-Bodensee GmbH · LOTTERS Terrassensysteme</span><span>Stockach am Bodensee</span></div>
  <svg class="mark" viewBox="4 0 722 162" aria-hidden="true"><use href="#lotters-wm"/></svg>
</footer>
<div class="toast glass-l" id="toast" role="status" aria-live="polite"></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js" defer></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js" defer></script>
<script src="assets/site.js" defer></script>
{extra_js}
</body>
</html>
'''

def write(slug, content):
    with open(os.path.join(ROOT, slug + '.html'), 'w', encoding='utf-8') as f:
        f.write(content)
    print('wrote', slug + '.html', len(content))
