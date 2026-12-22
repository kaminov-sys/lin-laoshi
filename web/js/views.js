// Dashboard, Vocabulary Academy, Phrase Academy, Grammar Lab, Progress, Settings.
import { S, h, $, api, W, learned, teacher, avatar, sfx, play, playBtn, wordSentence, confetti, reloadWords, refresh, modal, toast, shuffle, sample, pick, esc, ring, statusOf, fmtDate, logEvent, practicePool, isCJK, L, wTokens, tz } from './lib.js';
import { runExercises, mixFor, build, adaptiveType } from './exercises.js';
import { strokeModal } from './daily.js';

const go = (...a) => window.linGo(...a);
const KICK_ES = { '会话': 'Conversación', '发音': 'Pronunciación', '听力': 'Escuchar', '游戏': 'Juegos', '词汇': 'Vocabulario', '短语': 'Frases', '语法': 'Gramática', '成就': 'Logros', '设置': 'Ajustes', '汉字': 'Conjugación' };
const esText = t => t && L.lang === 'es' ? String(t).replace(/Teacher Lin/g, 'Maestro Paco').replace(/Type Chinese characters or pinyin/g, 'Type in Spanish').replace(/Chinese/g, 'Spanish').replace(/Mandarin/g, 'Spanish') : t;
export const head = (kicker, title, sub, right) => (L.lang === 'es' && (kicker = String(kicker).replace(/^([一-鿿]+)(?= · )/, m => KICK_ES[m] || m), title = esText(title), sub = esText(sub)), h('div', { class: 'page-head' }, h('div', {}, h('div', { class: 'kicker' }, kicker), h('h1', {}, title), sub ? h('p', {}, sub) : null), right || null));
export const backBtn = (label, fn) => h('button', { class: 'back', onclick: fn }, '← ' + label);

// Generic practice session with a summary screen.
export async function session(el, list, { title = 'Practice', context = 'practice', back, backLabel = 'Back', event = null, xp = 0, exam = false, requeue = true, again = null, onAnswer = null } = {}) {
  const box = h('div'); el.replaceChildren(backBtn(backLabel, back), box);
  const res = await runExercises(box, list, { context, stage: title, exam, requeue, onAnswer });
  if (!el.isConnected) return res;
  const pct = res.total ? Math.round(100 * res.correct / res.total) : 100;
  await reloadWords();
  if (event) await logEvent(event.kind, event.value || '', pct >= (event.min || 0) ? xp : 0);
  sfx(pct >= 80 ? 'win' : 'ok'); if (pct === 100) confetti(70);
  teacher.say(pct === 100 ? tz('满分！A perfect round. I have nothing sarcastic to say. Strange feeling.', '{¡Olé, olé!} A perfect faena. The crowd throws roses!') : pct >= 80 ? tz('不错！Solid work.', '{¡Muy bien!} Solid work.') : tz('We both know you can do better. 再来！', 'We both know you can do better. {¡Otra vez!}'), { mood: pct === 100 ? 'joy' : pct >= 80 ? 'happy' : 'smirk' });
  el.replaceChildren(h('div', { class: 'card celebrate' }, h('div', { class: 'row', style: { justifyContent: 'center' } }, ring(pct, pct + '%', 'SCORE', { light: true, color: pct >= 80 ? 'var(--jade)' : 'var(--red)' })),
    h('h1', { class: 'mt' }, title + ' complete'), h('p', { class: 'muted' }, `${res.correct} of ${res.total} right at the first attempt.`),
    res.wrong.length ? h('div', { class: 'mt' }, h('div', { class: 'small muted mb' }, 'Worth another look:'), h('div', { class: 'row wrap', style: { justifyContent: 'center' } }, res.wrong.filter(x => W(x)).map(x => h('button', { class: 'chip red', onclick: () => wordModal(W(x)) }, h('span', { class: 'zh', style: { fontSize: '17px' } }, x), W(x).english)))) : null,
    h('div', { class: 'row mt-lg', style: { justifyContent: 'center' } }, again ? h('button', { class: 'btn red', onclick: again }, 'Again') : null, h('button', { class: 'btn ghost', onclick: back }, backLabel))));
  return res;
}

export function wordModal(w) {
  const c = w.card, st = statusOf(w);
  modal(h('div', { class: 'col' },
    h('div', { class: 'bigword' }, h('div', { class: 'illus', style: { fontSize: '54px' } }, w.emoji), h('div', { class: 'hz', style: { fontSize: '72px' }, onclick: () => strokeModal(w.hanzi) }, w.hanzi), h('div', { class: 'py', html: L.pronHTML(w.pinyin) }), h('div', { class: 'en' }, w.english),
      h('div', { class: 'row', style: { justifyContent: 'center', marginTop: '12px' } }, playBtn(w.hanzi), playBtn(w.hanzi, { slow: true }), L.strokes ? h('button', { class: 'icon-btn', title: 'Stroke order', onclick: () => strokeModal(w.hanzi) }, '🖌️') : null, h('span', { class: 'chip indigo' }, L.level(w.hsk)))),
    wordSentence(w),
    h('div', { class: 'tonebox' }, h('div', { style: { fontSize: '20px' } }, '🎵'), h('ul', { html: L.notes(w).map(n => `<li>${n}</li>`).join('') })),
    c ? h('div', { class: 'grid g4', style: { gap: '10px' } }, [['Status', st], ['Introduced', c.introduced], ['Right / wrong', `${c.correct} / ${c.wrong}`], ['Last review', c.last_review || '—'], ['Next review', fmtDate(c.due)], ['Memory strength', c.stability ? c.stability.toFixed(1) + ' d' : 'new'], ['Difficulty', c.difficulty ? c.difficulty.toFixed(1) + ' / 10' : '—'], ['Lapses', c.lapses]]
      .map(([k, v]) => h('div', { class: 'card flat', style: { padding: '10px 12px' } }, h('div', { class: 'small muted' }, k), h('b', {}, String(v))))) : h('div', { class: 'notice info' }, 'Not learned yet — it will arrive in a daily lesson.')), { wide: true });
  play(w.hanzi);
}
const wcard = w => h('div', { class: 'card click wcard' + (w.card ? '' : ' unlearned'), onclick: () => wordModal(w) }, h('span', { class: 'st ' + statusOf(w) }), h('div', { class: 'em' }, w.emoji), h('div', { class: 'hz' }, w.hanzi), h('div', { class: 'py small', html: L.pronHTML(w.pinyin) }), h('div', { class: 'en' }, w.english));

// ================================================================== DASHBOARD
export function dashboardView(el) {
  const s = S.stats, d = S.day, hr = new Date().getHours();
  const flags = Object.keys(d.flags), donePct = Math.round(100 * flags.filter(k => d.flags[k]).length / flags.length);
  const hello = L.hello(hr);
  const dueNow = s.upcoming[0].n;
  const chart = (data, fmt) => { const max = Math.max(1, ...data.map(x => x.v)); return h('div', { class: 'chart' }, data.map(x => h('div', { class: 'colw' }, h('div', { class: 'v' }, x.v || ''), h('div', { class: 'b ' + (x.cls || '') + (x.v ? '' : ' zero'), style: { height: Math.max(3, 92 * x.v / max) + 'px' }, title: x.title || '' }), h('div', { class: 'd' }, x.l)))); };
  const dayL = iso => new Date(iso + 'T12:00').toLocaleDateString(undefined, { weekday: 'short' });
  el.append(
    h('div', { class: 'hero' }, ring(donePct, d.completed ? '✓' : donePct + '%', 'TODAY', { color: d.completed ? 'var(--jade)' : 'var(--red)' }),
      h('div', { class: 'grow' }, h('h1', {}, h('span', { class: 'zh' }, hello + L.comma), S.settings.name || 'friend'),
        h('p', {}, d.completed ? 'Today’s objectives are complete. Everything is unlocked — extra practice only makes tomorrow easier.' : d.skipped ? 'Today was skipped. You can still save it: the lesson is waiting.' : `${flags.length - flags.filter(k => d.flags[k]).length} objectives left today. ${d.new.length} new words are waiting for you.`),
        h('div', { class: 'row', style: { gap: '22px' } }, h('div', { class: 'wordslots' }, (d.new.length ? d.new : ['—']).map(hz => h('div', { class: 'wordslot' + (d.flags.discovery && W(hz) ? ' got' : '') + (hz.length === 2 ? ' sm2' : hz.length > 2 ? ' sm3' : ''), onclick: () => d.flags.discovery && W(hz) && wordModal(W(hz)) }, d.flags.discovery ? (L.lang === 'es' ? W(hz).emoji : hz) : '？'))),
          h('button', { class: 'btn ' + (d.completed ? 'jade' : 'red') + ' lg', onclick: () => go('daily') }, d.completed ? 'Lesson complete ✓' : donePct ? 'Continue lesson →' : 'Start today’s lesson →'))),
      h('div', { class: 'bigzh' }, L.watermark)),
    h('div', { class: 'grid g4 mt-lg' },
      h('div', { class: 'card stat' }, h('div', { class: 'stat-ico', style: { background: 'var(--red-soft)' } }, '🔥'), h('div', { class: 'n' }, s.streak), h('div', { class: 'l' }, 'Day streak'), h('div', { class: 's' }, `Best: ${s.best_streak}`)),
      h('div', { class: 'card stat' }, h('div', { class: 'stat-ico', style: { background: 'var(--indigo-soft)' } }, '📚'), h('div', { class: 'n' }, s.words), h('div', { class: 'l' }, 'Words learned'), h('div', { class: 's' }, `${s.mastered} mastered · ${s.learning} fresh`)),
      h('div', { class: 'card stat' }, h('div', { class: 'stat-ico', style: { background: 'var(--jade-soft)' } }, '🧠'), h('div', { class: 'n' }, s.retention == null ? '—' : s.retention + '%'), h('div', { class: 'l' }, 'Retention'), h('div', { class: 's' }, s.retention == null ? 'Starts after your first review' : 'Scheduled reviews, 30 days')),
      h('div', { class: 'card stat' }, h('div', { class: 'stat-ico', style: { background: 'var(--gold-soft)' } }, '🎓'), h('div', { class: 'n' }, L.level(s.hsk_level)), h('div', { class: 'l' }, 'Current level'), h('div', { class: 'bar thin gold', style: { marginTop: '8px' } }, h('i', { style: { width: Math.round(100 * s.hsk[s.hsk_level].learned / s.hsk[s.hsk_level].total) + '%' } })), h('div', { class: 's' }, `${s.hsk[s.hsk_level].learned} / ${s.hsk[s.hsk_level].total} words`))),
    h('div', { class: 'grid g2 mt-lg' },
      h('div', { class: 'card' }, h('div', { class: 'row mb' }, h('h3', { class: 'grow' }, 'This week'), h('span', { class: 'chip gold' }, s.week.reduce((a, x) => a + x.xp, 0) + ' XP')),
        chart(s.week.map((x, i) => ({ v: x.xp, l: dayL(x.date), cls: i === 6 ? 'today' : x.completed ? 'done' : '', title: `${x.answers} answers` }))), h('div', { class: 'legend' }, h('span', {}, h('i', { style: { background: 'var(--jade)' } }), 'lesson completed'), h('span', {}, h('i', { style: { background: 'var(--indigo)' } }), 'practice only'), h('span', {}, h('i', { style: { background: 'var(--red)' } }), 'today'))),
      h('div', { class: 'card' }, h('div', { class: 'row mb' }, h('h3', { class: 'grow' }, 'Upcoming reviews'), dueNow && d.completed ? h('button', { class: 'btn sm red', onclick: () => extraReview(el) }, `Review ${dueNow} now`) : h('span', { class: 'chip' }, dueNow ? dueNow + ' due today' : 'nothing due')),
        chart(s.upcoming.map((x, i) => ({ v: x.n, l: i === 0 ? 'Today' : dayL(x.date), cls: i === 0 ? 'today' : '' }))), h('div', { class: 'legend' }, h('span', {}, 'Scheduled by the FSRS memory model — hard words return sooner.')))),
    h('div', { class: 'grid g2 mt-lg' },
      h('div', { class: 'card' }, h('div', { class: 'row mb' }, h('h3', { class: 'grow' }, 'Weekly challenge'), h('span', { class: 'chip ' + (s.weekly.done ? 'jade' : 'gold') }, s.weekly.done ? 'done ✓' : `+${s.weekly.reward} XP`)),
        h('div', { style: { fontWeight: 700, marginBottom: '8px' } }, '🎯 ' + s.weekly.title), h('div', { class: 'bar gold' }, h('i', { style: { width: Math.round(100 * s.weekly.progress / s.weekly.goal) + '%' } })), h('div', { class: 'small muted', style: { marginTop: '6px' } }, `${s.weekly.progress} / ${s.weekly.goal}`),
        h('h3', { class: 'mt-lg mb' }, L.lang === 'es' ? 'Level progress' : 'HSK progress'), Object.entries(s.hsk).map(([lv, x]) => h('div', { class: 'row', style: { marginBottom: '8px' } }, h('span', { style: { width: '52px', fontWeight: 700, fontSize: '13px' } }, L.level(lv)), h('div', { class: 'bar thin grow' }, h('i', { style: { width: Math.round(100 * x.learned / x.total) + '%' } })), h('span', { class: 'small muted', style: { width: '56px', textAlign: 'right' } }, `${x.learned}/${x.total}`)))),
      weakCard(el)),
    h('div', { class: 'row mt-lg mb' }, h('h3', { class: 'grow' }, 'Achievements'), h('button', { class: 'btn ghost sm', onclick: () => go('progress') }, 'See all')),
    h('div', { class: 'grid', style: { gridTemplateColumns: 'repeat(6, minmax(0,1fr))', gap: '12px' } }, [...s.achievements].sort((a, b) => (b.unlocked - a.unlocked) || ((b.ts || 0) - (a.ts || 0))).slice(0, 6).map(achCard)));
  const g = d.completed ? 'greet_done' : s.yesterday_missed ? 'greet_streak_lost' : hr < 12 ? 'greet_morning' : hr < 18 ? 'greet_afternoon' : 'greet_evening';
  teacher.say(g, { mood: d.completed ? 'proud' : s.yesterday_missed ? 'sad' : 'happy' }); avatar.setBase('neutral');
}
export const achCard = a => h('div', { class: 'ach' + (a.unlocked ? '' : ' off'), title: a.desc }, h('div', { class: 'medal' }, a.emoji), h('div', { class: 'azh' }, a.zh), h('b', {}, a.title), h('small', {}, a.desc));
function weakCard(el) {
  const s = S.stats, weak = [...new Set([...s.leeches, ...learned().filter(w => w.card.wrong >= 2 && w.card.wrong >= w.card.correct * .4).map(w => w.hanzi)])].map(W).filter(Boolean).slice(0, 10);
  const pairs = s.confusions.filter(c => W(c.hanzi) && W(c.other)).slice(0, 4);
  const sk = s.skills, acc = k => sk[k] && sk[k].n >= 5 ? Math.round(100 * sk[k].c / sk[k].n) : null, tone = acc('mc_pinyin');
  return h('div', { class: 'card' }, h('div', { class: 'row mb' }, h('h3', { class: 'grow' }, 'What I’m watching'), weak.length ? h('button', { class: 'btn sm', onclick: () => session(el, mixFor(weak, ['mc_meaning', 'mc_audio', 'fill']), { title: 'Weak-word drill', back: () => go('dashboard'), backLabel: 'Dashboard' }) }, 'Train these') : null),
    weak.length ? h('div', { class: 'row wrap', style: { gap: '8px' } }, weak.map(w => h('button', { class: 'chip red', onclick: () => wordModal(w) }, h('span', { class: 'zh', style: { fontSize: '17px' } }, w.hanzi), `${w.card.wrong}✗`))) : h('div', { class: 'muted small' }, 'No problem words yet. I’m sure you’ll give me some soon.'),
    pairs.length ? h('div', { class: 'mt' }, h('div', { class: 'small muted', style: { marginBottom: '6px' } }, 'You mix these up — I use them as trap answers:'), pairs.map(c => h('div', { class: 'row small', style: { padding: '3px 0' } }, h('span', { class: 'zh', style: { fontSize: '18px' } }, c.hanzi), h('span', { class: 'muted' }, W(c.hanzi).english), '⇄', h('span', { class: 'zh', style: { fontSize: '18px' } }, c.other), h('span', { class: 'muted' }, W(c.other).english), h('span', { class: 'chip' }, '×' + c.n)))) : null,
    tone != null ? h('div', { class: 'notice ' + (tone < 75 ? '' : 'ok') + ' mt' }, tone < 75 ? `Tone accuracy is ${tone}%. I’m adding more tone questions to your reviews — and you should visit the Pronunciation Studio.` : `Tone accuracy: ${tone}%. Your ears are working.`) : null);
}
async function extraReview(el) {
  await reloadWords(); const due = learned().filter(w => w.card.due <= S.stats.today && w.card.last_review !== S.stats.today).slice(0, 30);
  if (!due.length) return toast('Nothing due right now.');
  session(el, shuffle(due).map(w => build(adaptiveType(w), w)), { title: 'Extra review', context: 'review', back: () => go('dashboard'), backLabel: 'Dashboard' });
}

// ================================================================== VOCABULARY ACADEMY
export function vocabView(el, param) {
  if (param && param.cat) return themeView(el, param.cat);
  let tab = (param && param.tab) || 'themes';
  const body = h('div');
  const tabs = h('div', { class: 'tabs' }); const draw = () => { tabs.replaceChildren(...[['themes', 'Themes'], ['db', 'My vocabulary']].map(([k, t]) => h('button', { class: 'tab' + (tab === k ? ' active' : ''), onclick: () => { tab = k; draw(); } }, t))); tab === 'themes' ? themes() : db(); };
  el.append(head('词汇 · Vocabulary Academy', 'Every word, by theme', `${S.stats.words} of ${S.stats.total_words} words learned. Daily lessons follow the HSK order; themes let you practise or learn ahead.`), tabs, body);
  const themes = () => body.replaceChildren(h('div', { class: 'grid g3' }, Object.entries(S.categories).map(([k, c]) => { const ws = S.words.filter(w => w.category === k), n = ws.filter(w => w.card).length;
    return h('div', { class: 'card click theme', onclick: () => go('vocab', { cat: k }) }, h('div', { class: 'em' }, c.emoji), h('div', { class: 'grow' }, h('b', {}, c.title), h('div', { class: 'bar thin', style: { margin: '8px 0 4px' } }, h('i', { style: { width: Math.round(100 * n / ws.length) + '%' } })), h('div', { class: 'small muted' }, `${n} / ${ws.length} words`))); })));
  const db = () => {
    let filter = 'all', query = ''; const tb = h('tbody'), cnt = h('span', { class: 'small muted' });
    const rows = () => { const ws = learned().filter(w => (filter === 'all' || statusOf(w) === filter) && (!query || (w.hanzi + w.english + w.pinyin).toLowerCase().includes(query)));
      cnt.textContent = ws.length + ' words'; tb.replaceChildren(...ws.map(w => { const c = w.card, st = statusOf(w); return h('tr', { style: { cursor: 'pointer' }, onclick: () => wordModal(w) }, h('td', { class: 'zh' }, w.hanzi), h('td', { html: L.pronHTML(w.pinyin) }), h('td', {}, w.english),
        h('td', {}, h('span', { class: 'chip ' + ({ learning: 'gold', review: 'indigo', mastered: 'jade', leech: 'red' }[st] || '') }, st === 'leech' ? 'difficult' : st)), h('td', {}, c.introduced), h('td', {}, `${c.correct} / ${c.wrong}`), h('td', {}, c.last_review || '—'), h('td', {}, fmtDate(c.due)), h('td', {}, c.stability ? c.stability.toFixed(1) + ' d' : '—')); })); };
    const sel = h('div', { class: 'tabs', style: { margin: 0 } }); const drawSel = () => sel.replaceChildren(...[['all', 'All'], ['learning', 'Learning'], ['review', 'Reviewing'], ['mastered', 'Mastered'], ['leech', 'Difficult']].map(([k, t]) => h('button', { class: 'tab' + (filter === k ? ' active' : ''), onclick: () => { filter = k; drawSel(); rows(); } }, t)));
    const search = h('input', { class: 'input', placeholder: 'Search…', style: { width: '200px' }, oninput: e => { query = e.target.value.toLowerCase(); rows(); } }); search.addEventListener('keydown', e => e.stopPropagation());
    drawSel(); body.replaceChildren(h('div', { class: 'row mb' }, sel, h('span', { class: 'grow' }), cnt, search),
      learned().length ? h('div', { class: 'card', style: { padding: '6px 12px', maxHeight: '62vh', overflowY: 'auto' } }, h('table', { class: 'tbl' }, h('thead', {}, h('tr', {}, ['Word', L.pronName, 'Meaning', 'Status', 'Introduced', '✓ / ✗', 'Last review', 'Next review', 'Memory'].map(x => h('th', {}, x)))), tb)) : h('div', { class: 'notice info' }, 'Your personal vocabulary database is empty. Complete the first daily lesson to start filling it.'));
    rows();
  };
  draw();
}
function themeView(el, cat) {
  const c = S.categories[cat], ws = S.words.filter(w => w.category === cat), known = ws.filter(w => w.card), fresh = ws.filter(w => !w.card);
  const back = () => go('vocab', { cat });
  el.append(backBtn('All themes', () => go('vocab')), head('Theme', c.emoji + ' ' + c.title, `${known.length} of ${ws.length} learned.`,
    h('div', { class: 'row' }, h('button', { class: 'btn', disabled: known.length < 2, onclick: () => session(el, mixFor(sample(known, Math.min(known.length, 8)), ['mc_meaning', 'mc_audio', 'fill']), { title: c.title + ' practice', back, backLabel: c.title }) }, `Practise (${known.length})`),
      h('button', { class: 'btn red', disabled: !fresh.length, onclick: () => bonus(el, fresh.slice(0, 4), back) }, 'Learn 4 bonus words'))),
    h('div', { class: 'grid g4' }, ws.map(wcard)));
}
async function bonus(el, ws, back) {
  el.replaceChildren(backBtn('Back', back), head('Bonus words', 'Learning ahead', 'These join your vocabulary immediately and get their first review tomorrow. Your daily four still happen.'),
    h('div', { class: 'col' }, ws.map(w => h('div', { class: 'card row' }, h('div', { style: { fontSize: '34px' } }, w.emoji), h('div', { style: { minWidth: '170px' } }, h('div', { class: 'zh', style: { fontSize: '36px', lineHeight: 1.1 } }, w.hanzi), h('div', { class: 'py', html: L.pronHTML(w.pinyin) }), h('div', { class: 'small muted' }, w.english)), playBtn(w.hanzi), playBtn(w.hanzi, { slow: true }), h('div', { class: 'grow' }, wordSentence(w))))),
    h('div', { class: 'center mt-lg' }, h('button', { class: 'btn red lg', onclick: async () => { await api.post('/api/introduce', { hanzi: ws.map(w => w.hanzi) }); await reloadWords();
      session(el, mixFor(ws.map(w => W(w.hanzi)), ['mc_meaning', 'mc_audio', 'mc_hanzi']), { title: 'Bonus words', back, backLabel: 'Theme' }); } }, 'Quiz me on these')));
  teacher.say(tz('Extra words? 好学生！Now that’s the attitude.', 'Extra words? {¡Qué valiente!} Now that’s the attitude.'), { mood: 'proud' });
}

// ================================================================== PHRASE ACADEMY
export const pseudo = (seg, pinyin, english, key) => ({ hanzi: L.display(seg), pinyin, english, emoji: '💬', category: 'everyday', ex_seg: seg, ex_tokens: L.tokenize(seg), example: L.display(seg), ex_pinyin: pinyin, ex_english: english, pseudo: true, key });
export function sentenceExercises(items) {           // items: pseudo words. Build / listen / translate, no SRS.
  const out = [];
  for (const p of shuffle(items)) {
    const others = items.filter(x => x !== p), tiles = p.ex_tokens.filter(L.isWordTok).length;
    if (others.length >= 3) out.push({ type: 'mc_custom', nolog: true, skill: 'listening', q: 'Listen — what does it mean?', audio: p.hanzi, explain: `${p.hanzi} — ${p.english}`, options: shuffle([{ html: esc(p.english), ok: true }, ...sample(others, 3).map(o => ({ html: esc(o.english), ok: false }))]) });
    if (tiles >= 3) out.push({ type: 'build', word: p, nolog: true, skill: 'usage' });
    else if (others.length >= 3) out.push({ type: 'mc_custom', nolog: true, q: 'How do you say it in Chinese?', promptHTML: `<div class="en">${esc(p.english)}</div>`, cls: 'zh', explain: `${p.hanzi} — ${p.pinyin}`, options: shuffle([{ html: esc(p.hanzi), ok: true }, ...sample(others, 3).map(o => ({ html: esc(o.hanzi), ok: false }))]) });
  }
  return shuffle(out);
}
export function phraseCard(seg, pinyin, english, note) {
  const text = L.display(seg), toks = L.tokenize(seg);
  const line = h('div', { class: 'zh phrase-line', style: { fontSize: L.lang === 'zh' ? '27px' : '23px', lineHeight: 1.5 }, html: L.join(toks.map((t, i) => L.isWordTok(t) && !t.includes('…') ? `<button class="wtok" data-i="${i}" title="Look up">${esc(t)}</button>` : esc(t))) });
  line.onclick = e => { const b = e.target.closest('.wtok'); if (b) lookupPop(toks[+b.dataset.i]); };
  return h('div', { class: 'card' }, h('div', { class: 'row', style: { alignItems: 'flex-start' } }, h('div', { class: 'col', style: { gap: '8px' } }, playBtn(text), h('button', { class: 'icon-btn sm', title: 'Slow', style: { margin: '0 auto' }, onclick: e => play(text, { rate: .7, btn: e.currentTarget }) }, '🐢')),
    h('div', { class: 'grow' }, line,
      pinyin ? h('div', { class: 'py', html: L.pronHTML(pinyin) }) : null, h('div', { style: { color: 'var(--ink-2)' } }, english), note ? h('div', { class: 'notice info mt small' }, '💡 ' + note) : null)));
}
export async function lookupPop(t) {
  const r = await api.get('/api/dict?q=' + encodeURIComponent(t)); play(t, { lip: false });
  toast(r.items.length ? r.items.slice(0, 2).map(i => `<span class="zh" style="font-size:20px">${esc(i.hanzi)}</span> <span>${esc(i.pinyin)}</span> — ${esc(i.defs.slice(0, 2).join('; '))}`).join('<br>') : `No dictionary entry for ${esc(t)}`, { ms: 4200 });
}
export function phrasesView(el, param) {
  if (param && param.cat) {
    const c = S.phrases[param.cat], back = () => go('phrases', { cat: param.cat });
    el.append(backBtn('All situations', () => go('phrases')), head('Phrase Academy', c.emoji + ' ' + c.title, 'Tap any word to look it up. Listen, shadow the audio out loud, then practise.',
      h('button', { class: 'btn red', onclick: () => session(el, sentenceExercises(c.items.filter(p => !p.seg.includes('…')).map(p => pseudo(p.seg, p.pinyin, p.english))), { title: c.title, back, backLabel: c.title, event: { kind: 'phrases_done', value: param.cat }, xp: 25 }) }, 'Practise these')),
      h('div', { class: 'col' }, c.items.map(p => phraseCard(p.seg, p.pinyin, p.english, p.note))));
    return;
  }
  el.append(head('短语 · Phrase Academy', 'Say useful things, today', 'Ready-made sentences for real situations — each with audio, pinyin, a translation and the grammar behind it.'),
    h('div', { class: 'grid g2' }, Object.entries(S.phrases).map(([k, c]) => h('div', { class: 'card click theme', onclick: () => go('phrases', { cat: k }) }, h('div', { class: 'em' }, c.emoji), h('div', { class: 'grow' }, h('b', {}, c.title), h('div', { class: 'small muted' }, c.items.length + ' phrases · ' + c.items[1].seg.replace(/ /g, ''))), h('span', { class: 'muted' }, '→')))));
  teacher.say('Phrases are shortcuts. Learn them whole, like songs.', { mood: 'happy', speak: false });
}

// ================================================================== GRAMMAR LAB
export function grammarView(el, param) {
  if (param && param.id) return lesson(el, S.grammar.find(g => g.id === param.id));
  const done = new Set(S.stats.grammar_done);
  el.append(head('语法 · Grammar Lab', 'How Chinese sentences are built', 'Twelve short lessons, in order. Each one: a pattern, real examples, then you build sentences yourself.'),
    h('div', { class: 'col' }, S.grammar.map((g, i) => h('div', { class: 'card click row', onclick: () => go('grammar', { id: g.id }) }, h('div', { class: 'stat-ico', style: { background: done.has(g.id) ? 'var(--jade-soft)' : 'var(--paper)', margin: 0, fontWeight: 800 } }, done.has(g.id) ? '✓' : i + 1),
      h('div', { class: 'grow' }, h('b', {}, g.title), h('div', { class: 'small muted zh', style: { fontSize: '16px' } }, L.display(g.examples[0][0]))), h('span', { class: 'chip indigo' }, L.level(g.hsk)), h('span', { class: 'muted' }, '→')))));
}
function lesson(el, g) {
  const back = () => go('grammar', { id: g.id });
  const practise = () => { const quiz = g.quiz.map(([q, opts, a, why]) => ({ type: 'mc_custom', nolog: true, q: 'Grammar check', promptHTML: `<div class="en" style="font-size:24px">${esc(q)}</div>`, cls: L.lang === 'zh' && opts.some(o => [...o].some(isCJK)) ? 'zh' : '', explain: why, options: shuffle(opts.map((o, i) => ({ html: esc(o), ok: i === a }))) }));
    const builds = g.examples.map(e => ({ type: 'build', nolog: true, word: pseudo(e[0], e[1], e[2]) })).filter(b => b.word.ex_tokens.filter(L.isWordTok).length >= 3);
    session(el, [...quiz, ...shuffle(builds)], { title: g.title, back, backLabel: 'Lesson', event: { kind: 'grammar_done', value: g.id, min: 60 }, xp: 30 }); };
  el.append(backBtn('All lessons', () => go('grammar')), head('Grammar Lab · HSK ' + g.hsk, g.title, null, h('button', { class: 'btn red', onclick: practise }, 'Practise this pattern')),
    h('div', { class: 'card' }, h('div', { class: 'pattern' }, g.blocks.flatMap((b, i) => [i ? h('div', { class: 'pplus' }, '+') : null, h('div', { class: 'pblock ' + b[2] }, h('small', {}, b[0]), h('b', {}, b[1]))])), h('p', { style: { fontSize: '15.5px', lineHeight: 1.65, marginBottom: 0 } }, g.explain)),
    h('h3', { class: 'mt-lg mb' }, 'Examples'), h('div', { class: 'col' }, g.examples.map(e => phraseCard(e[0], e[1], e[2]))));
  teacher.say('Grammar is just habits. Read the examples out loud — yes, out loud.', { mood: 'thinking', speak: false });
}

// ================================================================== PROGRESS & REWARDS
export function progressView(el) {
  const s = S.stats, r = s.records, lv = s.level;
  const SK = { mc_meaning: 'Meaning', mc_hanzi: 'Characters', mc_audio: 'Listening (words)', audio_meaning: 'Listening (meaning)', mc_pinyin: L.toneSkill, fill: 'Usage in context', build: 'Sentence building', type_pinyin: 'Recall (typing)', translate: 'Translation' };
  el.append(head('成就 · Progress & Rewards', `Level ${lv.level}`, `${lv.xp} XP total — ${lv.next - lv.xp} XP to level ${lv.level + 1}.`),
    h('div', { class: 'card' }, h('div', { class: 'bar gold', style: { height: '14px' } }, h('i', { style: { width: Math.round(100 * (lv.xp - lv.floor) / (lv.next - lv.floor)) + '%' } }))),
    h('div', { class: 'grid g4 mt-lg' }, [['🔥', r.best_streak, 'Best streak (days)'], ['⭐', r.best_day_xp, 'Best day (XP)'], ['✅', r.days_done, 'Lessons completed'], ['✍️', r.answers, 'Questions answered'], ['🎙️', r.speak_good, 'Good recordings'], ['🎮', r.games_won, 'Games won'], ['🖌️', r.chars_written, 'Characters written'], ['💬', r.conversations, 'Conversations']]
      .map(([i, n, l]) => h('div', { class: 'card stat' }, h('div', { class: 'row' }, h('span', { style: { fontSize: '22px' } }, i), h('div', { class: 'n', style: { fontSize: '28px' } }, n || 0)), h('div', { class: 'l' }, l)))),
    h('div', { class: 'grid g2 mt-lg' },
      h('div', { class: 'card' }, h('h3', { class: 'mb' }, 'Skill accuracy (30 days)'), Object.entries(SK).filter(([k]) => s.skills[k]).length ? Object.entries(SK).filter(([k]) => s.skills[k]).map(([k, t]) => { const p = Math.round(100 * s.skills[k].c / s.skills[k].n);
        return h('div', { class: 'row', style: { marginBottom: '9px' } }, h('span', { style: { width: '150px', fontSize: '13px', fontWeight: 600 } }, t), h('div', { class: 'bar thin grow ' + (p < 70 ? 'red' : '') }, h('i', { style: { width: p + '%' } })), h('span', { class: 'small muted', style: { width: '74px', textAlign: 'right' } }, `${p}% · ${s.skills[k].n}`)); }) : h('div', { class: 'muted small' }, 'No answers yet.')),
      h('div', { class: 'card' }, h('h3', { class: 'mb' }, 'Weekly challenge'), h('div', { style: { fontWeight: 700, marginBottom: '8px' } }, '🎯 ' + s.weekly.title), h('div', { class: 'bar gold' }, h('i', { style: { width: Math.round(100 * s.weekly.progress / s.weekly.goal) + '%' } })),
        h('div', { class: 'small muted', style: { marginTop: '6px' } }, `${s.weekly.progress} / ${s.weekly.goal} · reward ${s.weekly.reward} XP ${s.weekly.done ? '— claimed ✓' : ''}`),
        h('h3', { class: 'mt-lg mb' }, 'Memory'), h('div', { class: 'small', style: { lineHeight: 1.7 } }, `${s.words} words in your database · ${s.mastered} mastered (3+ weeks of memory) · ${s.leeches.length} flagged difficult · retention ${s.retention == null ? '—' : s.retention + '%'}`),
        h('button', { class: 'btn ghost sm mt', onclick: () => go('vocab', { tab: 'db' }) }, 'Open my vocabulary database'))),
    h('h3', { class: 'mt-lg mb' }, `Achievements · ${s.achievements.filter(a => a.unlocked).length} / ${s.achievements.length}`), h('div', { class: 'grid', style: { gridTemplateColumns: 'repeat(6, minmax(0,1fr))', gap: '12px' } }, s.achievements.map(achCard)));
}

// ================================================================== SETTINGS
export function settingsView(el) {
  const s = S.settings, locked = !!(s.commitment && S.stats.lock_needed);
  const save = async patch => { const r = await api.post('/api/settings', patch); S.settings = r.settings; document.dispatchEvent(new CustomEvent('lin:refresh')); };
  const sw = (on, fn, disabled) => { const b = h('button', { class: 'switch' + (on ? ' on' : ''), disabled, style: disabled ? { opacity: .4 } : {}, onclick: async () => { const v = !b.classList.contains('on'); b.classList.toggle('on', v); await fn(v, b); } }); return b; };
  const row = (title, desc, ctl) => h('div', { class: 'setting' }, h('div', { class: 'grow' }, h('b', {}, title), h('p', {}, desc)), ctl);
  const name = h('input', { class: 'input', value: s.name, style: { width: '200px' }, onchange: e => save({ name: e.target.value.trim() }) }); name.addEventListener('keydown', e => e.stopPropagation());
  const voices = h('div', { class: 'grid g2', style: { gap: '8px' } }), pack = h('div', { class: 'small muted mt' });
  const drawVoices = () => voices.replaceChildren(...S.voices.map(v => h('div', { class: 'voice' + (S.settings.voice === v.id ? ' sel' : ''), onclick: async () => { await save({ voice: v.id }); drawVoices(); play(tz('你好！我是林老师。今天我们学习四个新词。', '¡Hola! Soy el Maestro Paco. Hoy aprendemos cuatro palabras nuevas.'), { voice: v.id }); } }, h('div', { class: 'icon-btn sm' }, '🔊'), h('div', { class: 'grow' }, h('b', {}, v.name), h('small', {}, `${v.gender} · ${v.style}`)))));
  drawVoices();
  let packTimer = null; const pollPack = async () => { const p = await api.get('/api/voicepack'); pack.textContent = p.running ? `Downloading offline voice pack… ${p.done} / ${p.total}` : p.total ? `Offline voice pack ready for ${p.voice} (${p.total - p.failed} clips${p.failed ? ', ' + p.failed + ' failed — retry later' : ''}).` : 'Lesson audio for the default voice is already stored offline. After changing voice, download its pack to use it without internet.'; if (!p.running && packTimer) { clearInterval(packTimer); packTimer = null; } };
  pollPack();
  const time = h('input', { class: 'input', type: 'time', value: s.daily_time, style: { width: '130px' } });
  const sys = h('div', { class: 'col small' }, 'Checking…'), sites = h('input', { class: 'input', value: s.blocked_sites, style: { width: '100%' }, onchange: e => save({ blocked_sites: e.target.value }) }); sites.addEventListener('keydown', e => e.stopPropagation());
  const sel = (val, opts, fn) => h('select', { class: 'input', onchange: e => fn(e.target.value) }, opts.map(([v, t]) => h('option', { value: v, selected: String(v) === String(val) }, t)));
  let sysState = { startup: s.startup, reminder: null, site_block: false };
  const swStartup = sw(s.startup, v => api.post('/api/system', { startup: v })), swRem = sw(s.reminder, async v => { const r = await api.post('/api/system', { reminder: v ? time.value : '' }); if (v && !r.reminder) toast('Could not create the scheduled task: ' + (r.reminder_msg || '')); }),
    swBlock = sw(false, async (v, b) => { toast('Windows will ask for administrator permission…'); const r = await api.post('/api/system', { site_block: v }); b.classList.toggle('on', r.site_block); });
  time.onchange = async () => { await save({ daily_time: time.value }); if (swRem.classList.contains('on')) api.post('/api/system', { reminder: time.value }); };
  api.get('/api/system').then(r => { swStartup.classList.toggle('on', r.startup); swRem.classList.toggle('on', !!r.reminder); if (r.reminder) time.value = r.reminder; swBlock.classList.toggle('on', r.site_block); });
  Promise.all([api.get('/api/stt'), api.get('/api/chat/status')]).then(([stt, ol]) => sys.replaceChildren(
    h('div', {}, stt.mic ? '✅ Microphone detected' : '⚠️ No microphone detected'), h('div', {}, stt.ready ? '✅ Speech recognition ready (Whisper “small”, runs locally, offline)' : stt.error ? '⚠️ ' + stt.error : stt.loading ? '⏳ Speech recognition model is loading…' : stt.installed ? '⏳ Speech model installed, loads on first use' : '⚠️ Speech model not installed — pronunciation uses pitch comparison only'),
    h('div', {}, ol.running ? (ol.model ? `✅ Local AI chat ready (Ollama · ${ol.model})` : '⚠️ Ollama is running but no model is installed — run “ollama pull qwen2.5:3b”') : 'ℹ️ Free AI conversation is off: Ollama is not installed/running (optional, free). Scripted scenarios work without it.'),
    h('div', {}, S.window.desktop ? '✅ Running as desktop app' : 'ℹ️ Running in a browser (window controls disabled)'), S.license && S.license.enabled ? h('div', {}, `🔑 Access password: asked again on ${S.license.renew_on} (in ${S.license.days_left} days)`) : null, h('div', { class: 'muted' }, 'Voices: Microsoft Edge neural voices (free, online; cached to disk after first use). Your data: the “data” folder next to the app.')));
  el.append(head('设置 · Settings', 'Make it yours'),
    h('div', { class: 'col gap-lg' },
      h('div', { class: 'card' }, h('h3', { class: 'mb' }, 'You & your teacher'), row('Your name', 'How Teacher Lin addresses you.', name), h('div', { class: 'setting', style: { display: 'block' } }, h('b', {}, 'Teacher voice'), h('p', { style: { margin: '2px 0 10px', fontSize: '13px', color: 'var(--ink-3)' } }, 'Click to preview and select.'), voices,
        h('div', { class: 'row mt' }, h('button', { class: 'btn ghost sm', onclick: async () => { await api.post('/api/voicepack', { voice: S.settings.voice }); if (!packTimer) packTimer = setInterval(pollPack, 1500); pollPack(); } }, '⬇ Download this voice for offline use'), pack)),
        row('Teacher talks out loud', 'Spoken comments and reactions (Chinese words are always spoken).', sw(s.speak_banter, v => save({ speak_banter: v }))), row('Sound effects', 'Subtle sounds for answers and rewards.', sw(s.sfx, v => save({ sfx: v })))),
      h('div', { class: 'card' }, h('h3', { class: 'mb' }, 'Courses'),
        locked ? h('div', { class: 'notice mb' }, '🔒 Course requirements are frozen until today’s lessons are finished.') : null,
        row('中文 · Chinese with Lin Laoshi', 'Required every day: Commitment Mode waits for this course too.', sw(s.required_zh, v => save({ required_zh: v }).then(refresh), locked)),
        row('Español · Spanish with Maestro Paco', 'Off: optional practice, never blocks your computer. On: required every day, Commitment Mode waits for it too.', sw(s.required_es, v => save({ required_es: v }).then(refresh), locked))),
      h('div', { class: 'card' }, h('h3', { class: 'mb' }, 'Daily discipline'),
        locked ? h('div', { class: 'notice mb' }, '🔒 Commitment settings are frozen until today’s lesson is finished. Nice try.') : null,
        row('Commitment Mode', 'Fullscreen, always on top, closing blocked and the app locked until the daily objectives are complete. Task Manager and the emergency exit always work.', sw(s.commitment, v => save({ commitment: v }), locked)),
        row('Exam pass score', 'Minimum score for the final daily exam.', sel(s.pass_score, [[70, '70%'], [80, '80%'], [90, '90%'], [100, '100%']], v => !locked ? save({ pass_score: +v }) : toast('Frozen until today’s lesson is done.'))),
        row('Daily lesson time', 'Windows opens the lesson at this time if it is still unfinished (scheduled task, current user only).', h('div', { class: 'row' }, time, swRem)),
        row('Open when Windows starts', 'Adds a shortcut to your Startup folder. Appears only while the lesson is unfinished.', swStartup),
        row('Safety release', 'Commitment Mode releases itself after this long, so the computer can never stay locked.', sel(s.max_lock_minutes, [[60, '60 min'], [120, '2 hours'], [240, '4 hours']], v => save({ max_lock_minutes: +v }))),
        row('Block distracting websites (optional)', 'Adds a marked block to the Windows hosts file — needs administrator approval each time it is switched. Removed automatically when the lesson is complete (Windows will ask again). Browsers using “secure DNS” may ignore it.', swBlock), sites),
      h('div', { class: 'card' }, h('h3', { class: 'mb' }, 'Learning'), row('Focus theme', 'New daily words are taken from this theme first.', sel(s.focus_category, [['', 'Follow the HSK order'], ...Object.entries(S.categories).map(([k, c]) => [k, c.title])], v => save({ focus_category: v }))),
        row('Maximum reviews per day', 'Upper limit of old words in the daily review.', sel(s.review_cap, [[12, '12'], [24, '24'], [40, '40'], [80, '80']], v => save({ review_cap: +v })))),
      h('div', { class: 'card' }, h('h3', { class: 'mb' }, 'System status'), sys)));
  return () => packTimer && clearInterval(packTimer);
}
