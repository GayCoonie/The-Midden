/* The Midden. Everything on this page is type: three fonts, no pictures. */
(() => {
'use strict';
const D = window.MIDDEN, POCKET = window.POCKET || null;
const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
const el = (tag, props = {}, ...kids) => {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (k === 'class') e.className = v; else if (k === 'style') e.style.cssText = v; else if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (k in e && k !== 'lang' && k !== 'dir') e[k] = v; else e.setAttribute(k, v);
  }
  e.append(...kids.filter(k => k != null)); return e;
};
const pick = a => a[Math.random() * a.length | 0], clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const calm = matchMedia('(prefers-reduced-motion:reduce)');
const keep = { get(k) { try { return JSON.parse(localStorage.getItem('midden.' + k)); } catch { return null; } }, set(k, v) { try { localStorage.setItem('midden.' + k, JSON.stringify(v)); } catch { /* private window: nothing to keep */ } } };

/* ---------- the three fonts ---------- */
const FONT = {
  R: { name: 'Ringmend', axis: 'MEND', axname: 'Mend', pre: 'r', dash: '--r',
    pals: [['Trash panda', '#2a2230', '#7e6a8c', '#f4e9d8'], ['Candy undeath', '#ff4fa3', '#9b5de5', '#00c2a8'], ['Dumpster slime', '#1e6b2e', '#a3e635', '#0f7a4a'], ['Moon party', '#3a0ca3', '#4361ee', '#f72585'], ['Pride', '#e40303', '#e0b400', '#24408e'], ['Campfire', '#6a040f', '#f48c06', '#ffba08']],
    feats: [['ss03', 'Eyes'], ['ss04', 'Ears'], ['ss05', 'Undead eyes'], ['ss01', 'Long tails'], ['ss02', 'Muddy paws'], ['ss06', 'Sitting capitals'], ['dlig', 'Faces and kisses'], ['smcp', 'Small capitals'], ['frac', 'Fractions'], ['zero', 'Slashed zero']],
    moods: ['"ss03"', '"ss03","ss04"', '"ss05","ss04"', '"ss04"', '"ss01"', '"ss05"', '"ss02"', ''] },
  W: { name: 'Wodewose', axis: 'BLED', axname: 'Bleed', pre: 'w', dash: '--w',
    pals: [['Iron gall', '#2b1a10', '#6b4326', '#d9be94'], ['Rubric', '#7e1511', '#d23b2a', '#1f3a93'], ['Moss', '#16301c', '#4f7a3a', '#cfe3b4'], ['Gilt', '#ffe08a', '#b8860b', '#7a4a00'], ['Moonwood', '#f1f5ff', '#8fb3e8', '#1e3a5f'], ['Bog body', '#8a5a34', '#2e1a12', '#6e9a0e']],
    feats: [['ss08', 'Eyes in the wood'], ['ss01', 'Scribal letters'], ['ss02', 'Thorn, yogh and ash'], ['ss03', 'Scribal abbreviations'], ['ss04', 'Lombardic capitals'], ['ss05', 'Word-end flourishes'], ['ss06', 'Bramble'], ['ss07', 'Plain modern shapes'], ['ss09', 'Other old shapes'], ['dlig', 'Old ligatures'], ['onum', 'Old-style figures'], ['smcp', 'Small capitals'], ['frac', 'Fractions'], ['zero', 'Slashed zero']],
    moods: ['"ss08"', '"ss04"', '"ss08","ss04"', '"ss06"', '"ss05"', '"ss06","ss08"', ''] },
  I: { name: 'Wuduwasa', axis: 'BLED', axname: 'Bleed', pre: 'i', dash: '--i',
    pals: [['Oak gall', '#3a2313', '#7a4e2a', '#e3cfa0'], ['Red lead', '#a82f12', '#e4702f', '#2b1a10'], ['Verdigris', '#0f4a3c', '#2f8f73', '#cde8da'], ['Orpiment', '#ffe27a', '#d98e04', '#4a2e00'], ['Woad', '#16305e', '#4f7fbf', '#b3261e'], ['Purple codex', '#f6efdc', '#c9b27c', '#4a1747']],
    feats: [['ss01', 'Old English shapes'], ['ss08', 'Eyes in the wood'], ['ss02', 'Thorn, yogh and ash'], ['ss03', 'Scribal abbreviations'], ['ss04', 'Dotted initials'], ['ss05', 'Word-end flourishes'], ['ss06', 'Scribal letters'], ['ss07', 'Straight capitals'], ['ss09', 'Other old shapes'], ['dlig', 'Old ligatures'], ['onum', 'Old-style figures'], ['smcp', 'Small capitals'], ['frac', 'Fractions'], ['zero', 'Slashed zero']],
    moods: ['"ss08"', '"ss01"', '"ss04"', '"ss08","ss01"', '"ss05"', ''] }
};
const ALLF = ['R', 'W', 'I'], CLS = { R: 'rc', W: 'wc', I: 'ic' }, STILL = '"MEND" 0,"BLED" 0';
/* the light and dark grounds each palette sits well on */
const GROUNDS = { r0: ['#ece6ff', '#f4b53a', '#ff8cc3', '#9ff0d0'], r1: ['#fff3fa', '#1d1129', '#ffe06b'], r2: ['#f6ffd9', '#1d1129', '#ffd1ea'], r3: ['#fff3fa', '#ffe06b', '#9ff0d0'], r4: ['#ffffff', '#1d1129', '#ece6ff'], r5: ['#fff1d0', '#1d1129', '#ffc6d9'], w0: ['#f3dfba', '#ece6ff', '#f4b53a'], w1: ['#fff1e0', '#f4b53a', '#ffd1ea'], w2: ['#e9f5cf', '#ffc6d9', '#f4b53a'], w3: ['#5b0f1f', '#1d1129', '#0f4a3c', '#262a86'], w4: ['#262a86', '#0b1626', '#5b2a86'], w5: ['#ead9b8', '#d7e58a', '#ffd1ea'], i0: ['#f0dfb4', '#ece6ff', '#f4b53a'], i1: ['#fff1e0', '#ffe06b', '#ffd1ea'], i2: ['#eaf6ee', '#ffc6d9', '#f3dfba'], i3: ['#3b1f0a', '#1d1129', '#0f4a3c'], i4: ['#eef3ff', '#f3dfba', '#ffd1ea'], i5: ['#4a1747', '#1d1129', '#262a86'] };
const INKS = [['#1d1129', '#ece6ff'], ['#ece6ff', '#262a86'], ['#b8163a', '#fff1e6'], ['#fff1e6', '#b8163a'], ['#1d1129', '#f4b53a'], ['#f4b53a', '#5b0f1f'], ['#0f4a3c', '#9ff0d0'], ['#e9ffe9', '#0f4a3c'], ['#5b2a86', '#ffe06b'], ['#1d1129', '#ff8cc3'], ['#ff8cc3', '#1d1129']];
const PHRASES = [
  ['R', 'the raccoon has unionized the bins', ['ss03']], ['R', 'undead but make it cosy', ['ss05', 'ss04']], ['W', 'Hwæt! Who ate my soup', ['ss08']], ['R', 'possession is nine tenths of the dumpster', ['ss01']], ['W', 'ben zi bena, bluot zi bluoda', ['ss01']], ['R', 'every sock has a soul', ['ss03']],
  ['W', 'Kiss me, I am mostly moss', ['ss04', 'ss05']], ['R', 'we buried him twice and he still came to dinner', ['ss05']], ['W', 'Þe wodewose woneþ in þe wode', ['ss01', 'ss08']], ['R', 'love is two tails in one bin <3', ['dlig', 'ss01']], ['R', 'the teddy bear saw everything 🧸', ['ss03']], ['W', 'Here lieth the last slice of pizza', ['ss04', 'ss03']],
  ['R', 'uwu owo xwx :3', ['dlig']], ['W', 'Beware of the bog', ['ss06', 'ss08']], ['R', 'hold my paw, the bin lorry is coming', ['ss02', 'ss04']], ['W', 'And with the king and his men went the bear', ['ss03', 'ss01']], ['R', 'dead is just a phase', ['ss05']], ['W', 'Fee fi fo fungus 🍄', ['ss06']], ['R', '3 1/2 pies, 0 regrets', ['frac', 'zero', 'ss04']],
  ['W', 'The moon owes me five dollars 🌙', ['ss05']], ['R', 'Husband, wife, and the ghost in the kettle', ['ss06', 'ss05']], ['W', 'ᚠᛁᛋᚳ ᚠᛚᚩᛞᚢ ᚪᚻᚩᚠ', ['ss08']], ['R', 'Ich liebe Müll', ['ss03', 'ss04']], ['R', 'енот стирает луну', ['ss03']], ['W', '山中有鬼，鬼愛垃圾', ['ss08']], ['R', '쓰레기는 보물이다', ['ss04', 'ss03']], ['W', 'राकून को चाँद चाहिए', ['ss08']],
  ['I', 'Hwæt! We Gardena in geardagum', ['ss01']], ['I', 'the cat walked across my gospel', ['ss08']], ['I', 'nu scylun hergan hefaenricaes uard', ['ss01', 'ss04']], ['I', 'My goose wants its feathers back', ['ss04']], ['I', 'the ink froze again and so did I', ['ss05']], ['I', 'მთვარე და ნაგავი', ['ss08']]
];

/* ---------- letters that can be poked one at a time ---------- */
const JOINED = /[\u0600-\u08ff\u1800-\u18af\ua840-\ua87f\ufb50-\ufdff\ufe70-\ufefe]|[\u{10ac0}-\u{10af6}\u{10b80}-\u{10baf}\u{10d00}-\u{10d3f}\u{1e900}-\u{1e95f}\u{10f30}-\u{10fff}]/u;
const seg = typeof Intl !== 'undefined' && Intl.Segmenter ? new Intl.Segmenter(undefined, { granularity: 'grapheme' }) : null;
function pieces(t) {      /* joined scripts keep whole words, everything else comes apart by the letter */
  const out = [];
  for (const w of t.split(/(\s+)/)) { if (!w) continue; if (JOINED.test(w)) out.push(w); else if (seg) for (const s of seg.segment(w)) out.push(s.segment); else out.push(...w); }
  return out;
}
function enliven(box, text, focusable) {
  box.textContent = '';
  if (!focusable) box.append(el('span', { class: 'gone' }, text));
  for (const p of pieces(text)) {
    if (/^\s+$/.test(p)) { box.append(p); continue; }
    const c = el('span', { class: 'c' }, p);
    if (focusable) { c.tabIndex = 0; c.setAttribute('role', 'button'); c.setAttribute('aria-label', 'Poke ' + p); } else c.setAttribute('aria-hidden', 'true');
    box.append(c);
  }
}
function poke(c, font, base = '') {
  const m = FONT[font].moods, n = (+(c.dataset.mood ?? -1) + 1) % m.length; c.dataset.mood = n;
  c.style.fontFeatureSettings = [base, m[n]].filter(Boolean).join(',') || 'normal';
  c.classList.remove('jump'); void c.offsetWidth; c.classList.add('jump');
}
document.addEventListener('click', e => { const c = e.target.closest('.alive .c'); if (c) { const b = c.closest('.alive'); poke(c, b.dataset.alive, b.dataset.base || ''); } });
document.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && e.target.matches?.('.alive .c')) { e.preventDefault(); e.target.click(); } });
for (const t of $$('.title [data-alive], h2[data-alive], #fossils')) enliven(t, t.textContent);
{ const m = $$('.title [data-alive=R] .c'), start = ['"ss04","ss03"', '', '"ss03"', '"ss03"', '"ss05"', '"ss01"']; m.forEach((c, i) => { if (start[i]) { c.style.fontFeatureSettings = start[i]; c.dataset.mood = FONT.R.moods.indexOf(start[i]); } }); }
/* now and then something in the heap blinks */
setInterval(() => {
  if (calm.matches || document.hidden || scrollY > innerHeight) return;
  const awake = $$('.title .c').filter(c => /ss03/.test(c.style.fontFeatureSettings)); if (!awake.length) return;
  const c = pick(awake), was = c.style.fontFeatureSettings; c.style.fontFeatureSettings = was.replace(/"ss03",?/, '') || 'normal';
  setTimeout(() => { if (!/ss0[358]/.test(c.style.fontFeatureSettings)) c.style.fontFeatureSettings = was; }, 130);
}, 1900);

/* ---------- colour ---------- */
for (const h of $$('[data-pal]')) h.style.fontPalette = '--' + h.dataset.pal;
const mixed = $('#palettes').appendChild(document.createTextNode(''));
let flat = false;      /* true in Safari and on iPhones, which cannot draw gradients inside letters */
const blend = (a, b, t) => '#' + [1, 3, 5].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - t) + parseInt(b.slice(i, i + 2), 16) * t).toString(16).padStart(2, '0')).join('');
function mixRule(cols) {      /* flat Wodewose and Wuduwasa have a see-through halo and two more shades between the top and the foot of the ink */
  const w = flat ? [cols.w[0] + '8c', ...cols.w.slice(1), blend(cols.w[1], cols.w[2], 1 / 3), blend(cols.w[1], cols.w[2], 2 / 3)] : cols.w, list = a => a.map((c, i) => i + ' ' + c).join(',');
  mixed.data = '@font-palette-values --rx{font-family:"Ringmend Color";base-palette:0;override-colors:' + list(cols.r) + '}\n@font-palette-values --wx{font-family:"Wodewose Color";base-palette:0;override-colors:' + list(w) + '}\n@font-palette-values --ix{font-family:"Wuduwasa Color";base-palette:0;override-colors:' + list(w) + '}';
}
const hex = (h, s, l) => { l /= 100; const a = s / 100 * Math.min(l, 1 - l), f = n => { const k = (n + h / 30) % 12; return Math.round(255 * (l - a * Math.max(-1, Math.min(k - 3, 9 - k, 1)))).toString(16).padStart(2, '0'); }; return '#' + f(0) + f(8) + f(4); };
function newMix() {
  const h = Math.random() * 360, st = pick([25, 60, 120, 150]), b = i => { const q = (h + i * st) % 360; return [hex(q, 85, 52 + Math.random() * 8), hex((q + 18) % 360, 80, 24 + Math.random() * 10)]; };
  const bands = [0, 1, 2].flatMap(b); return { r: [hex((h + 40) % 360, 90, 93), ...bands, '#ffffff', '#120d17'], w: [hex((h + 30) % 360, 70, 86), bands[1], bands[0], bands[2], '#ffffff', '#120d17'] };
}

/* ---------- scenery, all of it glyphs ---------- */
{
  const SCENE = [ /* glyph, left %, bottom %, size, palette, tilt */
    ['🌲', -6, 12, .98, 'w2', -4], ['🌳', 5, 8, .8, 'r2', 0], ['🌲', 90, 10, 1.08, 'w2', 4], ['🌳', 80, 6, .82, 'r2', 3], ['🌲', 17, 14, .5, 'w4', 0], ['🌲', 73, 18, .52, 'w4', 0], ['🗑', 64, 22, .7, 'r1', 9], ['🦝', 47, 20, .92, 'r1', -4], ['🦉', 88, 72, .34, 'r5', 0]];
  $('#scene').append(...SCENE.map(([g, x, y, k, p, r]) => el('span', { 'aria-hidden': 'true', class: p[0] === 'r' ? 'rc' : 'wc', style: `left:${x}%;bottom:calc(${y}% + var(--lift));font-size:calc(var(--pile)*${k});font-palette:--${p};rotate:${r}deg` }, g)));
  $('#top').append(el('button', { type: 'button', class: 'wc moon', 'aria-label': 'Put the moon on the bench', style: 'font-palette:--w4', onclick: () => toBench('🌙', null, true) }, '🌙'));
}
/* ---------- the loose rubbish: circles that fall, roll, lean on each other and settle ---------- */
{
  const pit = $('#pit'), B = [], RUBBISH = [...'🥫🦴🐟🍕👢🧸🍄🕯🧦🍌🥡📼🍖🔑🎃💀🐚🦷🧲🎲🧤🍩🥐🌽🐌🐀☎📺🎈🍷🌶🥨🥾🦂🧦🥫🦴🐟'], BITS = [...'ÞæßQ&ЖΩ?!kRgSŒ@§8ðŠ¶ẞφЯ'];
  let W = 0, H = 0, R = 40, raf = 0, quiet = 0, held = null, seen = true;
  function measure() { const r = pit.getBoundingClientRect(); W = r.width; H = r.height; R = clamp(W / 34, 23, 46); }
  function add(g, x, y, vx = 0) {
    if (B.length > 92) { const o = B.shift(); o.e.remove(); }
    const f = pick(['R', 'R', 'W', 'I']), letter = g.length < 2 && /[\p{L}\p{N}\p{P}]/u.test(g), r = R * (.8 + Math.random() * .5), pal = f === 'R' ? pick([1, 1, 2, 4, 5, 5]) : f === 'W' ? pick([3, 3, 4]) : pick([3, 5]);
    const e = el('button', { type: 'button', tabIndex: -1, class: 'bit alive ' + CLS[f], style: `width:${2 * r}px;height:${2 * r}px;font-size:${2 * r * (letter ? 1.45 : 1.08)}px;font-palette:--${FONT[f].pre}${pal}` }, el('span', { class: 'c' }, g)); e.dataset.alive = f;
    const b = { e, r, x, y, px: x - vx, py: y, a: Math.random() * 60 - 30, w: 0 }; B.push(b); pit.append(e); e._b = b; return b;
  }
  function step() {
    const g = R * .016;
    for (const b of B) { if (b === held) { b.px = b.x; b.py = b.y; b.x += (held.tx - b.x) * .45; b.y += (held.ty - b.y) * .45; continue; } const vx = clamp((b.x - b.px) * .99, -R, R), vy = clamp((b.y - b.py) * .99, -R, R); b.px = b.x; b.py = b.y; b.x += vx; b.y += vy + g; b.on = false; }
    for (let k = 0; k < 6; k++) {
      for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) {
        const a = B[i], b = B[j], dx = b.x - a.x, dy = b.y - a.y, r = (a.r + b.r) * .93; if (dx > r || dx < -r || dy > r || dy < -r) continue; const d = Math.hypot(dx, dy) || .01; if (d >= r) continue;
        const nx = dx / d, ny = dy / d, q = (r - d) * .5, ia = a === held ? 0 : b === held ? 2 : 1, ib = 2 - ia; a.x -= nx * q * ia; a.y -= ny * q * ia; b.x += nx * q * ib; b.y += ny * q * ib; a.on = b.on = true;
        const t = ((b.x - b.px - a.x + a.px) * -ny + (b.y - b.py - a.y + a.py) * nx) * .14; if (a !== held) { a.px += ny * t; a.py -= nx * t; } if (b !== held) { b.px -= ny * t; b.py += nx * t; }
      }
      for (const b of B) { const r = b.r * .93; if (b.x < r) { b.x = r; } else if (b.x > W - r) b.x = W - r; if (b.y > H - r) { b.y = H - r; b.on = true; b.px += (b.x - b.px) * .09; } }
    }
    let v = 0; for (const b of B) { const vx = b.x - b.px, vy = b.y - b.py; v = Math.max(v, Math.abs(vx) + Math.abs(vy)); b.w = b.on ? b.w * .6 + vx / b.r * 22 * .4 : b.w * .995; b.a += b.w; } return v;
  }
  const place = () => { for (const b of B) b.e.style.transform = `translate(${(b.x - b.r).toFixed(1)}px,${(b.y - b.r).toFixed(1)}px) rotate(${b.a.toFixed(1)}deg)`; };
  let then = 0;
  function tick(now) { raf = 0; if (!seen || document.hidden) { then = 0; return; } const n = then ? clamp(Math.round((now - then) / 16.7), 1, 4) : 1; then = now; let v = 0; for (let i = 0; i < n; i++) v = step(); place(); quiet = v < .32 && !held ? quiet + 1 : 0; if (quiet < 40) raf = requestAnimationFrame(tick); else then = 0; }
  const wake = () => { quiet = 0; if (calm.matches && !held) { for (let i = 0; i < 700; i++) step(); place(); return; } raf = raf || requestAnimationFrame(tick); };
  function tip(n) { for (let i = 0; i < n; i++) add(Math.random() < .72 ? pick(RUBBISH) : pick(BITS), R + Math.random() * (W - 2 * R), -R - Math.random() * R * n * .55, (Math.random() - .5) * 3); wake(); }
  measure(); tip(clamp(Math.round(W / R * 1.5), 26, 54));
  $('#tip').onclick = () => tip(14);
  pit.addEventListener('pointerdown', e => { const b = e.target.closest('.bit')?._b; if (!b) return; const r = pit.getBoundingClientRect(); held = b; b.moved = 0; b.tx = e.clientX - r.left; b.ty = e.clientY - r.top; b.e.style.zIndex = 5; try { b.e.setPointerCapture(e.pointerId); } catch { /* synthetic pointer */ } wake(); });
  pit.addEventListener('pointermove', e => { if (!held) return; const r = pit.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top; held.moved += Math.hypot(x - held.tx, y - held.ty); held.tx = x; held.ty = y; wake(); });
  const drop = () => { if (!held) return; held.e.style.zIndex = ''; held = null; wake(); }; for (const t of ['pointerup', 'pointercancel']) pit.addEventListener(t, drop);
  pit.addEventListener('click', e => { const b = e.target.closest('.bit')?._b; if (b && b.moved > 12) { e.stopPropagation(); } else if (b) { b.py = b.y + R * .22; b.w = (Math.random() - .5) * 9; wake(); } }, true);
  addEventListener('keydown', e => { if (e.key.length !== 1 || e.ctrlKey || e.metaKey || e.altKey || e.key === ' ' || scrollY > innerHeight * .8 || !/^(BODY|HTML)$/.test(document.activeElement?.tagName || 'BODY')) return; add(e.key, W * (.2 + Math.random() * .6), -R, (Math.random() - .5) * 6); wake(); });
  new IntersectionObserver(es => { seen = es[0].isIntersecting; if (seen) wake(); }).observe($('#top'));
  document.addEventListener('visibilitychange', () => { if (!document.hidden) wake(); });
  addEventListener('resize', () => { const ow = W, oh = H; measure(); for (const b of B) { const k = W / (ow || W); b.x *= k; b.px = b.x; b.y += H - oh; b.py = b.y; } wake(); });
  window.__pit = B;
}
/* wallpaper goes up only as you come near it, so far-off scripts are not fetched early */
const near = new IntersectionObserver(es => { for (const e of es) if (e.isIntersecting) { near.unobserve(e.target); e.target.dispatchEvent(new Event('near')); } }, { rootMargin: '500px' });
for (const w of $$('.wall')) { w.addEventListener('near', () => { const a = pieces(w.dataset.wall).filter(c => c.trim()); let t = ''; const n = w.clientWidth * w.clientHeight / 5200 | 0; let last = ''; for (let i = 0; i < Math.min(n, 700); i++) { let c; do c = pick(a); while (c === last && a.length > 1); t += c + ' '; last = c; } w.replaceChildren(el('span', {}, t)); }, { once: true }); near.observe(w); }

/* ---------- the bench ---------- */
const START = { t: 'the raccoon has unionized the bins', f: 'R', c: 1, s: 0, a: 0, k: 9, l: 112, o: ['ss03'], i: '#1d1129', g: '#fff3fa', m: null };
let S = { ...START }, poking = false, breathing = false;
const stage = $('#stage'), poked = $('#poked'), box = $('#stagebox');
const say = (t, where = '#say') => { const s = $(where); s.textContent = t; clearTimeout(s._t); s._t = setTimeout(() => { if (s.textContent === t && where === '#say') s.textContent = ''; }, 9000); };
const roomy = () => {      /* the biggest size at which the text about fills the bench */
  const w = box.clientWidth * .93, h = Math.min(innerHeight * (innerWidth < 640 ? .44 : .62), 544) * .9, n = Math.max(4, pieces(S.t).length), long = Math.max(3, ...S.t.split(/\s+/).map(x => pieces(x).length)), wide = /[\u2e80-\u9fff\uac00-\ud7a3]|[\u{12000}-\u{1467f}\u{17000}-\u{18cff}\u{1f300}-\u{1faff}\u{20000}-\u{3ffff}]/u.test(S.t) ? 1.02 : .5 + S.k / 100;
  return Math.round(clamp(Math.min(Math.sqrt(w * h / (n * wide * S.l / 100)) * .86, w / (long * wide)), 26, 420));
};
const lum = h => { const v = [1, 3, 5].map(i => { const c = parseInt(h.slice(i, i + 2), 16) / 255; return c <= .04 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4; }); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; };
function plain() { S.c = -1; const a = lum(S.i), b = lum(S.g); if ((Math.max(a, b) + .05) / (Math.min(a, b) + .05) < 3.2) S.i = b > .3 ? '#1d1129' : '#fff1e6'; }
const featList = () => S.o.map(f => '"' + f + '"').join(',');
const palName = () => S.c === 'x' ? 'Your own mix' : S.c < 0 ? 'Plain ink' : FONT[S.f].pals[S.c][0];
function fit() { stage.style.height = 'auto'; stage.style.height = stage.scrollHeight + 'px'; }
function css() {      /* one set of declarations, used by the bench, the picture and the clipboard */
  const F = FONT[S.f], o = {};
  o['font-family'] = S.c === -1 ? `"${F.name}"` : `"${F.name} Color","${F.name}"`;
  if (S.c !== -1) o['font-palette'] = F.dash + S.c;
  o['font-size'] = S.s + 'px'; o['line-height'] = (S.l / 100).toFixed(2); o['letter-spacing'] = (S.k / 100).toFixed(2) + 'em';
  o['font-feature-settings'] = featList() || 'normal'; if (S.c === -1) o['font-variation-settings'] = `"${F.axis}" ${S.a}`;
  o.color = S.i; return o;
}
function draw() {
  const F = FONT[S.f], o = css();
  for (const e of [stage, poked]) { for (const p of ['font-palette', 'font-variation-settings']) e.style.removeProperty(p); for (const [k, v] of Object.entries(o)) e.style.setProperty(k, v); }
  box.style.setProperty('--ground', S.g);
  if (stage.value !== S.t) stage.value = S.t;
  if (poking) { poked.dataset.alive = S.f; poked.dataset.base = featList(); if (poked._t !== S.t) { enliven(poked, S.t, true); poked._t = S.t; } else for (const c of $$('.c', poked)) c.style.fontFeatureSettings = [featList(), F.moods[+(c.dataset.mood ?? -1)]].filter(Boolean).join(',') || 'normal'; }
  fit();
  $('#size').value = S.s; $('#axis').value = S.a; $('#track').value = S.k; $('#lead').value = S.l; $('#inkcol').value = S.i; $('#ground').value = S.g;
  $('#size_').textContent = S.s; $('#axis_').textContent = S.a; $('#track_').textContent = S.k; $('#lead_').textContent = S.l; $('#axname').textContent = F.axname;
  keep.set('bench', S);
}
function controls() {      /* rebuilt when the typeface changes, because each has habits of its own */
  const F = FONT[S.f];
  $('#fontpick').replaceChildren(...ALLF.map(f => radio('font', f, S.f === f, [FONT[f].name], () => setFont(f), `font-family:"${FONT[f].name}";font-variation-settings:"MEND" 0,"BLED" 0`)));
  $('#palpick').replaceChildren(radio('pal', '-1', S.c === -1, [swatch('var(--milk)'), 'Plain ink'], () => { plain(); draw(); }), ...F.pals.map((p, i) => radio('pal', i, S.c === i, [swatch(`conic-gradient(${p[1]} 0 33%,${p[2]} 0 66%,${p[3]} 0)`), p[0]], () => { S.c = i; stopBreathing(); if (!GROUNDS[F.pre + i].includes(S.g)) S.g = GROUNDS[F.pre + i][0]; draw(); })), radio('pal', 'x', S.c === 'x', [swatch('conic-gradient(red,yellow,lime,aqua,blue,magenta,red)'), 'Mix me a new one'], mix, '', mix));
  $('#feats').replaceChildren(...F.feats.map(([t, n]) => check(n, S.o.includes(t), on => { S.o = on ? [...S.o, t] : S.o.filter(x => x !== t); draw(); })));
}
const swatch = bg => el('i', { class: 'sw', style: 'background:' + bg, 'aria-hidden': 'true' });
function radio(name, value, on, kids, change, style = '', again) { const i = el('input', { type: 'radio', name, value, checked: on, onchange: change }); if (again) i.addEventListener('click', () => { if (i._was) again(); i._was = i.checked; }); return el('label', { class: 'pick', style }, i, ...kids); }
function check(label, on, change) { const i = el('input', { type: 'checkbox', checked: on, onchange: e => { change(e.target.checked); mark.textContent = e.target.checked ? '☑' : '☐'; } }), mark = el('i', { 'aria-hidden': 'true' }, on ? '☑' : '☐'); return el('label', { class: 'pick' }, i, mark, label); }
function setFont(f) { S.f = f; S.o = S.o.filter(x => FONT[f].feats.some(q => q[0] === x)); if (S.c >= 0) { const g = GROUNDS[FONT[f].pre + S.c]; if (!g.includes(S.g)) S.g = g[0]; } S.a = 0; controls(); draw(); }
let mixing = false;
function mix() { if (mixing) return; mixing = true; setTimeout(() => mixing = false, 60); S.m = newMix(); mixRule(S.m); S.c = 'x'; S.g = pick(['#ffffff', '#1d1129', '#fff3d6', '#ece6ff']); stopBreathing(); draw(); }
function stopBreathing() { if (breathing) { breathing = false; box.classList.remove('breathe'); $('#breathe').setAttribute('aria-pressed', 'false'); $('#breathe').textContent = 'Let it breathe'; } }
stage.addEventListener('input', () => { S.t = stage.value; fit(); keep.set('bench', S); });
for (const [id, k] of [['size', 's'], ['axis', 'a'], ['track', 'k'], ['lead', 'l']]) $('#' + id).addEventListener('input', e => {
  S[k] = +e.target.value;
  if (k === 'a') { stopBreathing(); if (S.c !== -1) { plain(); say(FONT[S.f].axname + ' works on plain ink, so the color came off.'); controls(); } }
  draw();
});
$('#inkcol').addEventListener('input', e => { S.i = e.target.value; if (S.c !== -1) { S.c = -1; controls(); } draw(); });
$('#ground').addEventListener('input', e => { S.g = e.target.value; draw(); });
$('#throw').onclick = () => { let p; do p = pick(POCKET ? PHRASES.filter(q => !/[一-鿿가-힯ऀ-ॿ]/.test(q[1])) : PHRASES); while (p[1] === S.t); S.t = p[1]; S.f = p[0]; S.o = [...p[2]]; if (S.c >= 0) S.g = pick(GROUNDS[FONT[S.f].pre + S.c]); S.s = roomy(); controls(); draw(); };
$('#shuffle').onclick = () => {
  S.f = pick(ALLF); const F = FONT[S.f]; S.o = F.feats.filter(() => Math.random() < .28).map(f => f[0]).filter((f, i, a) => !(f === 'ss05' && S.f === 'R' && a.includes('ss03')) && !(f === 'ss07'));
  if (Math.random() < .3) { S.c = -1; [S.i, S.g] = pick(INKS); S.a = Math.random() * 101 | 0; } else { S.c = Math.random() * 6 | 0; S.g = pick(GROUNDS[F.pre + S.c]); S.a = 0; stopBreathing(); }
  S.k = pick([0, 0, 0, -3, 4, 10]); S.l = pick([92, 100, 108, 108, 124]); S.s = clamp(Math.round(roomy() * (.6 + Math.random() * .7)), 24, 420); controls(); draw();
};
$('#breathe').onclick = e => {
  if (calm.matches) { say('Your device asks for less motion, so it is holding still.'); return; }
  breathing = !breathing; if (breathing && S.c !== -1) { plain(); say('Breathing moves the ' + FONT[S.f].axname.toLowerCase() + ' axis, which works on plain ink.'); controls(); draw(); }
  box.classList.toggle('breathe', breathing); e.target.setAttribute('aria-pressed', breathing); e.target.textContent = breathing ? 'Hold still' : 'Let it breathe';
};
$('#poke').onclick = e => {
  poking = !poking; e.target.setAttribute('aria-pressed', poking); e.target.textContent = poking ? 'Go back to typing' : 'Poke the letters'; stage.hidden = poking; poked.hidden = !poking; poked._t = null; draw();
  say(poking ? 'Each letter has moods. Poke one to see the next.' : '');
};
async function clip(t, done) { try { await navigator.clipboard.writeText(t); say(done); } catch { const a = el('textarea', { value: t, style: 'position:fixed;opacity:0' }); document.body.append(a); a.select(); const ok = document.execCommand('copy'); a.remove(); say(ok ? done : 'This browser would not copy. Try a long press on the text.'); } }
$('#css').onclick = () => {
  const F = FONT[S.f], o = css(), file = F.name + (S.c === -1 ? '-Variable.ttf' : flat ? '-ColorFlat.ttf' : '-Color.ttf');
  let t = `@font-face{font-family:"${F.name}${S.c === -1 ? '' : ' Color'}";src:url("${file}")}\n` + (S.c === -1 ? '' : flat ? `/* ${F.name}-Color.ttf has gradients, for Chrome and Firefox */\n` : `/* Safari and iPhones need ${F.name}-ColorFlat.ttf instead */\n`);
  if (S.c === 'x') t += `@font-palette-values ${F.dash}x{font-family:"${F.name} Color";override-colors:${S.m[F.pre === 'r' ? 'r' : 'w'].map((c, i) => i + ' ' + c).join(',')}}\n`; else if (S.c >= 0) t += `@font-palette-values ${F.dash}${S.c}{font-family:"${F.name} Color";base-palette:${S.c}} /* ${F.pals[S.c][0]} */\n`;
  t += '.mess{\n' + Object.entries(o).map(([k, v]) => `  ${k}:${v};`).join('\n') + `\n  background:${S.g};\n}`; clip(t, 'CSS copied. It names the font file it needs.');
};
const pack = o => btoa(String.fromCharCode(...new TextEncoder().encode(JSON.stringify(o)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''), unpack = s => JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0))));
$('#link').onclick = () => { const h = '#m=' + pack(S); try { history.replaceState(null, '', h); } catch { /* some frames forbid it */ } clip(location.href.split('#')[0] + h, 'Link copied. It opens this page with your mess on the bench.'); };
$('#print').onclick = () => window.print();

/* a picture of the bench: the text goes into an SVG with the font files folded inside, then onto a canvas */
const bytes = {};
function fontData(name) {
  if (bytes[name]) return bytes[name];
  const js = () => new Promise((ok, no) => { if (window.MIDDEN_FONTS?.[name]) return ok(window.MIDDEN_FONTS[name]); const s = el('script', { src: 'fonts/' + name + '.js' }); s.onload = () => ok(window.MIDDEN_FONTS[name]); s.onerror = () => no(new Error('no ' + name)); document.head.append(s); });
  return bytes[name] = window.MIDDEN_FONTS?.[name] ? Promise.resolve(window.MIDDEN_FONTS[name]) : location.protocol === 'file:' ? js() : fetch('fonts/' + name + '.woff2').then(r => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); }).then(b => { let s = ''; const u = new Uint8Array(b); for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode(...u.subarray(i, i + 32768)); return btoa(s); });
}
/* claude.ai shows artifacts in a frame that has no downloads, printing or links of its own, and offers a way to save instead. Everywhere else host is null */
const host = window.claude?.use ? window.claude : null;
if (host) $('#print').hidden = $('#link').hidden = true;
async function download(blob, name) {
  if (host) { const d = await host.use('downloads'); if (!d) throw new Error('nowhere to save'); await d.save({ filename: name, data: blob }); return; }
  const a = el('a', { href: URL.createObjectURL(blob), download: name }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 20000);
}
const inRanges = (c, r) => r.some(([a, b]) => c >= a && c <= b);
const sliced = () => [...$('#faces').textContent.matchAll(/font-family:\s*['"]([^'"]+)['"][^}]*?(?:url\(fonts\/([\w-]+)\.woff2\)|url\(data:[^)]*\))[^}]*?unicode-range:([^}]+)\}/g)].map(m => ({ family: m[1], file: m[2] || null, r: m[3].split(',').map(x => { const [a, b] = x.trim().slice(2).split('-').map(y => parseInt(y, 16)); return [a, b ?? a]; }) }));
/* A sign on a dotted circle would make the browser try one slice after another, because nearly every slice has that circle. So this names the slice that the sign is in */
let slices = null; const asked = new Set();
function slot(f, c) {
  const n = FONT[f].name, q = POCKET ? null : (slices ??= sliced()).filter(q => q.family === n && inRanges(c, q.r)).pop(); if (!q?.file || q.file.endsWith('-core')) return `"${n}"`;
  if (!asked.has(q.file)) { asked.add(q.file); document.head.append(el('style', {}, `@font-face{font-family:"${q.file}";src:url(fonts/${q.file}.woff2) format("woff2");font-display:swap}`)); }
  return `"${q.file}","${n}"`;
}
$('#save').onclick = async e => {
  const btn = e.target, F = FONT[S.f]; btn.disabled = true; say('Setting the type for your picture. This takes a few seconds.');
  try {
    const ranges = sliced(), need = new Set(), odd = new Set(), src = (poking ? poked.textContent : S.t);
    for (const ch of src) {
      const c = ch.codePointAt(0); if (c < 33) continue; const fams = S.c === -1 ? [F.name] : [F.name + ' Color', F.name]; let hit = null;
      for (const fam of fams) { hit = ranges.filter(q => q.family === fam && inRanges(c, q.r)).pop(); if (hit) break; }      /* where slices overlap, the last one declared wins */
      if (hit?.file) { if (location.protocol === 'file:' && !/-(core|color|flat)$/.test(hit.file)) odd.add(ch); else need.add(hit.file + '|' + hit.family); }
    }
    let faces = ''; for (const n of need) { const [file, fam] = n.split('|'); faces += `@font-face{font-family:"${fam}";src:url(data:font/woff2;base64,${await fontData(file)})}`; }
    if (POCKET) faces = $('#faces').textContent;
    const w = Math.ceil(box.clientWidth), k = Math.min(3, Math.max(2, 2400 / w));
    const clone = el('div', {}); if (poking) clone.append(...[...poked.childNodes].map(n => n.cloneNode(true))); else clone.textContent = S.t;
    const o = { ...css(), 'white-space': 'pre-wrap', 'overflow-wrap': 'anywhere', padding: '.35em .42em .4em', 'box-sizing': 'border-box', width: w + 'px', background: S.g, margin: '0' };
    clone.setAttribute('xmlns', 'http://www.w3.org/1999/xhtml'); clone.style.cssText = Object.entries(o).map(([a, b]) => a + ':' + b).join(';');
    const probe = clone.cloneNode(true); probe.style.cssText += ';position:absolute;left:0;top:0;visibility:hidden'; box.append(probe); const h = Math.ceil(probe.getBoundingClientRect().height) + 6; probe.remove();
    const pal = $('#palettes').textContent, body = new XMLSerializer().serializeToString(clone);
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${w * k}" height="${h * k}" viewBox="0 0 ${w} ${h}"><style>${faces}${pal}.c{display:inline-block;white-space:pre}</style><foreignObject width="${w}" height="${h}">${body}</foreignObject></svg>`;
    const img = new Image(); img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); await img.decode(); await new Promise(r => setTimeout(r, 700));
    const cv = el('canvas', { width: w * k, height: h * k }), g = cv.getContext('2d'); g.drawImage(img, 0, 0, cv.width, cv.height); await new Promise(r => setTimeout(r, 250)); g.fillStyle = S.g; g.fillRect(0, 0, cv.width, cv.height); g.drawImage(img, 0, 0, cv.width, cv.height);
    let blob = null; try { blob = await new Promise(r => cv.toBlob(r, 'image/png')); } catch { /* the browser will not hand the pixels back */ }
    const give = async (b, n, done) => { try { await download(b, n); say(done); } catch { say('It was not saved.'); } };
    if (blob) await give(blob, 'midden.png', odd.size ? 'Saved, but opened from a disk this page can only fold in the letters, symbols and emoji. These may look different: ' + [...odd].slice(0, 12).join(' ') : 'Picture saved.'); else await give(new Blob([svg], { type: 'image/svg+xml' }), 'midden.svg', 'This browser keeps the pixels to itself, so you have an SVG file instead.');
  } catch (x) { console.warn(x); say('The font files could not be read, so no picture. Printing to PDF works from here.'); }
  btn.disabled = false;
};
function toBench(text, font, add) {
  if (add) S.t = (S.t.trim() ? S.t.replace(/\s+$/, '') + ' ' : '') + text; else { S.t = text; S.s = 0; }
  if (font && font !== S.f) { S.f = font; S.o = S.o.filter(x => FONT[font].feats.some(q => q[0] === x)); }
  if (!S.s || add) S.s = roomy(); controls(); draw(); $('#mess').scrollIntoView({ behavior: calm.matches ? 'auto' : 'smooth' }); say(add ? 'It landed at the end of your text.' : 'On the bench.');
}
function load() {
  let m = location.hash.match(/^#m=([\w-]+)$/), got = null; if (m) try { got = unpack(m[1]); } catch { /* a broken link just opens the page */ }
  got = got || keep.get('bench'); if (got && typeof got.t === 'string' && FONT[got.f]) { S = { ...START, ...got }; S.o = (Array.isArray(S.o) ? S.o : []).filter(x => FONT[S.f].feats.some(q => q[0] === x)); const ok = v => /^#[0-9a-f]{6}$/i.test(v); if (!ok(S.i)) S.i = START.i; if (!ok(S.g)) S.g = START.g; for (const k of ['s', 'a', 'k', 'l']) S[k] = +S[k] || 0; if (S.c === 'x') { if (S.m?.r?.every(ok) && S.m?.w?.every(ok)) mixRule(S.m); else S.c = 1; } else S.c = clamp(+S.c | 0, -1, 5); }
  if (!S.s) S.s = roomy(); controls(); draw(); if (m) setTimeout(() => $('#mess').scrollIntoView(), 50);
}
load(); addEventListener('resize', fit); window.MIDDEN_KIND?.then(k => { flat = k === 'flat'; if (S.m) mixRule(S.m); }); document.fonts?.addEventListener?.('loadingdone', fit); addEventListener('hashchange', () => { if (/^#m=/.test(location.hash)) load(); });

/* ---------- painting ---------- */
{
  const cv = $('#canvas'), g = cv.getContext('2d'), PAPER = '#fff7e0'; let strokes = [], live = null, brush = 'tail', pal = 1, fat = 38, dpr = 1, W = 0, H = 0, raf = 0;
  const under = document.createElement('canvas'), u = under.getContext('2d'), wet = document.createElement('canvas'), q = wet.getContext('2d');
  const RAMP = [['#f4e9d8', '#2a2230', '#7e6a8c', '#17121d'], ['#ffe3f6', '#ff4fa3', '#9b5de5', '#00c2a8'], ['#e9ffb0', '#1e6b2e', '#a3e635', '#0f7a4a'], ['#b8f2ff', '#3a0ca3', '#4361ee', '#f72585'], ['#ffffff', '#e40303', '#e0b400', '#24408e', '#ff8c00', '#008026', '#732982'], ['#ffe8c2', '#d00000', '#f48c06', '#6a040f']];
  const STAMPS = [...'🦝🗑🦴🐟🍄🌙🧦🐾💀🥫🍕🧸🦉🌲❦☾✶🕯👁🍌'];
  const even = (p, step) => { const o = [p[0]]; let need = step; for (let i = 1; i < p.length; i++) { let a = p[i - 1]; const b = p[i]; let d = Math.hypot(b[0] - a[0], b[1] - a[1]); while (d >= need && d > 0) { const t = need / d; a = [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; o.push(a); d -= need; need = step; } need -= d; } if (o.length < 2) o.push([p[0][0] + .6, p[0][1] + .4]); return o; };
  const smooth = p => { let a = p; for (let k = 0; k < 2; k++) a = a.map((c, i) => i && i < a.length - 1 ? [(a[i - 1][0] + c[0] * 2 + a[i + 1][0]) / 4, (a[i - 1][1] + c[1] * 2 + a[i + 1][1]) / 4] : c); return a; };
  const noise = (s, i) => { const x = Math.sin(s * 91.7 + i * 12.9898) * 43758.5453; return x - Math.floor(x); };
  const wave = (s, x) => { const i = Math.floor(x), f = x - i, t = f * f * (3 - 2 * f); return (noise(s, i) * (1 - t) + noise(s, i + 1) * t) * 2 - 1; };
  function tail(c, s) {      /* root, belly, tip: the rings are measured from the end, so the tail follows your hand */
    const p = smooth(even(s.p, 3)), n = p.length, L = (n - 1) * 3, h = s.fat / 2, C = RAMP[s.pal], pitch = Math.max(9, h * 1.15), hues = C.length - 1;
    const wide = d => { const e = L - d; return h * (.62 + .38 * Math.sin(Math.min(1, d / (L * .34 + h)) * 1.571)) * (.3 + .78 * Math.sin(Math.min(1, e / Math.min(L * .5 + h, h * 5)) * 1.571)) * (.93 + .13 * (1 - ((e / pitch) % 1))); };
    const at = d => { const q = clamp(d / 3, 0, n - 1), i = Math.min(n - 2, Math.floor(q)), f = q - i, a = p[Math.max(0, i - 2)], b = p[Math.min(n - 1, i + 3)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [p[i][0] + (p[i + 1][0] - p[i][0]) * f, p[i][1] + (p[i + 1][1] - p[i][1]) * f, (b[0] - a[0]) / l, (b[1] - a[1]) / l]; };
    const side = (d, u) => { const [x, y, tx, ty] = at(d), w = wide(d) * (1 + .055 * wave(s.seed + u, d / 7)); return [x - ty * w * u, y + tx * w * u]; };
    const hem = (d, dir) => { const [x, y, tx, ty] = at(d), w = wide(d), o = []; for (let k = 0; k <= 8; k++) { const u = (k / 4 - 1) * dir, z = (1 - u * u) * .55 * w + (k % 2 ? .13 : -.05) * w; o.push([x - ty * w * u * 1.02 + tx * z, y + tx * w * u * 1.02 + ty * z]); } return o; };      /* a hem that sags towards the tip */
    const patch = (a, b, fill) => { const o = [...hem(a, 1).reverse()]; for (let d = a; d < b; d += 4) o.push(side(d, -1)); o.push(...hem(b, 1)); for (let d = b; d > a; d -= 4) o.push(side(d, 1)); c.fillStyle = fill; c.beginPath(); o.forEach((q, i) => i ? c.lineTo(...q) : c.moveTo(...q)); c.closePath(); c.fill(); };
    const rings = Math.min(7, Math.floor(L * .82 / pitch)), body = L - rings * pitch, r0 = at(0); c.fillStyle = C[1]; c.beginPath(); c.arc(r0[0], r0[1], wide(0) * 1.02, 0, 7); c.fill();
    const tipAt = at(L), tw = wide(L); c.fillStyle = C[1 + (0 % hues)]; c.beginPath(); c.moveTo(tipAt[0] - tipAt[3] * tw, tipAt[1] + tipAt[2] * tw); c.quadraticCurveTo(tipAt[0] + tipAt[2] * tw * 3.4, tipAt[1] + tipAt[3] * tw * 3.4, tipAt[0] + tipAt[3] * tw, tipAt[1] - tipAt[2] * tw); c.closePath(); c.fill();
    for (let k = 0; k < rings; k++) { const b = L - k * pitch, a = b - pitch; patch(a - 1, b, k % 2 ? C[0] : C[1 + (k >> 1) % hues]); }
    patch(0, body, C[1]); c.strokeStyle = C[0]; c.lineCap = 'round'; c.globalAlpha = .5; for (let k = 0; k < body / (h * 1.5); k++) { const d = body * (.06 + .86 * noise(s.seed, 200 + k)), u = noise(s.seed, 300 + k) * 1.3 - .65, w = wide(d); c.lineWidth = Math.max(.8, h * .045); c.beginPath(); for (let i = 0; i <= 4; i++) { const q = at(d + i * h * .09), m = w * (u + i * .025); c[i ? 'lineTo' : 'moveTo'](q[0] - q[3] * m, q[1] + q[2] * m); } c.stroke(); } c.globalAlpha = 1;
  }
  function nib(c, s) {      /* flat pen held at 40 degrees, with the slits where the ink runs out */
    const p = smooth(even(s.p, 3)), n = p.length, L = n * 3, h = s.fat / 2, C = RAMP[s.pal], ux = Math.cos(.698), uy = -Math.sin(.698), X = p.map((v, i) => { const w = h * (1 + .07 * (noise(s.seed, i >> 3) - .5)); return [[v[0] - ux * w, v[1] - uy * w], [v[0] + ux * w, v[1] + uy * w]]; });
    const gr = c.createLinearGradient(p[0][0], p[0][1], p[n - 1][0], p[n - 1][1]); gr.addColorStop(0, C[1]); gr.addColorStop(1, C[3]); c.fillStyle = c.strokeStyle = gr; c.lineWidth = Math.max(2, h * .16); c.lineJoin = 'round';
    for (let i = 0; i < n - 1; i++) { c.beginPath(); c.moveTo(...X[i][0]); c.lineTo(...X[i][1]); c.lineTo(...X[i + 1][1]); c.lineTo(...X[i + 1][0]); c.closePath(); c.fill(); c.stroke(); }
    if (L > h * 3) { c.save(); c.globalCompositeOperation = 'destination-out'; c.lineCap = 'round'; for (let k = 0; k < 4; k++) { const at = noise(s.seed, 50 + k) * 1.5 - .75, from = Math.floor(n * (.35 + .4 * noise(s.seed, 60 + k))), top = Math.max(1, h * (.05 + .07 * noise(s.seed, 70 + k))); for (let i = from; i < n - 1; i++) { c.lineWidth = top * ((i - from) / (n - from)) + .3; c.beginPath(); c.moveTo(p[i][0] + ux * h * at, p[i][1] + uy * h * at); c.lineTo(p[i + 1][0] + ux * h * at, p[i + 1][1] + uy * h * at); c.stroke(); } } c.restore();
      const a = p[Math.max(0, n - 6)], b = p[n - 1], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; c.fillStyle = C[2]; for (let k = 0; k < s.speck; k++) { const d = h * (1.1 + 2.6 * noise(s.seed, 80 + k)), r = (noise(s.seed, 90 + k) - .5) * 1.6, dx = (b[0] - a[0]) / l, dy = (b[1] - a[1]) / l; c.beginPath(); c.ellipse(b[0] + (dx * Math.cos(r) - dy * Math.sin(r)) * d, b[1] + (dy * Math.cos(r) + dx * Math.sin(r)) * d, h * .05 + h * .16 * noise(s.seed, 100 + k), h * .05 + h * .1 * noise(s.seed, 110 + k), Math.atan2(dy, dx), 0, 7); c.fill(); } }
  }
  function eyes(c, s) { const p = even(s.p, s.fat * 2.5); p.forEach(([x, y], i) => { const r = s.fat * .42, C = RAMP[s.pal], tilt = (noise(s.seed, i) - .5) * .7, look = noise(s.seed, i + 40) * 6.28; c.save(); c.translate(x, y); c.rotate(tilt); for (const k of [-1, 1]) { c.fillStyle = '#fff'; c.strokeStyle = C[1]; c.lineWidth = r * .22; c.beginPath(); c.arc(k * r * 1.05, 0, r, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#120d17'; c.beginPath(); c.arc(k * r * 1.05 + Math.cos(look) * r * .36, Math.sin(look) * r * .36, r * .48, 0, 7); c.fill(); } c.restore(); }); }
  function stamp(c, s) { const p = even(s.p, s.fat * 2.4); p.forEach(([x, y], i) => { const C = RAMP[s.pal]; c.save(); c.translate(x, y); c.rotate((noise(s.seed, i) - .5) * .9); c.font = `${s.fat * 2.4}px "${FONT[ALLF[s.seed * 7 % 3 | 0]].name}"`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = C[1 + (noise(s.seed, i + 9) * (C.length - 1) | 0)]; c.fillText(STAMPS[(noise(s.seed, i + 20) * STAMPS.length) | 0], 0, 0); c.restore(); }); }
  const INK = { tail, nib, eyes, stamp };
  function lay(c, s) { if (s.b === 'nib') { q.setTransform(1, 0, 0, 1, 0, 0); q.clearRect(0, 0, wet.width, wet.height); q.setTransform(dpr, 0, 0, dpr, 0, 0); nib(q, s); c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(wet, 0, 0); c.restore(); } else INK[s.b](c, s); }
  function base() { u.setTransform(1, 0, 0, 1, 0, 0); u.fillStyle = PAPER; u.fillRect(0, 0, under.width, under.height); u.setTransform(dpr, 0, 0, dpr, 0, 0); for (const s of strokes) lay(u, s); }
  function show() { raf = 0; g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(under, 0, 0); g.setTransform(dpr, 0, 0, dpr, 0, 0); if (live) lay(g, live); else if (!strokes.length) { g.fillStyle = '#d9c48e'; g.font = `${Math.min(64, W / 9)}px "Ringmend"`; g.textAlign = 'center'; g.fillText('drag here', W / 2, H / 2); } }
  const ask = () => { raf = raf || requestAnimationFrame(show); };
  function size() { const r = cv.getBoundingClientRect(); if (!r.width) return; dpr = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; for (const c of [cv, under, wet]) { c.width = W * dpr; c.height = H * dpr; } base(); ask(); }
  const at = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  cv.addEventListener('pointerdown', e => { if (e.button > 0) return; try { cv.setPointerCapture(e.pointerId); } catch { /* synthetic pointer */ } live = { b: brush, pal, fat, seed: Math.random() * 1000, speck: 3 + Math.random() * 6 | 0, p: [at(e)] }; ask(); });
  cv.addEventListener('pointermove', e => { if (!live) return; for (const v of (e.getCoalescedEvents?.().length ? e.getCoalescedEvents() : [e])) { const a = at(v), b = live.p[live.p.length - 1]; if (Math.hypot(a[0] - b[0], a[1] - b[1]) > 1.5) live.p.push(a); } ask(); });
  const lift = () => { if (!live) return; strokes.push(live); lay(u, live); live = null; ask(); }; cv.addEventListener('pointerup', lift); cv.addEventListener('pointercancel', lift);
  const BR = [['tail', 'Raccoon tail'], ['nib', 'Broad nib'], ['eyes', 'Googly eyes'], ['stamp', 'Rubbish stamps']];
  $('#brushpick').append(...BR.map(([b, n]) => radio('brush', b, b === brush, [n], () => { brush = b; })));
  $('#paintpick').append(...FONT.R.pals.map((p, i) => radio('paint', i, i === pal, [swatch(`conic-gradient(${p[1]} 0 33%,${p[2]} 0 66%,${p[3]} 0)`), p[0]], () => { pal = i; })));
  const f = $('#fat'); f.oninput = () => { fat = +f.value; $('#fat_').textContent = fat; }; f.oninput();
  $('#undo').onclick = () => { strokes.pop(); base(); ask(); }; $('#wipe').onclick = () => { strokes = []; base(); ask(); };
  $('#keep').onclick = () => cv.toBlob(b => download(b, 'midden-painting.png').catch(() => {}), 'image/png');
  addEventListener('resize', size); document.fonts.load('20px Ringmend', 'drag here').then(size, size); size();
  window.__paint = { strokes: () => strokes.length };
}

/* ---------- tongues ---------- */
{
  const lim = t => !POCKET || [...t].every(c => c <= ' ' || inRanges(c.codePointAt(0), POCKET.ranges)), rtl = /[\u0590-\u08ff\ufb1d-\ufefc]|[\u{10800}-\u{10fff}\u{1e800}-\u{1efff}]/u;
  const COL = ['#ffe06b', '#ff8cc3', '#9ff0d0', '#ffffff', '#c9b8ff', '#ffb36b']; let set = 'rac', fnt = 'R';
  const sets = { rac: ['Raccoon, forty times', D.raccoon], old: ['Old texts', D.old], aut: ['What languages call themselves', D.autonyms], inv: ['Invented scripts', D.invented] };
  const face = () => `font-family:"${FONT[fnt].name}";font-variation-settings:${STILL}`;
  function fill() {
    const box = $('#tongue');
    if (set === 'old' || set === 'inv') box.replaceChildren(el('ul', { class: 'lines' }, ...sets[set][1].filter(x => lim(x[2])).map(([n, l, t, note], i) => el('li', {}, el('button', { type: 'button', lang: l, dir: rtl.test(t) ? 'rtl' : 'ltr', style: `--c:${COL[i % 6]};${face()}`, onclick: () => toBench(t, fnt) }, t), el('span', {}, n + '. ' + note + '.')))));
    else box.replaceChildren(el('div', { class: 'pile' }, ...sets[set][1].filter(x => lim(x[2])).map(([n, l, t], i) => { const k = [...t].length, s = clamp(5.4 - k * .22, 2, 4.8) * (.8 + .5 * ((i * 7919) % 13) / 13); return el('button', { type: 'button', lang: l || 'und', dir: rtl.test(t) ? 'rtl' : 'ltr', title: n, style: `--c:${COL[i * 5 % 6]};font-size:clamp(1.7rem,${(s * 2.1).toFixed(1)}vw,${s.toFixed(1)}rem);${face()};transform:rotate(${((i * 37) % 11 - 5) * .7}deg);${l === 'mn' ? 'writing-mode:vertical-lr' : ''}`, onclick: () => toBench(t, fnt) }, t, el('small', { lang: 'en', dir: 'ltr' }, n)); })));
  }
  $('#tonguepick').append(...Object.entries(sets).map(([k, v]) => radio('tongue', k, k === set, [v[0]], () => { set = k; fill(); })), ...ALLF.map(f => radio('tonguefont', f, f === fnt, ['in ' + FONT[f].name], () => { fnt = f; fill(); })));
  const t = $('#tongue'); t.style.minHeight = '20rem'; t.addEventListener('near', () => { t.style.minHeight = ''; fill(); }, { once: true }); near.observe(t);
}

/* ---------- the whole heap ---------- */
{
  const grid = $('#grid'), inn = $('#in'), found = $('#found'), sel = $('#blk'), qi = $('#q'); let names = null, src = null, view = [], cur = 0, cell = 64, cols = 8, gf = 'R', here = '';
  const okc = c => !POCKET || inRanges(c, POCKET.ranges), ALL = (() => { let n = 0; for (const [, r] of D.blocks) for (const [a, b] of r) n += b - a + 1; const o = new Uint32Array(n); let i = 0; for (const [, r] of D.blocks) for (const [a, b] of r) for (let c = a; c <= b; c++) o[i++] = c; return POCKET ? o.filter(okc) : o; })();
  const blockOf = c => { for (const [n, r] of D.blocks) if (c >= r[0][0] && c <= r[r.length - 1][1] && (!priv(c) || inRanges(c, r))) return n; return ''; }, U = c => 'U+' + c.toString(16).toUpperCase().padStart(4, '0'), priv = c => c >= 0xe000 && c <= 0xf8ff || c >= 0xf0000, mark = c => inRanges(c, D.marks), shown = c => (mark(c) ? '◌' : '') + String.fromCodePoint(c);
  const JL = 'G,GG,N,D,DD,R,M,B,BB,S,SS,,J,JJ,C,K,T,P,H'.split(','), JV = 'A,AE,YA,YAE,EO,E,YEO,YE,O,WA,WAE,OE,YO,U,WEO,WE,WI,YU,EU,YI,I'.split(','), JT = ',G,GG,GS,N,NJ,NH,D,L,LG,LM,LB,LS,LT,LP,LH,M,B,BS,S,SS,NG,J,C,K,T,P,H'.split(',');
  const madeUp = [[0x3400, 0x4dbf, 'CJK unified ideograph'], [0x4e00, 0x9fff, 'CJK unified ideograph'], [0xf900, 0xfaff, 'CJK compatibility ideograph'], [0x13000, 0x143ff, 'Egyptian hieroglyph'], [0x17000, 0x18aff, 'Tangut character'], [0x18b00, 0x18cff, 'Khitan small script character'], [0x18d00, 0x18dff, 'Tangut character'], [0x18e00, 0x1919f, 'Jurchen character'], [0x1b170, 0x1b2ff, 'Nüshu character'], [0x2f800, 0x2fa1f, 'CJK compatibility ideograph'], [0x3d000, 0x3fc3f, 'Seal character'], [0x20000, 0x3cfff, 'CJK unified ideograph']];
  const nameOf = c => { const n = names?.get(c); if (n) return priv(c) ? n : n[0] + n.slice(1).toLowerCase(); if (c >= 0xac00 && c < 0xd7a4) { const i = c - 0xac00; return 'Hangul syllable ' + (JL[i / 588 | 0] + JV[(i % 588) / 28 | 0] + JT[i % 28]).toLowerCase(); } const m = madeUp.find(([a, b]) => c >= a && c <= b); return m ? m[2] + ' ' + c.toString(16).toUpperCase() : blockOf(c) + ' ' + c.toString(16).toUpperCase(); };
  async function wake() {      /* 40,000 names, folded small */
    if (names) return; try { const b = Uint8Array.from(atob(window.MIDDEN_Z), c => c.charCodeAt(0)), j = JSON.parse(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).text()); names = new Map(); let c = 0; for (const l of j.names.split('\n')) if (l[0] === '@') c = parseInt(l.slice(1), 16); else names.set(c++, l); src = j.src; } catch { names = new Map(); src = []; }
  }
  const srcOf = c => { let a = 0, b = src.length - 1; while (a <= b) { const m = (a + b) >> 1; if (c < src[m][0]) b = m - 1; else if (c > src[m][1]) a = m + 1; else return D.sources[src[m][2]]; } return ''; };
  const HOW = { 'drawn by hand for this font': 'Drawn by hand for these fonts.', 'built from hand-drawn letters': 'Built from letters drawn by hand for these fonts.', 'drawn by rule': 'Drawn by rule, so that its neighbors join it.', 'original Hangul design': 'Put together from an original set of Hangul parts.', 'assembled from seal parts': 'Pieced together from the parts of other seals.', 'composed or drawn for this font': 'Composed or drawn for these fonts.', 'Unifont pixels': 'Pen path drawn through the pixels of GNU Unifont, so it is plainer than its neighbors.', 'blank by definition': 'Blank by definition.', 'private use': 'Not in Unicode. It sits where other fonts with this set keep it, and PROVENANCE.md names the drawing it follows.' };
  function look(c) {
    cur = c; const t = shown(c); for (const [i, f] of [['#lw', 'W'], ['#li', 'I'], ['#lr', 'R']]) { const e = $(i); e.textContent = t; e.style.fontSize = ''; e.style.fontFamily = mark(c) ? slot(f, c) : ''; const k = Math.min(1, e.clientWidth * .92 / Math.max(1, e.scrollWidth)); if (k < 1) e.style.fontSize = 5 * k + 'rem'; }
    $('#lname').textContent = nameOf(c); $('#lmeta').textContent = U(c) + ', ' + blockOf(c); const s = src ? srcOf(c) : ''; $('#lsrc').textContent = s ? HOW[s] || 'Pen path taken from ' + s + '.' : ''; for (const b of $$('.cell', inn)) b.setAttribute('aria-current', +b.dataset.c === c);
  }
  function paint() {
    const top = grid.scrollTop, a = Math.max(0, (top / cell | 0) - 3), b = Math.ceil((top + grid.clientHeight) / cell) + 3, f = document.createDocumentFragment(), have = new Map($$('.cell', inn).map(e => [+e.dataset.i, e]));
    for (let i = a * cols; i < Math.min(view.length, b * cols); i++) { if (have.has(i)) { have.delete(i); continue; } const c = view[i]; f.append(el('button', { type: 'button', class: 'cell', tabindex: '-1', 'data-c': c, 'data-i': i, 'aria-label': U(c), 'aria-current': c === cur, style: `left:${(i % cols) * cell}px;top:${(i / cols | 0) * cell}px;width:${cell}px;height:${cell}px${mark(c) ? `;font-family:${slot(gf, c)}` : ''}` }, shown(c))); }
    for (const e of have.values()) e.remove(); inn.append(f);
    if (view.length === ALL.length) { const n = blockOf(view[Math.min(view.length - 1, Math.ceil(top / cell) * cols)]); if (n !== here) { here = n; found.textContent = 'You are in ' + n + '.'; } }
  }
  function lay(v, say_) { view = v; cols = Math.max(4, Math.floor((grid.clientWidth || 320) / (innerWidth < 600 ? 58 : 72))); cell = (grid.clientWidth || 320) / cols; inn.style.height = Math.ceil(v.length / cols) * cell + 'px'; inn.style.fontSize = cell * .58 + 'px'; inn.replaceChildren(); grid.scrollTop = 0; here = ''; paint(); if (say_ != null) found.textContent = say_; }
  function jump(c) { const i = view.indexOf(c); if (i < 0) return; grid.scrollTop = Math.max(0, (i / cols | 0) * cell - grid.clientHeight / 2 + cell / 2); paint(); look(c); }
  const facet = () => { inn.style.fontFamily = `"${FONT[gf].name}"`; inn.style.fontVariationSettings = '"MEND" 0,"BLED" 0'; if (view.length) { inn.replaceChildren(); paint(); } };
  const commas = n => n.toLocaleString('en-US');
  async function search() {
    await wake(); const t = qi.value.trim(); sel.value = ''; if (!t) { lay(ALL, 'All ' + commas(ALL.length) + ' of them.'); return; }
    const m = t.match(/^(?:u\+|0x|\\u\{?)([0-9a-f]{2,6})\}?(?:\s*(?:-|to|\.\.)\s*(?:u\+)?([0-9a-f]{2,6}))?$/i) || (/[0-9]/.test(t) && t.match(/^([0-9a-f]{4,6})$/i));
    if (m) { const a = parseInt(m[1], 16), b = m[2] ? parseInt(m[2], 16) : a; if (a === b) { lay(ALL, ''); if (view.includes(a)) { jump(a); found.textContent = U(a) + ' is ' + nameOf(a) + '.'; } else found.textContent = POCKET ? U(a) + ' is not in this pocket copy.' : U(a) + ' is empty in Unicode 18, and in these fonts too.'; return; } const r = ALL.filter(c => c >= a && c <= b); lay(r, commas(r.length) + ' between ' + U(a) + ' and ' + U(b) + '.'); if (r.length) look(r[0]); return; }
    const cs = [...new Set([...t].map(c => c.codePointAt(0)).filter(c => c > 32))]; if ([...t].length === 1 || (/[^\x00-\x7f]/.test(t) && !/[a-z]/i.test(t))) { const r = cs.filter(c => okc(c) && blockOf(c)); if (r.length) { lay(r, r.length === 1 ? 'That is ' + nameOf(r[0]) + '.' : 'The ' + r.length + ' different characters you pasted.'); look(r[0]); return; } }
    const w = t.toUpperCase().split(/\s+/), r = []; for (const [c, n0] of names) { const n = n0.toUpperCase(); if (okc(c) && w.every(x => n.includes(x))) r.push(c); } const score = c => { const n = names.get(c).toUpperCase(); return n === t.toUpperCase() ? 0 : w.every(x => new RegExp('\\b' + x.replace(/[^\w]/g, '.') + '\\b').test(n)) ? 1 : 2; }; r.sort((a, b) => score(a) - score(b) || a - b);
    lay(r, r.length ? commas(r.length) + (r.length === 1 ? ' character has “' : ' characters have “') + t.toLowerCase() + '” in the name.' : 'Nothing in the heap is called “' + t + '”. Han, Hangul and seals have no words in their names, so paste one instead.'); if (r.length) look(r[0]);
  }
  sel.append(el('option', { value: '' }, 'Every block, one after another'), ...D.blocks.map(([n, r], i) => { let k = 0; for (const [a, b] of r) { if (POCKET) { for (let c = a; c <= b; c++) k += okc(c); } else k += b - a + 1; } return k ? el('option', { value: i }, `${n} (${commas(k)})`) : null; }).filter(Boolean));
  sel.onchange = async () => { await wake(); qi.value = ''; if (sel.value === '') { lay(ALL, 'All ' + commas(ALL.length) + ' of them.'); return; } const [n, r] = D.blocks[sel.value], v = ALL.filter(c => inRanges(c, r)); lay(v, n + ' has ' + commas(v.length) + (v.length === 1 ? ' character.' : ' characters.')); look(v[0]); };
  let wait; qi.addEventListener('input', () => { clearTimeout(wait); wait = setTimeout(search, 260); }); $('#lucky').onclick = async () => { await wake(); qi.value = ''; sel.value = ''; if (view.length !== ALL.length) lay(ALL, ''); const c = pick(ALL); jump(c); found.textContent = 'Out came ' + nameOf(c) + '.'; };
  grid.addEventListener('scroll', () => requestAnimationFrame(paint), { passive: true }); inn.addEventListener('click', e => { const b = e.target.closest('.cell'); if (b) look(+b.dataset.c); });
  grid.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowLeft: -1, ArrowDown: cols, ArrowUp: -cols, PageDown: cols * 6, PageUp: -cols * 6 }[e.key]; if (d) { e.preventDefault(); const i = clamp(view.indexOf(cur) + d, 0, view.length - 1), y = (i / cols | 0) * cell; if (y < grid.scrollTop) grid.scrollTop = y; else if (y + cell > grid.scrollTop + grid.clientHeight) grid.scrollTop = y + cell - grid.clientHeight; paint(); look(view[i]); } else if (e.key === 'Enter' && cur) toBench(shown(cur), null, true); });
  $('#tobench').onclick = () => toBench(shown(cur), null, true); $('#copychar').onclick = async () => { try { await navigator.clipboard.writeText(String.fromCodePoint(cur)); found.textContent = 'Copied ' + U(cur) + '.'; } catch { found.textContent = 'This browser would not copy.'; } };
  $('#gridfont').append(...ALLF.map(f => radio('gridfont', f, f === gf, ['Show the heap in ' + FONT[f].name], () => { gf = f; facet(); }))); facet();
  grid.addEventListener('near', async () => { qi.placeholder = 'raccoon, U+1F99D, 狸, thorn'; await wake(); lay(ALL, 'All ' + commas(ALL.length) + ' of them. Scroll, or search.'); look(ALL.includes(0x1f99d) ? 0x1f99d : ALL[0]); let w = grid.clientWidth; addEventListener('resize', () => { if (grid.clientWidth !== w) { w = grid.clientWidth; const c = cur; lay(view); jump(c); } }); }, { once: true }); near.observe(grid);
  if (POCKET) { $('#heap .lead').textContent = `This pocket copy carries ${commas(ALL.length)} characters, enough to play with. The full page beside it has every one. Search by name or code point, or paste a character.`; }
}

/* ---------- habits ---------- */
{
  const DEMO = {
    W: [['ss01', 'Scribal letters', 'the wisest of vs all', 'Long s and round r go where a scribe would put them, and u and v trade places.'], ['ss02', 'Thorn, yogh and ash', 'that knight thought of the night', 'Swaps th for þ, and gh for ȝ.'], ['ss03', 'Scribal abbreviations', 'and with per and pro and quod', 'Common words shrink to the signs that saved a scribe’s vellum.'], ['ss04', 'Lombardic capitals', 'ABCDEGHMRT', 'Fat round painted capitals, for the start of a chapter.'], ['ss05', 'Word-end flourishes', 'then the king went under the hill', 'The last letter of a word trails off.'], ['ss06', 'Bramble', 'mind the thorns', 'Prickles along every stem.'], ['ss07', 'Plain modern shapes', 'NIGHT AND THE WOLVES howl', 'Eight letters give up their medieval shape, for readers in a hurry.'], ['ss09', 'Other old shapes', 'greasy lynx & lazy frogs', 'Eight more take a different one.'], ['ss08', 'Eyes in the wood', 'something is in here with us', 'Every glyph in the font can look back at you, in any script: ᚹ 夜 ཀ ش'], ['BLED', 'The Bleed axis', 'blood and ink', 'A slider in the variable font. The dry pen fills up until the letters drown.']],
    I: [['ss01', 'Old English shapes', 'the wise girl got fed first', 'Nine modern letters and the ampersand turn into the ones an English scribe knew. Those have code points of their own as well.'], ['ss04', 'Dotted initials', 'ABCDEGHMRT', 'Rows of red dots around the capitals, as in the great gospel books.'], ['ss02', 'Thorn, yogh and ash', 'that knight thought of the night', 'Swaps th for þ, and gh for ȝ.'], ['ss03', 'Scribal abbreviations', 'and with per and pro and quod', 'Fewer strokes, less calfskin.'], ['ss05', 'Word-end flourishes', 'then the king went under the hill', 'The last letter of a word trails off.'], ['ss06', 'Scribal letters', 'the wisest of vs all', 'Long s and round r, with u and v changing places.'], ['ss07', 'Straight capitals', 'A MAN AND A NEWT', 'Four capitals stand up straight.'], ['ss09', 'Other old shapes', 'every happy yak & Hat Tree', 'Six letters and the ampersand take another form.'], ['ss08', 'Eyes in the wood', 'something is in here with us', 'On every glyph in the font, whatever the script: ᚹ 夜 ქ ش'], ['BLED', 'The Bleed axis', 'too much ink', 'A slider in the variable font, from a careful pen to a wet one.']],
    R: [['ss03', 'Eyes', 'we live here now', 'On every glyph in the font, whatever the script: 熊 ᚦ क ش'], ['ss04', 'Ears', 'listen to the bins', 'Also on every glyph. With the eyes you get a face.'], ['ss05', 'Undead eyes', 'still got it', 'For letters that came back.'], ['ss01', 'Long tails', 'my mum taught many a raccoon', 'Letters that end in a stroke let it hang out.'], ['ss02', 'Muddy paws', 'i jiggled in it: a bin...', 'Every dot turns into a paw print.'], ['ss06', 'Sitting capitals', 'Big Fat Raccoon Party', 'Capitals sit on their own tails.'], ['dlig', 'Faces and kisses', 'uwu owo xwx :3 <3', 'Type the face and it turns into one.'], ['MEND', 'The Mend axis', 'the rings close up', 'A slider in the variable font. Your eye closes the gaps between the rings, or the axis does it for you.']]
  };
  for (const f of ['W', 'I', 'R']) $('#demo' + f).append(...DEMO[f].map(([t, n, text, note]) => {
    const ax = t.length === 4 && t === FONT[f].axis, show = el('div', { class: 'show', style: `font-family:"${FONT[f].name}";font-variation-settings:"${FONT[f].axis}" ${ax ? 100 : 0}${ax ? '' : `;font-feature-settings:"${t}"`}` }, text);
    const ctl = ax ? el('label', { class: 'slide', style: 'grid-template-columns:auto 1fr' }, el('span', {}, n), el('input', { type: 'range', min: 0, max: 100, value: 100, oninput: e => show.style.fontVariationSettings = `"${t}" ${e.target.value}` })) : check(n, true, on => show.style.fontFeatureSettings = on ? `"${t}"` : 'normal');
    const [say1, rare] = note.split(/(?<=script: )/);      /* rare letters wait until they come near the screen, and so do their fonts */
    return el('li', {}, show, rare ? el('p', { class: 'far' }, say1, el('span', { style: `font:1.9em/1.7 "${FONT[f].name}";font-feature-settings:"${t}"` }, rare)) : el('p', {}, note), ctl);
  }));
}
/* ---------- bedrock ---------- */
$('#tally').append(...D.tally.map(([n, t]) => el('li', {}, el('b', {}, n.toLocaleString('en-US')), el('span', {}, t))));
})();
