/* Site behaviour: nav drawer + TOC scrollspy. Vanilla, no deps. */
(function () {
  'use strict';

  // ---------- Mobile nav drawer ----------
  const toggle  = document.querySelector('.menu-toggle');
  const nav     = document.querySelector('.nav-rail');
  const backdrop = document.querySelector('.nav-backdrop');

  function setNav(open) {
    if (!nav) return;
    nav.classList.toggle('open', open);
    if (backdrop) backdrop.classList.toggle('open', open);
    if (toggle) toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    document.body.style.overflow = open ? 'hidden' : '';
  }

  if (toggle) toggle.addEventListener('click', () => setNav(!nav.classList.contains('open')));
  if (backdrop) backdrop.addEventListener('click', () => setNav(false));
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') setNav(false);
  });

  // close drawer when a nav link is clicked (mobile only)
  document.querySelectorAll('.nav-list a').forEach(a => {
    a.addEventListener('click', () => {
      if (window.innerWidth <= 820) setNav(false);
    });
  });

  // ---------- TOC scrollspy ----------
  const tocLinks = Array.from(document.querySelectorAll('.toc-list a'));
  if (tocLinks.length) {
    const idToLink = new Map();
    tocLinks.forEach(a => {
      const id = a.getAttribute('href').slice(1);
      if (id) idToLink.set(id, a);
    });

    const headings = Array.from(document.querySelectorAll('.content h2[id], .content h3[id], .content h4[id]'));
    if (headings.length && 'IntersectionObserver' in window) {
      let current = null;
      const visible = new Set();
      const obs = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) visible.add(entry.target.id);
          else visible.delete(entry.target.id);
        });
        // Pick the topmost visible heading
        const visibleHeadings = headings.filter(h => visible.has(h.id));
        const pick = visibleHeadings[0] || headings.find(h => h.getBoundingClientRect().top <= 120);
        if (pick && pick.id !== current) {
          current = pick.id;
          tocLinks.forEach(a => a.classList.remove('active'));
          const link = idToLink.get(pick.id);
          if (link) link.classList.add('active');
        }
      }, { rootMargin: '-80px 0px -65% 0px', threshold: 0 });

      headings.forEach(h => obs.observe(h));
    }
  }

  // ---------- Anchor copy ----------
  document.querySelectorAll('.anchor').forEach(a => {
    a.addEventListener('click', (e) => {
      const href = a.getAttribute('href');
      if (href && navigator.clipboard) {
        const url = window.location.origin + window.location.pathname + href;
        navigator.clipboard.writeText(url).catch(() => {});
      }
    });
  });
})();
