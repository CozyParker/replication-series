// Keeps pages the reader has opened, so they work without a signal. The build fills in STAMP.
const NAME = 'ied-STAMP', FIRST = ['./today/', './saved/', './replications/', './macro/', './assets/font.woff2', './assets/logo.png'];
addEventListener('install', ev => { skipWaiting(); ev.waitUntil(caches.open(NAME).then(c => c.addAll(FIRST))); });
addEventListener('activate', ev => ev.waitUntil((async () => {
  const now = await caches.open(NAME);                          // pages opened under an older build stay readable offline
  for (const k of await caches.keys()) if (k.startsWith('ied-') && k !== NAME) {
    const old = await caches.open(k);
    for (const q of await old.keys()) if (!await now.match(q)) await now.put(q, await old.match(q));
    await caches.delete(k);
  }
  await clients.claim();
})()));
addEventListener('fetch', ev => {
  const q = ev.request, here = new URL(q.url);
  if (q.method !== 'GET' || here.origin !== location.origin) return;
  const keep = async res => { if (res.ok) await (await caches.open(NAME)).put(q, res.clone()); return res; };
  ev.respondWith((async () => {
    if (here.pathname.includes('/assets/')) return await caches.match(q) || keep(await fetch(q));
    try { return await keep(await fetch(q)); }
    catch { return await caches.match(q, { ignoreSearch: true }) || (q.mode === 'navigate' ? Response.redirect(new URL('./saved/', location)) : Response.error()); }
  })());
});
