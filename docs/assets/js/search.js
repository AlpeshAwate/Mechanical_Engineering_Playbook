/* Client-side search across all pages.
   Loads a precomputed JSON index. Ranks by token-match + title boost.
   Keyboard: Cmd/Ctrl-K to open · ↑/↓ navigate · Enter open · Esc close. */
(function () {
  'use strict';

  const overlay   = document.querySelector('.search-overlay');
  const trigger   = document.querySelector('.search-trigger');
  const input     = document.querySelector('.search-input');
  const results   = document.querySelector('.search-results');
  if (!overlay || !trigger || !input || !results) return;

  // Base path computed from data attr on body (set by template)
  const BASE = document.body.dataset.basePath || '';

  let index = null;
  let activeIndex = 0;
  let currentItems = [];

  function loadIndex() {
    if (index) return Promise.resolve(index);
    return fetch(BASE + 'assets/search-index.json')
      .then(r => r.ok ? r.json() : [])
      .then(data => { index = data; return index; })
      .catch(() => { index = []; return index; });
  }

  function openPalette() {
    overlay.classList.add('open');
    input.value = '';
    results.innerHTML = '';
    loadIndex().then(() => {
      setTimeout(() => input.focus(), 30);
      render('');
    });
  }
  function closePalette() {
    overlay.classList.remove('open');
  }

  trigger.addEventListener('click', openPalette);
  overlay.addEventListener('click', (e) => {
    if (e.target === overlay) closePalette();
  });

  document.addEventListener('keydown', (e) => {
    const meta = e.metaKey || e.ctrlKey;
    if (meta && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      overlay.classList.contains('open') ? closePalette() : openPalette();
    } else if (e.key === '/' && document.activeElement === document.body) {
      e.preventDefault();
      openPalette();
    } else if (e.key === 'Escape' && overlay.classList.contains('open')) {
      closePalette();
    }
  });

  input.addEventListener('input', (e) => {
    activeIndex = 0;
    render(e.target.value);
  });

  input.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      activeIndex = Math.min(activeIndex + 1, currentItems.length - 1);
      updateActive();
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      activeIndex = Math.max(activeIndex - 1, 0);
      updateActive();
    } else if (e.key === 'Enter') {
      e.preventDefault();
      const item = currentItems[activeIndex];
      if (item) window.location.href = BASE + item.url;
    }
  });

  function tokenize(q) {
    return q.toLowerCase().split(/\s+/).filter(Boolean);
  }

  function scoreItem(item, tokens) {
    if (!tokens.length) return 0;
    const t = item.title.toLowerCase();
    const s = item.section ? item.section.toLowerCase() : '';
    const b = item.body ? item.body.toLowerCase() : '';
    let score = 0;
    for (const tok of tokens) {
      if (t.includes(tok)) score += 8;
      if (t.startsWith(tok)) score += 4;
      if (s.includes(tok)) score += 3;
      if (b.includes(tok)) score += 1;
    }
    // require every token to appear somewhere
    for (const tok of tokens) {
      if (!t.includes(tok) && !s.includes(tok) && !b.includes(tok)) return 0;
    }
    return score;
  }

  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;');
  }

  function highlight(text, tokens) {
    if (!tokens.length || !text) return escapeHtml(text || '');
    let s = escapeHtml(text);
    for (const tok of tokens) {
      if (!tok) continue;
      const re = new RegExp('(' + tok.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi');
      s = s.replace(re, '<mark>$1</mark>');
    }
    return s;
  }

  function snippet(body, tokens) {
    if (!body) return '';
    if (!tokens.length) return body.slice(0, 160);
    const lower = body.toLowerCase();
    let idx = -1;
    for (const tok of tokens) {
      const i = lower.indexOf(tok);
      if (i >= 0 && (idx === -1 || i < idx)) idx = i;
    }
    if (idx === -1) return body.slice(0, 160);
    const start = Math.max(0, idx - 60);
    const end = Math.min(body.length, idx + 120);
    return (start > 0 ? '… ' : '') + body.slice(start, end) + (end < body.length ? ' …' : '');
  }

  function render(query) {
    const tokens = tokenize(query);
    let items;
    if (!tokens.length) {
      items = (index || []).slice(0, 12);
    } else {
      items = (index || [])
        .map(item => ({ item, score: scoreItem(item, tokens) }))
        .filter(x => x.score > 0)
        .sort((a, b) => b.score - a.score)
        .slice(0, 20)
        .map(x => x.item);
    }
    currentItems = items;

    if (!items.length) {
      results.innerHTML = '<div class="search-empty">No matches.</div>';
      return;
    }
    results.innerHTML = items.map((it, i) => `
      <a class="search-result ${i === activeIndex ? 'active' : ''}" href="${BASE}${it.url}">
        <div class="sr-section">${escapeHtml(it.section || '')}</div>
        <div class="sr-title">${highlight(it.title, tokens)}</div>
        ${it.body ? `<div class="sr-snippet">${highlight(snippet(it.body, tokens), tokens)}</div>` : ''}
      </a>
    `).join('');
  }

  function updateActive() {
    const nodes = results.querySelectorAll('.search-result');
    nodes.forEach((n, i) => n.classList.toggle('active', i === activeIndex));
    const node = nodes[activeIndex];
    if (node) node.scrollIntoView({ block: 'nearest' });
  }
})();
