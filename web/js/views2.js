// Conversation Room, Pronunciation Studio, Character Studio, Listening Challenges, Mini Games.
import { S, h, $, api, W, learned, teacher, avatar, sfx, play, playBtn, confetti, modal, toast, shuffle, sample, pick, esc, logEvent, practicePool, isCJK, normPy, stopAudio, sleep, reloadWords, L, wTokens, tz } from './lib.js';
import { runExercises, mixFor, build, adaptiveType, speakWidget, distractors } from './exercises.js';
import { head, backBtn, session, pseudo, sentenceExercises, lookupPop } from './views.js';

const go = (...a) => window.linGo(...a);
const tabsBar = (items, cur, on) => { const t = h('div', { class: 'tabs' }); const draw = c => { t.replaceChildren(...items.map(([k, l]) => h('button', { class: 'tab' + (c === k ? ' active' : ''), onclick: () => { draw(k); on(k); } }, l))); }; draw(cur); return t; };
const stopKeys = el => { el.addEventListener('keydown', e => e.stopPropagation()); return el; };

// ================================================================== CONVERSATION ROOM
function lcsRatio(a, b) { if (!a.length || !b.length) return 0; const m = Array.from({ length: a.length + 1 }, () => new Array(b.length + 1).fill(0));
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) m[i][j] = a[i - 1] === b[j - 1] ? m[i - 1][j - 1] + 1 : Math.max(m[i - 1][j], m[i][j - 1]); return 2 * m[a.length][b.length] / (a.length + b.length); }
const onlyCJK = s => [...s].filter(isCJK).join('');
export function conversationView(el, param) {
  let tab = (param && param.tab) || 'scenarios'; const body = h('div'); let cleanup = null;
  el.append(head('会话 · Conversation Room', 'Talk with Teacher Lin', 'Type Chinese characters or pinyin, or use the microphone. Every reply is spoken back to you.'),
    tabsBar([['scenarios', '🎭 Guided scenarios'], ['free', '✨ Free talk (local AI)'], ['tools', '📖 Dictionary & tools']], tab, k => { tab = k; draw(); }), body);
  function chatUI({ onSend, placeholder, hints = null, extra = null }) {
    const log = h('div', { class: 'chat-log' }), inp = stopKeys(h('input', { class: 'input grow', placeholder })), hintBox = h('div', { class: 'hints hidden' });
    let recording = false; const mic = h('button', { class: 'icon-btn', title: 'Speak' }, '🎙️');
    const add = (cls, ...kids) => { const m = h('div', { class: 'msg ' + cls }, ...kids); log.append(m); log.scrollTop = log.scrollHeight; return m; };
    const send = () => { const v = inp.value.trim(); if (!v) return; inp.value = ''; onSend(v, api2); };
    inp.addEventListener('keydown', e => { if (e.key === 'Enter') send(); });
    mic.onclick = async () => {
      if (!recording) { stopAudio(); const r = await api.post('/api/rec/start'); if (!r.ok) return toast('🎙️ ' + esc(r.message || 'Microphone not available.'), { ms: 9000 }); recording = true; mic.classList.add('playing'); mic.textContent = '■'; avatar.set('listening', 0); setTimeout(() => recording && mic.onclick(), 10000); }
      else { recording = false; mic.classList.remove('playing'); mic.textContent = '⏳'; const r = await api.post('/api/rec/stop', { expected: '' }); mic.textContent = '🎙️'; if (r.text) { inp.value = r.text; send(); } else toast(r.error === 'silent' ? 'I heard nothing.' : 'Speech recognition is not available.'); }
    };
    const api2 = { add, teacher(zh, py, en, speak = true) { const m = add('t', h('div', { class: 'row', style: { alignItems: 'flex-start' } }, h('div', { class: 'grow' }, h('div', { class: 'hz' }, zh), py ? h('div', { class: 'py', html: L.pronHTML(py) }) : null, en ? h('div', { class: 'en' }, en) : null), playBtn(zh, { cls: 'sm' }))); if (speak) play(zh); avatar.set('happy', 2500); return m; },
      me(text, py) { return add('me', h('div', { class: 'hz' }, text), py ? h('div', { class: 'py' }, py) : null); }, sys(html) { return add('sys', h('div', { html })); },
      setHints(list) { hintBox.replaceChildren(...(list || []).map(r => h('button', { class: 'hint', onclick: () => { inp.value = r[0]; send(); } }, h('span', { class: 'hz' }, r[0]), h('small', {}, r[1] + ' · ' + r[2])))); } };
    const ui = h('div', { class: 'card chat' }, log, hintBox, h('div', { class: 'chat-in' }, hints ? h('button', { class: 'btn ghost sm', onclick: () => hintBox.classList.toggle('hidden') }, '💡 Hints') : null, extra, inp, mic, h('button', { class: 'btn red', onclick: send }, 'Send')));
    cleanup = () => { if (recording) api.post('/api/rec/cancel'); };
    setTimeout(() => inp.focus(), 100);
    return { ui, ...api2 };
  }
  function scenario(sc) {
    let i = 0; const name = S.settings.name || '朋友', fill = s => s.replace('{name}', name);
    const c = chatUI({ placeholder: tz('Reply in Chinese or pinyin…', 'Reply in Spanish…'), hints: true, onSend(v, ui) {
      const st = sc.steps[i]; if (!st) return; const cj = onlyCJK(v); let best = 0, bi = 0;
      st.replies.forEach((r, k) => { const sc2 = L.lang !== 'zh' ? lcsRatio(L.key(v), L.key(fill(r[0]))) : cj ? lcsRatio(cj, onlyCJK(fill(r[0]))) : lcsRatio(normPy(v), normPy(fill(r[1]))); if (sc2 > best) { best = sc2; bi = k; } });
      ui.me(v);
      if (best < 0.6) { sfx('bad'); avatar.set('thinking', 2500); ui.sys(tz('我不太明白。I didn’t quite get that — try again, or open 💡 Hints. Any of the suggested answers works, in characters or pinyin.', '¿Cómo? I didn’t quite get that — try again, or open 💡 Hints. Any of the suggested answers works; accents are optional.')); return; }
      const r = st.replies[bi]; sfx('ok'); if (best < 0.99) ui.add('fix', h('div', { class: 'small muted' }, 'Model answer'), h('div', { class: 'hz' }, fill(r[0])), h('div', { class: 'py', html: L.pronHTML(fill(r[1])) }), h('div', { class: 'en' }, fill(r[2])));
      i++; setTimeout(step, 700);
    } });
    const step = () => { const st = sc.steps[i];
      if (!st) { c.sys('🎉 Conversation complete! <b>+40 XP</b>'); c.setHints([]); logEvent('conversation', sc.id, 40); teacher.say(tz('你说得很好！A whole conversation in Chinese. Not bad at all.', '{¡Hablas como un madrileño!} A whole conversation in Spanish. ¡Olé!'), { mood: 'joy', speak: false }); confetti(70); return; }
      c.teacher(st.t[0], st.t[1], st.t[2]); c.setHints(st.replies.map(r => r.map(fill))); };
    body.replaceChildren(backBtn('All scenarios', draw), h('div', { class: 'row mb' }, h('h2', { class: 'grow' }, sc.emoji + ' ' + sc.title), h('span', { class: 'chip gold' }, 'Scripted role-play — not AI')), c.ui); step();
  }
  async function free() {
    body.replaceChildren(h('div', { class: 'card muted' }, 'Checking for a local AI model…')); const st = await api.get('/api/chat/status');
    if (!st.model) { body.replaceChildren(h('div', { class: 'card col' }, h('h2', {}, 'Free conversation needs a local AI model'), h('p', { class: 'muted', style: { margin: 0 } }, 'Open-ended conversation, sentence correction and free translation are generated by an AI language model. To keep everything free and private, this app uses a model that runs on your own laptop through Ollama — it is not installed yet, so this tab is honest about being switched off. The guided scenarios and the dictionary work without it.'),
      h('div', { class: 'notice info' }, h('b', {}, 'One-time setup (free, about 3 GB of disk, no account):'), h('ol', { style: { margin: '8px 0 0', paddingLeft: '18px' } }, h('li', {}, 'Install Ollama from ollama.com (or run ', h('kbd', {}, 'winget install Ollama.Ollama'), ').'), h('li', {}, 'In a terminal run ', h('kbd', {}, 'ollama pull qwen2.5:3b'), ' — a model that is strong in Chinese and fits your 16 GB of RAM.'), h('li', {}, 'Come back and press “Check again”.'))),
      h('div', { class: 'row' }, h('span', { class: 'chip' }, st.running ? 'Ollama is running, but no model is installed' : 'Ollama not detected'), h('span', { class: 'grow' }), h('button', { class: 'btn', onclick: free }, 'Check again')))); return; }
    const msgs = []; let mode = 'chat', turns = 0, rewarded = false;
    const modeSel = h('select', { class: 'input', style: { padding: '8px 10px' }, onchange: e => mode = e.target.value }, [['chat', 'Chat'], ['correct', 'Correct my sentence'], ['translate', 'Translate']].map(([v, t]) => h('option', { value: v }, t)));
    const c = chatUI({ placeholder: tz('Say anything — Chinese, pinyin or English…', 'Say anything — Spanish or English…'), extra: modeSel, async onSend(v, ui) {
      ui.me(v); msgs.push({ role: 'user', content: v }); const wait = ui.sys(`${L.teacherName[0]} is thinking…`); avatar.set('thinking', 0);
      const r = await api.post('/api/chat', { messages: msgs, mode }); wait.remove();
      if (r.error) { ui.sys('The local model did not answer: ' + esc(r.error)); return; }
      msgs.push({ role: 'assistant', content: r.zh }); if (r.correction && r.correction !== v) ui.add('fix', h('div', { class: 'small muted' }, 'Correction'), h('div', { class: 'hz' }, r.correction));
      ui.teacher(r.zh, r.pinyin, r.en); if (r.note) ui.sys('💡 ' + esc(r.note));
      if (++turns >= 5 && !rewarded) { rewarded = true; logEvent('conversation', 'free', 40); }
    } });
    body.replaceChildren(h('div', { class: 'row mb' }, h('h2', { class: 'grow' }, '✨ Free talk'), h('span', { class: 'chip jade' }, 'AI-generated · ' + st.model + ' · runs on this laptop')), h('div', { class: 'notice small mb' }, 'A small local model: fluent, but it can make mistakes — treat corrections as a second opinion, not gospel.'), c.ui);
    if (L.lang === 'es') c.teacher('¡Hola! ¿De qué quieres hablar hoy?', '', 'Hi! What would you like to talk about today?'); else c.teacher('你好！今天你想聊什么？', 'Nǐ hǎo! Jīntiān nǐ xiǎng liáo shénme?', 'Hello! What would you like to chat about today?');
  }
  function tools() {
    const out = h('div', { class: 'col mt' }), inp = stopKeys(h('input', { class: 'input grow', placeholder: L.lang === 'es' ? 'A Spanish word or verb form, or an English word…' : 'A Chinese word or sentence, or an English word…' }));
    const run = async () => { const v = inp.value.trim(); if (!v) return; const r = await api.get('/api/dict?q=' + encodeURIComponent(v));
      out.replaceChildren(r.kind === 'zh' ? h('div', { class: 'sentence' }, playBtn(v), h('div', {}, h('div', { class: 'hz' }, v), h('div', { class: 'py', html: L.pronHTML(r.pinyin) }), h('div', { class: 'en' }, 'Pinyin generated automatically — word-by-word breakdown below.'))) : null,
        ...(r.items.length ? r.items.map(i => h('div', { class: 'card row', style: { padding: '14px 18px' } }, playBtn(i.hanzi, { cls: 'sm' }), h('div', { class: 'zh', style: { fontSize: '28px', minWidth: '90px' } }, i.hanzi), h('div', { class: 'grow' }, h('div', { class: 'py', html: L.pronHTML(i.pinyin) }), h('div', { class: 'small' }, i.defs.join('; '))), i.mine || W(i.hanzi) ? h('span', { class: 'chip jade' }, 'in your course') : null)) : [h('div', { class: 'notice' }, 'Nothing found. The dictionary matches single words; for full-sentence translation use Free talk with the local AI.')])); };
    inp.addEventListener('keydown', e => { if (e.key === 'Enter') run(); });
    body.replaceChildren(h('div', { class: 'card' }, h('div', { class: 'row mb' }, h('h2', { class: 'grow' }, '📖 Dictionary'), h('span', { class: 'chip' }, L.lang === 'es' ? 'Course words & verbs · offline · not AI' : 'CC-CEDICT · offline · not AI')), h('div', { class: 'row' }, inp, h('button', { class: 'btn', onclick: run }, 'Look up')), out));
  }
  function list() { body.replaceChildren(h('div', { class: 'grid g2' }, S.scenarios.map(sc => h('div', { class: 'card click theme', onclick: () => scenario(sc) }, h('div', { class: 'em' }, sc.emoji), h('div', { class: 'grow' }, h('b', {}, sc.title), h('div', { class: 'small muted' }, sc.desc)), h('span', { class: 'chip indigo' }, 'HSK ' + sc.hsk)))),
    h('div', { class: 'notice info mt' }, 'Guided scenarios are scripted role-plays: Teacher Lin’s lines are fixed and your reply is matched against several accepted answers (characters, pinyin or speech). For open-ended AI conversation see the “Free talk” tab.')); }
  function draw() { cleanup && cleanup(); cleanup = null; ({ scenarios: list, free, tools })[tab](); }
  draw();
  return () => cleanup && cleanup();
}

// ================================================================== PRONUNCIATION STUDIO
const TONES = [['1st tone', 'mā', 'High & level', 'M10 22 L110 22', 't1', 'Sing one steady high note. Don’t let it sag.'], ['2nd tone', 'má', 'Rising', 'M10 62 Q70 54 110 16', 't2', 'Like asking “What?” — start mid, go up.'], ['3rd tone', 'mǎ', 'Low dip', 'M10 44 Q46 92 70 74 Q92 58 110 40', 't3', 'Go low and stay low; your voice may creak. In fast speech it is mostly just LOW.'], ['4th tone', 'mà', 'Falling', 'M10 12 L110 78', 't4', 'A sharp, confident drop — like saying “No!”.'], ['Neutral', 'ma', 'Light & short', 'M52 50 L68 50', 't5', 'No melody of its own: quick and unstressed, as in 吗 or 妈妈’s second syllable.']];
const TC = { t1: '#D5402E', t2: '#C4862A', t3: '#2C8A68', t4: '#2F5FB0', t5: '#8A8FA0' };
export function pronunciationView(el, param) {
  if (L.lang === 'es') return esPronunciationView(el, param);
  let tab = (param && param.tab) || 'tones'; const body = h('div'); let widget = null;
  const P = S.pron, back = () => go('pronunciation', { tab });
  el.append(head('发音 · Pronunciation Studio', 'Tones are not decoration', 'In Mandarin the melody of a syllable is part of the word. Train your ears first — your mouth follows.'),
    tabsBar([['tones', 'The tones'], ['drill', 'Tone drills'], ['sounds', 'Initials & finals'], ['tricky', 'Difficult sounds'], ['record', 'Record & compare']], tab, k => { tab = k; draw(); }), body);
  const sound = (sy, hz, py, tip) => h('div', { class: 'sound', onclick: () => play(hz, { slow: true }) }, h('div', { class: 'sy' }, sy), h('div', { style: { minWidth: '62px' } }, h('div', { class: 'hz' }, hz), h('div', { class: 'py small', html: L.pronHTML(py) })), h('small', { class: 'grow' }, tip));
  const toneQ = n => sample(P.tone_sets.flat(), n).map(x => ({ type: 'mc_custom', nolog: true, skill: 'tone', q: 'Which tone do you hear?', audio: x[0], cls: 'py', explain: `${x[0]} ${x[1]} — ${x[2]}`,
    options: [1, 2, 3, 4].map(t => ({ html: `<span class="t${t}">${['1st — level ˉ', '2nd — rising ˊ', '3rd — dipping ˇ', '4th — falling ˋ'][t - 1]}</span>`, ok: P.tone_sets.some(s => s[t - 1] === x) })) }));
  const pairQ = (pairs, n) => sample(pairs, Math.min(n, pairs.length)).map(pr => { const a = pr[0], b = pr[1], target = pick([a, b]); return { type: 'mc_custom', nolog: true, q: 'Which one did you hear?', audio: target[0], cls: '', explain: pr[2] || `${a[0]} ${a[1]} vs ${b[0]} ${b[1]}`,
    options: shuffle([a, b]).map(x => ({ html: `<span class="zh" style="font-size:30px">${x[0]}</span><br>${L.pronHTML(x[1])}${x[2] ? ' · ' + esc(x[2]) : ''}`, ok: x === target })) }; });
  function draw() {
    widget && widget.cleanup && widget.cleanup(); widget = null;
    if (tab === 'tones') body.replaceChildren(h('div', { class: 'grid', style: { gridTemplateColumns: 'repeat(5, minmax(0,1fr))', gap: '12px' } }, TONES.map(t => h('div', { class: 'card click tonecard', onclick: () => play({ 'mā': '妈', 'má': '麻', 'mǎ': '马', 'mà': '骂', 'ma': '吗' }[t[1]], { slow: true }) },
        h('div', { html: `<svg viewBox="0 0 120 96"><line x1="6" x2="6" y1="8" y2="88" stroke="#E6DFD1" stroke-width="2"/><path d="${t[3]}" fill="none" stroke="${TC[t[4]]}" stroke-width="7" stroke-linecap="round"/></svg>` }), h('b', { class: t[4] }, t[1]), h('div', { style: { fontWeight: 700, fontSize: '13px' } }, t[0] + ' · ' + t[2]), h('div', { class: 'small muted', style: { marginTop: '4px', lineHeight: 1.4 } }, t[5])))),
      h('h3', { class: 'mt-lg mb' }, 'Same syllable, four tones, four different words — click to listen'),
      h('div', { class: 'card', style: { padding: '8px 16px' } }, h('table', { class: 'tbl' }, h('tbody', {}, P.tone_sets.map(set => h('tr', {}, set.map((x, i) => h('td', { style: { cursor: 'pointer' }, onclick: () => play(x[0], { slow: true }) }, h('span', { class: 'zh', style: { fontSize: '26px' } }, x[0]), ' ', h('b', { class: 't' + (i + 1) }, x[1]), h('div', { class: 'small muted' }, x[2])))))))),
      h('div', { class: 'tonebox mt-lg' }, h('div', { style: { fontSize: '20px' } }, '🎵'), h('div', {}, h('b', {}, 'Tone changes you will hear constantly'), h('ul', {}, h('li', {}, 'Two 3rd tones together: the first becomes 2nd. 你好 is said “ní hǎo”.'), h('li', {}, '不 (bù) becomes bú before a 4th tone: 不是 bú shì.'), h('li', {}, '一 (yī) becomes yí before a 4th tone and yì before the others: 一个 yí ge, 一天 yì tiān.')))));
    else if (tab === 'drill') body.replaceChildren(h('div', { class: 'grid g2' },
      h('div', { class: 'card click', onclick: () => session(el, toneQ(10), { title: 'Tone identification', back, backLabel: 'Studio', event: { kind: 'tone_drill', min: 70 }, xp: 20, requeue: false, again: () => { go('pronunciation', { tab: 'drill' }); } }) }, h('div', { style: { fontSize: '34px' } }, '👂'), h('h3', {}, 'Which tone?'), h('p', { class: 'muted small' }, 'Hear one syllable, name its tone. Ten rounds.')),
      h('div', { class: 'card click', onclick: () => session(el, pairQ(P.tone_pairs, 8), { title: 'Tone pairs', back, backLabel: 'Studio', event: { kind: 'tone_drill', min: 70 }, xp: 20, requeue: false }) }, h('div', { style: { fontSize: '34px' } }, '⚖️'), h('h3', {}, 'Same sounds, different tones'), h('p', { class: 'muted small' }, '买 or 卖? 睡觉 or 水饺? Real words that differ only by tone.')),
      h('div', { class: 'card click', onclick: () => { const ws = sample(practicePool(8), 10); session(el, ws.map(w => build('mc_pinyin', w)), { title: 'Tones of your words', back, backLabel: 'Studio' }); } }, h('div', { style: { fontSize: '34px' } }, '🎯'), h('h3', {}, 'Tones of your own words'), h('p', { class: 'muted small' }, 'Pick the right tone marks for vocabulary you have learned. These results steer your daily reviews.'))));
    else if (tab === 'sounds') body.replaceChildren(h('h3', { class: 'mb' }, 'Initials — the consonant at the start'), h('div', { class: 'grid g3', style: { gap: '10px' } }, P.initials.map(x => sound(...x))), h('h3', { class: 'mt-lg mb' }, 'Finals — the vowel part'), h('div', { class: 'grid g3', style: { gap: '10px' } }, P.finals.map(x => sound(...x))));
    else if (tab === 'tricky') body.replaceChildren(h('div', { class: 'row mb' }, h('h3', { class: 'grow' }, 'Sounds English speakers confuse'), h('button', { class: 'btn red', onclick: () => session(el, pairQ(P.tricky.map(t => [[t[0][0], t[0][1], ''], [t[1][0], t[1][1], ''], t[2]]), 10), { title: 'Sound discrimination', back, backLabel: 'Studio', event: { kind: 'tone_drill', min: 70 }, xp: 20, requeue: false }) }, 'Test my ears')),
      h('div', { class: 'col' }, P.tricky.map(t => h('div', { class: 'card row', style: { padding: '14px 18px' } }, ...[t[0], t[1]].map(x => h('button', { class: 'sound', style: { boxShadow: '0 0 0 1.5px var(--line)', minWidth: '150px' }, onclick: () => play(x[0], { slow: true }) }, h('div', { class: 'hz' }, x[0]), h('b', { html: L.pronHTML(x[1]) }), '🔊')), h('div', { class: 'grow small' }, t[2])))));
    else { const pool = [...learned().map(w => [w.hanzi, w.pinyin, w.english]), ...Object.values(S.phrases).flatMap(c => c.items.filter(p => !p.seg.includes('…')).map(p => [p.seg.replace(/ /g, ''), p.pinyin, p.english]))]; const src = pool.length ? pool : S.words.slice(0, 8).map(w => [w.hanzi, w.pinyin, w.english]);
      const box = h('div', { class: 'card' }), pickEl = h('div', { class: 'row wrap mb', style: { gap: '8px', maxHeight: '120px', overflowY: 'auto' } });
      const load = x => { widget && widget.cleanup && widget.cleanup(); widget = speakWidget(x[0], x[1], { english: x[2] }); box.replaceChildren(widget); };
      src.slice(0, 80).forEach(x => pickEl.append(h('button', { class: 'chip', onclick: () => load(x) }, h('span', { class: 'zh', style: { fontSize: '16px' } }, x[0]))));
      body.replaceChildren(h('div', { class: 'notice info mb small' }, 'How this works, honestly: your recording is transcribed on this laptop by Whisper and compared syllable-by-syllable with the target, and your pitch curve is drawn against the teacher’s. Whisper is forgiving — it guesses real words — so a green result means “a listener would understand you”, not “perfect accent”. The pitch curves show the tones directly.'), pickEl, box); load(pick(src)); }
  }
  draw();
  return () => widget && widget.cleanup && widget.cleanup();
}

// ================================================================== CHARACTER WRITING STUDIO
export function writingView(el, param) {
  if (L.lang === 'es') return conjugationView(el, param);
  let tab = 'write', writer = null, cur = null; const body = h('div'), written = new Set();
  const pool = [...new Set((learned().length ? learned() : S.words.slice(0, 12)).flatMap(w => [...w.hanzi]))];
  const loader = (ch, ok, err) => fetch(`/hanzi/${ch.codePointAt(0).toString(16).padStart(4, '0')}.json`).then(r => { if (!r.ok) throw 0; return r.json(); }).then(ok).catch(() => { toast('No stroke data for ' + ch); err && err(); });
  el.append(head('汉字 · Character Studio', 'Write it, and it stays', 'Watch the stroke order, then write the character from memory with your mouse or touchscreen.'), tabsBar([['write', 'Stroke order & practice'], ['radicals', 'Radicals']], tab, k => { tab = k; draw(); }), body);
  function draw() {
    if (tab === 'radicals') return body.replaceChildren(h('div', { class: 'notice info mb' }, 'Most characters are built from a small set of components. The radical usually hints at the MEANING: 氵 means water, so 河 (river), 海 (sea) and 洗 (wash) all contain it.'),
      h('div', { class: 'grid g3' }, S.radicals.map(r => h('div', { class: 'card row' }, h('div', { class: 'zh', style: { fontSize: '44px', width: '60px', textAlign: 'center', color: 'var(--red-deep)' } }, r[0]), h('div', { class: 'grow' }, h('b', {}, r[1]), h('div', { class: 'row wrap', style: { gap: '4px', marginTop: '4px' } }, r[2].split(' ').map(c => h('button', { class: 'zh', style: { fontSize: '24px', padding: '0 4px', borderRadius: '6px' }, onclick: () => { tab = 'write'; drawTabs(); draw(); load(c); } }, c))))))));
    const box = h('div', { class: 'writer' }), info = h('div', { class: 'grow col' }), picker = h('div', { class: 'charpick' }), status = h('div', { class: 'small muted center', style: { marginTop: '10px', minHeight: '20px' } });
    const drawPicker = () => picker.replaceChildren(...pool.map(c => h('button', { class: (c === cur ? 'active ' : '') + (written.has(c) ? 'done' : ''), onclick: () => load(c) }, c)));
    load = async c => {
      cur = c; drawPicker(); box.replaceChildren(); status.textContent = '';
      writer = HanziWriter.create(box, c, { width: 300, height: 300, padding: 18, strokeColor: '#1E2230', radicalColor: '#D5402E', outlineColor: '#E6DFD1', drawingColor: '#2B3A67', drawingWidth: 18, delayBetweenStrokes: 220, showHintAfterMisses: 2, charDataLoader: loader });
      setTimeout(() => writer.animateCharacter(), 250);
      const r = await api.get('/api/dict?q=' + encodeURIComponent(c)), it = r.items[0], inWords = S.words.filter(w => w.hanzi.includes(c)).slice(0, 6), rad = S.radicals.filter(x => x[2].includes(c));
      info.replaceChildren(h('div', { class: 'card' }, h('div', { class: 'row' }, h('div', { class: 'zh', style: { fontSize: '64px', lineHeight: 1 } }, c), h('div', { class: 'grow' }, h('div', { class: 'py', style: { fontSize: '22px' }, html: L.pronHTML(it ? it.pinyin : r.pinyin || '') }), h('div', {}, it ? it.defs.slice(0, 3).join('; ') : '')), playBtn(c)),
        rad.length ? h('div', { class: 'notice info mt small' }, 'Component: ', rad.map(x => h('span', {}, h('b', { class: 'zh', style: { fontSize: '18px' } }, x[0]), ' ' + x[1] + '  '))) : null, h('div', { class: 'small muted mt' }, 'The radical is drawn in red in the animation.'),
        inWords.length ? h('div', { class: 'mt' }, h('div', { class: 'small muted', style: { marginBottom: '6px' } }, 'In your course:'), h('div', { class: 'row wrap', style: { gap: '6px' } }, inWords.map(w => h('button', { class: 'chip', onclick: () => play(w.hanzi) }, h('span', { class: 'zh', style: { fontSize: '16px' } }, w.hanzi), w.english)))) : null));
    };
    body.replaceChildren(h('div', { class: 'row', style: { alignItems: 'flex-start', gap: '24px' } }, h('div', {}, box, status, h('div', { class: 'row mt', style: { justifyContent: 'center' } }, h('button', { class: 'btn ghost sm', onclick: () => { writer.showCharacter(); writer.animateCharacter(); status.textContent = ''; } }, '▶ Stroke order'),
      h('button', { class: 'btn red sm', onclick: () => { status.textContent = 'Your turn — draw each stroke in order.'; writer.quiz({ onMistake: () => sfx('bad'), onCorrectStroke: () => sfx('click'), onComplete: s => { sfx('win'); written.add(cur); drawPicker(); status.textContent = s.totalMistakes ? `Done, with ${s.totalMistakes} slip${s.totalMistakes === 1 ? '' : 's'}. Again without mistakes?` : 'Perfect — from memory!'; teacher.say(s.totalMistakes ? '还可以。Readable. Mostly.' : '写得很漂亮！Beautiful strokes.', { mood: s.totalMistakes ? 'smirk' : 'joy', speak: false }); logEvent('char_written', cur, s.totalMistakes ? 5 : 10); } }); } }, '✍️ Write it myself'))), info),
      h('h3', { class: 'mt-lg mb' }, 'Characters from your vocabulary'), picker);
    load((param && param.char) || pool[0]);
  }
  let load = () => { }; const drawTabs = () => { };
  draw();
}

// ================================================================== LISTENING CHALLENGES
export function listeningView(el) {
  const n = S.stats.words, back = () => go('listening');
  const altVoice = S.voices.find(v => v.id !== S.settings.voice && v.gender !== (S.voices.find(x => x.id === S.settings.voice) || {}).gender) || S.voices[1];
  const playDialogue = async (d, btn) => { btn && btn.classList.add('playing'); for (const ln of d.lines) { if (!btn?.isConnected && btn) break; const ok = await play(ln[1], { voice: ln[0] === 'B' ? altVoice.id : null }); if (!ok && ln[0] === 'B') await play(ln[1]); await sleep(280); } btn && btn.classList.remove('playing'); };
  const dialogue = async d => {
    const qs = d.qs.map((q, i) => ({ type: 'mc_custom', nolog: true, skill: 'listening', q: `${d.title} · question ${i + 1} of ${d.qs.length}`, playFn: b => playDialogue(d, b), noauto: i > 0, promptHTML: `<div class="en" style="font-size:24px;margin-top:14px">${esc(q[0])}</div>`, options: q[1].map((o, k) => ({ html: esc(o), ok: k === q[2] })) }));
    const res = await session(el, qs, { title: d.title, back, backLabel: 'Listening', requeue: false, event: { kind: 'listening_done', value: d.id, min: 60 }, xp: 30 });
    if (!el.isConnected) return; if (res.correct === res.total) logEvent('listening_perfect', d.id, 20);
    el.append(h('h3', { class: 'mt-lg mb' }, 'Transcript'), h('div', { class: 'col' }, d.lines.map(ln => h('div', { class: 'sentence' }, playBtn(ln[1], { cls: 'sm', voice: ln[0] === 'B' ? altVoice.id : null }), h('div', { class: 'grow' }, h('div', { class: 'hz' }, ln[1]), h('div', { class: 'py', html: L.pronHTML(ln[2]) }), h('div', { class: 'en' }, ln[3]))))));
  };
  const words = async () => { const ws = sample(practicePool(8), 10); const res = await session(el, ws.map(w => build(pick(['audio_meaning', 'mc_audio']), w)), { title: 'Word listening', back, backLabel: 'Listening', requeue: false }); if (res.correct === res.total) logEvent('listening_perfect', 'words', 20); };
  const sentences = async () => { const ws = sample(practicePool(12), 8); const qs = ws.map(w => ({ type: 'mc_custom', nolog: true, skill: 'listening', q: 'Listen to the sentence — what does it mean?', audio: w.example, explain: `${w.example} — ${w.ex_english}`, options: shuffle([{ html: esc(w.ex_english), ok: true }, ...sample(practicePool(12).filter(x => x.ex_english !== w.ex_english), 3).map(o => ({ html: esc(o.ex_english), ok: false }))]) }));
    const res = await session(el, qs, { title: 'Sentence listening', back, backLabel: 'Listening', requeue: false, event: { kind: 'listening_done', value: 'sentences', min: 60 }, xp: 25 }); if (res.correct === res.total) logEvent('listening_perfect', 'sentences', 20); };
  const level = (num, title, desc, need, fn, extra) => { const ok = n >= need; return h('div', { class: 'card' + (ok ? ' click' : ''), style: ok ? {} : { opacity: .55 }, onclick: ok ? fn : null }, h('div', { class: 'row' }, h('div', { class: 'stat-ico', style: { background: 'var(--indigo-soft)', margin: 0, fontWeight: 800, color: 'var(--indigo)' } }, num), h('div', { class: 'grow' }, h('b', {}, title), h('div', { class: 'small muted' }, desc)), ok ? h('span', { class: 'muted' }, '→') : h('span', { class: 'chip' }, `🔒 ${need} words`)), extra || null); };
  el.append(head('听力 · Listening Challenges', 'Train your ears', 'Four levels, from single words to full dialogues with two voices. New levels open as your vocabulary grows.'),
    h('div', { class: 'col' }, level(1, 'Single words', 'Hear a word, choose its meaning or its characters. Ten rounds.', 0, words), level(2, 'Short sentences', 'A full sentence at natural speed. What does it mean?', 8, sentences),
      level(3, 'Conversations', 'Two speakers, a few lines, comprehension questions.', 16, null, h('div', { class: 'row wrap mt' }, S.listening.filter(d => d.hsk <= 1).map(d => h('button', { class: 'btn ghost sm', disabled: n < 16, onclick: e => { e.stopPropagation(); dialogue(d); } }, d.title)))),
      level(4, 'Longer dialogues', 'Longer exchanges with work and travel vocabulary.', 40, null, h('div', { class: 'row wrap mt' }, S.listening.filter(d => d.hsk > 1).map(d => h('button', { class: 'btn ghost sm', disabled: n < 40, onclick: e => { e.stopPropagation(); dialogue(d); } }, `${d.title} · HSK ${d.hsk}`))))));
  teacher.say('Close your eyes if it helps. Reading is cheating here.', { mood: 'smirk', speak: false });
}

// ================================================================== MINI GAMES
export function gamesView(el) {
  const back = () => go('games'), pool = () => practicePool(8), n = S.stats.words;
  const win = (kind, xp, msg) => { sfx('win'); confetti(120); avatar.hop(); teacher.say('game_win', { mood: 'joy', speak: 'zh' }); logEvent('game_win', kind, xp); toast(`<span class="big">🏆</span><div>${msg}<small>+${xp} XP</small></div>`, { cls: 'gold' }); };
  const lose = () => { sfx('bad'); teacher.say('game_lose', { mood: 'frustrated', speak: 'zh' }); };
  const end = (title, lines, again) => h('div', { class: 'card celebrate' }, h('h1', {}, title), lines.map(l => h('p', { class: 'muted' }, l)), h('div', { class: 'row mt', style: { justifyContent: 'center' } }, h('button', { class: 'btn red', onclick: again }, 'Play again'), h('button', { class: 'btn ghost', onclick: back }, 'All games')));
  // quick multiple-choice question without a continue step
  const quick = (box, onAns) => { const w = pick(pool()), mode = pick(['m', 'h', 'm']), ds = distractors(w, 3), items = shuffle([w, ...ds]); const t0 = performance.now();
    const opts = h('div', { class: 'opts' }, items.map((x, i) => h('button', { class: 'opt ' + (mode === 'h' ? 'zh' : ''), html: `<span class="k">${i + 1}</span>` + esc(mode === 'h' ? x.hanzi : x.english), onclick: e => { if (opts.classList.contains('locked')) return; opts.classList.add('locked'); const ok = x === w; e.currentTarget.classList.add(ok ? 'correct' : 'wrong'); [...opts.children][items.indexOf(w)].classList.add('correct'); sfx(ok ? 'ok' : 'bad');
      api.post('/api/answer', { hanzi: w.hanzi, correct: ok, ex_type: mode === 'h' ? 'mc_hanzi' : 'mc_meaning', ms: Math.round(performance.now() - t0), chosen: ok ? null : x.hanzi, context: 'game' }); setTimeout(() => onAns(ok, performance.now() - t0), ok ? 260 : 900); } })));
    box.replaceChildren(h('div', { class: 'ex-prompt', style: { padding: '4px 0 18px' } }, mode === 'h' ? h('div', { class: 'en' }, w.english) : [h('div', { class: 'hz', style: { fontSize: '64px' } }, w.hanzi), h('div', { class: 'py', html: L.pronHTML(w.pinyin) })]), opts); };
  const keyOpts = e => { if (/^[1-4]$/.test(e.key)) { const o = el.querySelectorAll('.opts:not(.locked) .opt')[+e.key - 1]; if (o) o.click(); } };
  document.addEventListener('keydown', keyOpts);

  function memory() {
    const ws = sample(pool(), 6), cards = shuffle(ws.flatMap(w => [{ w, side: 'h' }, { w, side: 'e' }])); let open = [], moves = 0, found = 0, busy = false; const mv = h('b', {}, '0');
    const grid = h('div', { class: 'mem' }, cards.map(c => { const b = h('div', { class: 'memc' }, h('span', { class: c.side === 'h' ? 'hz' : '' }, c.side === 'h' ? c.w.hanzi : c.w.english)); c.el = b;
      b.onclick = () => { if (busy || open.includes(c) || b.classList.contains('gone')) return; sfx('flip'); b.classList.add('up'); if (c.side === 'h') play(c.w.hanzi, { lip: false }); open.push(c);
        if (open.length === 2) { moves++; mv.textContent = moves; busy = true; const [a, d] = open; setTimeout(() => { if (a.w === d.w) { sfx('ok'); a.el.classList.add('gone'); d.el.classList.add('gone'); found++; if (found === 6) { win('memory', 20, `Memory cleared in ${moves} moves`); el.replaceChildren(end(tz('记忆 · Cleared!', '¡Memoria! · Cleared!'), [`${moves} moves for 6 pairs.`], memory)); } } else { a.el.classList.remove('up'); d.el.classList.remove('up'); } open = []; busy = false; }, a.w === d.w ? 350 : 900); } }; return b; }));
    el.replaceChildren(backBtn('All games', back), h('div', { class: 'hud' }, h('h2', { class: 'grow' }, '🃏 Memory cards'), h('div', { class: 'box' }, h('small', {}, 'MOVES'), mv)), grid);
  }
  function speed() {
    let t = 60, score = 0, streak = 0, done = false; const tEl = h('b', {}, '60'), sEl = h('b', {}, '0'), box = h('div', { class: 'ex-wrap' }), bar = h('i', { style: { width: '100%' } });
    const next = () => { if (!done) quick(box, ok => { if (ok) { streak++; score += 1; } else streak = 0; sEl.textContent = score; next(); }); };
    const iv = setInterval(() => { if (!el.isConnected) return clearInterval(iv); t--; tEl.textContent = t; bar.style.width = (100 * t / 60) + '%'; if (t <= 0) { clearInterval(iv); done = true; const best = +(localStorage.getItem('lin_speed_best') || 0); if (score > best) localStorage.setItem('lin_speed_best', score);
      if (score >= 12) win('speed', 25, `${score} correct in 60 seconds`); else lose(); el.replaceChildren(end(`${tz('闪电', '¡Rayo!')} · ${score} correct`, [score >= 12 ? 'Fast hands, fast brain.' : 'You need 12 to win this one.', `Personal best: ${Math.max(best, score)}`], speed)); } }, 1000);
    el.replaceChildren(backBtn('All games', back), h('div', { class: 'hud' }, h('h2', { class: 'grow' }, '⚡ Speed round'), h('div', { class: 'box' }, h('small', {}, 'SECONDS'), tEl), h('div', { class: 'box' }, h('small', {}, 'SCORE'), sEl)), h('div', { class: 'bar red mb' }, bar), box); next();
  }
  function battle(boss) {
    const cfg = boss ? { name: tz('The Examiner 考官', 'El Gran Examinador'), face: '👹', hp: 200, hearts: 3, xp: 100, kind: 'boss' } : { name: tz('Ink Dragon 墨龙', 'El Toro Bravo'), face: tz('🐉', '🐂'), hp: 100, hearts: 3, xp: 30, kind: 'battle' };
    let hp = cfg.hp, hearts = cfg.hearts, over = false; const hpI = h('i', { style: { width: '100%', background: 'var(--red)' } }), face = h('div', { class: 'face' }, cfg.face), hEl = h('div', { class: 'hearts' }), box = h('div', { class: 'ex-wrap' }), hpT = h('span', {}, `${hp} / ${cfg.hp}`);
    const draw = () => { hpI.style.width = Math.max(0, 100 * hp / cfg.hp) + '%'; hpT.textContent = `${Math.max(0, hp)} / ${cfg.hp}`; hEl.textContent = '❤️'.repeat(hearts) + '🖤'.repeat(cfg.hearts - hearts); };
    const next = () => quick(box, (ok, ms) => { if (over) return; if (ok) { const dmg = ms < 2500 ? 20 : ms < 5000 ? 14 : 10; hp -= dmg; face.classList.remove('hit'); void face.offsetWidth; face.classList.add('hit'); sfx('hit'); } else { hearts--; avatar.set('surprised', 1200); }
      draw(); if (hp <= 0) { over = true; if (boss) logEvent('boss_win', '', 0); win(cfg.kind, cfg.xp, `${cfg.name} defeated`); el.replaceChildren(end(tz('胜利 · Victory!', '¡Olé! · Victory!'), [`${cfg.name} is defeated with ${hearts} heart${hearts === 1 ? '' : 's'} left.`], () => battle(boss))); }
      else if (hearts <= 0) { over = true; lose(); el.replaceChildren(end(tz('失败 · Defeated', '¡Ay! · Defeated'), [`${cfg.name} had ${hp} HP left. Review, then take revenge.`], () => battle(boss))); } else next(); });
    el.replaceChildren(backBtn('All games', back), h('div', { class: 'boss' }, face, h('div', { class: 'hp' }, h('div', { class: 'row', style: { marginBottom: '6px' } }, h('b', { class: 'grow' }, cfg.name), hpT), h('div', { class: 'bar' }, hpI)), hEl), box); draw(); next();
  }
  const sess = (title, list, kind, xp, min = 80, extra = {}) => session(el, list, { title, back, backLabel: 'All games', context: 'game', requeue: false, ...extra }).then(r => { if (r.total && 100 * r.correct / r.total >= min) win(kind, xp, title + ' won'); else if (r.total) lose(); return r; });
  const puzzle = () => sess('Sentence puzzle', sample(pool(), 6).map(w => build('build', w)), 'puzzle', 25);
  const lquiz = () => sess('Listening quiz', sample(pool(), 8).map(w => build('mc_audio', w)), 'listening', 20);
  const matchg = () => { const ws = sample(pool(), Math.min(15, pool().length)); const rounds = [0, 1, 2].map(i => ws.slice(i * 5, i * 5 + 5)).filter(r => r.length >= 3); sess('Word match', rounds.map(r => ({ type: 'match', words: r, skill: 'meaning' })), 'match', 20, 70); };
  const dailyKey = 'lin_daily_' + S.stats.today, dailyDone = localStorage.getItem(dailyKey);
  const dailyCh = () => { const ws = sample(pool(), 10); sess('Daily challenge', ws.map((w, i) => build(['mc_meaning', 'mc_audio', 'mc_hanzi', 'fill', 'mc_pinyin'][i % 5], w)), 'daily_challenge', 50, 80, { exam: true }).then(r => { if (r.total && 100 * r.correct / r.total >= 80) localStorage.setItem(dailyKey, '1'); }); };
  const bossExam = () => { const ws = sample(learned().length >= 10 ? learned() : pool(), 20); sess('Boss exam', ws.map((w, i) => build(['mc_hanzi', 'audio_meaning', 'fill', 'mc_pinyin', 'translate'][i % 5], w)), 'boss', 100, 90, { exam: true }).then(r => { if (r.total && 100 * r.correct / r.total >= 90) logEvent('boss_win', '', 0); }); };
  const G = [['⚔️', tz('对战', 'Toro'), 'Vocabulary battle', 'Every right answer wounds the Ink Dragon. Fast answers hit harder. Three hearts.', () => battle(false)], ['⚡', tz('闪电', 'Rayo'), 'Speed round', '60 seconds. 12 correct answers to win.', speed], ['🃏', tz('记忆', 'Memoria'), 'Memory cards', 'Find the six character–meaning pairs.', memory],
    ['🔗', tz('配对', 'Pares'), 'Word match', 'Three boards of pairs against your own accuracy.', matchg], ['🎧', tz('听力', 'Oído'), 'Listening quiz', 'Eight words by ear only.', lquiz], ['🧩', tz('拼句', 'Frases'), 'Sentence puzzle', 'Rebuild six sentences from shuffled tiles.', puzzle],
    ['📅', tz('挑战', 'Reto'), 'Daily challenge', dailyDone ? 'Completed today ✓ — come back tomorrow.' : 'Ten mixed questions, exam rules, 80% to win. +50 XP once a day.', dailyCh], ['👹', tz('大考', 'Jefe'), 'Boss fights', n >= 20 ? 'The Examiner (200 HP) or the 20-question boss exam at 90%.' : 'Unlocks at 20 learned words.', n >= 20 ? () => modal(h('div', { class: 'col' }, h('h2', {}, 'Choose your boss'), h('button', { class: 'btn red lg', onclick: () => { $('#modal-root').replaceChildren(); battle(true); } }, '👹 Fight The Examiner'), h('button', { class: 'btn lg', onclick: () => { $('#modal-root').replaceChildren(); bossExam(); } }, '📝 Boss exam — 20 questions, 90%'))) : null]];
  el.append(head('游戏 · Mini Games', 'Play with what you know', n < 8 ? 'You have few words so far, so games borrow some beginner words as a preview.' : 'All games draw on your own vocabulary. Wins count toward the weekly challenge.'),
    h('div', { class: 'grid g4' }, G.map(([i, zh, t, d, fn]) => h('div', { class: 'card game-card' + (fn ? ' click' : ''), style: fn ? {} : { opacity: .5 }, onclick: fn }, h('div', { class: 'gi' }, i), h('b', {}, t), h('div', { class: 'small muted', style: { marginTop: '4px' } }, d), h('div', { class: 'gz' }, zh)))));
  teacher.say('Games count as studying. Don’t tell anyone.', { mood: 'smirk', speak: false });
  return () => document.removeEventListener('keydown', keyOpts);
}

// ================================================================== SPANISH: PRONUNCIATION STUDIO
function esPronunciationView(el, param) {
  let tab = (param && param.tab) || 'sounds', widget = null; const body = h('div'), P = S.pron, back = () => go('pronunciation', { tab });
  el.append(head('Pronunciación · Pronunciation Studio', 'Pure vowels, proud stress', 'Spanish is spelled the way it sounds. Master five vowels, a handful of consonants and where the stress falls — and you can read anything aloud.'),
    tabsBar([['sounds', 'Letters & sounds'], ['stress', 'Stress & accents'], ['pairs', 'Tricky pairs'], ['record', 'Record & compare']], tab, k => { tab = k; draw(); }), body);
  const card = (sp, word, tip) => h('div', { class: 'sound', onclick: () => play(word, { slow: true }) }, h('div', { class: 'sy', style: { width: '74px', fontSize: '18px' } }, sp), h('div', { style: { minWidth: '92px' } }, h('div', { class: 'hz' }, word)), h('small', { class: 'grow' }, tip));
  const pairQ = n => sample(P.pairs, Math.min(n, P.pairs.length)).map(pr => { const [a, b, tip] = pr, t = pick([a, b]); return { type: 'mc_custom', nolog: true, q: 'Which one did you hear?', audio: t[0], explain: tip,
    options: shuffle([a, b]).map(x => ({ html: `<span class="zh" style="font-size:24px">${esc(x[0])}</span><br><span class="small">${esc(x[1])}</span>`, ok: x === t })) }; });
  const stressQ = n => sample(P.stress_sets, Math.min(n, P.stress_sets.length)).map(set => { const t = pick(set); return { type: 'mc_custom', nolog: true, skill: 'tone', q: 'Listen to the stress — which word is it?', audio: t[0], explain: set.map(x => `${x[0]} = ${x[1]}`).join(' · '),
    options: shuffle(set).map(x => ({ html: `<span class="zh" style="font-size:24px">${esc(x[0])}</span><br><span class="small">${esc(x[1])}</span>`, ok: x === t })) }; });
  function draw() {
    widget && widget.cleanup && widget.cleanup(); widget = null;
    if (tab === 'sounds') body.replaceChildren(h('div', { class: 'notice info mb' }, 'Click any card to hear the example slowly. The five vowels never change their sound — that alone fixes half of an English accent.'), h('div', { class: 'grid g2', style: { gap: '10px' } }, P.sounds.map(x => card(...x))));
    else if (tab === 'stress') body.replaceChildren(
      h('div', { class: 'card' }, h('h3', { class: 'mb' }, 'The three stress rules'), h('ol', { style: { margin: 0, paddingLeft: '20px', lineHeight: 1.8 } },
        h('li', {}, 'Ends in a ', h('b', {}, 'vowel, n or s'), ' → stress the ', h('b', {}, 'second-to-last'), ' syllable: ', h('span', { class: 'py', html: L.pronHTML('CA·sa') }), ', ', h('span', { class: 'py', html: L.pronHTML('HA·blan') }), '.'),
        h('li', {}, 'Ends in ', h('b', {}, 'any other consonant'), ' → stress the ', h('b', {}, 'last'), ' syllable: ', h('span', { class: 'py', html: L.pronHTML('ha·BLAR') }), ', ', h('span', { class: 'py', html: L.pronHTML('ciu·DAD') }), '.'),
        h('li', {}, 'A written ', h('b', {}, 'accent mark'), ' overrides both rules: ', h('span', { class: 'py', html: L.pronHTML('te·LÉ·fo·no') }), ', ', h('span', { class: 'py', html: L.pronHTML('es·ta·CIÓN') }), '.'))),
      h('div', { class: 'row mt-lg mb' }, h('h3', { class: 'grow' }, 'Same letters, different words'),
        h('button', { class: 'btn red', onclick: () => session(el, stressQ(8), { title: 'Stress by ear', back, backLabel: 'Studio', event: { kind: 'tone_drill', min: 70 }, xp: 20, requeue: false }) }, 'Test my ears'),
        h('button', { class: 'btn', onclick: () => { const ws = sample(practicePool(8).filter(w => L.pronVariants(w.pinyin, 1).length), 10); session(el, ws.map(w => build('mc_pinyin', w)), { title: 'Stress of your words', back, backLabel: 'Studio' }); } }, 'Stress of my words')),
      h('div', { class: 'col' }, P.stress_sets.map(set => h('div', { class: 'card row', style: { padding: '12px 16px' } }, set.map(x => h('button', { class: 'sound', style: { boxShadow: '0 0 0 1.5px var(--line)', minWidth: '170px' }, onclick: () => play(x[0]) }, h('div', { class: 'hz' }, x[0]), h('small', {}, x[1]), '🔊'))))));
    else if (tab === 'pairs') body.replaceChildren(h('div', { class: 'row mb' }, h('h3', { class: 'grow' }, 'Sounds English speakers mix up'), h('button', { class: 'btn red', onclick: () => session(el, pairQ(10), { title: 'Sound pairs', back, backLabel: 'Studio', event: { kind: 'tone_drill', min: 70 }, xp: 20, requeue: false }) }, 'Test my ears')),
      h('div', { class: 'col' }, P.pairs.map(t => h('div', { class: 'card row', style: { padding: '14px 18px' } }, ...[t[0], t[1]].map(x => h('button', { class: 'sound', style: { boxShadow: '0 0 0 1.5px var(--line)', minWidth: '170px' }, onclick: () => play(x[0], { slow: true }) }, h('div', { class: 'hz' }, x[0]), h('small', {}, x[1]), '🔊')), h('div', { class: 'grow small' }, t[2])))));
    else {
      const pool = [...learned().map(w => [w.hanzi, w.pinyin, w.english]), ...Object.values(S.phrases).flatMap(c => c.items.filter(p => !p.seg.includes('…')).map(p => [p.seg, '', p.english]))];
      const src = pool.length ? pool : S.words.slice(0, 8).map(w => [w.hanzi, w.pinyin, w.english]);
      const box = h('div', { class: 'card' }), pickEl = h('div', { class: 'row wrap mb', style: { gap: '8px', maxHeight: '120px', overflowY: 'auto' } });
      const load = x => { widget && widget.cleanup && widget.cleanup(); widget = speakWidget(x[0], x[1], { english: x[2] }); box.replaceChildren(widget); };
      src.slice(0, 80).forEach(x => pickEl.append(h('button', { class: 'chip', onclick: () => load(x) }, x[0])));
      body.replaceChildren(h('div', { class: 'notice info mb small' }, 'Your recording is transcribed on this laptop by Whisper and compared word by word. A green word means a listener understood it; “close” means one sound was off. Accent marks are ignored — the pitch curve shows your melody against Paco’s.'), pickEl, box);
      load(pick(src));
    }
  }
  draw();
  return () => widget && widget.cleanup && widget.cleanup();
}

// ================================================================== SPANISH: CONJUGATION GYM
function conjugationView(el, param) {
  const st = S.studio, V = st.verbs, P = st.persons; let cur = V[0], tense = 'present';
  const back = () => go('writing'), picker = h('div', { class: 'verbpick' }), table = h('div');
  const stemOf = v => v.type.startsWith('regular') ? v.inf.slice(0, -2) : null;
  function drawPicker() { picker.replaceChildren(...V.map(v => h('button', { class: v === cur ? 'active' : '', title: v.en, onclick: () => { cur = v; drawPicker(); drawTable(); play(v.inf); } }, v.inf))); }
  function drawTable() {
    const forms = cur[tense], stem = stemOf(cur);
    table.replaceChildren(h('div', { class: 'card' }, h('div', { class: 'row mb' }, h('div', { class: 'grow' }, h('h2', {}, cur.inf), h('div', { class: 'small muted' }, `${cur.en} · ${cur.type}`)), playBtn(cur.inf),
      h('div', { class: 'tabs', style: { margin: 0 } }, [['present', 'Present'], ['preterite', 'Past (preterite)']].map(([k, t]) => h('button', { class: 'tab' + (tense === k ? ' active' : ''), onclick: () => { tense = k; drawTable(); } }, t)))),
      h('table', { class: 'conj' }, h('tbody', {}, P.map((p, i) => { const f = forms[i], say = `${p.split(' / ')[0]} ${f}`;
        return h('tr', {}, h('td', {}, p, h('div', { style: { fontSize: '11.5px' } }, st.persons_en[i])), h('td', { class: 'f', title: 'Listen', onclick: () => play(say), html: stem && f.startsWith(stem) ? `${esc(stem)}<span class="end">${esc(f.slice(stem.length))}</span>` : esc(f) })); }))),
      h('div', { class: 'small muted mt' }, stem ? 'Regular verb: the stem stays, the red ending tells you who acts.' : 'Irregular verb: learn these forms by heart — they are among the most used words in Spanish.')));
  }
  const question = () => { const v = pick(V), tn = Math.random() < .65 ? 'present' : 'preterite', i = Math.floor(Math.random() * 6), right = v[tn][i];
    const wrong = shuffle([...new Set([...v[tn], ...v[tn === 'present' ? 'preterite' : 'present']].filter(f => f !== right))]).slice(0, 3);
    return { type: 'mc_custom', nolog: true, q: `Conjugate · ${tn === 'present' ? 'present' : 'past (preterite)'}`,
      promptHTML: `<div class="en" style="font-size:28px"><b>${esc(v.inf)}</b> <span class="muted" style="font-size:18px">(${esc(v.en)})</span></div><div class="sub" style="font-size:20px;margin-top:8px">${esc(P[i])} · ${esc(st.persons_en[i])}</div>`,
      cls: 'zh', explain: `${P[i].split(' / ')[0]} ${right}`, options: shuffle([right, ...wrong]).map(f => ({ html: esc(f), ok: f === right })) }; };
  const drill = () => session(el, Array.from({ length: 10 }, question), { title: 'Conjugation drill', back, backLabel: 'Conjugation Gym', event: { kind: 'conj_drill', min: 70 }, xp: 25, requeue: false, again: drill,
    onAnswer: ok => { if (ok) api.post('/api/event', { kind: 'conj_ok', value: '', xp: 0 }); } });
  el.append(head('Conjugación · Conjugation Gym', 'Make the verbs dance', 'Spanish verbs change their ending for every person. Learn the tables, listen to them, then drill until the right form comes before you think.', h('button', { class: 'btn red', onclick: drill }, 'Start a drill')),
    picker, h('div', { class: 'mt' }, table));
  drawPicker(); drawTable();
  teacher.say('{¡A bailar con los verbos!} Every verb is a dance: same steps, different partner.', { mood: 'happy' });
}
