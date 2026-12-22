// Exercise generators + the runner used by the daily lesson, reviews, academies and games.
import { S, h, $, api, shuffle, sample, pick, esc, play, playBtn, stopAudio, sfx, teacher, avatar, pyHTML, normPy, toneVariants, stripTones, practicePool, xpFly, celebrateUnlocks, sleep, isCJK, syllables, L, wTokens } from './lib.js';

// ------------------------------------------------------------------ distractors
export function distractors(word, n, { audio = false } = {}) {
  const conf = {}; for (const c of S.stats.confusions || []) { if (c.hanzi === word.hanzi) conf[c.other] = (conf[c.other] || 0) + c.n; if (c.other === word.hanzi) conf[c.hanzi] = (conf[c.hanzi] || 0) + c.n; }
  const tp = L.norm(L.lang === 'zh' ? word.pinyin : word.hanzi), nk = w => L.norm(L.lang === 'zh' ? w.pinyin : w.hanzi);
  let pool = practicePool(10).filter(w => w.hanzi !== word.hanzi && w.english !== word.english && w.pinyin !== word.pinyin && (!audio || nk(w) !== tp));
  if (pool.length < n) pool = S.words.filter(w => w.hanzi !== word.hanzi && w.english !== word.english && nk(w) !== tp);
  const scored = pool.map(w => ({ w, s: (conf[w.hanzi] || 0) * 10 + (w.category === word.category ? 2 : 0) + (w.hanzi.length === word.hanzi.length ? 1.5 : 0) + Math.random() * 3 }));
  scored.sort((a, b) => b.s - a.s);
  return shuffle(scored.slice(0, Math.max(n, Math.min(n + 2, scored.length)))).slice(0, n).map(x => x.w);
}

// ------------------------------------------------------------------ builders
const SKILL = { mc_meaning: 'meaning', mc_hanzi: 'hanzi', mc_audio: 'listening', audio_meaning: 'listening', mc_pinyin: 'tone', fill: 'usage', build: 'usage', translate: 'usage', type_pinyin: 'recall', match: 'meaning', speak: 'speaking' };
export function build(type, word) {
  const tokens = wTokens(word), target = word.ex_target || word.hanzi;
  if (type === 'mc_pinyin' && !L.pronVariants(word.pinyin, 3).length) type = 'mc_meaning';
  if (type === 'fill' && !tokens.includes(target)) type = 'mc_hanzi';
  if (type === 'build' && tokens.filter(L.isWordTok).length < 3) type = 'fill';
  if (type === 'fill' && !tokens.includes(target)) type = 'mc_hanzi';
  return { type, word, skill: SKILL[type] };
}
export function mixFor(words, types, { perWord = null } = {}) {       // one exercise per (word, type), nicely interleaved
  let out = [];
  types.forEach((t, ti) => shuffle(words).forEach(w => out.push(build(perWord ? perWord(w, t, ti) : t, w))));
  for (let i = 1; i < out.length; i++) if (out[i].word === out[i - 1].word) { const j = out.findIndex((e, k) => k > i && e.word !== out[i].word); if (j > 0) [out[i], out[j]] = [out[j], out[i]]; }
  return out;
}
export function adaptiveType(w) {                    // choose what this learner needs most for this word
  const sk = S.stats.skills || {}, acc = k => sk[k] && sk[k].n >= 6 ? sk[k].c / sk[k].n : 1;
  const weights = { mc_meaning: 2, mc_hanzi: 2, mc_audio: 2.5, audio_meaning: 2, fill: 2, mc_pinyin: 2, build: 1.2, type_pinyin: 1.2 };
  if (acc('mc_pinyin') < .75) weights.mc_pinyin += 4;                 // weak on tones -> more tone drills
  if (Math.min(acc('mc_audio'), acc('audio_meaning')) < .75) { weights.mc_audio += 3; weights.audio_meaning += 2; }
  if (acc('fill') < .75) weights.fill += 2;
  if (w.card && w.card.reps < 2) { weights.mc_meaning += 2; weights.type_pinyin = .3; }
  const tot = Object.values(weights).reduce((a, b) => a + b, 0); let r = Math.random() * tot;
  for (const [k, v] of Object.entries(weights)) { r -= v; if (r <= 0) return k; }
  return 'mc_meaning';
}

// ------------------------------------------------------------------ renderers
function options(items, cls, onPick, keyed = true) {
  const box = h('div', { class: 'opts' });
  items.forEach((it, i) => box.append(h('button', { class: 'opt ' + cls, 'data-i': i, onclick: () => onPick(it, box.children[i], box), html: (keyed ? `<span class="k">${i + 1}</span>` : '') + it.html })));
  return box;
}
function mcRender(ex, body, finish, cfg) {
  const w = ex.word, ds = cfg.distractors(), items = shuffle([{ ok: true, word: w, html: cfg.label(w) }, ...ds.map(d => ({ ok: false, word: d.word || d, html: d.html || cfg.label(d) }))]); ex._items = items;
  body.append(h('div', { class: 'ex-q' }, cfg.q), cfg.prompt(), options(items, cfg.cls || '', (it, btn, box) => {
    box.classList.add('locked'); btn.classList.add(it.ok ? 'correct' : 'wrong');
    [...box.children].forEach((b, i) => { if (items[i].ok) b.classList.add('correct'); else if (b !== btn) b.classList.add('dim'); });
    finish(it.ok, it.ok ? null : (it.word && it.word.hanzi));
  }));
  if (cfg.auto) cfg.auto();
}
const hzLabel = w => `<span class="zh">${esc(w.hanzi)}</span>`;
const RENDER = {
  mc_meaning(ex, body, fin) { const w = ex.word; mcRender(ex, body, fin, { q: 'What does this mean?', label: x => esc(x.english), distractors: () => distractors(w, 3),
    prompt: () => h('div', { class: 'ex-prompt' }, h('div', { class: 'hz' }, w.hanzi), ex.exam ? null : h('div', { class: 'py', html: L.pronHTML(w.pinyin) }), h('div', { class: 'row', style: { justifyContent: 'center', marginTop: '10px' } }, playBtn(w.hanzi, { cls: 'sm' }))) }); },
  mc_hanzi(ex, body, fin) { const w = ex.word; mcRender(ex, body, fin, { q: 'Choose the Chinese word', cls: 'zh', label: hzLabel, distractors: () => distractors(w, 3),
    prompt: () => h('div', { class: 'ex-prompt' }, h('div', { class: 'en' }, w.english), h('div', { class: 'sub' }, w.emoji)) }); },
  mc_audio(ex, body, fin) { const w = ex.word; let b; mcRender(ex, body, fin, { q: 'Listen — which word did you hear?', cls: 'zh', label: hzLabel, distractors: () => distractors(w, 3, { audio: true }),
    prompt: () => h('div', { class: 'ex-prompt' }, b = h('button', { class: 'bigplay', onclick: () => play(w.hanzi, { btn: b }) }, '🔊'), h('div', { class: 'sub mt' }, h('button', { class: 'btn ghost sm', onclick: () => play(w.hanzi, { slow: true, btn: b }) }, '🐢 Slower'))),
    auto: () => setTimeout(() => play(w.hanzi, { btn: b }), 350) }); ex.replay = () => play(w.hanzi, { btn: b }); },
  audio_meaning(ex, body, fin) { const w = ex.word; let b; mcRender(ex, body, fin, { q: 'Listen — what does it mean?', label: x => esc(x.english), distractors: () => distractors(w, 3, { audio: true }),
    prompt: () => h('div', { class: 'ex-prompt' }, b = h('button', { class: 'bigplay', onclick: () => play(w.hanzi, { btn: b }) }, '🔊'), h('div', { class: 'sub mt' }, h('button', { class: 'btn ghost sm', onclick: () => play(w.hanzi, { slow: true, btn: b }) }, '🐢 Slower'))),
    auto: () => setTimeout(() => play(w.hanzi, { btn: b }), 350) }); ex.replay = () => play(w.hanzi, { btn: b }); },
  mc_pinyin(ex, body, fin) { const w = ex.word; mcRender(ex, body, fin, { q: L.pronQ, cls: 'py', label: x => L.pronHTML(x.pinyin || x), distractors: () => L.pronVariants(w.pinyin, 3).map(v => ({ html: L.pronHTML(v), word: null })),
    prompt: () => h('div', { class: 'ex-prompt' }, h('div', { class: 'hz' }, w.hanzi), h('div', { class: 'sub' }, w.english), ex.exam ? null : h('div', { class: 'row', style: { justifyContent: 'center', marginTop: '10px' } }, playBtn(w.hanzi, { cls: 'sm' }))) }); },
  fill(ex, body, fin) { const w = ex.word, tg = w.ex_target || w.hanzi, BL = '\u0000'; const sent = esc(L.join(wTokens(w).map(t => t === tg ? BL : t))).replace(BL, '<span style="color:var(--red);letter-spacing:2px">＿＿＿</span>');
    mcRender(ex, body, fin, { q: 'Fill in the blank', cls: 'zh', label: hzLabel, distractors: () => distractors(w, 3).filter(d => !wTokens(w).includes(d.ex_target || d.hanzi)),
      prompt: () => h('div', { class: 'ex-prompt' }, h('div', { class: 'hz', style: { fontSize: '40px' }, html: sent }), h('div', { class: 'sub' }, w.ex_english)) }); },
  translate(ex, body, fin) { const w = ex.word; mcRender(ex, body, fin, { q: 'Translate this sentence', label: x => esc(x.ex_english),
      distractors: () => sample(practicePool(12).filter(x => x.hanzi !== w.hanzi && x.ex_english !== w.ex_english), 3),
      prompt: () => h('div', { class: 'ex-prompt' }, h('div', { class: 'hz', style: { fontSize: '38px' } }, w.example), h('div', { class: 'row', style: { justifyContent: 'center', marginTop: '10px' } }, playBtn(w.example, { cls: 'sm' }))) }); },
  mc_custom(ex, body, fin) {
    let b; const go = slow => ex.playFn ? ex.playFn(b) : play(ex.audio, { btn: b, slow });
    body.append(h('div', { class: 'ex-q' }, ex.q), h('div', { class: 'ex-prompt' }, ex.audio || ex.playFn ? [b = h('button', { class: 'bigplay', onclick: () => go(false) }, '🔊'), ex.audio ? h('div', { class: 'sub mt' }, h('button', { class: 'btn ghost sm', onclick: () => go(true) }, '🐢 Slower')) : null] : null,
      ex.promptHTML ? h('div', { html: ex.promptHTML }) : null), options(ex.options, ex.cls || '', (it, btn, box) => {
        box.classList.add('locked'); btn.classList.add(it.ok ? 'correct' : 'wrong'); [...box.children].forEach((x, i) => { if (ex.options[i].ok) x.classList.add('correct'); else if (x !== btn) x.classList.add('dim'); }); fin(it.ok, null); }));
    if (ex.audio || ex.playFn) { if (!ex.noauto) setTimeout(() => go(false), 350); ex.replay = () => go(false); }
  },
  build(ex, body, fin) {
    const w = ex.word, target = wTokens(w).filter(L.isWordTok); let tiles = shuffle(target), guard = 0;
    while (tiles.join('') === target.join('') && guard++ < 10) tiles = shuffle(target);
    const placed = [], line = h('div', { class: 'tiles slotline' }), bank = h('div', { class: 'tiles' });
    const check = h('button', { class: 'btn red lg', disabled: true, onclick: () => { check.remove(); const ok = placed.map(p => p.t).join('') === target.join(''); fin(ok, null); } }, 'Check');
    const sync = () => { check.disabled = placed.length !== target.length; };
    tiles.forEach(t => { const b = h('button', { class: 'tile' }, t); b.onclick = () => { if (ex.done) return; sfx('click'); const c = h('button', { class: 'tile' }, t); const rec = { t, c, b };
      c.onclick = () => { if (ex.done) return; c.remove(); b.classList.remove('used'); placed.splice(placed.indexOf(rec), 1); sync(); }; placed.push(rec); line.append(c); b.classList.add('used'); sync(); }; bank.append(b); });
    body.append(h('div', { class: 'ex-q' }, 'Build the sentence'), h('div', { class: 'ex-prompt', style: { paddingBottom: '10px' } }, h('div', { class: 'en', style: { fontSize: '26px' } }, w.ex_english)), line, bank, h('div', { class: 'center mt-lg' }, check));
  },
  type_pinyin(ex, body, fin) {
    const w = ex.word, inp = h('input', { class: 'input typein', placeholder: L.typeHint, autocomplete: 'off', spellcheck: 'false' });
    const go = () => { if (ex.done || !inp.value.trim()) return; const v = inp.value.trim(); const ok = L.typeCheck(v, w); inp.disabled = true; btn.remove(); fin(ok, null); };
    const btn = h('button', { class: 'btn red lg', onclick: go }, 'Check');
    inp.addEventListener('keydown', e => { if (e.key === 'Enter') { e.stopPropagation(); go(); } e.stopPropagation(); });
    body.append(h('div', { class: 'ex-q' }, L.typeQ), h('div', { class: 'ex-prompt' }, h('div', { class: 'en' }, w.english), h('div', { class: 'sub' }, w.emoji)), inp, h('div', { class: 'center mt-lg' }, btn));
    setTimeout(() => inp.focus(), 100);
  },
  match(ex, body, fin) {
    const ws = ex.words, left = shuffle(ws), right = shuffle(ws); let sel = null, errors = {}, gone = 0;
    const grid = h('div', { class: 'match' });
    const mk = (w, side) => { const b = h('button', { class: 'opt ' + (side === 'l' ? 'zh' : ''), html: side === 'l' ? esc(w.hanzi) : esc(w.english) }); b.onclick = () => {
      if (side === 'l') play(w.hanzi, { lip: false });
      if (!sel || sel.side === side) { if (sel) sel.b.classList.remove('sel'); sel = { w, side, b }; b.classList.add('sel'); return; }
      if (sel.w === w) { sfx('ok'); b.classList.add('gone'); sel.b.classList.add('gone'); sel.b.classList.remove('sel'); sel = null; gone++; if (gone === ws.length) fin(Object.keys(errors).length === 0, null, ws.map(x => ({ word: x, ok: !errors[x.hanzi] }))); }
      else { sfx('bad'); errors[w.hanzi] = errors[sel.w.hanzi] = true; b.classList.add('wrong'); const sb = sel.b; sb.classList.add('wrong'); sb.classList.remove('sel'); sel = null; setTimeout(() => { b.classList.remove('wrong'); sb.classList.remove('wrong'); }, 450); }
    }; return b; };
    for (let i = 0; i < ws.length; i++) grid.append(mk(left[i], 'l'), mk(right[i], 'r'));
    body.append(h('div', { class: 'ex-q' }, 'Match the pairs'), grid);
  },
};

// ------------------------------------------------------------------ runner
export function runExercises(container, list, { context = 'practice', stage = '', requeue = true, exam = false, quiet = false, onAnswer = null, top = true } = {}) {
  return new Promise(resolve => {
    const queue = list.map(e => ({ ...e, exam, tries: 0 })), total0 = queue.length;
    const res = { total: 0, correct: 0, wrong: [], listening: 0, xp: 0, firstTry: {} }; let i = 0, streak = 0, cur = null, awaiting = false, t0 = 0;
    const barI = h('i', { style: { width: '0%' } }), cnt = h('div', { class: 'cnt' }), body = h('div', {}), foot = h('div', {});
    const wrap = h('div', { class: 'ex-wrap' }, top ? h('div', { class: 'ex-top' }, stage ? h('div', { class: 'stage' }, stage) : null, h('div', { class: 'bar' + (exam ? ' red' : '') }, barI), cnt) : null, body, foot);
    container.replaceChildren(wrap);
    const onKey = e => {
      if (!wrap.isConnected) { document.removeEventListener('keydown', onKey); return; }
      if (e.key === 'Enter' && awaiting) { e.preventDefault(); next(); }
      else if (/^[1-4]$/.test(e.key) && !awaiting) { const o = body.querySelectorAll('.opts:not(.locked) .opt')[+e.key - 1]; if (o) o.click(); }
      else if (e.key === ' ' && cur && cur.replay && !awaiting && e.target.tagName !== 'INPUT') { e.preventDefault(); cur.replay(); }
    };
    document.addEventListener('keydown', onKey);
    const done = () => { document.removeEventListener('keydown', onKey); stopAudio(); resolve(res); };
    function show() {
      if (i >= queue.length) return done();
      cur = queue[i]; window.__linCur = cur; awaiting = false; foot.replaceChildren(); barI.style.width = Math.round(100 * i / queue.length) + '%'; cnt.textContent = `${Math.min(i + 1, queue.length)} / ${queue.length}`;
      const b = h('div', { class: 'ex-body' }); body.replaceChildren(b); t0 = performance.now();
      RENDER[cur.type](cur, b, finish);
      if (!quiet) avatar.set('listening', 0);
    }
    async function finish(ok, chosen, multi) {
      if (cur.done) return; cur.done = true; awaiting = true; const ms = Math.round(performance.now() - t0), w = cur.word || (cur.words && cur.words[0]) || null;
      const first = cur.tries === 0; cur.tries++;
      const entries = multi || [{ word: w || { hanzi: '·' + i }, ok }];
      if (first) { res.total += entries.length; for (const e of entries) { res.firstTry[e.word.hanzi + '|' + cur.type] = e.ok; if (e.ok) res.correct++; else if (!res.wrong.includes(e.word.hanzi)) res.wrong.push(e.word.hanzi); } if (cur.skill === 'listening') res.listening++; }
      if (!cur.nolog) for (const e of entries) api.post('/api/answer', { hanzi: e.word.hanzi, correct: e.ok, ex_type: cur.type, ms, chosen, context }).then(r => { if (r.xp) { res.xp += r.xp; } if (!e.ok && r.wrong_total >= 3 && !quiet && !exam) setTimeout(() => teacher.say('wrong_repeat', { mood: 'smirk', speak: false }), 900); });
      if (ok) { streak++; sfx('ok'); if (!multi && !cur.nolog) xpFly(context === 'practice' || context === 'game' ? 3 : 5, innerWidth / 2 - 100, innerHeight - 190); }
      else { streak = 0; sfx('bad'); if (requeue && cur.tries < 3) queue.push({ ...cur, done: false, tries: cur.tries }); }
      if (!quiet) {
        if (ok && streak > 0 && streak % 5 === 0) teacher.say('streak3', { mood: 'joy', speak: 'zh' });
        else if (ok) teacher.say(`{${pick(S.teacher.lines.correct)}} ${pick(S.teacher.lines.correct_en)}`, { mood: pick(['happy', 'happy', 'proud', 'smirk']), speak: exam ? false : 'zh', ms: 2200 });
        else teacher.say(`${pick(S.teacher.lines.wrong)} ${pick(S.teacher.lines.wrong_en)}`, { mood: pick(['sad', 'frustrated', 'stern', 'surprised']), speak: false, ms: 2600 });
      }
      onAnswer && onAnswer(ok, cur, res);
      const info = cur.explain ? h('div', { class: 'ans' }, cur.explain) : w && cur.type !== 'match' ? h('div', { class: 'ans' }, h('span', { class: 'zh' }, w.hanzi + ' '), h('span', { class: 'py', html: L.pronHTML(w.pinyin) }), ' — ' + w.english, ['build', 'fill', 'translate'].includes(cur.type) ? h('div', {}, h('span', { class: 'zh' }, w.example), ' ', h('span', { class: 'small', html: pyHTML(w.ex_pinyin) })) : null) : null;
      const cont = h('button', { class: 'btn lg ' + (ok ? 'jade' : 'red'), onclick: next }, i + 1 >= queue.length ? 'Finish' : 'Continue', h('kbd', { style: { marginLeft: '6px', color: '#333' } }, '↵'));
      foot.replaceChildren(h('div', { class: 'ex-foot ' + (ok ? 'good' : 'bad') }, h('div', { class: 'grow' }, h('div', { class: 'ttl' }, ok ? pick(['Correct!', 'Right!', 'Exactly.', 'Well done!']) : (cur.type === 'match' ? 'Matched — with a few slips' : 'Not quite — the answer is:')), info),
        w && (!['mc_audio', 'audio_meaning'].includes(cur.type) || !ok) ? playBtn(['build', 'fill', 'translate'].includes(cur.type) ? w.example : w.hanzi, { cls: 'sm' }) : null, cont));
      if (!ok && w && cur.type !== 'match' && !exam) setTimeout(() => play(['build', 'translate'].includes(cur.type) ? w.example : w.hanzi), 500);
      cont.focus({ preventScroll: true });
    }
    function next() { if (!awaiting) return; i++; show(); }
    show();
  });
}

// ------------------------------------------------------------------ speaking widget (record -> local recognition + pitch contour)
export function drawPitch(svg, ref, mine) {
  const W = 600, H = 150, pad = 14; svg.setAttribute('viewBox', `0 0 ${W} ${H}`); svg.innerHTML = '';
  const all = [...ref, ...mine].filter(v => v != null); const lo = Math.min(-6, ...all), hi = Math.max(6, ...all);
  const line = (arr, col, wd) => { if (!arr.length) return; let d = '', pen = false; arr.forEach((v, i) => { if (v == null) { pen = false; return; } const x = pad + i / Math.max(1, arr.length - 1) * (W - 2 * pad), y = H - pad - (v - lo) / (hi - lo) * (H - 2 * pad); d += (pen ? 'L' : 'M') + x.toFixed(1) + ' ' + y.toFixed(1); pen = true; });
    svg.insertAdjacentHTML('beforeend', `<path d="${d}" fill="none" stroke="${col}" stroke-width="${wd}" stroke-linecap="round" stroke-linejoin="round"/>`); };
  svg.insertAdjacentHTML('beforeend', `<line x1="${pad}" x2="${W - pad}" y1="${H / 2}" y2="${H / 2}" stroke="#E6DFD1" stroke-dasharray="4 5"/>`);
  line(ref, '#2B3A67', 5); line(mine, '#D5402E', 4);
}
const TN = { 1: '1st', 2: '2nd', 3: '3rd', 4: '4th', 5: 'neutral' };
export function speakWidget(text, pinyin, { onResult = null, english = '' } = {}) {
  let recording = false, lvlTimer = null, attempts = 0;
  const out = h('div', { class: 'mt' }), btn = h('button', { class: 'rec-btn', title: 'Click to record, click again to stop' }, '🎙️'), hint = h('div', { class: 'muted small mt' }, 'Click the microphone, say it, click again.');
  const slow = text.length <= 4;
  const el = h('div', { class: 'center' },
    h('div', { class: 'ex-prompt', style: { paddingBottom: '12px' } }, h('div', { class: 'hz', style: text.length > (L.lang === 'zh' ? 5 : 14) ? { fontSize: '40px' } : {} }, text), pinyin ? h('div', { class: 'py', html: L.pronHTML(pinyin) }) : null, english ? h('div', { class: 'sub' }, english) : null),
    h('div', { class: 'row', style: { justifyContent: 'center', gap: '18px' } }, playBtn(text), slow ? playBtn(text, { slow: true }) : null, btn), hint, out);
  async function stop() {
    recording = false; clearInterval(lvlTimer); btn.classList.remove('rec'); btn.textContent = '⏳'; btn.disabled = true; hint.textContent = 'Listening to your recording…'; avatar.set('thinking', 0);
    const r = await api.post('/api/rec/stop', { expected: text }); btn.textContent = '🎙️'; btn.disabled = false; attempts++; render(r); celebrateUnlocks(r.unlocked);
    onResult && onResult(r, attempts);
  }
  function render(r) {
    out.replaceChildren();
    if (r.error === 'silent') { hint.textContent = 'I heard nothing. Check your microphone and try again.'; teacher.say('speak_bad', { mood: 'surprised', speak: false }); return; }
    hint.textContent = 'Try again as often as you like.';
    if (r.text != null) {
      const v = r.verdict; teacher.say(v === 'good' ? 'speak_good' : v === 'tone' ? 'speak_tone' : 'speak_bad', { mood: v === 'good' ? 'joy' : v === 'tone' ? 'thinking' : 'sad', speak: v === 'good' ? 'zh' : false }); sfx(v === 'good' ? 'ok' : 'bad');
      out.append(h('div', { class: 'syls' }, r.detail.map(d => h('div', { class: 'syl ' + d.state }, h('div', { class: 'hz' }, d.hanzi), h('small', {}, d.label || (d.state === 'ok' ? '✓ ' + TN[d.tone] : d.state === 'tone' ? `tone: heard ${TN[d.heard_tone]}, need ${TN[d.tone]}` : d.state === 'wrong' ? `heard “${d.heard_syl || '?'}”` : 'not heard'))))),
        h('div', { class: 'mt small' }, h('b', {}, `Score ${r.score}% `), h('span', { class: 'muted' }, '· I heard: '), h('span', { class: 'zh', style: { fontSize: '18px' } }, r.text || '—'), ' ', h('span', { class: 'muted' }, r.heard_pinyin || '')));
    } else out.append(h('div', { class: 'notice' }, r.stt && r.stt.error && /Smart App Control/.test(r.stt.error) ? r.stt.error : 'Speech recognition is not available right now, so I cannot score this automatically. Compare your melody with mine below and listen to yourself.'));
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.setAttribute('class', 'pitch'); out.append(h('div', { class: 'mt' }, svg, h('div', { class: 'legend' }, h('span', {}, h('i', { style: { background: '#2B3A67' } }), 'Teacher’s melody'), h('span', {}, h('i', { style: { background: '#D5402E' } }), 'Your melody'),
      h('button', { class: 'btn ghost sm', onclick: e => play('', { url: '/api/rec/last.wav?t=' + Date.now(), lip: false, btn: e.currentTarget }) }, '▶ Hear yourself'))));
    drawPitch(svg, r.ref_pitch || [], r.pitch || []);
  }
  btn.onclick = async () => {
    if (recording) return stop();
    stopAudio(); const r = await api.post('/api/rec/start'); if (!r.ok) { hint.textContent = ''; out.replaceChildren(h('div', { class: 'notice bad', style: { textAlign: 'left' } }, h('b', {}, '🎙️ No microphone. '), r.message || r.error || '', h('div', { class: 'small mt' }, 'You can still listen and repeat out loud. In the daily lesson, “I can’t use a microphone right now” lets you continue.'))); avatar.set('surprised', 2500); return; }
    recording = true; btn.classList.add('rec'); btn.textContent = '■'; hint.textContent = 'Recording… click to stop.'; avatar.set('listening', 0);
    lvlTimer = setInterval(async () => { const l = await api.get('/api/rec/level'); btn.style.setProperty('--lvl', 1 + l.level * .5); }, 120);
    setTimeout(() => { if (recording) stop(); }, 9000);
  };
  el.cleanup = () => { if (recording) { clearInterval(lvlTimer); api.post('/api/rec/cancel'); } };
  return el;
}
