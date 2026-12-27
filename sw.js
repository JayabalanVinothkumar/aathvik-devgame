// Keeps the game playable offline. Online, the newest version is tried first.
const PREFIX = 'paintboat-', CACHE = PREFIX + '8';
const FILES = ['./', 'index.html', 'boat.html', 'logic.html', 'codes.html', 'penguin.html', 'crates.html', 'routes.html', 'kit.js', 'kit.css', 'toy.css', ...['boat_top', 'juno_cheer', 'star_on', 'star_off', 'board_bay', 'board_cave', 'board_vault', 'gate_and', 'gate_or', 'gate_xor', 'gate_not', 'gate_nand', 'lamp_on', 'lamp_off', 'switch_on', 'switch_off', 'board_ice', 'board_dock', 'board_village', 'fishy', 'goal', 'hut', 'penguin_an', 'penguin_ae', 'penguin_as', 'penguin_aw', 'penguin_bn', 'penguin_be', 'penguin_bs', 'penguin_bw', 'tile_ice', 'tile_red', 'tile_yellow', 'tile_blue', 'tile_block', 'crate_wood', 'crate_blue', 'crate_red'].map(n => `art/${n}.webp`), 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/maskable-512.png', 'icons/apple-180.png'];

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
  const saved = caches.open(CACHE).then(c => c.match(e.request, { ignoreSearch: true }));
  const fresh = fetch(e.request).then(r => {
    if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(url.origin + url.pathname, copy)); }
    return r;
  });
  const slow = new Promise(r => setTimeout(r, 2500)).then(() => saved);
  e.respondWith(Promise.race([fresh, slow.then(r => r || fresh)]).catch(() => saved.then(r => r || Response.error())));
});
