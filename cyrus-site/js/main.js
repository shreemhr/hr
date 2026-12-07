/* Cyrus Steakhouse & Bar — vanilla JS, no dependencies */

// Contact form: paste your form service URL (Formspree, Getform, Netlify, your own API...).
// Leave empty to run the form in demo mode (validates, shows success, sends nothing).
const FORM_ENDPOINT = '';

(() => {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* loader */
  const done = () => document.body.classList.add('loaded');
  addEventListener('load', () => setTimeout(done, 350));
  setTimeout(done, 2500);
  const yr = $('#year'); if (yr) yr.textContent = new Date().getFullYear();

  /* nav + progress + back to top + parallax (single rAF scroll handler) */
  const nav = $('#nav'), bar = $('.progress'), top = $('#toTop');
  const par = $$('[data-speed]');
  let ticking = false;
  const onScroll = () => {
    const y = scrollY, h = document.documentElement.scrollHeight - innerHeight;
    nav.classList.toggle('stuck', y > 60);
    bar.style.width = (h > 0 ? y / h * 100 : 0) + '%';
    top.classList.toggle('show', y > 700);
    if (!reduce) par.forEach(el => {
      const r = el.parentElement.getBoundingClientRect();
      if (r.bottom < -200 || r.top > innerHeight + 200) return;
      const sp = parseFloat(el.dataset.speed);
      const o = (r.top + r.height / 2 - innerHeight / 2) * sp;
      el.style.transform = `translate3d(0,${(-o).toFixed(1)}px,0)`;
    });
    ticking = false;
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', onScroll);
  onScroll();
  top.addEventListener('click', e => { e.preventDefault(); scrollTo({ top: 0, behavior: 'smooth' }); });

  /* mobile menu */
  const burger = $('#burger'), menu = $('#menu');
  const setMenu = open => {
    menu.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', open);
    document.body.style.overflow = open ? 'hidden' : '';
  };
  burger.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
  $$('a', menu).forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });

  /* reveal on scroll (staggered inside lists) */
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    const el = e.target;
    const d = el.dataset.delay || (el.classList.contains('mi') ? (($$('.mi', el.parentElement).indexOf(el) % 8) * 60) : 0);
    setTimeout(() => el.classList.add('in'), d);
    io.unobserve(el);
  }), { threshold: .12, rootMargin: '0px 0px -40px 0px' });
  $$('.reveal,.reveal-img').forEach(el => io.observe(el));

  /* home menu tabs */
  const tabs = $$('.tab');
  tabs.forEach(t => t.addEventListener('click', () => {
    const k = t.dataset.tab;
    tabs.forEach(x => { x.classList.toggle('is-active', x === t); x.setAttribute('aria-selected', x === t); });
    $$('.panel').forEach(p => p.classList.toggle('is-active', p.id === 'p-' + k));
    $$('.tab-img').forEach(i => i.classList.toggle('is-active', i.dataset.for === k));
    $$('.panel.is-active .mi').forEach(m => m.classList.add('in'));
  }));

  /* venum slider — centered, drag/swipe, autoplay */
  const vs = $('#vslider');
  if (vs) {
    const track = $('.vtrack', vs), slides = $$('.slide', vs);
    const cur = $('#vcur'), prog = $('#vprog'); let i = 0, timer, startX = 0, dx = 0, drag = false;
    const DUR = 5500;
    const place = () => {
      const s = slides[i], w = vs.clientWidth;
      const x = w / 2 - (s.offsetLeft + s.offsetWidth / 2);
      track.style.transform = `translate3d(${x + dx}px,0,0)`;
    };
    const go = n => {
      i = (n + slides.length) % slides.length;
      slides.forEach((s, k) => s.classList.toggle('on', k === i));
      cur.textContent = String(i + 1).padStart(2, '0');
      place(); restart();
    };
    const restart = () => {
      clearInterval(timer);
      prog.style.transition = 'none'; prog.style.width = '0';
      void prog.offsetWidth;
      if (reduce) return;
      prog.style.transition = `width ${DUR}ms linear`; prog.style.width = '100%';
      timer = setInterval(() => go(i + 1), DUR);
    };
    $('#vnext').onclick = () => go(i + 1);
    $('#vprev').onclick = () => go(i - 1);
    slides.forEach((s, k) => s.addEventListener('click', () => { if (Math.abs(dx) < 6) go(k); }));
    track.addEventListener('pointerdown', e => { drag = true; startX = e.clientX; dx = 0; track.classList.add('drag'); track.setPointerCapture(e.pointerId); });
    track.addEventListener('pointermove', e => { if (!drag) return; dx = e.clientX - startX; place(); });
    const end = () => {
      if (!drag) return; drag = false; track.classList.remove('drag');
      const d = dx; dx = 0;
      if (d < -60) go(i + 1); else if (d > 60) go(i - 1); else { place(); }
      setTimeout(() => dx = 0, 0);
    };
    track.addEventListener('pointerup', end); track.addEventListener('pointercancel', end);
    vs.addEventListener('mouseenter', () => { clearInterval(timer); prog.style.transition = 'none'; });
    vs.addEventListener('mouseleave', restart);
    addEventListener('resize', place);
    addEventListener('load', place);
    go(0);
  }

  /* menu page scrollspy */
  const spy = $$('[data-spy]');
  if (spy.length) {
    const map = new Map(spy.map(a => [a.dataset.spy, a]));
    const so = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      spy.forEach(a => a.classList.remove('on'));
      const a = map.get(e.target.id); a.classList.add('on');
      const sc = a.parentElement; sc.scrollTo({ left: a.offsetLeft - sc.clientWidth / 2 + a.clientWidth / 2, behavior: 'smooth' });
    }), { rootMargin: '-35% 0px -60% 0px' });
    $$('.mcat').forEach(s => so.observe(s));
  }

  /* gallery: filter + lightbox */
  const mas = $('#masonry');
  if (mas) {
    const items = $$('.g-item', mas);
    $$('.fbtn').forEach(b => b.addEventListener('click', () => {
      $$('.fbtn').forEach(x => x.classList.toggle('is-active', x === b));
      items.forEach(it => it.classList.toggle('hide', b.dataset.f !== 'all' && it.dataset.cat !== b.dataset.f));
    }));
    const lb = $('#lb'), img = $('#lbi'), cap = $('#lbc'); let idx = 0;
    const vis = () => items.filter(it => !it.classList.contains('hide'));
    const show = n => {
      const v = vis(); idx = (n + v.length) % v.length;
      img.src = v[idx].href; img.alt = cap.textContent = v[idx].dataset.alt;
      img.style.animation = 'none'; void img.offsetWidth; img.style.animation = '';
    };
    const open = it => { lb.hidden = false; show(vis().indexOf(it)); requestAnimationFrame(() => lb.classList.add('open')); document.body.style.overflow = 'hidden'; };
    const close = () => { lb.classList.remove('open'); setTimeout(() => lb.hidden = true, 300); document.body.style.overflow = ''; };
    items.forEach(it => it.addEventListener('click', e => { e.preventDefault(); open(it); }));
    $('#lbx').onclick = close; $('#lbn').onclick = () => show(idx + 1); $('#lbp').onclick = () => show(idx - 1);
    lb.addEventListener('click', e => { if (e.target === lb) close(); });
    addEventListener('keydown', e => {
      if (lb.hidden) return;
      if (e.key === 'Escape') close(); if (e.key === 'ArrowRight') show(idx + 1); if (e.key === 'ArrowLeft') show(idx - 1);
    });
    let tx = 0;
    lb.addEventListener('touchstart', e => tx = e.touches[0].clientX, { passive: true });
    lb.addEventListener('touchend', e => { const d = e.changedTouches[0].clientX - tx; if (Math.abs(d) > 50) show(idx + (d < 0 ? 1 : -1)); });
  }

  /* contact form */
  const form = $('#cform');
  if (form) {
    const st = $('#fstatus'), btn = $('button[type=submit]', form);
    const msgs = { fn: 'Please enter your first name.', ln: 'Please enter your last name.', em: 'Please enter a valid email address.', sb: 'Please add a subject.', ms: 'Please write a message.' };
    const check = el => {
      const ok = el.type === 'email' ? /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value.trim()) : el.value.trim().length > 0;
      const f = el.closest('.field'); f.classList.toggle('err', !ok);
      $('em', f).textContent = ok ? '' : msgs[el.id];
      return ok;
    };
    $$('input,textarea', form).forEach(el => { el.addEventListener('blur', () => check(el)); el.addEventListener('input', () => el.closest('.field').classList.contains('err') && check(el)); });
    form.addEventListener('submit', async e => {
      e.preventDefault(); st.className = 'form-status'; st.textContent = '';
      const bad = $$('input,textarea', form).filter(el => !check(el));
      if (bad.length) { bad[0].focus(); return; }
      btn.classList.add('loading');
      try {
        if (FORM_ENDPOINT) {
          const r = await fetch(FORM_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(Object.fromEntries(new FormData(form))) });
          if (!r.ok) throw new Error(r.status);
        } else { await new Promise(r => setTimeout(r, 900)); console.info('Demo mode: set FORM_ENDPOINT in js/main.js to send messages.'); }
        st.textContent = 'Thank you! Your message has been sent — we’ll be in touch soon.'; st.classList.add('ok'); form.reset();
        $$('.field', form).forEach(f => f.classList.remove('err'));
      } catch (err) {
        st.textContent = 'Sorry, something went wrong. Please call us at (918) 622-4000 Ext. 7143.'; st.classList.add('bad');
      }
      btn.classList.remove('loading');
    });
  }
})();
