{
  document.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = 'Copied'; }
    catch { b.textContent = 'Select the text above to copy it'; }
  }));
  document.querySelectorAll('[data-video]').forEach(a => a.addEventListener('click', ev => {
    if (ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
    ev.preventDefault();
    const f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + a.dataset.video + '?autoplay=1&playsinline=1&rel=0';
    f.title = a.dataset.title;
    f.allow = 'autoplay; encrypted-media; fullscreen; picture-in-picture';
    f.referrerPolicy = 'strict-origin-when-cross-origin';
    f.allowFullscreen = true;
    f.className = 'play';
    a.replaceWith(f);
    f.focus({ preventScroll: true });
    f.scrollIntoView({ block: 'nearest' });
  }));
  document.querySelectorAll('[data-pick]').forEach(b => b.addEventListener('click', () => {
    document.querySelectorAll('[data-pick]').forEach(o => o.setAttribute('aria-pressed', o === b));
    document.querySelectorAll('[data-theme-name]').forEach(r => { r.hidden = !!b.dataset.pick && r.dataset.themeName !== b.dataset.pick && !!r.closest('.band').querySelector('.pick'); });
  }));
  document.querySelectorAll('[data-points]').forEach(box => {
    const pts = JSON.parse(box.dataset.points), tip = document.createElement('em'), at = document.createElement('s');
    tip.hidden = at.hidden = true;
    box.append(at, tip);
    box.addEventListener('pointermove', ev => {
      const r = box.getBoundingClientRect(), x = (ev.clientX - r.left) / r.width * 100;
      const p = pts.reduce((a, b) => Math.abs(b[0] - x) < Math.abs(a[0] - x) ? b : a);
      tip.hidden = at.hidden = false;
      tip.textContent = p[2];
      at.style.left = p[0] + '%';
      at.style.setProperty('--y', p[1] + '%');
      tip.style.left = Math.min(Math.max(p[0], 16), 84) + '%';
    });
    box.addEventListener('pointerleave', () => { tip.hidden = at.hidden = true; });
  });
  // One panel of a tab group shows at a time. Without this script every panel is visible.
  const pick = panel => {
    const box = panel.closest('.tabs');
    box.querySelectorAll('.panel').forEach(q => { q.hidden = q !== panel; });
    box.querySelectorAll('nav a').forEach(a => { if (a.hash === '#' + panel.id) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
  };
  document.querySelectorAll('.tabs').forEach(box => {
    pick(box.querySelector('.panel'));
    box.querySelector('nav').addEventListener('click', ev => {
      const a = ev.target.closest('a');
      if (!a) return;
      ev.preventDefault();
      pick(document.getElementById(a.hash.slice(1)));
      history.replaceState(null, '', a.hash);
    });
  });
  const open = () => {
    const d = document.getElementById(location.hash.slice(1));
    if (!d) return;
    if (d.matches('.panel')) pick(d);
    for (let q = d; q; q = q.parentElement) if (q.tagName === 'DETAILS') q.open = true;
    if (d.closest('.panel, details')) d.scrollIntoView();
  };
  let shut = [], away = [];
  addEventListener('beforeprint', () => {
    shut = [...document.querySelectorAll('.fold:not([open])')];
    away = [...document.querySelectorAll('.panel[hidden]')];
    shut.forEach(d => { d.open = true; });
    away.forEach(d => { d.hidden = false; });
  });
  addEventListener('afterprint', () => { shut.forEach(d => { d.open = false; }); away.forEach(d => { d.hidden = true; }); });
  addEventListener('hashchange', open);
  open();
  document.querySelectorAll('.dots').forEach(box => {
    const btn = box.querySelector('button'), num = box.querySelector('b'), say = box.querySelector('.swing span');
    btn.addEventListener('click', () => {
      const out = box.classList.toggle('out');
      btn.setAttribute('aria-pressed', out);
      btn.textContent = out ? btn.dataset.on : btn.dataset.off;
      num.textContent = out ? box.dataset.b : box.dataset.a;
      say.textContent = out ? say.dataset.off : say.dataset.on;
    });
  });
  document.querySelectorAll('.outs').forEach(box => {
    const read = box.querySelector('.read b'), first = read.textContent;
    box.addEventListener('pointerover', ev => { const li = ev.target.closest('[data-tip]'); if (li) read.textContent = li.dataset.tip; });
    box.addEventListener('pointerleave', () => { read.textContent = first; });
  });
}
