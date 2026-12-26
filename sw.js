// Keeps the game playable offline. Online, the newest version is tried first.
const PREFIX = 'paintboat-', CACHE = PREFIX + '1';
const FILES = ['./', 'index.html', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/maskable-512.png', 'icons/apple-180.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});

// Other pages on this github.io address share the cache storage, so only old copies of this game are removed.
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k.startsWith(PREFIX) && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;
  const key = e.request.mode === 'navigate' ? './' : e.request;
  const saved = caches.open(CACHE).then(c => c.match(key));
  const fresh = fetch(e.request).then(r => {
    if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(key, copy)); }
    return r;
  });
  const slow = new Promise(r => setTimeout(r, 2500)).then(() => saved);
  e.respondWith(Promise.race([fresh, slow.then(r => r || fresh)]).catch(() => saved.then(r => r || Response.error())));
});
