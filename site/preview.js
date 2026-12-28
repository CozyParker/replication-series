{
  const show = () => {
    if (location.hash === '#main') return;
    const el = document.getElementById(location.hash.slice(1)) || document.getElementById('home');
    const page = el.closest('.page') || document.getElementById('home');
    document.querySelectorAll('.page').forEach(p => { p.hidden = p !== page; });
    document.querySelectorAll('.bar nav a').forEach(a => {
      if (a.hash === '#' + (document.querySelector('.bar nav a[href="#' + page.id + '"]') ? page.id : page.dataset.nav || 'replications')) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
    if (el === page) scrollTo(0, 0); else el.scrollIntoView();
  };
  addEventListener('hashchange', show);
  show();
}
