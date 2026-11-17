// Shared state, API, DOM helpers, pinyin utilities, audio + lip-sync, teacher, toasts, modals.
import * as avatar from './avatar.js';
export { avatar };

// Let conditional UI pass null/false to append/replaceChildren without rendering the text "null".
for (const m of ['append', 'replaceChildren', 'prepend']) {
  const orig = Element.prototype[m];
  Element.prototype[m] = function (...kids) { return orig.apply(this, kids.flat(Infinity).filter(k => k != null && k !== false)); };
}

export const S = { words: [], by: {}, settings: {}, day: {}, stats: {}, window: {} };

export const api = {
  async get(p) { const r = await fetch(p); return r.json(); },
  async post(p, body) { const r = await fetch(p, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body || {}) }); return r.json(); },
};

export function h(tag, props, ...kids) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(props || {})) {
    if (v == null || v === false) continue;
    if (k === 'class') el.className = v;
    else if (k === 'html') el.innerHTML = v;
    else if (k === 'style' && typeof v === 'object') Object.assign(el.style, v);
    else if (k.startsWith('on')) el.addEventListener(k.slice(2), v);
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const kid of kids.flat(Infinity)) if (kid != null && kid !== false) el.append(kid.nodeType ? kid : document.createTextNode(kid));
  return el;
}
export const $ = (s, r = document) => r.querySelector(s);
export const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
export const pick = a => a[Math.floor(Math.random() * a.length)];
export const sample = (a, n) => shuffle(a).slice(0, n);
export const sleep = ms => new Promise(r => setTimeout(r, ms));
export const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
export const W = hz => S.by[hz];
export const learned = () => S.words.filter(w => w.card);
export const isCJK = c => c >= '一' && c <= '鿿';
export function practicePool(min = 8) {            // words the learner may be quizzed on
  const l = S.words.filter(w => w.card || (S.day.new || []).includes(w.hanzi));
  return l.length >= min ? l : S.words.slice(0, Math.max(min, l.length));
}

// ------------------------------------------------------------------ pinyin
const TV = { a: 'āáǎà', e: 'ēéěè', i: 'īíǐì', o: 'ōóǒò', u: 'ūúǔù', 'ü': 'ǖǘǚǜ' };
const MARK = {}; for (const [b, m] of Object.entries(TV)) [...m].forEach((c, i) => { MARK[c] = [b, i + 1]; MARK[c.toUpperCase()] = [b.toUpperCase(), i + 1]; });
const VOW = 'aeiouü' + Object.values(TV).join(''); const VALL = VOW + VOW.toUpperCase();
const SYL = new RegExp(`[bpmfdtnlgkhjqxzcsrywBPMFDTNLGKHJQXZCSRYW]?[hH]?[${VALL}]+(?:ng(?![${VALL}])|n(?![${VALL}])|r(?![${VALL}]))?`, 'g');
export function syllables(py) { return [...py.matchAll(SYL)].map(m => { let tone = 5; for (const c of m[0]) if (MARK[c]) tone = MARK[c][1]; return { text: m[0], tone, index: m.index }; }); }
export function pyHTML(py) {
  let out = '', last = 0;
  for (const s of syllables(py)) { out += esc(py.slice(last, s.index)) + `<span class="t${s.tone}">${esc(s.text)}</span>`; last = s.index + s.text.length; }
  return out + esc(py.slice(last));
}
export const stripTones = py => [...py].map(c => MARK[c] ? MARK[c][0] : c).join('');
export const normPy = s => stripTones(s).toLowerCase().replace(/ü/g, 'v').replace(/[^a-z]/g, '');
function retone(syl, tone) { return [...syl].map(c => MARK[c] ? (c === c.toUpperCase() && c !== c.toLowerCase() ? TV[MARK[c][0].toLowerCase()][tone - 1].toUpperCase() : TV[MARK[c][0]][tone - 1]) : c).join(''); }
export function toneVariants(py, n = 3) {
  const syls = syllables(py).filter(s => s.tone !== 5); if (!syls.length) return [];
  const out = new Set(); let guard = 0;
  while (out.size < n && guard++ < 80) {
    let v = py; const k = syls.length > 1 && Math.random() < .35 ? 2 : 1;
    for (const s of sample(syls, k)) { const t = pick([1, 2, 3, 4].filter(x => x !== s.tone)); v = v.slice(0, s.index) + retone(s.text, t) + v.slice(s.index + s.text.length); }
    if (v !== py) out.add(v);
  }
  return [...out];
}
const TONE_DESC = { 1: '1st tone — high and level, like holding a note: “māāā”.', 2: '2nd tone — rising, like asking “what?”.', 3: '3rd tone — low dip: drop your voice low, let it creak.', 4: '4th tone — sharp fall, like a firm “No!”.', 5: 'neutral tone — short, light, no stress.' };
export function toneNotes(w) {
  const syl = syllables(w.pinyin), notes = syl.map(s => `<b class="t${s.tone}">${esc(s.text)}</b>: ${TONE_DESC[s.tone]}`);
  for (let i = 0; i < syl.length - 1; i++) if (syl[i].tone === 3 && syl[i + 1].tone === 3) { notes.push('Two 3rd tones in a row: the first one is pronounced as a <b>rising 2nd tone</b> (written unchanged).'); break; }
  if (w.hanzi.includes('不')) notes.push('不 is 4th tone (bù), but becomes <b>2nd tone (bú)</b> before another 4th tone: 不是 bú shì.');
  if (w.hanzi.startsWith('一')) notes.push('一 is yī alone, <b>yí</b> before a 4th tone, and <b>yì</b> before 1st/2nd/3rd tones.');
  return notes;
}

// ------------------------------------------------------------------ audio
let ctx, analyser, srcNode, sfxOn = () => S.settings.sfx !== false;
const player = new Audio(); player.preload = 'auto';
let playToken = 0, playingBtn = null;
function ensureCtx() {
  if (!ctx) { try { ctx = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return null; } }
  if (ctx.state === 'suspended') ctx.resume().catch(() => { });
  if (ctx.state === 'running' && !srcNode) {
    try { srcNode = ctx.createMediaElementSource(player); analyser = ctx.createAnalyser(); analyser.fftSize = 512; srcNode.connect(analyser); analyser.connect(ctx.destination); } catch (e) { }
  }
  return ctx;
}
window.addEventListener('pointerdown', ensureCtx, true); window.addEventListener('keydown', ensureCtx, true);
const buf = new Uint8Array(512);
(function lipLoop() {
  requestAnimationFrame(lipLoop);
  if (analyser && !player.paused) {
    analyser.getByteTimeDomainData(buf); let s = 0; for (let i = 0; i < buf.length; i++) { const v = (buf[i] - 128) / 128; s += v * v; }
    avatar.setTalk(Math.min(1, Math.sqrt(s / buf.length) * 5.5));
  } else avatar.setTalk(0);
})();
export const audioUrl = (text, slow, voice) => `/api/tts?text=${encodeURIComponent(text)}&slow=${slow ? 1 : 0}` + (voice ? `&voice=${voice}` : '');
export function stopAudio() { playToken++; player.pause(); if (playingBtn) { playingBtn.classList.remove('playing'); playingBtn = null; } }
export function play(text, { slow = false, voice = null, btn = null, lip = true, rate = 1, url = null } = {}) {
  stopAudio(); ensureCtx();
  const token = ++playToken;
  return new Promise(resolve => {
    const done = ok => { if (btn) btn.classList.remove('playing'); if (playingBtn === btn) playingBtn = null; player.onended = player.onerror = null; resolve(ok); };
    player.src = url || audioUrl(text, slow, voice); player.playbackRate = rate;
    if (btn) { btn.classList.add('playing'); playingBtn = btn; }
    player.onended = () => done(true);
    player.onerror = () => { if (token === playToken) { offlineNote(); } done(false); };
    if (lip && !analyser) player.onplaying = () => avatar.fakeTalk((player.duration || 1.2) * 1000);
    player.play().catch(() => done(false));
    const iv = setInterval(() => { if (token !== playToken) { clearInterval(iv); done(false); } else if (player.ended) clearInterval(iv); }, 150);
  });
}
let lastOffline = 0;
function offlineNote() { if (Date.now() - lastOffline > 20000) { lastOffline = Date.now(); toast('🔇 This clip is not cached and the voice service is unreachable (offline?).'); } }
export function playBtn(text, opts = {}) {
  const b = h('button', { class: 'icon-btn ' + (opts.cls || ''), title: opts.slow ? 'Slow' : 'Listen' }, opts.slow ? '🐢' : '🔊');
  b.onclick = e => { e.stopPropagation(); play(text, { ...opts, btn: b }); };
  return b;
}
export function sfx(name) {
  if (!sfxOn() || !ensureCtx() || ctx.state !== 'running') return;
  const seqs = { ok: [[660, 0, .09], [990, .09, .14]], bad: [[196, 0, .16, 'triangle'], [147, .1, .22, 'triangle']], click: [[520, 0, .04]], flip: [[420, 0, .05]],
    win: [[523, 0, .12], [659, .11, .12], [784, .22, .12], [1047, .33, .3]], level: [[392, 0, .1], [523, .1, .1], [659, .2, .1], [784, .3, .1], [1047, .4, .35]], hit: [[120, 0, .12, 'sawtooth']], nag: [[440, 0, .12], [440, .2, .12]] };
  for (const [f, at, dur, type] of seqs[name] || []) {
    const o = ctx.createOscillator(), g = ctx.createGain(); o.type = type || 'sine'; o.frequency.value = f;
    const t = ctx.currentTime + at; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.13, t + .012); g.gain.exponentialRampToValueAtTime(.001, t + dur);
    o.connect(g); g.connect(ctx.destination); o.start(t); o.stop(t + dur + .02);
  }
}

// ------------------------------------------------------------------ teacher
let lastSaid = '';
const zhPart = s => (s.match(/[一-鿿][一-鿿，。！？、\s]*/g) || []).join('').trim();
export const teacher = {
  line(key) { const l = S.teacher?.lines?.[key]; return l ? pick(l) : key; },
  say(text, { mood = null, ms = 3200, speak = true } = {}) {
    if (S.teacher?.lines?.[text]) text = pick(S.teacher.lines[text]);
    text = text.replace('{name}', S.settings.name || '');
    lastSaid = text;
    const b = $('#bubble'), bt = $('#bubble-text');
    bt.innerHTML = esc(text).replace(/([一-鿿][一-鿿，。！？、…]*)/g, '<span class="z">$1</span>');
    b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop');
    if (mood) avatar.set(mood, ms);
    if (speak && S.settings.speak_banter !== false) { const t = speak === 'zh' ? zhPart(text) : text; if (t) return play(t); }
    return Promise.resolve();
  },
  mood(m, ms = 2600) { avatar.set(m, ms); },
  replay() { if (lastSaid) play(lastSaid); },
};

// ------------------------------------------------------------------ UI bits
export function toast(html, { cls = '', ms = 3200 } = {}) {
  const t = h('div', { class: 'toast ' + cls, html }); $('#toast-root').append(t);
  setTimeout(() => { t.classList.add('out'); setTimeout(() => t.remove(), 320); }, ms);
}
export function modal(content, { wide = false, closable = true, onClose = null } = {}) {
  const root = $('#modal-root');
  const close = () => { ov.remove(); onClose && onClose(); };
  const m = h('div', { class: 'modal' + (wide ? ' wide' : '') }, closable ? h('button', { class: 'x', onclick: close }, '✕') : null, content);
  const ov = h('div', { class: 'overlay', onclick: e => { if (e.target === ov && closable) close(); } }, m);
  root.append(ov);
  return { close, el: m };
}
export function xpFly(n, x, y) {
  const el = h('div', { class: 'xp-fly', style: { left: (x || innerWidth / 2) + 'px', top: (y || innerHeight / 2) + 'px' } }, `+${n} XP`);
  document.body.append(el); setTimeout(() => el.remove(), 1000);
}
export function confetti(n = 140) {
  const c = $('#confetti'), g = c.getContext('2d'); c.width = innerWidth; c.height = innerHeight;
  const cols = ['#D5402E', '#C4912A', '#2C8A68', '#2B3A67', '#F3B9AE', '#F0D9A0'];
  const ps = Array.from({ length: n }, () => ({ x: innerWidth / 2 + (Math.random() - .5) * 300, y: innerHeight * .35, vx: (Math.random() - .5) * 16, vy: -Math.random() * 15 - 4, s: 5 + Math.random() * 7, r: Math.random() * 6, vr: (Math.random() - .5) * .4, c: pick(cols), life: 0 }));
  let t0 = performance.now();
  (function tick(t) {
    const dt = Math.min(32, t - t0) / 16; t0 = t; g.clearRect(0, 0, c.width, c.height); let alive = false;
    for (const p of ps) { p.vy += .32 * dt; p.vx *= .99; p.x += p.vx * dt; p.y += p.vy * dt; p.r += p.vr * dt; p.life += dt; if (p.y < c.height + 20) alive = true;
      g.save(); g.translate(p.x, p.y); g.rotate(p.r); g.fillStyle = p.c; g.globalAlpha = Math.max(0, 1 - p.life / 190); g.fillRect(-p.s / 2, -p.s / 3, p.s, p.s * .66); g.restore(); }
    if (alive) requestAnimationFrame(tick); else g.clearRect(0, 0, c.width, c.height);
  })(t0);
}
export function celebrateUnlocks(list) {
  (list || []).forEach((a, i) => setTimeout(() => { sfx('level'); avatar.hop(); teacher.say('achievement', { mood: 'joy', speak: 'zh' });
    toast(`<span class="big">${a.emoji}</span><div>Achievement unlocked — ${esc(a.title)} <span class="zh">${a.zh}</span><small>${esc(a.desc)} · +50 XP</small></div>`, { cls: 'gold', ms: 5200 }); confetti(90); }, 600 + i * 1800));
}
export function ring(pct, label, sub, { light = false, color = null } = {}) {
  return h('div', { class: 'ring' + (light ? ' light' : ''), style: { '--p': pct, '--c': color || 'var(--red)', position: 'relative' } }, h('div', {}, h('span', {}, label), sub ? h('small', {}, sub) : null));
}
export function wordSentence(w, { mark = true } = {}) {
  const hz = mark ? esc(w.example).replace(esc(w.hanzi), `<mark>${esc(w.hanzi)}</mark>`) : esc(w.example);
  return h('div', { class: 'sentence' }, playBtn(w.example), h('div', { class: 'grow' }, h('div', { class: 'hz', html: hz }), h('div', { class: 'py', html: pyHTML(w.ex_pinyin) }), h('div', { class: 'en' }, w.ex_english)));
}
export function statusOf(w) { const c = w.card; if (!c) return 'new'; if (c.leech) return 'leech'; return c.status; }
export function fmtDate(d) { if (!d) return '—'; const t = S.stats.today; if (d <= t) return 'due now'; const n = Math.round((new Date(d) - new Date(t)) / 864e5); return n === 1 ? 'tomorrow' : `in ${n} days`; }

// ------------------------------------------------------------------ data refresh
export async function refresh() {
  const r = await api.get('/api/stats'); const before = S.stats.level?.level;
  S.stats = r.stats; S.day = r.day;
  if (before && S.stats.level.level > before) { sfx('level'); confetti(); avatar.hop(); teacher.say('levelup', { mood: 'joy', speak: 'zh' }); toast(`<span class="big">⬆️</span><div>Level ${S.stats.level.level}!<small>Keep going.</small></div>`, { cls: 'gold', ms: 4500 }); }
  document.dispatchEvent(new CustomEvent('lin:refresh'));
}
export async function reloadWords() { const b = await api.get('/api/bootstrap'); applyBootstrap(b); }
export function applyBootstrap(b) {
  Object.assign(S, b); S.by = {}; for (const w of S.words) S.by[w.hanzi] = w;
  document.dispatchEvent(new CustomEvent('lin:refresh'));
}
export async function logEvent(kind, value = '', xp = 0) {
  const r = await api.post('/api/event', { kind, value, xp }); const before = S.stats.level?.level; S.stats = r.stats;
  if (xp) xpFly(xp);
  if (before && S.stats.level.level > before) { sfx('level'); confetti(); toast(`<span class="big">⬆️</span><div>Level ${S.stats.level.level}!</div>`, { cls: 'gold' }); }
  celebrateUnlocks(r.unlocked); document.dispatchEvent(new CustomEvent('lin:refresh'));
}
