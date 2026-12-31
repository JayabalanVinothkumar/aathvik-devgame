// Keeps the game playable offline. Online, the newest version is tried first.
const PREFIX = 'paintboat-', CACHE = PREFIX + '11';
const ART = ["board_bay", "board_cave", "board_dock", "board_ice", "board_mosaic", "board_oasis", "board_sand", "board_tomb", "board_vault", "board_velvet", "board_village", "board_wisdom", "boat_top", "crate_blue", "crate_red", "crate_wood", "fishy", "fox", "gate_and", "gate_nand", "gate_not", "gate_or", "gate_xor", "goal", "hut", "juno_cheer", "lamp_off", "lamp_on", "panel", "penguin_ae", "penguin_an", "penguin_as", "penguin_aw", "penguin_be", "penguin_bn", "penguin_bs", "penguin_bw", "star_off", "star_on", "switch_off", "switch_on", "tile_block", "tile_blue", "tile_ice", "tile_red", "tile_yellow", "wood", "map/bank1", "map/bank2", "map/bazaar", "map/blades", "map/board_camp", "map/castle", "map/crane", "map/drift", "map/drumtent", "map/dune", "map/fern", "map/foxden", "map/garage", "map/harbour", "map/hill1", "map/hill2", "map/hill3", "map/icepalace", "map/icevillage", "map/island0", "map/island1", "map/island10", "map/island11", "map/island12", "map/island13", "map/island14", "map/island15", "map/island16", "map/island17", "map/island18", "map/island19", "map/island2", "map/island3", "map/island4", "map/island5", "map/island6", "map/island7", "map/island8", "map/island9", "map/juno", "map/lantern", "map/lighthouse", "map/mill", "map/oasis", "map/observatory", "map/pad", "map/penguinbay", "map/pine", "map/play", "map/prize_bazaar", "map/prize_castle", "map/prize_crane", "map/prize_drumtent", "map/prize_foxden", "map/prize_garage", "map/prize_harbour", "map/prize_icepalace", "map/prize_icevillage", "map/prize_lantern", "map/prize_lighthouse", "map/prize_mill", "map/prize_oasis", "map/prize_observatory", "map/prize_penguinbay", "map/prize_pyramid", "map/prize_ship", "map/prize_temple", "map/prize_volcano", "map/prize_whirl", "map/prize_wisdom", "map/prize_workshop", "map/puff", "map/pyramid", "map/quiver", "map/sand", "map/sea", "map/ship", "map/sky0", "map/sky1", "map/snowtex", "map/star_off", "map/star_on", "map/stone_done", "map/stone_open", "map/stone_shut", "map/studio", "map/swirl", "map/temple", "map/tent", "map/title", "map/tree", "map/volcano", "map/whirl", "map/wisdom", "map/workshop"];
const FILES = ['./', 'index.html', 'boat.html', 'logic.html', 'codes.html', 'penguin.html', 'crates.html', 'routes.html', 'fox.html', 'mirrors.html', 'carpets.html', 'drums.html', 'oasis.html', 'wisdom.html', 'kit.js', 'kit.css', 'toy.css', ...ART.map(n => `art/${n}.webp`), 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/maskable-512.png', 'icons/apple-180.png'];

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
