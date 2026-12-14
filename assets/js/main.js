// Devonicx — site interactions
(function () {
  const header = document.querySelector('.header');
  const toTop = document.querySelector('.to-top');
  const onScroll = () => {
    const y = window.scrollY;
    header && header.classList.toggle('scrolled', y > 10);
    toTop && toTop.classList.toggle('show', y > 600);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  toTop && toTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));

  // Mobile menu
  const burger = document.querySelector('.burger');
  const nav = document.querySelector('.nav');
  burger && burger.addEventListener('click', () => {
    nav.classList.toggle('open');
    burger.setAttribute('aria-expanded', nav.classList.contains('open'));
  });
  document.querySelectorAll('.nav > li.has-sub > a').forEach((a) => {
    a.addEventListener('click', (e) => {
      if (window.innerWidth <= 960) { e.preventDefault(); a.parentElement.classList.toggle('sub-open'); }
    });
  });

  // Reveal on scroll
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
  }, { threshold: 0.12 });
  document.querySelectorAll('.reveal').forEach((el) => io.observe(el));

  // Counters
  const cio = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (!en.isIntersecting) return;
      const el = en.target; const end = +el.dataset.count; const suf = el.dataset.suffix || '';
      const start = performance.now(); const dur = 1600;
      const tick = (t) => {
        const p = Math.min(1, (t - start) / dur); const v = Math.round(end * (1 - Math.pow(1 - p, 3)));
        el.textContent = v + suf; if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick); cio.unobserve(el);
    });
  }, { threshold: 0.4 });
  document.querySelectorAll('[data-count]').forEach((el) => cio.observe(el));

  // Typed hero words
  const typed = document.querySelector('.typed');
  if (typed) {
    const words = JSON.parse(typed.dataset.words); let wi = 0, ci = 0, del = false;
    const loop = () => {
      const w = words[wi];
      typed.textContent = w.slice(0, ci);
      if (!del && ci < w.length) ci++;
      else if (del && ci > 0) ci--;
      else if (!del) { del = true; return setTimeout(loop, 1600); }
      else { del = false; wi = (wi + 1) % words.length; }
      setTimeout(loop, del ? 45 : 85);
    };
    loop();
  }

  // Testimonials slider
  const slider = document.querySelector('.t-slider');
  if (slider) {
    const track = slider.querySelector('.t-track');
    const cards = track.children; let i = 0;
    const perView = () => (window.innerWidth <= 640 ? 1 : window.innerWidth <= 960 ? 2 : 3);
    const go = (n) => {
      const max = cards.length - perView(); i = n < 0 ? max : n > max ? 0 : n;
      const w = cards[0].getBoundingClientRect().width + 26; track.style.transform = `translateX(${-i * w}px)`;
    };
    document.querySelector('.t-prev').addEventListener('click', () => go(i - 1));
    document.querySelector('.t-next').addEventListener('click', () => go(i + 1));
    window.addEventListener('resize', () => go(i));
    setInterval(() => go(i + 1), 6000);
  }

  // Contact form → opens the visitor's email app with the message filled in
  const form = document.querySelector('#contact-form');
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const d = new FormData(form);
      const body = `Name: ${d.get('name')}\nEmail: ${d.get('email')}\nPhone: ${d.get('phone')}\nService: ${d.get('service')}\nBudget: ${d.get('budget')}\n\n${d.get('message')}`;
      window.location.href = `mailto:contact@devonicx.com?subject=${encodeURIComponent('Project inquiry from ' + d.get('name'))}&body=${encodeURIComponent(body)}`;
      form.querySelector('.form-note').textContent = 'Opening your email app… If nothing happens, write to contact@devonicx.com.';
    });
  }

  const yr = document.querySelector('[data-year]');
  if (yr) yr.textContent = new Date().getFullYear();
})();
