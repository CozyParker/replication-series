{
  const show = () => {
    if (location.hash === '#main') return;
    const el = document.getElementById(location.hash.slice(1)) || document.getElementById('home');
    const page = el.closest('.page') || document.getElementById('home');
    document.querySelectorAll('.page').forEach(p => { p.hidden = p !== page; });
    document.body.className = 'p-' + page.dataset.nav;
    document.querySelectorAll('.bar nav a, .dock a').forEach(a => {
      const on = a.hash === '#' + (a.closest('.dock') ? page.dataset.dock : page.dataset.nav);
      if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
    if (el === page) scrollTo(0, 0); else el.scrollIntoView();
  };
  addEventListener('hashchange', show);
  show();
}
