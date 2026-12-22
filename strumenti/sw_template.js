/* CALIPER scorta: tiene in memoria l'app per aprirla senza campo */
const CACHE = 'caliper-__VERSIONE__';
const FILES = ['./', './index.html', './manifest.webmanifest', './icon-180.png', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => {
  // cache:'reload' = sempre i file nuovi dal sito, non la copia che il telefono tiene per qualche minuto
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, {cache: 'reload'})))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('caliper-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET') return;
  const u = new URL(r.url);
  const fonts = u.hostname === 'fonts.googleapis.com' || u.hostname === 'fonts.gstatic.com';
  const libs = u.hostname === 'cdnjs.cloudflare.com';
  if (u.origin === location.origin) {
    // prima la copia in memoria (si apre subito anche senza campo), poi aggiorna in sottofondo
    const key = r.mode === 'navigate' ? './index.html' : r;
    e.respondWith(caches.open(CACHE).then(c => c.match(key, {ignoreSearch: true}).then(hit => {
      const net = fetch(r, {cache: 'no-cache'}).then(res => { if (res && res.ok) c.put(key, res.clone()); return res; }).catch(() => hit);
      return hit || net;
    })));
  } else if (fonts || libs) {
    e.respondWith(caches.open(CACHE).then(c => c.match(r).then(hit => hit || fetch(r).then(res => { c.put(r, res.clone()); return res; }))));
  }
});
