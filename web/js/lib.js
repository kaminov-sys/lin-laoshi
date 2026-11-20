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
  async get(p) { const r = await fetch(p, { headers: S.lang ? { 'X-Lang': S.lang } : {} }); return r.json(); },
  async post(p, body) { const r = await fetch(p, { method: 'POST', headers: { 'Content-Type': 'application/json', ...(S.lang ? { 'X-Lang': S.lang } : {}) }, body: JSON.stringify(body || {}) }); return r.json(); },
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

// ------------------------------------------------------------------ Spanish helpers
const deacc = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ñ/g, 'ñ');
export const normEs = s => deacc(String(s).toLowerCase().replace(/ñ/g, '\u0001')).replace(/\u0001/g, 'ñ').replace(/[^a-z0-9ñ]/g, '');
const stripArticle = s => s.replace(/^(el|la|los|las|un|una)\s+/i, '');
function esPronHTML(p) {      // 'la es·ta·CIÓN' -> stressed syllable highlighted, dots kept light
  return String(p).split(' ').map(word => word.split('·').map(sy => sy !== sy.toLowerCase() ? `<b class="st">${esc(sy.toLowerCase())}</b>` : esc(sy)).join('<i class="dot">·</i>')).join(' ');
}
function esStressVariants(p, n = 3) {
  const words = p.split(' '); let k = -1, best = 0;
  words.forEach((wd, i) => { const c = wd.split('·').length; if (c > best) { best = c; k = i; } });
  if (best < 2) return [];
  const syl = words[k].split('·').map(x => x.toLowerCase()), out = [];
  const curIdx = words[k].split('·').findIndex(x => x !== x.toLowerCase());
  for (let i = 0; i < syl.length; i++) if (i !== curIdx) { const ws = words.slice(); ws[k] = syl.map((x, j) => j === i ? x.toUpperCase() : x).join('·'); out.push(ws.join(' ')); }
  return shuffle(out).slice(0, n);
}
function esNotes(w) {
  const t = w.hanzi.toLowerCase(), notes = [], p = w.pinyin, words = p.split(' ');
  const main = words.reduce((a, b) => b.split('·').length > a.split('·').length ? b : a, words[0]);
  const parts = main.split('·');
  if (parts.length > 1) {
    const i = parts.findIndex(x => x !== x.toLowerCase()), stressed = parts[i].toLowerCase();
    const word = stripArticle(t).split(' ').find(x => x.replace(/[^\p{L}]/gu, '').length >= parts.join('').length - 1) || stripArticle(t);
    const accent = /[áéíóú]/.test(word);
    notes.push(`Stress on <b class="st">${esc(stressed)}</b>${accent ? ' — the written accent mark tells you so.' : (i === parts.length - 1 ? ' — the word ends in a consonant (not n or s), so the last syllable is stressed.' : ' — it ends in a vowel, n or s, so the second-to-last syllable is stressed.')}`);
  } else notes.push('One syllable: just say it clearly, with a pure vowel.');
  if (/^el /.test(t) && /a$/.test(t)) notes.push('Uses <b>el</b> although it ends in -a: learn the article with the word.');
  else if (/^el /.test(t)) notes.push('Masculine noun: <b>el</b> / plural <b>los</b>.');
  else if (/^la /.test(t)) notes.push('Feminine noun: <b>la</b> / plural <b>las</b>.');
  else if (/^los |^las /.test(t)) notes.push('Plural noun.');
  const rules = [[/h/, '<b>h</b> is silent.'], [/j|g[eéií]/, '<b>j</b> (and g before e/i) is a breathy throat sound, like Scottish “loch”.'], [/ll/, '<b>ll</b> sounds like the y in “yes”.'], [/ñ/, '<b>ñ</b> = “ny”, as in canyon.'],
    [/rr|(^|\s)r/, '<b>rr</b> (or r at the start of a word) is rolled.'], [/[aeiouáéíóú]r[aeiouáéíóú]/, 'A single <b>r</b> between vowels is one quick tap of the tongue.'], [/z|c[eéií]/, '<b>z</b> and <b>c</b> before e/i: “th” in Spain, “s” in Latin America.'],
    [/qu|gu[eéií]/, 'In <b>que/qui</b> and <b>gue/gui</b> the u is silent.'], [/v/, '<b>v</b> sounds exactly like b.'], [/[aeiouáéíóú]d[aeiouáéíóú]/, '<b>d</b> between vowels is soft, like “th” in “this”.'], [/ü/, '<b>ü</b>: pronounce the u.']];
  for (const [rx, msg] of rules) if (rx.test(stripArticle(t))) notes.push(msg);
  return notes.slice(0, 5);
}
function esTokenize(s) { return (String(s).match(/[¿¡«(]|[^\s¿¡?!.,;:«»()…]+|[?!.,;:»)…]/g) || []); }
function esJoin(toks) { return toks.join(' ').replace(/\s+([?!.,;:»)…])/g, '$1').replace(/([¿¡«(])\s+/g, '$1'); }

// ------------------------------------------------------------------ language profile
const PROFILES = {
  zh: {
    lang: 'zh', teacherChar: 'lin', seal: '林', brand: ['Lin Laoshi', 'Chinese Immersion'], teacherName: ['林老师', 'Lín lǎoshī · your teacher'],
    pronHTML: pyHTML, notes: toneNotes, pronVariants: toneVariants, norm: normPy, isWordTok: t => [...t].some(isCJK),
    tokenize: seg => seg.split(' '), join: toks => toks.join(''), display: seg => seg.replace(/ /g, ''), key: s => [...s].filter(isCJK).join('') || normPy(s),
    level: n => 'HSK ' + n, pronName: 'Pinyin', notesTitle: 'Pronunciation & tones', pronQ: 'Which tones are correct?', typeQ: 'How do you say it? Type the pinyin', typeHint: 'type the pinyin (tones optional)…',
    typeCheck: (v, w) => normPy(v) === normPy(w.pinyin) || v.trim() === w.hanzi, toneSkill: 'Tones', watermark: '每日四词', strokes: true,
    hello: hr => hr < 5 ? '夜深了' : hr < 12 ? '早上好' : hr < 18 ? '下午好' : '晚上好', comma: '，', hi: n => `你好，${n}！`,
  },
  es: {
    lang: 'es', teacherChar: 'paco', seal: 'Ñ', brand: ['Maestro Paco', 'Spanish Immersion'], teacherName: ['Maestro Paco', 'the matador of verbs'],
    pronHTML: esPronHTML, notes: esNotes, pronVariants: (p, n) => esStressVariants(p, n), norm: normEs, isWordTok: t => /[\p{L}\d]/u.test(t),
    tokenize: esTokenize, join: esJoin, display: seg => seg, key: normEs,
    level: n => ({ 1: 'A1', 2: 'A2', 3: 'B1', 4: 'B2' })[n] || 'A' + n, pronName: 'Pronunciation', notesTitle: 'Pronunciation & stress', pronQ: 'Where does the stress fall?', typeQ: 'How do you say it? Type it in Spanish', typeHint: 'type it in Spanish (accents optional)…',
    typeCheck: (v, w) => normEs(v) === normEs(w.hanzi) || normEs(v) === normEs(stripArticle(w.hanzi)), toneSkill: 'Stress', watermark: 'Cuatro palabras', strokes: false,
    hello: hr => hr < 5 ? 'Buenas noches' : hr < 12 ? 'Buenos días' : hr < 20 ? 'Buenas tardes' : 'Buenas noches', comma: ', ', hi: n => `¡Hola, ${n}!`,
  },
};
export const L = { ...PROFILES.zh };
export const tz = (zh, es) => L.lang === 'es' ? es : zh;
export const wTokens = w => w.ex_tokens || L.tokenize(w.ex_seg);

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
export const audioUrl = (text, slow, voice) => `/api/tts?text=${encodeURIComponent(text)}&slow=${slow ? 1 : 0}&lang=${S.lang || 'zh'}` + (voice ? `&voice=${voice}` : '');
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
let lastSaid = '', lastRaw = '';
const zhPart = s => (s.match(/[一-鿿][一-鿿，。！？、\s]*/g) || []).join('').trim();
// {braces} mark the target-language part of a teacher line: it is highlighted and it is what gets spoken.
const targetPart = s => { const b = [...s.matchAll(/\{([^}]*)\}/g)].map(m => m[1]); return b.length ? b.join(' ') : (S.lang === 'es' ? '' : zhPart(s)); };
export const teacher = {
  line(key) { const l = S.teacher?.lines?.[key]; return l ? pick(l) : key; },
  say(text, { mood = null, ms = 3200, speak = true } = {}) {
    if (S.teacher?.lines?.[text]) text = pick(S.teacher.lines[text]);
    text = text.replace('{name}', S.settings.name || '');
    lastRaw = text; lastSaid = text.replace(/[{}]/g, '');
    const b = $('#bubble'), bt = $('#bubble-text');
    const shown = text.replace(/[{}]/g, '');
    bt.innerHTML = /\{/.test(text) ? esc(text).replace(/\{([^}]*)\}/g, '<span class="z">$1</span>') : esc(text).replace(/([一-鿿][一-鿿，。！？、…]*)/g, '<span class="z">$1</span>');
    text = shown;
    b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop');
    if (mood) avatar.set(mood, ms);
    const raw = lastRaw;
    if (speak && S.settings.speak_banter !== false) { const t = speak === 'zh' || speak === 'target' || S.lang === 'es' ? targetPart(raw) : text; if (t) return play(t); }
    return Promise.resolve();
  },
  mood(m, ms = 2600) { avatar.set(m, ms); },
  replay() { const t = S.lang === 'es' ? targetPart(lastRaw) : lastSaid; if (t) play(t); },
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
  const tg = esc(w.ex_target || w.hanzi), hz = mark ? esc(w.example).replace(tg, `<mark>${tg}</mark>`) : esc(w.example);
  return h('div', { class: 'sentence' }, playBtn(w.example), h('div', { class: 'grow' }, h('div', { class: 'hz', html: hz }), w.ex_pinyin ? h('div', { class: 'py', html: pyHTML(w.ex_pinyin) }) : null, h('div', { class: 'en' }, w.ex_english)));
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
  if (b.lang && L.lang !== b.lang) Object.assign(L, PROFILES[b.lang]);
  document.body.dataset.lang = S.lang || 'zh';
  document.dispatchEvent(new CustomEvent('lin:refresh'));
}
export async function logEvent(kind, value = '', xp = 0) {
  const r = await api.post('/api/event', { kind, value, xp }); const before = S.stats.level?.level; S.stats = r.stats;
  if (xp) xpFly(xp);
  if (before && S.stats.level.level > before) { sfx('level'); confetti(); toast(`<span class="big">⬆️</span><div>Level ${S.stats.level.level}!</div>`, { cls: 'gold' }); }
  celebrateUnlocks(r.unlocked); document.dispatchEvent(new CustomEvent('lin:refresh'));
}
