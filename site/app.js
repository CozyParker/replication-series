{
  // Saving, following, guessing and sharing. All of it stays in this browser.
  const $$ = (s, r = document) => [...r.querySelectorAll(s)], memory = {};
  const get = (k, d) => { try { return JSON.parse(localStorage.getItem('ied-' + k)) ?? d; } catch { return memory[k] ?? d; } };
  const put = (k, v) => { memory[k] = v; try { localStorage.setItem('ied-' + k, JSON.stringify(v)); } catch { /* private window: kept until the page closes */ } };
  const local = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  const today = local();
  let timer;
  const say = text => { const t = document.querySelector('.toast'); t.textContent = text; t.hidden = false; clearTimeout(timer); timer = setTimeout(() => { t.hidden = true; }, 2600); };

  const paint = () => {
    for (const [name, list, on, off] of [['save', get('saved', []), 'Saved', 'Save'], ['follow', get('follow', []), 'Following', 'Follow']]) {
      $$(`[data-${name}]`).forEach(b => { const is = list.includes(b.dataset[name]); b.setAttribute('aria-pressed', is); b.textContent = is ? on : off; });
      $$(name === 'save' ? '[data-kept]' : '[data-followed]').forEach(a => { a.hidden = !list.includes(a.dataset.kept || a.dataset.followed); });
    }
    $$('.empty').forEach(p => { p.hidden = !!p.parentElement.querySelector('.row:not([hidden])'); });
  };
  const flip = (key, id) => { const a = get(key, []), on = !a.includes(id); put(key, on ? [id, ...a] : a.filter(x => x !== id)); paint(); return on; };

  document.addEventListener('click', async ev => {
    const b = ev.target.closest('button');
    if (!b) return;
    const x = b.dataset;
    if (x.save) say(flip('saved', x.save) ? 'Saved. Find it under Saved.' : 'Removed from Saved.');
    if (x.follow) say(flip('follow', x.follow) ? 'Following. Find it under Saved.' : 'No longer followed.');
    if (x.share) {
      if (navigator.share) { try { await navigator.share({ title: x.title, url: x.share }); return; } catch (err) { if (err.name === 'AbortError') return; } }
      try { await navigator.clipboard.writeText(x.share); say('Link copied.'); } catch { say(x.share); }
    }
  });
  addEventListener('storage', paint);
  addEventListener('pageshow', paint);
  paint();

  // What came out after the last visit. A visit is a day, so an item dated on the last visit's day counts as new.
  const seen = get('seen', {});
  if (seen.last !== today) { seen.before = seen.last; seen.last = today; delete seen.told; put('seen', seen); }
  const fresh = seen.before ? $$('[data-date]').filter(a => a.dataset.date >= seen.before) : [];
  fresh.forEach(a => { a.querySelector('em').hidden = false; });
  if (fresh.length) document.getElementById('latest').textContent = 'New since your last visit';

  // Expected release dates. A date that has passed is not shown.
  $$('[data-until]').forEach(a => {
    const n = Math.round((Date.parse(a.dataset.until) - Date.parse(today)) / 864e5), out = a.querySelector('[data-away]');
    if (n < 0) a.hidden = true;
    if (out) out.textContent = n > 1 ? `in ${n} days` : n === 1 ? 'tomorrow' : 'today';
  });

  $$('.ask').forEach(box => {
    const r = box.querySelector('input'), out = box.querySelector('output'), b = box.querySelector('button'), p = b.nextElementSibling, real = +box.dataset.actual;
    r.addEventListener('input', () => { out.textContent = (+r.value).toFixed(2) + '%'; });
    b.addEventListener('click', () => {
      const gap = Math.abs(r.value - real);
      p.querySelector('span').textContent = gap < .005 ? 'Exactly right.' : `You were ${gap.toFixed(2)} percentage points away.`;
      p.hidden = false; b.hidden = true; r.disabled = true;
    });
  });

  // The five cards of a study: a native scroller with one mark for each card.
  $$('.story').forEach(o => {
    const marks = $$('button', o.nextElementSibling), step = () => o.children[1].offsetLeft - o.children[0].offsetLeft;
    const mark = () => {
      const i = o.scrollLeft >= o.scrollWidth - o.clientWidth - 4 ? marks.length - 1 : Math.round(o.scrollLeft / step());
      marks.forEach((m, j) => { if (j === i) m.setAttribute('aria-current', 'true'); else m.removeAttribute('aria-current'); });
    };
    marks.forEach((m, j) => m.addEventListener('click', () => o.scrollTo({ left: step() * j, behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' })));
    o.addEventListener('scroll', mark, { passive: true });
    marks[0].setAttribute('aria-current', 'true');
  });

  if (/LinkedInApp|FBAN|FBAV|Instagram/.test(navigator.userAgent)) $$('[data-inapp]').forEach(p => { p.hidden = false; });
  const add = document.getElementById('install');
  addEventListener('beforeinstallprompt', ev => { if (!add) return; ev.preventDefault(); add.hidden = false; add.onclick = () => { ev.prompt(); add.hidden = true; }; });
  const root = document.querySelector('link[rel=manifest]');
  if (root && 'serviceWorker' in navigator) navigator.serviceWorker.register(new URL('sw.js', root.href)).catch(() => {});

  // One anonymous mark for a reader who was here in the past 30 days. Nothing about the reader is sent.
  addEventListener('load', () => {
    if (window.goatcounter?.count && seen.before && !seen.told && Date.parse(today) - Date.parse(seen.before) <= 30 * 864e5) { put('seen', { ...seen, told: 1 }); goatcounter.count({ path: 'returned', event: true }); }
  });
}
