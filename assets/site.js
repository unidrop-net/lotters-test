/* LOTTERS — gemeinsames Verhalten der Unterseiten: Navigation, Menü, Einblendungen, Clips, Formulare */
(function () {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const gsap = window.gsap, ST = window.ScrollTrigger;
  if (gsap && ST) gsap.registerPlugin(ST);

  /* ---- Toast ---- */
  const toastEl = $('#toast'); let toastT;
  function toast(msg) { if (!toastEl) return; toastEl.textContent = msg; toastEl.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => toastEl.classList.remove('on'), 2200); }
  function copyText(txt, okMsg) {
    const done = () => toast(okMsg);
    const fb = () => { const t = document.createElement('textarea'); t.value = txt; t.style.position = 'fixed'; t.style.opacity = '0'; document.body.appendChild(t); t.select(); try { document.execCommand('copy'); done(); } catch (e) { toast('Bitte manuell kopieren: ' + txt); } t.remove(); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, fb); else fb();
  }
  $$('[data-copy]').forEach(b => b.addEventListener('click', () => copyText($('#' + b.dataset.copy).textContent.trim(), 'Kopiert')));

  /* ---- Menü ---- */
  const burger = $('#burger'), menu = $('#menu'), nav = $('#nav');
  function setMenu(open) {
    if (!burger || !menu) return;
    burger.setAttribute('aria-expanded', open ? 'true' : 'false'); burger.setAttribute('aria-label', open ? 'Menü schließen' : 'Menü öffnen');
    if (open) { menu.hidden = false; nav.dataset.tone = 'dark'; if (!RM && gsap) gsap.fromTo($$('a', menu), { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: .7, stagger: .05, ease: 'expo.out' }); }
    else { menu.hidden = true; tone(); }
  }
  if (burger) { burger.addEventListener('click', () => setMenu(menu.hidden)); $$('a', menu).forEach(a => a.addEventListener('click', () => setMenu(false))); }
  addEventListener('keydown', e => { if (e.key === 'Escape' && menu && !menu.hidden) setMenu(false); });

  /* ---- Nav-Ton: folgt dem Abschnitt unter der Leiste ---- */
  const secs = $$('[data-nav]');
  function tone() {
    if (!nav || (menu && !menu.hidden)) return;
    const y = 40; let t = nav.dataset.toneDefault || 'light';
    for (const s of secs) { const r = s.getBoundingClientRect(); if (r.top <= y && r.bottom > y) { t = s.dataset.nav; break; } }
    nav.dataset.tone = t;
  }
  let lastY = scrollY;
  addEventListener('scroll', () => {
    tone();
    const y = scrollY, dy = y - lastY; if (Math.abs(dy) < 8) return;
    if (nav) nav.classList.toggle('hid', dy > 0 && y > innerHeight * .5 && (!menu || menu.hidden)); lastY = y;
  }, { passive: true });
  tone();

  /* ---- Einblendungen ---- */
  if (!RM && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -8% 0px' });
    $$('.rv').forEach(el => io.observe(el));
    // Gruppen: Kinder nacheinander
    $$('[data-stagger]').forEach(g => {
      const kids = [...g.children]; kids.forEach((k, i) => { k.classList.add('rv'); k.style.transitionDelay = (i * .08) + 's'; });
      const o = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { kids.forEach(k => k.classList.add('in')); o.disconnect(); } }), { rootMargin: '0px 0px -8% 0px' });
      o.observe(g);
    });
  } else { $$('.rv').forEach(el => el.classList.add('in')); $$('[data-stagger] > *').forEach(el => el.classList.add('in')); }

  // Überschriften Zeile für Zeile aus der Maske (wie auf der Startseite)
  if (!RM && gsap && ST) {
    const splitLines = el => {
      if (el.dataset.split) return null; const html = el.innerHTML;
      el.innerHTML = el.textContent.trim().split(/\s+/).map(w => `<span style="display:inline-block">${w}</span>`).join(' ');
      const lines = []; let top = null; $$('span', el).forEach(sp => { const t = sp.offsetTop; if (top === null || Math.abs(t - top) > 4) { lines.push([]); top = t; } lines[lines.length - 1].push(sp.textContent); });
      el.innerHTML = lines.map(l => `<span class="sl"><span>${l.join(' ')}</span></span>`).join(''); el.dataset.split = '1';
      return { inner: $$('.sl>span', el), revert() { el.innerHTML = html; delete el.dataset.split; } };
    };
    const reveal = (el, delay = 0) => { const sp = splitLines(el); if (sp) gsap.from(sp.inner, { yPercent: 110, duration: 1.15, ease: 'expo.out', stagger: .1, delay, onComplete: sp.revert }); };
    const hero = $('.phero');
    if (hero) {
      const h = $('.h1', hero), rest = $$('.wrap > *', hero).filter(e => e !== h);
      gsap.set(rest, { y: 18, opacity: 0 });
      const go = () => { reveal(h, .1); gsap.to(rest, { y: 0, opacity: 1, duration: 1, ease: 'expo.out', stagger: .08, delay: .35, clearProps: 'transform' }); };
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(go); else go();
    }
    $$('main .h2').forEach(h => { if (h.closest('.phero')) return; ST.create({ trigger: h, start: 'top 88%', once: true, onEnter: () => reveal(h) }); });
    addEventListener('load', () => ST.refresh());
  }

  /* ---- Clips: einmal abspielen, Endbild bleibt, Klick spielt erneut ---- */
  $$('[data-clip]').forEach(box => {
    const v = box.querySelector('video'); if (!v) return;
    const play = () => { if (RM) return; box.classList.remove('ended'); try { v.currentTime = 0; } catch (e) {} const p = v.play(); if (p && p.catch) p.catch(() => box.classList.add('ended')); };
    v.addEventListener('ended', () => box.classList.add('ended'));
    box.addEventListener('click', play);
    box.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); play(); } });
    if (RM) { box.classList.add('ended'); return; }
    if ('IntersectionObserver' in window) { const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { io.disconnect(); play(); } }), { threshold: .5 }); io.observe(box); } else play();
  });

  /* ---- Formulare: Prüfung im Browser, Versand folgt mit der Postfach-Anbindung ---- */
  $$('form[data-form]').forEach(f => {
    const err = $('.err', f), done = $('.done', f.parentElement);
    const need = (sel, test, msg) => { const el = $(sel, f); if (!el) return true; if (!test(el.value.trim(), el)) { err.textContent = msg; el.focus(); return false; } return true; };
    f.addEventListener('submit', e => {
      e.preventDefault(); err.textContent = '';
      if (!need('[name=name]', v => v.length > 1, 'Bitte geben Sie Ihren Namen ein.')) return;
      if (!need('[name=email]', v => /^\S+@\S+\.\S+$/.test(v), 'Bitte prüfen Sie die E-Mail-Adresse, etwa name@beispiel.de.')) return;
      if (!need('[name=plz]', v => /^\d{5}$/.test(v), 'Die Postleitzahl hat fünf Ziffern.')) return;
      if (!need('[name=msg]', v => v.length > 4, 'Bitte schreiben Sie uns kurz, worum es geht.')) return;
      if (!need('[name=ds]', (v, el) => el.checked, 'Bitte bestätigen Sie den Hinweis zum Datenschutz.')) return;
      f.hidden = true; if (done) { done.hidden = false; const n = $('[name=name]', f).value.trim().split(' ')[0]; const t = $('.h3', done); if (t) t.textContent = `Danke, ${n}.`; done.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'center' }); }
    });
  });

  window.LOTTERS = { toast, copyText };
})();
