// Shared parts of the theme pages: header, messages, levels, stars, sound, parent corner, saving.
// Kit({key, levels:[{name, goal, hint, fact}], load(i)}) returns the helpers a theme needs.
function Kit({ key, levels, load }) {
  const $ = i => document.getElementById(i);
  const S = { stars: {}, lv: 0, from: 1, to: levels.length, data: {} }, G = { lang: 'en', mute: false };
  try { Object.assign(S, JSON.parse(localStorage.getItem(key) || '{}')); Object.assign(G, JSON.parse(localStorage.getItem('codetree-1') || '{}')); } catch {}
  // A parent who never changed the last level gets new levels too. n is how many levels there were when this was saved; both older themes began with 14.
  if (S.to >= (S.n || 14)) S.to = levels.length; S.n = levels.length;
  const save = () => { try { localStorage.setItem(key, JSON.stringify(S)); localStorage.setItem('codetree-1', JSON.stringify(G)); } catch {} };
  const ln = (d, w = 2.4) => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  const I = {
    home: ln('<path d="M10 5 3.500 12l6.500 7M4 12h16.500"/>'),
    map: ln('<path d="M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z"/>'),
    par: ln('<circle cx="9" cy="7" r="3.500"/><path d="M2.500 20a6.500 6.500 0 0 1 13 0"/><circle cx="18" cy="12" r="2"/><path d="M18 17a4 4 0 0 1 3.500 3"/>'),
    snd: on => ln('<path d="M4 9.500v5h3.500L12 19V5L7.500 9.500z" fill="currentColor"/>' + (on ? '<path d="M16 9a4.500 4.500 0 0 1 0 6M19 6a9 9 0 0 1 0 12"/>' : '<path d="m16.500 9.500 5 5M21.500 9.500l-5 5"/>')),
    go: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.500v15L19.500 12z" fill="currentColor" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/></svg>',
    undo: ln('<path d="M8 4 3.500 8.500 8 13M4 8.500h10a5.500 5.500 0 0 1 0 11H8"/>'),
    reset: ln('<path d="M4 12a8 8 0 1 0 2.500-5.800M3.500 2v5h5"/>'),
  };
  const star = on => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.500l2.900 6 6.600.900-4.800 4.600 1.200 6.500L12 17.400l-5.900 3.100 1.200-6.500L2.500 9.400l6.600-.900z" fill="${on ? '#ffc93c' : '#ffffff55'}" stroke="${on ? '#c48500' : '#a39db0'}" stroke-width="1.300" stroke-linejoin="round"/></svg>`;
  const stars = n => `<div class="stars" role="img" aria-label="${n}/3">${[1, 2, 3].map(i => star(i <= n)).join('')}</div>`;

  // Browsers drop a tap that comes right after a drag, so touch taps on buttons are taken from pointerup instead of click.
  // The click that follows is dropped everywhere, because the button may be gone and something else may be under the finger.
  let press = null, touch = false, taken = 0;
  addEventListener('pointerdown', e => { touch = e.pointerType == 'touch'; press = touch ? { b: e.target.closest('button'), x: e.clientX, y: e.clientY } : null; }, true);
  addEventListener('pointercancel', () => press = null, true);
  addEventListener('pointerup', e => { const p = press; press = null; if (p?.b?.isConnected && !p.b.disabled && Math.hypot(e.clientX - p.x, e.clientY - p.y) < 14) { p.b.click(); taken = Date.now(); } });
  addEventListener('click', e => { if (touch && e.isTrusted && e.detail && (e.target.closest('button') || Date.now() - taken < 400)) { e.stopPropagation(); e.preventDefault(); } }, true);

  let ac;
  function beep(k) {
    if (G.mute) return;
    try {
      ac = ac || new (window.AudioContext || window.webkitAudioContext)(); ac.resume();
      const N = { tap: [[520, 0]], off: [[330, 0]], on: [[660, 0]], good: [[587, 0], [784, .1]], bump: [[196, 0], [165, .12]], win: [[523, 0], [659, .13], [784, .26], [1047, .39]] }[k];
      for (const [f, t] of N) { const o = ac.createOscillator(), g = ac.createGain(), s = ac.currentTime + t; o.type = 'triangle'; o.frequency.value = f; g.gain.setValueAtTime(0, s); g.gain.linearRampToValueAtTime(.1, s + .02); g.gain.exponentialRampToValueAtTime(.001, s + .24); o.connect(g).connect(ac.destination); o.start(s); o.stop(s + .3); }
    } catch {}
  }

  const say = t => $('msg').textContent = t;
  // The island map opens a page with ?g=6-10 to show only those levels.
  const [ga, gb] = (new URLSearchParams(location.search).get('g')?.match(/^(\d+)-(\d+)$/) || [0, 1, levels.length]).slice(1).map(Number);
  const inRange = i => i >= Math.max(S.from, ga) - 1 && i < Math.min(S.to, gb);
  const first = () => { const all = levels.map((_, i) => i).filter(inRange); return all.find(i => !S.stars[i]) ?? all[0] ?? ga - 1; };
  const framed = parent !== window; document.documentElement.classList.toggle('framed', framed);
  // The finish screen: big wooden stars and Juno. The map is told, so Juno can say something nice.
  const finish = (n, h) => { show(`<img class="hero" src="art/juno_cheer.webp" alt=""><div class="stars" role="img" aria-label="${n}/3">${[1, 2, 3].map(i => `<img src="art/star_${i <= n ? 'on' : 'off'}.webp" alt="">`).join('')}</div>${h}${Array.from({length:18},(_,i)=>`<i class="bit1" style="left:${(i*53)%100}%;background:${['#e2533f','#ffc52e','#4bbd5c','#3f97e8','#ff8cc0'][i%5]};--x:${(i%5-2)*40}px;animation-delay:${(i%6)*.12}s"></i>`).join('')}`, false, 'won'); if (framed) parent.postMessage('won', '*'); };
  const goMap = () => { if (parent !== window) parent.postMessage('map', '*'); else location.href = './'; };
  // Two levels past the last solved one are open too, so nobody gets stuck on a single puzzle.
  const open = i => inRange(i) && i <= Math.max(Math.max(S.from, ga) - 2, ...Object.keys(S.stars).map(Number).filter(inRange)) + 3;

  let back, q;
  const show = (h, wide, c = '') => { $('ov').className = 'ov ' + c; if ($('ov').hidden) back = document.activeElement; $('card').className = 'card ' + (wide ? 'wide' : ''); $('card').innerHTML = h; $('ov').hidden = false; $('app').inert = true; $('card').focus({ preventScroll: true }); };
  const hide = () => { $('ov').hidden = true; $('app').inert = false; back?.isConnected && back.focus?.({ preventScroll: true, focusVisible: false }); };
  const btn = (a, t, c = 'sec') => `<button class="big ${c}" data-a="${a}">${t}</button>`;
  const showMap = () => show(`<h2>Levels</h2><div id="grid">${levels.map((l, i) => inRange(i) ? `<button data-lv="${i}" ${open(i) ? '' : 'disabled'}><b>${i + 1}</b><span>${l.name}</span>${stars(S.stars[i] || 0)}</button>` : '').join('')}</div><div class="row">${btn('close', 'Close')}</div>`, true);
  const gate = () => { q = [13 + Math.floor(Math.random() * 6), 14 + Math.floor(Math.random() * 5)]; show(`<h2>For grown-ups</h2><form><p>What is ${q[0]} × ${q[1]}?</p><input id="ans" inputmode="numeric" autocomplete="off" aria-label="${q[0]} × ${q[1]}"><p id="no" aria-live="polite"></p><div class="row"><button type="button" class="big sec" data-a="close">Close</button><button class="big pri">OK</button></div></form>`); $('ans').focus(); };
  const parents = () => { const o = v => levels.map((_, i) => `<option ${i + 1 == v ? 'selected' : ''}>${i + 1}</option>`).join(''); show(`<h2>For parents</h2><label>First level<select id="s-from">${o(S.from)}</select></label><label>Last level<select id="s-to">${o(S.to)}</select></label><div class="row">${btn('wipe', 'Reset progress in this theme')}</div><div class="row">${btn('close', 'Close')}</div>`); };
  function start(i) { S.lv = i; save(); $('hint').hidden = true; $('ttl').textContent = `${i + 1}. ${levels[i].name}`; say(levels[i].goal); load(i); }
  $('ov').addEventListener('submit', e => { e.preventDefault(); if (+$('ans').value == q[0] * q[1]) parents(); else { $('no').textContent = 'Not quite. Try again.'; $('ans').value = ''; $('ans').focus(); } });
  $('ov').addEventListener('change', e => { const i = e.target.id.slice(2); if (i != 'from' && i != 'to') return; S[i] = +e.target.value; if (S.from > S.to) S[i == 'from' ? 'to' : 'from'] = S[i]; save(); if (!open(S.lv)) start(first()); parents(); });
  $('ov').addEventListener('click', e => {
    const b = e.target.closest('button'), a = b?.dataset.a; if (!b) return;
    if (b.dataset.lv) { hide(); start(+b.dataset.lv); }
    if (a == 'close') hide(); if (a == 'next') { hide(); start(S.lv + 1); } if (a == 'again') { hide(); start(S.lv); } if (a == 'home') goMap();
    if (a == 'wipe') { if (b.dataset.ok) { S.stars = {}; S.data = {}; start(first()); b.textContent = 'Progress reset'; delete b.dataset.ok; } else { b.dataset.ok = 1; b.textContent = 'Tap again to reset'; } }
  });
  document.addEventListener('keydown', e => { if (e.key == 'Escape' && !$('ov').hidden) hide(); });

  function win(st, tip, again = 'close') {
    const lv = S.lv; S.stars[lv] = Math.max(S.stars[lv] || 0, st); save(); beep('win'); $('hint').hidden = true;
    const more = inRange(lv + 1);
    setTimeout(() => { if (S.lv == lv) finish(st, `<h2>Solved!</h2>${st < 3 && tip ? `<p>${tip}</p>` : ''}<p>${levels[lv].fact || ''}</p><div class="row">${btn(again, st < 3 ? 'Improve it' : again == 'again' ? 'Play again' : 'Close')}${more ? btn('next', 'Next', 'pri') : btn('home', framed ? 'Finish' : 'Back to the map', 'pri')}</div>`); }, 900);
  }

  const setSnd = () => { $('snd').innerHTML = I.snd(!G.mute); $('snd').setAttribute('aria-pressed', !G.mute); };
  for (const [i, h, t] of [['home', I.home, framed ? 'Back to the stones' : 'Back to the map'], ['map', I.map, 'Levels'], ['par', I.par, 'For parents']]) { $(i).innerHTML = h; $(i).setAttribute('aria-label', t); $(i).title = t; }
  $('snd').setAttribute('aria-label', 'Sound'); setSnd();
  $('home').onclick = e => { if (parent !== window) { e.preventDefault(); goMap(); } };
  // The map asks for a level: at the start in the address (&l=7), later as a message.
  const asked = +new URLSearchParams(location.search).get('l');
  addEventListener('message', e => { const n = e.source == parent && /^lv:(\d+)$/.exec(e.data); if (n && open(n[1] - 1)) { hide(); start(n[1] - 1); } });
  $('map').onclick = showMap; $('par').onclick = gate;
  $('snd').onclick = () => { G.mute = !G.mute; save(); setSnd(); beep('tap'); };
  $('hint').onclick = () => { say(levels[S.lv].hint); beep('tap'); };
  if ('serviceWorker' in navigator && location.protocol.startsWith('http')) navigator.serviceWorker.register('sw.js').catch(() => {});
  return { $, S, I, save, say, beep, win, muted: () => G.mute, hintOn: () => $('hint').hidden = false, begin: () => start(asked && open(asked - 1) ? asked - 1 : open(S.lv) && !(gb - ga < levels.length - 1 && S.stars[S.lv]) ? S.lv : first()) };
}

// Real-looking materials for the drawings: Mat.defs is put on the page once, Mat.rod draws a round bar, cable or rail along a path.
const Mat = { rod: (d, w, [dark, base, light], x = '') => `<g fill="none" stroke-linecap="round" ${x}><path d="${d}" stroke="#000" stroke-opacity=".28" stroke-width="${w * 1.15}" transform="translate(${w * .22} ${w * .42})"/><path d="${d}" stroke="${dark}" stroke-width="${w}"/><path d="${d}" stroke="${base}" stroke-width="${w * .74}"/><path d="${d}" stroke="${light}" stroke-width="${w * .24}" stroke-opacity=".85" transform="translate(${-w * .1} ${-w * .14})"/></g>`,
  STEEL: ['#3a4148', '#8f9ba5', '#f2f7fb'], BRASS: ['#5e3d04', '#cf962a', '#fff0b4'], RED: ['#5c100a', '#c0392b', '#ff9d8c'], WOOD: ['#2c190b', '#7b4e2a', '#c08a55'], ORANGE: ['#7a3200', '#f07f22', '#ffd2a1'], CORD: ['#4a3a28', '#c7ae8a', '#f6ead2'], LIVE: ['#a56a00', '#ffcb2e', '#fffbd9'] };
document.body.insertAdjacentHTML('beforeend', `<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>${[['kIvory', '#fff', '#f3ead9', '#a8977b'], ['kGold', '#fff6c4', '#f4bc31', '#8a5a08'], ['kRed', '#ffb3a4', '#d2402f', '#6b120b'], ['kGreen', '#c6f3c4', '#3aa14c', '#125323'], ['kBlue', '#c4e2ff', '#3b86d6', '#123f75'], ['kDark', '#7d7480', '#332a3a', '#0c0811']].map(([n, a, b, c]) => `<radialGradient id="${n}" cx=".36" cy=".28" r=".85"><stop stop-color="${a}"/><stop offset=".4" stop-color="${b}"/><stop offset="1" stop-color="${c}"/></radialGradient>`).join('')}<pattern id="kWood" width="300" height="300" patternUnits="userSpaceOnUse"><image href="art/wood.webp" width="300" height="300"/></pattern><filter id="kLift" x="-30%" y="-30%" width="170%" height="190%"><feDropShadow dx="2" dy="5" stdDeviation="4" flood-color="#000" flood-opacity=".5"/></filter></defs></svg>`);

// Something marked data-knob="step,less,more" can be dragged: every so many pixels to the right (or degrees, with "turn") the button found by "more" is pressed, to the left the one found by "less".
// The page may draw itself anew at every step, so the stage holds the finger.
function Knobs(stage) {
  let d = null;
  const at = e => { if (!d.turn) return e.clientX; const r = d.turn; return Math.atan2(e.clientY - r[1], e.clientX - r[0]) * 180 / Math.PI; };
  stage.addEventListener('pointerdown', e => { const el = e.target.closest('[data-knob]'); if (!el || d || e.button > 0 || e.target.closest('button')) return; const [s, less, more] = el.dataset.knob.split('|'), r = el.getBoundingClientRect(); d = { p: e.pointerId, s: parseFloat(s), less, more, turn: s.includes('deg') && [r.left + r.width / 2, r.top + r.height / 2] }; d.a = at(e); try { stage.setPointerCapture(d.p); } catch {} });
  addEventListener('pointermove', e => { if (e.pointerId != d?.p) return; for (let n = 0; n < 9; n++) { let v = at(e) - d.a; if (d.turn) v = (v + 540) % 360 - 180; if (Math.abs(v) < d.s) return; d.a += Math.sign(v) * d.s; stage.querySelector(v > 0 ? d.more : d.less)?.click(); } });
  for (const t of ['pointerup', 'pointercancel']) addEventListener(t, e => { if (e.pointerId == d?.p) d = null; });
}

// The flow of a page whose levels have several rounds: levels [{t, rounds:[q, ...], tip}], fresh(q, l) makes the state of a round, draw() shows it.
// R.g is the state (plain data, so that Undo can keep copies), R.q the round, R.l the level. over counts what costs a star, bad counts misses.
function Rounds({ key, levels, fresh, draw, redraw = true }) {
  const R = { levels, g: null, q: null, l: null, rd: 0, bad: 0, over: 0, busy: false, done: false }; let past = [], tok = 0;
  const K = R.K = Kit({ key, levels, load }), { $ } = K, wait = ms => new Promise(r => setTimeout(r, ms));
  R.still = matchMedia('(prefers-reduced-motion:reduce)').matches;
  // Resolves to false when the child has gone to another level in the meantime.
  R.pause = async ms => { const me = tok; await wait(ms); return me == tok; };
  R.keep = () => past.push(JSON.stringify(R.g));
  R.draw = () => { draw(); $('rounds').textContent = R.l.rounds.length > 1 ? `Round ${R.rd + 1} of ${R.l.rounds.length}` : ''; $('undo').hidden = R.l.noundo; $('undo').disabled = !past.length; };
  const begin = () => { past = []; R.q = R.l.rounds[R.rd]; R.busy = false; R.g = fresh(R.q, R.l); R.draw(); };
  R.again = begin;
  R.oops = (t, k = 1) => { R.bad += k; K.beep('bump'); K.say(t); if (R.bad > 1) K.hintOn(); };
  R.won = async t => {
    R.busy = true; if (R.rd + 1 < R.l.rounds.length) { K.beep('good'); K.say((t ? t + ' ' : '') + 'Here is the next one.'); if (await R.pause(1700)) { R.rd++; begin(); } return; }
    R.done = true; K.say(t || 'Done!'); const x = R.bad + R.over; K.win(x > 3 ? 1 : x > (R.l.free || 0) ? 2 : 3, R.l.tip, 'again');
  };
  function load(i) { tok++; R.l = levels[i]; R.rd = R.bad = R.over = 0; R.done = false; $('stage').scrollTop = 0; begin(); }
  $('undo').innerHTML = K.I.undo; $('undo').onclick = () => { if (R.busy || R.done || !past.length) return; R.g = JSON.parse(past.pop()); K.beep('off'); R.draw(); };
  $('reset').innerHTML = K.I.reset; $('reset').onclick = () => { if (R.busy || R.done) return; K.say(R.l.goal); K.beep('off'); begin(); };
  $('stage').addEventListener('keydown', e => { const b = e.target.closest('[role=button]'); if (b && (e.key == 'Enter' || e.key == ' ')) { e.preventDefault(); b.dispatchEvent(new MouseEvent('click', { bubbles: true })); } });
  if (redraw) { let rz; new ResizeObserver(() => { clearTimeout(rz); rz = setTimeout(() => R.l && !R.busy && !R.done && R.draw(), 60); }).observe($('stage')); }
  return R;
}
