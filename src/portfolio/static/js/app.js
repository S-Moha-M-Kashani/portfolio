/* Moha Kashani — portfolio behaviour.
 *
 * No framework and no build step: the page is rendered by Python and this file
 * only adds the moving parts. Everything here degrades — with JavaScript off
 * the whole site is still readable, which is the point of rendering it server
 * side in the first place.
 */
(() => {
  'use strict';

  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
  const calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------------------------------------------------------------- theme */

  const toggle = $('#theme-toggle');
  /* The inline script in <head> has already written data-theme; 'dark' is the
     stylesheet's own default and the fallback if it somehow has not. */
  const currentTheme = () => document.documentElement.dataset.theme || 'dark';

  const setTheme = (theme) => {
    document.documentElement.dataset.theme = theme;
    try { localStorage.setItem('theme', theme); } catch (e) { /* private window */ }
  };
  toggle?.addEventListener('click', () =>
    setTheme(currentTheme() === 'light' ? 'dark' : 'light'));

  /* ----------------------------------------------------------- local time */

  const clock = $('#local-time');
  const tick = () => {
    if (!clock) return;
    const now = new Date();
    const time = now.toLocaleTimeString('en-GB', {
      hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Berlin' });
    const hour = Number(now.toLocaleString('en-GB', {
      hour: '2-digit', hour12: false, timeZone: 'Europe/Berlin' }));
    const greeting = hour < 5 ? 'still up' : hour < 12 ? 'good morning'
      : hour < 18 ? 'good afternoon' : 'good evening';
    clock.textContent = `${time} here · ${greeting}`;
  };
  tick();
  setInterval(tick, 30000);

  /* ----------------------------------------------------------- typewriter */

  const typer = $('#typewriter');
  /* The roles come from the page, which got them from content/profile.py —
     one list, not two that drift apart. */
  const ROLES = (typer?.dataset.roles || '').split('|').filter(Boolean);
  if (typer && ROLES.length) {
    if (calm) {
      typer.textContent = ROLES[0];
    } else {
      let role = 0, letter = 0, erasing = false;
      const step = () => {
        const word = ROLES[role];
        letter += erasing ? -1 : 1;
        typer.textContent = word.slice(0, letter);
        let wait = erasing ? 28 : 55;
        if (!erasing && letter === word.length) { erasing = true; wait = 1900; }
        else if (erasing && letter === 0) { erasing = false; role = (role + 1) % ROLES.length; wait = 320; }
        setTimeout(step, wait);
      };
      step();
    }
  }

  /* -------------------------------------------------------- counting up */

  const countUp = (node) => {
    const target = node.dataset.count || node.textContent;
    const digits = target.replace(/[^\d]/g, '');
    if (!digits || calm) return;
    const end = Number(digits);
    const started = performance.now();
    const paint = (now) => {
      const progress = Math.min((now - started) / 900, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      const value = Math.round(end * eased).toLocaleString('en-GB');
      node.textContent = target.replace(digits.replace(/\B(?=(\d{3})+(?!\d))/g, ','), value)
                               .replace(digits, value);
      if (progress < 1) requestAnimationFrame(paint);
      else node.textContent = target;
    };
    requestAnimationFrame(paint);
  };

  /* --------------------------------------------- reveal, dots, progress */

  const revealer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add('in');
      $$('.value[data-count]', entry.target).forEach(countUp);
      revealer.unobserve(entry.target);
    });
  }, { rootMargin: '0px 0px -8% 0px' });
  $$('.reveal').forEach((node) => revealer.observe(node));
  $$('.stat .value').forEach(countUp);

  const chapters = $$('.chapter');
  const dots = $('#dots');
  if (dots) {
    chapters.forEach((chapter) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.title = chapter.dataset.chapter || chapter.id;
      button.setAttribute('aria-label', button.title);
      button.addEventListener('click', () =>
        chapter.scrollIntoView({ behavior: calm ? 'auto' : 'smooth' }));
      dots.append(button);
    });
  }

  const progress = $('#progress');
  const navLinks = $$('.nav-links a');
  const onScroll = () => {
    const height = document.documentElement.scrollHeight - window.innerHeight;
    if (progress) progress.style.width = `${(window.scrollY / (height || 1)) * 100}%`;
    let active = chapters[0];
    chapters.forEach((chapter) => {
      if (chapter.getBoundingClientRect().top <= window.innerHeight * 0.4) active = chapter;
    });
    $$('button', dots).forEach((button, index) =>
      button.setAttribute('aria-current', chapters[index] === active ? 'true' : 'false'));
    navLinks.forEach((link) =>
      link.classList.toggle('active', link.getAttribute('href') === `#${active.id}`));
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* --------------------------------------------------------- tag filters */

  $$('.filters').forEach((bar) => {
    const grid = $(`[data-grid="${bar.dataset.filters}"]`);
    if (!grid) return;
    const cards = $$('.card', grid);
    const tags = [...new Set(cards.flatMap((card) => card.dataset.tags.split(',')))]
      .filter(Boolean).sort();
    const make = (label, value) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = label;
      button.dataset.tag = value;
      button.setAttribute('aria-pressed', value === '*' ? 'true' : 'false');
      button.addEventListener('click', () => {
        $$('button', bar).forEach((other) =>
          other.setAttribute('aria-pressed', other === button ? 'true' : 'false'));
        cards.forEach((card) => card.classList.toggle('hidden',
          value !== '*' && !card.dataset.tags.split(',').includes(value)));
      });
      return button;
    };
    bar.append(make(`all ${cards.length}`, '*'), ...tags.map((tag) => make(tag, tag)));
  });


  /* --------------------------------------------------- reference hover cards */
  /* Every [ref. N] in the text opens a small card on hover or focus: who wrote
     it, the line they wrote, and whether the full letter is on request or
     public on LinkedIn. A click jumps to the reference list (closing the project
     panel first) and never opens the card it sits in. */

  const refData = JSON.parse($('#reference-data')?.textContent || '{}');
  const pop = $('#ref-pop');
  let popFor = null;
  let hideTimer = 0;

  const escapeHtml = (text) => String(text).replace(/[&<>"]/g, (c) =>
    ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  const showRef = (link) => {
    const ref = refData[link.dataset.ref];
    if (!ref || !pop) return;
    clearTimeout(hideTimer);
    popFor = link;
    const badge = ref.url
      ? '<span class="ref-badge ref-badge-public">Public recommendation on LinkedIn</span>'
      : '<span class="ref-badge"><svg><use href="#i-lock"/></svg> Full letter available upon request</span>';
    pop.innerHTML =
      `<p class="pop-head"><span class="ref-num mono">${escapeHtml(link.dataset.ref)}</span>` +
      `<span><strong>${escapeHtml(ref.who)}</strong><small>${escapeHtml(ref.role)}</small></span></p>` +
      `<p class="pop-quote">${escapeHtml(ref.quote)}</p>` +
      `<p class="mono pop-kind">${escapeHtml(ref.kind)} · ${escapeHtml(ref.date)}` +
      `${ref.note ? ' · ' + escapeHtml(ref.note) : ''}</p>${badge}`;
    const host = link.closest('dialog') || document.body;
    if (pop.parentElement !== host) host.append(pop);
    pop.hidden = false;
    const box = link.getBoundingClientRect();
    const width = Math.min(360, window.innerWidth - 24);
    pop.style.width = `${width}px`;
    const left = Math.max(12, Math.min(box.left + box.width / 2 - width / 2,
                                       window.innerWidth - width - 12));
    const below = box.bottom + 10 + pop.offsetHeight < window.innerHeight;
    pop.style.left = `${left}px`;
    pop.style.top = `${below ? box.bottom + 10 : box.top - pop.offsetHeight - 10}px`;
    pop.dataset.side = below ? 'below' : 'above';
    requestAnimationFrame(() => pop.classList.add('open'));
  };

  const hideRef = () => {
    hideTimer = setTimeout(() => {
      pop?.classList.remove('open');
      if (pop) pop.hidden = true;
      popFor = null;
    }, 120);
  };

  document.addEventListener('mouseover', (event) => {
    const link = event.target.closest?.('.ref');
    if (link) showRef(link);
    else if (event.target.closest?.('#ref-pop')) clearTimeout(hideTimer);
  });
  document.addEventListener('mouseout', (event) => {
    if (event.target.closest?.('.ref, #ref-pop')) hideRef();
  });
  document.addEventListener('focusin', (event) => {
    const link = event.target.closest?.('.ref');
    if (link) showRef(link);
  });
  document.addEventListener('focusout', (event) => {
    if (event.target.closest?.('.ref')) hideRef();
  });
  window.addEventListener('scroll', () => { if (popFor) hideRef(); }, { passive: true });

  document.addEventListener('click', (event) => {
    const link = event.target.closest?.('.ref');
    if (!link) return;
    event.preventDefault();
    event.stopPropagation();
    const target = document.getElementById(`ref-${link.dataset.ref}`);
    if (link.closest('dialog')) link.closest('dialog').close();
    if (pop) { pop.hidden = true; pop.classList.remove('open'); }
    if (!target) return;
    target.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'center' });
    target.animate(
      [{ borderColor: 'var(--accent)' }, { borderColor: 'var(--line)' }],
      { duration: 1800, easing: 'ease-out' });
  }, true);

  /* -------------------------------------------------------- project panel */

  const panel = $('#panel');
  const panelBody = $('#panel-body');
  const panelTitle = $('#panel-title');

  const openProject = (slug) => {
    const template = $(`#detail-${CSS.escape(slug)}`);
    if (!template || !panel) return;
    panelBody.replaceChildren(template.content.cloneNode(true));
    panelTitle.textContent = $('.detail-head h3', panelBody)?.textContent || slug;
    panel.showModal();
    panelBody.scrollTop = 0;
    $$('.excerpt-link', panelBody).forEach((button) =>
      button.addEventListener('click', () => {
        panel.close();
        showExcerpt(button.dataset.excerpt);
      }));
  };

  $$('.card').forEach((card) => {
    card.addEventListener('click', () => openProject(card.dataset.slug));
    card.addEventListener('keydown', (event) => {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        openProject(card.dataset.slug);
      }
    });
  });
  $('#panel-close')?.addEventListener('click', () => panel.close());
  panel?.addEventListener('click', (event) => {
    if (event.target === panel) panel.close();
  });

  const showExcerpt = (slug) => {
    const node = document.getElementById(`excerpt-${slug}`);
    if (!node) return;
    node.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'center' });
    node.animate(
      [{ borderColor: 'var(--accent)' }, { borderColor: 'var(--line)' }],
      { duration: 1600, easing: 'ease-out' });
  };

  /* ------------------------------------------------------ command palette */

  const palette = $('#palette');
  const input = $('#palette-input');
  const list = $('#palette-list');
  const excerpts = JSON.parse($('#excerpt-data')?.textContent || '[]');

  const commands = [
    ...$$('.chapter').map((chapter) => ({
      label: chapter.dataset.chapter || chapter.id, hint: 'chapter',
      run: () => chapter.scrollIntoView({ behavior: calm ? 'auto' : 'smooth' }) })),
    ...$$('.card').map((card) => ({
      label: $('h3', card).textContent, hint: 'project',
      run: () => openProject(card.dataset.slug) })),
    ...excerpts.map((excerpt) => ({
      label: excerpt.title, hint: `code · ${excerpt.path}`,
      run: () => showExcerpt(excerpt.slug) })),
    { label: 'Switch the theme', hint: 'display',
      run: () => setTheme(currentTheme() === 'light' ? 'dark' : 'light') },
    { label: 'Email Moha', hint: 'contact',
      run: () => { window.location.href = 'mailto:s.moha.m.kashani@gmail.com'; } },
  ];

  let matches = commands;
  let cursor = 0;

  const draw = () => {
    list.replaceChildren(...matches.map((command, index) => {
      const item = document.createElement('li');
      item.role = 'option';
      item.setAttribute('aria-selected', index === cursor ? 'true' : 'false');
      item.innerHTML = '<span></span><span class="hint"></span>';
      item.firstChild.textContent = command.label;
      item.lastChild.textContent = command.hint;
      item.addEventListener('click', () => { palette.close(); command.run(); });
      return item;
    }));
  };

  const filter = () => {
    const query = input.value.trim().toLowerCase();
    matches = query
      ? commands.filter((command) =>
          `${command.label} ${command.hint}`.toLowerCase().includes(query))
      : commands;
    cursor = 0;
    draw();
  };

  const openPalette = () => {
    if (!palette) return;
    input.value = '';
    filter();
    palette.showModal();
    input.focus();
  };

  $('#palette-btn')?.addEventListener('click', openPalette);
  input?.addEventListener('input', filter);
  palette?.addEventListener('click', (event) => {
    if (event.target === palette) palette.close();
  });
  input?.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
      event.preventDefault();
      cursor = (cursor + (event.key === 'ArrowDown' ? 1 : -1) + matches.length) % matches.length;
      draw();
      $$('li', list)[cursor]?.scrollIntoView({ block: 'nearest' });
    } else if (event.key === 'Enter') {
      event.preventDefault();
      const command = matches[cursor];
      palette.close();
      command?.run();
    }
  });
  document.addEventListener('keydown', (event) => {
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault();
      openPalette();
    }
  });

  /* ------------------------------------------------------------- the sky */

  /* A diffraction pattern rather than a starfield: rings of scattered points
     around the cursor, which is roughly what the PhD data looked like. */
  const canvas = $('#sky');
  if (canvas && !calm) {
    const context = canvas.getContext('2d');
    let width = 0, height = 0, points = [];
    const pointer = { x: 0.5, y: 0.45, active: false };

    const resize = () => {
      const ratio = Math.min(window.devicePixelRatio || 1, 2);
      width = canvas.clientWidth;
      height = canvas.clientHeight;
      canvas.width = width * ratio;
      canvas.height = height * ratio;
      context.setTransform(ratio, 0, 0, ratio, 0, 0);
      const count = Math.min(Math.round((width * height) / 14000), 150);
      points = Array.from({ length: count }, () => ({
        x: Math.random() * width,
        y: Math.random() * height,
        vx: (Math.random() - 0.5) * 0.12,
        vy: (Math.random() - 0.5) * 0.12,
        r: Math.random() * 1.4 + 0.4,
      }));
    };

    const accent = () =>
      getComputedStyle(document.documentElement).getPropertyValue('--accent').trim();

    const frame = () => {
      context.clearRect(0, 0, width, height);
      const cx = pointer.x * width;
      const cy = pointer.y * height;
      const colour = accent();

      context.save();
      context.globalAlpha = 0.12;
      context.strokeStyle = colour;
      for (let ring = 1; ring <= 5; ring += 1) {
        context.beginPath();
        context.lineWidth = 0.6;
        context.arc(cx, cy, ring * 90, 0, Math.PI * 2);
        context.stroke();
      }
      context.restore();

      points.forEach((point) => {
        point.x += point.vx;
        point.y += point.vy;
        if (point.x < 0) point.x = width;
        if (point.x > width) point.x = 0;
        if (point.y < 0) point.y = height;
        if (point.y > height) point.y = 0;

        const distance = Math.hypot(point.x - cx, point.y - cy);
        const near = Math.max(0, 1 - distance / 320);
        context.beginPath();
        context.fillStyle = colour;
        context.globalAlpha = 0.12 + near * 0.55;
        context.arc(point.x, point.y, point.r + near * 1.1, 0, Math.PI * 2);
        context.fill();
      });
      context.globalAlpha = 1;
      requestAnimationFrame(frame);
    };

    window.addEventListener('resize', resize);
    window.addEventListener('pointermove', (event) => {
      const box = canvas.getBoundingClientRect();
      pointer.x = (event.clientX - box.left) / box.width;
      pointer.y = (event.clientY - box.top) / box.height;
    }, { passive: true });
    resize();
    requestAnimationFrame(frame);
  }
})();
